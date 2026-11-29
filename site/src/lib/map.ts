// Ported from map_head()/country_map_script()/single_pin_script(),
// build_site.py:1199-1230ish, 4045-4101. Raw <script>/<link> tags loading
// MapLibre from a CDN, matching the current site exactly rather than going
// through the bundled npm package (see site-config.ts's note on MAPLIBRE_JS).
import {MAPLIBRE_JS, MAPLIBRE_CSS, MAP_STYLE, MAP_CREDIT} from "./site-config";
import { mapCardJs } from "./map-card-js";
import { treePinsJs } from "./tree-pins-js";
import { treeMapJs } from "./tree-map-js";

/** MapLibre, loaded without blocking the page.
 *
 * Until 2026-08-09 every page with a map carried a plain
 * `<script src="unpkg.com/maplibre-gl...">`, which stops the parser dead
 * while a few hundred kilobytes come down from a host that is not ours, on a
 * fresh DNS lookup and TLS handshake. Our own server answers in 33 to 158
 * milliseconds, so that download was most of what a visitor waited for, and
 * 72 percent of our search clicks arrive on a phone.
 *
 * `defer` fixes it without changing behaviour: the browser fetches in
 * parallel, executes after parsing, and deferred external scripts run in
 * document order strictly before DOMContentLoaded. So the init below, moved
 * into a DOMContentLoaded listener, is guaranteed to find `maplibregl`
 * defined. That guarantee is the whole reason this is a wrapper rather than
 * an IntersectionObserver: lazy-until-visible would be faster still and
 * would also stop the map ever building in a headless render, which is what
 * the smoke test checks. */
/** The five seconds (2026-09-12, Hidde: "does it need to be visible, is rather
 * not show it"). It does need to be reachable and it does not need to be read.
 * The OSMF attribution guideline of 2021-06-25 allows a credit to collapse
 * "automatically on map interaction such as panning, clicking, or zooming" or
 * "automatically after five seconds", on one condition: "If the attribution has
 * been collapsed, the user must still be able to find the licence information
 * if they look for it, for example from an '(i)' button in the corner of the
 * map." MapLibre already does the first half on a touch; a visitor who never
 * touches the map was left reading a band across the top forever.
 *
 * So: five seconds, then it is a 24 point (i) and nothing else. That is the
 * floor rather than a preference. OpenFreeMap's own terms say plainly
 * "Attribution is required", and the guideline's collapsed state still wants
 * the (i) there, so it cannot go altogether. */
const COLLAPSE_ATTRIBUTION = `
setTimeout(function () {
  var list = document.querySelectorAll('.maplibregl-ctrl-attrib');
  for (var i = 0; i < list.length; i++) {
    list[i].classList.remove('maplibregl-compact-show');
    if (list[i].tagName === 'DETAILS') { list[i].open = false; }
  }
}, 5000);`;


/** WHICH PINS SHOW: THE AIRBNB WAY, ON EVERY MAP (Hidde, 2026-10-24: "doe de
 *  Airbnb-manier overal: volledige pins voor wat past, kleine stippen voor de
 *  rest, nooit bubbels, een tik opent altijd de boom. Web en app.").
 *
 *  Looked at the same day (CONVENTIONS.md, "How close two pins have to be"):
 *  Airbnb never piles listings into a counted bubble at any zoom. It draws
 *  a ranked handful of full pins, small unlabelled dots for the rest, and
 *  zooming in draws more; a tap always opens a listing and nothing zooms for
 *  you. Google Maps draws every result pin, overlapping where it must, no
 *  counts. The counted bubbles this replaced (2026-10-04 to 10-24) were
 *  MapKit's and the web clustering libraries' default, and Hidde's verdict on
 *  them: "je wil ook niet nodeloos bubbels openklikken en je wil trouwens ook
 *  niet dat je altijd inzoomt bij bubbels klikken."
 *
 *  So every map draws every tree, and the only question is which get the
 *  full pin: a tree with a photograph before one without, then the one more
 *  readers saved (`pr` on the feature, pinPriority(); Airbnb ranks by what
 *  you are likely to book, we rank by what is worth the walk), then our own
 *  order, and a pin that would collide
 *  with one already placed is drawn as a dot instead. PIN_DISTANCE is the
 *  collision rule, centre to centre, the same 40 the app uses (TreeMap.swift,
 *  pinDistance) and supercluster's own default. Every map places them the
 *  same way since 2026-11-20 (tree-pins-js.ts, the one tree pin); until then
 *  the circle-pin maps used MapLibre's symbol collision and the city map its
 *  own pass over DOM pins. The one bubble left is a same-spot stack, below.
 *  qa: check_every_map_shows_pins_the_same_way(). */
