"""STAGED, NOT PUBLISHED: Christchurch, Lyttelton, Akaroa and Hong Kong, the register run of 2026-12-29.

    python3 scripts/build_christchurch_hongkong_2026_12_29.py --check             checks the staged text only
    python3 scripts/build_christchurch_hongkong_2026_12_29.py [--only id,id]      writes into data/cities/

Hidde looks at the list first and nothing goes live without his word. After it: open "New Zealand" and
"China" for the run in RESEARCH_OPEN_COUNTRIES (findable.py), run this, then
`python3 scripts/tree_titles.py --apply data/research/christchurch-hongkong-dec29-titles.json`,
vendor the photographs, preflight, close the countries again. App first.
Re-runnable: a tree already in its place is left alone; --only leaves out what he turned down.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, CITIES = os.path.join(ROOT, "data", "research"), os.path.join(ROOT, "data", "cities")
MISSING = {"url": None, "license": None, "attribution": None, "status": "missing"}


def load(name):
    return json.load(open(os.path.join(R, "christchurch-hongkong-dec29-%s.json" % name), encoding="utf-8"))


def main():
    raw, places, titles, bad = load("written"), load("places"), load("titles"), False
    for t in raw:
        text = t["story"] + t["how_to_recognise"] + t["access"]
        if (len(t["how_to_recognise"]) >= 240 or "\u2014" in text or "\u2013" in text
                or len(t["story"].split()) > 250 or any(t["id"] not in x for x in titles.values())):
            print("BAD", t["id"])
            bad = True
    if bad or "--check" in sys.argv:
        print(len(raw), "staged trees,", "faults above" if bad else "all well formed")
        sys.exit(1 if bad else 0)
    if "--only" in sys.argv:
        keep = set(sys.argv[sys.argv.index("--only") + 1].split(","))
        raw = [t for t in raw if t["id"] in keep]
    for slug in sorted({t["slug"] for t in raw}):
        path = os.path.join(CITIES, slug + ".json")
        d = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else dict(places[slug], trees=[])
        have = {x["id"] for x in d["trees"]}
        for src in raw:
            if src["slug"] == slug and src["id"] not in have:
                t = {k: v for k, v in src.items() if k != "slug" and v not in (None, "", [])}
                t.setdefault("photo", dict(MISSING))
                d["trees"].append(t)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
