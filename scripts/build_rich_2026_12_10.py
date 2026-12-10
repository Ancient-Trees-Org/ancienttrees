"""Merge the 2026-12-10 passes for Switzerland, Norway, Sweden and Luxembourg.

    python3 scripts/build_rich_2026_12_10.py [--check]

Hidde, 2026-12-10 ("zwitserland en noorwegen en zweden doen daar is money",
"en luxemburg"): the own-research pause lifted for these four countries before
big-name press there (findable.RESEARCH_OPEN_COUNTRIES). Register-led passes:
Zurich (Baumkataster, CC0), Basel (Baumkataster Basel-Stadt, CC BY 4.0),
Luxembourg City (ANF register), Stockholm (Lansstyrelsen skyddsvarda trad);
from-zero passes for Oslo and Lucerne gave one tree each; Bern and Lugano none.
Stockholm's sto_015 to sto_018 have nothing a visitor could tell them apart by
(no photo, approximate pin, no recognition line) and go to data/leads instead.
Their web pages are released through data/app-first-released.json within the
pace of 25 a day (RELEASE below); the rest stays app-only until a later day.
"""
import glob, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, "data", "research")
C = os.path.join(ROOT, "data", "cities")
TREE_FIELDS = ["id", "name", "species", "age_estimate", "age_min", "age_max", "age_basis",
               "girth_cm", "height_m", "location", "location_site", "story", "how_to_recognise",
               "verified_sources", "official_register", "access", "paid_entry", "best_time",
               "photo", "location_precision", "pin_source", "curation_status"]
MISSING = {"url": None, "license": None, "attribution": None, "status": "missing"}
BANNED = ["hidden gem", "must-see", "breathtaking", "nestled", "majestic", "stunning", "iconic",
          "a testament to", "—", "–", "!"]
COUNTRY = {"zurich": "Switzerland", "basel": "Switzerland", "lucerne": "Switzerland",
           "oslo": "Norway", "stockholm": "Sweden", "luxembourg-city": "Luxembourg"}
PLAN = {
    "zurich": ["zur_005", "zur_006", "zur_007", "zur_008", "zur_009", "zur_010", "zur_011", "zur_012"],
    "basel": ["bsl_001", "bsl_002", "bsl_003", "bsl_004", "bsl_005"],
    "luxembourg-city": ["lux_011", "lux_012", "lux_013", "lux_014", "lux_015", "lux_016", "lux_017"],
    "stockholm": ["sto_010", "sto_011", "sto_012", "sto_013", "sto_014"],
    "oslo": ["osl_007"],
    "lucerne": ["lzn_001"],
}
TO_LEADS = {"stockholm": ["sto_015", "sto_016", "sto_017", "sto_018"]}
# Web pages today, 25 (the pace); Oslo and Lucerne the next day.
RELEASE = PLAN["zurich"] + PLAN["basel"] + PLAN["luxembourg-city"] + PLAN["stockholm"]


def check(t):
    errs = []
    n = len((t.get("story") or "").split())
    if not 150 <= n <= 250:
        errs.append(f"story {n} words")
    blob = json.dumps(t, ensure_ascii=False).lower()
    for b in BANNED:
        if b.lower() in blob:
            errs.append("banned " + repr(b))
    rec = t.get("how_to_recognise", "")
    if not rec or len(rec) >= 240:
        errs.append("recognise missing or too long (%d)" % len(rec))
    return errs


def oldest(trees):
    return max(trees, key=lambda t: (t.get("age_max") or t.get("age_min") or 0))["id"]


def main():
    live = set()
    for f in glob.glob(os.path.join(C, "*.json")):
        for t in json.load(open(f, encoding="utf-8")).get("trees", []):
            live.add(t["id"])
    bad, built = False, []
    for slug, ids in PLAN.items():
        src = json.load(open(os.path.join(R, slug + "-verified.json"), encoding="utf-8"))
        path = os.path.join(C, slug + ".json")
        place = None
        if not os.path.exists(path):
            place = json.load(open(os.path.join(R, slug + "-place.json"), encoding="utf-8"))
        trees = []
        for tid in ids:
            if tid in live:
                print(tid, "already live")
                continue
            t = next((x for x in src if isinstance(x, dict) and x.get("id") == tid), None)
            if t is None:
                print(slug, tid, "MISSING")
                bad = True
                continue
            t = {k: t[k] for k in TREE_FIELDS if t.get(k) not in (None, "", [])}
            errs = check(t)
            if errs:
                print(slug, tid, errs)
                bad = True
            t.setdefault("photo", dict(MISSING))
            t.setdefault("curation_status", "flagged")
            trees.append(t)
        built.append((slug, path, place, trees))
    print(sum(len(b[3]) for b in built), "trees,", sum(1 for b in built if b[2]), "new places")
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, path, place, trees in built:
        if not trees:
            continue
        if place:
            d = {"city": place["city"], "country": COUNTRY[slug], "status": "needs_curation",
                 "intro": place["intro"], "meta_description": place["meta_description"],
                 "hero_tree_id": trees[0]["id"], "oldest_tree_id": oldest(trees), "trees": []}
        else:
            d = json.load(open(path, encoding="utf-8"))
        d["trees"].extend(trees)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(slug, "now", len(d["trees"]))
    # Unfindable trees become leads, with their research kept.
    for slug, ids in TO_LEADS.items():
        src = json.load(open(os.path.join(R, slug + "-verified.json"), encoding="utf-8"))
        lp = os.path.join(ROOT, "data", "leads", slug + ".json")
        doc = json.load(open(lp, encoding="utf-8")) if os.path.exists(lp) else {"leads": [], "blocked": []}
        rows = doc["leads"] if isinstance(doc, dict) else doc
        have = {r.get("id") for r in rows if isinstance(r, dict)}
        for tid in ids:
            t = next(x for x in src if x.get("id") == tid)
            if tid in have:
                continue
            t = dict(t)
            t["why"] = ("Register giant with nothing a visitor could tell it apart by: approximate pin, "
                        "no photo, no recognition line. Ships when a reader's photo or GPS fix finds it.")
            rows.append(t)
        with open(lp, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
    rp = os.path.join(ROOT, "data", "app-first-released.json")
    rel = json.load(open(rp, encoding="utf-8"))
    ids = rel.get("ids") or []
    for tid in RELEASE:
        if tid not in ids:
            ids.append(tid)
    rel["ids"] = ids
    rel["note"] = rel["note"] + (" Third exception, Hidde 2026-12-10, rich countries before big-name press "
                                 "(\"zwitserland en noorwegen en zweden doen daar is money\", \"en luxemburg\"): "
                                 "the new Zurich, Basel, Luxembourg City and Stockholm trees, 25, within the day's pace; "
                                 "Oslo and Lucerne follow on a later day.")
    with open(rp, "w", encoding="utf-8") as f:
        json.dump(rel, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("released", len(RELEASE))


if __name__ == "__main__":
    main()
