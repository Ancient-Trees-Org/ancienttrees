#!/usr/bin/env python3
"""What a photograph shows, for the Seasons row (Hidde, 2026-12-08, "Ja, bouw het").

The tree page files each photograph under spring, summer, autumn or winter.
By its month alone that went wrong: an early-April poplar still bare, a mild
green November, a forwarded photo dated the day it was picked. The judge who
looks at a photograph now records what it shows in `photo.season_seen`:

    snow, bare, blossom, fresh_leaf, green, turning

and seasonOfShot() in site/src/lib/seasons.ts files it by that first; the
month only chooses among the seasons that state fits (the table in
site/src/lib/season-seen.json, read here too, so the rule lives once).
Leave it out when the photo shows no season (a bark close-up, a plaque).

Usage:
    python3 scripts/season_seen.py --set <city>/<tree_id> <photo> <state>
        <photo> is the photo's url, its file name, or its sighting id
    python3 scripts/season_seen.py --check   photos whose state and month
        cannot both be true (a wrong date, or the wrong tree): look again
    python3 scripts/season_seen.py --todo [--all]   photos on trees with a
        Seasons row that carry no state yet, readers' first (--all: every one)
    python3 scripts/season_seen.py --apply <file.json>   many at once:
        [{"tree": "<city>/<id>", "photo": "<url|file|sighting>", "seen": "<state>"}]
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLE = os.path.join(ROOT, "site", "src", "lib", "season-seen.json")
CITIES = os.path.join(ROOT, "data", "cities")
SEASONS = ["spring", "summer", "autumn", "winter"]


def table_file():
    with open(TABLE, encoding="utf-8") as fh:
        return json.load(fh)


def states():
    return table_file()["states"]


_HABIT = None


def seasonal(tree):
    """isSeasonal() in seasons.ts: outside the tropics, and deciduous by the
    species' phenology file, else by the genus lists in season-seen.json."""
    global _HABIT
    lat = (tree.get("location") or {}).get("latitude")
    if not isinstance(lat, (int, float)) or abs(lat) < 25:
        return False
    if _HABIT is None:
        _HABIT = {}
        for f in glob.glob(os.path.join(ROOT, "data", "phenology", "*.json")):
            with open(f, encoding="utf-8") as fh:
                e = json.load(fh)
            for name in [e.get("common_name")] + list(e.get("covers") or []):
                if name and e.get("habit"):
                    _HABIT.setdefault(name, e["habit"])
        # The entry's own name wins over another entry's covers, as in phenologyByName.
        for f in glob.glob(os.path.join(ROOT, "data", "phenology", "*.json")):
            with open(f, encoding="utf-8") as fh:
                e = json.load(fh)
            if e.get("common_name") and e.get("habit"):
                _HABIT[e["common_name"]] = e["habit"]
    species = tree.get("species") or ""
    habit = _HABIT.get(species.split(" (")[0])
    if habit:
        return habit == "deciduous"
    t, latin = table_file(), species.lower()
    if any(g in latin for g in t["evergreen"]):
        return False
    return any(g in latin for g in t["deciduous"])


def month_season(month, lat):
    """The plain meteorological season of a month, flipped south. The colour
    months in seasons.ts only ever move a photo between neighbouring seasons,
    so a state the plain season cannot share is a real disagreement."""
    if not isinstance(month, int) or not 1 <= month <= 12:
        return None
    k = 0 if 3 <= month <= 5 else 1 if 6 <= month <= 8 else 2 if 9 <= month <= 11 else 3
    if isinstance(lat, (int, float)) and lat < 0:
        k = (k + 2) % 4
    return SEASONS[k]


def shots(tree):
    return [p for p in [tree.get("photo") or {}] + list(tree.get("photos") or [])
            if isinstance(p, dict) and p.get("url")]


def matches(photo, key):
    key = (key or "").strip().lower()
    url = (photo.get("url") or "").lower()
    sid = str(photo.get("sighting_id") or "").lower()
    return bool(key) and (url == key or url.rsplit("/", 1)[-1] == key
                          or (sid and sid.startswith(key)))


