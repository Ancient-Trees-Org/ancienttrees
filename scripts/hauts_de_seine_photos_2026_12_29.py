"""Place the register's own photographs on the Hauts-de-Seine trees of 2026-12-29.

    python3 scripts/hauts_de_seine_photos_2026_12_29.py <folder with <tree id>.jpg>

Licence Ouverte (Hidde, 2026-12-29: "Yes, use them"). Eighteen of the 37 trees
have one in the register; every one was looked at. Two stay off: sce_004 is a
dark silhouette, sns_002 hides behind leaves. asn_001 is cut to the tree,
because a person beside it was blurred out. Re-runnable.
"""
import json
import os
import re
import sys

from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "public", "photos")
PAGE = "https://opendata.hauts-de-seine.fr/explore/dataset/fr-229200506-arbres-remarquables/"
# tree id: (month taken, season seen)
PICK = {"rml_001": (5, "green"), "rml_002": (6, "green"), "mrn_001": (12, "bare"), "scl_001": (1, None),
        "scl_002": (1, "bare"), "svr_001": (12, "bare"), "sns_001": (4, "fresh_leaf"), "blb_001": (10, "green"),
        "blb_002": (10, "green"), "blb_003": (10, "green"), "gch_001": (11, "turning"), "asn_001": (4, "bare"),
        "pux_001": (12, "bare"), "nnt_001": (5, "green"), "fxr_001": (None, "green"), "aty_001": (None, None)}
CROP = {"asn_001": (0, 560, 1515, 2900)}


def main(folder):
    reg = {t["register_id"]: t for t in json.load(open(os.path.join(ROOT, "data/registers/hauts-de-seine-arbres-remarquables.json"), encoding="utf-8"))["trees"]}
    rows = json.load(open(os.path.join(ROOT, "data/research/hauts-de-seine-dec29-verified.json"), encoding="utf-8"))
    for r in rows:
        if r["id"] not in PICK:
            continue
        month, season = PICK[r["id"]]
        path = os.path.join(ROOT, "data", "cities", r["slug"] + ".json")
        d = json.load(open(path, encoding="utf-8"))
        t = next(x for x in d["trees"] if x["id"] == r["id"])
        no = r["official_register"]["name"].split("no. ")[1]
        assert no in reg
        im = ImageOps.exif_transpose(Image.open(os.path.join(folder, r["id"] + ".jpg"))).convert("RGB")
        if r["id"] in CROP:
            im = im.crop(CROP[r["id"]])
        im.thumbnail((1600, 1600))
        base = "%s-%s" % (r["id"], re.sub(r"[^a-z0-9]+", "-", r["name"].lower()).strip("-"))
        im.save(os.path.join(OUT, base + ".jpg"), quality=86, optimize=True)
        small = im.copy()
        small.thumbnail((500, 5000))
        small.save(os.path.join(OUT, base + "-500.jpg"), quality=82, optimize=True)
        p = {"url": "https://ancienttrees.app/photos/%s.jpg" % base, "license": "Licence Ouverte 1.0",
             "attribution": "Département des Hauts-de-Seine, 2026-09-28", "attribution_url": PAGE,
             "status": "approved", "approved_by": "viewing pass", "approved_on": "2026-12-29",
             "width": im.size[0], "height": im.size[1]}
        if month:
            p["taken_month"] = month
        if season:
            p["season_seen"] = season
        t["photo"] = p
        if d["hero_tree_id"] == "sns_002":
            d["hero_tree_id"] = "sns_001"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(r["id"], im.size)


if __name__ == "__main__":
    main(sys.argv[1])
