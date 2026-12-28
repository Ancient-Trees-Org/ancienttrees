// ONE MAP PAGE SCRIPT (Hidde, 2026-11-29: "dit is de hele reden dat ik naar 1
// kaartscript wil", "zelfs voor de kleine kaart op de detail pagina en de
// kaart op je profiel het zijn andere views op hetzelfde script"). Every web
// map that is a place, a city, a translated city, a country or a US state,
// runs this one script; the page says only which trees are its own, where the
// map opens and what it may add (walks). Built from the city map
// (city-map-script.ts), the most complete one; the country map of map.ts
// (countryMapScript) folded into it on 2026-11-29. /explore, the tree page's
// small map and the profile map follow as views of the same script (plan in
// LOG.md, 2026-11-29).
//
// What every place gets, through one path: the one tree pin and card, the
// filter row, the neighbours' trees from /api/pins.json, the opening frame
// (fitHome), a link to a tree (#tree=), the search, and the one map's leave to
// the trees in view (city-view-js.ts). What only a city has rides on its data:
// its list of trees (#tree-N cards), its walks and its passport line, which
// are absent, and so do nothing, on a country page.
import { mapScript, pinPriority, PILES_JS, type CountryMapCity } from "./map";
import { treePinsJs } from "./tree-pins-js";
import { treeMapJs } from "./tree-map-js";
import { distSpan } from "./trees";
import type { Walk } from "./walks";
import { mapCardJs } from "./map-card-js";
import { mapFiltersJs } from "./map-filters-js";
import { treeCardJs } from "./tree-card";
import { placeCardJs } from "./browse-card";
import { cityViewJs, type CityViewWords } from "./city-view-js";
import { worldJs } from "./world-js";
import { treeViewJs } from "./tree-page-js";
import type { AroundRow } from "./pins-around";

/** One of the place's own trees. */
export interface PlaceMarker {
  id: string;
  name?: string;
  lat: number;
  lng: number;
  /** The species' pin drawing (species-icons.ts); else looked up by sp. */
  icon?: string;
  /** Index into /api/map-species.json, for the filter row. */
  sp?: number;
  paid?: boolean;
  /** Has a usable photograph, and readers' saves: the pin order. */
  shot?: boolean;
  saves?: number;
  /** A precomputed pinPriority(), where the page has one. */
  pr?: number;
}

export interface PlaceMapView {
  kind?: "place" | "world";
  lang: string;
  markers: PlaceMarker[];
  /** Where the map stands before it frames: [lat, lng], and its zoom. */
  center: [number, number];
  zoom: number;
  /** The opening frame, [[w, s], [e, n]]; null leaves center and zoom. */
  home: [[number, number], [number, number]] | null;
  /** How close the frame may zoom: a city 13, a country or state 9. */
  maxZoom: number;
  /** A country's southern frame corner [lng, lat] (map_frame): the view
   *  slides north until it meets the bottom on a phone held upright. */
  frameSouth?: [number, number] | null;
  /** A city's walks (the first is drawn); none elsewhere. */
  walks?: Walk[];
  route?: Walk | null;
  oneMap?: { explorePath: string; words: CityViewWords };
  /** The world view (/explore): no own trees, the list from the start, its
   *  data (map-view-body.ts) written into the page. */
  world?: boolean;
  inline?: unknown;
  /** The place's own name, written on the map above the pins until you move
   *  the map yourself (Airbnb's place label; Hidde, 2026-12-17). */
  placeName?: string;
}

/** The tree page's small map: the trees around one tree. */
/** around: the trees around it, from pinsAround() (pins-around.ts). */
export interface TreeMapView { kind: "tree"; lat: number; lng: number; id: string; around: AroundRow[] }
/** Your own trees, on the profile and the account. */
export interface MineMapView { kind: "mine" }
export type MapView = PlaceMapView | TreeMapView | MineMapView;

/** Only the Edit tree form's two maps (window.atEditMap), for a page with no
 * map of its own: your own tree's page, /t (2026-12-06). */
export function editMapScript(): string {
  return mapScript(`${PILES_JS}${mapCardJs()}${treePinsJs()}${treeMapJs()}`);
}

