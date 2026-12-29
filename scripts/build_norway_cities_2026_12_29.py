"""Merge the 2026-12-29 pass on Bergen, Trondheim and Stavanger into data/cities/.

    python3 scripts/build_norway_cities_2026_12_29.py [--check]

Hidde, 2026-12-29: the big cities that are nearly empty (DECISIONS.md). The main
source is Naturbase, the Norwegian environment agency's register (NLOD): protected
trees and its survey of large old trees, measured and with a point per tree. Reads
data/research/norway-cities-*.json (the titles go in through tree_titles.py).
APP FIRST (findable.RESEARCH_OPEN_COUNTRIES): the app gets these at once, the web
not. Re-runnable: a tree already in its place is left alone.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, TREE_FIELDS, check, load, save  # noqa: E402

FIELDS = TREE_FIELDS + ["location_site"]


def main():
    trees, places = load("norway-cities-verified.json"), load("norway-cities-places.json")
    by, bad = {}, False
    for raw in trees:
        t = {k: raw[k] for k in FIELDS if raw.get(k) not in (None, "", [])}
        t["age_min"], t["age_max"] = raw.get("age_min"), raw.get("age_max")
        t["photo"] = dict(MISSING)
        n, errs = check(t)
        errs = [e for e in errs if not (e.startswith("story") and 8 <= n <= 150)]
        print(t["id"], raw["slug"], n, "words", errs or "ok")
        bad = bad or bool(errs)
        by.setdefault(raw["slug"], []).append(t)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in sorted(by.items()):
        path = os.path.join(CITIES, slug + ".json")
        d = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else dict(places[slug], trees=[])
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        if slug == "bergen":
            d.update(load("norway-cities-bergen-copy.json"))
        save(path, d)
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