def set_seen(city, tree_id, key, state, table=None):
    """Write the state on one photograph. Returns a line saying what happened."""
    table = table or states()
    if state not in table:
        return "REFUSED %s/%s: %r is not one of %s" % (city, tree_id, state, ", ".join(table))
    path = os.path.join(CITIES, city + ".json")
    if not os.path.exists(path):
        return "REFUSED %s: no such place" % city
    with open(path, encoding="utf-8") as fh:
        doc = json.load(fh)
    for t in doc.get("trees") or []:
        if t.get("id") != tree_id:
            continue
        hit = [p for p in shots(t) if matches(p, key)]
        if len(hit) != 1:
            return "REFUSED %s/%s: %d photographs match %r" % (city, tree_id, len(hit), key)
        hit[0]["season_seen"] = state
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        return "SET %s/%s %s: %s" % (city, tree_id, hit[0]["url"].rsplit("/", 1)[-1], state)
    return "REFUSED %s/%s: no such tree" % (city, tree_id)


def disagreements(table=None):
    """Photos whose recorded state no season of their month can show."""
    table = table or states()
    out = []
    for path in sorted(glob.glob(os.path.join(CITIES, "*.json"))):
        with open(path, encoding="utf-8") as fh:
            doc = json.load(fh)
        city = os.path.basename(path)[:-5]
        for t in doc.get("trees") or []:
            lat = (t.get("location") or {}).get("latitude")
            for p in shots(t):
                seen = p.get("season_seen")
                if not seen:
                    continue
                if seen not in table:
                    out.append((city, t.get("id"), p["url"], seen, None, "unknown state"))
                    continue
                m = p.get("taken_month")
                by_month = month_season(m, lat)
                # A season does not end on the first of the month: gold
                # leaves on 3 December are a late autumn, not a wrong date.
                # Only a look that no neighbouring month allows is flagged.
                near = {month_season((m + d - 1) % 12 + 1, lat) for d in (-1, 0, 1)} if by_month else set()
                if by_month and not near & set(table[seen]):
                    out.append((city, t.get("id"), p["url"], seen, p.get("taken_month"),
                                "%s photo dated in %s" % (seen, by_month)))
    return out


def todo(readers_only=True):
    """Photos on trees with a Seasons row that carry no state yet."""
    out = []
    for path in sorted(glob.glob(os.path.join(CITIES, "*.json"))):
        with open(path, encoding="utf-8") as fh:
            doc = json.load(fh)
        city = os.path.basename(path)[:-5]
        for t in doc.get("trees") or []:
            if not seasonal(t):
                continue
            for p in shots(t):
                if p.get("season_seen") or p.get("status") not in ("approved", "found_needs_check"):
                    continue
                if readers_only and p.get("source") not in ("contributor", "mine", "mail"):
                    continue
                out.append((city, t.get("id"), t.get("species") or "", p["url"], p.get("taken_month")))
    return out


def main(argv):
    if "--set" in argv:
        i = argv.index("--set")
        try:
            where, key, state = argv[i + 1], argv[i + 2], argv[i + 3]
            city, tree_id = where.split("/", 1)
        except (IndexError, ValueError):
            print(__doc__)
            return 2
        line = set_seen(city, tree_id, key, state)
        print(line)
        return 0 if line.startswith("SET") else 1
    if "--apply" in argv:
        with open(argv[argv.index("--apply") + 1], encoding="utf-8") as fh:
            rows = json.load(fh)
        table, bad = states(), 0
        for r in rows:
            city, tree_id = str(r.get("tree", "")).split("/", 1)
            line = set_seen(city, tree_id, r.get("photo"), r.get("seen"), table)
            bad += not line.startswith("SET")
            print(line)
        return 1 if bad else 0
    if "--check" in argv:
        rows = disagreements()
        for city, tid, url, seen, month, why in rows:
            print("%s/%s %s: %s; look again (a wrong date, or another tree)"
                  % (city, tid, url.rsplit("/", 1)[-1], why))
        print("%d photograph(s) whose look and date disagree" % len(rows))
        return 1 if rows else 0
    if "--todo" in argv:
        rows = todo(readers_only="--all" not in argv)
        for city, tid, species, url, month in rows:
            print("%s/%s\t%s\tmonth %s\t%s" % (city, tid, species[:40], month or "-", url))
        print("%d photograph(s) without a recorded season" % len(rows))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
