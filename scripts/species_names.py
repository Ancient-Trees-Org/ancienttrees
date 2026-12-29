"""The species dictionary: every kind of tree we know, by every name a reader
might type for it.

Hidde, 2026-10-31: "when adding a tree I often dont know the english name -
some people might even prefer latin names can we make the specie database
smarter and easier to search through on every occasion in the app possible".

The search answered to our English name and the Latin since 2026-10-03, and
only for the species we already map. Somebody standing at a hornbeam who
thinks "haagbeuk" found nothing and typed a name of their own, which splits a
species the way hard rule 9 forbids. This file is the answer as DATA, so web
and app read the same names (CLAUDE.md: a decision travels as data in the
feed, never as a rule implemented twice).

Where the names come from, in order of trust:
  1. our own translations (data/i18n/<lang>/*.json), which a translate pass
     wrote and which the site already publishes;
  2. Wikidata (CC0): the label and the "taxon common name" (P1843) in each of
     our seven languages plus English synonyms;
  3. the English Wikipedia's langlinks for the taxon's article, only for a
     language the first two left empty (Hidde, 2026-12-08: "Dingen moeten
     gewoon in meerdere talen beschikbaar zijn"; 105 of our searchable
     species had no Italian name). The article's title in that language is
     the name its readers look it up by: Vijg, Holländische Ulme.

What is in it:
  - every species we map, keyed by our canonical common name;
  - species we have met in data/leads/ and not mapped yet (`mapped: false`),
    so the chooser can offer "Hornbeam" instead of a name typed by hand;
  - genera, so "eik" offers "Oak (Quercus sp.)", the publish-and-ask answer.

The common name we print never changes here: it stays the one in the city
file (hard rule 9). Everything else is only something to search by.

Usage:
  python3 scripts/species_names.py            # build, asking Wikidata only for what is new
  python3 scripts/species_names.py --refresh  # ask Wikidata again for everything
  python3 scripts/species_names.py --status   # coverage per language
"""
import glob
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "species-names.json"
# Names written by hand, for a language that has no data/i18n/<lang>/.
HAND = ROOT / "data" / "species-names-hand.json"
# Wikidata's raw answer per taxon, so a rebuild asks only for what is new.
CACHE = ROOT / "data" / "research" / "wikidata-species-names.json"
# Wikipedia's langlinks per taxon title, kept for the same reason.
WP_CACHE = ROOT / "data" / "research" / "wikipedia-species-langlinks.json"
# Korean is an app language only (Hidde, 2026-12-24: "voor de app"); the website has no /ko.
LANGS = ["nl", "de", "es", "it", "fr", "pt", "ja", "ko"]
WIKIDATA = "https://query.wikidata.org/sparql"
UA = "AncientTreesSpeciesNames/1.0 (https://ancienttrees.app)"

PAREN = re.compile(r"^(.*?)\s*\((.+)\)\s*$")


