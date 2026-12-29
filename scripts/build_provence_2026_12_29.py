"""Merge the 2026-12-29 pick from the Provence-Alpes-Cote d'Azur register into data/cities/.

    python3 scripts/build_provence_2026_12_29.py [--check]

Reads data/research/provence-dec29-source.py (trees), -places.py (place texts),
-titles.py (names in nine languages) and the register file. Writes the titles
to provence-dec29-titles.json for tree_titles.py --apply. Re-runnable: a tree
already in its place is left alone. APP FIRST (findable.py).
"""
import json
import math
import os
import runpy
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, R, ROOT, check, save

SLUG = "provence-dreal-arbres-remarquables"
URL = "https://www.data.gouv.fr/datasets/673788602681d108c1c2538a"
REGISTER = {"name": "Arbres remarquables de Provence-Alpes-Côte d'Azur (DREAL PACA)", "url": URL}
SPECIES = {
    "ash": "European Ash (Fraxinus excelsior)", "spanishfir": "Spanish Fir (Abies pinsapo)",
    "limes": "Large-leaved Lime (Tilia platyphyllos)", "lime": "Large-leaved Lime (Tilia platyphyllos)",
    "sullylime": "Large-leaved Lime (Tilia platyphyllos)", "silverfir": "Silver Fir (Abies alba)",
    "beech": "European Beech (Fagus sylvatica)", "thurifera": "Spanish Juniper (Juniperus thurifera)",
    "larch": "European Larch (Larix decidua)", "wolflarch": "European Larch (Larix decidua)",
    "cembro": "Swiss Pine (Pinus cembra)", "dancer": "Swiss Pine (Pinus cembra)",
    "sycamores": "Sycamore (Acer pseudoplatanus)", "sequoia": "Giant Sequoia (Sequoiadendron giganteum)",
    "sequoias": "Giant Sequoia (Sequoiadendron giganteum)", "opalus": "Italian Maple (Acer opalus)",
    "orientalplane": "Oriental Plane (Platanus orientalis)", "giantplane": "Oriental Plane (Platanus orientalis)",
    "cypress": "Mediterranean Cypress (Cupressus sempervirens)", "cypresses": "Mediterranean Cypress (Cupressus sempervirens)",
    "chestnut": "Sweet Chestnut (Castanea sativa)", "libertypoplar": "Black Poplar (Populus nigra)",
    "walnut": "Common Walnut (Juglans regia)", "servicetree": "Service Tree (Sorbus domestica)",
    "wildpear": "Wild Pear (Pyrus pyraster)", "willows": "White Willow (Salix alba)",
    "libancedar": "Cedar of Lebanon (Cedrus libani)", "atlascedar": "Atlas Cedar (Cedrus atlantica)",
    "atlascedars": "Atlas Cedar (Cedrus atlantica)", "hackberry": "Mediterranean Hackberry (Celtis australis)",
    "hackberries": "Mediterranean Hackberry (Celtis australis)", "horsechestnut": "Horse Chestnut (Aesculus hippocastanum)",
    "almondpear": "Almond-leaved Pear (Pyrus spinosa)", "downyoak": "Downy Oak (Quercus pubescens)",
    "holmoak": "Holm Oak (Quercus ilex)", "londonplane": "London Plane (Platanus x acerifolia)",
    "londonplanes": "London Plane (Platanus x acerifolia)", "whitepoplar": "White Poplar (Populus alba)",
    "almond": "Almond (Prunus dulcis)",
    "olive": "Olive (Olea europaea)", "elm": "Field Elm (Ulmus minor)", "quille": "Aleppo Pine (Pinus halepensis)",
}
# Several stems or several trees measured as one, a tree that broke, or sources that disagree: the girth
# stays in the story and out of the field that lists compare.
NO_GIRTH = {"slu_003", "vey_002", "cpx_003", "mtx_001", "glt_001", "orp_004", "sfm_003", "ptx_004", "gap_006"}
WM = "https://upload.wikimedia.org/wikipedia/commons/"
# All three looked at on full size on 2026-12-29.
PHOTOS = {
    "mtx_001": {"url": WM + "8/86/Olivier_de_Roquebrune_Cap-Martin.jpg", "license": "Public domain",
                "attribution": "Tangopaso, Wikimedia Commons",
                "attribution_url": "https://commons.wikimedia.org/wiki/File:Olivier_de_Roquebrune_Cap-Martin.jpg",
                "status": "approved", "width": 2112, "height": 2816, "taken_month": 4},
    "sdp_001": {"url": WM + "e/ec/Le_Platane_G%C3%A9ant_De_Provence_%C3%A0_Lamanon.JPG", "license": "Public domain",
                "attribution": "Nemausquale, Wikimedia Commons",
                "attribution_url": "https://commons.wikimedia.org/wiki/File:Le_Platane_G%C3%A9ant_De_Provence_%C3%A0_Lamanon.JPG",
                "status": "approved", "width": 3721, "height": 2103, "taken_month": 11},
}


def src(name):
    return runpy.run_path(os.path.join(R, "provence-dec29-%s.py" % name))


def number(v):
    try:
        return float(str(v).replace(",", "."))
    except ValueError:
        return None


def build(row, reg, names):
    tid, slug, i, kind, _, story, rec, access, x = row
    e = reg.get(i)
    lat, lon = x.get("ll") or (e["latitude"], e["longitude"])
    if x.get("d"):
        lat += x["d"][0] / 111320
        lon += x["d"][1] / (111320 * math.cos(math.radians(lat)))
    com = x.get("com") or e["commune"]
    if i is None:
        note = ("The tree's own point on OpenStreetMap or in the sources, "
                "and one crown stands there on the IGN aerial photograph.")
    elif x["p"] == "confirmed":
        note = "Register point, checked on the IGN aerial photograph: one crown or group stands there."
    else:
        note = "Register point. The aerial photograph does not show which crown it is, or the crown stands beside the point."
    t = {"id": tid, "name": names[tid], "species": SPECIES[kind], "story": story, "how_to_recognise": rec,
         "access": x.get("acc") or access,
         "location": {"address": "%s, France" % com, "latitude": round(lat, 6), "longitude": round(lon, 6),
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
    height = x.get("h") or (e and number(e["height_m"]))
    if height:
        t["height_m"] = height
    if x.get("paid"):
        t["paid_entry"] = True
    if x.get("bt"):
        t["best_time"] = dict(zip(("months", "kind", "label"), x["bt"]))
    if i:
        t["official_register"] = dict(REGISTER, name="%s, %s" % (REGISTER["name"], e["code"]))
        t["verify_notes"] = "Alive: crown on the IGN aerial photograph, looked at 2026-12-29. Register survey 2003 to 2019."
    else:
        t["verify_notes"] = "Not in the register's rows; from its own sources. Crown on the IGN aerial photograph, 2026-12-29."
    return slug, t


def main():
    reg = {e["row"]: e for e in json.load(open(os.path.join(ROOT, "data", "registers", SLUG + ".json"),
                                               encoding="utf-8"))["entries"]}
    titles, places, by, bad = src("titles")["titles"](), src("places")["P"], {}, False
    for row in src("source")["T"]:
        slug, t = build(row, reg, titles["en"])
        n, errs = check(t)
        errs = [e for e in errs if not (e.startswith("story") and 8 <= n <= 110)]
        if errs:
            print(t["id"], errs)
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
    save(os.path.join(R, "provence-dec29-titles.json"), {k: v for k, v in titles.items() if k != "en"})


if __name__ == "__main__":
    main()
