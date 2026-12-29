#!/usr/bin/env python3
"""Japan's giant-tree database after its move of December 2026: the map layer.

    python3 scripts/jp_kyoju_layer.py --prefecture 宮城県 青森県 --min-girth 500 --out FILE

kyoju.biodic.go.jp now forwards to the ministry's ArcGIS portal, so the old
crawler (scripts/jp_kyoju.py) reads nothing. The public search page there is
fed by one public feature layer. It has latitude and longitude, but the
ministry's own survey rows nearly all carry zero there: of Nara city's 152 rows
five have a position. So this stays a lead source and a pin is a separate job.

The codes, joined to the 136 Nara records the old site gave in words:
owner 1 state, 2 prefecture, 4 other public, 5 shrine or temple, 6 PRIVATE
PERSON, 7 company, 8 unknown. Age A under 100, B 100 to 199, C 200 to 299,
D 300 and over, E unknown. Health 1 good, 2 partly dead, 5 near death.
Designation 2a national, 2b prefectural, 2c municipal natural monument, 1a none.

Only rows whose ユーザ is admin are asked for: the ministry's own survey, PDL
1.0 (OPEN_DATA_SURVEY.md). Visitors' rows, photographs and comments stay the
sender's and are never fetched. A row whose position the source withholds
(位置の公表について 2, or a reason given) is dropped here.
"""
import argparse
import json
import time
import urllib.parse
import urllib.request

URL = ("https://svr-moej.gisservice.jp/arcgis/rest/services/Hosted/"
       "Giant_Tree_DB_layer/FeatureServer/0/query")
UA = "Mozilla/5.0 (compatible; AncientTrees/1.0; +https://ancienttrees.app)"
KEEP = {"巨樹_巨木林id": "report_id", "報告番号": "branch_number",
        "都道府県": "prefecture_ja", "市区町村": "municipality_ja",
        "住所_町_": "town_ja", "住所_番地_": "address_ja",
        "名称_施設名_": "facility_ja", "近くの目印となるもの": "landmark_ja",
        "緯度": "lat", "経度": "lng", "所有者_管理者区分": "owner",
        "位置の公表について": "position_published", "公表不可の理由": "withheld_reason_ja",
        "確認年": "year", "樹種名": "species_ja", "健全度": "health",
        "単木の場合の幹周": "girth_single", "株立樹木の総幹周": "girth_multi",
        "株立樹木の主幹の幹周": "girth_main", "株立ち本数": "stems",
        "独特の呼称": "name_ja", "保護制度_指定": "designation",
        "樹齢_推定_": "age_band", "伝承等による樹齢": "age_lore_ja",
        "樹高": "height_m", "故事_伝承の内容": "lore_ja", "視認性": "visibility",
        "解説板等": "sign"}


def get(where, offset):
    q = urllib.parse.urlencode({
        "where": where, "outFields": ",".join(KEEP), "returnGeometry": "false",
        "resultOffset": offset, "resultRecordCount": 1000,
        "orderByFields": "objectid", "f": "json"})
    req = urllib.request.Request(URL + "?" + q, headers={"User-Agent": UA})
    d = json.load(urllib.request.urlopen(req, timeout=60))
    if d.get("error"):
        raise SystemExit(d["error"])
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefecture", nargs="+", required=True, help="in Japanese, 宮城県")
    ap.add_argument("--min-girth", type=int, default=300)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out, withheld = [], 0
    for p in a.prefecture:
        where = ("ユーザ='admin' AND 都道府県='%s' AND (単木の場合の幹周>=%d OR 株立樹木の総幹周>=%d)"
                 % (p, a.min_girth, a.min_girth))
        n, k = 0, 0
        while True:
            d = get(where, n)
            for f in d["features"]:
                r = {KEEP[x]: v for x, v in f["attributes"].items() if v not in (None, "")}
                n += 1
                if r.get("position_published") == 2 or r.get("withheld_reason_ja"):
                    withheld += 1
                    continue
                if not r.get("lat"):
                    r.pop("lat", None), r.pop("lng", None)
                k += 1
                out.append(r)
            time.sleep(1)
            if not d.get("exceededTransferLimit") or not d["features"]:
                break
        print(p, n, "rows,", k, "kept")
    json.dump(out, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(len(out), "kept,", withheld, "withheld ->", a.out)


if __name__ == "__main__":
    main()
