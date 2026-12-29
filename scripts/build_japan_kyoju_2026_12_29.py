"""STAGED, NOT RUN: 37 Japanese trees for Hidde to look at first.

    python3 scripts/build_japan_kyoju_2026_12_29.py [--check]

Hidde, 2026-12-29: the best trees from every register where quality can be told
apart, and he sees the list before anything goes live. Picked from the
Environment Ministry's giant-tree survey (scripts/jp_kyoju_layer.py) and the
national natural monuments, in the prefectures where we had none or one or two.
Reads japan-kyoju-dec29-trees.json and -places.json in data/research/.
Without --check it writes data/cities/, so that waits for his yes. Then:
    "Japan" goes into findable.RESEARCH_OPEN_COUNTRIES, app first
    python3 scripts/tree_titles.py --apply data/research/japan-kyoju-dec29-titles.json
Re-runnable: a tree already in its place is left alone.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, R, TREE_FIELDS, check, save


def main():
    with open(os.path.join(R, "japan-kyoju-dec29-trees.json"), encoding="utf-8") as f:
        trees = json.load(f)
    with open(os.path.join(R, "japan-kyoju-dec29-places.json"), encoding="utf-8") as f:
        places = json.load(f)
    bad, by = False, {}
    for raw in trees:
        t = {k: raw[k] for k in TREE_FIELDS if raw.get(k) not in (None, "", [])}
        t["age_min"], t["age_max"] = raw.get("age_min"), raw.get("age_max")
        t["photo"] = dict(MISSING)
        t["curation_status"] = "flagged"
        n, errs = check(t)
        if raw["slug"] not in places and not os.path.exists(
                os.path.join(CITIES, raw["slug"] + ".json")):
            errs.append("no place " + raw["slug"])
        print(t["id"], raw["slug"], n, "words", t["location_precision"], errs or "ok")
        bad = bad or bool(errs)
        by.setdefault(raw["slug"], []).append(t)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in sorted(by.items()):
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                d = json.load(f)
            assert d["country"] == "Japan", path
        else:
            d = dict(places[slug], hero_tree_id=ts[0]["id"], trees=[])
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        save(path, d)
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
