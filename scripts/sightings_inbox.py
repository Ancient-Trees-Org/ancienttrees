#!/usr/bin/env python3
"""Read the photographs readers sent through the app and queue them for a look.

The loop this closes (Hidde, 2026-09-04: "go"). Since 2026-09-03 the app says,
at the moment somebody sends a photograph, that it can appear on the tree's
page with their name under it (DECISIONS.md 2026-09-02), and the share link
lets them see and pass on their own tree. What did not exist was the middle:
nothing read those photographs, looked at them, and put the good ones on the
page. Zero reader photographs had reached a page. This is the retrieval half
of that middle; the judgement half stays a viewing pass (the photo-judge
agent), and scripts/sightings_publish.py applies its verdicts.

What it does, each knock:
  1. Fetches every sighting with a photograph and sharing on (the `shared`
     column, default true; somebody who turned it off is not asking).
  2. Matches it to a tree we map: the app's own tree_id when it ticked one
     off, otherwise the nearest published tree within MATCH_M metres. A
     sighting matching nothing is a tree we do not map: it goes to
     data/leads/_sightings.json as a lead for the normal pipeline, never
     straight to a page, because a page needs the bar every tree meets.
  3. Downloads the photograph from the private bucket to out/sightings/ and,
     on a Mac, scores its light with photo_light.py so the viewing pass can
     skip the obviously bad ones.
  4. Writes data/sighting-queue.json: what the viewing pass LOOKS at, one
     entry per photograph, with the tree it is claimed to be, whether the
     tree already has a photograph, and the reader's display name for the
     credit. Never the email address.

State: data/sightings-processed.json, sighting id -> outcome, so no
photograph is fetched or judged twice. A queue entry that has no verdict yet
is rebuilt from the same rows on the next knock, which is how a dead run
loses nothing.

Needs SUPABASE_SERVICE_KEY. Without it, it says so and exits 0.

    python3 scripts/sightings_inbox.py            # fetch, match, queue
    python3 scripts/sightings_inbox.py --status   # print the queue only
"""
import datetime
import glob
import json
import math
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import people  # noqa: E402  account ids as codes in public files (2026-10-19)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ask_hidde  # noqa: E402
import corroborate  # noqa: E402
import ours  # noqa: E402
import sightings_publish  # noqa: E402  seen_here()
import photo_size  # noqa: E402  small files flagged for a look at who took them (2026-12-06)
import supa_page  # noqa: E402  every table read pages past the 1,000 cap (2026-11-30)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
KEY = os.environ.get("SUPABASE_SERVICE_KEY")
QUEUE = os.path.join(ROOT, "data", "sighting-queue.json")
PROCESSED = os.path.join(ROOT, "data", "sightings-processed.json")
VOUCHED = os.path.join(ROOT, "data", "sightings-vouched.json")
LEADS = os.path.join(ROOT, "data", "leads", "_sightings.json")
OUT = os.path.join(ROOT, "out", "sightings")
MATCH_M = 30  # a phone's GPS in a park is rarely better than this

# What the trunk field on a sighting means, spelled out for a reader of the
# judging screen. The app stores the answer somebody gave (Sightings.swift) and
# the conversion lives here, on the server side, so it can be corrected without
# a release. One adult hug is 1.5 m fingertip to fingertip, which is the Ancient
# Tree Inventory's own figure; CONVENTIONS.md carries the lookup.
HUGS = {
    "<1": "arms close round it, so under about 1.5 m",
    "1": "about one adult hug, roughly 1.5 m round",
    "2": "about two hugs, roughly 3 m round",
    "3": "about three hugs, roughly 4.5 m round",
    "4+": "four hugs or more, so 6 m round or more",
}


def supa(path):
    if supa_page.wants_paging(path):
        return supa_page.read_all(supa, path)
    req = urllib.request.Request(SUPA + path, headers={
        "apikey": KEY, "Authorization": "Bearer " + KEY})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        return json.loads(raw) if raw else None


def photo_taken_at(row):
    """The row's taken_at when it is the PHOTOGRAPH's date, else None.

    Hidde, 2026-11-19 ("het gat dat de tijd niet wordt opgeslagen van input"):
    the iOS and Android apps send the photo's own date (EXIF or the library's
    creation date, the camera's moment for a live shot). The website sent
    nothing until 2026-11-19, so its rows carry the upload moment, which is
    no evidence of the season; since then it says which in its note.
    """
    when = row.get("taken_at")
    note = row.get("note") or ""
    if not when or row.get("from_tip"):
        # A tip's taken_at is the moment it was sent; its photo's month
        # travels as photo_month instead (taken_month below).
        return None
    if "page on the website" in note and "photograph’s own date" not in note:
        return None
    # The apps say which since build 42 / Android 5 (Hidde, 2026-11-20):
    # 'fallback' is the moment a library photo without a date was picked,
    # no evidence of the season. Null is an older row, read as before.
    if row.get("taken_basis") == "fallback":
        return None
    return when


def taken_month(row):
    """Month only (1 to 12), for the public lead file: the season the page
    files the photograph under, never the day a reader stood somewhere."""
    m = row.get("photo_month")
    if isinstance(m, int) and 1 <= m <= 12:
        return m
    when = photo_taken_at(row) or ""
    return int(when[5:7]) if len(when) >= 7 and when[5:7].isdigit() else None


_KINDS = None


def location_kind(sighting_id):
    """Where a new tree's coordinate came from, as the app said it:
    "device" (GPS, standing at the tree), "photo" (the photograph's own
    location) or "placed" (placed on the map by hand); None when unknown.

    Hidde, 2026-11-20 ("kun je eens alle punten langs gaan waar bomen
    binnenkomen"): the app writes this into the tree's submissions row as
    location_hint "lat, lng (<note>)" (Submissions.swift, CollectSheet.Fix),
    but nothing read it, and 31 live trees whose pin the reader had dragged
    by hand went out as a confirmed GPS fix. Only "device" and "photo" are a
    fix; preflight's check_a_hand_placed_pin_is_not_a_fix() holds that.
    """
    global _KINDS
    if _KINDS is None:
        _KINDS = {}
        try:
            rows = supa("/rest/v1/submissions?select=tree,location_hint"
                        "&location_hint=not.is.null") or []
        except Exception as e:
            print(f"sightings inbox: could not read location hints ({e.__class__.__name__})")
            rows = []
        for r in rows:
            h = r.get("location_hint") or ""
            kind = ("placed" if "by hand" in h else "photo" if "photograph’s own" in h
                    or "photograph's own" in h else "device" if "GPS, standing" in h else None)
            if kind:
                _KINDS[(r.get("tree") or "").lower()] = kind
    return _KINDS.get((sighting_id or "").lower())


