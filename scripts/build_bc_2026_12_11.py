"""Merge the 2026-12-11 British Columbia pass into data/cities/vancouver.json and a new
data/cities/victoria.json.

    python3 scripts/build_bc_2026_12_11.py [--check]

Canada reopened for our own research that day (Hidde: "ja open canada"; 318 new
phones in 30 days against 71 trees, almost none in BC). One verify pass (Sonnet)
and a session step placed Stanley Park and Victoria-area giants from the BC BigTree
Registry's points (a finding aid, DECISIONS.md 2026-12-11), each beside a dated
iNaturalist observation at the trunk or the park owner's page. One write pass
(Opus) wrote the stories into data/research/<city>-verified.json and the new
place's intro into data/research/victoria-city.json.

APP FIRST: every tree here is new with no reader content, so findable.app_only()
keeps them off the web until a reader adds to one; they go to the app at once.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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


def load_trees(city):
    src = json.load(open(os.path.join(ROOT, "data", "research", city + "-verified.json"), encoding="utf-8"))
    built, bad = [], False
    for raw in src:
        t = {k: raw[k] for k in TREE_FIELDS if raw.get(k) not in (None, "", [])}
        for k in ("age_min", "age_max"):
            if raw.get(k) is not None:
                t[k] = raw[k]
        n, errs = check(t)
        print(city, t["id"], n, "words", errs or "ok")
        bad = bad or bool(errs)
        built.append(t)
    return built, bad


def merge(path, trees, base=None):
    if os.path.exists(path):
        d = json.load(open(path, encoding="utf-8"))
    else:
        d = dict(base)
        d["trees"] = []
    have = {x["id"] for x in d["trees"]}
    for t in trees:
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
    print(os.path.basename(path), "now", len(d["trees"]))


def main():
    van, b1 = load_trees("vancouver")
    vic, b2 = load_trees("victoria")
    # Pass 2 the same day: two Victoria Garry oaks and two Toronto white oaks.
    tro, b3 = load_trees("toronto")
    city = json.load(open(os.path.join(ROOT, "data", "research", "victoria-city.json"), encoding="utf-8"))
    city.pop("trees", None)
    if b1 or b2 or b3 or "--check" in sys.argv:
        sys.exit(1 if (b1 or b2 or b3) else 0)
    merge(os.path.join(ROOT, "data", "cities", "vancouver.json"), van)
    merge(os.path.join(ROOT, "data", "cities", "victoria.json"), vic, base=city)
    merge(os.path.join(ROOT, "data", "cities", "toronto.json"), tro)


if __name__ == "__main__":
    main()
