#!/usr/bin/env python3
"""A tree somebody sends through the website's form becomes a tree on their account.

Bruce, Melbourne, 2026-12-04: he has Android, so he added five trees through
the website's form, and could change none of them: "there is no access via
three dots. In fact there are no dots. And some of the trees don't have an
image." The app saves a tree on your account (a row in `sightings`) and
everything since (My trees with your photograph, Edit tree, Pending, the
reader judge's edits, First find) reads that row. The form wrote only to the
postbox (`submissions`), which nothing on your account could change. Hidde,
same day, on the design in drafts/design-2026-12-04-edit-own-tree: "bouw het".

So this gives every tree sent through the form, by somebody with an account,
a row of its own on that account, the same row the app would have written:

  id          form_sighting(submission id), "f0f0f0f0-0000-4000-8000-" and the
              number in twelve digits (my-trees-js.ts writes the same rule, to
              leave the form row out of the "sent" lane once the tree is a tile)
  photo       the form's photographs, which already sit in the sender's own
              folder of the private sightings bucket (contribute.astro)
  live tree   tree_id and status "published", our name, species, age, girth
              and pin, and their words as the note; the tree in data/cities/
              gets `found_by_reader.account_row` = this id, which
              sightings_link.py, reader_edits.py and reader_extras.py read
              beside `sighting_id`, so the tree page shows its finder the ⋯
              and an edit reaches the reader judge
  not yet     status "sent" (or "checking" once we answered it), their own
              words, and the pin they typed, when they typed one we can read;
              a form tree with no readable pin waits until it has one

A row is written once and never overwritten: after that it is theirs, and
their edits go through the reader judge like any app tree's. Each new id goes
into data/sightings-processed.json as `form_tip`, so the sightings inbox and
reader_poll.py never judge it a second time, and the tip's photo verdicts in
data/reader-extras.json are copied to it, so nothing is published twice.

Several rows for one tree (somebody correcting their tip by sending it again)
make one tree, as the "sent" lane already shows them: the live one if one is
live, else the newest.

    python3 scripts/form_trees.py            what it would do (default)
    python3 scripts/form_trees.py --apply    write the rows and the files

Runs at every knock beside sightings_link.py. Needs SUPABASE_SERVICE_KEY (or
~/.ancienttrees-supabase.env); without it, it says so and does nothing.
"""
import datetime
import glob
import json
import math
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
PROCESSED = os.path.join(ROOT, "data", "sightings-processed.json")
EXTRAS = os.path.join(ROOT, "data", "reader-extras.json")
PREFIX = "f0f0f0f0-0000-4000-8000-"


def form_sighting(sub_id):
    """The account row a form tree becomes. my-trees-js.ts formSighting() is the twin."""
    return PREFIX + "%012d" % int(sub_id)


def tip_of(sid):
    """The submission a form row came from, or None."""
    s = str(sid or "").lower()
    return int(s[len(PREFIX):]) if s.startswith(PREFIX) and s[len(PREFIX):].isdigit() else None


# ---- reading a pin out of what they typed --------------------------------

_PAIR = re.compile(r"(-?\d{1,3}\.\d{3,})\s*[,; ]\s*(-?\d{1,3}\.\d{3,})")
_AT = re.compile(r"@(-?\d{1,3}\.\d+),(-?\d{1,3}\.\d+)")
_3D = re.compile(r"!3d(-?\d{1,3}\.\d+)!4d(-?\d{1,3}\.\d+)")


