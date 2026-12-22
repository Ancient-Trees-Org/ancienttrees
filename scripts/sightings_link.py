#!/usr/bin/env python3
"""Link every reader sighting to the published tree it became.

Hidde, 2026-10-02, with a screenshot of the app showing the same camphor
twice: "why am I seeing this tree twice". His own sighting ("A tree near
Fukuoka", status sent) had been published by a session as fuk_016, the Camphor
of Oimatsu Tenjin Shrine, with the sighting's photograph as the tree's lead,
and nothing told the sighting row. The app draws a sighting with no tree_id as
"your tree" beside the catalogue, so one tree wore two cards.

The city file knows the answer: a contributor photograph carries the
`sighting_id` it came from. This walks every such photograph, lead or extra,
and PATCHes the sighting row to `tree_id = <tree>` and `status = published`
where either differs. Idempotent; runs on every knock beside photo_takedown.py;
without SUPABASE_SERVICE_KEY it prints what it would do and changes nothing.

    python3 scripts/sightings_link.py [--dry]
"""
import datetime
import glob
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
KEY = os.environ.get("SUPABASE_SERVICE_KEY")


def _req(path, method="GET", body=None):
    import supa_page  # a table read pages past Supabase's 1,000 cap (2026-11-30)
    if supa_page.wants_paging(path, method):
        return supa_page.read_all(lambda p: _req(p, method, body), path)
    headers = {"apikey": KEY, "Authorization": "Bearer " + KEY,
               "Content-Type": "application/json", "Prefer": "return=representation"}
    req = urllib.request.Request(SUPA + path, method=method, headers=headers,
                                 data=json.dumps(body).encode() if body is not None else None)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    return json.loads(raw) if raw else None


def wanted():
    """{sighting_id: tree_id} from every contributor photograph on a page."""
    out = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "data", "cities", "*.json"))):
        with open(path, encoding="utf-8") as fh:
            city = json.load(fh)
        for t in city.get("trees") or []:
            # The sighting a reader's tree grew from is linked even when its
            # photograph is not on the page (Damien's Glynburn Road gum,
            # 2026-11-16: an archive print we did not use, so the row kept
            # tree_id null, showed beside the tree as his own and never got
            # Approved on his profile).
            for found in reader_rows(t):
                out.setdefault(found, t["id"])
            shots = [t.get("photo") or {}] + [p for p in (t.get("photos") or []) if p]
            for p in shots:
                sid = sighting_row_id(p.get("sighting_id"))
                if p.get("source") == "contributor" and sid:
                    out.setdefault(sid, t["id"])
    # A sighting folded into a live tree (the same tree sent twice, or a photo
    # we read but did not put on the page) carries `published_as` in the lead
    # file and no photograph on the page, so it kept status "sent" and its
    # reader saw it as still waiting (Hidde, 2026-12-07, the Queen White Oak
    # in Glenmoore: "why was this tree not added?"; 12 rows that day).
    live = set()
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        slug = os.path.basename(path)[:-5]
        with open(path, encoding="utf-8") as fh:
            live.update(slug + "/" + (t.get("id") or "") for t in json.load(fh).get("trees") or [])
    lead_path = os.path.join(ROOT, "data", "leads", "_sightings.json")
    if os.path.exists(lead_path):
        with open(lead_path, encoding="utf-8") as fh:
            leads = json.load(fh)
        for lead in leads if isinstance(leads, list) else leads.get("leads", []):
            sid = sighting_row_id(lead.get("sighting_id"))
            where = lead.get("published_as") or ""
            if sid and where in live:
                out.setdefault(sid, where.split("/", 1)[1])
    return out


def reader_rows(t):
    """The rows on its finder's account a reader-found tree grew from: the app's
    sighting, and the row a website form tip became (`account_row`, written by
    scripts/form_trees.py since 2026-12-04, Bruce: "there are no dots")."""
    f = t.get("found_by_reader") or {}
    out = []
    for v in (f.get("sighting_id"), f.get("account_row")):
        sid = sighting_row_id(v)
        if sid and sid not in out:
            out.append(sid)
    return out


UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")


def sighting_row_id(sid):
    """The sightings row a photograph's sighting_id names, or None. A mailed
    tip ("tip-692") has no row, and a second frame from one sighting carries
    "<uuid>-extra-1": its row is the uuid. Either one in an id=in.() list made
    the whole query a 400, so from the first of them (2026-11) no reader's new
    tree was linked and none reached New from visitors (found 2026-11-15)."""
    m = UUID.match(str(sid or "").lower())
    return m.group(0) if m else None


def main(argv):
    dry = "--dry" in argv or not KEY
    want = wanted()
    if not want:
        print("sightings_link: no contributor photographs on any page")
        return 0
    if not KEY:
        print(f"sightings_link (dry, no SUPABASE_SERVICE_KEY): {len(want)} photograph(s) would be checked")
        return 0
    # In batches: 720 ids in one id=in.() made the request too long and
    # Supabase answered 400, so from 2026-11 no reader's new tree reached New
    # from visitors (found 2026-11-26, the seven trees of 11-25).
    keys, rows = list(want), []
    for i in range(0, len(keys), 100):
        ids = ",".join(keys[i:i + 100])
        rows += _req(f"/rest/v1/sightings?select=id,tree_id,status&id=in.({ids})") or []
    fixed = 0
    for r in rows:
        tree = want.get(r["id"])
        if not tree:
            continue
        if r.get("tree_id") == tree and r.get("status") == "published":
            continue
        print(f"  {r['id'][:8]}: tree_id {r.get('tree_id')!r} -> {tree!r}, status {r.get('status')!r} -> 'published'"
              + (" (dry)" if dry else ""))
        if not dry:
            q = urllib.parse.urlencode({"id": f"eq.{r['id']}"})
            # updated_at travels with it, or the phone never takes the change:
            # SightingSync.merge adopts a remote row only when its updated_at
            # is newer than the phone's last push, and a PATCH that leaves the
            # stamp alone looks to the phone like nothing happened. Found
            # 2026-10-03 on Hidde's own Fukuoka camphor, still two cards a day
            # after this script had linked it.
            now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f+00:00")
            _req(f"/rest/v1/sightings?{q}", "PATCH",
                 {"tree_id": tree, "status": "published", "updated_at": now})
        fixed += 1
    print(f"sightings_link: {len(rows)} sighting(s) behind published photographs, {fixed} linked")
    link_duplicates(dry)
    tick_collected(dry)
    mark_added(dry)
    mark_photos_live(dry)
    mark_held(dry)
    drop_public_copies_of_gone_accounts(dry)
    return 0


