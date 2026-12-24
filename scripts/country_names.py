#!/usr/bin/env python3
"""Every country we map, by the names people type for it.

Hidde, 2026-12-08: "waarom kan ik suisse niet vinden in de zoekbalk", then
"Dingen moeten gewoon in meerdere talen beschikbaar zijn. Dus kun je dat
consistent doortrekken." Cities had their other names since 2026-08-18
(scripts/city_names.py) and species since 2026-10-31 (species_names.py);
countries never had any, so Suisse, Zwitserland, Schweiz and España found
nothing on the website or in the app.

The same source and the same rule as the cities: the English Wikipedia's
langlinks, the site's seven languages first and in their own script, then the
country's own language(s) in theirs, then other languages in Latin script.

Writes data/country-names.json {country: [names]}, read by
site/src/lib/country-names.ts for search-index.json (the website) and
browse.json (both apps). FOR SEARCH ONLY: the name a country publishes under
stays the one in the city files.

    python3 scripts/country_names.py            # every country again
    python3 scripts/country_names.py --if-new   # only when a mapped country has none (the night run)
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from city_names import (LANG_PRIORITY, SITE_LANGS, fold, is_latin,  # noqa: E402
                        langlinks_for, strip_qualifier)

ROOT = pathlib.Path(__file__).resolve().parent.parent
CITIES = ROOT / "data" / "cities"
OUT = ROOT / "data" / "country-names.json"
STATES = ROOT / "data" / "us-states.json"

# US states the same way (Hidde, 2026-12-08, "Ja, bouw het": Californië,
# Kalifornien). Where Wikipedia files a state under another title.
STATE_TITLES = {
    "Georgia": "Georgia (U.S. state)",
    "Washington": "Washington (state)",
    "New York": "New York (state)",
    "District of Columbia": "Washington, D.C.",
}
STATE_EVERYDAY = {
    "District of Columbia": ["Washington DC", "DC"],
}

# Where the English Wikipedia files a country under another title.
TITLES = {
    "Georgia": "Georgia (country)",
    "Curaçao": "Curaçao",
}

# A country's own language(s), kept in their own script: a Greek types Ελλάδα.
# Languages already in SITE_LANGS need no entry.
LOCAL = {
    "Bulgaria": ["bg"], "China": ["zh"], "Cyprus": ["el", "tr"], "Georgia": ["ka"],
    "Greece": ["el"], "India": ["hi"], "Nepal": ["ne"], "Serbia": ["sr"],
    "South Korea": ["ko"], "Sri Lanka": ["si", "ta"], "Taiwan": ["zh"],
    "Thailand": ["th"], "Ukraine": ["uk"], "Egypt": ["ar"], "Algeria": ["ar"],
    "Morocco": ["ar"], "Eritrea": ["ti"], "Montenegro": ["sr"], "Malta": ["mt"],
    "Iceland": ["is"], "Ireland": ["ga"], "Switzerland": ["rm"],
}
MAX_NAMES = 15

# What people type that no Wikipedia title says: the short and everyday names.
# Added after the generated ones, never capped away.
EVERYDAY = {
    "United States": ["USA", "US", "VS", "Amerika", "America", "EEUU", "EUA", "米国"],
    "United Kingdom": ["UK", "Great Britain", "Britain", "England", "Scotland", "Wales",
                       "Engeland", "Schotland", "Groot-Brittannië", "Großbritannien", "England",
                       "Schottland", "Angleterre", "Écosse", "Grande-Bretagne", "Inglaterra",
                       "Escocia", "Escócia", "Gran Bretaña", "Inghilterra", "Scozia",
                       "Gran Bretagna", "Grã-Bretanha", "英国", "イングランド", "スコットランド"],
    "Netherlands": ["Holland", "Holanda", "Olanda", "Hollande"],
    "Czech Republic": ["Czechia", "Tsjechië", "Tschechien", "Tchéquie", "Chequia", "Cechia", "Chéquia", "チェコ"],
    "Turkey": ["Türkiye", "Turkije", "Türkei", "Turquie", "Turquía", "Turchia", "Turquia", "トルコ"],
}


def pick(english, links, local):
    keep_script = set(SITE_LANGS) | set(local)
    order = SITE_LANGS + local + [l for l in LANG_PRIORITY if l not in SITE_LANGS]
    best = {}
    for lang, title in links.items():
        name = strip_qualifier(title)
        if not name or (lang not in keep_script and not is_latin(name)):
            continue
        f = fold(name)
        if not f or f == fold(english):
            continue
        rank = order.index(lang) if lang in order else len(order)
        if f not in best or rank < best[f][0]:
            best[f] = (rank, name)
    return [n for _, n in sorted(best.values(), key=lambda x: (x[0], x[1]))][:MAX_NAMES]


def main():
    countries = set()
    for f in CITIES.glob("*.json"):
        c = json.loads(f.read_text(encoding="utf-8")).get("country")
        if c:
            countries.add(c)
    if "--if-new" in sys.argv and OUT.exists():
        have = json.loads(OUT.read_text(encoding="utf-8")).get("names", {})
        doc_states = set(json.loads(OUT.read_text(encoding="utf-8")).get("states", {}))
        want_states = set(json.loads(STATES.read_text(encoding="utf-8")).get("places", {}).values())
        if countries <= set(have) and want_states <= doc_states:
            print("Every mapped country already has its names.")
            return 0
    titles = {c: TITLES.get(c, c) for c in sorted(countries)}
    links = langlinks_for(sorted(set(titles.values())))
    names, missing = {}, []
    for c, t in titles.items():
        got = pick(c, links.get(t, {}), LOCAL.get(c, []))
        for n in EVERYDAY.get(c, []):
            if fold(n) not in {fold(x) for x in got} and fold(n) != fold(c):
                got.append(n)
        if got:
            names[c] = got
        else:
            missing.append(c)
    states = sorted(set(json.loads(STATES.read_text(encoding="utf-8")).get("places", {}).values()))
    st_titles = {st: STATE_TITLES.get(st, st) for st in states}
    st_links = langlinks_for(sorted(set(st_titles.values())))
    state_names = {}
    for st, t in st_titles.items():
        got = pick(st, st_links.get(t, {}), [])
        for n in STATE_EVERYDAY.get(st, []):
            if fold(n) not in {fold(x) for x in got} and fold(n) != fold(st):
                got.append(n)
        if got:
            state_names[st] = got
    doc = {
        "_note": ("Generated by scripts/country_names.py from the English Wikipedia's "
                  "langlinks: every country we map, and every US state we have a place "
                  "in, by the names people type for it, the site's seven languages and the app's Korean first "
                  "in their own script, then the country's own language. FOR SEARCH ONLY."),
        "names": names,
        "states": state_names,
    }
    OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("%d of %d countries carry other names; %d of %d US states."
          % (len(names), len(countries), len(state_names), len(states)))
    if missing:
        print("No other names found for: " + ", ".join(missing))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
