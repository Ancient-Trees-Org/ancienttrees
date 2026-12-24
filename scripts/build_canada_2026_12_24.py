"""Merge the 2026-12-24 Canada pass into data/cities/.

    python3 scripts/build_canada_2026_12_24.py [--check]

Hidde, 2026-12-24: "ja canada". Three verify passes (British Columbia, the
Prairies, Ontario and the Atlantic side), one write pass. Reads
data/research/canada-dec24-written.json and canada-dec24-places.json
(canada-dec24-titles.json went in through tree_titles.py).
APP FIRST (findable.RESEARCH_OPEN_COUNTRIES): the app gets these at once, the
web not. Re-runnable: a tree already in its place is left alone.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, CITIES = os.path.join(ROOT, "data", "research"), os.path.join(ROOT, "data", "cities")
FIELDS = ["name", "species", "age_estimate", "age_min", "age_max", "age_basis", "girth_cm", "height_m",
          "location", "location_site", "story", "how_to_recognise", "verified_sources", "official_register",
          "access", "best_time", "location_precision", "pin_source", "verify_notes"]
IDS = {"bc_001": ("port-renfrew", "prv_003"), "bc_002": ("port-renfrew", "prv_004"),
       "bc_005": ("north-vancouver", "nvc_001"), "bc_006": ("north-vancouver", "nvc_002"),
       "ea_001": ("niagara-falls", "nfo_001"), "ea_002": ("toronto", "tro_013"),
       "ea_003": ("vaughan", "vgo_001"), "ea_004": ("grand-pre", "gpr_001"),
       "ea_005": ("halifax", "hfx_001"), "pr_001": ("edmonton", "edt_001"),
       "pr_002": ("nordegg", "ndg_001")}
FIX = {"bc_001": {"species": "Sitka Spruce (Picea sitchensis)"},
       "bc_002": {"species": "Sitka Spruce (Picea sitchensis)",
                  "access": "Free. Walk in from the deactivated San Juan Bridge recreation site on logging roads, about 35 minutes from Port Renfrew. The driving route changed in 2026: check the Ancient Forest Alliance's latest directions."},
       "bc_005": {"species": "Douglas Fir (Pseudotsuga menziesii)"},
       "bc_006": {"species": "Western Red Cedar (Thuja plicata)"},
       "ea_005": {"species": "Weeping Beech (Fagus sylvatica 'Pendula')"}}
CUT = {"pr_002": " A photographer who recorded the tree puts it at about 1,200."}

def main():
    raw = {t["id"]: t for t in json.load(open(os.path.join(R, "canada-dec24-written.json"), encoding="utf-8"))}
    assert set(raw) == set(IDS), set(raw) ^ set(IDS)
    places = json.load(open(os.path.join(R, "canada-dec24-places.json"), encoding="utf-8"))
    by, bad = {}, False
    for old, (slug, new) in IDS.items():
        src = dict(raw[old], **FIX.get(old, {}))
        if old in CUT:
            assert CUT[old] in src["story"]
            src["story"] = src["story"].replace(CUT[old], "")
        t = {"id": new}
        t.update({k: src[k] for k in FIELDS if src.get(k) not in (None, "", [])})
        t["location"] = {k: v for k, v in t["location"].items() if v != ""}
        t["photo"] = {"url": None, "license": None, "attribution": None, "status": "missing"}
        t["curation_status"] = "flagged"
        if len(t["how_to_recognise"]) >= 240 or "—" in t["story"] or "–" in t["story"]:
            print("BAD", new)
            bad = True
        by.setdefault(slug, []).append(t)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in by.items():
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            d = json.load(open(path, encoding="utf-8"))
            assert d["country"] == "Canada", path
        else:
            d = dict(places[slug], hero_tree_id=ts[0]["id"], oldest_tree_id=ts[-1]["id"], trees=[])
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
