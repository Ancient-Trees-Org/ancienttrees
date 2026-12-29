"""Merge the 2026-12-29 Canadian city pass (Calgary, Edmonton, Halifax,
Winnipeg, three Vancouver photographs) into data/cities/.

    python3 scripts/build_canada_2026_12_29.py

Hidde, 2026-12-29: the empty big cities (DECISIONS.md). Reads
data/research/canada-dec29-written.json. APP FIRST. Re-runnable: a tree or
photograph already in its place is left alone.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CITIES = os.path.join(ROOT, "data", "cities")


def main():
    src = json.load(open(os.path.join(ROOT, "data", "research", "canada-dec29-written.json"), encoding="utf-8"))
    for slug, part in src["places"].items():
        path = os.path.join(CITIES, slug + ".json")
        d = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"trees": []}
        trees = d.pop("trees")
        d.update(part["page"])
        have = {t["id"] for t in trees}
        for t in part["trees"]:
            assert "\u2014" not in t["story"] and len(t["how_to_recognise"]) < 240, t["id"]
            if t["id"] not in have:
                trees.append(dict(t, photo={"url": None, "license": None, "attribution": None, "status": "missing"},
                                  curation_status="flagged"))
        d["trees"] = trees
        save(path, d)
        print(slug, len(trees))
    path = os.path.join(CITIES, "vancouver.json")
    d = json.load(open(path, encoding="utf-8"))
    for t in d["trees"]:
        if t["id"] in src["photos"] and not (t.get("photo") or {}).get("url"):
            t["photo"] = src["photos"][t["id"]]
            print("photo", t["id"])
    save(path, d)


def save(path, d):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main()
