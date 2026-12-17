#!/usr/bin/env python3
"""Fill the search's list of places (supabase/search-places.sql): every town
above 500 people, the states, provinces and counties, the countries, the known
islands, national parks and regions, and the postcodes of the countries our
visitors come from, each also by its name in other languages (Hidde, 2026-12-17).

Source: GeoNames (CC BY 4.0, https://www.geonames.org/, credited on /sources),
files we keep, never a service the site calls. Twice a year is plenty:

    curl -m 300 -o out/geonames/cities500.zip https://download.geonames.org/export/dump/cities500.zip
    curl -m 60 -o out/geonames/admin1CodesASCII.txt https://download.geonames.org/export/dump/admin1CodesASCII.txt
    curl -m 60 -o out/geonames/admin2Codes.txt https://download.geonames.org/export/dump/admin2Codes.txt
    curl -m 60 -o out/geonames/countryInfo.txt https://download.geonames.org/export/dump/countryInfo.txt
    curl -m 900 -o out/geonames/all/allCountries.zip https://download.geonames.org/export/dump/allCountries.zip   (423 MB)
    curl -m 300 -o out/geonames/postal/allCountries.zip https://download.geonames.org/export/zip/allCountries.zip

    python3 scripts/places_load.py --csv out/places   places.csv and keys.csv, for a test database
    python3 scripts/places_load.py --send             empties and fills the two tables (about 5 minutes;
                                                      the search finds only our own places meanwhile)
    python3 scripts/places_load.py --check            the live list answers what it should
"""
import argparse
import collections
import csv
import io
import json
import math
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "out", "geonames")
BASE = "https://caimvxiyrtifilimlkqw.supabase.co"

# GeoNames' names where ours differ, so a row says what our pages say.
COUNTRY = {"Czechia": "Czech Republic", "Türkiye": "Turkey", "Republic of Korea": "South Korea",
           "The Netherlands": "Netherlands", "Curacao": "Curaçao"}
ALSO = {"GB": ["uk", "britain", "great britain"], "US": ["usa", "u s", "u s a", "america"],
        "NL": ["holland", "the netherlands"], "AE": ["uae"], "CZ": ["czechia"], "TR": ["turkiye"]}
# The letters people write behind a town. GeoNames' own code is already that in
# the United States; Canada and Australia are numbered there.
SHORT = {"CA": {"Alberta": "ab", "British Columbia": "bc", "Manitoba": "mb", "New Brunswick": "nb",
                "Newfoundland and Labrador": "nl", "Nova Scotia": "ns", "Ontario": "on",
                "Prince Edward Island": "pe", "Quebec": "qc", "Saskatchewan": "sk", "Yukon": "yt",
                "Northwest Territories": "nt", "Nunavut": "nu"},
         "AU": {"New South Wales": "nsw", "Victoria": "vic", "Queensland": "qld", "South Australia": "sa",
                "Western Australia": "wa", "Tasmania": "tas", "Northern Territory": "nt",
                "Australian Capital Territory": "act"}}
# Where our visitors are. The rest would double the table for nobody.
POSTCODES = {"US", "GB", "CA", "AU", "NZ", "IE", "NL", "BE", "LU", "DE", "AT", "CH", "FR", "ES", "PT", "IT",
             "DK", "NO", "SE", "FI", "PL", "CZ", "JP", "ZA", "HR", "SI", "HU", "IS", "MT", "SK"}
