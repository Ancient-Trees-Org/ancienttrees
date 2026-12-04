#!/usr/bin/env python3
"""A reader who changes a tree they added, after it went live, is heard.

Hidde, 2026-11-30, "Ja, bouw het" on Edit tree (drafts/design-2026-11-30-edit-tree/
SPEC.md). Until then an edit on a phone changed only the reader's own copy:
sightings_inbox.py reads a sighting once and marks it done, so the Tortworth
chestnut's reader (feedback 1488) could fix a name or a pin and the page never
followed.

So every approved sighting that became a tree of ours is compared with the
values we last took in from it. A difference is an edit for the reader judge
(BRIEF_READER_JUDGE.md "Edits to a reader's own tree"), who applies it to the
tree under the closed list and then runs --done.

    python3 scripts/reader_edits.py --scan       first snapshot for new trees, list edits
    python3 scripts/reader_edits.py --count      number of edits waiting
    python3 scripts/reader_edits.py --done <sid> take the sighting's values in as seen

data/reader-edits-seen.json holds, per sighting id, the tree it became and the
reader's values as the row held them (name, species, age, girth_cm, lat, lng),
which the app feed carries as `seen` so the owner's page can say Pending
(site/src/lib/app-feed.ts). The note is kept only as a hash: the words stay in
Supabase. A month changed on a photograph shows up through `months`.
"""
import datetime
import glob
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
SEEN = os.path.join(ROOT, "data", "reader-edits-seen.json")
FIELDS = ("name", "species", "age", "girth_cm", "lat", "lng")


def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")


def load():
    try:
        return json.load(open(SEEN, encoding="utf-8"))
    except (OSError, ValueError):
        return {"_note": "Per sighting id, the tree a reader's own sighting became and the values "
                         "we last took in from it (scripts/reader_edits.py, Hidde 2026-11-30). "
                         "The app feed carries them as `seen`; a difference is an edit waiting "
                         "for the reader judge. The note is a hash only.",
                "seen": {}}