export function mapPageScript(v: MapView): string {
  // The tree and mine views run on the same core (the one map, pin and
  // card); their bodies live beside it (tree-page-js.ts, mineViewJs).
  if (v.kind === "tree" || v.kind === "mine") {
    return mapScript(`${PILES_JS}${mapCardJs()}${treePinsJs()}${treeMapJs()}` +
      (v.kind === "tree" ? treeViewJs(v.lat, v.lng, v.id, v.around) : mineViewJs()));
  }
  const markers = v.markers;
  const data = JSON.stringify(markers);
  const route = v.route ?? null;
  const walks = v.walks ?? [];
  // TREES ON ONE SPOT (Hidde, 2026-10-15) are found in the browser, by
  // PILES_JS in the one pin set (tree-pins-js.ts), the same as on every map.
  const routeCoords = JSON.stringify(route && markers.length > 1 ? route.order.map((i) => [markers[i].lng, markers[i].lat]) : []);
  const walksJson = JSON.stringify(
    walks.map((w) => ({
      coords: w.shape ?? w.order.map((i) => [markers[i].lng, markers[i].lat]),
      members: w.order,
      url: w.url ?? "",
      label: w.label ?? "",
      name: w.name ?? "",
      // The distance carries its own kilometres so units-js.ts can say it in
      // miles for a reader whose region reads in miles (2026-09-12).
      meta: `about ${distSpan(w.km)}, ${w.duration ?? ""} on foot`,
      combined: Boolean(w.combined),
    }))
  );
  // Which tree gets its full pin where two would collide: a photograph
  // first, then readers' saves, then the page's own order (map.ts pinPriority).
  const prOf = (m: PlaceMarker) => m.pr ?? pinPriority(Boolean(m.shot), m.saves ?? 0);
  const pinOrderJson = JSON.stringify(markers.map((m, i) => i).sort((a, b) => prOf(markers[a]) - prOf(markers[b]) || a - b));
  const home = v.home;

  return mapScript(`${PILES_JS}${mapCardJs(v.lang)}${treePinsJs()}${treeMapJs()}${mapFiltersJs()}${v.oneMap ? treeCardJs() + placeCardJs() : ""}
var markers = ${data};
// THE WORLD VIEW (/explore, world-js.ts): no place of its own, every tree a
// neighbour, the list's data written into the page.
var WORLD = ${v.world ? "true" : "false"};
var _VIEW_INLINE = ${v.world && v.inline ? JSON.stringify(v.inline) : "null"};
// THE FILTER ROW (lib/map-filters-js.ts), the explore map's, wired here before
// the map for the reason given there (Hidde, 2026-11-01: "put the filters also
// on city map"). A tree the filter leaves out loses its pin, its dot and its
// card in the list; the other places' trees go the same way. The species list
// comes from /api/map-species.json when the chip is first opened.
var SPECIES = null, SPECIES_L = null;
// One map: true while the panel is the map's trees in view (city-view-js.ts).
function _inView() { return typeof VIEW !== 'undefined' && VIEW === true; }
var OFF = markers.map(function() { return false; });
var NEARBY = [];
// The species' pin drawings for the other places' trees, by the index
// /api/pins.json carries (/api/map-species.json icons).
var SP_IC = null;
// THE ONE TREE PIN (tree-pins-js.ts) for this city's trees and every other
// place's, since 2026-11-20 (Hidde: "ik wil gewoon 1 goede"). It replaced this
// map's own DOM pins and the second, circle-pin layer for the neighbours.
var pins = null;
// This city's trees first wherever two collide: pinPriority order inside the
// city, before any neighbour.
function homeFeatures() {
  var out = [];
  markers.forEach(function(m, i) {
    if (OFF[i]) { return; }
    out.push({type: 'Feature', geometry: {type: 'Point', coordinates: [m.lng, m.lat]},
              properties: {id: m.id, ix: i, name: m.name, paid: m.paid ? 1 : 0, home: 1,
                           pr: -1000000 + PIN_ORDER.indexOf(i)}});
  });
  return out;
}
function allFeatures() {
  var near = filtersOn() ? NEARBY.filter(function(f) { return keepsTree(f.properties); }) : NEARBY;
  // While a searched place holds (world-js.ts), only its trees (Hidde,
  // 2026-11-06, Airbnb's map).
  if (typeof FOCUS !== 'undefined' && FOCUS && typeof _inFocus === 'function') { near = near.filter(_inFocus); }
  return homeFeatures().concat(near);
}
function applyCityFilters() {
  var on = filtersOn(), n = 0;
  markers.forEach(function(m, i) {
    var keep = !on || keepsTree({id: m.id, paid: m.paid ? 1 : 0, sp: m.sp});
    OFF[i] = !keep;
    if (keep) { n++; }
    var card = document.getElementById('tree-' + (i + 1));
    if (card) { card.style.display = keep ? '' : 'none'; }
  });
  if (_inView()) { _viewFilter(); renderPanel(); }
  // The world view counts every tree the filter keeps; a place its own.
  var all = allFeatures();
  if (WORLD) { n = all.length; }
  if (!pins) { atFilterCount(n); return; }
  pins.setData(all);
  if (pins.selected() === null && typeof mapCard !== 'undefined' && mapCard && mapCard.isOpen()) { mapCard.close(); }
  atFilterCount(n);
}
atMapFilters({
  apply: applyCityFilters,
  items: function() {
    return markers.map(function(m) { return {sp: m.sp, c: [m.lng, m.lat]}; })
      .concat(NEARBY.map(function(f) { return {sp: f.properties.sp, c: f.geometry.coordinates}; }));
  },
  ready: function(cb) {
    if (SPECIES) { cb(); return; }
    fetch('${v.lang && v.lang !== "en" ? `/api/map-species/${v.lang}.json` : "/api/map-species.json"}').then(function(r) { return r.json(); }).then(function(j) {
      SPECIES = j.names || []; SPECIES_L = j.latin || [];
      cb();
    }).catch(function() {});
  },
  map: function() { return typeof map !== 'undefined' ? map : null; }
});
// The opening frame: the cluster, not every outlier. See homeBounds().
var HOME = ${JSON.stringify(home)};
if (!atCanMap()) return;
// THE ONE MAP (tree-map-js.ts): controls, the one locate button, the place
// in the address and the trees are its; the list, the walks and the passport
// are this page's.
var T = atTreeMap({
  center: [${v.center[1]}, ${v.center[0]}], zoom: ${v.zoom},
  // This city's markers carry their drawing; a neighbour's is looked up by
  // its species index once /api/map-species.json has answered.
  iconOf: function(p) {
    var sp = p.sp;
    if (p.home) { var m = markers[p.ix]; if (m && m.icon) { return m.icon; } sp = m ? m.sp : -1; }
    return (SP_IC && sp !== undefined && sp !== null && sp >= 0 && SP_IC[sp]) || 'broadleaf';
  },
  seen: function(p) { return readSeen().indexOf(p.id) !== -1; },
  // This city's own tree selects its row first; a neighbour gets the card.
  open: function(p) { if (p.home && !_inView()) { selectTree(p.ix); return true; } return false; },
  cardFor: function(p) {
    if (!p.home || _inView()) { return null; }
    var card = cardOf(p.ix);
    return card ? { el: card, href: hrefOf(card) } : null;
  },
  ready: function(p, c) { initPins(p, c); }
});
var map = T.map;
// THE PLACE'S NAME ON THE MAP (Hidde, 2026-12-17, "Ja, bouw het", after
// "nergens op de kaart staat Ede"): a place you searched or opened is named on
// the map itself, above the pins, as Airbnb, Apple Maps and Google Maps do
// (drafts/design-2026-12-17-place-name). The basemap's own label sits under
// our pins and is often hidden by them. One label at a time; it goes when you
// move the map yourself, as Airbnb's place label does. The app draws the
// same (TreeMap.swift placeLabel, TreeMapView.kt placeLabel).
var _placeLabel = null;
// THE NAME STANDS ONCE (2026-12-18: Germany read "Germany" twice): while ours
// shows, the basemap leaves that one name out, and gets it back when ours goes.
var _nameHid = null, _nameWas = {};
function _hideOwnName() {
  var st = map.getStyle();
  if (!st || !st.layers) { map.once('styledata', _hideOwnName); return; }
  st.layers.forEach(function(l) {
    if (!/^label_(other|village|town|city|country)/.test(l.id)) { return; }
    if (!(l.id in _nameWas)) { _nameWas[l.id] = l.filter || null; }
    var was = _nameWas[l.id], n = _nameHid;
    // A searched country keeps the city of its name (Luxembourg).
    if (!n || (n.country && l.id.indexOf('label_country') !== 0)) { map.setFilter(l.id, was); return; }
    map.setFilter(l.id, ['all', was || true].concat(['name_en', 'name', 'name:${v.lang}'].map(function(k) {
      return ['!=', ['get', k], n.name];
    })));
  });
}
// lift: pixels up, for a place whose middle is a pin (a country with one tree).
function atPlaceLabel(name, c, country, lift) {
  if (_placeLabel) { _placeLabel.remove(); _placeLabel = null; }
  if (!map) { return; }
  if (name || _nameHid) { _nameHid = name && c ? {name: name, country: country} : null; _hideOwnName(); }
  if (!name || !c) { return; }
  var el = document.createElement('div');
  el.className = 'place-label';
  el.setAttribute('aria-hidden', 'true');
  el.textContent = name;
  _placeLabel = new maplibregl.Marker({element: el, anchor: 'center', offset: [0, -(lift || 0)]}).setLngLat(c).addTo(map);
}
${v.oneMap ? cityViewJs(v.lang, v.oneMap.explorePath, v.oneMap.words) : ""}
${!v.world && v.placeName && v.home ? `atPlaceLabel(${JSON.stringify(v.placeName)}, [${(v.home[0][0] + v.home[1][0]) / 2}, ${(v.home[0][1] + v.home[1][1]) / 2}]);
map.on('dragstart', function() { atPlaceLabel(null); });
map.on('movestart', function(e) { if (e && e.originalEvent) { atPlaceLabel(null); } });` : ""}
// EVERY TREE IN VIEW, the explore map's way (Hidde, 2026-11-01, zooming out
// from Amsterdam: the neighbours' trees were missing, then every dot was a
// whole city that opened another page). The city map is the explore map
// pointed at this city: other places' trees are drawn as /explore draws them,
// at every zoom, and a tap opens the tree's card, never another page. Since
// 2026-11-20 all of them are one pin set (tree-pins-js.ts) with this city's
// trees ahead where two collide, so a map zoomed out looks the same from every
// page. The other places' rows come from /api/pins.json, fetched once and
// cached.
var HOME_IDS = {};
markers.forEach(function(m) { HOME_IDS[m.id] = 1; });
var PIN_ORDER = ${pinOrderJson};
// The pins go on as soon as the style is there, not at 'load', which waits for
// every tile: the smoke test and a slow phone both see the trees first.
// Called by the one map once its trees exist.
function initPins(p, c) {
  if (pins) { return; }
  pins = p;
  openTreeCard = c;
  mapCard = c;
  // The world view's pins are every tree, from the page's own data: no
  // fetch, so they stand at once, as /explore's always did.
  if (WORLD && DATA) {
    NEARBY = DATA.features;
    applyCityFilters();
    return;
  }
  pins.setData(allFeatures());
  Promise.all([
    fetch('/api/pins.json').then(function(r) { return r.json(); }),
    fetch('${v.lang && v.lang !== "en" ? `/api/map-species/${v.lang}.json` : "/api/map-species.json"}').then(function(r) { return r.json(); }).catch(function() { return null; })
  ]).then(function(got) {
    var rows = got[0], sp = got[1];
    if (sp) {
      SP_IC = sp.icons || null;
      if (!SPECIES) { SPECIES = sp.names || []; SPECIES_L = sp.latin || []; }
    }
    NEARBY = [];
    rows.forEach(function(r) {
      if (HOME_IDS[r[0]]) { return; }
      NEARBY.push({type: 'Feature', geometry: {type: 'Point', coordinates: [r[1], r[2]]},
                   properties: {id: r[0], cs: r[3], pr: r[4], sp: r[5], paid: r[6], mn: r[7]}});
    });
    applyCityFilters();
    // A tree of this city without a page of its own is on this map as a
    // neighbour, so a link to it can only open once these rows are in
    // (Hidde, 2026-12-28: a link to a Krakow tree showed Krakow and no tree).
    // Not when you have moved the map yourself meanwhile.
    if (wantTree !== null && !wantOpened && !_touched) {
      for (var wi = 0; wi < NEARBY.length; wi++) {
        if (NEARBY[wi].properties.id === wantTree) { _touched = true; _openFeature(NEARBY[wi], false); break; }
      }
    }
  }).catch(function() {});
  if (wantTree !== null) { wantOpened = openOnTree(wantTree); }
}
// NO "CITIES IN VIEW" ANY MORE (Hidde, 2026-11-20, shown the city map and
// /explore zoomed out side by side: "B, bomen in beeld"). Zoomed out, the
// city map's list turned into a list of other cities, which no other map and
// neither app does; the list now stays this city's trees at every zoom, and
// the other places stay on the map as pins (data/map-parity.json).
// THE OPENING FRAME, one for every place (city, country, state): HOME, in
// the part of the map you can see (above a phone's sheet, below the filter
// row), until you move the map yourself or the address says where you were.
// It refits when the map changes size before that. A country whose places hug
// one border slides north so its spare height shows more of itself (FRAME_SOUTH,
// Canada, Hidde 2026-09-24).
var MAX_ZOOM = ${v.maxZoom};
var FRAME_SOUTH = ${JSON.stringify(v.frameSouth ?? null)};
var _touched = T.fromAddress;
map.on('dragstart', function() { _touched = true; });
map.on('zoomstart', function(e) { if (e && e.originalEvent) { _touched = true; } });
function _homePad() {
  var el = map.getContainer(), h = el.clientHeight;
  var p = { top: 64, bottom: 48, left: 48, right: 48 };
  var st = window.atSheetTop ? window.atSheetTop() : null;
  if (st !== null && st !== undefined) {
    var top = el.getBoundingClientRect().top;
    p.bottom = Math.max(48, Math.round(top + h - st) + 16);
  }
  // A padding taller than the map makes MapLibre refuse the frame.
  if (p.top + p.bottom > h - 40) { p.top = 36; p.bottom = Math.max(36, h - 120); }
  return p;
}
function fitHome(duration) {
  if (!HOME) { return; }
  var p = _homePad();
  map.fitBounds(HOME, { padding: p, maxZoom: MAX_ZOOM, duration: duration || 0 });
  if (FRAME_SOUTH) {
    var h = map.getContainer().clientHeight;
    var y = map.project(FRAME_SOUTH).y;
    var dy = y - (h - p.bottom - 12);
    if (dy < 0) { map.panBy([0, dy], { duration: 0 }); }
  }
}
if (!_touched) { fitHome(0); }
map.on('load', function() { if (!_touched) { fitHome(0); } });
if (window.ResizeObserver) { new ResizeObserver(function() { if (!_touched) { fitHome(0); } }).observe(map.getContainer()); }

// The opened tree, as an index into markers (a neighbour's tree is -1).
var activeIdx = -1;
function setActive(idx, fly, scroll, noSheet) {
  // Selecting a tree OUTSIDE the chosen walk releases the walk instead of
  // leaving the tree dimmed under it (Hidde, 2026-08-14: "the tree stays in
  // opacity mode instead of jumping out of the hike and towards the tree").
  // The person's intent moved from the route to the tree; the filter follows.
  if (typeof activeWalk !== 'undefined' && activeWalk >= 0 && WALKS[activeWalk] &&
      WALKS[activeWalk].members.indexOf(idx) === -1) {
    showWholeCity();
  }
  activeIdx = idx;
  var m = markers[idx];
  if (pins) { pins.select(m.id); }
  var card = cardOf(idx);
  // On a phone the cards live inside the bottom sheet, and picking a tree
  // means opening THAT tree rather than scrolling a list behind a map. The
  // sheet publishes this hook; on desktop it is undefined and nothing changes.
  if (card && window.atSheetFocus && !noSheet) { window.atSheetFocus(card.dataset.treeId); }
  if (card && scroll) { card.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }
  // A tree centred in the map element is a tree hidden behind the sheet, since
  // the sheet covers the lower half of it. Maps recentres on the part of the
  // map you can still see, so this does too: the offset moves the target up by
  // half the difference between the element's centre and the visible centre.
  var flyOffset = [0, 0];
  if (fly && window.atSheetTop) {
    var sheetTop = window.atSheetTop();
    var mapEl = document.getElementById('map');
    if (sheetTop !== null && mapEl) {
      var mr = mapEl.getBoundingClientRect();
      var visibleMid = (mr.top + Math.min(mr.bottom, sheetTop)) / 2;
      flyOffset = [0, Math.round(visibleMid - (mr.top + mr.bottom) / 2)];
    }
  }
  if (fly === 'keep') { map.easeTo({ center: [m.lng, m.lat], duration: 600, offset: flyOffset }); }
  else if (fly) { map.flyTo({ center: [m.lng, m.lat], zoom: 14.5, duration: 1200, offset: flyOffset }); }
}

// --- a tapped pin -------------------------------------------------------------
var phoneMq = window.matchMedia('(max-width: 800px)');
function cardOf(idx) { return document.getElementById('tree-' + (idx + 1)); }
function hrefOf(card) { var a = card && card.querySelector('.tree-name a'); return a ? a.href : null; }
function clearPin() {
  activeIdx = -1;
  if (pins) { pins.select(null); }
}
// THE CARD OF A TAPPED PIN is the one every map shows (map-card-js.ts, through
// tree-pins-js.ts atTreePinCard): this page hands it the tree's own card from
// the list, and the card lets the pin go when it closes.
var openTreeCard = null;
var mapCard = null;
// A tap on the map with no card open still lets a phone's pin go (the sheet's
// own listener drops the sheet back to the list).
map.on('click', function() { if (!(mapCard && mapCard.isOpen()) && phoneMq.matches) clearPin(); });

// A PIN SHOWS AIRBNB'S CARD on a phone and on a desktop (Hidde, 2026-10-24:
// "de nieuwe preview pinnen a la airbnb zijn er niet op mobile web"),
// replacing 10-20's sheet that became the tree (Apple Maps; the app keeps
// that). On a phone the sheet drops to its peek first (inside the card's open).
function selectTree(idx) {
  var m = markers[idx];
  setActive(idx, false, false, true);
  if (openTreeCard) { openTreeCard({ id: m.id, ix: idx, home: 1, name: m.name }, [m.lng, m.lat]); }
}
// On a phone the open card's photograph is the way into the tree page, and
// the cross (.sheet-back, which sheet-js.ts closes the tree on) lets the pin go.
document.addEventListener('click', function(e) {
  if (!phoneMq.matches) return;
  if (e.target.closest('.sheet-back')) { clearPin(); return; }
  var photo = e.target.closest('.panel.is-detail .tree-card.is-open .tree-card-photo');
  if (photo && !e.target.closest('.heart-card')) {
    var href = hrefOf(photo.closest('.tree-card')); if (href) window.location.href = href;
  }
});

// TREES ON ONE SPOT: ZOOM IN, THEN SPREAD (Hidde, 2026-10-15) is the one
// pin set's now (PILES_JS through tree-pins-js.ts), the same on every map.
// A tap on a card OPENS the tree since 2026-10-04 (TreeCard.astro: the whole
// card is one link, as in the app and on AllTrails and Airbnb). What the list
// still does for the map is AllTrails' and Airbnb's web half: on a desktop,
// pointing at a card or a Highlights photograph lights its pin, without flying
// anywhere (Hidde, 2026-11-10). atPinsFollowList, wired on load.

var routeCoords = ${routeCoords};
// OPEN ON ONE TREE (2026-09-24). A tree page's map, expanded, lands here with
// #tree=<id>, the web's version of the app's full-map button on its tree page:
// the whole city around it, with this tree selected rather than a map that
// forgets which tree you came from. Read now, acted on once the pins exist.
var wantTree = location.hash.indexOf('#tree=') === 0 ? decodeURIComponent(location.hash.slice(6)) : null;
var wantOpened = false;
function addWalkLayer() {
  if (routeCoords.length < 2 || map.getSource('walk')) { return; }
  map.addSource('walk', {
    type: 'geojson',
    data: { type: 'Feature', geometry: { type: 'LineString', coordinates: routeCoords } }
  });
  map.addLayer({
    id: 'walk-casing', type: 'line', source: 'walk',
    layout: { 'line-cap': 'round', 'line-join': 'round' },
    paint: { 'line-color': '#fff', 'line-width': 8, 'line-opacity': 0.85 }
  });
  map.addLayer({
    id: 'walk', type: 'line', source: 'walk',
    layout: { 'line-cap': 'round', 'line-join': 'round' },
    paint: { 'line-color': '#3D5C1E', 'line-width': 4.5, 'line-opacity': 0.95,
              'line-dasharray': [1.4, 1.1] }
  });
}
if (map.isStyleLoaded()) { addWalkLayer(); } else { map.on('styledata', addWalkLayer); }

function addAllWalksLayer() {
  if (WALKS.length < 2 || map.getSource('walks-all')) { return; }
  map.addSource('walks-all', {
    type: 'geojson',
    // The combined option is the sum of lines already on the map: drawing it
    // grey as well would double every segment, so only the real walks show.
    data: { type: 'FeatureCollection', features: WALKS.map(function(w, i) {
      return { type: 'Feature', properties: { idx: i },
               geometry: { type: 'LineString', coordinates: w.coords } };
    }).filter(function(f) { return !WALKS[f.properties.idx].combined; }) }
  });
  map.addLayer({
    id: 'walks-all-hit', type: 'line', source: 'walks-all',
    layout: { 'line-cap': 'round', 'line-join': 'round' },
    paint: { 'line-color': '#000', 'line-width': 16, 'line-opacity': 0.001 }
  });
  map.addLayer({
    id: 'walks-all-casing', type: 'line', source: 'walks-all',
    layout: { 'line-cap': 'round', 'line-join': 'round' },
    paint: { 'line-color': '#fff', 'line-width': 7, 'line-opacity': 0.7 }
  });
  map.addLayer({
    id: 'walks-all', type: 'line', source: 'walks-all',
    layout: { 'line-cap': 'round', 'line-join': 'round' },
    paint: { 'line-color': '#4b5563', 'line-width': 3, 'line-opacity': 0.3,
              'line-dasharray': [1.4, 1.1] }
  });
  map.on('click', 'walks-all-hit', function(e) {
    if (e.features && e.features.length) { selectWalk(e.features[0].properties.idx); }
  });
  map.on('mouseenter', 'walks-all-hit', function() { map.getCanvas().style.cursor = 'pointer'; });
  map.on('mouseleave', 'walks-all-hit', function() { map.getCanvas().style.cursor = ''; });
}
function setAllWalksFilter(activeIdx) {
  // Hide the grey copy of whatever is selected, so the chosen walk shows once
  // in green rather than twice in two colours.
  if (!map.getLayer('walks-all')) { return; }
  // Selecting the combined option hides every grey copy: its green line
  // covers all of them, and grey under green reads as a third walk.
  var f = activeIdx < 0 ? null
        : (WALKS[activeIdx] && WALKS[activeIdx].combined) ? ['==', ['get', 'idx'], -1]
        : ['!=', ['get', 'idx'], activeIdx];
  map.setFilter('walks-all', f);
  map.setFilter('walks-all-hit', f);
  if (map.getLayer('walks-all-casing')) { map.setFilter('walks-all-casing', f); }
}
if (map.isStyleLoaded()) { addAllWalksLayer(); } else { map.on('styledata', addAllWalksLayer); }

var WALKS = ${walksJson};
var wantCoords = [];
function drawWalk(coords) {
  wantCoords = coords;
  var src = null;
  try { src = map.getSource('walk'); } catch (e) { src = null; }
  if (src) {
    src.setData({ type: 'Feature', geometry: { type: 'LineString', coordinates: coords } });
    return;
  }
  if (!map.isStyleLoaded()) {
    map.once('styledata', function() { drawWalk(wantCoords); });
    return;
  }
  addWalkLayer();
}
function selectWalk(idx) {
  var w = WALKS[idx];
  if (!w) { return; }
  activeWalk = idx;
  setAllWalksFilter(idx);
  routeCoords = w.coords;
  drawWalk(w.coords);
  var go = document.getElementById('route-go');
  if (go) { go.href = w.url; }
  var lab = document.getElementById('route-label');
  if (lab) { lab.textContent = w.label; }
  var meta = document.getElementById('route-meta');
  // innerHTML rather than textContent: the line carries a .dist span so a
  // reader in miles gets miles (2026-09-12). Everything in it is ours,
  // generated from the walk itself.
  if (meta) { meta.innerHTML = w.meta; if (window.atPaintUnits) window.atPaintUnits(); }
  var nm = document.querySelector('.route-name');
  if (nm) { nm.textContent = w.name; nm.hidden = !w.name; }
  var on = {};
  w.members.forEach(function(i) { on[i] = true; });
  if (pins) { pins.dim(markers.filter(function(m, i) { return !on[i]; }).map(function(m) { return m.id; })); }
  document.querySelectorAll('.tree-card').forEach(function(card, i) {
    card.classList.toggle('card-off', !on[i]);
  });
  document.querySelectorAll('.walk-pick').forEach(function(b, i) {
    b.classList.toggle('is-on', i === idx);
    b.setAttribute('aria-pressed', i === idx ? 'true' : 'false');
  });
  if (w.coords.length > 1) {
    var bb = new maplibregl.LngLatBounds();
    w.coords.forEach(function(c) { bb.extend(c); });
    map.fitBounds(bb, { padding: 70, maxZoom: 15 });
  }
}
var activeWalk = -1;
function showWholeCity() {
  activeWalk = -1;
  setAllWalksFilter(-1);
  drawWalk([]);
  if (pins) { pins.dim(null); }
  document.querySelectorAll('.tree-card').forEach(function(card) {
    card.classList.remove('card-off');
  });
  document.querySelectorAll('.walk-pick').forEach(function(b) {
    b.classList.remove('is-on');
    b.setAttribute('aria-pressed', 'false');
  });
  // The bar goes back to the lead walk too, or deselecting leaves it naming a
  // walk no chip shows as chosen ("Both walks" with nothing selected).
  var w0 = WALKS[0];
  if (w0) {
    routeCoords = w0.coords;
    var go = document.getElementById('route-go');
    if (go) { go.href = w0.url; }
    var lab = document.getElementById('route-label');
    if (lab) { lab.textContent = w0.label; }
    var meta = document.getElementById('route-meta');
    if (meta) { meta.innerHTML = w0.meta; if (window.atPaintUnits) window.atPaintUnits(); }
    var nm = document.querySelector('.route-name');
    if (nm) { nm.textContent = w0.name; nm.hidden = !w0.name; }
  }
  fitHome(700);
}
document.querySelectorAll('.walk-pick').forEach(function(btn) {
  btn.addEventListener('click', function() {
    var idx = parseInt(btn.getAttribute('data-walk'), 10);
    if (idx === activeWalk) { showWholeCity(); } else { selectWalk(idx); }
  });
});
if (WALKS.length === 1 && WALKS[0].coords.length > 1) {
  drawWalk(WALKS[0].coords);
} else if (WALKS.length > 1) {
  drawWalk([]);
}

// THE LOG LIVES IN THE ACCOUNT (2026-09-02). It used to live in
// localStorage under ancienttrees_seen, with the account as a copy merged as
// a union; Hidde ended that: "alles wat wordt opgeslagen, moet op je account
// zijn." visited-sync-js.ts holds this page's copy of the answer in memory
// and writes every tick straight through.
function readSeen() {
  return (window.atVisited ? window.atVisited() : []);
}
function writeSeen(changed, on) {
  if (changed && window.atPushVisited) { window.atPushVisited(changed, on); }
}
window.atPaintPassport = function() { try { paintPassport(); } catch (e) {} };

// The bookmark and the tick on a pin are the one pin set's (tree-pins-js.ts):
// a save or a tick repaints them through atPaintPinFaves and atPaintSeen.
function paintPassport() {
  var seen = readSeen();
  var here = 0;
  markers.forEach(function(m, idx) {
    var got = seen.indexOf(m.id) !== -1;
    if (got) { here++; }
  });
  if (pins) { pins.marks(); }
  var box = document.getElementById('passport');
  if (box) {
    document.getElementById('passport-count').textContent = here;
    box.hidden = here === 0;
    box.classList.toggle('complete', here === markers.length);
    // The line under the count is a link to the collection, in the page's
    // language (Hidde, 2026-10-19). It used to say "N trees in total, across
    // every city" in English on every language.
  }
}

// THE #trees= TRANSFER LINK IS GONE (2026-09-02), along with the button that
// made one. It existed to move a log between devices while the log lived in a
// browser and nothing else; the account does that now, and better. Keeping it
// would mean an unauthenticated url could write into somebody's collection,
// which is the opposite of "everything behind an account". An old link simply
// does nothing, which is the right failure: nobody loses anything, because
// whatever it carried is already in the account it was signed into.
if (location.hash.indexOf('#trees=') === 0) {
  history.replaceState(null, '', location.pathname + location.search);
}

paintPassport();

// The #tree=<id> arrival (wantTree, above), once the pins exist.
// Since 2026-11-26 (step 4 of the one map, lib/one-map.ts) every link to a
// tree on the map lands with that tree's card open, as Google Maps opens a
// shared place: the map flies to it and shows the card a pin tap shows.
function openOnTree(want) {
  for (var ti = 0; ti < markers.length; ti++) {
    if (markers[ti].id === want) {
      var idx = ti, shown = false;
      var show = function() { if (shown) { return; } shown = true; selectTree(idx); };
      map.once('moveend', show);
      setTimeout(show, 2000);
      setActive(idx, true, false, true);
      return true;
    }
  }
  return false;
}
// A tree's card opened by its feature, on every map: /explore's own trees
// (world-js.ts) and, on a city's map, a tree without a page.
function _openFeature(f, animate) {
  var c = f.geometry.coordinates, shown = false;
  function show() {
    if (shown) { return; }
    var card = T.card();
    if (!card) { setTimeout(show, 200); return; }
    shown = true;
    card(f.properties, c);
  }
  var lift = 0;
  try {
    var mr = map.getContainer().getBoundingClientRect();
    var st = window.atSheetTop ? window.atSheetTop() : null;
    if (st !== null && st < mr.bottom) { lift = (mr.bottom - st) / 2; }
  } catch (e) {}
  var z = Math.max(map.getZoom(), 15);
  if (animate) {
    map.once('moveend', show);
    setTimeout(show, 2000);
    map.flyTo({center: c, zoom: z, offset: [0, -lift], duration: 1200});
  } else {
    map.jumpTo({center: c, zoom: z});
    // On a city's map 'load' has often been by the time this runs, and it
    // comes once; so not only that.
    if (map.loaded()) { show(); } else { map.once('load', show); map.once('idle', show); setTimeout(show, 2000); }
  }
  return true;
}
// A tree picked in the search on this map (search-form.ts go(), data-pk
// "tree"): one of this city's opens here; one of another city's opens that
// city's map on it; one no map holds is its page, the row's own link.
function _searchTree(id) {
  if (openOnTree(id)) {
    try { history.replaceState(null, '', location.pathname + location.search + '#tree=' + encodeURIComponent(id)); } catch (e) {}
    return true;
  }
  for (var ni = 0; ni < NEARBY.length; ni++) {
    if (NEARBY[ni].properties.id === id) {
      location.href = '/explore#tree=' + encodeURIComponent(id);
      return true;
    }
  }
  return false;
}
var _placeSearch = window.atMapPlace;
window.atMapPlace = function(kind, key) {
  if (kind === 'tree') { return _searchTree(key); }
  return _placeSearch ? _placeSearch(kind, key) : false;
};
// "Where am I" is the one map's locate button now (atTreeMap), the same
// on every map; the city page's own button went on 2026-11-20.
${v.world ? worldJs() : ""}
`);
}

