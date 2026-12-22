// Everything a tree card needs, keyed by tree id.
//
// Convention: our own TreeCard.astro. This is not a second way of showing a
// tree, it is the same card fed by a lookup instead of by a build-time prop.
//
// WHY IT EXISTS (Hidde, 2026-09-02, on his own saved list: "ik weet zeker dat
// hier bomen tussen staan die wel een foto hebben die we nu niet tonen", and
// "we hebben volgens mij een soort van boomcomponenten gemaakt ... die ik
// helemaal niet zie terugkomen op saved trees"). He is right on both, and they
// are one bug. The saved list rendered a tree from a SNAPSHOT taken at the
// moment somebody tapped the heart: the name and url the button carried, plus
// a photo only if the card it was tapped from happened to have one. So a save
// made from the app carried nothing, a save made before 2026-08-18 carried no
// picture, and a photograph added to a tree last night never reached a card
// saved last month. The list was showing what we once knew about a tree
// instead of what we know about it now.
//
// This is CLAUDE.md's answer-versus-rule split (2026-08-25) applied to the
// website's own client-side code rather than to the app: what a tree looks
// like is an ANSWER the site already computes, so it travels; how a meta line
// is composed, which photograph wins, and whether a licence obliges a credit
// are RULES and stay here. Every field below comes from the same helper
// TreeCard.astro calls, so the two cannot disagree.
//
// Deliberately not /api/trees.json, which the app reads: that is 4.5 MB
// because it carries every story, and a page is not going to fetch a story it
// will never print. This is the same trees with the story left out.
//
// The one thing NOT precomputed is "at its best now", which depends on the
// month you are reading in rather than the month we built in. The peak months
// travel and the client compares them with today.
import { getCollection } from "astro:content";
// Since 2026-11-06 the app-only trees too (lib/app-first.ts APP_ONLY_PINS),
// with no "u": there is no page to open, and the card says so (collection-js).
import { cityIsOnMap, mapTrees, treeHasPage, treeSlugsForCity } from "./trees";
import { usablePhoto, thumbUrl, creditRequired, creditText, creditLineHtml } from "./images";
import { ui } from "./i18n";
import { ageShort } from "./age-short";
import { seasonKey } from "./phenology";
import { speciesIconKey } from "./species-icons";
import { speciesCommon } from "./species";
import type { Tree } from "./trees";

const iconKey = (tree: Tree): string => speciesIconKey(speciesCommon(tree));

import { seasonChipHtml } from "./phenology";
import { cityLabelFor } from "./view-list-data";
import { countryInLanguage } from "./countries";
import { speciesFullIn, treeNameIn, treePathIn } from "./tree-lang";

const CHIP_KEYS = ["bloom", "autumn", "fruit", "leaves", "catkins", "winter"];

/** The catalogue in one language: /api/cards.json (English) and, since
 * 2026-12-21, /api/cards/<lang>.json, which a translated page reads instead
 * (collection-js.ts). `_w` holds that language's card words. */
export async function cardsBody(lang: string): Promise<Record<string, unknown>> {
  const U = ui(lang);
  const cityLabel = cityLabelFor(lang);
  const cities = (await getCollection("cities")).filter(cityIsOnMap);
  const out: Record<string, unknown> = lang === "en" ? {} : {
    _w: { words: { save: U.cardSave, saved: U.cardSaved, noPhoto: U.noPhotoYet, seen: U.seenChip }, app: U.readInApp,
          chips: Object.fromEntries(CHIP_KEYS.map((k) => [k, seasonChipHtml(k, U)])) },
  };

  for (const city of cities) {
    const slugs = treeSlugsForCity(city);
    for (const tree of mapTrees(city)) {
      const page = treeHasPage(tree);
      const photo = usablePhoto(tree);
      const age = (lang === "en" ? ageShort(tree) : ageShort(tree, U, lang)) ?? "";
      // The same three facts in the same order as TreeCard's meta line, joined
      // here rather than in the browser so a card cannot compose it differently.
      const meta = [speciesFullIn(tree.species ?? "", lang), age, (tree.location?.neighbourhood ?? "")]
        .map((s) => String(s ?? "").trim())
        .filter(Boolean)
        .join(" · ");
      // The credit as the card prints it, links and all (images.ts
      // creditLineHtml, the one printer): the card script writes it as is.
      const creditLine = photo && creditRequired(photo.license) ? creditText(photo.attribution, photo.license) : null;
      out[tree.id] = {
        n: treeNameIn(tree, city.id, lang),
        ...(page ? { u: `/${treePathIn(city.id, slugs[tree.id], lang)}` } : { a: 1 }),
        c: cityLabel({ city: city.data.city, slug: city.id }),
        // Species and country travel as their own fields as well as inside the
        // meta line, because the profile page COUNTS them ("3 species, 1
        // country", the same two numbers the app's My trees screen shows) and
        // counting by splitting a display string on a middot is the kind of
        // rule that quietly disagrees with the app's.
        ...(tree.species ? { sp: speciesFullIn(tree.species, lang) } : {}),
        // The drawing on its map pin (lib/species-icons.ts), so the profile's
        // map draws the same pin as the city map (tree-pins-js.ts). Left out
        // for the broadleaf crown, which is what a pin falls back to.
        ...(iconKey(tree) !== "broadleaf" ? { ic: iconKey(tree) } : {}),
        k: countryInLanguage(city.data.country, lang),
        // The pin, so a profile can draw somebody's own map without a second
        // request. Two numbers per tree against the 700 KB this file already
        // is, and it is the only place the coordinates could come from: the
        // account stores a tree id and nothing else, deliberately.
        y: tree.location.latitude,
        x: tree.location.longitude,
        ...(meta ? { m: meta } : {}),
        ...(photo?.url
          ? { p: thumbUrl(photo.url, 500), p9: thumbUrl(photo.url, 800) }
          : {}),
        ...(creditLine ? { ch: creditLineHtml(U.photoCredit(creditLine), photo!) } : {}),
        // The card's own meta line is the common name and this short age
        // (TreeCard.astro); "m" stays the longer line /saved prints.
        ...(age ? { ag: age } : {}),
        // The age a profile's oldest tree is ranked by (profile-stats-js.ts), the
        // apps' own: the top of its range, else the bottom. "ag" is words.
        ...(tree.age_max ?? tree.age_min ? { yr: tree.age_max ?? tree.age_min } : {}),
        ...(tree.best_time?.months?.length ? { bt: tree.best_time.months, ...(seasonKey(tree) ? { sk: seasonKey(tree) } : {}) } : {}),
      };
    }
  }

  return out;
}
