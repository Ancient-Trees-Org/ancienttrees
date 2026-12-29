"""Merge the 2026-12-29 Bulgarian register trees into data/cities/.

    python3 scripts/build_bulgaria_2026_12_29.py [--check]
    python3 scripts/tree_titles.py --apply data/research/bulgaria-dec29-titles.json

To take a tree out: remove its object from data/research/bulgaria-dec29-written.json
(and its place from -places.json when it was the only one there) and from data/cities.

Facts: Bulgaria's state register of ancient trees (eea.government.bg/v-trees, read
to verify only), its values and points through Wikidata (CC0), plus the sources named
per tree. That a tree lives was checked on Esri World Imagery and the register's own
strike-offs. APP FIRST. Re-runnable: a tree already in its place is left alone.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, CITIES = os.path.join(ROOT, "data", "research"), os.path.join(ROOT, "data", "cities")


def main():
    trees = json.load(open(os.path.join(R, "bulgaria-dec29-written.json"), encoding="utf-8"))
    places = json.load(open(os.path.join(R, "bulgaria-dec29-places.json"), encoding="utf-8"))
    bad = [t["id"] for t in trees if len(t["how_to_recognise"]) >= 240 or "\u2014" in json.dumps(t, ensure_ascii=False)]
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
            assert d["country"] == "Bulgaria", path
        else:
            oldest = max(ts, key=lambda t: t.get("age_min") or 0)
            d = dict(hero_tree_id=ts[0]["id"], oldest_tree_id=oldest["id"], trees=[])
        d = dict(d, **places.get(slug, {}))
        have = {x["id"] for x in d["trees"]}
        d["trees"] = d.pop("trees") + [t for t in ts if t["id"] not in have]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
    print(len(by), "places,", len(trees), "trees")


if __name__ == "__main__":
    main()