/** A country or a US state as a place view: every tree of its places as its
 * own, framed on all of them (map_frame widens the frame, map_focus replaces
 * it: Martinique, Tenerife and Hawaii stay on the map, one zoom out away),
 * at most zoom 9. Was countryMapScript (map.ts) until 2026-11-29. */
export function areaMapScript(cities: CountryMapCity[],
                              frame: [[number, number], [number, number]] | undefined,
                              focus: [[number, number], [number, number]] | undefined,
                              oneMap: { explorePath: string; words: CityViewWords }): string {
  const markers: PlaceMarker[] = cities.flatMap((c) => c.markers.map((m) => ({
    id: m.id ?? "", lat: m.lat, lng: m.lng, icon: m.ic, sp: m.sp ?? -1, paid: Boolean(m.paid), pr: m.pr,
  })));
  let home: [[number, number], [number, number]] | null = null;
  if (focus) {
    home = focus;
  } else if (markers.length) {
    const lngs = markers.map((m) => m.lng).concat(frame ? [frame[0][0], frame[1][0]] : []);
    const lats = markers.map((m) => m.lat).concat(frame ? [frame[0][1], frame[1][1]] : []);
    home = [[Math.min(...lngs), Math.min(...lats)], [Math.max(...lngs), Math.max(...lats)]];
  }
  const frameSouth: [number, number] | null = frame ? [frame[0][0], Math.min(frame[0][1], frame[1][1])] : null;
  return mapPageScript({ lang: "en", markers, center: [0, 0], zoom: 3, home, maxZoom: 9, frameSouth, oneMap });
}

