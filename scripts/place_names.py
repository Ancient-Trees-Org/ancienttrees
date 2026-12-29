#!/usr/bin/env python3
"""A place's name in the apps' languages: data/place-names.json (Hidde,
2026-12-28, "Ja, bouwen", after a walk through the Dutch app: the map said
Kopenhagen and the photograph Copenhagen). Airbnb and AllTrails print a city
under the name its reader uses, and its ordinary name where there is no other.

The names are Wikidata's labels (CC0), of the entry behind the English Wikipedia
article data/city-aliases.json already verified for the place
(`wikipedia_titles`); nothing is guessed or translated here. Where data/i18n
already has a name for a place, that one stands. A place without an article
keeps its English name, which is what both apps fall back on.

    python3 scripts/place_names.py            ask for the places we lack
    python3 scripts/place_names.py --all      ask for every place again
    python3 scripts/place_names.py --again    the same answers through changed rules
    python3 scripts/place_names.py --check    no network: faults in the file

The file holds {slug: {"nl": ..., "ja": ...}}, a language only where it differs
from our English name. `HAND` below wins over everything; an empty string there
means: print the English name.
"""
import argparse
import glob
import json
import math
import pathlib
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILE = ROOT / "data" / "place-names.json"
LANGS = ("nl", "de", "es", "it", "pt", "fr", "ja", "ko")
RAW = ROOT / "out" / "place-names-raw.json"  # the answers, so a changed rule asks nothing again
NEAR_KM = 40
# What Wikidata's label does not say the way people do.
HAND = {
    # Known better by another word than the article's own, or by a shorter one.
    "assisi": {"pt": "Assis"},
    # Misspelt in Wikidata's own label (2026-12-29, the second read of the tree titles).
    "ko-pha-ngan": {"ja": "パンガン島"},
    "seferihisar": {"ja": "セフェリヒサール"},
    "stow-on-the-wold": {"ja": "ストウ・オン・ザ・ウォルド"},
    "charlwood": {"ko": "찰우드"},
    "cranleigh": {"ko": "크랜리"},
    "penacova": {"ja": "ペナコーヴァ"},
    "kopcany": {"ja": "コプチャニ"},
    # Polchow near Laage; Pölchow is another village, by Rostock.
    "polchow": {l: "" for l in ("nl", "de", "es", "it", "pt", "fr")},
    "brussels": {"nl": "Brussel", "de": "Brüssel", "es": "Bruselas", "it": "Bruxelles", "pt": "Bruxelas", "fr": "Bruxelles",
                 "ja": "ブリュッセル", "ko": "브뤼셀"},
    "bruges": {"ja": "ブルージュ", "ko": "브뤼주"},
    "corfu": {"ja": "コルフ島", "ko": "코르푸섬"},
    "den-bosch": {"de": "Herzogenbusch", "es": "Bolduque", "fr": "Bois-le-Duc", "it": "'s-Hertogenbosch", "pt": "'s-Hertogenbosch",
                  "ja": "スヘルトーヘンボス", "ko": "스헤르토헨보스"},
    "frankfurt": {"es": "Fráncfort", "it": "Francoforte", "fr": "Francfort", "ja": "フランクフルト", "ko": "프랑크푸르트"},
    "bad-homburg": {"ja": "バート・ホンブルク", "ko": "바트홈부르크"},
    "freiburg": {"fr": "Fribourg-en-Brisgau", "es": "Friburgo de Brisgovia", "it": "Friburgo in Brisgovia",
                 "ja": "フライブルク", "ko": "프라이부르크"},
    "great-smoky-mountains": {"es": "Grandes Montañas Humeantes", "ja": "グレート・スモーキー山脈", "ko": "그레이트스모키산맥"},
    "isole-tremiti": {"de": "Tremiti-Inseln", "es": "Islas Tremiti", "fr": "Îles Tremiti", "pt": "Ilhas Tremiti",
                      "ja": "トレーミティ諸島", "ko": "트레미티 제도"},
    "kauai": {"ja": "カウアイ島", "ko": "카우아이섬"},
    "oahu": {"ja": "オアフ島", "ko": "오아후섬"},
    "kefalonia": {"fr": "Céphalonie", "es": "Cefalonia", "it": "Cefalonia", "pt": "Cefalónia", "ja": "ケファロニア島",
                  "ko": "케팔로니아섬"},
    "khao-yai": {"ja": "カオヤイ", "ko": "카오야이"},
    "leamington-spa": {"ja": "ロイヤル・レミントン・スパ", "ko": "로열레밍턴스파"},
    "mysuru": {"nl": "Mysore", "es": "Mysore", "it": "Mysore", "pt": "Mysore", "fr": "Mysore", "ja": "マイソール", "ko": "마이소르"},
    "new-york": {"es": "Nueva York", "pt": "Nova Iorque", "ja": "ニューヨーク", "ko": "뉴욕"},
    "san-jose": {"de": "", "es": "San José", "pt": "", "fr": ""},
    "st-peter-port": {"fr": "Saint-Pierre-Port", "ja": "セント・ピーター・ポート", "ko": "세인트피터포트"},
    "sankt-vith": {"fr": "Saint-Vith", "ja": "ザンクト・フィート", "ko": "장크트피트"},
    "te-araroa": {"es": "", "ja": "テ・アラロア"},
    "washington-dc": {"ja": "ワシントンD.C.", "ko": "워싱턴 D.C."},
    # A region, a district or a town government where people say the place.
    "alishan": {"ja": "阿里山", "ko": "아리산"},
    "bali": {"ja": "バリ島", "ko": "발리섬"},
    "chiang-mai": {"ja": "チェンマイ"},
    "ho-chi-minh-city": {"ja": "ホーチミン", "ko": "호찌민"},
    "luxembourg-city": {"ja": "ルクセンブルク"},
    "madeira": {"ja": "マデイラ島", "ko": "마데이라"},
    "malacky": {"ja": "マラツキ"},
    "nyingchi": {"nl": "", "ko": "린즈"},
    "quebec-city": {"ja": "ケベック"},
    "siquijor": {"ja": "シキホール島", "ko": "시키호르섬"},
    "tokyo": {"ko": "도쿄"},
    "waipoua-forest": {"ja": "ワイポウアの森"},
    "yangpyeong": {"ja": "楊平", "ko": "양평"},
    "yangshuo": {"ja": "陽朔", "ko": "양숴"},
    # Japan's own, whose article is spelled another way or is about the city hall.
    "chikubushima": {"ja": "竹生島"},
    "higashi-hiroshima": {"ja": "東広島", "ko": "히가시히로시마"},
    "horaiji": {"ja": "鳳来寺"},
    "minamialps": {"ja": "南アルプス"},
    "miyazaki": {"ja": "宮崎", "ko": "미야자키"},
    "nichinan-tottori": {"ja": "日南町"},
    "okinawa": {"ja": "沖縄", "ko": "오키나와"},
    "omishima": {"ja": "大三島"},
    "shimizu": {"ja": "清水", "ko": "시미즈"},
    "shinkamigoto": {"ja": "新上五島"},
    "yamanashi-city": {"ja": "山梨市"},
    # Wrong, out of use, or a slip in the label: the English name stands.
    "aracena": {"nl": "", "de": "", "es": "", "fr": ""},
    "anuradhapura": {"fr": ""},
    "balfron": {"ja": "", "ko": ""},
    "bingley": {"ja": "", "ko": ""},
    "brac": {"it": ""},
    "buffalo": {"es": ""},
    "busan": {"fr": ""},
    "canterbury": {"pt": ""},
    "cascais": {"es": ""},
    "connemara": {"ja": "コネマラ"},
    "faaborg": {"fr": ""},
    "howrah": {"nl": "", "pt": ""},
    "ilha-grande": {"it": ""},
    "isparta": {"pt": ""},
    "keren": {"it": ""},
    "kisantu": {"ja": ""},
    "kos": {"it": ""},
    "le-guerno": {"pt": ""},
    "le-porge": {"pt": ""},
    "llanfihangel-nant-melan": {"nl": "", "fr": ""},
    "lozorno": {"de": ""},
    "lumbini": {"fr": ""},
    "mallorca": {"nl": ""},
    "market-bosworth": {"ja": ""},
    "menorca": {"nl": ""},
    "meycauayan": {"es": "", "ko": "메이카우아얀"},
    "miedzyzdroje": {"es": "Międzyzdroje", "it": "Międzyzdroje", "pt": "Międzyzdroje", "fr": "Międzyzdroje"},
    "monterey": {"es": ""},
    "new-plymouth": {"es": ""},
    "norfolk-island": {"nl": "Norfolkeiland"},
    "north-berwick": {"ko": "노스베릭"},
    "orchha": {"pt": "", "fr": ""},
    "overton-on-dee": {"nl": "", "de": "", "es": "", "fr": "", "ko": ""},
    "palazzolo-acreide": {"fr": ""},
    "paros": {"it": "", "fr": ""},
    "priekule": {"de": ""},
    "rab": {"es": ""},
    "raelingen": {"de": ""},
    "ramsau-bei-berchtesgaden": {"pt": "", "ja": "ラムサウ"},
    "roosendaal": {"fr": ""},
    "rubiana": {"fr": ""},
    "salem-massachusetts": {"pt": ""},
    "santa-fe": {"pt": ""},
    "santiago-de-compostela": {"nl": ""},
    "st-augustine": {"es": "", "pt": ""},
    "st-louis": {"nl": "", "es": "", "it": "", "fr": ""},
    "toblach": {"fr": ""},
    "utrecht": {"pt": ""},
    "valley-forge": {"pt": ""},
    "veliki-preslav": {"nl": "", "es": "", "it": "", "pt": "", "fr": ""},
    "vepriai": {"de": ""},
    "victoria": {"pt": ""},
    "westonbirt": {"it": ""},
}
# Articles without a position, read by eye on 2026-12-28 and the right place.
READ = {"arambol", "assisi", "bisceglie", "brac", "casargo", "cimadolmo", "curinga", "doneraile", "fara-in-sabina",
        "guidonia-montecelio", "ibiza", "lumbini", "matera", "noto", "palazzolo-acreide", "portici", "rubiana",
        "san-quirico-d-orcia", "sorrento", "valsavarenche", "vico-del-gargano", "villafranca-del-bierzo", "windsor",
        "wollongong"}
