"""The Korea Heritage Service's own photographs on the 2026-12-29 Korean trees.

    python3 scripts/korea_photos_2026_12_29.py <folder with <id>-<n>.jpg>

Hidde, 2026-12-29, asked whether we may: "waarom is dit een vraag?". Its image
service (SearchImageOpenapi.do) gives a licence code per photograph: A is KOGL
Type 1 (free, commercial use and changes too, source named), B needs asking,
D is non-commercial and never used here; the F beside it is about training AI.
https://www.khs.go.kr/html/HtmlPage.do?pg=%2Fpublicinfo%2Fpbinfo3_0202.jsp&mn=NS_04_04_03
Every one below was looked at. Seonamsa's plums got none: the only free one
shows a twig.
"""
import json
import os
import re
import sys

from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "public", "photos")
# id: [(number in the service's list, season_seen)], best first
PICK = {
    "adn_001": [(10, "turning"), (9, "turning")], "adn_002": [(6, None), (4, "green")],
    "bsn_003": [(4, "green"), (2, "bare")], "cgw_001": [(8, "green")], "chg_002": [(5, "green")],
    "dje_001": [(5, "green")], "gcg_001": [(4, None), (2, None)], "gjn_001": [(3, "bare"), (2, None)],
    "gms_001": [(1, "green"), (5, "green")], "gwj_001": [(0, "green")], "hdg_001": [(4, None), (7, None)],
    "hyn_001": [(0, None), (3, None)], "jej_001": [(1, None)], "jej_002": [(0, "green"), (3, "green")],
    "jej_003": [(0, None), (4, None)], "jgs_001": [(6, "turning"), (5, None)],
    "nmw_001": [(6, "green"), (2, "bare")], "nmw_002": [(1, None), (2, None)], "pcn_001": [(4, None), (5, None)],
    "skh_001": [(4, None)], "smk_001": [(10, "turning"), (12, "turning")], "snc_001": [(3, None), (4, None)],
    "uls_001": [(0, "green"), (3, "bare")], "ydn_001": [(4, "bare")], "ygw_001": [(1, None)],
}


def main(folder):
    rows = json.load(open(os.path.join(ROOT, "data", "research", "korea-dec29-khs-photos.json"), encoding="utf-8"))
    done = 0
    for slug in sorted({r["place"] for r in rows.values()}):
        path = os.path.join(ROOT, "data", "cities", slug + ".json")
        d = json.load(open(path, encoding="utf-8"))
        for t in d["trees"]:
            if t["id"] not in PICK:
                continue
            old = [p for p in [t["photo"]] + t.get("photos", []) if p.get("url") and "khs.go.kr" not in p.get("source_url", "")]
            new = []
            name = re.sub(r"[^a-z0-9]+", "-", t["name"].lower()).strip("-")
            for k, (n, season) in enumerate(PICK[t["id"]]):
                r = rows["%s-%d" % (t["id"], n)]
                assert r["code"].startswith("A/"), r
                im = ImageOps.exif_transpose(Image.open(os.path.join(folder, "%s-%d.jpg" % (t["id"], n)))).convert("RGB")
                im.thumbnail((1600, 1600))
                base = "%s-%s%s.jpg" % (t["id"], name, "" if not k else "-second")
                im.save(os.path.join(OUT, base), quality=86, optimize=True)
                p = {"url": "https://ancienttrees.app/photos/" + base, "license": "KOGL Type 1",
                     "attribution": "Korea Heritage Service", "attribution_url": r["page"], "source_url": r["url"],
                     "status": "approved", "width": im.size[0], "height": im.size[1]}
                if season:
                    p["season_seen"] = season
                new.append(p)
                done += 1
            t["photo"], rest = (new + old)[0], (new + old)[1:]
            if rest:
                t["photos"] = rest
        lead = next((t for t in d["trees"] if t["id"] == d.get("hero_tree_id")), None)
        if lead and not lead["photo"].get("url"):
            d["hero_tree_id"] = next(t["id"] for t in d["trees"] if t["photo"].get("url"))
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
    print(done, "photographs placed")


if __name__ == "__main__":
    main(sys.argv[1])
