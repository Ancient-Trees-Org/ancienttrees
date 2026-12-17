// Ported from city_map_script(), build_site.py:1532-2058. The city page's
// map: tree pins, walk switching (redraw, not navigation), the passport (account-only since 2026-09-02, read through
// visited-sync-js.ts; the ancienttrees_seen key it used to write is gone),
// and "where am I" GPS.
//
// The tick button exists now (2026-09-12): components/SeenButton.astro emits
// .seen-btn into every tree card, and tree-actions-js.ts handles the click by
// delegation, the same way the heart is handled. This file kept the only two
// jobs that are the MAP's: the moss tick on a pin, and the passport counter.
// The click handler and the label painting that used to live here went with
// the change, along with the proximity check they carried, which contradicted
// DECISIONS.md 2026-08-20 ("GPS proximity is a BONUS, never a gate").
//
// Below, cityMapScript() returns its whole body as a template literal that
// ships verbatim as an inline <script> (see mapScript() in ./map): no
// bundler or module graph reaches that text, so nothing in there can import
// from ./walks the way this file's own build-time code does above. That cost
// us a hand-kept copy of the haversine formula until 2026-09-12, when the
// proximity check that needed it went; there is no duplicate of it left here.
import type { WalkMarker, Walk } from "./walks";
import type { CityViewWords } from "./city-view-js";
import { mapPageScript } from "./map-page-script";

export interface OtherCity {
  slug: string;
  city: string;
  country: string;
  n: number;
  ph: string | null;
  rank: number;
  lat: number;
  lng: number;
}

/** Where the map opens: the trees that actually cluster, not every outlier
 * (Hidde, 2026-09-24: Singapore opened zoomed far out because one tree, the
 * mangrove apples at Chek Jawa on Pulau Ubin, stands 24 km from the other
 * 33). Every pin still goes on the map and every card stays in the list; only
 * the opening frame ignores a tree that stands far from the rest.
 *
 * The rule, deliberately conservative so a small city is never cropped to
 * three trees: measure each tree's distance from the median point, keep the
 * ones within four times the median of those distances or 10 km, whichever is
 * larger, and only use that core when it drops no more than a quarter of the
 * trees. 10 km is the floor because anything that close already fits a city
 * map at zoom 11. Measured over every published city on the day it was
 * written, it changes the opening frame of 39 of them (Singapore, Hobart,
 * Osaka, London among them) and crops none to fewer
 * than three quarters of its trees.
 *
 * Computed at build time and shipped as two corners, so the inline script
 * does no arithmetic and the city page and the translated city page open on
 * the same frame. Returns null when there is nothing to fit. */
export function homeBounds(markers: { lat: number; lng: number }[]): [[number, number], [number, number]] | null {
  if (markers.length < 2) return null;
  const median = (xs: number[]): number => {
    const s = [...xs].sort((a, b) => a - b);
    const m = Math.floor(s.length / 2);
    return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
  };
  const mLat = median(markers.map((m) => m.lat));
  const mLng = median(markers.map((m) => m.lng));
  const km = (m: { lat: number; lng: number }): number => {
    const x = (m.lng - mLng) * Math.cos(((m.lat + mLat) / 2) * Math.PI / 180);
    return 111.32 * Math.hypot(x, m.lat - mLat);
  };
  const dists = markers.map(km);
  const limit = Math.max(4 * median(dists), 10);
  let core = markers.filter((_, i) => dists[i] <= limit);
  if (core.length < 2 || markers.length - core.length > markers.length * 0.25) core = markers;
  const lats = core.map((m) => m.lat);
  const lngs = core.map((m) => m.lng);
  return [[Math.min(...lngs), Math.min(...lats)], [Math.max(...lngs), Math.max(...lats)]];
}

export function cityMapScript(
  markers: WalkMarker[],
  center: [number, number],
  route: Walk | null,
  otherCities: OtherCity[],
  walks: Walk[],
  /** The city's own trees, without its day trips (lib/day-trips.ts). The
   *  opening frame is drawn round these, so Copenhagen opens on Copenhagen
   *  and not on Dyrehaven as well (Hidde, 2026-10-06). */
  inTown?: { lat: number; lng: number }[],
  lang = "en",
  /** One map (lib/one-map.ts): leaving the city turns the panel into the
   *  map's trees in view (city-view-js.ts). */
  oneMap?: { explorePath: string; words: CityViewWords },
  /** The city's name as its page heads it, written on the map (placeName). */
  placeName = ""
): string {
  void otherCities;
  // The city is a place view of the one map page script (map-page-script.ts,
  // 2026-11-29): its trees, its walks, its frame round the cluster.
  return mapPageScript({
    lang, markers, center, zoom: 10.5,
    home: homeBounds(inTown && inTown.length >= 2 ? inTown : markers),
    maxZoom: 13, walks, route, oneMap, placeName,
  });
}
