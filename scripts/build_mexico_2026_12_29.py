"""Merge the 2026-12-29 Mexico run into data/cities/.

    python3 scripts/build_mexico_2026_12_29.py [--check]

Hidde, 2026-12-29: "do a mexico run", before the Mexican press mails of
February 2027. Reads data/research/mexico-dec29-written.json and
mexico-dec29-places.json (the titles go in through tree_titles.py).
APP FIRST (findable.py): the app gets these at once, the web not.
Re-runnable: a tree already in its place is left alone.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, CITIES = os.path.join(ROOT, "data", "research"), os.path.join(ROOT, "data", "cities")
FIELDS = ["name", "species", "age_estimate", "age_min", "age_max", "age_basis", "girth_cm", "height_m",
          "location", "location_site", "story", "how_to_recognise", "verified_sources", "official_register",
          "access", "best_time", "location_precision", "pin_source", "verify_notes"]
# id: (url, licence, credit, width, height, month taken). Every one was looked at on 2026-12-29.
PHOTOS = json.load(open(os.path.join(R, "mexico-dec29-photos.json"), encoding="utf-8"))


def photo(tid):
    if tid not in PHOTOS:
        return {"url": None, "license": None, "attribution": None, "status": "missing"}
    url, lic, by, w, h, month = PHOTOS[tid]
    return {"url": url, "license": lic, "attribution": by, "status": "approved", "approved_by": "viewing pass",
            "approved_on": "2026-12-29", "width": w, "height": h, "taken_month": month}


def main():
    raw = json.load(open(os.path.join(R, "mexico-dec29-written.json"), encoding="utf-8"))
    places = json.load(open(os.path.join(R, "mexico-dec29-places.json"), encoding="utf-8"))
    patches, by, bad = places.pop("_patches", {}), {}, False
    assert not set(PHOTOS) - {t["id"] for t in raw}
    for src in raw:
        t = {"id": src["id"]}
        t.update({k: src[k] for k in FIELDS if src.get(k) not in (None, "", [])})
        t["location"] = {k: v for k, v in t["location"].items() if v not in (None, "")}
        t["photo"] = photo(t["id"])
        t["curation_status"] = src["curation_status"]
        text = t["story"] + t["how_to_recognise"] + t["access"]
        if len(t["how_to_recognise"]) >= 240 or "\u2014" in text or "\u2013" in text or len(t["story"].split()) > 250:
            print("BAD", t["id"])
            bad = True
        by.setdefault(src["slug"], []).append(t)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in by.items():
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            d = json.load(open(path, encoding="utf-8"))
            assert d["country"] == "Mexico", path
            d.update(patches.get(slug, {}))
        else:
            d = dict(places[slug], trees=[])
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(slug, len(d["trees"]))


if __name__ == "__main__":
    main()
