"""Merge the first Sweden-giants pass (Hidde, 2026-12-11: "Alleen Zweden") into data/cities.

Three new one-tree places: Höör, Ulricehamn, Nässjö. Kvilleken, Ekebyhovseken and Old Tjikko
were already live (rkm_001, eke_001, ful_001); the pass's leads stay in data/leads/sweden-giants.json.
Usage: python3 scripts/build_sweden_2026_12_11.py [--check]
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECK = "--check" in sys.argv
PREFIX = {"hoor": "hor", "ulricehamn": "ulh", "nassjo": "nsj"}
DROP = {"place", "place_name", "recognise"}

trees = json.load(open(os.path.join(ROOT, "data/research/sweden-giants-written.json"), encoding="utf-8"))
places = json.load(open(os.path.join(ROOT, "data/research/sweden-giants-places.json"), encoding="utf-8"))
released = []
for t in trees:
    slug = t["place"]
    p = os.path.join(ROOT, "data/cities", f"{slug}.json")
    if os.path.exists(p):
        sys.exit(f"{slug} exists; this script only makes new places")
    tid = f"{PREFIX[slug]}_001"
    tree = {k: v for k, v in t.items() if k not in DROP}
    tree["id"] = tid
    if t.get("recognise"):
        tree["how_to_recognise"] = t["recognise"]
    h = dict(places[slug])
    h.setdefault("country", "Sweden")
    doc = {"city": h.pop("city"), "country": h.pop("country"), "status": "needs_curation", **h,
           "hero_tree_id": tid, "oldest_tree_id": tid, "trees": [tree]}
    released.append(tid)
    print(slug, tid, tree["name"], len(tree["story"].split()), "words")
    if not CHECK:
        with open(p, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
rp = os.path.join(ROOT, "data/app-first-released.json")
rel = json.load(open(rp, encoding="utf-8"))
ids = rel.get("ids") or []
for tid in released:
    if tid not in ids:
        ids.append(tid)
rel["ids"] = ids
print("released", released)
if not CHECK:
    with open(rp, "w", encoding="utf-8") as f:
        json.dump(rel, f, ensure_ascii=False, indent=2)
        f.write("\n")