export const PIN_DISTANCE = 40;

/** WHICH TREE GETS THE FULL PIN where two collide, as a sort key, lower
 *  first: a photograph before none, and among equals the tree more readers
 *  saved to Want to go (Hidde, 2026-10-24: "i think photo and likes are the
 *  best way"; saves from data/tree-saves.json, lib/saves.ts). The app's
 *  TreeMap.swift pinPriority is the same arithmetic; qa holds the two equal.
 *  Kept small so a feature carries one short number. */
export function pinPriority(hasPhoto: boolean, saves: number): number {
  return (hasPhoto ? 0 : 100000) - Math.min(Math.max(0, Math.round(saves)), 99999);
}

/** ZOOMED OUT, THE AIRBNB SPLIT (Hidde, 2026-11-03, design B, after "dit
 *  voelt gewoon incompleet" about an even spread of dots). Airbnb's map shows
 *  a few full pins for the listings most likely to be booked and "smaller
 *  ovals without price" (mini-pins) for the next tier, each at its real
 *  place, and nothing for the rest (airbnb.tech, "Improving Search Ranking
 *  for Maps"). Below FAR_ZOOM ours does the same: full pins at least
 *  FAR_PIN_DISTANCE apart, a mini pin for half the photographed trees, the
 *  rest left out; from FAR_ZOOM in, every tree as before. The half is fixed
 *  per tree (its id), so the same trees stand there every visit. Decided here
 *  only: the web maps read `mn` off each point, the app reads `mini` from the
 *  feed (app-feed.ts). */
export const FAR_ZOOM = 6.5;
export const FAR_PIN_DISTANCE = 90;
export const MINI_RADIUS = 3;
export function miniPin(id: string, hasPhoto: boolean): boolean {
  if (!hasPhoto) return false;
  let sum = 0;
  for (const ch of id) sum += ch.codePointAt(0) ?? 0;
  return sum % 2 === 0;
}
/** ONE WORLD ON EVERY MAP (Hidde, 2026-07-29: "ik hoef niet 2 werelden te
 *  zien"; again 2026-11-03, after the city map could be zoomed out to several
 *  worlds). Every maplibregl.Map on the site takes ONE_WORLD: no world copies,
 *  and a zoom floor at which one world still fills a phone. The app's
 *  TreeMap.swift worldMinZoom is the same number; qa holds the two equal
 *  (check_every_map_shows_one_world()). */
export const WORLD_MIN_ZOOM = 1.5;
export const ONE_WORLD = `renderWorldCopies: false, minZoom: ${WORLD_MIN_ZOOM}`;

/** THE ONE PIN, WEB AND APP (Hidde, 2026-11-20: "B, de app-pin", then
 *  "maken we hier gelijk ook 1 component van?"). Two codebases cannot share
 *  one drawing, so they share its numbers: the website draws the pin from
 *  these (tree-pins-js.ts writes its CSS from them) and qa
 *  check_every_map_shows_pins_the_same_way() refuses a push where
 *  TreeMap.swift draws a different one. The app's pin, measured that day: a
 *  moss disc (UIColor 0.20/0.35/0.20) 34 across in a 3pt white ring, the
 *  species in white at 20, 1.5 times the size when chosen; a dot is a moss
 *  disc of radius 4 in a 1.5 white ring. */
export const PIN_SPEC = {
  fill: "#335933",
  ring: "#ffffff",
  size: 34,
  ringWidth: 3,
  glyph: 20,
  chosenScale: 1.5,
  dotRadius: 4,
  dotRing: 1.5,
} as const;

/** The same-spot stack's bubble (CONVENTIONS.md 2026-10-15), 26px plus ring,
 *  the app's stackPin at 32 points. */
export const STACK_RADIUS = 13;
/** From this zoom a same-spot stack is its bubble; below it the stack is one
 *  ordinary pin, because below it two pins a street apart would overlap
 *  anyway and the bubble would read as the clustering we no longer do. The
 *  same number as the app's stackZoom (TreeMap.swift). */
export const STACK_ZOOM = 14;

