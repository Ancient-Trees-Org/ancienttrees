// The shared index behind the one search interaction (search-form.ts), on
// home and /explore. Ported from the search_index block in main(),
// build_site.py:5872-5894.
//
// City tree counts and the "t" rows use renderableTrees since 2026-11-05: an
// unfiltered row pointed at a URL that may not exist, and under APP FIRST
// that was 230 of them.
import { getCollection } from "astro:content";
import { cityIsRenderable, renderableTrees, cityIsOnMap, mapTrees, treeHasPage, slugify } from "../lib/trees";
import { groupTreesBySpecies, SPECIES_MIN_TREES } from "../lib/species";
import { byCityListOrderEntry } from "../lib/city-order";
import { citySearchNames } from "../lib/city-aliases";
import { countrySearchNames, stateSearchNames } from "../lib/country-names";
import { publishedStatePages, usStateOf } from "../lib/us-states";
import { speciesSearchNames } from "../lib/species-names";
import { placeHasPage } from "../lib/place-page";
import { cityPopularity } from "../lib/popularity";
import { sciNameHtml } from "../lib/latin";

export async function GET() {
  const allCities = byCityListOrderEntry((await getCollection("cities")).filter(cityIsOnMap));
  const webCities = allCities.filter(cityIsRenderable);
  const countryIntros = await getCollection("countries");
  const stateIntros = await getCollection("states");
  const stateOf = usStateOf();
  const speciesIntros = await getCollection("species");

  const byCountryCount = new Map<string, number>();
  for (const c of allCities) byCountryCount.set(c.data.country, (byCountryCount.get(c.data.country) ?? 0) + 1);
  const countryPages = new Map<string, string>();
  for (const intro of countryIntros) {
    if ((byCountryCount.get(intro.data.country) ?? 0) >= 3) countryPages.set(intro.data.country, intro.data.slug);
  }

  // A city's name in other languages, so the search finds Den Haag as well as
  // The Hague. Shipped on the row rather than as a second lookup table because
  // the widget already walks these rows once per keystroke.
  const searchNames = citySearchNames();

  const popularity = cityPopularity();
  // `v` is how visited the page is (see lib/popularity.ts), for the empty
  // search box's "Start here"; absent on a page with no search traffic.
  // `st` is a US place's state, so "California" or "Kalifornien" finds its
  // places too (Hidde, 2026-12-08), the way a country finds its cities.
  const c: { city: string; country: string; n: number; u: string; a?: string[]; v?: number; st?: string; p?: [number, number]; o?: [number, number] }[] = [];
  // `o` is where the one tree stands of a place that has no page of its own
  // (lib/place-page.ts): its row opens the map there, because /<place> only
  // redirects to the tree (Hidde, 2026-12-20, searching Etoy).
  // `p` is where it lies, to know our Boston from the other ones when the
  // search's list of every place names one (search_places, 2026-12-17).
  // `i` is the tree's own id, carried since 2026-08-30 so anything holding an
  // id can resolve it to a name and a url without a second request.
  //
  // /account needs it. The app writes a save to Supabase as user_id plus
  // tree_id and nothing else, and the saved list read `name` and `url` off that
  // row, so every tree saved in the app rendered as a card called "null"
  // linking to /null (Hidde, 2026-08-30: "ik zie allemaal rare dingen staan").
  // Sending the id is the fix that also repairs the rows already written,
  // because the name of a tree is an ANSWER the website already knows and not
  // something a second surface should be storing its own copy of.
  const t: { n: string; c: string; u: string; i: string }[] = [];
  for (const entry of allCities) {
    const d = entry.data;
    const alt = searchNames[entry.id];
    const v = popularity.get(entry.id);
    // Only trees with a web page (renderableTrees): an app-only tree (APP
    // FIRST, lib/app-first.ts) in this index is a search result that opens a
    // page that does not exist, and qa's app-first check fails the deploy on
    // it (2026-11-05, every deploy that afternoon).
    const shown = mapTrees(entry);
    const at = shown.map((x) => x.location).find((l) => l.latitude != null && l.longitude != null);
    c.push({ city: d.city, country: d.country, n: shown.length, u: entry.id,
             ...(alt && alt.length ? { a: alt } : {}), ...(v ? { v } : {}),
             ...(d.country === "United States" && stateOf[entry.id] ? { st: stateOf[entry.id] } : {}),
             ...(at ? { p: [Math.round((at.latitude as number) * 100) / 100, Math.round((at.longitude as number) * 100) / 100] as [number, number] } : {}),
             ...(at && !placeHasPage(entry.id, shown.length) ? { o: [at.latitude as number, at.longitude as number] as [number, number] } : {}) });
    for (const tree of shown) {
      t.push({ n: tree.name, c: d.city, u: treeHasPage(tree) ? `${entry.id}/${slugify(tree.name)}` : `explore#tree=${encodeURIComponent(tree.id)}`, i: tree.id });
    }
  }

  const k: { country: string; cities: number; n: number; u: string }[] = [];
  for (const [country, cslug] of [...countryPages.entries()].sort((a, b) => a[0].localeCompare(b[0]))) {
    const cities = allCities.filter((e) => e.data.country === country);
    const nTrees = cities.reduce((s, e) => s + mapTrees(e).length, 0);
    k.push({ country, cities: cities.length, n: nTrees,
      // A country without a page opens on the map (404.astro does the same).
      u: webCities.filter((e) => e.data.country === country).length >= 3 ? cslug : `explore#country=${encodeURIComponent(country)}` });
  }

  const introBySlug = new Map(speciesIntros.map((i) => [i.data.common_name, i]));
  const groups = groupTreesBySpecies(webCities);
  const qualifying = [...groups.entries()].filter(
    ([common, members]) => members.length >= SPECIES_MIN_TREES && introBySlug.has(common),
  );
  qualifying.sort((a, b) => b[1].length - a[1].length);
  // `l` is the scientific name (2026-10-03, a reader's request: "also service
  // Latin names"). Somebody who knows a tree as Quercus robur should find the
  // Pedunculate Oak page by typing either, which is what iNaturalist's
  // autocomplete does. The name is an ANSWER the intro already holds, so it
  // travels on the row and the widget never parses a parenthetical.
  // `a` is every other name the species goes by (2026-10-31, Hidde: "when
  // adding a tree I often dont know the english name"): Zomereik, Stieleiche,
  // Farnia, イギリスナラ. The same block as a city's `a`, from the same file
  // the app reads (lib/species-names.ts), search only.
  const otherNames = speciesSearchNames();
  const s = qualifying.map(([common, members]) => ({
    n: common,
    ...(otherNames.get(common)?.length ? { a: otherNames.get(common) } : {}),
    l: introBySlug.get(common)!.data.scientific_name,
    // The same name as HTML, italic but for the hybrid sign, the rank words
    // and a cultivar in quotes (latin.ts), so the widget prints it as given.
    lh: sciNameHtml(introBySlug.get(common)!.data.scientific_name),
    count: members.length,
    u: `species/${introBySlug.get(common)!.data.slug}`,
  }));

  // `kn` is every mapped country's name in other languages (Suisse,
  // Zwitserland, スイス), one table rather than a copy on every city row:
  // it answers for the country's row and for its cities.
  const allNames = countrySearchNames();
  const kn: Record<string, string[]> = {};
  for (const country of new Set(allCities.map((e) => e.data.country))) {
    if (allNames[country]?.length) kn[country] = allNames[country];
  }

  // `r` is a US state with its own page, a place row of its own that opens
  // that page; `sn` every state's names in other languages, for its row and
  // for its places (Hidde, 2026-12-08, "Ja, bouw het").
  const statePages = publishedStatePages(webCities, stateIntros, (e) => renderableTrees(e).length);
  const r: { state: string; places: number; n: number; u: string }[] = [];
  for (const [state, slug] of [...statePages.entries()].sort((a, b) => a[0].localeCompare(b[0]))) {
    const places = allCities.filter((e) => e.data.country === "United States" && stateOf[e.id] === state);
    r.push({ state, places: places.length, n: places.reduce((x, e) => x + renderableTrees(e).length, 0),
             u: `united-states/${slug}` });
  }
  const allStateNames = stateSearchNames();
  const sn: Record<string, string[]> = {};
  for (const state of new Set(c.map((row) => row.st).filter(Boolean) as string[])) {
    if (allStateNames[state]?.length) sn[state] = allStateNames[state];
  }

  return new Response(JSON.stringify({ c, k, kn, r, sn, s, t }), { headers: { "Content-Type": "application/json" } });
}
