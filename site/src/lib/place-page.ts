// WHICH PLACES HAVE A PAGE (Hidde, 2026-11-05: "ja dat mag", the third step
// of the trim after the question pages and the unread translations).
//
// A place with one tree on the website had two pages saying one thing: the
// place page (a map with one pin and one card) and the tree's own page. The
// place page has carried the robots noindex for every engine since 10-01, so
// no search engine used it, and Google still spent a crawl on it every round
// (Search Console: ~145 requests a day for a site of ~6,500 urls). So a place
// with one tree has no page: /<place> redirects to the tree (redirect-map.ts,
// hard rule 3, no url dies), and the tree page's back arrow and "bigger map"
// go to the explore map at the tree's spot, where the trees around it show
// (Hidde agreed to that exact change, 2026-11-05).
//
// One exception: a place whose page exists in another language the build
// still renders (data/translations-kept.json: Google showed it after 11-01)
// keeps its pages, since those are the pages Google chose.
//
// scripts/thin_pages.py reads PLACE_PAGE_MIN_TREES from this file as text.
//
// SINCE THE GOOGLE CUT (Hidde, 2026-12-24, "dus doe alles"): a place has a page
// when at least three of its trees carry something from a reader
// (app-first.ts readerPage). Everything else of it is on the map: /<place>
// answers 404 to a crawler and 404.astro takes a person to the place on the
// map. A page that is one or two trees says what the tree's own page says.
import fs from "node:fs";
import path from "node:path";
import { DATA } from "./data-dir";
import { readerPage } from "./app-first";

export const PLACE_PAGE_MIN_TREES = 3;

// A COUNTRY PAGE OPEN TO GOOGLE (Hidde, 2026-12-24: "Bomen en steden strenger,
// en 12 landenpagina's open met alleen bezoekersbomen"): from this many trees
// with a photograph somebody gave us, the page shows those trees and nothing
// else of ours, and scripts/thin_pages.py (which reads this number as text)
// takes it off the googlebot list.
export const COUNTRY_OPEN_MIN_PHOTOS = 20;

const readerCounts = new Map<string, number>();

/** How many of this place's trees carry something from a reader. */
export function readerTreeCount(slug: string): number {
  let n = readerCounts.get(slug);
  if (n === undefined) {
    try {
      const doc = JSON.parse(fs.readFileSync(path.join(DATA, "cities", `${slug}.json`), "utf-8"));
      n = (doc.trees ?? []).filter((t: any) => t.story && t.location?.latitude != null
        && t.location?.longitude != null && readerPage(t)).length as number;
    } catch {
      n = 0;
    }
    readerCounts.set(slug, n);
  }
  return n;
}

/** Does this place have a page? The second argument is no longer used. */
export function placeHasPage(slug: string, _webTreeCount?: number): boolean {
  return readerTreeCount(slug) >= PLACE_PAGE_MIN_TREES;
}

/** A link to a place: its page, or the place on the map. */
export function placeHref(slug: string, name: string, trees: any[]): string {
  if (placeHasPage(slug)) return `/${slug}`;
  const at = trees.filter((t) => t.location?.latitude != null && t.location?.longitude != null);
  if (!at.length) return "/explore";
  return townOnMap(name, at.reduce((s, t) => s + t.location.latitude, 0) / at.length,
    at.reduce((s, t) => s + t.location.longitude, 0) / at.length);
}

/** Where a one-tree place's tree page sends "back" and "bigger map": the
 * explore map at the tree (map.ts reads #map=zoom/lat/lng). */
export function exploreAt(lat: number, lng: number): string {
  return `/explore#map=15/${lat.toFixed(5)}/${lng.toFixed(5)}`;
}

// A PLACE WITHOUT A PAGE STILL OPENS (Hidde, 2026-12-21, on Bouillante,
// Guadeloupe: "waarom niet gewoon klikbaar maken en openen op de kaart"): the
// place line under a tree's name goes to the map where there is no page, as
// both apps always did. The same two addresses the search uses for them
// (search-form.ts cityHref and its country row, read by world-js.ts).
export function townOnMap(name: string, lat: number, lng: number): string {
  return `/explore#@${lat.toFixed(5)},${lng.toFixed(5)},13z,${encodeURIComponent(name)}`;
}

/** `name` is the English one, whatever the language: the map's own key. */
export function countryOnMap(name: string, lang = "en"): string {
  return `${lang === "en" ? "" : `/${lang}`}/explore#country=${encodeURIComponent(name)}`;
}
