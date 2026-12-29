"""Merge the 2026-12-29 South Korea pass into data/cities/.

    python3 scripts/build_korea_2026_12_29.py [--check]

Hidde, 2026-12-29: "Ja, doe de run", before 33 press mails go there from
1 February 2027. Facts and pins come from the Korea Heritage Service's open
search service (Natural Monuments; no account needed):
https://www.khs.go.kr/cha/SearchKindOpenapiList.do?ccbaKdcd=16
Three verify passes checked alive, access and pin; two write passes. Reads
data/research/korea-dec29-w{1,2}-written.json and -places.json (titles went in
through tree_titles.py). APP FIRST (findable.RESEARCH_OPEN_COUNTRIES): the app
gets these at once, the web not. Re-runnable: a tree already there stays.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, CITIES = os.path.join(ROOT, "data", "research"), os.path.join(ROOT, "data", "cities")
FIELDS = ["name", "species", "age_estimate", "age_min", "age_max", "age_basis", "girth_cm", "height_m",
          "location", "location_site", "story", "how_to_recognise", "verified_sources", "official_register",
          "access", "best_time", "location_precision", "verify_notes"]
C = "https://upload.wikimedia.org/wikipedia/commons/"
# id: (Commons file, licence, credit, month, season_seen, people_shown), best first; looked at 2026-12-29
PHOTOS = {
    "wnj_001": [("Ginkgo Tree of Bangye-ri, Summer.jpg", 8, "green", False),
                ("Ginkgo Tree of Bangye-ri, Winter.jpg", 12, "bare", False)],
    "inc_001": [("Ginkgo biloba in Incheon, Korea.jpg", 12, "bare", False),
                ("장수동 은행나무 2025년 11월.jpg", 11, "turning", True)],
    "ygw_001": [("260801 Yeongwol Real rism 09.jpg", 8, None, False)],
    "bun_001": [("Songni Jeongipumsong Pine Tree (2).jpg", 8, None, False)],
    "bun_002": [("Mistress Pine tree in Korea.jpg", 8, None, False)],
    "chg_001": [("처진소나무.jpg", 7, None, False)],
}


def photo(info, row):
    name, month, season, people = row
    i = info["File:" + name]
    credit = "%s / Wikimedia Commons" % i["artist"] if i["artist"] != "기여자" else "Wikimedia Commons"
    p = {"url": i["url"].split("?")[0], "license": i["lic"], "attribution": credit, "attribution_url": i["page"],
         "status": "approved", "width": i["w"], "height": i["h"], "taken_month": month}
    if season:
        p["season_seen"] = season
    p["people_shown"] = people
    return p


def main():
    info = json.load(open(os.path.join(R, "korea-dec29-photos.json"), encoding="utf-8"))
    raw, places = [], {}
    for w in ("w1", "w2"):
        raw += json.load(open(os.path.join(R, "korea-dec29-%s-written.json" % w), encoding="utf-8"))
        places.update(json.load(open(os.path.join(R, "korea-dec29-%s-places.json" % w), encoding="utf-8")))
    by, bad = {}, []
    for src in raw:
        t = {"id": src["id"]}
        t.update({k: src[k] for k in FIELDS if src.get(k) not in (None, "", [])})
        t["location"] = {k: v for k, v in t["location"].items() if v != ""}
        ph = [photo(info, r) for r in PHOTOS.get(t["id"], [])]
        t["photo"] = ph[0] if ph else {"url": None, "license": None, "attribution": None, "status": "missing"}
        if ph[1:]:
            t["photos"] = ph[1:]
        t["curation_status"] = "flagged"
        text = json.dumps({k: v for k, v in t.items() if k not in ("photo", "photos", "verified_sources", "official_register")}, ensure_ascii=False)
        if "\u2014" in text or "\u2013" in text:
            bad.append(t["id"] + ": dash")
        if len(t.get("how_to_recognise", "")) >= 240 or not t.get("story"):
            bad.append(t["id"] + ": line or story")
        if re.search("[\uac00-\ud7a3]", t["story"] + t["location"]["address"] + t["access"]):
            bad.append(t["id"] + ": Korean script in a shown field")
        by.setdefault(src["place"].lower(), []).append(t)
    for s in by:
        if s != "busan" and s not in places:
            bad.append(s + ": no place text")
    print(len(raw), "trees", len(by), "places", bad)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in by.items():
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            d = json.load(open(path, encoding="utf-8"))
            assert d["country"] == "South Korea", path
        else:
            old = max(ts, key=lambda x: x.get("age_max") or x.get("age_min") or 0)
            lead = next((x for x in ts if x["photo"]["url"]), ts[0])
            d = dict(places[slug], hero_tree_id=lead["id"], oldest_tree_id=old["id"], trees=[])
        have = {x["id"] for x in d["trees"]}
        d["trees"] += [t for t in ts if t["id"] not in have]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")


if __name__ == "__main__":
    main()