def drop_public_copies_of_gone_accounts(dry):
    """A deleted account's trees stay; their PUBLIC copies go (Hidde,
    2026-11-12: "het hele idee is toch dat we de bomen houden als mensen hun
    account verwijderen"). The phones and the website now delete only the
    avatar when an account goes, so the photographs of trees stay in the
    private sightings bucket, where data/leads/_sightings.json (unlinked by
    photo_takedown.py) and the published pages still point. What would
    otherwise outlive the person in public is the copy in shared-sightings,
    readable by anyone holding its address; this deletes the copies under any
    folder whose account no longer exists. Never a private original, never a
    living account's file."""
    def call(path, method="GET", body=None):
        import supa_page  # a table read pages past Supabase's 1,000 cap (2026-11-30)
        if supa_page.wants_paging(path, method):
            return supa_page.read_all(lambda p: call(p, method, body), path)
        req = urllib.request.Request(SUPA + path, method=method,
                                     data=json.dumps(body).encode() if body is not None else None,
                                     headers={"apikey": KEY, "Authorization": "Bearer " + KEY,
                                              "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read()
        return json.loads(raw) if raw else None

    alive, page = set(), 1
    while True:
        got = (call("/auth/v1/admin/users?page=%d&per_page=1000" % page) or {}).get("users") or []
        alive |= {u["id"] for u in got}
        if len(got) < 1000:
            break
        page += 1
    if not alive:
        print("sightings_link: no accounts read, public copies left alone")
        return
    gone = []
    for folder in call("/storage/v1/object/list/shared-sightings", "POST", {"prefix": "", "limit": 1000}) or []:
        if folder.get("id") or folder["name"] in alive:
            continue
        for f in call("/storage/v1/object/list/shared-sightings", "POST",
                      {"prefix": folder["name"] + "/", "limit": 1000}) or []:
            if f.get("id"):
                gone.append(folder["name"] + "/" + f["name"])
    if gone and not dry:
        call("/storage/v1/object/shared-sightings", "DELETE", {"prefixes": gone})
    print("sightings_link: %d public copie(s) of deleted accounts %s"
          % (len(gone), "would go (dry)" if dry else "taken down"))


# The judge looked and it did not go on the map. A rejected lead counts too
# (2026-12-17: one stood on "Pending" for two months in its owner's trees,
# because only "held" ended the wait). A duplicate does not: its tree IS on the
# map, and "Only in your trees" would be untrue; link_duplicates() ends its wait.
LOOKED_AT = ("held", "rejected")


def held_to_mark(leads, rows):
    """Ids of sightings the judge held as a lead whose row still says mine or
    sent. feed() (supabase/feed-live.sql) shows mine/sent/published shares as
    "just shared", and a hold is meant to take a post down (status checking,
    as sightings_publish.VERDICT_STATUS writes for a hold on one of our
    trees). The other-tree route and a held new tree never wrote it, so a
    held palm stayed in the app's Feed for hours while the website, which
    shows checked posts only, never had it (Hidde, 2026-12-11: "ik zie geen
    palm"). A lead that later goes live is linked to published by main()."""
    held = {l.get("sighting_id") for l in leads
            if l.get("status") in LOOKED_AT and l.get("sighting_id")}
    return sorted(r["id"] for r in rows
                  if r.get("id") in held and r.get("status") in ("mine", "sent"))


def duplicates_to_link(leads, rows, live):
    """{sighting id: tree id} for a tree sent twice, or one already on the map
    (Hidde, 2026-12-17: "mijn account heeft nuop heel veel bomen pending staan").
    Its lead says `duplicate` and names the live tree in `duplicate_of`
    ("<city>/<tree id>"). The row then belongs to that tree, so it stops saying
    Pending, as `declined`: the second photograph is not on the page, and
    `published` would put it in New from visitors (one of them is a screenshot).
    `live` is the set of "<city>/<tree id>" on the map."""
    want = {l.get("sighting_id"): l["duplicate_of"].split("/", 1)[1] for l in leads
            if l.get("status") == "duplicate" and l.get("duplicate_of") in live}
    return {r["id"]: want[r["id"]] for r in rows
            if r.get("id") in want and not r.get("tree_id") and r.get("status") in ("mine", "sent")}


def link_duplicates(dry):
    try:
        with open(os.path.join(ROOT, "data", "leads", "_sightings.json"), encoding="utf-8") as fh:
            leads = json.load(fh).get("leads") or []
    except (OSError, ValueError):
        return
    live = set()
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        with open(path, encoding="utf-8") as fh:
            live.update(os.path.basename(path)[:-5] + "/" + t["id"] for t in json.load(fh).get("trees") or [])
    ids = sorted({l["sighting_id"] for l in leads if l.get("duplicate_of")
                  and re.fullmatch(r"[0-9a-fA-F-]{36}", l.get("sighting_id") or "")})
    rows = []
    for i in range(0, len(ids), 100):
        rows += _req("/rest/v1/sightings?select=id,tree_id,status&id=in.(%s)" % ",".join(ids[i:i + 100])) or []
    todo = duplicates_to_link(leads, rows, live)
    for sid, tree in sorted(todo.items()):
        print("  %s: a second sending of %s%s" % (sid[:8], tree, " (dry)" if dry else ""))
        if not dry:
            now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f+00:00")
            _req("/rest/v1/sightings?%s" % urllib.parse.urlencode({"id": "eq." + sid}), "PATCH",
                 {"tree_id": tree, "status": "declined", "updated_at": now})
    print("sightings_link: %d duplicate(s), %d linked to the tree on the map" % (len(rows), len(todo)))


def mark_held(dry):
    try:
        with open(os.path.join(ROOT, "data", "leads", "_sightings.json"), encoding="utf-8") as fh:
            leads = json.load(fh).get("leads") or []
    except (OSError, ValueError):
        return
    ids = sorted({l.get("sighting_id") for l in leads if l.get("status") in LOOKED_AT
                  and re.fullmatch(r"[0-9a-fA-F-]{36}", l.get("sighting_id") or "")})
    rows = []
    for i in range(0, len(ids), 100):
        rows += _req("/rest/v1/sightings?select=id,status&id=in.(%s)" % ",".join(ids[i:i + 100])) or []
    todo = held_to_mark(leads, rows)
    if todo and not dry:
        now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f+00:00")
        for i in range(0, len(todo), 100):
            q = urllib.parse.urlencode({"id": "in.(%s)" % ",".join(todo[i:i + 100])})
            _req("/rest/v1/sightings?%s" % q, "PATCH", {"status": "checking", "updated_at": now})
    print("sightings_link: %d held lead(s), %d taken out of the feed%s"
          % (len(rows), len(todo), " (dry)" if dry else ""))


def mark_added(dry):
    """The sighting a reader's own tree grew from carries `added = true`, which
    public_profile() reads to put "Approved" on that tree's tile (Hidde,
    2026-11-12, supabase/approved-on-profiles.sql). The city file knows:
    found_by_reader.sighting_id. Idempotent; before that file is pasted the
    column does not exist and this says so in one line."""
    ids = set()
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        with open(path, encoding="utf-8") as fh:
            for t in json.load(fh).get("trees") or []:
                ids.update(reader_rows(t))
    if not ids:
        return
    try:
        rows = _req("/rest/v1/sightings?select=id,added&id=in.(%s)" % ",".join(sorted(ids))) or []
    except urllib.error.HTTPError as e:
        print("sightings_link: added not marked (HTTP %s; supabase/approved-on-profiles.sql is FOR HIDDE)" % e.code)
        return
    todo = [r["id"] for r in rows if not r.get("added")]
    if todo and not dry:
        q = urllib.parse.urlencode({"id": "in.(%s)" % ",".join(todo)})
        _req("/rest/v1/sightings?%s" % q, "PATCH", {"added": True})
    print("sightings_link: %d reader-found tree(s), %d marked added%s"
          % (len(rows), len(todo), " (dry)" if dry else ""))


def photos_live(cities):
    """{sighting id: how many photographs of that sending stand on a page}, for
    the photo count on a profile (supabase/profile-stats.sql). A photograph that
    came through the website's form ("tip-692") counts on the row the form tip
    became, when it has one. A sending that is linked but shows no photograph is 0."""
    n = {}
    for city in cities:
        for t in city.get("trees") or []:
            rows = reader_rows(t)
            for sid in rows:
                n.setdefault(sid, 0)
            account_row = sighting_row_id((t.get("found_by_reader") or {}).get("account_row"))
            for p in [t.get("photo") or {}] + [p for p in (t.get("photos") or []) if p]:
                if p.get("source") != "contributor":
                    continue
                sid = sighting_row_id(p.get("sighting_id"))
                if not sid and str(p.get("sighting_id") or "").startswith("tip-"):
                    sid = account_row
                if sid:
                    n[sid] = n.get(sid, 0) + 1
    return n


def photos_to_mark(want, rows):
    """{count: [ids]} for the published rows whose photos_live is not what the
    pages show. A published row no page names shows none."""
    todo = {}
    for r in rows:
        n = want.get(r["id"], 0)
        if r.get("photos_live") != n:
            todo.setdefault(n, []).append(r["id"])
    return todo


def mark_photos_live(dry):
    cities = []
    for path in sorted(glob.glob(os.path.join(ROOT, "data", "cities", "*.json"))):
        with open(path, encoding="utf-8") as fh:
            cities.append(json.load(fh))
    try:
        rows = _req("/rest/v1/sightings?select=id,photos_live&status=eq.published&tree_id=not.is.null") or []
    except urllib.error.HTTPError as e:
        print("sightings_link: live photographs not counted (HTTP %s; supabase/profile-stats.sql is FOR HIDDE)" % e.code)
        return
    todo = photos_to_mark(photos_live(cities), rows)
    if not dry:
        for n, ids in sorted(todo.items()):
            for i in range(0, len(ids), 100):
                q = urllib.parse.urlencode({"id": "in.(%s)" % ",".join(ids[i:i + 100])})
                _req("/rest/v1/sightings?%s" % q, "PATCH", {"photos_live": n})
    print("sightings_link: %d published sending(s), %d live photo count(s) written%s"
          % (len(rows), sum(map(len, todo.values())), " (dry)" if dry else ""))


def tick_collected(dry):
    """A PHOTOGRAPH OF A TREE IS A VISIT (Hidde, 2026-11-12: "je kan niet een
    foto hebben zonder er te zijn geweest ... waar je hem ook vandaan komt").

    Every surface ticks the tree when the photograph is taken (CollectSheet's
    claim on the iPhone, Collector on Android, add-photo-js on the web; qa's
    check_a_photo_is_a_visit_on_every_surface). This is the backstop for what
    no surface can do: a reader's NEW tree has no tree id when they photograph
    it, and gets one only when we publish it (main() above), so seven readers'
    published trees were missing from their own Collected on 2026-11-12. Any
    account, any route: a sighting with a photograph and a tree id gets a
    `visited` row for that tree, dated the day it reached us, unless a viewing
    pass rejected it as the wrong tree (data/sightings-processed.json). Never
    overwrites an existing tick, never removes one.
    """
    rejected = set()
    try:
        with open(os.path.join(ROOT, "data", "sightings-processed.json"), encoding="utf-8") as fh:
            done = json.load(fh).get("done") or {}
        rejected = {k for k, v in done.items() if isinstance(v, dict) and v.get("outcome") == "rejected"}
    except (OSError, ValueError):
        pass
    # Dated the day it reached us, not the day the camera says (Hidde, same day:
    # "upload datum is relevanter"); a sighting row has no created_at, and
    # updated_at is that day for every row nobody edited since.
    sights = _req("/rest/v1/sightings?select=id,user_id,tree_id,updated_at"
                  "&photo=not.is.null&tree_id=not.is.null&order=id.asc") or []
    # Both asked limit=10000 / 100000 until 2026-11-30, which the server cut to
    # 1,000 without a word; _req pages now.
    have = {(v["user_id"], v["tree_id"]) for v in
            (_req("/rest/v1/visited?select=user_id,tree_id&order=user_id.asc,tree_id.asc") or [])}
    rows = {}
    for r in sights:
        key = (r["user_id"], r["tree_id"])
        if r["id"] in rejected or key in have or key in rows:
            continue
        rows[key] = {"user_id": r["user_id"], "tree_id": r["tree_id"],
                     "visited_at": (r.get("updated_at") or "")[:10] or None}
    # THE WEBSITE'S FORM TOO (Hidde, 2026-11-17, Katie on the Arbour Oak:
    # "hoe kan het dat katie 0 collected bomen heeft"): a tree added through
    # /contribute with a photograph lands in `submissions`, not `sightings`, and
    # its photograph carries sighting_id "tip-<n>". The sender, when signed in,
    # is that row's user_id; the tick is dated the day it reached us.
    tips = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "data", "cities", "*.json"))):
        with open(path, encoding="utf-8") as fh:
            city = json.load(fh)
        for t in city.get("trees") or []:
            for p in [t.get("photo") or {}] + [q for q in (t.get("photos") or []) if q]:
                m = re.match(r"^tip-(\d+)$", str(p.get("sighting_id") or "").lower())
                if p.get("source") == "contributor" and m:
                    tips.setdefault(int(m.group(1)), t["id"])
            # A tree they added through the form whose photograph we did not
            # put on the page: still their photograph of it, still a visit.
            m = re.match(r"^tip-(\d+)$", str((t.get("found_by_reader") or {}).get("sighting_id") or "").lower())
            if m:
                tips.setdefault(int(m.group(1)), t["id"])
    if tips:
        ids = ",".join(str(i) for i in sorted(tips))
        subs = _req("/rest/v1/submissions?select=id,user_id,created_at&user_id=not.is.null"
                    "&photo=not.is.null&id=in.(" + ids + ")") or []
        for s in subs:
            key = (s["user_id"], tips.get(s["id"]))
            if not key[1] or key in have or key in rows:
                continue
            rows[key] = {"user_id": s["user_id"], "tree_id": key[1],
                         "visited_at": (s.get("created_at") or "")[:10] or None}
    for key, row in mailed_ticks(have).items():
        rows.setdefault(key, row)
    for (_, tree) in rows:
        print(f"  collected: {tree}" + (" (dry)" if dry else ""))
    if rows and not dry:
        req = urllib.request.Request(
            SUPA + "/rest/v1/visited?on_conflict=user_id,tree_id", method="POST",
            data=json.dumps(list(rows.values())).encode(),
            headers={"apikey": KEY, "Authorization": "Bearer " + KEY,
                     "Content-Type": "application/json",
                     "Prefer": "resolution=ignore-duplicates,return=minimal"})
        urllib.request.urlopen(req, timeout=30).close()
    print(f"sightings_link: {len(sights)} photographed sighting(s) on a tree, {len(rows)} ticked as collected"
          + (" (dry)" if dry else ""))