def fold(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").strip()


def split_species(value):
    """'Pedunculate Oak (Quercus robur)' -> ('Pedunculate Oak', 'Quercus robur')."""
    m = PAREN.match(value or "")
    if not m:
        return None, None
    return m.group(1).strip(), m.group(2).strip()


def binomial(latin):
    """The name Wikidata files the taxon under: genus plus epithet, the hybrid
    sign kept, cultivars and ranks below species dropped. None for 'sp.'."""
    words = latin.replace("×", "x").split()
    if len(words) < 2:
        return None
    if words[1].lower() in ("sp.", "sp", "spp.", "spp"):
        return None
    if words[1].lower() == "x" and len(words) >= 3:
        return "%s × %s" % (words[0], words[2])
    if words[1].startswith(("'", "‘", '"')):
        return None
    return "%s %s" % (words[0], words[1])


def walk_species(node, found):
    if isinstance(node, dict):
        v = node.get("species")
        if isinstance(v, str):
            found.append(v)
        for x in node.values():
            walk_species(x, found)
    elif isinstance(node, list):
        for x in node:
            walk_species(x, found)


def gather():
    """Our own names: mapped species from the city files, the rest from leads,
    local names from the translation overlays."""
    mapped = {}  # common -> {latin: count}
    for f in sorted(glob.glob(str(ROOT / "data" / "cities" / "*.json"))):
        for t in json.load(open(f, encoding="utf-8")).get("trees", []):
            common, latin = split_species(t.get("species", ""))
            if common and latin:
                mapped.setdefault(common, {}).setdefault(latin, 0)
                mapped[common][latin] += 1

    mapped_bin = set()
    for latins in mapped.values():
        for latin in latins:
            b = binomial(latin)
            if b:
                mapped_bin.add(fold(b))

    leads = {}  # binomial -> common (our own style, from the lead)
    for f in sorted(glob.glob(str(ROOT / "data" / "leads" / "*.json"))):
        try:
            data = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        found = []
        walk_species(data, found)
        for v in found:
            common, latin = split_species(v)
            b = binomial(latin) if latin else None
            if not b or not common or fold(b) in mapped_bin:
                continue
            if not re.match(r"^[A-Z][a-z]+ (× )?[a-z-]+$", b):
                continue  # free text that only looks like a name
            leads.setdefault(b, common)

    local = {}  # latin binomial (folded) -> lang -> set of names
    exact = {}  # the full Latin as written (folded) -> lang -> {name: count}
    for lang in LANGS:
        for f in glob.glob(str(ROOT / "data" / "i18n" / lang / "*.json")):
            try:
                data = json.load(open(f, encoding="utf-8"))
            except Exception:
                continue
            found = []
            walk_species(data, found)
            for v in found:
                name, latin = split_species(v)
                b = binomial(latin) if latin else None
                if name and b:
                    local.setdefault(fold(b), {}).setdefault(lang, set()).add(name)
                if name and latin:
                    c = exact.setdefault(fold(latin), {}).setdefault(lang, {})
                    c[name] = c.get(name, 0) + 1
    # By hand: the everyday names of a language without translated pages, and corrections. They win.
    for lang, names in json.load(open(HAND, encoding="utf-8")).get("names", {}).items():
        for latin, name in names.items():
            sp = latin.endswith(" sp.")
            b = latin[:-4] if sp else binomial(latin)
            if b and (sp or fold(b) == fold(latin)):  # a cultivar's name is not the species'
                local.setdefault(fold(b), {}).setdefault(lang, set()).add(name)
            exact.setdefault(fold(latin), {}).setdefault(lang, {})[name] = 10 ** 6
    return mapped, leads, local, exact


def shown_names(common, latin, exact, wp, genus=False):
    """The one name a phone in another language prints for this species, per
    language (Hidde, 2026-12-14, a Dutch Play review: the search found
    "zomereik" and then printed "Pedunculate Oak"). One per species and
    language, so hard rule 9 holds in every language. In order of trust: the
    name our own translations give this exact Latin most often (a cultivar
    keeps its own: Treurbeuk, never Beuk), then the title of the taxon's
    Wikipedia article in that language, for a plain species or a genus only.
    No name means the phone prints our English one."""
    words = latin.split()
    if len(words) == 2 and words[1].lower() in ("sp.", "sp", "spp.", "spp"):
        genus, latin = True, words[0]  # "Oak (Quercus sp.)" is the genus answer
    key = fold(latin + " sp.") if genus else fold(latin)
    b = latin if genus else binomial(latin)
    plain = genus or (b is not None and fold(b) == fold(latin))
    out = {}
    for lang in LANGS:
        counts = (exact.get(key) or {}).get(lang) or {}
        name = None
        if counts:
            name = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
        elif plain and wp:
            w = (wp.get(b) or {}).get(lang)
            if w and keep(w.strip(), "", b):
                name = w.strip()
        if name and fold(name) != fold(common):
            out[lang] = name[:1].upper() + name[1:]
    return out


def sparql(names):
    """Labels and common names in our languages for a batch of taxon names."""
    values = " ".join(json.dumps(n) for n in names)
    langs = ", ".join('"%s"' % l for l in ["en"] + LANGS)
    q = """
SELECT ?name ?lang ?label WHERE {
  VALUES ?name { %s }
  ?item wdt:P225 ?name .
  { ?item rdfs:label ?label . }
  UNION { ?item wdt:P1843 ?label . }
  UNION { ?item skos:altLabel ?label . }
  BIND(LANG(?label) AS ?lang)
  FILTER(?lang IN (%s))
}""" % (values, langs)
    url = WIKIDATA + "?" + urllib.parse.urlencode({"query": q, "format": "json"})
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/sparql-results+json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        rows = json.load(r)["results"]["bindings"]
    out = {}
    for row in rows:
        out.setdefault(row["name"]["value"], {}).setdefault(row["lang"]["value"], set()).add(row["label"]["value"])
    return out


def ask_wikidata(names, cache):
    todo = [n for n in names if n not in cache]
    for i in range(0, len(todo), 60):
        batch = todo[i:i + 60]
        try:
            got = sparql(batch)
        except Exception as e:
            print("wikidata: batch %d failed (%s); kept what we had" % (i // 60, e))
            continue
        for n in batch:
            cache[n] = {l: sorted(v) for l, v in got.get(n, {}).items()}
        print("wikidata: %d of %d" % (min(i + 60, len(todo)), len(todo)))
        time.sleep(1.5)
    return cache


def ask_wikipedia(names, cache):
    """Langlinks in our languages for every taxon title not asked before."""
    sys.path.insert(0, str(ROOT / "scripts"))
    from city_names import langlinks_for, strip_qualifier
    todo = [n for n in names if n not in cache]
    if todo:
        try:
            got = langlinks_for(todo)
        except Exception as e:
            print("wikipedia: failed (%s); kept what we had" % e)
            return cache
        for n in todo:
            links = got.get(n, {})
            cache[n] = {l: strip_qualifier(links[l]) for l in LANGS if links.get(l)}
        print("wikipedia: %d titles asked" % len(todo))
    return cache


def keep(name, common, latin):
    """A name worth searching by: not the one we print, not the Latin itself,
    and not a Wikidata label that is only the Latin again."""
    f = fold(name)
    if not f or f in (fold(common), fold(latin)):
        return False
    words = latin.split()
    if f.startswith(fold(words[0]) + " "):
        return False  # another Latin spelling of the same taxon
    if len(words) > 1 and words[-1].lower() in f.split():
        return False  # "Gingko biloba": the epithet under another genus spelling
    return len(name) <= 60


def entry(common, latin, wd, local, mapped, genus=False, wp=None):
    names = {}
    # "Oak (Quercus sp.)" is a genus answer and searches by the genus names.
    b = latin if genus else (binomial(latin) or latin.split()[0])
    for lang in ["en"] + LANGS:
        pool = []
        pool += sorted(local.get(fold(b), {}).get(lang, set()))
        pool += (wd.get(b) or {}).get(lang, [])
        if wp and lang != "en" and not any(keep(n.strip(), common, b) for n in pool):
            w = (wp.get(b) or {}).get(lang)
            if w:
                pool.append(w)
        seen, kept = set(), []
        for n in pool:
            # Lower-case labels on Wikidata ("zomereik") read wrong under a
            # title-case common name; the search folds case anyway.
            n = n.strip()
            if keep(n, common, b) and fold(n) not in seen:
                seen.add(fold(n))
                kept.append(n)
        if kept:
            names[lang] = kept[:4]
    e = {"common": common, "latin": latin}
    if genus:
        e["genus"] = True
    elif not mapped:
        e["mapped"] = False
    if names:
        e["names"] = names
    return e


def build(refresh=False):
    mapped, leads, local, exact = gather()
    previous = {}
    if CACHE.exists() and not refresh:
        previous = json.load(open(CACHE, encoding="utf-8"))

    genus_common = {}
    gfile = ROOT / "data" / "genus-names.json"
    if gfile.exists():
        for g, info in json.load(open(gfile, encoding="utf-8")).get("genera", {}).items():
            if info.get("common"):
                genus_common[g] = info["common"]

    mapped_latin = {}
    for common, latins in mapped.items():
        mapped_latin[common] = max(latins.items(), key=lambda kv: kv[1])[0]

    wanted = set()
    for latin in mapped_latin.values():
        if binomial(latin):
            wanted.add(binomial(latin))
    wanted |= set(leads)
    genera = set(genus_common)
    for latin in list(mapped_latin.values()) + list(leads):
        genera.add(latin.split()[0])
    wanted |= genera

    cache = ask_wikidata(sorted(wanted), dict(previous))
    wp_prev = {}
    if WP_CACHE.exists() and not refresh:
        wp_prev = json.load(open(WP_CACHE, encoding="utf-8"))
    wp = ask_wikipedia(sorted(wanted), dict(wp_prev))

    species = []
    for common in sorted(mapped_latin):
        species.append(entry(common, mapped_latin[common], cache, local, True, wp=wp))
    by_common = {e["common"]: e for e in species}
    for b in sorted(leads):
        e = entry(leads[b], b, cache, local, False, wp=wp)
        twin = by_common.get(e["common"])
        if twin:
            # A synonym of a species we map (Platanus x hispanica is our
            # London Plane): its names belong to that row, not to a second one.
            for lang, ns in e.get("names", {}).items():
                have = twin.setdefault("names", {}).setdefault(lang, [])
                for n in ns:
                    if len(have) < 4 and fold(n) not in {fold(h) for h in have}:
                        have.append(n)
            continue
        species.append(e)
        by_common[e["common"]] = e

    gen = []
    for g in sorted(genera):
        common = genus_common.get(g)
        if not common:
            en = (cache.get(g) or {}).get("en", [])
            common = next((n for n in en if keep(n, "", g)), None)
            if not common:
                continue
            common = common[:1].upper() + common[1:]
        gen.append(entry(common, g, cache, local, True, genus=True, wp=wp))

    for e in species + gen:
        shown = shown_names(e["common"], e["latin"], exact, wp, genus=e.get("genus", False))
        if shown:
            e["shown"] = shown

    out = {
        "_note": ("Every name a reader might type for a kind of tree. Written by "
                  "scripts/species_names.py; read by site/src/pages/api/species.json.ts "
                  "(the app's feed) and search-index.json.ts (the website). The common "
                  "name we print stays the city file's; `shown` is the one name a phone in "
                  "that language prints instead, and the rest only answers a search."),
        "_licence": "Names from our own translations, Wikidata (CC0) and the titles of Wikipedia articles.",
        "species": species,
        "genera": gen,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    WP_CACHE.write_text(json.dumps({k: wp[k] for k in sorted(wp)}, ensure_ascii=False, indent=1) + "\n",
                        encoding="utf-8")
    CACHE.write_text(json.dumps({k: cache[k] for k in sorted(cache)}, ensure_ascii=False, indent=1) + "\n",
                     encoding="utf-8")
    status(out)


def status(out=None):
    out = out or json.load(open(OUT, encoding="utf-8"))
    sp = out["species"]
    m = [e for e in sp if e.get("mapped", True)]
    print("species: %d mapped, %d not mapped yet; genera: %d" % (len(m), len(sp) - len(m), len(out["genera"])))
    for lang in ["en"] + LANGS:
        n = sum(1 for e in m if lang in e.get("names", {}))
        print("  %s: %d of %d mapped species have a name to search by" % (lang, n, len(m)))


if __name__ == "__main__":
    if "--status" in sys.argv:
        status()
    else:
        build(refresh="--refresh" in sys.argv)
