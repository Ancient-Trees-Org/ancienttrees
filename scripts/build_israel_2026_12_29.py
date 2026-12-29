"""Write the 2026-12-29 Israel pass into data/cities/.

    python3 scripts/build_israel_2026_12_29.py [--check]

Hidde, 2026-12-29: tree searches in Taiwan, Israel, Iceland and Poland
(DECISIONS.md). Reads data/research/israel-dec29-written.json (trees, keyed by
place) and israel-dec29-places.json; titles went in through tree_titles.py.
APP FIRST (findable.RESEARCH_OPEN_COUNTRIES): the app gets these, the web not.
The border line of the run is checked here: nothing north of Route 89
(latitude 33.0), nothing in the West Bank, East Jerusalem or on the Golan.
Re-runnable: a place that already exists is left alone.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, CITIES = os.path.join(ROOT, "data", "research"), os.path.join(ROOT, "data", "cities")
NO_PHOTO = {"url": None, "license": None, "attribution": None, "status": "missing"}


def load(name):
    return json.load(open(os.path.join(R, name), encoding="utf-8"))


def main():
    trees, places = load("israel-dec29-written.json"), load("israel-dec29-places.json")
    assert set(trees) == set(places), set(trees) ^ set(places)
    bad = []
    for slug, ts in trees.items():
        for t in ts:
            loc, n = t["location"], len(t["story"].split())
            if not (29.5 < loc["latitude"] < 33.0 and 34.4 < loc["longitude"] < 35.57):
                bad.append((t["id"], "outside the area of this run"))
            if not 8 <= n <= 80:
                bad.append((t["id"], "story of %d words" % n))
            if len(t["how_to_recognise"]) >= 240:
                bad.append((t["id"], "recognition line too long"))
            if re.search("[\u2013\u2014]", json.dumps(t, ensure_ascii=False)):
                bad.append((t["id"], "dash"))
            t.setdefault("photo", dict(NO_PHOTO))
            t["curation_status"] = "flagged"
        n = len(places[slug]["intro"].split())
        if not 60 <= n <= 100:
            bad.append((slug, "intro of %d words" % n))
        if len(places[slug]["meta_description"]) > 155:
            bad.append((slug, "description too long"))
    for b in bad:
        print("BAD", *b)
    if bad or "--check" in sys.argv:
        sys.exit(1 if bad else 0)
    for slug, ts in trees.items():
        path = os.path.join(CITIES, slug + ".json")
        if os.path.exists(path):
            print("already there:", slug)
            continue
        p = dict(places[slug])
        d = {"city": p.pop("city"), "country": "Israel", "status": "needs_curation"}
        d.update(p, hero_tree_id=ts[0]["id"], oldest_tree_id=ts[0]["id"], trees=ts)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(slug, len(ts))


if __name__ == "__main__":
    main()
