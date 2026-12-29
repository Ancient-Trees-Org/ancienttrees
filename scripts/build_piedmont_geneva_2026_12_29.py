"""Merge the 2026-12-29 pick from the Piedmont and Geneva registers into data/cities/.

    python3 scripts/build_piedmont_geneva_2026_12_29.py [--check]

STAGED, NOT PUBLISHED: Hidde sees the list first (2026-12-29). Nothing is in
data/cities/ until this runs without --check. After it: tree_titles.py --apply
data/research/piedmont-geneva-dec29-titles.json, vendor_photos.py for the five
photographs, preflight.py. APP FIRST, and only when Italy and Switzerland are
open in findable.RESEARCH_OPEN_COUNTRIES. Re-runnable.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, R, TREE_FIELDS, check, save


def main():
    trees = json.load(open(os.path.join(R, "piedmont-geneva-dec29-verified.json"), encoding="utf-8"))
    places = json.load(open(os.path.join(R, "piedmont-geneva-dec29-places.json"), encoding="utf-8"))
    bad, by = False, {}
    for raw in trees:
        t = {k: raw[k] for k in TREE_FIELDS if raw.get(k) not in (None, "", [])}
        t["age_min"], t["age_max"] = raw.get("age_min"), raw.get("age_max")
        t.setdefault("photo", dict(MISSING))
        t["curation_status"] = "flagged"
        n, errs = check(t)
        errs = [e for e in errs if not (e.startswith("story") and 8 <= n <= 150)]
        print(t["id"], raw["slug"], n, "words", t["photo"]["status"], errs or "ok")
        bad = bad or bool(errs)
        by.setdefault(raw["slug"], []).append(t)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in sorted(by.items()):
        path = os.path.join(CITIES, slug + ".json")
        d = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else dict(places[slug], trees=[])
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        save(path, d)
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