CUT = {"PT": 4, "JP": 3}          # the rest of the code names a street
SKIP = {"PPLH", "PPLQ", "PPLW", "PPLCH"}   # gone or abandoned
ALIASES_FROM = 50000              # people; smaller towns answer to their own two names
# Islands, parks and regions (Hidde, 2026-12-17, on Skye and the Peak District).
# GeoNames holds half a million, most of them a rock or a hollow; how many names
# one has in other languages is how well it is known.
NATURE = {"ISL", "ISLS", "PRK", "RGN", "RGNL", "MTS", "HLLS", "FRST", "PEN", "AREA", "UPLD", "VAL"}
WEST = {"GB", "IE", "NL", "BE", "LU", "DE", "AT", "CH", "FR", "ES", "PT", "IT", "DK", "US", "CA", "AU", "NZ"}
PARK = re.compile(r"national ?park|parc national|parco nazionale|parque nacional|nationaal park", re.I)
# The name people use where the file's differs, and what else they type.
NAMED = {("GB", "Island of Skye"): ("Isle of Skye", "skye"), ("GB", "Cotswold Hills"): ("Cotswolds",),
         ("GB", "Peak District"): ("Peak District",), ("GB", "Lake District"): ("Lake District",),
         ("GB", "Orkney Islands"): ("Orkney", "orkneys"), ("GB", "Chiltern Hills"): ("Chiltern Hills", "chilterns"),
         ("GB", "Exmoor National Park"): ("Exmoor",), ("GB", "Dartmoor National Park"): ("Dartmoor",),
         ("GB", "Snowdonia"): ("Snowdonia", "snowdonia national park"), ("GB", "South Downs"): ("South Downs",),
         ("GB", "New Forest"): ("New Forest", "new forest national park"), ("GB", "Cairngorms National Park"): ("Cairngorms",),
         ("GB", "Sherwood Forest"): ("Sherwood Forest",), ("GB", "Epping Forest"): ("Epping Forest",),
         ("GB", "Savernake Forest"): ("Savernake Forest",), ("GB", "Isle of Mull"): ("Isle of Mull",),
         ("GB", "Outer Hebrides"): ("Outer Hebrides",), ("AU", "Blue Mountains National Park"): ("Blue Mountains",),
         ("NL", "Veluwe"): ("Veluwe", "de veluwe"), ("NL", "Achterhoek"): ("Achterhoek", "de achterhoek"),
         ("NL", "Gooi"): ("Gooi",), ("IT", "Dolomiti"): ("Dolomites", "dolomieten"), ("ES", "Minorca"): ("Menorca",),
         ("DE", "Rügen Island"): ("Rügen",), ("PT", "Costa del Algarve"): ("Algarve",),
         ("FR", "Val de Loire"): ("Loire Valley",), ("JP", "Yae-dake"): ("Yakushima",)}


def key(s):
    """The same as place_key() in supabase/search-places.sql."""
    s = unicodedata.normalize("NFKD", (s or "").lower())
    s = re.sub("[̀-ͯ]", "", s)
    s = s.replace("ß", "ss").replace("æ", "ae").replace("œ", "oe").translate(str.maketrans("łøđðı", "loddi"))
    s = re.sub("[\\s.,;:!?\"'`()\\[\\]/_‘’ʻʼ-]+", " ", s).strip()
    return re.sub("^ste ", "sainte ", re.sub("^st ", "saint ", s))


def rows_of(path, inner=None):
    if inner:
        with zipfile.ZipFile(path) as z, z.open(inner) as fh:
            for line in io.TextIOWrapper(fh, encoding="utf-8"):
                yield line.rstrip("\n").split("\t")
    else:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                if not line.startswith("#"):
                    yield line.rstrip("\n").split("\t")


def near_by(stand, w, km):
    return math.hypot(stand[2] - w["lat"], (stand[3] - w["lng"]) * math.cos(math.radians(w["lat"]))) * 111 < km