# The Italian names on that coast an Italian does use.
ADRIATIC = ("Zagabria", "Spalato", "Zara", "Pola", "Fiume", "Rovigno", "Parenzo", "Sebenico")


def places():
    out = {}
    for f in sorted(glob.glob(str(ROOT / "data" / "cities" / "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        if d.get("city"):
            pts = [(t["location"]["latitude"], t["location"]["longitude"]) for t in d.get("trees") or []
                   if None not in ((t.get("location") or {}).get("latitude"), (t.get("location") or {}).get("longitude"))]
            out[pathlib.Path(f).stem] = {"name": d["city"], "country": d.get("country"), "pts": pts}
    return out


def post(api, q):
    req = urllib.request.Request(api, data=urllib.parse.urlencode({**q, "format": "json"}).encode(),
                                 headers={"User-Agent": "place-names-script/1.0"})
    why = None
    for wait in (60, 60, 120, 0):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.load(r)
            if "error" not in d:
                return d
            why = d["error"].get("code")
        except (urllib.error.URLError, TimeoutError) as e:
            why = e
            after = getattr(e, "headers", None) and e.headers.get("Retry-After")
            if wait and after and after.isdigit():
                wait = min(int(after) + 5, 300)
        print("  waiting %ds: %s" % (wait, why), flush=True)
        time.sleep(wait)
    raise RuntimeError("no answer: %s" % why)


def ask(titles):
    """{title: {"at": [lat, lng], "title": today's title, "labels": {language: label}}}
    for at most fifty articles: Wikipedia says where each lies and what it is
    called today, Wikidata what each language calls it."""
    w = post("https://en.wikipedia.org/w/api.php",
             {"action": "query", "titles": "|".join(titles), "redirects": "1", "prop": "coordinates", "colimit": "max"})["query"]
    to = {x["from"]: x["to"] for k in ("normalized", "redirects") for x in w.get(k, [])}
    at = {p["title"]: [p["coordinates"][0]["lat"], p["coordinates"][0]["lon"]]
          for p in w["pages"].values() if p.get("coordinates")}
    now = {}
    for t in titles:
        n = to.get(t, t)
        now[t] = to.get(n, n)
    d = post("https://www.wikidata.org/w/api.php",
             {"action": "wbgetentities", "sites": "enwiki", "titles": "|".join(sorted(set(now.values()))),
              "props": "labels|sitelinks", "sitefilter": "enwiki", "languages": "|".join(LANGS)})
    labels = {e["sitelinks"]["enwiki"]["title"]: {k: v["value"] for k, v in e.get("labels", {}).items()}
              for e in d["entities"].values() if e.get("sitelinks", {}).get("enwiki")}
    return {t: {"at": at.get(n), "title": n, "labels": labels.get(n, {})} for t, n in now.items()}


def km(a, b):
    la, lb = math.radians(a[0]), math.radians(b[0])
    h = math.sin((lb - la) / 2) ** 2 + math.cos(la) * math.cos(lb) * math.sin(math.radians(b[1] - a[1]) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def fold(s):
    s = unicodedata.normalize("NFKD", s.replace("ø", "o").replace("ß", "ss").replace("ł", "l"))
    return re.sub(r"[^a-z0-9]+", " ", "".join(c for c in s if not unicodedata.combining(c)).lower()).strip()


def accents(s):
    return [c for c in unicodedata.normalize("NFKD", s) if unicodedata.combining(c)]


def bare(s):
    return re.sub(r"[^\w]+", "", s)


def row_for(p, got, read=False):
    """What each language calls this place, or {} when the article is another
    place's: "Boulder" was the stone, "Bonnerue" the town it belongs to."""
    if not got or not p["pts"] or not (got.get("at") or read):
        return {}
    if got.get("at") and min(km(got["at"], q) for q in p["pts"]) > NEAR_KM:
        return {}
    ours = fold(p["name"])
    if "," in p["name"] or fold(re.split(r"[,(]", got["title"])[0]) != ours:
        return {}
    out = {}
    for lang, v in got["labels"].items():
        v = tidy(v, lang, p["country"])
        if lang not in ("ja", "ko"):
            # "Frankfurt am Main", "Nationaal park Fulufjället": our own name with more around it.
            if ours in fold(v) and ours != fold(v):
                continue
            # The same name in a scholar's spelling: Kyōto, Hội An, Bradford-on-Avon.
            if ours == fold(v) and (re.search(r"[\u0100\u0101\u0112\u0113\u012a\u012b\u014c\u014d\u016a\u016b\u1e00-\u1eff]", v)
                                    or bare(v) == bare(p["name"]) or len(accents(v)) < len(accents(p["name"]))):
                continue
            # Venice's names along the Adriatic: Ragusa is a town in Sicily to an Italian today.
            if lang == "it" and p["country"] in ("Croatia", "Montenegro") and v not in ADRIATIC:
                continue
            v = v[:1].upper() + v[1:]  # "lac Big Bear" opens a label here
        out[lang] = v
    return out


def tidy(label, lang, country):
    """The name as people say it: no "(city)", no "-shi" the reader never says."""
    s = re.sub(r"\s*[(（].*?[)）]\s*$", "", label).strip()
    s = re.split(r"[,、]", s)[0].strip()
    if lang == "ja" and country in ("Japan", "China", "Taiwan", "South Korea") and len(s) > 2:
        s = re.sub(r"(特別市|広域市|市|町|村)$", "", s)
    if lang == "ko" and country in ("Japan", "China", "Taiwan", "South Korea") and len(s) > 2:
        s = re.sub(r"(특별자치시|특별시|광역시|시|군|정|촌)$", "", s)
    return s


def settle(rows, here):
    """data/i18n's own name for a place, then HAND, over what was found."""
    for lang in LANGS:
        for f in glob.glob(str(ROOT / "data" / "i18n" / lang / "*.json")):
            slug, name = pathlib.Path(f).stem, json.load(open(f, encoding="utf-8")).get("city")
            if slug in here and name:
                rows.setdefault(slug, {})[lang] = name
    for slug, by in HAND.items():
        rows.setdefault(slug, {}).update(by)
    out = {}
    for slug in sorted(rows):
        if slug in here:
            row = {l: rows[slug][l] for l in LANGS if rows[slug].get(l) and rows[slug][l] != here[slug]["name"]}
            # Another script than the language's own is no name for that reader.
            out[slug] = {l: v for l, v in row.items() if not faults({slug: {l: v}}, here)}
    return out


def faults(rows, here):
    out = []
    for slug, row in rows.items():
        if slug not in here:
            out.append("%s: no such place" % slug)
            continue
        for lang, v in row.items():
            if lang not in LANGS:
                out.append("%s: %s is no language of the apps" % (slug, lang))
            elif not v or v == here[slug]["name"]:
                out.append("%s: the %s name says nothing new" % (slug, lang))
            elif re.search(r"[(),（）]", v):
                out.append("%s: the %s name %r carries an addition" % (slug, lang, v))
            elif lang == "ja" and not re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", v):
                out.append("%s: the Japanese name %r is not in Japanese" % (slug, v))
            elif lang == "ko" and not re.search(r"[\uac00-\ud7a3]", v):
                out.append("%s: the Korean name %r is not in Korean" % (slug, v))
            elif lang not in ("ja", "ko") and re.search(r"[^\u0000-\u024f\u1e00-\u1eff\u2019]", v):
                out.append("%s: the %s name %r" % (slug, lang, v))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--again", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    here = places()
    rows = json.loads(FILE.read_text(encoding="utf-8")) if FILE.exists() else {}
    if a.check:
        bad = faults(rows, here)
        print("\n".join(bad) or "place names: %d places, no faults" % len(rows))
        return 1 if bad else 0
    titles = json.loads((ROOT / "data" / "city-aliases.json").read_text(encoding="utf-8"))["wikipedia_titles"]
    raw = json.loads(RAW.read_text(encoding="utf-8")) if RAW.exists() and not a.all else {}
    todo = [s for s in here if s in titles and (a.all or a.again or s not in rows)]
    asked = sorted({titles[s] for s in todo} - set(raw))
    for i in range(0, len(asked), 50):
        raw.update(ask(asked[i:i + 50]))
        RAW.parent.mkdir(exist_ok=True)
        RAW.write_text(json.dumps(raw, ensure_ascii=False), encoding="utf-8")
        print("  %d of %d" % (min(i + 50, len(asked)), len(asked)), flush=True)
        time.sleep(10)  # a faster round met Wikimedia's limit (2026-12-28)
    for s in todo:
        rows[s] = row_for(here[s], raw.get(titles[s]), s in READ)
    rows = settle(rows, here)
    FILE.write_text(json.dumps(rows, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    print("asked %d; %d places, %d with another name in some language" % (
        len(asked), len(here), sum(1 for r in rows.values() if r)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
