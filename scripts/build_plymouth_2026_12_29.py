"""Merge the 2026-12-29 Plymouth (England) run into data/cities/plymouth.json.

    python3 scripts/build_plymouth_2026_12_29.py [--check]

The picks from the city's ancient trees survey (data/registers/plymouth-ancient-trees.json).
Reads plymouth-dec29-trees.json and -places.json in data/research/, which
data/research/plymouth-dec29-source.py writes. Re-runnable: a tree already in
its place is left alone. APP FIRST (findable.RESEARCH_OPEN_COUNTRIES).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, R, TREE_FIELDS, check, save


def main():
    trees = json.load(open(os.path.join(R, "plymouth-dec29-trees.json"), encoding="utf-8"))
    places = json.load(open(os.path.join(R, "plymouth-dec29-places.json"), encoding="utf-8"))
    out, bad = [], False
    for raw in trees:
        t = {k: raw[k] for k in TREE_FIELDS + ["location_site"] if raw.get(k) not in (None, "", [])}
        t["age_min"], t["age_max"] = raw.get("age_min"), raw.get("age_max")
        t.setdefault("photo", dict(MISSING))
        t["curation_status"] = "flagged"
        n, errs = check(t)
        errs = [e for e in errs if not (e.startswith("story") and n <= 100)]
        print(t["id"], n, "words", t["photo"]["status"], errs or "ok")
        bad = bad or bool(errs)
        out.append(t)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    path = os.path.join(CITIES, "plymouth.json")
    d = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"trees": []}
    d = {**places["plymouth"], "trees": d["trees"]}
    have = {x["id"] for x in d["trees"]}
    d["trees"] += [t for t in out if t["id"] not in have]
    save(path, d)
    print("plymouth", len(d["trees"]))


if __name__ == "__main__":
    main()
