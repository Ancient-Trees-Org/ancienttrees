"""Merge the 2026-12-29 pick from Murcia's tree law (Ley 14/2016, annex I) into data/cities/.

    python3 scripts/build_murcia_2026_12_29.py [--check]

Reads data/research/murcia-dec29-source.py (trees), -places.py (place texts),
-titles.py (names in nine languages) and data/registers/murcia-ley-14-2016.json.
Writes murcia-dec29-titles.json for tree_titles.py --apply. Re-runnable: a tree
already in its place is left alone. APP FIRST (findable.py).
"""
import json
import os
import runpy
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, R, ROOT, check, save

BOE = "https://www.boe.es/buscar/act.php?id=BOE-A-2016-11095"
PNOA = "https://www.ign.es/wms-inspire/pnoa-ma"
NAME = "Catálogo de árboles monumentales de la Región de Murcia (Ley 14/2016, anexo I)"
SPECIES = {
    "thurifera": "Spanish Juniper (Juniperus thurifera)", "phoenicea": "Phoenician Juniper (Juniperus phoenicea)",
    "oxycedrus": "Prickly Juniper (Juniperus oxycedrus)", "holm": "Holm Oak (Quercus ilex)",
    "faginea": "Portuguese Oak (Quercus faginea)", "olive": "Olive (Olea europaea)", "walnut": "Common Walnut (Juglans regia)",
    "mastic": "Mastic Tree (Pistacia lentiscus)", "ash": "Narrow-Leaved Ash (Fraxinus angustifolia)",
    "hackberry": "Mediterranean Hackberry (Celtis australis)", "aleppo": "Aleppo Pine (Pinus halepensis)",
    "stonepine": "Stone Pine (Pinus pinea)", "poplar": "Black Poplar (Populus nigra)",
    "lombardy": "Lombardy Poplar (Populus nigra 'Italica')", "whitepoplar": "White Poplar (Populus alba)",
    "redgum": "River Red Gum (Eucalyptus camaldulensis)", "elm": "Field Elm (Ulmus minor)",
    "strawberry": "Strawberry Tree (Arbutus unedo)", "plane": "London Plane (Platanus x acerifolia)",
    "tamarisk": "Canary Tamarisk (Tamarix canariensis)", "sandarac": "Barbary Thuja (Tetraclinis articulata)",
    "carob": "Carob (Ceratonia siliqua)", "almond": "Almond (Prunus dulcis)", "fig": "Moreton Bay Fig (Ficus macrophylla)",
}


def src(name):
    return runpy.run_path(os.path.join(R, "murcia-dec29-%s.py" % name))


def build(row, reg, names, places):
    tid, slug, n, kind, _, _, story, rec, access, x = row
    e = reg.get(n)
    lat, lon = x.get("ll") or (e["latitude"], e["longitude"])
    town = "Águilas" if slug == "aguilas" else places[slug][0]
    precision = x.get("p", "confirmed")
    if precision == "confirmed":
        note = "The law's own point, laid on Spain's national aerial photograph (PNOA, June or July 2025): one crown stands on it."
    elif n:
        note = "The law's own point. " + x["note"]
    else:
        note = "The middle of the square; which of its crowns is the fig cannot be told from the aerial photograph."
    t = {"id": tid, "name": names[tid], "species": SPECIES[kind], "story": story, "how_to_recognise": rec, "access": access,
         "location": {"address": "%s, Murcia, Spain" % town if town != "Murcia" else "Murcia, Spain",
                      "latitude": round(lat, 6), "longitude": round(lon, 6), "neighbourhood": town},
         "location_precision": precision, "pin_source": note,
         "verified_sources": ([BOE] if n else []) + x.get("s", []) + [PNOA], "curation_status": "flagged",
         "photo": dict(MISSING), "age_min": None, "age_max": None}
    if x.get("a"):
        t["age_estimate"], t["age_min"], t["age_max"] = x["a"]
        t["age_basis"] = "source"
    girth = x["g"] if "g" in x else (e and e["girth_cm"])
    if girth:
        t["girth_cm"] = int(girth)
    height = x.get("h") or (e and e["height_m"])
    if height:
        t["height_m"] = height
    if x.get("bt"):
        t["best_time"] = dict(zip(("months", "kind", "label"), x["bt"]))
    if n:
        t["official_register"] = {"name": NAME, "url": BOE}
        t["verify_notes"] = ("Annex I row %d, \"%s\". Alive: living crown on the PNOA aerial photograph of summer 2025, looked at "
                             "2026-12-29. The 2020 update of the catalogue (BORM 141 of 2020-06-20) could not be read." % (n, e["name"]))
    else:
        t["verify_notes"] = ("Not in the law's annex. Part of the crown fell in June 2017 and the city cut it back; tall crowns stand in "
                             "the square on the PNOA photograph of summer 2025. No newer report on the tree itself was found.")
    return slug, t


def place(slug, P, trees):
    city, hero, intro, context = P[slug]
    tail = src("places")["TAIL"]
    h = next(t for t in trees if t["id"] == hero)
    short = h["name"]
    girth = "%s metres round" % (("%.2f" % (h["girth_cm"] / 100)).rstrip("0").rstrip("."))
    line = "%s in %s, Spain: %s, with its place on the map and how to find it." % (short, city, girth)
    faq = [{"q": "Can I visit %s?" % short.replace("The ", "the ", 1), "a": h["access"]},
           {"q": "How big is %s?" % short.replace("The ", "the ", 1),
            "a": "The region's tree law of 2016 lists it at %s and %s metres tall." % (girth, ("%g" % h["height_m"]))},
           {"q": "Who decided that these trees are special?",
            "a": "The Region of Murcia. Its tree law of 2016 prints a list of monumental trees, with the size and the place of each one, and protects them."}]
    d = {"city": city, "country": "Spain", "status": "needs_curation", "intro": intro, "meta_description": line,
         "question_meta": line,
         "question_answer": "The tree to see first in %s is %s, %s." % (city, short.replace("The ", "the ", 1), girth),
         "question_context": context + tail, "faq": faq, "hero_tree_id": hero, "trees": []}
    aged = [t for t in trees if t["age_max"]]
    if aged:
        d["oldest_tree_id"] = max(aged, key=lambda t: t["age_max"])["id"]
    return d


def main():
    reg = {e["row"]: e for e in json.load(open(os.path.join(ROOT, "data", "registers", "murcia-ley-14-2016.json"),
                                               encoding="utf-8"))["entries"]}
    titles, P, by, bad = src("titles")["titles"](), src("places")["P"], {}, False
    for row in src("source")["T"]:
        slug, t = build(row, reg, titles["en"], P)
        n, errs = check(t)
        errs = [e for e in errs if not (e.startswith("story") and 8 <= n <= 110)]
        if errs:
            print(t["id"], errs)
            bad = True
        by.setdefault(slug, []).append(t)
    for slug in P:
        d = place(slug, P, by[slug])
        i, c = len(d["intro"].split()), len(d["question_context"].split())
        if not 60 <= i <= 100 or not 150 <= c <= 200:
            print(slug, "intro", i, "context", c)
            bad = True
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in sorted(by.items()):
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            d = json.load(open(path, encoding="utf-8"))
            assert d["country"] == "Spain", path
        else:
            d = place(slug, P, ts)
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        save(path, d)
        print(slug, len(d["trees"]))
    save(os.path.join(R, "murcia-dec29-titles.json"), {k: v for k, v in titles.items() if k != "en"})


if __name__ == "__main__":
    main()