def zoom_for(points):
    """The zoom that frames an area's towns, from the middle nine tenths of them."""
    la = sorted(p[0] for p in points)
    ln = sorted(p[1] for p in points)
    cut = len(la) // 20
    tall = la[-1 - cut] - la[cut]
    wide = (ln[-1 - cut] - ln[cut]) * math.cos(math.radians(la[len(la) // 2]))
    return max(4, min(10, round(math.log2(360 / max(tall, wide, 0.3)))))


def other_names(text):
    """Airport codes (AMS) are in there too, and are nobody's search."""
    return [x for x in text.split(",") if (len(x) > 2 or ord(x[:1] or "a") > 0x2E80) and not re.fullmatch("[A-Z]{2,4}", x)]


def read_all(land, first):
    """Out of the big file: what states and countries are called elsewhere, and
    the islands, parks and regions people know."""
    called, wild = collections.defaultdict(list), []
    for c in rows_of(os.path.join(SRC, "all", "allCountries.zip"), "allCountries.txt"):
        cc, code = c[8], c[7]
        if code == "ADM1" and cc in POSTCODES | {"GR"}:
            called["%s.%s" % (cc, c[10])] += other_names(c[3]) + [c[1], c[2]]
        elif code != "ADM1" and (code.startswith("PCL") and code != "PCLH" or code == "TERR"):
            called[cc] += other_names(c[3])
        if not (code in NATURE or code == "CST" and (cc, c[1]) in NAMED) or not (cc in land or c[1] == "Channel Islands"):
            continue
        named = NAMED.get((cc, c[1]))
        also, pop = other_names(c[3]), int(c[14] or 0)
        fame = len(also)
        island = code.startswith("ISL")
        if not (named or pop >= 1000 and island or fame >= 12 and code not in ("AREA", "VAL")
                or code == "PRK" and PARK.search(c[1] + "," + c[3])
                or cc in WEST and fame >= (2 if cc in ("GB", "IE", "NL", "BE") else 4) and code not in ("AREA", "VAL", "PRK")):
            continue
        also += [c[2]] + ([c[1]] + list(named[1:]) if named else [])
        for x in list(also) + [c[1]]:
            short = re.sub(r"^(isle|island) of | (national|state) park$", "", x, flags=re.I)
            if short != x and len(short) > 3:
                also.append(short)
        zoom = (7 if pop >= 3000000 else 8 if pop >= 600000 else 9 if pop >= 20000 or fame >= 12 else 10) if island else \
            10 if code in ("FRST", "PRK") else 8 if fame >= 12 else 9
        a1 = "%s.%s" % (cc, c[10])
        wild.append({"name": named[0] if named else c[1], "code": a1 if a1 in first else cc or "GG", "cc": cc,
                     "region": first.get(a1, ""), "country": land.get(cc, "Guernsey and Jersey"), "lat": float(c[4]),
                     "lng": float(c[5]), "pop": max(pop, fame * 3000, 3000 if named else 0), "zoom": zoom, "also": also})
    return called, wild


def build():
    places, keys = [], []

    def add(kind, name, region, country, code, lat, lng, pop, zoom, *ways):
        pid = len(places) + 1
        if kind != "z":
            stands[code.split(".")[0], key(name)].append((kind, pid, lat, lng))
        places.append((pid, kind, name, region, country, code, round(lat, 4), round(lng, 4), pop, zoom))
        seen = {}
        for x in (name,) + ways:
            x = x if kind == "z" else key(x)
            if x and len(x) <= 80:
                seen.setdefault(x, 1)
        keys.extend((x, pid, kind) for x in seen)

    names = json.load(open(os.path.join(ROOT, "data", "country-names.json"), encoding="utf-8"))
    land = {c[0]: COUNTRY.get(c[4], c[4]) for c in rows_of(os.path.join(SRC, "countryInfo.txt")) if len(c) > 4}
    first = {c[0]: c[1] for c in rows_of(os.path.join(SRC, "admin1CodesASCII.txt"))}
    second = {c[0]: (c[1], c[2]) for c in rows_of(os.path.join(SRC, "admin2Codes.txt"))}
    called, wild = read_all(land, first)
    stands = collections.defaultdict(list)
    spots = collections.defaultdict(list)
    size = {}
    people = collections.Counter()
    for c in rows_of(os.path.join(SRC, "cities500.zip"), "cities500.txt"):
        cc = c[8]
        if c[7] in SKIP or cc not in land:
            continue
        pop, lat, lng = int(c[14] or 0), float(c[4]), float(c[5])
        a1 = "%s.%s" % (cc, c[10]) if "%s.%s" % (cc, c[10]) in first else cc
        a2 = "%s.%s" % (a1, c[11]) if a1 != cc and "%s.%s" % (a1, c[11]) in second else a1
        for area in {cc, a1, a2}:
            spots[area].append((lat, lng))
            # A city's own districts are counted in the city already.
            people[area] += pop if c[7] != "PPLX" else 0
        also = [c[2]]
        if pop >= ALIASES_FROM:
            also += other_names(c[3])
        for x in {key(c[1]), key(c[2])}:
            size[cc, x] = max(pop, size.get((cc, x), 0))
        add("t", c[1], first.get(a1, ""), land[cc], a2, lat, lng, pop if c[7] != "PPLX" else pop // 10, 11, *also)

    def middle(code):
        p = spots[code]
        return sorted(x[0] for x in p)[len(p) // 2], sorted(x[1] for x in p)[len(p) // 2], people[code], zoom_for(p)

    for code, name in first.items():
        cc = code.split(".")[0]
        if code in spots and cc in land:
            short = [code.split(".")[1].lower()] if cc == "US" else [SHORT.get(cc, {}).get(name, "")]
            add("r", name, "", land[cc], code, *middle(code), *called[code], *short, *names.get("states", {}).get(name, []) if cc == "US" else short)
    for code, (name, plain) in second.items():
        cc = code.split(".")[0]
        if cc == "NL":
            name, plain = name.replace("Gemeente ", ""), plain.replace("Gemeente ", "")
        if code in spots and cc in land:
            add("c", name, first.get(code.rsplit(".", 1)[0], ""), land[cc], code, *middle(code), plain,
                re.sub(r" (County|Parish|Borough)$", "", name) if cc == "US" else
                # "sussex" is East and West Sussex.
                re.sub(r"^(East|West|North|South) ", "", name) if cc == "GB" else plain)
    for cc, name in land.items():
        if cc in spots:
            add("k", name, "", name, cc, *middle(cc), *called[cc], cc.lower(), *ALSO.get(cc, []), *names.get("names", {}).get(name, []))
    # Corfu the island is Corfu the town to somebody searching, and Sicily the
    # island the region: one row, which then answers to the names of both.
    have = {(k[0], k[1]) for k in keys}
    for w in sorted(wild, key=lambda w: -w["pop"]):
        k = key(w["name"])
        twin = [s for s in stands.get((w["cc"], k), []) if s[0] in "rc" or s[0] == "n" and near_by(s, w, 60) or near_by(s, w, 25)]
        # The Peak District and its National Park are one place to somebody searching.
        short = re.sub(" national park$", "", k)
        twin = twin or short != k and [s for s in stands.get((w["cc"], short), []) if s[0] == "n" and near_by(s, w, 60)]
        if twin:
            pid, kind = twin[0][1], twin[0][0]
            for x in sorted({key(x) for x in w["also"]}):   # the same order every run, or --resume goes wrong
                if x and len(x) <= 80 and (x, pid) not in have:
                    have.add((x, pid))
                    keys.append((x, pid, kind))
            continue
        add("n", w["name"], w["region"], w["country"], w["code"], w["lat"], w["lng"], w["pop"], w["zoom"], *w["also"])
        have.update((key(x), len(places)) for x in w["also"] + [w["name"]])
    codes = collections.OrderedDict()
    for c in rows_of(os.path.join(SRC, "postal", "allCountries.zip"), "allCountries.txt"):
        if c[0] in POSTCODES and c[9] and c[10] and "CEDEX" not in c[1].upper():
            z = re.sub("[^a-z0-9]", "", c[1].lower())[:CUT.get(c[0], 10)]
            codes.setdefault((c[0], z), []).append((float(c[9]), float(c[10]), c[2], c[3], c[1]))
    for (cc, z), at in codes.items():
        lat = sorted(x[0] for x in at)[len(at) // 2]
        lng = sorted(x[1] for x in at)[len(at) // 2]
        # Of the names under one code, the largest town's: Sydney, not Parliament House.
        near = min(at, key=lambda x: (-size.get((cc, key(x[2])), 0), abs(x[0] - lat) + abs(x[1] - lng)))
        written = near[4] if cc not in CUT else near[4][:CUT[cc]]
        add("z", "%s, %s" % (written, near[2]), near[3], land[cc], cc, lat, lng, 0, 12, z)
    # A postcode answers to its code, not to "98106, Seattle".
    keys = [k for k in keys if k[2] != "z" or "," not in k[0]]
    return places, keys


P = ("id", "kind", "name", "region", "country", "code", "lat", "lng", "pop", "zoom")
K = ("key", "place", "kind")


def call(method, path, body=None, secret=None, prefer="return=minimal"):
    req = urllib.request.Request(BASE + path, method=method, data=None if body is None else json.dumps(body).encode(),
                                 headers={"apikey": secret, "Authorization": "Bearer " + secret,
                                          "Content-Type": "application/json", "Prefer": prefer})
    # A statement the database gave up on (its 8 seconds) was undone whole, so it
    # can simply be asked again.
    for wait in (5, 15, 30, 60, None):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                text = r.read()
                return json.loads(text) if text else None
        except urllib.error.HTTPError as e:
            print("  HTTP %d %s" % (e.code, e.read()[:200]), flush=True)
            if e.code < 500 or wait is None:
                raise
            time.sleep(wait)


def count(table, secret):
    req = urllib.request.Request(BASE + "/rest/v1/%s?select=kind&limit=1" % table, headers={
        "apikey": secret, "Authorization": "Bearer " + secret, "Prefer": "count=exact"})
    for wait in (10, 30, 60, None):   # right after filling, counting can run out of its time
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return int(r.headers["content-range"].split("/")[1])
        except urllib.error.HTTPError:
            if wait is None:
                raise
            time.sleep(wait)


# What must answer, and with what on top: searches that found nothing in 2026.
WANT = [("houston texas", "Houston"), ("sydney australia", "Sydney"), ("newcastle nsw", "Newcastle"),
        ("cascais, pt", "Cascais"), ("shropshire", "Shropshire"), ("tintagel", "Tintagel"), ("kent uk", "Kent"),
        ("florida usa", "Florida"), ("australia victoria", "Victoria"), ("springfield illinois usa", "Springfield"),
        ("taos, new mexico", "Taos"), ("sw1a 1aa", "SW1A"), ("98106", "98106"), ("1012 AB", "1012"),
        ("amaterdam", "Amsterdam"), ("capetown", "Cape Town"), ("bermuda", "Bermuda"), ("st louis", "St. Louis"), ("twickenham", "Twickenham"),
        ("sussex", "West Sussex"), ("tunbridge wells", "Royal Tunbridge Wells"), ("ginkgo amsterdam", "Amsterdam"),
        ("houston t", "Houston"), ("東京", "Tokyo"),
        ("sicilia", "Sicily"), ("sicilië", "Sicily"), ("toscana", "Tuscany"), ("bayern", "Bavaria"), ("duitsland", "Germany"),
        ("mallorca", "Mallorca"), ("majorca", "Mallorca"), ("texel", "Texel"), ("skye", "Isle of Skye"),
        ("skye scotland", "Isle of Skye"), ("tenerife", "Tenerife"), ("bornholm", "Bornholm"), ("peak district", "Peak District"),
        ("the cotswolds", "Cotswolds"), ("exmoor", "Exmoor"), ("dolomiti", "Dolomites"), ("algarve", "Algarve"),
        ("veluwe", "Veluwe"), ("utrechtse heuvelrug", "Utrechtse Heuvelrug"), ("yosemite", "Yosemite"),
        ("yakushima", "Yakushima"), ("florenz", "Florence"), ("jamiaca", "Jamaica"), ("san", "San"), ("vancouver island", "Vancouver Island")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", metavar="DIR")
    ap.add_argument("--send", action="store_true")
    ap.add_argument("--resume", action="store_true", help="with --send: go on where a broken one stopped, same files")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.csv or a.send:
        places, keys = build()
        print("%d places, %d names: %s" % (len(places), len(keys), dict(collections.Counter(p[1] for p in places))))
    if a.csv:
        os.makedirs(a.csv, exist_ok=True)
        for name, head, rows in (("places", P, places), ("keys", K, keys)):
            with open(os.path.join(a.csv, name + ".csv"), "w", encoding="utf-8", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(head)
                w.writerows(rows)
    if not (a.send or a.check):
        return 0
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import people
    secret = people.service_key()
    if a.send:
        if not a.resume:
            # In steps: one statement over a million rows runs out of its time.
            for table, col in (("place_keys", "place"), ("places", "id")):
                for i in range(0, len(places) + 50000, 10000):
                    call("DELETE", "/rest/v1/%s?%s=gte.%d&%s=lt.%d" % (table, col, i, col, i + 10000), secret=secret)
        for table, head, rows in (("places", P, places), ("place_keys", K, keys)):
            for i in range(count(table, secret) if a.resume else 0, len(rows), 2500):
                call("POST", "/rest/v1/" + table, [dict(zip(head, r)) for r in rows[i:i + 2500]], secret)
                # The same database answers the app: leave it room.
                time.sleep(0.3)
            there = count(table, secret)
            print("%s: %d of %d rows there" % (table, there, len(rows)))
            if there != len(rows):
                return 1
    bad = 0
    for q, want in WANT:
        got = call("POST", "/rest/v1/rpc/search_places", {"q": q}, secret)
        top = got[0]["name"] if got else None
        if not top or not top.startswith(want):
            bad += 1
            print("WRONG  %s: wanted %s, got %s" % (q, want, top))
    print("%d of %d searches answer as they should" % (len(WANT) - bad, len(WANT)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
