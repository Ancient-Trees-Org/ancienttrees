"""Merge the second 2026-12-29 South Korea pass, the big cities, into data/cities/.

    python3 scripts/build_korea_cities_2026_12_29.py <folder with <id>-<n>.jpg>

Hidde, 2026-12-29: Seoul, Busan, Daegu, Incheon, Daejeon and Gwangju filled
before the Korean press mails of February 2027. Reads data/research/
korea-cities-dec29-{written,places,khs-photos}.json. APP FIRST. Photographs:
Korea Heritage Service, licence code A (KOGL Type 1) only, every one looked at.
Also moves bsn_002's pin, which stood 130 m off, and gives bsn_001, bsn_002 and
seo_002 their first photograph. Re-runnable: a tree already there stays.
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
# id: [(number in the service's list, season_seen)], best first
PICK = {
    "seo_002": [(2, None), (10, None)], "seo_016": [(3, None), (0, None)],
    "seo_017": [(6, "turning"), (7, "green")], "bsn_001": [(9, "green"), (7, None)],
    "bsn_002": [(1, None), (5, None)], "bsn_004": [(0, None), (1, None)], "bsn_005": [(0, "green")],
    "dgu_003": [(1, None), (13, None)], "inc_002": [(1, "green"), (0, "bare")], "inc_003": [(12, "green")],
    "inc_004": [(0, None), (1, None)], "inc_005": [(4, "green")], "inc_006": [(5, None), (3, None)],
}


def load(name):
    return json.load(open(os.path.join(R, "korea-cities-dec29-%s.json" % name), encoding="utf-8"))


def photos(t, rows, folder):
    out, name = [], re.sub(r"[^a-z0-9]+", "-", t["name"].lower()).strip("-")
    for k, (n, season) in enumerate(PICK.get(t["id"], [])):
        r = rows["%s-%d" % (t["id"], n)]
        assert r["code"].startswith("A/"), r
        im = ImageOps.exif_transpose(Image.open(os.path.join(folder, "%s-%d.jpg" % (t["id"], n)))).convert("RGB")
        im.thumbnail((1600, 1600))
        base = "%s-%s%s.jpg" % (t["id"], name, "-second" if k else "")
        im.save(os.path.join(OUT, base), quality=86, optimize=True)
        p = {"url": "https://ancienttrees.app/photos/" + base, "license": "KOGL Type 1",
             "attribution": "Korea Heritage Service", "attribution_url": r["page"], "source_url": r["url"],
             "status": "approved", "width": im.size[0], "height": im.size[1]}
        if season:
            p["season_seen"] = season
        out.append(p)
    return out


def main(folder):
    written, places, rows = load("written"), load("places"), load("khs-photos")
    texts = {t["id"]: json.dumps(t, ensure_ascii=False) for t in written}
    bad = [i for i, s in texts.items() if "\u2014" in s or "\u2013" in s]
    bad += [t["id"] for t in written if len(t["how_to_recognise"]) >= 240
            or re.search("[\uac00-\ud7a3]", t["story"] + t["location"]["address"] + t["access"])]
    assert not bad, bad
    for slug in sorted({t["place"] for t in written}):
        path = os.path.join(CITIES, slug + ".json")
        d = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else dict(places[slug], trees=[])
        for k, v in places.get(slug, {}).items():  # texts are rewritten each run
            d[k] = v
        have = {t["id"] for t in d["trees"]}
        for src in written:
            if src["place"] == slug and src["id"] not in have:
                t = {k: v for k, v in src.items() if k != "place"}
                d["trees"].append(dict(t, photo=dict(NONE), curation_status="flagged"))
        for t in d["trees"]:
            if t["id"] == "bsn_002":
                t["location"].update(latitude=35.170276, longitude=129.114695)
                t["verify_notes"] = ("Pin moved about 130 m on 2026-12-29 to the tree in OpenStreetMap; the heritage "
                                     "register's own point is 25 m from it.")
            if t["id"] in PICK and not t["photo"].get("url"):
                ph = photos(t, rows, folder)
                t["photo"] = ph[0]
                if ph[1:]:
                    t["photos"] = ph[1:]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(slug, len(d["trees"]), "trees", sum(1 for t in d["trees"] if t["photo"].get("url")), "with a photograph")


if __name__ == "__main__":
    main(sys.argv[1])
