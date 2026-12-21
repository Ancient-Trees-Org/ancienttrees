// THE ONE MAP'S WORLD VIEW: what /explore adds to the one map page script
// (map-page-script.ts, 2026-11-29: "dit is de hele reden dat ik naar 1
// kaartscript wil"). /explore is the one map with no place of its own: its
// panel is the trees in view from the start (city-view-js.ts, view-list-js.ts),
// its pins every tree. What only the world view does lives here, moved word
// for word out of exploreMapScript (map.ts), which is gone:
//
//   - where it opens: the address, else the visitor's timezone, no prompt;
//   - #near (the search's "Trees near me"), #@lat,lng,Name (a town we hold no
//     tree for), #country=Name (a country picked in a search elsewhere);
//   - a searched country holds the map and its head until you move the map
//     (Airbnb), the head written by the one title function (place-head.ts);
//   - a tree picked in the search, or #tree=<id>, opens its card here;
//   - the register layer (official registers, grey rings from zoom 8).
//
// Text inside the script's body after city-view-js.ts: it reads map, T, pins,
// DATA, PLACES, COUNTRIES, INTROS, WORDS, FOCUS, PLACE, applyCityFilters and
// atFlyToCity from there.
import { firstTreeJs } from "./first-tree-js";

export function worldJs(lang = "en"): string {
  return `
// ---- THE WORLD VIEW (world-js.ts) ----
var _geo = T.geo;
${firstTreeJs(lang)}
// Arriving from the search field's "Trees near me" row (#near) triggers the
// locate control once the map is ready, so that row does what it says
// instead of merely opening the map. The permission prompt still belongs to
// the browser and only appears because the visitor asked for it. On /explore
// itself the row only changes the hash, so a hashchange triggers it too
// (Hidde, 2026-10-12: "er gebeurt niks").
function _nearFromHash() {
  if (location.hash !== '#near') { return; }
  _firstLoad(); _firstIfRefused();
  if (map.loaded()) { _geo.trigger(); }
  else { map.once('load', function() { setTimeout(function() { _geo.trigger(); }, 300); }); }
  try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
}
_nearFromHash();
window.addEventListener('hashchange', _nearFromHash);
// Open where the visitor is, without asking for anything (Hidde,
// 2026-07-30). The browser's own timezone gives a region for free: no
// permission prompt, no IP lookup, no third-party service, nothing stored.
// The locate button is still there for an exact fix.
var REGIONS = {
  'Europe/Amsterdam': [4.9, 52.37], 'Europe/Brussels': [4.35, 50.85],
  'Europe/London': [-0.13, 51.51], 'Europe/Dublin': [-6.26, 53.35],
  'Europe/Lisbon': [-9.14, 38.72], 'Europe/Madrid': [-3.7, 40.42],
  'Europe/Paris': [2.35, 48.86], 'Europe/Berlin': [13.4, 52.52],
  'Europe/Rome': [12.5, 41.9], 'Europe/Vienna': [16.37, 48.21],
  'Europe/Prague': [14.42, 50.09], 'Europe/Athens': [23.73, 37.98],
  'Europe/Warsaw': [21.01, 52.23], 'Europe/Istanbul': [28.98, 41.01],
  'Asia/Tokyo': [139.69, 35.69], 'Asia/Singapore': [103.82, 1.35],
  'Asia/Bangkok': [100.5, 13.75], 'America/New_York': [-74.0, 40.71],
  'Atlantic/Reykjavik': [-21.9, 64.15]
};
// The place kept in the address wins over the timezone guess (atTreeMap
// read it already: back from a tree page lands where you were).
// A place in the address (#country=, #@town, #tree=, #near) is where it
// opens, so the guess never shows first (Hidde, 2026-12-07: Australia from
// the search sat on Amsterdam, "No trees mapped here yet", for seconds).
if (!T.fromAddress && !/^#(country=|@|tree=|near$)/.test(location.hash)) {
  try {
    var tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
    if (REGIONS[tz]) { map.jumpTo({center: REGIONS[tz], zoom: 9}); }
    else if (tz && tz.indexOf('Europe/') === 0) { map.jumpTo({center: [10, 50], zoom: 4}); }
  } catch (e) {}
}
// Arriving from a town in the search that we hold no tree for
// (#@lat,lng,Name, search-form.ts): the map opens on that town, at the zoom a
// town fills (a county or a country says its own, #@lat,lng,9z,Name), and the list asks for its first tree under its name. Read after
// the timezone guess so the town wins. On a phone the town goes in the middle
// of what the sheet leaves visible.
function _goPlace() {
  var lift = 0;
  try {
    var mr = map.getContainer().getBoundingClientRect();
    var st = window.atSheetTop ? window.atSheetTop() : null;
    if (st !== null && st < mr.bottom) { lift = (mr.bottom - st) / 2; }
  } catch (e) {}
  map.easeTo({center: [PLACE.lng, PLACE.lat], zoom: PLACE.zoom || 11, offset: [0, -lift], duration: 0});
}
function _placeFromHash() {
  var m = /^#@(-?[0-9.]+),(-?[0-9.]+),?(?:([0-9]+)z,)?(.*)$/.exec(location.hash);
  if (!m) { return; }
  var name = '';
  try { name = decodeURIComponent(m[4] || ''); } catch (e) {}
  PLACE = {lat: parseFloat(m[1]), lng: parseFloat(m[2]), zoom: m[3] ? +m[3] : 0, name: name};
  _goPlace();
  requestAnimationFrame(_goPlace);
  try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
}
_placeFromHash();
window.addEventListener('hashchange', _placeFromHash);
// The head of the panel says the searched country, as a country page's head
// does ("Ancient Trees in <em>Greece</em>"), while the search holds, and the
// map's own head again when it ends (Hidde, 2026-11-22). The title through
// atPlaceTitle (place-head.ts), the one function every head is written with.
function _headFor(name) {
  var h1 = document.getElementById('ex-h1');
  if (!h1) { return; }
  var crumbs = document.getElementById('ex-crumbs');
  var eb = document.getElementById('ex-eyebrow');
  var intro = document.getElementById('ex-intro');
  var lede = intro && intro.querySelector('.lede');
  var share = h1.parentNode.querySelector('.send-btn');
  if (_headFor.world === undefined) {
    _headFor.world = { title: h1.innerHTML, eb: eb ? eb.textContent : '', crumbs: crumbs ? crumbs.innerHTML : '',
      lede: lede ? lede.textContent : '',
      url: share ? share.getAttribute('data-share-url') : '', share: share ? share.getAttribute('data-share-title') : '' };
  }
  var W = _headFor.world;
  if (!name) {
    h1.innerHTML = W.title;
    if (eb) { eb.textContent = W.eb; eb.hidden = !W.eb; }
    if (crumbs) { crumbs.innerHTML = W.crumbs; }
    if (lede) { lede.textContent = W.lede; intro.classList.add('is-open'); }
    if (share) { share.setAttribute('data-share-url', W.url); share.setAttribute('data-share-title', W.share); }
    return;
  }
  // On a translated map the country in that language, on its own: 'Alte Baeume
  // in' before Schweiz, USA or Niederlande would need its article.
  var own = COUNTRY_NAMES[name], shown = own || name;
  h1.innerHTML = atPlaceTitle(own ? '{c}' : String(WORDS.headIn), shown);
  if (eb) {
    var n = 0;
    DATA.features.forEach(function(f) { var pl = PLACES[f.properties.cs]; if (pl && pl.k === name) { n++; } });
    var tpl = W.eb.replace(/\\d[\\d.,\\u00a0\\u202f ]*\\d|\\d/, '{n}');
    var num = n;
    try { num = n.toLocaleString(document.documentElement.lang || 'en'); } catch (e) {}
    eb.textContent = n === 1 ? WORDS.all.one : tpl.indexOf('{n}') < 0 ? '' : tpl.replace('{n}', num);
    eb.hidden = !n || !eb.textContent;
  }
  // Home, then the country: the city page's crumbs one step up.
  var nav = crumbs && crumbs.querySelector('nav');
  var first = nav && nav.querySelector('a');
  if (nav && first) { nav.innerHTML = atPlaceCrumbs([[first.textContent, first.getAttribute('href')], [shown, null]]); }
  // The country page's own intro where there is one, clamped with Read more.
  if (lede) {
    if (INTROS[name]) { lede.textContent = INTROS[name]; intro.classList.remove('is-open'); }
    else { lede.textContent = W.lede; intro.classList.add('is-open'); }
  }
  if (share) {
    share.setAttribute('data-share-url', COUNTRIES[name] ? location.origin + COUNTRIES[name] :
      location.origin + location.pathname + '#country=' + encodeURIComponent(name));
    share.setAttribute('data-share-title', own || String(WORDS.headIn).replace('{c}', name));
  }
}
// A place picked in the search on this map moves this map (Hidde, 2026-11-01:
// "als je op de kaart naar griekenland zoekt ... niet in de kaart blijft").
// Airbnb's search on its map, and our app's (MapTab.swift, case .country): a
// country's spread in view, never its page. A city flies to its page
// (fly-to-city-js.ts), a tree opens its card here. Returns false for a place
// this map holds no tree of, and the search then navigates.
var _viewPlaceSearch = window.atMapPlace;
window.atMapPlace = function(kind, key) {
  if (kind === 'city') { return _viewPlaceSearch ? _viewPlaceSearch(kind, key) : false; }
  if (kind === 'tree') { return _openTree(key, true); }
  if (kind !== 'country') { return false; }
  var lngs = [], lats = [];
  DATA.features.forEach(function(f) {
    var pl = PLACES[f.properties.cs], c = f.geometry.coordinates;
    if (pl && pl.k === key && c[0] !== null && c[1] !== null) { lngs.push(c[0]); lats.push(c[1]); }
  });
  var n = lngs.length;
  if (!n) { return false; }
  _headFor(key);
  // The searched place leads the list under the map until the search ends
  // (Hidde, 2026-11-06; the Airbnb rule, the search holds while you drag).
  FOCUS = {kind: 'country', key: key};
  applyCityFilters();
  // The middle 96 percent of its trees, as the app frames a place, so one
  // tree overseas does not pull the view across an ocean (France's in the
  // Caribbean framed the whole Atlantic, 2026-11-06).
  lngs.sort(function(a, z) { return a - z; }); lats.sort(function(a, z) { return a - z; });
  var lo = Math.floor((n - 1) * 0.02), hi = Math.ceil((n - 1) * 0.98);
  var b = new maplibregl.LngLatBounds([lngs[lo], lats[lo]], [lngs[hi], lats[hi]]);
  var lift = 0;
  try {
    var mr = map.getContainer().getBoundingClientRect();
    var st = window.atSheetTop ? window.atSheetTop() : null;
    if (st !== null && st < mr.bottom) { lift = Math.min(mr.bottom - st, mr.height * 0.6); }
  } catch (e) {}
  // Its name on the map above the pins while the search holds
  // (map-page-script.ts atPlaceLabel; Airbnb's place label).
  // With one tree the middle is its pin, so the name stands above it
  // (Guadeloupe, 2026-12-21).
  atPlaceLabel(COUNTRY_NAMES[key] || key, b.getCenter(), true, n === 1 ? 32 : 0);
  var fit = { padding: {top: 100, left: 40, right: 40, bottom: 40 + lift}, maxZoom: 9 };
  _searchFit = true;
  // Before the map has loaded an animation waits for it (seconds on a
  // phone), so the camera is put on the country at once instead.
  if (!map.loaded()) {
    var cam = null;
    try { cam = map.cameraForBounds(b, fit); } catch (e) {}
    if (cam) { map.jumpTo(cam); } else { map.jumpTo({center: b.getCenter(), zoom: 3}); }
    _searchFit = false;
    return true;
  }
  fit.duration = 900;
  map.fitBounds(b, fit);
  return true;
};
// A country picked in the search anywhere else lands here (#country=Greece,
// search-form.ts), Airbnb's search, which always lands on its map (Hidde,
// 2026-11-01). Read after the timezone guess so the country wins.
function _countryFromHash() {
  var m = /^#country=(.+)$/.exec(location.hash);
  if (!m) { return; }
  var name = '';
  try { name = decodeURIComponent(m[1]); } catch (e) { return; }
  window.atMapPlace('country', name);
  // Once more on the next frame, when the sheet has said where its top is,
  // and once the map has loaded, when its container has its final size.
  requestAnimationFrame(function() { window.atMapPlace('country', name); });
  if (!map.loaded()) { map.once('load', function() { window.atMapPlace('country', name); }); }
  try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
}
_countryFromHash();
window.addEventListener('hashchange', _countryFromHash);
// A LINK TO A TREE ON THE MAP opens that tree's card (step 4 of the one map,
// Hidde 2026-11-26; lib/one-map.ts): #tree=<id>, from a one-tree place's
// "bigger map" and from a tree picked in this map's search. Google Maps'
// shared place: the map flies to it and the card a pin tap shows is open.
function _openTree(id, animate) {
  var f = null;
  for (var i = 0; i < DATA.features.length; i++) {
    if (DATA.features[i].properties.id === id) { f = DATA.features[i]; break; }
  }
  if (!f || f.geometry.coordinates[0] === null) { return false; }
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
    if (map.loaded()) { show(); } else { map.once('load', show); }
  }
  return true;
}
(function() {
  var m = /^#tree=(.+)$/.exec(location.hash);
  if (!m) { return; }
  var id = '';
  try { id = decodeURIComponent(m[1]); } catch (e) { return; }
  _openTree(id, false);
})();
// THE REGISTER LAYER: officially designated trees from a government
// register, not our own research. Visually quieter than our trees on purpose
// (small, hollow, grey) so the two read as different kinds of thing. Fetched
// rather than inlined (thousands of them), and only from zoom 8: a grey haze
// over Europe at world zoom tells nobody anything.
function _registers() {
  if (map.getSource('registers')) { return; }
  fetch('/assets/registers.json').then(function(r) { return r.json(); }).then(function(data) {
    if (!data.features.length || map.getSource('registers')) { return; }
    map.addSource('registers', {type: 'geojson', data: data});
    map.addLayer({id: 'register', type: 'circle', source: 'registers', minzoom: 8,
      paint: {'circle-color': 'rgba(0,0,0,0)', 'circle-radius': 5,
              'circle-stroke-width': 1.5, 'circle-stroke-color': '#8A8578'}});
    map.on('click', 'register', function(e) {
      var p = e.features[0].properties;
      new maplibregl.Popup({offset: 10})
        .setLngLat(e.features[0].geometry.coordinates)
        .setHTML('<strong>' + _esc(p.name) + '</strong><br>' + _esc(p.designation) +
                 (p.area ? ' &middot; ' + _esc(p.area) : '') +
                 '<br><em>From the official register, not yet verified by us.</em>')
        .addTo(map);
    });
    map.on('mouseenter', 'register', function() { map.getCanvas().style.cursor = 'pointer'; });
    map.on('mouseleave', 'register', function() { map.getCanvas().style.cursor = ''; });
  }).catch(function() { /* the map works without this layer */ });
}
if (map.isStyleLoaded()) { _registers(); } else { map.once('styledata', _registers); }
// THE SEARCH HOLDS UNTIL YOU MOVE THE MAP (Airbnb's map, Hidde 2026-11-06:
// "alleen degene in frankrijk tellen tot kruisje of scrollen"): a drag or a
// zoom by the visitor, or typing in or clearing the field, ends it, and the
// map area is everything again. The search's own fit keeps it. The app does
// the same (MapTab onUserMove). The one map's own reading of a move of yours
// (city-view-js.ts _viewUserMove) decides, so a wheel zoom ends it too.
var _searchFit = false;
function _endSearch(clearField) {
  if (!FOCUS) { return; }
  FOCUS = null;
  _headFor(null);
  atPlaceLabel(null);
  // Both fields that search this map: the panel's (phone) and the bar's
  // (desktop, AllTrails' way, 2026-11-22).
  if (clearField) {
    ['ex-q', 'bar-q'].forEach(function(id) {
      var q = document.getElementById(id);
      if (!q) { return; }
      q.value = '';
      var clr = q.parentNode && q.parentNode.querySelector('.ats-clr');
      if (clr) { clr.hidden = true; }
    });
  }
  applyCityFilters();
}
map.on('movestart', function() {
  if (_searchFit) { _searchFit = false; return; }
  if (_viewUserMove || Date.now() - _viewZoomAt < 2000) { _endSearch(true); }
});
map.on('dragstart', function() { _endSearch(true); });
(function() {
  ['ex-q', 'bar-q'].forEach(function(id) {
    var q = document.getElementById(id);
    if (q) { q.addEventListener('input', function() { _endSearch(false); }); }
  });
})();
`;
}
