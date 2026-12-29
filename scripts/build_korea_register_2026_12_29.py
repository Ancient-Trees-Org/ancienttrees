"""Merge the third 2026-12-29 South Korea pass, the register run, into data/cities/.

    python3 scripts/build_korea_register_2026_12_29.py <folder with <no>-<n>.jpg>

Hidde, 2026-12-29: one more run that picks the best trees left in the Korea
Heritage Service's list of Natural Monuments. Reads data/research/
korea-register-dec29-{written,places,khs-photos}.json; titles went in through
tree_titles.py. APP FIRST. Photographs: Korea Heritage Service, licence code A
(KOGL Type 1) only, every one looked at, plus one CC BY-SA 4.0 from Wikimedia
Commons (the Apgaksu ginkgo). Re-runnable: a tree already there stays.
"""
import json
import os
import re
import sys

from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, CITIES = os.path.join(ROOT, "data", "research"), os.path.join(ROOT, "data", "cities")
OUT = os.path.join(ROOT, "site", "public", "photos")
NONE = {"url": None, "license": None, "attribution": None, "status": "missing"}


def load(name):
    return json.load(open(os.path.join(R, "korea-register-dec29-%s.json" % name), encoding="utf-8"))


def photos(t, rows, folder):
    """rows: the picks of this tree, best first."""
    out, name = [], re.sub(r"[^a-z0-9]+", "-", t["name"].lower()).strip("-")
    for k, r in enumerate(rows):
        assert r["code"].startswith("A/") or r["license"] == "CC BY-SA 4.0", r
        im = ImageOps.exif_transpose(Image.open(os.path.join(folder, r["file"]))).convert("RGB")
        if r.get("rotate"):
            im = im.rotate(r["rotate"], expand=True)
        im.thumbnail((1600, 1600))
        base = "%s-%s%s.jpg" % (t["id"], name, "-second" if k else "")
        im.save(os.path.join(OUT, base), quality=86, optimize=True)
        p = {"url": "https://ancienttrees.app/photos/" + base, "license": r["license"],
             "attribution": r["credit"], "attribution_url": r["page"], "source_url": r["url"],
             "status": "approved", "width": im.size[0], "height": im.size[1]}
        if r.get("season"):
            p["season_seen"] = r["season"]
        out.append(p)
    return out


def main(folder):
    written, places, picks = load("written"), load("places"), load("khs-photos")
    bad = [t["id"] for t in written if re.search("[\u2013\u2014]", json.dumps(t, ensure_ascii=False))
           or len(t["how_to_recognise"]) >= 240
           or re.search("[\uac00-\ud7a3]", t["story"] + t["location"]["address"] + t["access"])]
    assert not bad, bad
    for slug in sorted({t["place"] for t in written}):
        path = os.path.join(CITIES, slug + ".json")
        d = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else dict(places[slug], trees=[])
        d.update(places.get(slug, {}))
        have = {t["id"] for t in d["trees"]}
        for src in written:
            if src["place"] == slug and src["id"] not in have:
                t = {k: v for k, v in src.items() if k != "place"}
                ph = photos(t, picks.get(t["id"], []), folder)
                t["photo"] = ph[0] if ph else dict(NONE)
                if ph[1:]:
                    t["photos"] = ph[1:]
                d["trees"].append(dict(t, curation_status="flagged"))
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(slug, len(d["trees"]), "trees", sum(1 for t in d["trees"] if t["photo"].get("url")), "with a photograph")


if __name__ == "__main__":
    main(sys.argv[1])
