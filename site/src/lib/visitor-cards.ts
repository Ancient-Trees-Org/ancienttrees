// What each tree looks like on a visitor's tile, for the trees that carry a
// visitor's photograph: shared by the home row (HomePage.astro,
// lib/visitors-row-js.ts) and the See all page (VisitorsPage.astro,
// lib/visitors-page-js.ts), so the two cannot drift. Moved out of
// HomePage.astro on 2026-11-18, unchanged, plus each photograph's size.
//
// A tree without a page of its own (app-first.ts) opens its place's map on
// its card, or the explore map where the place has no page. `s` maps each
// visitor's photograph (by its sightings row) to its own small copy, so the
// tile shows the picture that visitor sent and not the tree's lead (Hidde,
// 2026-11-15: "waarom toont hij niet altijd de gebruikers foto"). `d` holds
// that photograph's width and height, so the See all page can place a whole
// photograph in its column before it has loaded (no jump while scrolling).
import { getCollection } from "astro:content";
import { renderableTrees, mapTrees, cityIsOnMap, treeHasPage, treeSlugsForCity } from "./trees";
import { usablePhoto, thumbUrl } from "./images";
import { placeHasPage, exploreAt } from "./place-page";
import { cityHref, languagesForCity, cityTranslation } from "./i18n";
import { treeNameIn } from "./tree-lang";

export type VisitorCard = {
  n: string;
  c: string;
  u: string;
  p: string;
  s: Record<string, string>;
  d: Record<string, [number, number]>;
};

export async function visitorCards(lang: string): Promise<Record<string, VisitorCard>> {
  const treeHref = (citySlug: string, treeSlug: string) =>
    lang !== "en" && languagesForCity(citySlug).includes(lang)
      ? `/${lang}/${citySlug}/${treeSlug}`
      : `/${citySlug}/${treeSlug}`;
  const out: Record<string, VisitorCard> = {};
  for (const c of (await getCollection("cities")).filter(cityIsOnMap)) {
    const slugs = treeSlugsForCity(c);
    const placePage = placeHasPage(c.id, renderableTrees(c).length);
    for (const t of mapTrees(c)) {
      const all = [t.photo, ...((t as any).photos ?? [])];
      if (!all.some((p: any) => p?.source === "contributor")) continue;
      const ph = usablePhoto(t);
      if (!ph?.url) continue;
      const href = treeHasPage(t)
        ? treeHref(c.id, slugs[t.id])
        : placePage
          ? `${cityHref(lang, c.id)}#tree=${encodeURIComponent(t.id)}`
          : exploreAt(t.location.latitude, t.location.longitude);
      const s: Record<string, string> = {};
      const d: Record<string, [number, number]> = {};
      for (const p of all as any[]) {
        const sid = String(p?.sighting_id ?? "").toLowerCase().match(/^[0-9a-f-]{36}/)?.[0];
        if (p?.source === "contributor" && p?.url && sid && !s[sid]) {
          s[sid] = thumbUrl(p.url, 500);
          if (p.width > 0 && p.height > 0) d[sid] = [p.width, p.height];
        }
      }
      out[t.id] = { n: treeNameIn(t, c.id, lang), c: (lang !== "en" && cityTranslation(lang, c.id)?.city) || c.data.city, u: href, p: thumbUrl(ph.url, 500), s, d };
    }
  }
  return out;
}

/** The cards as a JSON script body, safe inside a <script> element. */
export function cardsJson(cards: Record<string, VisitorCard>): string {
  return JSON.stringify(cards).replace(/</g, "\\u003c");
}

/** The story's first sentence, the app's FeedPosts.firstSentence ported as is:
 *  cut at the first stop followed by a space and a capital (or a quote), so
 *  "St. Peter" and "c. 1650" do not cut it short. */
export function firstSentence(story: string): string {
  const s = String(story ?? "").trim();
  const ch = Array.from(s);
  const quotes = new Set(['"', "”", "’"]);
  const abbrev = new Set(["c", "ca", "St", "Mt", "Dr", "Mr", "Mrs", "approx"]);
  for (let i = 0; i < ch.length; i++) {
    if (ch[i] !== "." && ch[i] !== "!" && ch[i] !== "?") continue;
    let j = i + 1;
    while (j < ch.length && quotes.has(ch[j])) j++;
    if (j >= ch.length) return s;
    if (ch[j] === " " && j + 1 < ch.length) {
      const next = ch[j + 1];
      const prev = ch.slice(0, i).join("").split(" ").pop() ?? "";
      const isAbbrev = (prev.length <= 2 && prev[0] !== undefined && prev[0] === prev[0].toUpperCase() && prev[0] !== prev[0].toLowerCase()) || abbrev.has(prev);
      const capital = next === next.toUpperCase() && next !== next.toLowerCase();
      if ((capital || next === '"' || next === "“") && !isAbbrev) return ch.slice(0, j).join("");
    }
  }
  return s;
}

/** Tree id to its story's first sentence, in the page's language where the
 *  place is translated, for the trees the feed can show (those carrying a
 *  visitor's photograph): the line the app's Feed post prints under the tree's
 *  name (Feed.swift, Hidde 2026-12-06: the website's one-by-one view lacked it). */
export async function storyLines(lang: string): Promise<Record<string, string>> {
  const out: Record<string, string> = {};
  for (const c of (await getCollection("cities")).filter(cityIsOnMap)) {
    const tr = lang !== "en" ? cityTranslation(lang, c.id) : null;
    for (const t of mapTrees(c)) {
      const all = [t.photo, ...((t as any).photos ?? [])];
      if (!all.some((p: any) => p?.source === "contributor")) continue;
      const story = tr?.trees?.[t.id]?.story || (t as any).story;
      if (story) out[t.id] = firstSentence(story);
    }
  }
  return out;
}
