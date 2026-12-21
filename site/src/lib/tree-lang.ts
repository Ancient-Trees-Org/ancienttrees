// A TREE'S NAMES IN THE PAGE'S LANGUAGE (Hidde, 2026-12-21: "Ja, vertaal de
// kaartjes"). The translated map and homepage drew every card with the English
// title and species ("The Fern-leaved Beech, Large-leaved Lime" on /de/explore)
// while we held both in seven languages for the apps. One place for the names,
// so a card, a pin and a list row cannot differ.
//
// DISPLAY ONLY, as in the app (SpeciesSearch.swift SpeciesShown): keys, groups,
// slugs and saved values stay the English ones (hard rule 9).
import fs from "node:fs";
import path from "node:path";
import { DATA } from "./data-dir";
import { cityTranslation, languagesForCity, translatedCities, type CityTranslation } from "./i18n";
import { speciesNameRows } from "./species-names";
import { treeTitles } from "./tree-titles";

const overlays = new Map<string, CityTranslation | null>();
/** The translated city page's own text, only where that page is built. */
function overlay(lang: string, slug: string): CityTranslation | null {
  const k = `${lang}/${slug}`;
  if (!overlays.has(k)) overlays.set(k, languagesForCity(slug).includes(lang) ? cityTranslation(lang, slug) : null);
  return overlays.get(k)!;
}

/** The tree's title: the one its translated page carries, else ours from
 * data/tree-titles.json, else the English. */
export function treeNameIn(tree: { id: string; name: string }, slug: string, lang: string): string {
  if (lang === "en") return tree.name;
  return overlay(lang, slug)?.trees?.[tree.id]?.name || treeTitles(tree.id, tree.name)?.[lang] || tree.name;
}

/** A tree's page, without the leading slash: the translated one where it exists. */
export function treePathIn(slug: string, treeSlug: string, lang: string): string {
  return (lang !== "en" && overlay(lang, slug) ? `${lang}/` : "") + `${slug}/${treeSlug}`;
}

const speciesMaps = new Map<string, Map<string, string>>();
function speciesMap(lang: string): Map<string, string> {
  const had = speciesMaps.get(lang);
  if (had) return had;
  const out = new Map<string, string>();
  // Last resort first: the Latin, right in every language (iNaturalist prints
  // it where a species has no common name in yours). A genus is "Quercus".
  // A few species are on file twice, once under their Latin (Parrotia persica),
  // and only that row may hold the name in this language.
  const filedUnderLatin = new Map(speciesNameRows().filter((r) => r.s?.[lang]).map((r) => [r.c, r.s![lang]]));
  for (const genus of [true, false]) {
    for (const r of speciesNameRows()) {
      if (Boolean(r.g) !== genus || !r.l) continue;
      const latin = r.l.replace(/\s+spp?\.$/, "");
      out.set(r.c, filedUnderLatin.get(latin) ?? latin);
    }
  }
  // Then what our own translated pages call it, the most used where they differ.
  const said = new Map<string, Map<string, number>>();
  for (const slug of translatedCities(lang)) {
    let city: { trees?: { id: string; species?: string }[] };
    try { city = JSON.parse(fs.readFileSync(path.join(DATA, "cities", `${slug}.json`), "utf-8")); } catch { continue; }
    for (const t of city.trees ?? []) {
      const common = (t.species ?? "").split(" (")[0];
      const own = (overlay(lang, slug)?.trees?.[t.id]?.species ?? "").replace(/\s*[(（].*$/, "").trim();
      if (!common || !own) continue;
      const m = said.get(common) ?? new Map<string, number>();
      m.set(own, (m.get(own) ?? 0) + 1);
      said.set(common, m);
    }
  }
  for (const [common, m] of said) out.set(common, [...m].sort((a, b) => b[1] - a[1])[0][0]);
  // The name the apps print wins (data/species-names.json `shown`).
  for (const genus of [true, false]) {
    for (const r of speciesNameRows()) if (Boolean(r.g) === genus && r.s?.[lang]) out.set(r.c, r.s[lang]);
  }
  speciesMaps.set(lang, out);
  return out;
}

/** "Pedunculate Oak" in, "Stieleiche" out. */
export function speciesIn(common: string, lang: string): string {
  return lang === "en" ? common : speciesMap(lang).get(common) ?? common;
}

/** "Pedunculate Oak (Quercus robur)" in, "Stieleiche (Quercus robur)" out. */
export function speciesFullIn(species: string, lang: string): string {
  const i = species.indexOf(" (");
  return i < 0 ? speciesIn(species, lang) : speciesIn(species.slice(0, i), lang) + species.slice(i);
}
