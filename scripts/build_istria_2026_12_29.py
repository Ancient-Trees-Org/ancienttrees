"""Merge the 2026-12-29 Istria run (and six trees elsewhere in Croatia) into data/cities/.

    python3 scripts/build_istria_2026_12_29.py [--check]

Reads data/research/istria-dec29-source.py (trees), -places.py (place texts),
-titles.txt (names in eight languages) and data/registers/croatia-istria-super-trees.json.
Writes the titles to istria-dec29-titles.json for tree_titles.py --apply.
Re-runnable: a tree already in its place is left alone. APP FIRST (findable.py).
"""
import json
import math
import os
import runpy
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_nz_2026_12_15 import CITIES, MISSING, R, ROOT, check, save

PAPER = "https://www.frontiersin.org/articles/10.3389/fenvs.2023.1154101/full"
STORY = "https://storymaps.arcgis.com/stories/53dc271252ad47db88bbab4433f060ef"
STATE = "https://services.bioportal.hr/inspire/geos1/ps/wfs"
SPECIES = {
    "chestnut": "Sweet Chestnut (Castanea sativa)", "downy": "Downy Oak (Quercus pubescens)",
    "turkey": "Turkey Oak (Quercus cerris)", "plane": "Oriental Plane (Platanus orientalis)",
    "plane_sp": "Plane (Platanus sp.)", "hackberry": "Mediterranean Hackberry (Celtis australis)",
    "cypress": "Mediterranean Cypress (Cupressus sempervirens)", "stonepine": "Stone Pine (Pinus pinea)",
    "ash": "European Ash (Fraxinus excelsior)", "largelime": "Large-leaved Lime (Tilia platyphyllos)",
    "lime": "Lime (Tilia sp.)", "holm": "Holm Oak (Quercus ilex)", "aleppo": "Aleppo Pine (Pinus halepensis)",
    "pear": "Wild Pear (Pyrus pyraster)", "whitemulberry": "White Mulberry (Morus alba)",
    "sessile": "Sessile Oak (Quercus petraea)", "montpellier": "Montpellier Maple (Acer monspessulanum)",
    "sequoia": "Giant Sequoia (Sequoiadendron giganteum)", "pedunculate": "Pedunculate Oak (Quercus robur)",
    "yew": "European Yew (Taxus baccata)",
}
LANGS = ("nl", "de", "fr", "es", "it", "pt", "ja", "ko")


def build(row, reg):
    tid, slug, no, kind, (dn, de, prec), name, story, rec, access, x = row
    e = reg.get(no) or {}
    lat, lon = x.get("ll") or (e["latitude"], e["longitude"])
    lat, lon = lat + dn / 111320, lon + de / (111320 * math.cos(math.radians(lat)))
    place = x.get("com") or e["place"]
    state = {"name": "Registar zaštićenih područja, Croatia: " + x["reg"], "url": STATE} if x.get("reg") else None
    if no:
        pin = "The catalogue's own GPS point"
        pin += (", moved %d m to the crown on the state's aerial photograph of 2022/23." % round(math.hypot(dn, de))
                if dn or de else ", compared with the state's aerial photograph of 2022/23.")
        if prec == "a":  # not a fix at the tree: placed by eye, or only the hamlet
            pin = ("Placed by eye on a crown on the state's aerial photograph of 2022/23, %d m from the catalogue's point. "
                   "Which crown it is, is not certain." % round(math.hypot(dn, de)) if dn or de else
                   "The catalogue's point, which marks the hamlet: no crown near it could be matched to the tree.")
        alive = "Alive: measured in autumn 2022 by the Institute of Agriculture and Tourism, still in its catalogue in May 2026 (number %d, health: %s)." % (no, e["health"])
        if x.get("a"):
            alive += " The age is oral tradition written down by the catalogue, not a measurement."
    else:
        pin = x.get("pin") or "The published point (state register or European Tree of the Year), compared with the state's aerial photograph of 2022/23."
        alive = "Outside the Istrian catalogue; from its own sources. No visit report of 2026 found."
    t = {"id": tid, "name": name, "species": SPECIES[kind], "story": story, "how_to_recognise": rec, "access": access,
         "location": {"address": "%s, Croatia" % place, "latitude": round(lat, 6), "longitude": round(lon, 6),
                      "neighbourhood": place},
         "location_precision": {"c": "confirmed", "a": "approximate"}[prec], "pin_source": pin,
         "verified_sources": ([PAPER, STORY] if no else []) + x.get("s", []) + ([STATE] if state else []),
         "curation_status": "flagged", "photo": dict(MISSING), "age_min": None, "age_max": None, "verify_notes": alive}
    a = x.get("a")
    if isinstance(a, str):
        t["age_estimate"], t["age_basis"] = a, "source"
        t["verify_notes"] += " No age_min or age_max on purpose: the figure is a tradition or legend without a basis."
    elif a:
        t["age_estimate"], t["age_min"], t["age_max"], t["age_basis"] = a + ("source",)
    girth, height = x.get("g") or e.get("girth_cm"), x.get("h") or e.get("height_m")
    if girth and not x.get("nogirth"):
        t["girth_cm"] = girth
    if height:
        t["height_m"] = height
    if x.get("bt"):
        t["best_time"] = dict(zip(("months", "kind", "label"), x["bt"]))
    if x.get("site"):
        t["location_site"] = dict(zip(("name", "radius_m"), x["site"]))
    if state:
        t["official_register"] = state
    return slug, t


def context(text, pool):
    for s in pool:
        if len(text.split()) >= 155:
            break
        text += " " + s
    return text


def main():
    reg = {e["no"]: e for e in json.load(open(os.path.join(ROOT, "data", "registers", "croatia-istria-super-trees.json"),
                                              encoding="utf-8"))["entries"]}
    src = runpy.run_path(os.path.join(R, "istria-dec29-source.py"))
    pl = runpy.run_path(os.path.join(R, "istria-dec29-places.py"))
    by, bad = {}, False
    for row in src["T"]:
        slug, t = build(row, reg)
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
            c, intro, meta, qa, qc, faq, hero, oldest = pl["P"][slug]
            pool = pl["CAT"] if ts[0]["verified_sources"][0] == PAPER else pl["NAT"]
            d = {"city": c, "country": "Croatia", "status": "needs_curation", "intro": intro, "meta_description": meta,
                 "question_meta": meta, "question_answer": qa, "question_context": context(qc, pool),
                 "faq": [{"q": q, "a": a} for q, a in faq], "hero_tree_id": hero, "trees": []}
            if oldest:
                d["oldest_tree_id"] = oldest
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        save(path, d)
        print(slug, len(d["trees"]), len(d["question_context"].split()))
    titles = {k: {} for k in LANGS}
    for line in open(os.path.join(R, "istria-dec29-titles.txt"), encoding="utf-8"):
        tid, *names = line.rstrip("\n").split("|")
        for k, v in zip(LANGS, names):
            titles[k][tid] = v
    save(os.path.join(R, "istria-dec29-titles.json"), titles)


if __name__ == "__main__":
    main()