/** TREES ON ONE SPOT, on every map (Hidde, 2026-10-15: "map interaction need
 *  to stay consistent so do everywhere"). The city map and the app do it
 *  first (spreadStack() in city-map-script.ts, MapLayers.spread in
 *  TreeMap.swift); this is the same behaviour for maps that draw trees as
 *  circles in a GeoJSON source: /explore, the country maps, My trees.
 *
 *  Trees on one coordinate drew one dot over the other with only the top one
 *  reachable, and no zoom parts them.
 *  So before the data goes in, atMarkPiles() gives every feature a `pile`:
 *  0 alone, n on the one feature that stands for a pile of n, -1 on the rest.
 *  The tree layer draws pile 0 only; atPileLayers() adds a bubble (the
 *  cluster's own) for the rest. A tap flies to zoom 17 on the spot and the
 *  dots spring apart round it on thin legs, Leaflet's spiderfy; a dot opens
 *  its tree through `open`; a tap on the map or your own zoom folds them.
 *  Clusters still count every tree, hidden ones included.
 *  CONVENTIONS.md, "Two trees on exactly the same spot". */
export const PILES_JS = `
// The piles as the DATA has them. Never read back from the map: a feature
// from the map's tiles has its coordinate rounded to the tile grid, so it no
// longer matches its own spot (the app's first tap only zoomed because of
// this, 2026-10-15).
var atPiles = [];
function atPileKey(c) { return c[1].toFixed(5) + ',' + c[0].toFixed(5); }
function atMarkPiles(features) {
  var by = {};
  features.forEach(function(f) {
    var c = f.geometry && f.geometry.coordinates;
    if (!c || c[0] == null || c[1] == null) { return; }
    var k = atPileKey(c);
    (by[k] = by[k] || []).push(f);
  });
  atPiles = [];
  Object.keys(by).forEach(function(k) {
    var g = by[k];
    g.forEach(function(f, i) { f.properties.pile = g.length < 2 ? 0 : (i === 0 ? g.length : -1); f.properties.pk = k; });
    if (g.length > 1) { atPiles.push({c: g[0].geometry.coordinates.slice(), fs: g}); }
  });
  return features;
}
// pinEl(feature), when given, makes the full pin a spread stack fans out
// (tree-pins-js.ts: the one tree pin), on legs that stop at the pin's edge;
// without it the fan is of dots.
function atPileLayers(map, source, treeLayer, open, hollow, pinEl) {
  var pileOnly = ['all', ['!', ['has', 'point_count']], ['>=', ['coalesce', ['get', 'pile'], 0], 2]];
  if (map.getLayer(treeLayer)) {
    map.setFilter(treeLayer, ['all', ['!', ['has', 'point_count']], ['==', ['coalesce', ['get', 'pile'], 0], 0]]);
  }
  // The bubble only from STACK_ZOOM; below it the stack is one ordinary pin
  // (tree-pins-js.ts draws the pile's first tree there).
  map.addLayer({id: treeLayer + '-pile', type: 'circle', source: source, filter: pileOnly, minzoom: ${STACK_ZOOM},
    paint: {'circle-color': '#4A6B2A', 'circle-opacity': 0.92, 'circle-radius': ${STACK_RADIUS},
            'circle-stroke-width': 2, 'circle-stroke-color': '#F6F2E9'}});
  map.addLayer({id: treeLayer + '-pile-n', type: 'symbol', source: source, filter: pileOnly, minzoom: ${STACK_ZOOM},
    layout: {'text-field': ['to-string', ['get', 'pile']], 'text-font': ['Noto Sans Regular'],
             'text-size': 12, 'text-allow-overlap': true},
    paint: {'text-color': '#F6F2E9'}});
  var spread = [], tapAt = 0;
  // The bubble is a map layer, so while its pile is spread it is filtered out.
  function showBubbles(except) {
    var f = except ? ['all', pileOnly, ['!=', ['get', 'pk'], except]] : pileOnly;
    map.setFilter(treeLayer + '-pile', f);
    map.setFilter(treeLayer + '-pile-n', f);
  }
  function fold() {
    if (!spread.length) { return; }
    spread.forEach(function(m) { m.remove(); });
    spread = [];
    showBubbles(null);
  }
  function fan(pile) {
    fold();
    var c = pile.c, g = pile.fs, n = g.length;
    // Full pins stand further out than dots, and their legs stop at the pin's
    // edge (17 is half a pin), as the city map's spread always did.
    var R = pinEl ? (n <= 2 ? 36 : 44) : (n <= 2 ? 24 : 30), edge = pinEl ? 17 : 9;
    showBubbles(atPileKey(c));
    var legs = document.createElement('div');
    legs.className = 'stack-legs-host';
    var html = '<i class="stack-dot"></i>';
    var made = [];
    g.forEach(function(f, i) {
      var a = n === 2 ? Math.PI * i : -Math.PI / 2 + i * 2 * Math.PI / n;
      html += '<i class="stack-leg" style="width:' + (R - edge) + 'px;transform:rotate(' + (a * 180 / Math.PI) + 'deg)"></i>';
      var d;
      if (pinEl) {
        d = pinEl(f);
        d.setAttribute('role', 'button');
        d.tabIndex = 0;
      } else {
        d = document.createElement('button');
        d.type = 'button';
        d.className = 'pile-dot' + (hollow && hollow(f.properties) ? ' pile-dot--hollow' : '');
      }
      made.push(d);
      if (f.properties.name) { d.setAttribute('aria-label', f.properties.name); d.title = f.properties.name; }
      d.addEventListener('click', function(e) {
        e.stopPropagation(); tapAt = Date.now();
        if (pinEl) { made.forEach(function(x) { x.classList.toggle('active', x === d); }); }
        open(f.properties, c);
      });
      spread.push(new maplibregl.Marker({element: d, offset: [Math.round(R * Math.cos(a)), Math.round(R * Math.sin(a))]})
        .setLngLat(c).addTo(map));
    });
    legs.innerHTML = html;
    spread.unshift(new maplibregl.Marker({element: legs}).setLngLat(c).addTo(map));
  }
  map.on('click', treeLayer + '-pile', function(e) {
    tapAt = Date.now();
    // The nearest pile on screen to the tap: the bubble was drawn there.
    var best = null, bestD = 30 * 30;
    atPiles.forEach(function(p) {
      var q = map.project(p.c), dx = q.x - e.point.x, dy = q.y - e.point.y;
      if (dx * dx + dy * dy < bestD) { bestD = dx * dx + dy * dy; best = p; }
    });
    if (!best) { return; }
    if (map.getZoom() >= 16.5) { fan(best); return; }
    map.easeTo({center: best.c, zoom: 17, duration: 900});
    setTimeout(function() { fan(best); }, 950);
  });
  map.on('click', function() { if (Date.now() - tapAt > 400) { fold(); } });
  map.on('zoomstart', function(e) { if (e.originalEvent) { fold(); } });
  map.on('mouseenter', treeLayer + '-pile', function() { map.getCanvas().style.cursor = 'pointer'; });
  map.on('mouseleave', treeLayer + '-pile', function() { map.getCanvas().style.cursor = ''; });
}`;

