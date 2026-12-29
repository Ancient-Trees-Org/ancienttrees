"""Merge the 2026-12-29 Poland run into data/cities/.

    python3 scripts/build_poland_2026_12_29.py [--check]

Hidde, 2026-12-29: "interesting to do another run on poland since we have a good
register". Wroclaw first, then the giants everybody in Poland knows and we
missed. Facts: the state register row per tree (sdi.gdos.gov.pl), Polish
Wikipedia, the Polish register of monument trees (rpdp) and Klub Gaja.
Reads data/research/poland-dec29-written.json and poland-dec29-places.json
(poland-dec29-titles.json went in through tree_titles.py).
APP FIRST (findable.RESEARCH_OPEN_COUNTRIES): the app gets these at once, the
web not. Re-runnable: a tree already in its place is left alone.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, CITIES = os.path.join(ROOT, "data", "research"), os.path.join(ROOT, "data", "cities")


def main():
    trees = json.load(open(os.path.join(R, "poland-dec29-written.json"), encoding="utf-8"))
    places = json.load(open(os.path.join(R, "poland-dec29-places.json"), encoding="utf-8"))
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
            assert d["country"] == "Poland", path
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
