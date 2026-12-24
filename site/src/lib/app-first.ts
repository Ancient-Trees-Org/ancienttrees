// APP FIRST (Hidde, 2026-11-05: "dit is mss wel de moeite omdat we dan
// hopelijk via de app meer bomen gefotografeerd worden").
//
// A new tree of our own lives in the app before it lives on the website. It
// is in every app feed (browse, trees, walks, version) from the day it is
// written, so people with the app find it, walk to it and photograph it; it
// gets no web page, pin, card, sitemap or search-index line until a reader
// has added to it. Then the page appears, and under the reader cut
// (thin_pages.py READER_ONLY) it is indexable from its first day.
//
// Why: Google took the site back on 2026-11-04 after three days of showing
// it again, open and tagged pages alike, so the judgement is site-level and
// our noindex clean-up had not reached it. Search Console's crawl stats read
// ~145 requests a day, 38% of them discovery of pages we had just made. A
// noindexed page still costs Google a visit; a page that does not exist costs
// nothing. So new trees add nothing to what Google has to read, and the
// first pages Google sees of them carry a reader's photograph.
//
// The rule, in one place for the website (here) and once for the scripts
// (scripts/findable.py app_only(), the same three tests), as renderable() is:
//   1. not in data/web-freeze-baseline.json (the 4,046 trees live on
//      2026-11-05, which keep their pages, hard rule 3);
//   2. no reader signal on the tree (a sighting id, a contributor's
//      photograph, a stranger's public tip), the same test as reader_added();
//   3. no visible reader's note (data/tree-notes-live.json).
// Any one of those puts the tree on the web. APP_FIRST false puts every tree
// on the web again; flipping it is Hidde's.
import fs from "node:fs";
import path from "node:path";
import { DATA } from "./data-dir";

export const APP_FIRST = true;

// THE GOOGLE CUT (Hidde, 2026-12-24: "dus doe alles"). Rule 1 above is over:
// having been live on 2026-11-05, or having been released by hand, no longer
// earns a page. A tree has a page when a reader gave us something on it
// (readerPage below), or when data/web-pages-kept.json names it: pages people
// demonstrably reach. The rest answer 404 for a crawler, and 404.astro takes a
// person on to the tree on the map (/api/gone.json). A reader's photograph
// or note brings the page back at the same address. The Python twin is
// findable.app_only(). False returns to the 2026-11-05 rule.
export const WEB_CUT = true;

// PINS, NOT PAGES (Hidde, 2026-11-06, before the Guardian piece: "put all pins
// live of the app only trees and let me see if that makes the total experience
// still work"). Half of the UK was missing from the web map (131 trees on the
// web, 122 app-only). An app-only tree now stands on every map that reads
// /api/pins.json or the explore map's features, and a tap opens its card
// (photo, name, species, age, place, save); the card carries no link because
// there is no page, and says the story is in the app. Still no page, no
// sitemap line, no search-index line: pins are data, not URLs, so Google gets
// nothing new to crawl. qa's check_an_app_only_tree_stays_off_the_web reads
// this switch. False takes the pins off again.
export const APP_ONLY_PINS = true;

let baseline: Set<string> | null = null;
let noted: Set<string> | null = null;
// Released by Hidde (data/app-first-released.json): app-only trees that get
// their pages anyway. 2026-11-06, every app-only UK tree before the Guardian
// piece ("lift limit once! this is exceptional curcumstance"). The same file
// scripts/findable.py app_only() reads.
let released: Set<string> | null = null;
let kept: Set<string> | null = null;

function load(): void {
  if (baseline && noted && released && kept) return;
  try {
    const doc = JSON.parse(fs.readFileSync(path.join(DATA, "web-pages-kept.json"), "utf-8"));
    kept = new Set<string>(Object.keys(doc.trees ?? {}));
  } catch {
    kept = new Set<string>();
  }
  try {
    const doc = JSON.parse(fs.readFileSync(path.join(DATA, "app-first-released.json"), "utf-8"));
    released = new Set<string>(doc.ids ?? []);
  } catch {
    released = new Set<string>();
  }
  try {
    const doc = JSON.parse(fs.readFileSync(path.join(DATA, "web-freeze-baseline.json"), "utf-8"));
    baseline = new Set<string>(doc.ids ?? []);
  } catch {
    // No baseline means no tree is held back: the website shows everything,
    // which is the older behaviour and never a broken build.
    baseline = null;
  }
  try {
    const doc = JSON.parse(fs.readFileSync(path.join(DATA, "tree-notes-live.json"), "utf-8"));
    noted = new Set<string>(doc.trees ?? []);
  } catch {
    noted = new Set<string>();
  }
}

/** The reader_added() test of scripts/findable.py, verbatim in spirit: a
 * sighting id on the tree or its photograph, a contributor's photograph, or
 * a stranger's public tip. */
export function readerSignal(t: any): boolean {
  if (t?.found_by_reader?.tip) return true;
  // Our own photograph counts as a reader's (Hidde, 2026-12-17).
  if ([t?.photo, ...(t?.photos ?? [])].some((p: any) => p?.source === "mine")) return true;
  const blob = JSON.stringify(t ?? {});
  return blob.includes('"sighting_id"') || blob.includes('"contributor_user_id"');
}

/** Something on the page only a reader, a photographer who gave us the picture,
 * or we ourselves could give: findable.reader_page() and thin_pages.
 * reader_content() are the same test. */
export function readerPage(t: any): boolean {
  load();
  // A reader's pin alone puts nothing of theirs on the page. (The page loader
  // drops pin_source, redirect-map.ts reads the raw file: both must agree.)
  if (readerSignal({ ...t, pin_source: undefined }) || noted!.has(t?.id)) return true;
  if (t?.found_by_reader?.sighting_id) return true;
  if ((t?.photos ?? []).some((p: any) => p?.source === "contributor")) return true;
  const p = t?.photo;
  if (p?.status !== "approved") return false;
  if (p.source === "contributor" || p.source === "mine") return true;
  const lic = String(p.license ?? "").toLowerCase();
  return lic.includes("provided by") || lic.includes("permission");
}

/** In the app, not yet on the website. */
export function treeIsAppOnly(t: any): boolean {
  if (!APP_FIRST) return false;
  load();
  if (WEB_CUT) return !readerPage(t) && !kept!.has(t?.id);
  if (!baseline) return false;
  if (baseline.has(t?.id)) return false;
  if (released!.has(t?.id)) return false;
  if (readerSignal(t)) return false;
  if (noted!.has(t?.id)) return false;
  return true;
}
