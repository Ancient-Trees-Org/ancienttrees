"""Merge the 2026-12-04 Irish pass into data/cities.

    python3 scripts/build_ireland_2026_12_04.py [--check]

Hidde, 2026-12-04 ("Yes, both"), before his interview on RTÉ Radio 1's
Mooney Goes Wild on Sunday 12-06: the own-research pause lifted for Ireland
only, so Irish listeners find trees near them (the Republic had 48, most in
Dublin and Cork). One verify pass over the Heritage Trees of Ireland register
(724 rows, CC BY 4.0; 646 rejected into data/leads/ireland.json, mostly
private ground), then three write passes. Every tree rests on the register
plus a life check, approximate 100 m pin, flagged, no photograph. New places
are built from data/research/<slug>-place.json. APP FIRST holds: no reader
content yet, so findable.app_only() keeps them off the web as pages; their
pins show on the web maps.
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
RENAME = {"galway-university": "galway"}  # the place is the city

PLAN = {
    "adare": ["adr_001", "adr_002"], "altamont": ["atm_001"], "ards": ["ard_001"],
    "avondale": ["avd_001", "avd_002"], "ballyseedy-wood": ["trl_001", "trl_002"],
    "birr": ["bir_004"], "bunratty": ["bnu_001"], "castlecomer": ["cmr_001"],
    "castletown": ["ctl_001"], "clonegal": ["cgl_001", "cgl_002"], "clonfert": ["cfn_001", "cfn_002"],
    "cong": ["cng_001"], "courtown": ["cwn_001"], "curraghchase": ["cch_001"],
    "doneraile": ["dnr_001", "dnr_002", "dnr_003"], "duleek": ["dlk_001"], "dun-a-ri": ["dar_001"],
    "emo": ["emo_002"], "enniskerry": ["enk_002", "enk_003"], "galway-university": ["nug_001"],
    "glenveagh": ["gvh_001", "gvh_002"], "gort": ["gor_002"], "hazelwood-sligo": ["hzw_001"],
    "hollywood-wicklow": ["hlw_001"], "inistioge": ["wds_003"], "johnstown-castle": ["jhn_001", "jhn_002"],
    "kells-bay": ["kbg_001"], "kilbixy": ["kbx_001"], "killarney": ["kly_002", "kly_003", "kly_004", "kly_005"],
    "killeighter": ["klg_001"], "kilmacurragh": ["kmc_001", "kmc_002"], "kilmore-cavan": ["kmr_001"],
    "lismore": ["lsm_001"], "lough-gur": ["lgr_001"], "lough-key": ["lkf_001"], "loughcrew": ["lcw_001"],
    "mote-park": ["rcm_001", "rcm_002", "rcm_003"], "mountrath": ["mtr_001"], "oldbridge": ["obd_001"],
    "portumna": ["ptm_001", "ptm_002"], "skibbereen": ["skb_001"], "strokestown": ["skp_001", "skp_002"],
    "tomnafinnoge": ["tnw_001"], "waterford": ["wtf_001"],
}
# wxf_001 held: its pin is on Main Street in Bunclody, its address says Wexford town
# (the east writer caught it); it waits for the address and a bunclody slug.
SPECIES = {"Holly (Ilex aquifolium)": "Common Holly (Ilex aquifolium)",  # hard rule 9
           "Common Alder (Alnus glutinosa)": "Black Alder (Alnus glutinosa)",
           "Common Ash (Fraxinus excelsior)": "European Ash (Fraxinus excelsior)"}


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
    live, known = set(), set()
    for f in glob.glob(os.path.join(C, "*.json")):
        for t in json.load(open(f, encoding="utf-8")).get("trees", []):
            live.add(t["id"])
            known.add(t.get("species"))
    bad, built = False, []
    for slug, ids in PLAN.items():
        src = json.load(open(os.path.join(R, slug + "-verified.json"), encoding="utf-8"))
        city = RENAME.get(slug, slug)
        path = os.path.join(C, city + ".json")
        place = None
        if not os.path.exists(path):
            pp = os.path.join(R, slug + "-place.json")
            if not os.path.exists(pp):
                print(slug, "MISSING place file")
                bad = True
                continue
            place = json.load(open(pp, encoding="utf-8"))
            for k in ("city", "intro", "meta_description"):
                if not place.get(k):
                    print(slug, "place lacks", k)
                    bad = True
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
            t["species"] = SPECIES.get(t.get("species"), t.get("species"))
            if t["species"] not in known:
                print(slug, tid, "species not used anywhere yet:", t["species"])
            errs = check(t)
            if errs:
                print(slug, tid, errs)
                bad = True
            t.setdefault("photo", dict(MISSING))
            t.setdefault("curation_status", "flagged")
            trees.append(t)
        built.append((city, path, place, trees))
    print(sum(len(b[3]) for b in built), "trees,", sum(1 for b in built if b[2]), "new places")
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for city, path, place, trees in built:
        if not trees:
            continue
        if place:
            d = {"city": place["city"], "country": "Ireland", "status": "needs_curation",
                 "intro": place["intro"], "meta_description": place["meta_description"],
                 "hero_tree_id": trees[0]["id"], "oldest_tree_id": oldest(trees), "trees": []}
        else:
            d = json.load(open(path, encoding="utf-8"))
        d["trees"].extend(trees)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(city, "now", len(d["trees"]))


if __name__ == "__main__":
    main()
