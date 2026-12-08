// A TREE'S PHOTOGRAPHS BY SEASON (Hidde, 2026-10-31; CONVENTIONS.md "A tree's
// photographs by season, and the empty season as an ask"). The goal is shared:
// every visitor sees every tree in all four seasons, so a tile shows anybody's
// photograph of that season and an empty one asks whoever is standing there.
//
// Decided once, here, and sent to the app in the feed (`season` on each
// photograph, `seasonal` on the tree), so the two surfaces never disagree
// about which tree has seasons or which season a photograph shows.
import { phenologyByName } from "./phenology";
import { speciesCommon } from "./species";
import type { Tree } from "./trees";
import SEEN from "./season-seen.json";

export type Season = "spring" | "summer" | "autumn" | "winter";
export const SEASONS: Season[] = ["spring", "summer", "autumn", "winter"];

// Only for a species without a phenology file: the genera that change visibly
// through the year. The evergreen exceptions inside a deciduous genus (holm and
// cork oak, live oak) are listed first and win. The lists live in
// season-seen.json, so scripts/season_seen.py asks the same question.
const EVERGREEN: string[] = SEEN.evergreen;
const DECIDUOUS: string[] = SEEN.deciduous;

/** Inside the tropics there is no row: a year there is not four seasons. */
export function outsideTropics(lat: number | null | undefined): boolean {
  return typeof lat === "number" && Math.abs(lat) >= 25;
}

/** Whether this tree goes through the seasons: deciduous, outside the tropics. */
export function isSeasonal(tree: Tree, lat: number | null | undefined): boolean {
  if (!outsideTropics(lat)) return false;
  const habit = phenologyByName(speciesCommon(tree))?.habit;
  if (habit) return habit === "deciduous";
  const latin = (tree.species ?? "").toLowerCase();
  if (EVERGREEN.some((g) => latin.includes(g))) return false;
  return DECIDUOUS.some((g) => latin.includes(g));
}

/** The months this tree's species turns colour, when its phenology file says. */
export function colourMonths(tree: Tree): number[] | undefined {
  return phenologyByName(speciesCommon(tree))?.colour;
}

/** Meteorological seasons, flipped south of the equator. Null without a month.
 *
 * AUTUMN IS WHEN THE LEAVES TURN, where we know when that is (Hidde,
 * 2026-11-03: "seizoenen ja als we die weten", on the Canton Park dawn
 * redwood, photographed green on 5 September and filed under autumn).
 * `colour` is the species' colour months from its phenology file (northern
 * months, shifted six south of the equator): a photo in those months is
 * autumn, one in the meteorological autumn before they start is still summer,
 * one after they end is still autumn (Hidde, 2026-11-24, the Rungis lime: a
 * green November photo filed under winter because the lime's file says it
 * colours in October only; "dit gaat niet goed qua seizoenen"). Winter is
 * December to February, never a month of the meteorological autumn.
 * Without a phenology file the calendar stands. */
export function seasonOfMonth(month: number | null | undefined, lat: number, colour?: number[]): Season | null {
  if (!month || month < 1 || month > 12) return null;
  if (colour && colour.length) {
    // Into the northern calendar, where the colour months are written.
    const m = lat < 0 ? ((month + 5) % 12) + 1 : month;
    if (colour.includes(m)) return "autumn";
    if (m >= 9 && m <= 11) return m < Math.min(...colour) ? "summer" : "autumn";
  }
  const north = month >= 3 && month <= 5 ? 0 : month <= 8 && month >= 6 ? 1 : month >= 9 && month <= 11 ? 2 : 3;
  return SEASONS[lat < 0 ? (north + 2) % 4 : north];
}

/** What a photograph shows, as the judge recorded it (photo.season_seen). */
export type SeenState = keyof typeof SEEN.states;
export const SEEN_STATES = Object.keys(SEEN.states) as SeenState[];

/** THE SEASON A PHOTOGRAPH SHOWS (Hidde, 2026-12-08, "Ja, bouw het"). The
 * month alone was a guess: an early-April poplar still bare, a mild green
 * November, a forwarded photo dated the day it was picked. When the judge
 * recorded what the photo shows (season-seen.json: snow, bare, blossom,
 * fresh_leaf, green, turning), that decides; the month only chooses among
 * the seasons that state fits (bare in early April stays spring, bare in
 * January is winter, autumn colour under an April date is autumn). Without
 * a recorded state, the month decides as before. The one place this is
 * decided; the feed carries the answer to both apps. */
export function seasonOfShot(
  shot: { taken_month?: number | null; season_seen?: string | null } | null | undefined,
  lat: number, colour?: number[],
): Season | null {
  const byMonth = seasonOfMonth(shot?.taken_month, lat, colour);
  const fits = (SEEN.states as Record<string, string[]>)[shot?.season_seen ?? ""] as Season[] | undefined;
  if (!fits) return byMonth;
  return byMonth && fits.includes(byMonth) ? byMonth : fits[0];
}
