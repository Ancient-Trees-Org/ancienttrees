#!/usr/bin/env python3
"""The place search against a real Postgres (search-places.yml): the function in
supabase/search-places.sql, filled with the real list, asked what people asked
the website in 2026 and got nothing for. No postcode of a person's own here.

    PGURL=postgresql://... python3 scripts/test_search_places.py [--show]
"""
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import places_load  # noqa: E402

URL = os.environ["PGURL"]
SHOW = """akron, ohio|albany oregon|arcata, ca|bedford, ny|bingham, uk|bishop ca|boston uk|bradford on avon|buffalo, ny
cambridge nz|cartagena spain|circleville ohio|clinton county iowa|colac victoria|creswell, or|dorchester on thames
falmouth ma|halifax uk|harleston uk|hitchin hertfordshire|ipswich australia|irvine, ca|isle of wight|jim thorpe, pa
kaslo, bc|lille france|ludlow shropshie|monmouth, wales|mullumbimby nsw|murcia, spain|newton stewart|new south wales
norwich uk|oaxaca, mexico|portland maine|reggio nell' emilia|richmond uk|ridgefield wa|shaftesbury, dorset|skye scotland
somerset england|southampton ny|springfield virginia|st.catharines|sunnyvale,ca|texas united states|victoria bc canada
westwood, california|woodbridge suffolk|viginia|aberaeron|hampshire|sussex|wiltshire|malaysia|israel|tobago|guadeloupe
hackney|putney|twickenham|hexham|totnes|sidmouth|portree|llangollen|mertola|morbihan|tunbridge wells|windemere|marooc
madriod|enfielsd|jamiaca|naaldwijjk|new zealanda|british colombia|capetown|storrington|the new forest|peak district
koebenhavn|københavn|αιγινα|東京|london canada|berce 72500|posen mi 49776|10115|2000|ginkgo amsterdam|oak|zzzzqq|%|a_b
houston te|sydney aus|frankfurt am main|san|saint|new|la|sardegna|isle of wigh|isle of mull|long island|black forest|lake district|yellowstone
kyushu|corfu|maui|la palma|ardennes|new forest|snowdonia|the blue mountains|orkney|channel islands|zakynthos|ameland|the hague""".replace("\n", "|").split("|")
# Asked for with a region: the answer may never lie outside it.
INSIDE = [("ipswich australia", "Australia"), ("kent uk", "United Kingdom"), ("boston uk", "United Kingdom"),
          ("falmouth ma", "United States"), ("london canada", "Canada"), ("somerset england", "United Kingdom"),
          ("cambridge nz", "New Zealand"), ("cartagena spain", "Spain")]


def ask(q, near=None):
    lit = lambda s: "null" if s is None else "'" + s.replace("'", "''") + "'"
    sql = "set role anon; select concat_ws('|', name, kind, region, country, how, lat, lng, zoom) from public.search_places(%s, 6, %s)" % (lit(q), lit(near))
    t = time.time()
    r = subprocess.run(["psql", URL, "-qAtX", "-v", "ON_ERROR_STOP=1", "-c", sql], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("%r: %s" % (q, r.stderr))
    return [x.split("|") for x in r.stdout.splitlines()], (time.time() - t) * 1000


def main():
    bad = []
    for q, want in places_load.WANT:
        got, _ = ask(q)
        if not got or not got[0][0].startswith(want):
            bad.append("%s: wanted %s, got %s" % (q, want, got[:2]))
    for q, land in INSIDE:
        got, _ = ask(q)
        if not got or any(g[3] != land for g in got):
            bad.append("%s: not all in %s: %s" % (q, land, got))
    for q, near, land in (("72500", "FR", "France"), ("10115", "DE", "Germany"), ("hackney", "GB", "United Kingdom")):
        got, _ = ask(q, near)
        if not got or got[0][3] != land:
            bad.append("%s near %s: %s" % (q, near, got))
    if "--show" in sys.argv:
        slow, answers = [], {}
        for q in SHOW:
            got, ms = ask(q)
            slow.append((round(ms), q))
            answers[q] = [dict(zip(("name", "kind", "region", "country", "how", "lat", "lng", "zoom"), g)) for g in got]
            print("%-26s %4d ms  %s" % (q, ms, "; ".join("%s (%s, %s, %s) %s" % (g[0], g[1], g[2], g[3], g[4]) for g in got[:3]) or "-"))
        # For looking at the website's list with real answers.
        os.makedirs("out/places", exist_ok=True)
        with open("out/places/answers.json", "w", encoding="utf-8") as fh:
            json.dump(answers, fh, ensure_ascii=False)
        print("slowest", sorted(slow)[-6:])
    # The key the script writes is the key the function asks for.
    r = subprocess.run(["psql", URL, "-qAtX", "-c", "select name, public.place_key(name) from public.places where kind <> 'z'"],
                       capture_output=True, text=True, check=True)
    off = [l for l in r.stdout.splitlines() if l.count("|") == 1 and places_load.key(l.split("|")[0]) != l.split("|")[1]]
    if off:
        bad.append("%d names get another key in the database, e.g. %s" % (len(off), off[:5]))
    for b in bad:
        print("WRONG ", b)
    print("search places: %s" % ("%d wrong" % len(bad) if bad else "all as it should be"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