def unsure_sightings():
    """{sighting id (lower case): the candidates the app offered} for every
    photograph a reader sent with "not sure which tree".

    ONE ROUTE (Hidde, 2026-11-17: "1 route"). The app names such a sighting
    after the FIRST tree on its list ("Prince Eugen's Oak", "Giant Ficus Tree,
    Bali Botanic Garden"), and when it stood within MATCH_M of that tree the
    matcher sent it to that tree's queue, where the only question asked is
    "is this that tree?". A no ended it there: Dublin's weeping conifer in
    Glasnevin and Stockholm's orange maple were never judged as trees of their
    own. So an unsure photograph is a lead, judged under the closed list like
    any reader's tree; the judge still puts it on one of ours when the
    photograph shows that it is (BRIEF_READER_JUDGE.md). The app's report row
    (tree_reports, reason "could not tell which tree", `tree` = the sighting
    id) is how the server knows."""
    out = {}
    try:
        rows = supa("/rest/v1/tree_reports?select=tree,detail"
                    "&reason=eq.could%20not%20tell%20which%20tree") or []
    except Exception:
        return out
    for r in rows:
        tid = (r.get("tree") or "").strip().lower()
        if len(tid) == 36 and tid.count("-") == 4:
            out[tid] = (r.get("detail") or "").replace("could not tell which tree:", "").strip()
    return out


def app_named(name):
    """True for a name like "Black Poplar near Ulverston": app builds before
    2026-11-22 named an unnamed tree after the nearest place we map, up to
    30 km off (placePhrase in ios Kit/Sightings.swift). That place is the
    app's guess, never the reader's word, so it never casts doubt on the pin
    (Hidde, 2026-11-29)."""
    return " near " in (name or "")


def metres(a_lat, a_lng, b_lat, b_lng):
    r = 6371000.0
    p1, p2 = math.radians(a_lat), math.radians(b_lat)
    dp = math.radians(b_lat - a_lat)
    dl = math.radians(b_lng - a_lng)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def tree_index():
    """Every published tree: id -> {slug, name, lat, lng, photo_status, path}."""
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "data", "cities", "*.json"))):
        slug = os.path.basename(p)[:-5]
        try:
            city = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        for t in city.get("trees", []):
            loc = t.get("location") or {}
            if not t.get("id") or not t.get("story") or loc.get("latitude") is None:
                continue
            ph = t.get("photo") or {}
            out[t["id"]] = {
                "slug": slug, "city": city.get("city"), "name": t.get("name"),
                "lat": loc["latitude"], "lng": loc["longitude"],
                "photo_status": ph.get("status") if ph.get("url") else "none",
                "photo_source": ph.get("source"),
                "path": p,
                # What the viewing pass compares the photograph against
                # (Hidde, 2026-09-11: check the species yourself, and judge
                # whether it matches the description). The reader never has
                # to name a species; this is ours.
                "species": t.get("species"),
                "recognise": t.get("how_to_recognise"),
                "girth_cm": t.get("girth_cm"), "height_m": t.get("height_m"),
                "story": (t.get("story") or "")[:700],
            }
    return out


def match(row, index):
    """(tree_id, how, distance_m). how is app, distance or none.

    The app's own tree_id wins when it names a tree we still map. Otherwise the
    nearest published tree within MATCH_M. A tree_id the app sent that we no
    longer map falls through to distance rather than being trusted.
    """
    tid = row.get("tree_id")
    lat, lng = row.get("lat"), row.get("lng")
    if tid and tid in index:
        t = index[tid]
        d = metres(lat, lng, t["lat"], t["lng"]) if lat is not None else None
        return tid, "app", None if d is None else round(d)
    if lat is None or lng is None:
        return None, "none", None
    best, best_d = None, None
    for i, t in index.items():
        if abs(t["lat"] - lat) > 0.01 or abs(t["lng"] - lng) > 0.02:
            continue
        d = metres(lat, lng, t["lat"], t["lng"])
        if best_d is None or d < best_d:
            best, best_d = i, d
    if best is not None and best_d <= MATCH_M:
        return best, "distance", round(best_d)
    return None, "none", None if best_d is None else round(best_d)


def load(path, default):
    try:
        return json.load(open(path, encoding="utf-8"))
    except Exception:
        return default


