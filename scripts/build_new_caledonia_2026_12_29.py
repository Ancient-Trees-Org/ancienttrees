"""Merge the 2026-12-29 pick from Noumea's town plan register into data/cities/, plus three trees outside the city.

    python3 scripts/build_new_caledonia_2026_12_29.py [--check]

Reads data/research/new-caledonia-dec29-{source,places,titles}.py and the
register file. Writes new-caledonia-dec29-titles.json for tree_titles.py
--apply. Re-runnable: a tree already in its place is left alone. APP FIRST.
"""
import json
import os
import runpy
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, R, ROOT, check, save

SLUG = "noumea-arbres-remarquables"
URL = "https://www.arcgis.com/home/item.html?id=bd092c4a648b4012a28b048affa8ec1c"
ATLAS = ("https://www.noumea.nc/sites/default/files/noumea-pratique-urbanisme-pud-2026/annexes/"
         "annexe-tome-2-atlas-arbres-remarquables-pud-m4-0.pdf")
REGISTER = "PUD, Ville de Nouméa, 01/10/2026, Arbres remarquables"
SPECIES = {
    "fig": "Fig (Ficus sp.)", "pacificbanyan": "Pacific Banyan (Ficus prolixa)",
    "rubberfig": "Rubber Fig (Ficus elastica)", "baobab": "Baobab (Adansonia digitata)",
    "oilpalm": "Oil Palm (Elaeis guineensis)", "cookpine": "Cook Pine (Araucaria columnaris)",
    "niaouli": "Niaouli (Melaleuca quinquenervia)", "poinciana": "Royal Poinciana (Delonix regia)",
    "terminalia": "Terminalia (Terminalia sp.)", "pandanus": "Screwpine (Pandanus tectorius)",
    "royalpalm": "Caribbean Royal Palm (Roystonea oleracea)",
    "sandalwood": "New Caledonian Sandalwood (Santalum austrocaledonicum)",
    "yellowflame": "Yellow Flame Tree (Peltophorum pterocarpum)", "frangipani": "Frangipani (Plumeria rubra)",
    "kauri": "New Caledonian Kauri (Agathis lanceolata)",
}
NOTES = {
    "nou_001": "The museum booklet tells the story of the banyan 'du quai Jules Ferry' with a photograph; this is the only listed banyan on that street and the photograph matches. The booklet calls it Ficus prolixa, an iNaturalist observer Ficus obliqua (2022), the register Ficus sp., so it stays at the genus.",
    "nou_002": "Register: 4 m diameter at the base, so not a chest-height girth and left out of girth_cm. Photographed alive on iNaturalist 2023-02-26.",
    "nou_003": "Photographed alive on iNaturalist 2021-10-03 and in the atlas.",
    "nou_004": "Species as the register gives it.",
    "nou_005": "The wall banyan down the road is register number A114, folded in here.",
    "nou_006": "Crown about 30 m across, measured on the aerial image.",
    "nou_014": "Register numbers A99 and A100, one entry.",
    "nou_018": "A11; A12 stands on the same car park.",
    "nou_019": "Register numbers A142 and A143, one entry.",
    "nou_021": "The register writes Peltophorum ferrugineum, an old name of P. pterocarpum.",
}


def src(name):
    return runpy.run_path(os.path.join(R, "new-caledonia-dec29-%s.py" % name))


def build(row, reg, names):
    tid, slug, num, kind, prec, address, story, rec, access, x = row
    e = reg.get("A%s" % num)
    lat, lon = x.get("ll") or (e["latitude"], e["longitude"])
    com = x.get("com") or "Nouméa"
    if e:
        pin = ("The city's register point; the crown stands there on the aerial image." if prec == "confirmed" else
               "The city's register point; the aerial image does not show which crown it is.")
        notes = "Alive: in the register in force since 2026-10-01, with photographs in the atlas, looked at 2026-12-29. " + NOTES.get(tid, "")
    else:
        pin, notes = x["pin"], x["note"]
    t = {"id": tid, "name": names[tid], "species": SPECIES[kind], "story": story, "how_to_recognise": rec,
         "access": access,
         "location": {"address": "%s, %s, New Caledonia" % (address, com), "latitude": round(lat, 6),
                      "longitude": round(lon, 6), "neighbourhood": address.split(", ")[-1] if e else com},
         "location_precision": prec, "pin_source": pin,
         "verified_sources": ([URL, ATLAS] if e else []) + x.get("s", []), "curation_status": "flagged",
         "photo": dict(MISSING), "age_min": None, "age_max": None, "verify_notes": notes.strip()}
    if x.get("a"):
        t["age_estimate"], t["age_min"], t["age_max"] = x["a"]
        t["age_basis"] = "source"
    for k, f in (("g", "girth_cm"), ("h", "height_m")):
        if x.get(k):
            t[f] = x[k]
    if x.get("paid"):
        t["paid_entry"] = True
    if x.get("bt"):
        t["best_time"] = dict(zip(("months", "kind", "label"), x["bt"]))
    if e:
        t["official_register"] = {"name": "%s, no. A%s" % (REGISTER, num), "url": ATLAS}
    return slug, t


def main():
    reg = {e["number"]: e for e in json.load(open(os.path.join(ROOT, "data", "registers", SLUG + ".json"),
                                                  encoding="utf-8"))["entries"]}
    titles, places, by, bad = src("titles")["titles"](), src("places")["P"], {}, False
    for row in src("source")["T"]:
        slug, t = build(row, reg, titles["en"])
        _, errs = check(t)
        if errs:
            print(t["id"], errs)
            bad = True
        by.setdefault(slug, []).append(t)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in by.items():
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            d = json.load(open(path, encoding="utf-8"))
        else:
            c, intro, meta, qm, qa, qc, faq, hero, oldest = places[slug]
            d = {"city": c, "country": "New Caledonia", "status": "needs_curation", "intro": intro,
                 "meta_description": meta, "question_meta": qm, "question_answer": qa, "question_context": qc,
                 "faq": [{"q": q, "a": a} for q, a in faq], "hero_tree_id": hero, "trees": []}
            if oldest:
                d["oldest_tree_id"] = oldest
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        save(path, d)
        print(slug, len(d["trees"]))
    save(os.path.join(R, "new-caledonia-dec29-titles.json"), {k: v for k, v in titles.items() if k != "en"})


if __name__ == "__main__":
    main()
