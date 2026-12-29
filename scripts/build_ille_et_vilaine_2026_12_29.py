"""Merge the 2026-12-29 pick from the Ille-et-Vilaine register into data/cities/.

    python3 scripts/build_ille_et_vilaine_2026_12_29.py [--check]

Reads data/research/ille-et-vilaine-dec29-source.py (trees), -places.py (place
texts), -titles.py (names in nine languages) and the register file. Writes the
titles to ille-et-vilaine-dec29-titles.json for tree_titles.py --apply.
Re-runnable: a tree already in its place is left alone. APP FIRST (findable.py).
"""
import json
import os
import runpy
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, R, ROOT, check, save

SLUG = "ille-et-vilaine-mce-arbres-remarquables"
URL = "https://data.rennesmetropole.fr/explore/dataset/mce_arbre_remarquable/"
REGISTER = "Inventaire des arbres remarquables de Bretagne (Mce, Rennes)"
SPECIES = {
    "redwood": "Coast Redwood (Sequoia sempervirens)", "atlascedar": "Atlas Cedar (Cedrus atlantica)",
    "corkoak": "Cork Oak (Quercus suber)", "turkishhazel": "Turkish Hazel (Corylus colurna)",
    "libancedar": "Cedar of Lebanon (Cedrus libani)", "baldcypress": "Bald Cypress (Taxodium distichum)",
    "sequoia": "Giant Sequoia (Sequoiadendron giganteum)", "oak": "Pedunculate Oak (Quercus robur)",
    "holmoak": "Holm Oak (Quercus ilex)", "redcedar": "Western Red Cedar (Thuja plicata)",
    "copperbeech": "Copper Beech (Fagus sylvatica f. purpurea)", "holly": "Common Holly (Ilex aquifolium)",
    "montereypine": "Monterey Pine (Pinus radiata)", "chestnut": "Sweet Chestnut (Castanea sativa)",
    "londonplane": "London Plane (Platanus x acerifolia)", "lime": "Large-leaved Lime (Tilia platyphyllos)",
    "montereycypress": "Monterey Cypress (Cupressus macrocarpa)", "yew": "European Yew (Taxus baccata)",
    "pear": "European Pear (Pyrus communis)", "sessileoak": "Sessile Oak (Quercus petraea)",
}
# Several stems measured as one, or two sources that disagree: the girth stays in the story only.
NO_GIRTH = {"rnq_001", "rnq_006", "rnq_012"}
# Looked at on full size on 2026-12-29.
PHOTOS = {
    "ppt_001": {"url": "https://upload.wikimedia.org/wikipedia/commons/9/92/Ch%C3%AAne_des_Hindr%C3%A9s.jpg",
                "license": "CC BY-SA 4.0", "attribution": "Nessyduloch, Wikimedia Commons",
                "attribution_url": "https://commons.wikimedia.org/wiki/File:Ch%C3%AAne_des_Hindr%C3%A9s.jpg",
                "status": "approved", "width": 1200, "height": 900, "taken_month": 5},
}


def src(name):
    return runpy.run_path(os.path.join(R, "ille-et-vilaine-dec29-%s.py" % name))


def build(row, reg, names):
    tid, slug, i, kind, story, rec, access, x = row
    e = reg.get(i)
    com = x.get("com") or e["commune"]
    if x.get("view"):
        note = "The place on the public road or path from which the tree is seen. It stands 12 to 21 metres away, on private ground."
    elif x["p"] == "confirmed":
        note = "Point from the register, the city's tree inventory or the tree's own sources, checked on the IGN aerial photograph of May 2026: its crown stands there."
    else:
        note = "Placed from the register and the IGN aerial photograph of May 2026, which does not show for certain which crown it is."
    t = {"id": tid, "name": names[tid], "species": SPECIES[kind], "story": story, "how_to_recognise": rec,
         "access": access,
         "location": {"address": "%s, France" % com, "latitude": x["ll"][0], "longitude": x["ll"][1],
                      "neighbourhood": com},
         "location_precision": x["p"], "pin_source": note,
         "verified_sources": ([URL] if i else []) + x.get("s", []), "curation_status": "flagged",
         "photo": PHOTOS.get(tid, dict(MISSING)), "age_min": None, "age_max": None}
    if x.get("a"):
        t["age_estimate"], t["age_min"], t["age_max"] = x["a"]
        t["age_basis"] = "source"
    girth = x.get("g") or (e and e["girth_cm"])
    if girth and tid not in NO_GIRTH:
        t["girth_cm"] = int(girth)
    height = x.get("h") or (e and e["height_m"])
    if height:
        t["height_m"] = height
    if x.get("bt"):
        t["best_time"] = dict(zip(("months", "kind", "label"), x["bt"]))
    if i:
        t["official_register"] = {"name": "%s, no. %d" % (REGISTER, i), "url": URL}
        t["verify_notes"] = ("Alive: green crown on the IGN aerial photograph of May 2026, looked at 2026-12-29. "
                             "The register's age is an estimate from an undated visit since 1993, so the upper age adds 30 years.")
    else:
        t["verify_notes"] = "Not in the register's rows; from its own sources. Looked at on the IGN aerial photograph, 2026-12-29."
    return slug, t


def main():
    reg = {e["id"]: e for e in json.load(open(os.path.join(ROOT, "data", "registers", SLUG + ".json"),
                                              encoding="utf-8"))["entries"]}
    titles, places, by, bad = src("titles")["titles"](), src("places")["P"], {}, False
    for row in src("source")["T"]:
        slug, t = build(row, reg, titles["en"])
        n, errs = check(t)
        if errs:
            print(t["id"], n, errs)
            bad = True
        by.setdefault(slug, []).append(t)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in sorted(by.items()):
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            d = json.load(open(path, encoding="utf-8"))
        else:
            c, intro, meta, qm, qa, qc, faq, hero, oldest = places[slug]
            d = {"city": c, "country": "France", "status": "needs_curation", "intro": intro,
                 "meta_description": meta, "question_meta": qm, "question_answer": qa, "question_context": qc,
                 "faq": [{"q": q, "a": a} for q, a in faq], "hero_tree_id": hero, "trees": []}
            if oldest:
                d["oldest_tree_id"] = oldest
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        save(path, d)
        print(slug, len(d["trees"]))
    save(os.path.join(R, "ille-et-vilaine-dec29-titles.json"), {k: v for k, v in titles.items() if k != "en"})


if __name__ == "__main__":
    main()
