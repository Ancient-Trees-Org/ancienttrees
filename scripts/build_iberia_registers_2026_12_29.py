"""Merge the 2026-12-29 run through the registers of Castile and León and Portugal into data/cities/.

    python3 scripts/build_iberia_registers_2026_12_29.py [--check]

STAGED, NOT PUBLISHED: Hidde sees the list first. After his yes:
  1. add "Spain" and "Portugal" to findable.RESEARCH_OPEN_COUNTRIES
  2. run this script, then python3 scripts/tree_titles.py --apply
     data/research/iberia-registers-dec29-titles.json
  3. run preflight.py and qa.py, push, and close the two countries again.
Reads iberia-registers-dec29-trees.json and -places.json in data/research/.
Re-runnable: a tree already in its place is left alone. APP FIRST.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, R, TREE_FIELDS, check, save

FIELDS = TREE_FIELDS + ["location_site"]


def main():
    trees = json.load(open(os.path.join(R, "iberia-registers-dec29-trees.json"), encoding="utf-8"))
    places = json.load(open(os.path.join(R, "iberia-registers-dec29-places.json"), encoding="utf-8"))
    bad, by = False, {}
    for raw in trees:
        t = {k: raw[k] for k in FIELDS if raw.get(k) not in (None, "", [])}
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
        if os.path.exists(path):
            d = json.load(open(path, encoding="utf-8"))
            assert d["country"] == places[slug]["country"], path
        else:
            d = dict(places[slug], hero_tree_id=ts[0]["id"], oldest_tree_id=ts[0]["id"], trees=[])
        d.update(places.get(slug, {}))
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        save(path, d)
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