def save(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def coded_path(path):
    """A storage path with its first part, the owner's account id, as a code."""
    if not path:
        return path
    head, sep, tail = str(path).partition("/")
    if not sep or people.is_ref(head):
        return path
    return people.ref(head) + "/" + tail


def _main_twin(dest):
    """The same out/ file in the MAIN checkout, when this run is in a worktree.

    SUPABASE EGRESS (2026-11-16, the gateway logs): after the Guardian weekend
    one Mac session in a fresh worktree downloaded 344 reader photographs
    (310 MB) that the main checkout's out/sightings already held, and the
    free plan allows about 165 MB a day across everything. A worktree's out/
    starts empty, so every session there fetched the whole set again. Reading
    and filling the main checkout's copy makes each photograph one download
    per Mac. None on a GitHub runner (one checkout, nothing to share), where
    the run downloads only what is still open.
    """
    try:
        rel = os.path.relpath(os.path.abspath(dest), ROOT)
        if rel.startswith(".."):
            return None
        common = subprocess.run(["git", "-C", ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir"],
                                capture_output=True, text=True, timeout=10).stdout.strip()
        main = os.path.dirname(common) if common.endswith(".git") else None
        if not main or os.path.abspath(main) == os.path.abspath(ROOT):
            return None
        return os.path.join(main, rel)
    except Exception:  # noqa: BLE001
        return None


def fetch_photo(path, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return True
    twin = _main_twin(dest)
    if twin and os.path.exists(twin) and os.path.getsize(twin) > 0:
        os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
        shutil.copyfile(twin, dest)
        return True
    # A stored path starts with the owner's account id; public files hold it
    # with the id as a code (people.ref, 2026-10-19), so turn it back here.
    head, _, tail = str(path).partition("/")
    if people.is_ref(head):
        real = people.uid(head)
        if not real:
            print(f"  photo {path}: the account behind it is gone or unreadable")
            return False
        path = real + "/" + tail
    req = urllib.request.Request(f"{SUPA}/storage/v1/object/sightings/{path}", headers={
        "apikey": KEY, "Authorization": "Bearer " + KEY})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        print(f"  photo {path}: HTTP {e.code}")
        return False
    except Exception as e:
        print(f"  photo {path}: {e.__class__.__name__}")
        return False
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(dest, "wb") as fh:
        fh.write(data)
    if twin:
        try:
            os.makedirs(os.path.dirname(twin), exist_ok=True)
            with open(twin, "wb") as fh:
                fh.write(data)
        except OSError:
            pass
    return True


def read_all(path):
    """Every row of a query, a page at a time.

    PostgREST hands out at most 1,000 rows per request (Supabase's max-rows)
    and says nothing when it stops. On 2026-11-29 the sightings with a
    photograph passed 1,000; read oldest first, every new share fell off the
    end, the log read "1039 row(s), 1037 already handled, 0 new" (1,000 plus
    39 tips) and sixteen readers' trees sat unjudged for a night and a
    morning. So the query pages by offset until a page comes back short.
    """
    return supa(path) or []


def read_optional(path_fmt, cols, optional, label):
    """supa() over `cols`, dropping an OPTIONAL column the database lacks.

    A hand-applied migration can lag the code by days (girth_hugs did, and
    submissions.sign_photo does as this is written), and PostgREST refuses the
    WHOLE query over one unknown column. So the column the error names is
    dropped and the query tried again, once per optional column, and anything
    else is raised as before. Matching the NAME in the error matters: the tips
    query used to test for "photo" in the body, which "sign_photo" contains.
    """
    cols = list(cols)
    while True:
        try:
            return read_all(path_fmt % ",".join(cols))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""
            gone = [c for c in optional if c in cols and "does not exist" in body
                    and ("." + c + " ") in (body + " ")]
            if e.code != 400 or not gone:
                import io
                raise urllib.error.HTTPError(e.url, e.code, str(e), e.headers,
                                             io.BytesIO(body.encode("utf-8")))
            print(f"sightings inbox: {label}.{gone[0]} not migrated yet "
                  f"(supabase/PENDING.sql), reading without it")
            cols.remove(gone[0])


def sign_file(sid):
    """Where a row's sign photograph lands on disk, beside the tree's."""
    return os.path.join(OUT, f"{sid}-sign.jpg")


def fetch_sign(row):
    """Download the SIGN photograph, when the row has one, for a judge to READ.

    Hidde, 2026-09-24: a sign beside an old tree names its species, often its
    age and the tree itself, so it settles which trunk this is and it is the
    cheapest second source there is. It is EVIDENCE and never the tree's
    picture: nothing here or in sightings_publish.py ever publishes it.
    Returns the path relative to the repo, or None.
    """
    path = row.get("sign_photo")
    if not path:
        return None
    dest = sign_file(row["id"])
    return os.path.relpath(dest, ROOT) if fetch_photo(path, dest) else None


def fetch_extras(row):
    """Download the FURTHER photographs (up to three, 2026-09-26), for a judge.

    Evidence like the sign, and often the sign itself: the separate sign
    button became a "+ Add photo" tile. Published since 2026-11-26 by
    reader_extras.py, each with a verdict of its own. Returns repo-relative paths.
    """
    out = []
    for n, path in enumerate((row.get("extra_photos") or [])[:3], 1):
        dest = os.path.join(OUT, f"{row['id']}-extra-{n}.jpg")
        if fetch_photo(path, dest):
            out.append(os.path.relpath(dest, ROOT))
    return out


def fill_late_photo(lead, row, today, sign_file=None, extra_files=None):
    """Give an existing lead the photographs its row gained after it was filed.

    Returns True when the lead changed. A lead a judge held (or left) while it
    had no photograph is reopened, because the verdict was made without the
    one thing that decides a reader's tree: never judged blind (CLAUDE.md).
    A lead that already had a photograph, or a row that still has none, is
    left alone, and so is a lead that went live.
    """
    if lead.get("photo") or not row.get("photo"):
        return False
    if lead.get("published_as") or lead.get("status") == "published":
        return False
    lead["photo"] = coded_path(row.get("photo"))
    if row.get("user_id") and not lead.get("user_id"):
        lead["user_id"] = people.ref(row["user_id"])
    if row.get("sign_photo") and not lead.get("sign_photo"):
        lead["sign_photo"] = coded_path(row.get("sign_photo"))
        if sign_file:
            lead["sign_file"] = sign_file(row)
    if row.get("extra_photos") and not lead.get("extra_files") and extra_files:
        lead["extra_files"] = extra_files(row)
    if row.get("extra_photo_months") and not lead.get("extra_months"):
        lead["extra_months"] = row.get("extra_photo_months")
    if lead.get("taken_month") is None:
        lead["taken_month"] = taken_month(row)
    before = lead.get("status")
    if before not in (None, "lead"):
        lead["reopened"] = {"date": today, "was": before, "hold": lead.get("hold"),
                            "first_seen": lead.get("seen"),
                            "why": "its photographs arrived after the verdict"}
        lead.pop("hold", None)
        lead.pop("judged", None)
        lead["status"] = "lead"
        # Arrived again, as far as the judge is concerned: preflight's grace
        # for a lead nobody has judged yet counts from `seen`.
        lead["seen"] = today
    lead["why"] = ("photographs arrived %s, after the lead was filed without them; "
                   "judge it again with the pictures." % today)
    return True


_REGISTERS = None


def _corroborate(lat, lng):
    """The nearest register entry to a reader's tree, as a verdict and a hit."""
    global _REGISTERS
    if lat is None or lng is None:
        return None
    try:
        if _REGISTERS is None:
            _REGISTERS = corroborate.rows()
        hits = corroborate.nearest(lat, lng, _REGISTERS)
        tag, why = corroborate.verdict(hits)
        return {"verdict": tag, "why": why, "nearest": hits[:1]}
    except Exception:
        return None


def light(dest):
    """photo_light's numbers on a Mac; None where sips is missing (CI)."""
    try:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import photo_light  # noqa: E402
        s = photo_light.score(dest)
        return {"verdict": photo_light.verdict(s), **{k: round(v, 2) if isinstance(v, float) else v
                                                     for k, v in s.items()}}
    except Exception:
        return None


# WHICH ONES ARE WORTH THE DATABASE (2026-09-07, Hidde: "we need to figure out
# how to judge which ones are worth the database for all. dont just add all").
#
# The BAR was never the missing piece: the Cadiz standard in CLAUDE.md says
# what a publishable photograph looks like, and looking at the pixels before
# approving is the rule that does not bend. What was missing is an ORDER. Every
# photograph arrived in one flat list, each one costing the same minute of
# somebody's attention whether it closed a real gap or was the fourth picture
# of a tree that already has a good one.
#
# So each entry now carries what it is WORTH, which is a different question
# from whether it is any good, and only the first question can be answered
# mechanically:
#
#   closes a gap   the tree has no photograph at all. 2,000-odd of ours do not,
#                  so this is the whole reason the camera exists.
#   might beat it  the tree has one already. Worth a look only against what is
#                  there, per Hidde 2026-09-02: we use the reader's if it is
#                  better. Never a default swap.
#   check the tree the match came from distance rather than the app's own tree
#                  id. Two limes ten metres apart is the ordinary case, so the
#                  honest verdict here starts at `hold`.
#   poorly lit     photo_light says POOR. Bottom of the list, not deleted: the
#                  Weichselboom rule stands, and the only photograph of a tree
#                  still ships when it is the only one.
#
# None of this decides anything. It puts the twenty that matter above the two
# hundred that do not, so a viewing pass spends its judgement where judgement
# is the scarce thing.
def worth(entry):
    """A sort key and a plain sentence, in that order. Lower sorts first."""
    lit = (entry.get("light") or {}).get("verdict")
    poor = lit == "POOR"
    gap = entry.get("current_photo") in (None, "", "missing", "none")  # tree_index writes "none"
    far = entry.get("match") == "distance" and (entry.get("distance_m") or 0) > 20
    if gap and not poor:
        rank, why = (0, "closes a gap: this tree has no photograph at all")
    elif gap:
        rank, why = (3, "closes a gap, but poorly lit: only ship it if it is the only one")
    elif not poor:
        rank, why = (1, "the tree already has one: ship this only if it is better")
    else:
        rank, why = (4, "the tree already has one and this is poorly lit")
    if far:
        rank += 1
        why += f"; matched by distance at {int(entry.get('distance_m') or 0)} m, so check it is this trunk before approving"
    return rank, why


def merge_leads(leads):
    """One row per sighting_id, keeping whichever carries a human verdict."""
    boiler = "matches no tree we map"
    out, seen = [], {}
    for l in leads:
        sid = l.get("sighting_id")
        if not sid:
            out.append(l)
            continue
        if sid not in seen:
            seen[sid] = len(out)
            out.append(l)
            continue
        i = seen[sid]
        keep, drop = out[i], l
        why_keep = keep.get("why") or ""
        why_drop = drop.get("why") or ""
        if boiler in why_keep and why_drop and boiler not in why_drop:
            keep, drop = drop, keep
        merged = {**drop, **{k: v for k, v in keep.items() if v not in (None, "")}}
        merged["why"] = keep.get("why") or drop.get("why") or ""
        out[i] = merged
    return out


def open_leads():
    """Photographs of trees we do NOT map, still without a verdict.

    THE HOLE THIS CLOSES (2026-09-08). A sighting matching no tree we publish
    was written to data/leads/_sightings.json and marked done in the same
    breath, and nothing anywhere read that file: prepare.py and nightly.yml
    both look at the QUEUE, which by construction holds only photographs of
    trees we already have. So `--status` answered "0 photograph(s) waiting for
    a look" while five of Hidde's own Nara and Baarn photographs sat in the
    leads file that nobody opens. His words: "Hoe kan het dat die niet zijn
    bekeken? Dat moet dicht."

    A tree we do not map is the MORE interesting half of this inbox, not the
    less: a photograph of a tree we already have is at best a better picture,
    while this is a tree the map does not know about. It was the half being
    dropped.

    A lead counts as open until somebody writes a verdict into `why` that is
    not the boilerplate the inbox itself puts there. That is deliberately a
    low bar: "checked, one of dozens on this slope" closes it, and the point
    is that a human sentence exists at all.
    """
    doc = load(LEADS, {"leads": []})
    boiler = "matches no tree we map"
    out = []
    for l in doc.get("leads", []):
        if l.get("status") in ("published", "duplicate"):
            continue
        why = (l.get("why") or "")
        if why and boiler not in why:
            continue
        out.append(l)
    return out


def lead_file(sid):
    return os.path.join(OUT, f"{sid}.jpg")


def fetch_open_lead_photos():
    """Put every open lead's MAIN photograph on disk, every run.

    THE HOLE THIS CLOSES (2026-10-20). The loop in main() downloads a
    photograph only after a sighting matched a tree we map; one matching
    nothing was filed as a lead with its sign and extras fetched and the
    photograph itself left in the bucket. And out/ is gitignored, so even a
    file fetched once is gone on the next runner. A stranger's tree is never
    judged blind (CLAUDE.md), so the Freiburg beech (ed90210d) sat open through
    seven night runs, each logging "photograph not on this runner", until a
    session with the key fetched it by hand. Now the file is where the
    verdict needs it before any run reads the inbox. Returns how many it got.
    """
    if not KEY:
        return 0
    got = 0
    for l in open_leads():
        if l.get("mine") or not l.get("photo") or not l.get("sighting_id"):
            continue
        dest = lead_file(l["sighting_id"])
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            continue
        if fetch_photo(l["photo"], dest):
            got += 1
    return got


def judge():
    """One screen per pending user-added tree, so a manual check is minutes.

    Hidde, 2026-09-08, offered three ways to decide whether a tree nobody has
    written about deserves a page: wait for votes, wait for two different
    people to add the same tree, or "ik doe af en toe handmatige check".

    Measured the moment he said it, and the measurement picks the answer.
    EVERY sighting on file comes from ONE account and it is his own. Not too
    few to key a rule to: zero readers have added a tree. Both automatic rules
    need a population that does not exist, so the third is not the lesser
    option, it is the only one that works, and what it needs is not a
    threshold but a cheap look.

    THE TWO-PEOPLE RULE IS RECORDED HERE FOR WHEN IT CAN FIRE, so nobody
    re-derives it: two different accounts adding a tree within 30 metres of
    each other is the two-independent-sources bar restated for people instead
    of documents, and it is arithmetic we already hold the data for. Our own
    account never counts as one of the two. It stays switched off while the
    population is one.

    So this prints, per open lead: where it is, what the reader typed, the
    nearest tree we already publish, and what the registers and Wikipedia say.
    Everything needed to answer "is this worth a page" without opening five
    files, and nothing that answers it for you.
    """
    import corroborate as corr
    leads = open_leads()
    if not leads:
        print("nothing waiting: no reader-added tree is missing a verdict")
        return 0
    table = corr.rows()
    index = tree_index()
    print(f"{len(leads)} tree(s) somebody added that we have not decided on\n")
    for l in leads:
        lat, lng = l.get("latitude"), l.get("longitude")
        mine_tag = " [ours]" if l.get("mine") or ours.is_ours(l.get("user_id")) else ""
        guess = " (app's guess)" if app_named(l.get("name")) else ""
        print(f"  {str(l.get('sighting_id'))[:8]}{mine_tag}  {(l.get('name') or 'unnamed')[:44]}{guess}")
        if guess:
            print("      the 'near <place>' is the app's guess from the nearest place we map, "
                  "not the reader's word: the pin decides where it stands (BRIEF_READER_JUDGE.md)")
        if (l.get("note") or "").strip():
            print(f"      they wrote: {l['note'].strip()[:90]}")
        if l.get("girth_hugs"):
            print(f"      trunk: {HUGS.get(l['girth_hugs'], l['girth_hugs'])}")
        if l.get("sign_file"):
            print(f"      SIGN: {l['sign_file']}  (read it: species, age, name)")
        elif l.get("sign_photo"):
            print(f"      sign photographed, not downloaded yet: {l['sign_photo']}")
        if lat is None:
            print("      no coordinate, so nothing can be checked against it\n")
            continue
        print(f"      {lat:.5f}, {lng:.5f}   https://www.google.com/maps/search/{lat},{lng}")
        near = sorted(((metres(lat, lng, t["lat"], t["lng"]), i) for i, t in index.items()))[:1]
        if near:
            dist, tid = near[0]
            print(f"      nearest tree we publish: {tid} at {dist:.0f} m")
        tag, why = corr.verdict(corr.nearest(lat, lng, table, 100.0))
        print(f"      register: {tag.upper()} {why[:88]}")
        try:
            written = corr.wikipedia_trees_near(lat, lng, None)
        except Exception:
            written = []
        print("      written up: " + (", ".join(f"{t} ({lang}, {m} m)"
                                                for t, _q, m, lang in written)
                                      if written else "nobody has"))
        print()
    print("  A page needs evidence; adding never did. Leave it a lead and say so in")
    print("  its `why`, or research it to the normal bar and publish.")
    return 0


def status():
    q = load(QUEUE, {"queue": []}).get("queue", [])
    leads = open_leads()
    print(f"sightings inbox: {len(q)} photograph(s) waiting for a look, "
          f"{len(leads)} of a tree we do not map")
    for l in leads:
        where = (f"{l.get('latitude'):.4f},{l.get('longitude'):.4f}"
                 if l.get("latitude") is not None
                 else (f"no coordinate, place given: {l['near']}" if l.get("near")
                       else "no coordinate"))
        on_disk = os.path.exists(lead_file(l.get("sighting_id"))) if l.get("sighting_id") else False
        print(f"  {str(l.get('sighting_id'))[:8]}  NOT ON THE MAP  "
              f"{(l.get('name') or 'unnamed')[:34]}  {where}"
              + (f"  note: {l['note'].strip()[:40]}" if (l.get("note") or "").strip() else "")
              + ("  +sign" if l.get("sign_photo") else "")
              + (f"  photo: {os.path.relpath(lead_file(l['sighting_id']), ROOT)}" if on_disk
                 else "  photo: NOT ON DISK (run the inbox with the key, never judge blind)"))
    if leads:
        print("  ^ these need the normal bar, not a page. Check each with:")
        print("      python3 scripts/corroborate.py <lat> <lng> --country <country>")
        print("    then write a verdict into its `why` in data/leads/_sightings.json.")
    for e in q:
        print(f"  {e['sighting_id'][:8]}  {e.get('tree_id') or 'NO MATCH'}  "
              f"{(e.get('tree_name') or e.get('name') or '')[:40]}  "
              f"match={e['match']}  has_photo={e['current_photo']}  light={(e.get('light') or {}).get('verdict', 'unmeasured')}\n"
              f"      {e.get('worth', '')}"
              + (f"\n      SIGN: {e['sign_file']}" if e.get("sign_file") else ""))
    return 0



def promote_extra_photo(rows):
    """A sighting whose main photograph is empty but whose further photographs
    are not (the Tsagarada plane, submission 1414, 2026-11-22) was never read:
    the query asked for `photo` only, so no lead was written and the tree sat
    unjudged for two days. The first further photograph stands in as the main
    one; a row with neither is dropped."""
    out = []
    for r in rows:
        extras = [p for p in (r.get("extra_photos") or []) if p]
        if not r.get("photo"):
            if not extras:
                continue
            r = dict(r, photo=extras[0], extra_photos=extras[1:])
        out.append(r)
    return out


def tips_with_photographs():
    """Photographs sent with a TIP, shaped like sightings so nothing else changes.

    Added 2026-09-23 with the contribute form's photo field. The two cameras
    write to different tables for a reason that is not arbitrary: a photograph
    taken on a tree's own page knows which tree and where it stands, so it is a
    sighting; a photograph sent with a tip is about a tree we do not map, so
    there is no coordinate at all and a browser cannot invent one.

    They are converted here rather than read separately, because the whole of
    this file downstream is about looking at a photograph and deciding, and
    that judgement does not change with the table it arrived in. With no lat
    and no lng, match() returns none and the tip becomes a lead, which is
    exactly what a tree we do not map is.

    THE REASON THIS EXISTS AT ALL, and it is the day's own lesson: the form was
    given a photo field this morning, and a field nothing reads is the trap
    that had just cost us a contributor. He was told to look at his account and
    the account read the wrong table.
    """
    cols = ["id", "user_id", "kind", "city", "tree", "why", "girth_cm", "photo",
            "sign_photo", "extra_photos", "photo_month", "extra_photo_months", "created_at"]
    q = ("/rest/v1/submissions?select=%s"
         "&photo=not.is.null&kind=in.(tree,city)&order=created_at.asc,id.asc")
    try:
        # sign_photo is optional: it is in supabase/PENDING.sql until pasted.
        # NOTE a tip carrying ONLY a sign is not read, because the filter is
        # on photo; a sign alone is not a picture of the tree and the words
        # of such a tip reach Step 0b through the submissions table anyway.
        rows = read_optional(q, cols, ["sign_photo", "extra_photos", "photo_month", "extra_photo_months"], "submissions")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""
        if e.code == 400 and "photo" in body and "does not exist" in body:
            # supabase/submission-photos.sql is FOR HIDDE. Before the paste
            # there are no such rows to read, and saying so once is better than
            # a swallowed exception, which is how the girth column hid for two
            # days.
            print("sightings inbox: submissions.photo not migrated yet "
                  "(supabase/submission-photos.sql is FOR HIDDE), no tips read")
            return []
        print(f"sightings inbox: could not read tips (HTTPError: {str(e)[:80]})")
        return []
    except Exception as e:
        print(f"sightings inbox: could not read tips ({e.__class__.__name__}: {str(e)[:80]})")
        return []
    out = []
    for r in rows:
        out.append({
            "user_id": r.get("user_id"),
            # Stable and distinct from a sighting's uuid, so `done` can never
            # confuse the two.
            "id": "tip-%s" % r["id"],
            "tree_id": None,
            "name": (r.get("tree") or r.get("city") or "").strip(),
            "note": (r.get("why") or "").strip(),
            "species": None,
            "age": None,
            "girth_cm": r.get("girth_cm"),
            "lat": None,
            "lng": None,
            "photo": r.get("photo"),
            "sign_photo": r.get("sign_photo"),
            "extra_photos": r.get("extra_photos"),
            "shared": True,
            "status": "sent",
            # The moment it was SENT, kept for ordering and the digest; never
            # read as the photograph's date (photo_taken_at skips from_tip).
            "taken_at": r.get("created_at"),
            "updated_at": r.get("created_at"),
            # The photograph's own month, from the file (Hidde, 2026-11-19;
            # supabase/submission-photo-month.sql, optional until pasted).
            "photo_month": r.get("photo_month"),
            # One per extra photo, in order, None where the file had none.
            "extra_photo_months": r.get("extra_photo_months"),
            "from_tip": True,
            "city": (r.get("city") or "").strip(),
        })
    return out


def lost_lead(sid, outcome, lead_ids):
    """Marked `lead` while the leads file has no such lead: nobody can judge it,
    so the intake files it again (2026-12-14, cop_064: the mark was pushed, the
    lead was not, the judge failed, and the tree lay still for a day)."""
    return outcome == "lead" and str(sid).lower() not in {str(x).lower() for x in lead_ids}


def main():
    if "--status" in sys.argv:
        return status()
    if "--judge" in sys.argv:
        return judge()
    if not KEY:
        print("sightings inbox: SUPABASE_SERVICE_KEY absent, nothing read")
        return 0
    # girth_hugs was renamed onto this table in code on 2026-09-17 (commit
    # c52f380e) but the matching supabase/sightings.sql paste is still FOR
    # HIDDE: this project cannot run DDL against production, only he can
    # paste a migration into the SQL editor. Selecting a column that is not
    # there yet makes PostgREST 400 the WHOLE query, which silently emptied
    # every knock's reader-photo read (rung 1, the highest-priority item on
    # Step 0) for two days with nothing to show for it but a swallowed
    # exception. Try with it, and fall back without it the moment it is
    # actually the missing-column error, so the pipeline keeps working
    # before the paste and picks the field up for free the moment after.
    #
    # sign_photo (2026-09-24) takes the same path: optional, dropped if absent.
    select_cols = ["user_id", "id", "tree_id", "name", "note", "species", "age",
                   "girth_cm", "girth_hugs", "lat", "lng", "taken_at", "status",
                   "photo", "sign_photo", "extra_photos", "shared", "updated_at",
                   "taken_basis", "extra_photo_months", "location_basis"]
    query = ("/rest/v1/sightings?select=%s"
             "&or=(photo.not.is.null,extra_photos.not.is.null)&shared=eq.true&order=updated_at.asc,id.asc")
    try:
        rows = read_optional(query, select_cols,
                             ["girth_hugs", "sign_photo", "extra_photos",
                              "taken_basis", "extra_photo_months", "location_basis"], "sightings")
    except urllib.error.HTTPError as e:
        print(f"sightings inbox: could not read sightings (HTTPError: {str(e)[:80]})")
        return 0
    except Exception as e:
        print(f"sightings inbox: could not read sightings ({e.__class__.__name__}: {str(e)[:80]})")
        return 0
    rows = promote_extra_photo(rows)
    # AND THE PHOTOGRAPHS SENT WITH A TIP, which arrive in another table and
    # are the same job once they are on disk.
    tips = tips_with_photographs()
    if tips:
        print("sightings inbox: %d tip(s) carry a photograph" % len(tips))
    rows = list(rows) + tips
    try:
        profiles = {p["user_id"]: p.get("display_name") or ""
                    for p in (supa("/rest/v1/profiles?select=user_id,display_name") or [])}
    except Exception:
        profiles = {}

    processed = load(PROCESSED, {"_note": "sighting id -> what happened to the "
                                          "photograph a reader sent, so none is judged "
                                          "twice. Written by sightings_inbox.py and "
                                          "sightings_publish.py.", "done": {}})
    done = processed.setdefault("done", {})
    index = tree_index()
    # VOUCHED (Hidde, 2026-10-05: "ik vertrouw hem meer dan jou"). A sighting
    # he vouches for is reopened even when a run held or rejected it, and its
    # sender's id is learned so the next photograph from them carries the vouch.
    vouched = load(VOUCHED, {"sightings": {}, "users": {}})
    v_sight, v_user = vouched.setdefault("sightings", {}), vouched.setdefault("users", {})
    for row in rows:
        # Keyed by code (people.ref): this file is public (2026-10-19).
        if row["id"] in v_sight and row.get("user_id") and people.ref(row["user_id"]) not in v_user:
            v_user[people.ref(row["user_id"])] = v_sight[row["id"]]
    leads_doc = load(LEADS, {"_note": "Trees readers added through the app that match "
                                      "nothing we map. Leads for the normal pipeline, never "
                                      "an import: a page needs the bar every tree meets. "
                                      "The photograph sits in the private sightings bucket "
                                      "under the path recorded here; the display name is "
                                      "not recorded, because a lead is not a credit.",
                             "leads": []})
    lead_ids = {l.get("sighting_id") for l in leads_doc["leads"]}
    belongs = {l.get("sighting_id"): l.get("belongs_to") for l in leads_doc["leads"]
               if l.get("belongs_to") and l.get("status") != "published"}

    queue, new_leads, skipped, mine, rematched = [], 0, 0, 0, 0
    today = datetime.date.today().isoformat()
    unsure = unsure_sightings()
    for row in rows:
        sid = row["id"]
        # A LEAD IS RE-CHECKED AGAINST TODAY'S MAP (2026-09-08). Everything else
        # in `done` is a decision somebody made and it stands. `lead` is not a
        # decision, it is the ABSENCE of one: it means "no tree of ours was
        # near this" at the moment it was read. The map gains trees every
        # night, and that verdict never got to change its mind.
        #
        # Found by measuring Hidde's own Baarn photographs: three of them sit
        # 7, 17 and 21 metres from the Cantonspark Giant Sequoia and the
        # matcher pairs all three with it TODAY, at a radius of 30 m. They were
        # filed as "matches no tree we map" and marked done forever, before
        # that tree was there to match. His question was why nobody had ever
        # looked at them; this is half the answer and the reporting hole is the
        # other half.
        if sid in done:
            outcome = done[sid].get("outcome")
            # `ours` was never a verdict either, it was a category, and until
            # 2026-09-08 it meant the photograph was dropped rather than
            # judged. Reopening them is the whole point: fourteen of Hidde's
            # own were sitting behind it, including three within 21 metres of a
            # tree we publish. A real verdict (published, held, duplicate)
            # still stands, and so does a lead the map has not caught up with.
            reopen = (outcome == "ours"
                      or lost_lead(sid, outcome, lead_ids)
                      or (outcome == "lead" and sid.lower() not in unsure
                          and match(row, index)[0] is not None)
                      # A lead filed before its photographs reached the row
                      # (2026-12-07, fill_late_photo below).
                      or (outcome == "lead" and sid in belongs)
                      or (outcome == "lead" and row.get("photo")
                          and any(l.get("sighting_id") == sid and not l.get("photo")
                                  for l in leads_doc["leads"]))
                      # Hidde said it is this tree (ask_hidde.py --answer ... --yes).
                      or (outcome == "held" and sid in ask_hidde.said_yes())
                      # Held on its location, and a photograph from the same spot
                      # has since shown our trunk (2026-12-24, Chiang Mai).
                      or (outcome == "held" and str(done[sid].get("reason") or "").startswith("doubt_location")
                          and sightings_publish.seen_here({"sighting_id": sid, "tree_id": done[sid].get("tree_id"),
                                                               "latitude": row.get("lat"), "longitude": row.get("lng")}, done))
                      or (outcome in ("held", "rejected")
                          and (sid in v_sight or people.ref(row.get("user_id")) in v_user)))
            if not reopen:
                skipped += 1
                continue
            del done[sid]
            rematched += 1
        # OUR OWN PHOTOGRAPHS ARE NOT CONTRIBUTIONS (2026-09-07). Hidde spent a
        # day testing in Nara and photographed a great deal: "i was testing so
        # fotographed a lot but we need to figure out how to judge which ones
        # are worth the database for all. dont just add all." Every one of them
        # was heading for this queue as a reader's gift and for the leads file
        # as supply, and one had already been published with a note calling him
        # a reader. Ours are recorded as handled and go no further; they are
        # still in the database and on his own phone, so nothing is lost, and
        # any of them can be published deliberately rather than by default.
        #
        # WHICH IS WHAT THIS LINE FAILED TO DO UNTIL 2026-09-08. "Go no further"
        # was implemented as `continue`, so ours landed in no queue and no leads
        # file and appeared in no report: there was no way to publish one
        # deliberately because there was no way to SEE one. Hidde photographed
        # fourteen trees, asked whether we had taken the sequoia photograph, and
        # the answer was no, because nothing had ever put it in front of anybody.
        #
        # "Ours" is a statement about CREDIT and about counting, not about
        # quality. A photograph is a photograph: it may be the only one of that
        # trunk, or better than the one on the page. So it goes in the queue
        # like any other, carrying `mine`, and everything that flag protects
        # stays protected: it is never auto-published, never credited, and never
        # counted as a contribution in the digest's signup table.
        is_mine = ours.is_ours(row.get("user_id"))
        if is_mine:
            mine += 1
        tid, how, dist = match(row, index)
        # A JUDGE CAN SAY WHICH OF OUR TREES A LEAD IS (2026-12-07, the
        # Bentley Priory yews: the same reader's same trees as lon_057, sent
        # 40 m from its pin, past MATCH_M). `belongs_to` on the lead, a tree
        # id, sends the photograph to that tree's queue instead.
        bt = belongs.get(sid)
        if bt and bt in index:
            tid, how, dist = bt, "belongs_to (a judge said so)", None
        among = unsure.get(sid.lower())
        if among is not None and not bt:
            # One route: an unsure photograph is a lead, never a queue entry
            # for the first tree on the app's list (see unsure_sightings).
            tid = None
        if tid is None:
            if sid not in lead_ids:
                leads_doc["leads"].append({
                    "sighting_id": sid, "user_id": people.ref(row["user_id"]), "mine": is_mine,
                    # Not the app's guess: an unsure photograph carries the
                    # first candidate's name, which read as a claim.
                    "name": "" if among is not None else (row.get("name") or ""),
                    "unsure_among": among,
                    "species": row.get("species"),
                    "age": row.get("age"), "girth_cm": row.get("girth_cm"),
                    # THE TRUNK, in adult hugs, as they answered it (2026-09-11).
                    # Worth more on a lead than anything else the form collects:
                    # girth is the one field scripts/ages.py can turn into an
                    # age, and a reader standing at the tree is the only person
                    # who can give it. Kept raw; ages.py owns the conversion.
                    #
                    # Beside girth_cm rather than instead of it: that one is a
                    # measurement typed against a tree we already map, this is
                    # what somebody answers while adding one we do not.
                    "girth_hugs": row.get("girth_hugs"),
                    "note": (row.get("note") or "")[:500],
                    "latitude": row.get("lat"), "longitude": row.get("lng"),
                    # device | photo | placed | None: only the first two are a
                    # GPS fix (location_kind above, Hidde 2026-11-20).
                    "location_kind": None if row.get("from_tip") else row.get("location_basis") or location_kind(sid),
                    # THE PLACE THEY TYPED, for a tip with no coordinate
                    # (2026-11-16: the Akaroa totara and the Kaštel Štafilić
                    # olive sat as "no coordinate or place name" for a day
                    # because the form's city field never reached this row).
                    # judgement.py reads it as `near`.
                    "near": (row.get("city") or "").strip() or None,
                    # No taken_at: this file is public, and the time a reader
                    # stood somewhere stays in Supabase (2026-10-19 audit).
                    # The MONTH does come (Hidde, 2026-11-19): the page shows
                    # it anyway as the season the photo is filed under, and a
                    # hand-built tree copies it into photo.taken_month.
                    "taken_month": taken_month(row),
                    # Coded: a storage path starts with the account id and
                    # this file is public (qa's reader-traces check stopped
                    # the 2026-11-15 deploy on four of these). fetch_photo
                    # turns the code back when it downloads.
                    "photo": coded_path(row.get("photo")),
                    # THE SIGN beside it, when they photographed one: the
                    # cheapest second source a lead can have. Downloaded so a
                    # judge can read it; evidence only, never published.
                    "sign_photo": coded_path(row.get("sign_photo")),
                    "sign_file": fetch_sign(row),
                    "extra_files": fetch_extras(row),
                    # Month per extra file, same order (a tip's form reads them
                    # from each file since 2026-11-20, the apps send the same
                    # array on the sightings row); None when unknown.
                    "extra_months": row.get("extra_photo_months"),
                    "nearest_published_m": dist,
                    # HAS ANYBODY OFFICIAL ALREADY SAID THIS IS REMARKABLE
                    # (2026-09-07, Hidde: "in the end we want trees people find
                    # worth the visit not all trees database. so how do we check
                    # that"). Judgement stays judgement; this is the half a
                    # script can do, against 59,000 register rows a state body
                    # already designated. A match is not a pass and no match is
                    # not a refusal: it decides which leads are worth a minute
                    # first.
                    "register": _corroborate(row.get("lat"), row.get("lng")),
                    "status": "lead",
                    "why": ("sent by a reader who was not sure which tree it is; judged as a "
                            "new tree unless the photograph shows one of ours (it then "
                            "matches no tree we map until a judge says so)."
                            if among is not None else
                            "added by a reader through the app; matches no tree we map. "
                            "Verify to the normal bar before it gets a page."),
                    "seen": today,
                })
                new_leads += 1
            else:
                # THE PHOTOGRAPH CAN ARRIVE AFTER THE LEAD (2026-12-07, the
                # Bentley Priory yews): the app sent the row first and its four
                # photographs a day later, a judge had held the photo-less lead
                # not_special, and this branch skipped the row because the lead
                # existed, so the photographs never reached it. Hidde: "there
                # is a photo ?? wtf".
                for l in leads_doc["leads"]:
                    if l.get("sighting_id") == sid and fill_late_photo(
                            l, row, today, sign_file=fetch_sign, extra_files=fetch_extras):
                        new_leads += 1
            done[sid] = {"outcome": "lead", "date": today}
            continue
        t = index[tid]
        dest = os.path.join(OUT, f"{sid}.jpg")
        if not fetch_photo(row["photo"], dest):
            continue
        queue.append({
            # A code, and no name: this queue file is public (2026-10-19).
            "sighting_id": sid, "user_id": people.ref(row["user_id"]),
            "tree_id": tid, "city_slug": t["slug"], "city": t["city"], "tree_name": t["name"],
            "match": how, "distance_m": dist, "mine": is_mine,
            # device | photo | placed | None (older builds): "placed" is a finger or
            # our own pin echoed back, no evidence of where the camera stood.
            "location_kind": row.get("location_basis"),
            "current_photo": t["photo_status"], "current_source": t["photo_source"],
            # The tree as WE describe it, for the species and description
            # check. `species` below is the reader's own, optional, and often
            # empty; it is a hint and never the thing checked against.
            "tree_species": t.get("species"), "recognise": t.get("recognise"),
            "tree_girth_cm": t.get("girth_cm"),
            "tree_height_m": t.get("height_m"), "story": t.get("story"),
            "name": row.get("name") or "", "species": row.get("species"),
            # A reader's measurement of a tree we map. Where our tree carries
            # no girth_cm it is a candidate for it, stated as a reader's
            # measurement in verify_notes, never as a register figure.
            "girth_cm": row.get("girth_cm"),
            "girth_hugs": row.get("girth_hugs"),
            "note": (row.get("note") or "")[:300],
            # The day only: the queue file is public (2026-10-19 audit).
            # Only the photograph's own date (photo_taken_at): an upload moment
            # would file a summer picture under the season it was sent in.
            # Coded like the lead file's paths (2026-11-20 audit: this file is
            # public too); fetch_photo turns a code back when it downloads.
            "taken_at": (photo_taken_at(row) or "")[:10] or None, "photo_path": coded_path(row["photo"]),
            # Long edge in pixels, measured from the file (photo_size.py,
            # 2026-12-06): under 1000 is flagged for a look at who took it.
            "long_edge": photo_size.long_edge(dest),
            # The reader's own age for the tree, kept as the lead does (it
            # was dropped here; an age a reader gives is a basis, CLAUDE.md
            # "Verify", 2026-10-15).
            "age": row.get("age"),
            # The sign, for READING (species, age, which tree), never for the
            # page: sightings_publish.py publishes photo_path and nothing else.
            "sign_path": coded_path(row.get("sign_photo")), "sign_file": fetch_sign(row),
            "extra_files": fetch_extras(row),
            # Their months, so reader_extras.py files each extra by season.
            "extra_months": row.get("extra_photo_months"),
            # The row's coordinate (2026-09-11), kept for a tree picked from the
            # list too, not only for a lead. CAUTION: until the app records the
            # phone's own fix on that path, CollectSheet writes OUR pin here
            # (t.lat, t.lng), which is why every app match reads distance 0.
            # Kyoto's kyo_016 photograph was the wrong tree and nobody could
            # say where it was taken, for exactly that reason.
            "latitude": row.get("lat"), "longitude": row.get("lng"),
            "file": os.path.relpath(dest, ROOT),
            "light": light(dest),
            "vouched": v_sight.get(sid) or v_user.get(people.ref(row["user_id"])),
        })
        queue[-1]["rank"], queue[-1]["worth"] = worth(queue[-1])
    queue.sort(key=lambda e: (e["rank"], -(e.get("distance_m") or 0)))

    save(QUEUE, {"_note": "Photographs readers sent through the app, matched to a tree "
                          "we map, waiting for a viewing pass. Judge with the photo-judge "
                          "agent and apply with scripts/sightings_publish.py. Rebuilt on "
                          "every knock from the rows without a verdict.",
                 "written": today, "queue": queue})
    save(PROCESSED, processed)
    save(VOUCHED, vouched)
    # SELF-HEALING DEDUPE. The guard above is `sid not in lead_ids`, which only
    # works on rows that carry a sighting_id, and older ones did not: on
    # 2026-09-08 six of fourteen leads were second copies of a photograph
    # already in the file, so the count of what still needs looking at was
    # wrong in the direction that hides work. Merging on write costs nothing
    # and fixes the file the first time anything touches it. The row carrying a
    # real verdict wins, because that is the one somebody wrote by hand.
    leads_doc["leads"] = merge_leads(leads_doc["leads"])
    if new_leads:
        save(LEADS, leads_doc)
    fetched = fetch_open_lead_photos()
    if fetched:
        print(f"sightings inbox: {fetched} open lead photograph(s) downloaded to {os.path.relpath(OUT, ROOT)}/")
    print(f"sightings inbox: {len(rows)} row(s) with a photograph, {skipped} already handled, "
          f"{mine} ours, {len(queue)} queued for a look, "
          + (f"{rematched} lead(s) the map has since caught up with, " if rematched else "")
          + f"{new_leads} new lead(s) for trees we do not map")
    for e in queue:
        print(f"  {e['sighting_id'][:8]}  {e['tree_id']}  {e['tree_name'][:40]}  "
              f"match={e['match']}{'' if e['distance_m'] is None else ' ' + str(e['distance_m']) + 'm'}  "
              f"has_photo={e['current_photo']}  light={(e.get('light') or {}).get('verdict', 'unmeasured')}"
              + ("  +sign" if e.get("sign_file") else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
