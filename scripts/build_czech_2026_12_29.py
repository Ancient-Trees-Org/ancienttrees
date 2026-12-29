"""Merge the staged 2026-12-29 Czech trees into data/cities/.

    python3 scripts/build_czech_2026_12_29.py [--check]

STAGED, NOT PUBLISHED: Hidde sees the list first. After his yes:
1. open "Czech Republic" in findable.RESEARCH_OPEN_COUNTRIES,
2. run this script,
3. python3 scripts/tree_titles.py --apply data/research/czech-dec29-titles.json
4. preflight, merge, then close the country again if it was opened for this only.
To leave a tree out: take its object out of data/research/czech-dec29-written.json
(and its place out of czech-dec29-places.json when it was the only one there).

Facts: the AOPK CR register of memorial trees (CC BY 4.0, a point per tree),
Czech Wikipedia, Ziva (Academy of Sciences) and tourist boards. That a tree
lives was checked on the state aerial photographs of 2024 and 2025.
APP FIRST: the app gets these, the web not. Re-runnable: a tree already in its
place is left alone.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, CITIES = os.path.join(ROOT, "data", "research"), os.path.join(ROOT, "data", "cities")


def main():
    trees = json.load(open(os.path.join(R, "czech-dec29-written.json"), encoding="utf-8"))
    places = json.load(open(os.path.join(R, "czech-dec29-places.json"), encoding="utf-8"))
    bad = [t["id"] for t in trees if len(t.get("how_to_recognise", "")) >= 240 or "—" in json.dumps(t, ensure_ascii=False)]
    if bad or "--check" in sys.argv:
        print("BAD", bad)
        sys.exit(1 if bad else 0)
    by = {}
    for t in trees:
        by.setdefault(t.pop("place"), []).append(t)
    for slug, ts in by.items():
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            d = json.load(open(path, encoding="utf-8"))
            assert d["country"] == "Czech Republic", path
        else:
            d = dict(hero_tree_id=ts[0]["id"], oldest_tree_id=ts[0]["id"], trees=[])
        d = dict(d, **places.get(slug, {}))
        have = {x["id"] for x in d["trees"]}
        trees_ = d.pop("trees") + [t for t in ts if t["id"] not in have]
        d["trees"] = trees_
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
