// THE PLACE HEAD'S TITLE AND CRUMBS, WRITTEN ONCE (Hidde, 2026-11-29: "ik heb
// meerdere keren gezegd dat ik dit qua design niet mooi vind de titel etc moet
// zo worden als de stadspagina", and "dit is de hele reden dat ik naar 1
// kaartscript wil"). The head was written in three places: PlaceHead.astro on
// the server, /explore's _headFor (map.ts) and the one map's _viewHead
// (city-view-js.ts) in the browser. The two browser writers set the title as
// plain text, so the map's head lost what makes the city's: the line above,
// the lead in regular weight and the place in bold green.
//
// So the title and the crumbs are one function each, as the tree card is
// (tree-card.ts): placeTitleHtml() renders PlaceHead.astro's title on the
// server, and placeHeadJs() ships the same functions, as their own source,
// to every map script that retitles the head. qa check_one_place_head()
// refuses the title written anywhere else.
//
// The map's own head (/explore, and a place's panel once you move the map
// yourself) is a place head too: "The ancient tree <em>map</em>" (Hidde chose
// it, 2026-11-29), the world's tree count above it, as a city has its country.
import { ui } from "./i18n";
import { viewListData } from "./view-list-data";
import { chrome } from "./ui-strings";

/** The title's inner markup: `lead` holds "{c}" where `name` goes, in bold
 * green (<em>); the words around it are the regular lead. With no name the
 * lead is the whole title. Plain ES5, so it ships to the browser as written. */
export function placeTitleHtml(lead: string, name: string): string {
  function esc(s: string) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  if (!name) { return esc(lead); }
  var i = lead.indexOf("{c}");
  var before = i < 0 ? lead : lead.slice(0, i);
  var after = i < 0 ? "" : lead.slice(i + 3);
  return (before ? '<span class="h1-lead">' + esc(before) + "</span>" : "") +
    "<em>" + esc(name) + "</em>" +
    (after ? '<span class="h1-lead">' + esc(after) + "</span>" : "");
}

/** The crumbs' inner markup: [name, path or null], " › " between, the last
 * one plain. Breadcrumbs.astro renders through it too. */
export function placeCrumbsHtml(items: [string, string | null][]): string {
  function esc(s: string) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  var out = "";
  for (var i = 0; i < items.length; i++) {
    if (i > 0) { out += " › "; }
    var it = items[i];
    out += it[1] ? '<a href="' + esc(it[1]) + '">' + esc(it[0]) + "</a>" : "<span>" + esc(it[0]) + "</span>";
  }
  return out;
}

function plain(fn: Function, name: string): string {
  // Astro compiles this file with esbuild: TypeScript's annotations are gone
  // from fn.toString(), but a helper of esbuild's (__name) or modern syntax
  // would not run in every browser the site serves.
  const src = fn.toString();
  if (/__\w+\(|\?\?|\?\.|=>|\blet\b|\bconst\b/.test(src)) {
    throw new Error(name + " no longer ships as plain ES5 text: " + src.slice(0, 120));
  }
  return src;
}

/** atPlaceTitle(lead, name) and atPlaceCrumbs(items) in the browser: the
 * same functions as the server's, as text. */
export function placeHeadJs(): string {
  return `
var atPlaceTitle = ${plain(placeTitleHtml, "placeTitleHtml")};
var atPlaceCrumbs = ${plain(placeCrumbsHtml, "placeCrumbsHtml")};
`;
}

const LOCALE: Record<string, string> = { en: "en-US", es: "es-ES", it: "it-IT", nl: "nl-NL", de: "de-DE", pt: "pt-PT", fr: "fr-FR", ja: "ja-JP" };

/** The map's own head in a language: its title's lead and bold word, and the
 * line above it (the trees the map draws, counted at build, never typed: the
 * pins, not only the trees with a page, so the number matches what you see). */
export async function worldHead(lang: string): Promise<{ lead: string; word: string; eyebrow: string }> {
  const U = ui(lang);
  const n = (await viewListData(lang)).features.length;
  const eyebrow = U.homeTreesCount(n).replace(String(n), n.toLocaleString(LOCALE[lang] ?? "en-US"));
  return { lead: U.exploreHeadLead, word: U.exploreHeadWord, eyebrow };
}

/** What the one map needs to turn a place's panel into the map's own (city-
 * view-js.ts): the address it takes, and the map's head and words, in the
 * page's language. One builder, so the city, translated city, country and
 * state pages cannot each carry a different head again. */
export async function oneMapView(lang: string): Promise<{ explorePath: string; words: {
  title: string; note: string; map: string; docTitle: string; lead: string; word: string; eyebrow: string } }> {
  const U = ui(lang);
  const W = await worldHead(lang);
  return {
    explorePath: lang === "en" ? "/explore" : `/${lang}/explore`,
    words: { title: U.exploreHeading, note: U.exploreNote, map: chrome(lang).map, docTitle: U.exploreTitle,
             lead: W.lead, word: W.word, eyebrow: W.eyebrow },
  };
}
