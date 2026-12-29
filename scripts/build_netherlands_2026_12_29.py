"""Merge the 33 trees picked from the Dutch national register into data/cities/.

    python3 scripts/build_netherlands_2026_12_29.py [--check]

STAGED, NOT RUN: Hidde sees the list first (2026-12-29). After his yes: run this,
then tree_titles.py --apply data/research/netherlands-dec29-titles.json.
Reads data/research/netherlands-dec29-written.json and -places.json. APP FIRST
(findable.py). Re-runnable: a tree already in its place is left alone.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, CITIES = os.path.join(ROOT, "data", "research"), os.path.join(ROOT, "data", "cities")
PHOTOS = {}


def load(name):
    return json.load(open(os.path.join(R, "netherlands-dec29-%s.json" % name), encoding="utf-8"))


def main():
    raw, places, bad = load("written"), load("places"), False
    patches = places.pop("_patches", {})
    for t in raw:
        text = t["story"] + t["how_to_recognise"] + t["access"]
        if len(t["how_to_recognise"]) >= 240 or "\u2014" in text or "\u2013" in text or len(t["story"].split()) > 250:
            print("BAD", t["id"])
            bad = True
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug in sorted({t["slug"] for t in raw}):
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            d = json.load(open(path, encoding="utf-8"))
            assert d["country"] == "Netherlands", path
            d.update(patches.get(slug, {}))
        else:
            d = dict(places[slug], trees=[])
        have = {x["id"] for x in d["trees"]}
        for src in raw:
            if src["slug"] == slug and src["id"] not in have:
                t = {k: v for k, v in src.items() if k != "slug" and v not in (None, "", [])}
                t["photo"] = PHOTOS.get(t["id"], {"url": None, "license": None, "attribution": None, "status": "missing"})
                t["curation_status"] = "ai_generated"
                d["trees"].append(t)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