def save(doc):
    with open(SEEN, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write("\n")


def reader_trees():
    """sighting id -> "<city>/<tree id>" for every tree a reader found."""
    out = {}
    for fp in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        try:
            c = json.load(open(fp, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        slug = os.path.basename(fp)[:-5]
        for t in c.get("trees", []):
            f = t.get("found_by_reader") or {}
            # The app's sighting, or the row a form tip became (form_trees.py).
            for sid in (str(f.get("sighting_id") or "").lower(), str(f.get("account_row") or "").lower()):
                if sid:
                    out[sid] = "%s/%s" % (slug, t.get("id"))
    return out


def _month(iso):
    try:
        return int(str(iso)[5:7])
    except (TypeError, ValueError):
        return None


def values(row):
    """What we compare: the reader's own fields, the note as a hash, the months."""
    v = {}
    for f in FIELDS:
        x = row.get(f)
        if isinstance(x, str):
            x = x.strip() or None
        if f in ("lat", "lng") and x is not None:
            x = round(float(x), 6)
        v[f] = x
    note = (row.get("note") or "").strip()
    v["note"] = hashlib.sha256(note.encode("utf-8")).hexdigest()[:16] if note else None
    v["months"] = [_month(row.get("taken_at"))] + list(row.get("extra_photo_months") or [])
    return v


def differs(old, new):
    """Fields that changed. A pin counts as moved past 0.00005 degrees (about 5 m)."""
    out = []
    for f in FIELDS + ("note", "months"):
        a, b = old.get(f), new.get(f)
        if f in ("lat", "lng"):
            if a is None or b is None:
                if a != b:
                    out.append(f)
            elif abs(float(a) - float(b)) > 0.00005:
                out.append(f)
        elif a != b:
            out.append(f)
    if "lat" in out and "lng" in out:
        out.remove("lng")
    return out


def rows():
    import inbox
    import people
    key = os.environ.get("SUPABASE_SERVICE_KEY") or people.service_key()
    q = ("/rest/v1/sightings?select=id,user_id,name,species,age,girth_cm,lat,lng,note,"
         "taken_at,extra_photo_months&status=eq.published")
    try:
        return inbox.get(q, key)
    except Exception:  # noqa: BLE001  (a column not pasted yet: read without months)
        q = q.replace(",taken_at,extra_photo_months", ",taken_at")
        return inbox.get(q, key)


def scan(sightings=None, trees=None, doc=None, today=None):
    """First snapshot for every new tree; returns [(sid, tree, changed fields)]."""
    sightings = rows() if sightings is None else sightings
    trees = reader_trees() if trees is None else trees
    doc = load() if doc is None else doc
    today = today or now_iso()
    seen = doc.setdefault("seen", {})
    edits = []
    for r in sightings:
        sid = str(r.get("id") or "").lower()
        tree = trees.get(sid)
        if not tree:
            continue
        new = values(r)
        prev = seen.get(sid)
        if prev is None:
            seen[sid] = {"tree": tree, "values": new, "seen_at": today}
            continue
        prev["tree"] = tree
        changed = differs(prev.get("values") or {}, new)
        if changed:
            prev.setdefault("edit_since", today)
            edits.append((sid, tree, changed, prev.get("values") or {}, new))
        else:
            prev.pop("edit_since", None)
    return edits


def waiting(doc=None):
    doc = load() if doc is None else doc
    return [(k, v) for k, v in doc.get("seen", {}).items() if v.get("edit_since")]


def late(hours=24, doc=None, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    cut = (now - datetime.timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%S")
    return [(k, v) for k, v in waiting(doc) if v["edit_since"] < cut]


def done(sid, sightings=None, doc=None, today=None):
    sid = sid.lower()
    doc = load() if doc is None else doc
    sightings = rows() if sightings is None else sightings
    row = next((r for r in sightings if str(r.get("id")).lower() == sid), None)
    if row is None or sid not in doc.get("seen", {}):
        raise SystemExit("reader_edits: no approved tree for sighting %s" % sid)
    v = doc["seen"][sid]
    v["values"] = values(row)
    v["seen_at"] = today or now_iso()
    v.pop("edit_since", None)
    return v["tree"]


def feed_seen(doc=None):
    """tree id -> {sid, seen}: what app-feed.ts reads (it reads the file itself)."""
    doc = load() if doc is None else doc
    out = {}
    for sid, v in doc.get("seen", {}).items():
        vals = v.get("values") or {}
        out[v["tree"].split("/", 1)[1]] = {"sid": sid, "seen": {f: vals.get(f) for f in FIELDS}}
    return out


def main(argv):
    if not argv or argv[0] not in ("--scan", "--count", "--done"):
        print(__doc__)
        return 2
    doc = load()
    if argv[0] == "--count":
        print(len(waiting(doc)))
        return 0
    if argv[0] == "--done":
        if len(argv) < 2:
            raise SystemExit("reader_edits: --done <sighting id>")
        tree = done(argv[1], doc=doc)
        save(doc)
        print("reader_edits: %s taken in as seen (%s)" % (argv[1], tree))
        return 0
    edits = scan(doc=doc)
    save(doc)
    if not edits:
        print("reader_edits: no edits waiting (%d reader trees watched)" % len(doc["seen"]))
        return 0
    print("reader_edits: %d edit(s) to a reader's own live tree" % len(edits))
    for sid, tree, changed, old, new in edits:
        print("\n%s  (sighting %s)" % (tree, sid))
        for f in changed:
            if f == "note":
                print("  note: their text changed (read it in Supabase, sightings.note)")
            elif f == "lat":
                print("  pin: %s,%s -> %s,%s" % (old.get("lat"), old.get("lng"), new.get("lat"), new.get("lng")))
            else:
                print("  %s: %r -> %r" % (f, old.get(f), new.get(f)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
