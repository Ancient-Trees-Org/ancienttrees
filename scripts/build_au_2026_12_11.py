"""Merge the 2026-12-11 Adelaide and Perth passes into their city files.

    python3 scripts/build_au_2026_12_11.py <adelaide|perth> [--check]

Same day and route as scripts/build_sydney_2026_12_11.py: Australia open for our
own research (Hidde, "Alleen Australië"), trees placed by the National Register
of Big Trees' state map points beside a second source (DECISIONS.md 2026-12-11),
stories by one Opus write pass into data/research/<city>-verified.json.
APP FIRST keeps them off the web until a reader adds to one.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_sydney_2026_12_11 import TREE_FIELDS, MISSING, check  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    city = sys.argv[1]
    src = json.load(open(os.path.join(ROOT, "data", "research", city + "-verified.json"), encoding="utf-8"))
    path = os.path.join(ROOT, "data", "cities", city + ".json")
    bad = False
    built = []
    for raw in src:
        t = {k: raw[k] for k in TREE_FIELDS if raw.get(k) not in (None, "", [])}
        n, errs = check(t)
        print(t["id"], n, "words", errs or "ok")
        bad = bad or bool(errs)
        built.append(t)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    d = json.load(open(path, encoding="utf-8"))
    have = {x["id"] for x in d["trees"]}
    for t in built:
        if t["id"] in have:
            print(t["id"], "already live")
            continue
        t.setdefault("photo", dict(MISSING))
        t.setdefault("curation_status", "flagged")
        d["trees"].append(t)
        print("added", t["id"])
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(city, "now", len(d["trees"]))


if __name__ == "__main__":
    main()