export function mapScript(body: string): string {
  return `\n<script defer src="${MAPLIBRE_JS}"></script>\n<script>\n` +
    `document.addEventListener("DOMContentLoaded", function () {\n${CAN_MAP_JS}\n${body}\n${COLLAPSE_ATTRIBUTION}\n});\n</script>\n`;
}

/** Whether this browser can draw a MapLibre map at all. Without WebGL the
 * Map constructor throws "Failed to initialize WebGL", which stopped every
 * line after it: on a tree page, Back, Take me there and Show us where it is
 * (web_errors, 2026-11-04, Chrome 149 on a tree page). Every map is created
 * behind atCanMap(); a page without one keeps everything else working and
 * its map box simply stays empty, as it did before. Asked once per page.
 * The library itself is asked first: a script that never arrived (a dropped
 * connection) or that the browser cannot parse (Chrome 75) leaves no
 * maplibregl, and the first use of it stopped the page the same way
 * (web_errors, 2026-11-10 and 11-11, /hong-kong, /assen, a Waremme tree). */
export const CAN_MAP_JS = `
function atCanMap() {
  if (atCanMap.v === undefined) {
    try {
      var c = document.createElement('canvas');
      atCanMap.v = !!(window.maplibregl && window.WebGLRenderingContext &&
        (c.getContext('webgl2') || c.getContext('webgl') || c.getContext('experimental-webgl')));
    } catch (e) { atCanMap.v = false; }
  }
  return atCanMap.v;
}
`;

/** MapLibre's stylesheet. The `preconnect` to unpkg.com that used to sit here
 * went with the vendoring on 2026-08-16 (see site-config.ts): warming a
 * connection to a host we no longer call is a wasted DNS lookup, and our own
 * origin is already connected.
 * The street tiles come from tiles.openfreemap.org three hops into the load
 * (our style, then its TileJSON, then the tiles), so that connection is warmed
 * here, once, for every map page (2026-11-04: about 100 ms on a cold visit on
 * broadband, more on a phone). `crossorigin` because MapLibre fetches in CORS
 * mode without credentials; a preconnect of the other kind is not reused. */
export function mapHead(): string {
  return `<link rel="preconnect" href="https://tiles.openfreemap.org" crossorigin>`
    + `<link rel="stylesheet" href="${MAPLIBRE_CSS}">`;
}

