"""Merge the 2026-12-29 pick from the Haut-Rhin register into data/cities/.

    python3 scripts/build_haut_rhin_2026_12_29.py [--check]

Reads data/research/haut-rhin-dec29-source.py (trees), -places.py (place texts),
-titles.py (names in nine languages) and the register file. Writes the titles
to haut-rhin-dec29-titles.json for tree_titles.py --apply. Re-runnable: a tree
already in its place is left alone. APP FIRST (findable.py).
"""
import json
import math
import os
import runpy
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, R, ROOT, check, save

SLUG = "haut-rhin-arbres-remarquables"
URL = "https://datalsace.maps.arcgis.com/apps/MapSeries/index.html?appid=914d66c8da30406990ab1497559f2c1f"
REGISTER = {"name": "Arbres remarquables du Haut-Rhin (Collectivité européenne d'Alsace, 2016)", "url": URL}
SPECIES = {
    "judas": "Judas Tree (Cercis siliquastrum)", "oak": "Pedunculate Oak (Quercus robur)",
    "sessileoak": "Sessile Oak (Quercus petraea)", "plane": "London Plane (Platanus x acerifolia)",
    "weepingbeech": "Weeping Beech (Fagus sylvatica 'Pendula')", "beech": "European Beech (Fagus sylvatica)",
    "twistedbeech": "European Beech (Fagus sylvatica)", "biglime": "Large-leaved Lime (Tilia platyphyllos)",
    "smalllime": "Small-leaved Lime (Tilia cordata)", "sequoia": "Giant Sequoia (Sequoiadendron giganteum)",
    "douglas": "Douglas Fir (Pseudotsuga menziesii)", "service": "Service Tree (Sorbus domestica)",
    "chestnut": "Sweet Chestnut (Castanea sativa)", "baldcypress": "Bald Cypress (Taxodium distichum)",
    "sycamore": "Sycamore (Acer pseudoplatanus)", "poplar": "Black Poplar (Populus nigra)",
    "elm": "Field Elm (Ulmus minor)", "whitepine": "Eastern White Pine (Pinus strobus)",
    "silverfir": "Silver Fir (Abies alba)", "willow": "White Willow (Salix alba)",
    "larch": "European Larch (Larix decidua)", "pear": "European Pear (Pyrus communis)",
}
# Several stems or several trees measured as one: the girth stays in the story only.
NO_GIRTH = {"mst_001", "tha_002", "gbw_003", "mlh_001"}
PHOTOS = {}


def src(name):
    return runpy.run_path(os.path.join(R, "haut-rhin-dec29-%s.py" % name))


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
    com = row[4]  # the register misspells some communes
    if i is None:
        note = ("The tree's own point in the sources, "
                "compared with the IGN aerial photograph.")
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
        t["official_register"] = dict(REGISTER, name="%s, %s" % (REGISTER["name"], "no. %d" % e["fid"]))
        t["verify_notes"] = "Alive: crown on the IGN aerial photograph, looked at 2026-12-29. Register survey 2006 to 2011, export of 2016-01-11."
    else:
        t["verify_notes"] = "Not in the register's rows; from its own sources. Compared with the IGN aerial photograph, 2026-12-29."
    return slug, t


def main():
    reg = {e["fid"]: e for e in json.load(open(os.path.join(ROOT, "data", "registers", SLUG + ".json"),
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
    save(os.path.join(R, "haut-rhin-dec29-titles.json"), {k: v for k, v in titles.items() if k != "en"})


if __name__ == "__main__":
    main()
