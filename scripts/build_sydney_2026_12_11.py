"""Merge the 2026-12-11 Sydney passes into data/cities/sydney.json.

    python3 scripts/build_sydney_2026_12_11.py [--check]

Australia reopened for our own research that day (Hidde: "Alleen Australië";
Sydney had 293 new phones in 30 days against 9 trees). Three verify passes:
a web sweep (Bland Oak, Prince Alfred Square bunya), the National Register of
Big Trees as finding aid (Children's Fig, Centennial Park and Queens Park
trees), and the register's own map points as pins (DECISIONS.md 2026-12-11),
which placed the Royal Botanic Garden group, the Double Bay kauri and
Elizabeth Farm's olives and elm. One write pass (Opus) wrote the stories into
data/research/sydney-verified.json first (BRIEF_WRITING.md).

APP FIRST: every tree here is new with no reader content, so findable.app_only()
keeps them off the web until a reader adds to one; they go to the app at once.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "data", "research", "sydney-verified.json")
CITY = os.path.join(ROOT, "data", "cities", "sydney.json")
TREE_FIELDS = ["id", "name", "species", "age_estimate", "age_min", "age_max", "age_basis",
               "girth_cm", "height_m", "location", "location_site", "story", "how_to_recognise",
               "verified_sources", "official_register", "access", "paid_entry", "best_time",
               "photo", "location_precision", "pin_source", "curation_status", "verify_notes"]
MISSING = {"url": None, "license": None, "attribution": None, "status": "missing"}
BANNED = ["hidden gem", "must-see", "breathtaking", "nestled", "majestic", "stunning", "iconic",
          "a testament to", "—", "–"]


def check(t):
    errs = []
    n = len((t.get("story") or "").split())
    if not 150 <= n <= 250:
        errs.append("story %d words" % n)
    blob = (t.get("story") or "") + " " + (t.get("how_to_recognise") or "")
    for b in BANNED:
        if b.lower() in blob.lower():
            errs.append("banned " + repr(b))
    rec = t.get("how_to_recognise", "")
    if not rec or len(rec) >= 240:
        errs.append("recognise missing or too long (%d)" % len(rec))
    return n, errs


def main():
    src = json.load(open(SRC, encoding="utf-8"))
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
    d = json.load(open(CITY, encoding="utf-8"))
    have = {x["id"] for x in d["trees"]}
    for t in built:
        if t["id"] in have:
            print(t["id"], "already live")
            continue
        t.setdefault("photo", dict(MISSING))
        t.setdefault("curation_status", "flagged")
        d["trees"].append(t)
        print("added", t["id"])
    with open(CITY, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("sydney now", len(d["trees"]))


if __name__ == "__main__":
    main()