def typed_pin(text):
    """(lat, lng) from what somebody typed: "52.1, 5.3", a Google Maps link. Else None."""
    t = str(text or "")
    for rx in (_3D, _AT, _PAIR):
        m = rx.search(t)
        if m:
            lat, lng = float(m.group(1)), float(m.group(2))
            if -90 <= lat <= 90 and -180 <= lng <= 180 and not (lat == 0 and lng == 0):
                return lat, lng
    return None


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def place_centres():
    """lower-case place name -> (lat, lng), the mean of its trees, from data/cities/."""
    out = {}
    for fp in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        try:
            c = json.load(open(fp, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        pts = [(t["location"]["latitude"], t["location"]["longitude"]) for t in c.get("trees") or []
               if isinstance((t.get("location") or {}).get("latitude"), (int, float))
               and isinstance((t.get("location") or {}).get("longitude"), (int, float))]
        if pts and c.get("city"):
            out[c["city"].lower()] = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    return out


def sane_pin(pin, city, centres):
    """The pin, its sign mended when a dropped minus put it on the wrong side of
    the world (Bruce typed "37.830660,144.980384" for Melbourne), or None when
    it lies nowhere near the place they named. A place we do not map is taken
    on their word."""
    if not pin:
        return None
    name = str(city or "").split(",")[0].strip().lower()
    centre = centres.get(name)
    if not centre:
        return pin
    for cand in (pin, (-pin[0], pin[1]), (pin[0], -pin[1]), (-pin[0], -pin[1])):
        if km(cand, centre) <= 150:
            return cand
    return None


# ---- what we publish ------------------------------------------------------

def live_tips():
    """tip submission id -> (city slug, tree dict) for every tree a form tip became."""
    out = {}
    for fp in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        try:
            c = json.load(open(fp, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        slug = os.path.basename(fp)[:-5]
        for t in c.get("trees") or []:
            sid = str((t.get("found_by_reader") or {}).get("sighting_id") or "")
            if sid.startswith("tip-") and sid[4:].isdigit():
                out[int(sid[4:])] = (slug, t)
    return out


def split_name(text):
    """"Moreton Bay Fig, Ficus macrophylla" -> ("Moreton Bay Fig", "Moreton Bay Fig (Ficus macrophylla)")."""
    t = re.sub(r"\s+", " ", str(text or "")).strip()
    m = re.match(r"^([^,(]+?)\s*[,(]\s*([A-Z][a-z]+ [a-z][a-z.\- ]+?)\)?$", t)
    if m:
        common, latin = m.group(1).strip(), m.group(2).strip()
        return common[:120], ("%s (%s)" % (common, latin))[:120]
    return t[:120], None


def short_age(t):
    a = str(t.get("age_estimate") or "").strip()
    return a if a and len(a) <= 60 else None


def group_key(sub, pin=None):
    """Who, what and where: two Bunya Pines of one reader are two trees, the
    same oak sent again is one."""
    where = "%.3f,%.3f" % pin if pin else ""
    return "%s|%s|%s|%s" % (sub.get("user_id"), re.sub(r"[^a-z0-9]", "", str(sub.get("tree") or "").lower()),
                            re.sub(r"[^a-z0-9]", "", str(sub.get("city") or "").split(",")[0].lower()), where)


def plan(subs, live, centres):
    """[(submission, row)] to write: every live tip, and of the rest one per
    tree (the newest), never one that repeats a live tip."""
    out, live_keys, groups = [], set(), {}
    for s in subs:
        t = live.get(int(s["id"]))
        if t:
            row = row_for(s, t, centres)
            if row:
                out.append((s, row))
            live_keys.add(group_key(s))
            live_keys.add(group_key(s, (row or {}).get("lat") and (round(row["lat"], 3), round(row["lng"], 3))))
    for s in subs:
        if int(s["id"]) in live:
            continue
        pin = sane_pin(typed_pin(s.get("location_hint")), s.get("city"), centres)
        if group_key(s) in live_keys or (pin and group_key(s, (round(pin[0], 3), round(pin[1], 3))) in live_keys):
            continue
        groups.setdefault(group_key(s, pin and (round(pin[0], 3), round(pin[1], 3))), []).append(s)
    for g in groups.values():
        g.sort(key=lambda s: s.get("created_at") or "", reverse=True)
        row = row_for(g[0], None, centres)
        if row:
            out.append((g[0], row))
    return out


def row_for(sub, live, centres):
    sid = form_sighting(sub["id"])
    when = sub.get("created_at") or datetime.datetime.now(datetime.timezone.utc).isoformat()
    row = {"id": sid, "user_id": sub["user_id"], "shared": True, "client": "web",
           "note": (sub.get("why") or "").strip()[:2000], "taken_at": when, "updated_at": when,
           "photo": sub.get("photo") or None}
    ex = [p for p in (sub.get("extra_photos") or []) if p][:3]
    if ex:
        row["extra_photos"] = ex
        if any(sub.get("extra_photo_months") or []):
            row["extra_photo_months"] = list(sub.get("extra_photo_months"))[:len(ex)]
    if not row["photo"] and ex:  # the first photograph is the tree's
        row["photo"] = ex[0]
        row["extra_photos"] = ex[1:] or None
    if live:
        slug, t = live
        loc = t.get("location") or {}
        row.update({"tree_id": t["id"], "status": "published", "name": (t.get("name") or "")[:120],
                    "species": (t.get("species") or None), "age": short_age(t),
                    "girth_cm": t.get("girth_cm") or sub.get("girth_cm") or None,
                    "lat": loc.get("latitude"), "lng": loc.get("longitude")})
        if row["species"]:
            row["species"] = row["species"][:120]
        return row if isinstance(row["lat"], (int, float)) else None
    if sub.get("outcome") == "changed":
        return None  # answered as a change to something else, or a tree since retired
    pin = sane_pin(typed_pin(sub.get("location_hint")), sub.get("city"), centres)
    if not pin:
        return None
    name, species = split_name(sub.get("tree"))
    row.update({"tree_id": None, "status": "checking" if sub.get("outcome") else "sent",
                "name": name, "species": species, "girth_cm": sub.get("girth_cm") or None,
                "lat": round(pin[0], 6), "lng": round(pin[1], 6)})
    return row


# ---- the files beside it --------------------------------------------------

def mark_tree(slug, tree_id, tip, sid):
    """found_by_reader.account_row on the tree, written into the file's own text
    so nothing else in it moves."""
    fp = os.path.join(ROOT, "data", "cities", slug + ".json")
    raw = open(fp, encoding="utf-8").read()
    rx = re.compile(r'("found_by_reader":\s*\{[^{}]*?)("sighting_id":\s*"tip-%d")' % tip)
    m = rx.search(raw)
    if not m or '"account_row"' in raw[m.start():raw.find("}", m.end())]:
        return False
    line_start = raw.rfind("\n", 0, m.start(2)) + 1
    indent = raw[line_start:m.start(2)]
    sep = ",\n" + indent if indent.strip() == "" else ", "
    raw = raw[:m.end(2)] + sep + '"account_row": "%s"' % sid + raw[m.end(2):]
    json.loads(raw)
    with open(fp, "w", encoding="utf-8") as fh:
        fh.write(raw)
    return True


def load(path, default):
    try:
        return json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        return default


def save(path, doc):
    raw = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    indent = 1 if raw.startswith("{\n \"") else 2
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=indent)
        fh.write("\n")


# ---- Supabase -------------------------------------------------------------

def key():
    k = os.environ.get("SUPABASE_SERVICE_KEY")
    if k:
        return k
    import inbox
    return inbox.load_key()


def req(path, k, method="GET", body=None, prefer=None):
    import supa_page
    if method == "GET" and supa_page.wants_paging(path):
        return supa_page.read_all(lambda p: req(p, k), path)
    h = {"apikey": k, "Authorization": "Bearer " + k, "Content-Type": "application/json"}
    if prefer:
        h["Prefer"] = prefer
    r = urllib.request.Request(SUPA + path, method=method, headers=h,
                               data=json.dumps(body).encode() if body is not None else None)
    with urllib.request.urlopen(r, timeout=40) as resp:
        raw = resp.read()
    return json.loads(raw) if raw else None


def form_subs(k):
    import ours
    rows = req("/rest/v1/submissions?select=id,user_id,kind,city,tree,location_hint,why,girth_cm,photo,"
               "extra_photos,extra_photo_months,outcome,created_at,page&kind=eq.tree&user_id=not.is.null"
               "&order=id.asc", k) or []
    return [r for r in rows if not str(r.get("page") or "").startswith(("app", "mail"))
            and not ours.is_ours(r.get("user_id"))]


def main(argv):
    apply = "--apply" in argv
    k = key()
    if not k:
        print("form_trees: no SUPABASE_SERVICE_KEY, nothing read")
        return 0
    live = live_tips()
    todo = plan(form_subs(k), live, place_centres())
    if not todo:
        print("form_trees: no form trees")
        return 0
    ids = [r["id"] for _, r in todo]
    have = {}
    for i in range(0, len(ids), 80):
        for r in req("/rest/v1/sightings?select=id,tree_id,status&id=in.(%s)" % ",".join(ids[i:i + 80]), k) or []:
            have[r["id"]] = r
    processed = load(PROCESSED, {"done": {}})
    done = processed.setdefault("done", {})
    ledger = load(EXTRAS, {"sightings": {}})
    today = datetime.date.today().isoformat()
    made = linked = marked = failed = 0
    for sub, row in todo:
        sid = row["id"]
        tip = int(sub["id"])
        old = have.get(sid)
        if old is None:
            print("  %s tip %d: %s %s (%s)%s" % ("new" if apply else "would make", tip, row["status"],
                                                 row.get("tree_id") or "-", row["name"][:40], "" if apply else " (dry)"))
            if apply:
                try:
                    req("/rest/v1/sightings", k, "POST", row, "return=minimal")
                    made += 1
                except urllib.error.HTTPError as e:
                    failed += 1
                    print("    refused (HTTP %s): %s" % (e.code, e.read().decode("utf-8", "replace")[:160]))
                    continue
        elif row.get("tree_id") and (old.get("tree_id") != row["tree_id"] or old.get("status") != "published"):
            # It went live since: linked, and nothing else of theirs touched.
            print("  link tip %d -> %s%s" % (tip, row["tree_id"], "" if apply else " (dry)"))
            if apply:
                req("/rest/v1/sightings?id=eq.%s" % sid, k, "PATCH",
                    {"tree_id": row["tree_id"], "status": "published",
                     "updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat()})
                linked += 1
        if not apply:
            continue
        done.setdefault(sid, {"outcome": "form_tip", "tip": tip, "date": today})
        led = ledger.setdefault("sightings", {})
        if "tip-%d" % tip in led and sid not in led:
            led[sid] = json.loads(json.dumps(led["tip-%d" % tip]))
        if row.get("tree_id"):
            slug, t = live[tip]
            if mark_tree(slug, t["id"], tip, sid):
                marked += 1
    if apply:
        save(PROCESSED, processed)
        save(EXTRAS, ledger)
    print("form_trees: %d form tree(s); %d made, %d linked, %d trees marked, %d refused%s"
          % (len(todo), made, linked, marked, failed, "" if apply else " (dry, --apply writes)"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