def mailed_ticks(have):
    """A photograph somebody MAILED us is a visit too, when that person has an
    account (Hidde, 2026-11-17: "alle bomen die niet via de app zijn gekomen,
    maar via web of mail ... dat moet natuurlijk wel vanaf nu").

    The photo record names the sender (attribution, or "permission from X" /
    "Provided by X" in the licence), the private send log
    (data/outreach-sent.json, pulled by private_store.py before this runs)
    holds the address we wrote to under that name, and an account with that
    address is theirs. Nothing is matched without every word of the name in
    the log row; a run without the log or the key ticks nothing here."""
    path = os.path.join(ROOT, "data", "outreach-sent.json")
    if not KEY or not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as fh:
            log = json.load(fh).get("sent") or []
    except (OSError, ValueError):
        return {}
    wanted_names = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "cities", "*.json"))):
        with open(f, encoding="utf-8") as fh:
            city = json.load(fh)
        for t in city.get("trees") or []:
            for p in [t.get("photo") or {}] + [q for q in (t.get("photos") or []) if q]:
                if p.get("source") != "mail":
                    continue
                m = re.search(r"(?:permission from|Provided by)\s+([^;(,]+)", p.get("license") or "")
                name = (p.get("attribution") or (m.group(1) if m else "")).strip()
                if name and not name.lower().startswith(("a reader", "the reader")):
                    wanted_names.setdefault(name, set()).add(t["id"])
    if not wanted_names:
        return {}
    users, page = {}, 1
    while True:
        d = _req(f"/auth/v1/admin/users?page={page}&per_page=1000") or {}
        us = d.get("users") if isinstance(d, dict) else d
        for u in us or []:
            if u.get("email"):
                users[u["email"].lower()] = u["id"]
        if not us or len(us) < 1000:
            break
        page += 1
    out = {}
    today = datetime.date.today().isoformat()
    for name, trees in wanted_names.items():
        words = [w for w in re.split(r"\W+", name.lower()) if len(w) > 2]
        if not words:
            continue
        for row in log:
            hay = " ".join(str(row.get(k) or "") for k in ("outlet", "subject", "to")).lower()
            uid = users.get(str(row.get("to") or "").lower())
            if uid and all(w in hay for w in words):
                for tree in trees:
                    if (uid, tree) not in have:
                        out[(uid, tree)] = {"user_id": uid, "tree_id": tree, "visited_at": today}
    return out


if __name__ == "__main__":
    sys.exit(main(sys.argv))