/** YOUR OWN MAP, on your own profile.
 *
 * Hidde, 2026-09-02, having put the Polarsteps profile beside ours: "kun je
 * het helemaal gelijk trekken met polarsteps - dat je dus ook een persoonlijke
 * kaart naast je account krijgt met jouw bomen - zoals op de app account
 * pagina." Polarsteps gives half the profile to a world map of where you have
 * been; our own app puts the map above the profile sheet with your trees
 * pinned on it. Both make the same point, which is that a collection is a
 * shape rather than a list.
 *
 * It is the SAME map as everywhere else: the same style, the same wrapper, the
 * same .split skeleton the city and explore pages share, because the one thing
 * this project has learned twice about maps is that a second implementation
 * drifts (CLAUDE.md, one layout for map pages).
 *
 * What differs is where the pins come from. Every other map bakes its features
 * at build time; this one cannot, because whose trees they are is only known
 * once somebody signs in. So it starts empty and profile-js hands it the
 * features through atSetMyTrees() once the account has answered. An empty map
 * is the honest first frame: it is what a collection with nothing in it looks
 * like.
 */
// THE MINE VIEW (2026-11-29, mapPageScript({kind: "mine"})): your own trees
// on the one map, the profile's and the account's.
function mineViewJs(): string {
  return `
// An empty collection opens on the whole world, as Polarsteps' empty map
// does, not on Europe: an Australian with no trees yet saw an empty Europe
// (Hidde, 2026-11-01). The trees, once there, frame themselves (paint()).
if (!atCanMap()) return;
var pending = null;
var pins = null;
// THE ONE MAP (tree-map-js.ts), with the one tree pin: the species drawn on
// it, the tick in the corner on a tree you collected, the bookmark on one you
// saved (it had its own filled-versus-hollow circles until 2026-11-20, Hidde:
// "ik wil gewoon 1 goede"). A pin or a dot shows the tree's card, and the card
// is the tile's own when the grid has it, so your photograph of the tree
// comes with it. A tree only you have may have no page at all: sharing is
// what gives it one, so its card carries the name and place and opens nothing.
var T = atTreeMap({
  bounds: [[-165, -50], [180, 70]], padding: 0, maxZoom: 3,
  source: 'mine',
  iconOf: function(p) { return p.ic || 'broadleaf'; },
  seen: function(p) { return p.got === 1 || Boolean(window.atHasVisited && window.atHasVisited(p.id)); },
  cardFor: function(p) {
    // The grid's own card for this tree, in the lane you are looking at first.
    var id = String(p.id || '').replace(/[^A-Za-z0-9_-]/g, '');
    var q = id.indexOf('own-') === 0
      ? '.saved-list [data-pin-id="' + id + '"], .saved-list [data-id="' + id.slice(4) + '"]'
      : '.saved-list [data-tree-id="' + id + '"]';
    var all = Array.prototype.slice.call(document.querySelectorAll(q));
    var shown = all.filter(function(el) { return el.offsetParent !== null; });
    var el = (shown[0] || all[0]);
    if (!el) { return null; }
    var card = el.closest('.tree-card') || el;
    var a = card.querySelector('a[href]');
    return { el: card, href: a ? a.href : (p.url || null) };
  },
  // Pointing at a tile lights its pin (Airbnb's list).
  listIdOf: function(el) {
    if (!el.closest('.saved-list')) { return null; }
    if (el.hasAttribute('data-pin-id')) { return el.getAttribute('data-pin-id'); }
    if (el.hasAttribute('data-tree-id')) { return el.getAttribute('data-tree-id'); }
    var own = el.getAttribute('data-id');
    return own ? 'own-' + own : null;
  },
  ready: function(p) {
    pins = p;
    if (pending) { pending = null; paint(true); }
  }
});
var map = T.map;

// THE MAP FOLLOWS THE TAB (Hidde, 2026-11-20: "als je op de Collected-pagina
// zit, zie je de Collected-bomen op je kaart, en als je op de Want to Visit
// bent, zie je de Want to Visit"): Collected draws the trees you collected and
// the ones you added; Want to visit draws the trees you saved. AllTrails'
// lists do the same: the map shows what the list shows. The app's profile map
// follows its lane too (data/map-parity.json).
var ALL_MINE = [];
var firstPaint = true;
function laneNow() {
  var w = document.getElementById('lane-saved');
  return w && w.classList.contains('on') ? 'saved' : 'mine';
}
function shownNow() {
  var l = laneNow();
  return ALL_MINE.filter(function(f) { return l === 'saved' ? f.properties.saved === 1 : f.properties.got === 1; });
}
document.addEventListener('click', function(e) {
  if (!e.target.closest || !e.target.closest('#lane-mine, #lane-saved')) { return; }
  // After the page's own handler has switched the tab. The map keeps its
  // frame: it is made once, when your trees first arrive, never again on a
  // lane change, as in both apps (Hidde, 2026-11-17: the map jumping from Asia
  // to Norway was the thing to stop).
  setTimeout(function() { if (pins) { paint(false); } }, 0);
});

function paint(frame) {
  var features = shownNow();
  pins.setData(features);
  // Back from a tree page, the place kept in the address wins, once.
  var keep = firstPaint && T.fromAddress;
  firstPaint = false;
  if (!frame || !features.length || keep) { return; }
  // Frame the whole collection. One tree gets a city-level zoom rather than
  // a bounding box of nothing.
  var b = new maplibregl.LngLatBounds();
  features.forEach(function(f) { b.extend(f.geometry.coordinates); });
  if (features.length === 1) { map.easeTo({ center: features[0].geometry.coordinates, zoom: 12 }); }
  else { map.fitBounds(b, { padding: 70, maxZoom: 12, duration: 700 }); }
}

// Called by profile-js once the account has said which trees are yours. It
// may arrive before or after the style loads, so both orders work.
window.atSetMyTrees = function(features) {
  ALL_MINE = features || [];
  if (pins) { paint(true); } else { pending = true; }
};
`;
}
