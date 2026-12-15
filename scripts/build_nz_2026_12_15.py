"""Merge the 2026-12-15 New Zealand research run into data/cities/.

    python3 scripts/build_nz_2026_12_15.py [--check]

Hidde, 2026-12-15: "new zealand only has 25 trees - is there room for a
potential run ?", and then: a tree need not stand in a city, a champion in a
forest is as good. Six verify passes (Sonnet), one write pass (Opus), photographs
looked at on full size and in the card crop by the session.

Reads data/research/new-zealand-verified.json (trees), new-zealand-places.json
(the new places), new-zealand-photos.json (approved photographs by tree id) and
waipoua-update.json (corrections after the reopening of 30 November 2026).
Re-runnable: a tree already in its place is left alone.

APP FIRST (findable.RESEARCH_OPEN_COUNTRIES): the app gets these at once, the
web not.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, "data", "research")
CITIES = os.path.join(ROOT, "data", "cities")
TREE_FIELDS = ["id", "name", "species", "age_estimate", "age_min", "age_max", "age_basis",
               "girth_cm", "height_m", "location", "story", "how_to_recognise",
               "verified_sources", "official_register", "access", "paid_entry", "best_time",
               "photo", "location_precision", "pin_source", "curation_status", "verify_notes"]
MISSING = {"url": None, "license": None, "attribution": None, "status": "missing"}
BANNED = ["hidden gem", "must-see", "breathtaking", "nestled", "majestic", "stunning", "iconic",
          "a testament to", "—", "–"]


def load(name, default=None):
    p = os.path.join(R, name)
    if not os.path.exists(p) and default is not None:
        return default
    return json.load(open(p, encoding="utf-8"))


def check(t):
    errs = []
    n = len((t.get("story") or "").split())
    if not 8 <= n <= 80:
        errs.append("story %d words" % n)
    blob = " ".join(str(t.get(k) or "") for k in ("story", "how_to_recognise", "access", "name"))
    errs += ["banned " + repr(b) for b in BANNED if b in blob.lower()]
    rec = t.get("how_to_recognise") or ""
    if not rec or len(rec) >= 240:
        errs.append("recognise %d chars" % len(rec))
    return n, errs


def save(path, d):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")


def main():
    trees, places = load("new-zealand-verified.json"), load("new-zealand-places.json")
    photos, bad, by = load("new-zealand-photos.json"), False, {}
    for raw in trees:
        t = {k: raw[k] for k in TREE_FIELDS if raw.get(k) not in (None, "", [])}
        t["age_min"], t["age_max"] = raw.get("age_min"), raw.get("age_max")
        t["photo"] = photos.get(t["id"], dict(MISSING))
        t["curation_status"] = "flagged"
        n, errs = check(t)
        print(t["id"], raw["slug"], n, "words", t["photo"]["status"], errs or "ok")
        bad = bad or bool(errs)
        by.setdefault(raw["slug"], []).append(t)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in sorted(by.items()):
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            d = json.load(open(path, encoding="utf-8"))
        else:
            d = dict(places[slug])
            d["trees"] = []
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        save(path, d)
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