/** A single-pin map: the tree page's own map, ported from
 * single_pin_script(), build_site.py:1203-1219. */
export function singlePinScript(lat: number, lng: number): string {
  return mapScript(`
if (!atCanMap()) return;
var map = new maplibregl.Map({
  container: 'map', style: '${MAP_STYLE}',
  center: [${lng}, ${lat}], zoom: 14.5, scrollZoom: false, ${ONE_WORLD},
  attributionControl: false
});
map.addControl(new maplibregl.AttributionControl({compact: true, customAttribution: ${JSON.stringify(MAP_CREDIT)}}), 'top-left');
map.addControl(new maplibregl.NavigationControl());
map.on('load', function() { map.resize(); });
var el = document.createElement('div');
// A dot, not a numbered pill. There is exactly one pin on this map, so a "1"
// on it was never telling anybody anything.
el.className = 'pin pin-dot';
new maplibregl.Marker({ element: el }).setLngLat([${lng}, ${lat}]).addTo(map);
`);
}

export interface CountryMapCity {
  slug: string;
  city: string;
  count: number;
  /** pinPriority(): which tree gets the full pin first. sp: index into
   *  /api/map-species.json (mapSpecies()), paid: behind a ticket; both only
   *  for the filter row. */
  markers: { lat: number; lng: number; url?: string; pr?: number; id?: string; sp?: number; paid?: boolean;
             /** The drawing on its pin (species-icons.ts speciesIconKey). */
             ic?: string }[];
}

// The country and state map (countryMapScript) is a place view of the one
// map page script since 2026-11-29: areaMapScript in map-page-script.ts.

export interface ExploreTreeFeature {
  type: "Feature";
  // Nullable to match Python: a tree with no recorded location still
  // serializes ([None, None] -> [null, null]) rather than crashing the
  // build, exactly like the unfiltered-trees quirk in search-index.json.
  geometry: { type: "Point"; coordinates: [number | null, number | null] };
  properties: {
    id: string; name: string; url: string; cs: string; city: string; age: string; now: 0 | 1;
    /** Behind a ticket. The filter hides these; 241 of 3,055 trees. */
    paid?: 0 | 1;
    /** pinPriority(): which tree gets the full pin where two collide. */
    pr?: number;
    /** miniPin(): drawn as a mini pin when zoomed out. */
    mn: 0 | 1;
    /** Index into the species list the page ships beside the features. An
     *  index rather than the name, because 3,055 copies of "Pedunculate Oak"
     *  is 45KB of the same twelve words. */
    sp?: number;
    /** Its place in its own city's Highlights (lib/highlights.ts), 0 first:
     *  the feed's highlight_rank, so the list under the map orders them the
     *  way the city page and the app do. Only on a highlight. */
    hl?: number;
    /** The short age (age-short.ts), the second half of the row's meta line. */
    as?: string;
  };
}

/** How many rows the list under the explore map draws before it says to
 *  zoom in. The ten city cards it replaced were a cap of the same kind. */
export const EXPLORE_LIST_MAX = 30;

/** What the explore list needs beside the features: per city its name in the
 *  page's language, country and page (empty when it has none), per country
 *  its page, the species silhouettes once and a key per species index, and
 *  the words. */
export interface ExploreListData {
  /** a: somebody already looks after the place (placeHasAmbassador), so its
   *  box asks for "an" ambassador rather than "the". */
  places: Record<string, { n: string; k: string; h: string; a?: number }>;
  countries: Record<string, string>;
  /** A country's intro for the place head when it is searched (English
   *  pages only; data/countries, the country page's own words). */
  intros?: Record<string, string>;
  icons: Record<string, string>;
  speciesIcon: string[];
}
export interface ExploreCityRow {
  city: string;
  url: string;
  country: string;
  n: number;
  lat: number;
  lng: number;
  ph: string | null;
  rank: number;
}

// The /explore world map (exploreMapScript) is the one map page script's
// world view since 2026-11-29: map-page-script.ts with world-js.ts.

/** "the Netherlands" in a sentence, "The Netherlands" at its start. */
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
export function myTreesMapScript(): string {
  return mapScript(`${PILES_JS}${mapCardJs()}${treePinsJs()}${treeMapJs()}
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
`);
}

export function countryName(intro: { country: string; article?: string }, capital = false): string {
  const art = intro.article;
  if (!art) return intro.country;
  const displayArt = capital ? art.charAt(0).toUpperCase() + art.slice(1) : art;
  return `${displayArt} ${intro.country}`;
}
