// FLY, THEN THE CITY (Hidde, 2026-11-26: "A, fly and fade"; step 3 of the one
// map, lib/one-map.ts, CONVENTIONS.md "One map or two"). A city picked in the
// search on the map does not leave the map: the map flies to the city's trees,
// and when it lands the city's page takes the panel's place at exactly that
// view (#map=, which every map reads, tree-map-js.ts), without a page load
// since 2026-11-27 (soft-nav-js.ts). The cross-page fade of 2026-11-26 showed
// the city twice (Hidde: "very cringe").
//
// Text inside a map script: needs maplibregl and atSheetTop (sheet-js.ts) when
// there is a sheet. The trees' places come from /api/pins.json
// ([id, lng, lat, city slug, ...]), the file every map already fetches.
//
// In another language (Hidde, 2026-11-29: "1 en 2 en 3 klinken goed") a city
// goes to its page in that language where one is built, and flies and swaps
// as in English; a city with no page in that language is its English page,
// which loads as an ordinary link (no flight: the swap keeps the page's own
// language chrome, so it never crosses languages).
import { translatedCities } from "./i18n";

export function flyToCityJs(lang = "en"): string {
  const has: Record<string, 1> = {};
  if (lang !== "en") { for (const s of translatedCities(lang)) { has[s] = 1; } }
  return `
var _FLY_LANG = ${JSON.stringify(lang)};
var _FLY_HAS = ${JSON.stringify(has)};
function atFlyToCityPage(slug) {
  return _FLY_LANG !== 'en' && _FLY_HAS[slug] ? '/' + _FLY_LANG + '/' + slug : '/' + slug;
}
// NEAR EASES, FAR FLIES (TreeMap.go on the iPhone, TreeMapView.kt fit() on
// Android; map-parity 2026-12-09): fitBounds is MapLibre's flight, but at one
// fixed length a hop next door zoomed out and in, and a continent rushed past.
// Within one and a half screens it eases (linear); further it flies, 1.1 to 2 s
// by distance, as on the phones.
function atFlyFit(map, to, opts) {
  var here = map.getCenter();
  var metres = here.distanceTo(maplibregl.LngLat.convert(to));
  var bb = map.getBounds();
  var seen = bb.getNorthWest().distanceTo(bb.getSouthEast());
  if (metres < Math.max(seen, 1) * 1.5) { opts.linear = true; opts.duration = 500; }
  else {
    var secs = 0.8 + Math.log10(Math.max(metres / 1000, 1)) * 0.4;
    opts.duration = Math.round(Math.min(2, Math.max(1.1, secs)) * 1000);
  }
  return opts;
}
function atFlyToCity(map, slug) {
  var page = atFlyToCityPage(slug);
  if (_FLY_LANG !== 'en' && !_FLY_HAS[slug]) { location.href = page; return; }
  // The city's page is fetched while the map flies, and swapped in where it
  // lands, without a page load (soft-nav-js.ts, Hidde 2026-11-27: "ok bouw
  // optie 2"); a browser without that loads the page as before.
  if (window.atPage && window.atPage.prefetch) { window.atPage.prefetch(page); }
  // Where you were before the flight: Back returns there, not to the city
  // the flight passed on its way (the map keeps its place in the address).
  var c0 = map.getCenter(), was = '#map=' + map.getZoom().toFixed(2) + '/' + c0.lat.toFixed(5) + '/' + c0.lng.toFixed(5);
  function go() {
    var c = map.getCenter();
    var hash = '#map=' + map.getZoom().toFixed(2) + '/' + c.lat.toFixed(5) + '/' + c.lng.toFixed(5);
    try { if (/^#map=|^$/.test(location.hash)) { history.replaceState(history.state, '', location.pathname + location.search + was); } } catch (e) {}
    if (window.atPage && window.atPage.go) { window.atPage.go(page, hash); return; }
    location.href = page + hash;
  }
  function fly(rows) {
    var lngs = [], lats = [];
    rows.forEach(function(r) {
      if (r[3] === slug && r[1] !== null && r[2] !== null) { lngs.push(r[1]); lats.push(r[2]); }
    });
    var n = lngs.length;
    if (!n) { location.href = page; return; }
    // The middle 96 percent of its trees, as the search frames a country, so
    // one day trip far out does not pull the view away from the city.
    lngs.sort(function(a, z) { return a - z; }); lats.sort(function(a, z) { return a - z; });
    var lo = Math.floor((n - 1) * 0.02), hi = Math.ceil((n - 1) * 0.98);
    var b = new maplibregl.LngLatBounds([lngs[lo], lats[lo]], [lngs[hi], lats[hi]]);
    var lift = 0;
    try {
      var mr = map.getContainer().getBoundingClientRect();
      var st = window.atSheetTop ? window.atSheetTop() : null;
      if (st !== null && st < mr.bottom) { lift = Math.min(mr.bottom - st, mr.height * 0.6); }
    } catch (e) {}
    var done = false;
    function land() { if (done) { return; } done = true; go(); }
    map.once('moveend', land);
    setTimeout(land, 3000);
    map.fitBounds(b, atFlyFit(map, b.getCenter(), { padding: {top: 100, left: 40, right: 40, bottom: 40 + lift}, maxZoom: 13 }));
  }
  if (atFlyToCity.rows) { fly(atFlyToCity.rows); return; }
  fetch('/api/pins.json').then(function(r) { return r.json(); })
    .then(function(j) { atFlyToCity.rows = j; fly(j); })
    .catch(function() { location.href = page; });
}
`;
}
