// THE FIRST TREE ON THE WEBSITE'S MAP (Hidde, 2026-12-21, "Ja, bouwen"): once
// somebody has asked where they are, with the locate button or "Trees near me",
// the map goes out to them and the best tree near them, and that tree's card
// opens. The apps do it after their first location question (Kit/FirstTree.swift,
// FirstTree.kt); the website never asks by itself, so here it is an answer to a
// tap. CONVENTIONS.md "The first tree opens by itself".
//
// Which tree: firstPick() in first-tree-rule.ts. Once per page load and nothing is kept; the
// position stays in the browser.
import { ui } from "./i18n";
import { firstPick } from "./first-tree-rule";

/** Text inside world-js.ts: it reads map, T, DATA, _geo and MAP_WAIT from there. */
export function firstTreeJs(lang = "en"): string {
  const U = ui(lang);
  const src = firstPick.toString();
  if (/__\w+\(|\?\?|\?\.|=>/.test(src)) throw new Error("firstPick() no longer ships as plain ES5 text: " + src.slice(0, 120));
  return `
// ---- THE FIRST TREE (first-tree-js.ts) ----
var _firstDone = false, _firstFeed = null, _firstMoved = false;
var atFirstPick = ${src};
function _firstLoad() {
  if (!_firstFeed) {
    _firstFeed = fetch('/api/first-tree/${lang}.json').then(function(r) { return r.ok ? r.json() : null; }).catch(function() { return null; });
  }
  return _firstFeed;
}
function _firstKm(km) {
  var m = km < 1 ? Math.round(km * 1000) + ' m' : km < 10 ? km.toFixed(1) + ' km' : Math.round(km) + ' km';
  return '<span class="dist" data-km="' + km.toFixed(4) + '" data-metric="' + m + '">' + m + '</span>';
}
// at: [lat, lng], or null when they kept it to themselves.
function _firstTree(at) {
  if (_firstDone) { return; }
  _firstDone = true; _firstMoved = false;
  var began = Date.now();
  _firstLoad().then(function go(feed) {
    if (!feed || !feed.trees || _firstMoved || Date.now() - began > 8000) { return; }
    if (!map.loaded() && !map.isStyleLoaded() || !T.card()) { setTimeout(function() { go(feed); }, 150); return; }
    var trees = [], byId = {};
    DATA.features.forEach(function(f) {
      var c = f.geometry.coordinates;
      // A tree without a page of its own has nowhere to go on from here.
      if (!f.properties.url || c[0] === null) { return; }
      byId[f.properties.id] = f; trees.push([f.properties.id, c[1], c[0]]);
    });
    var pick = null;
    if (at) { pick = atFirstPick(at, feed.near, feed.trees, trees); }
    else {
      var z = '';
      try { z = feed.zones[Intl.DateTimeFormat().resolvedOptions().timeZone]; } catch (e) {}
      if (z && byId[z]) { pick = { id: z, km: null, c: byId[z].geometry.coordinates }; }
    }
    if (!pick) { return; }
    // A moment on your own place first, or the two moves read as one jump.
    setTimeout(function() { if (!_firstMoved) { _firstShow(pick, at, feed); } }, at ? 700 : 0);
  });
  function _firstShow(pick, at, feed) {
    var f = byIdOf(pick.id), p = f.properties, far = pick.km !== null && pick.km > feed.far;
    var near = pick.km === null ? '' : _firstKm(pick.km);
    // No distance to give: the place, unless the name says it already, as the apps do.
    var pl = pick.km === null && PLACES[p.cs];
    if (pl && p.name.toLowerCase().indexOf(pl.n.toLowerCase()) < 0) {
      near = '<span>' + pl.n.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span>';
    }
    if (far) { near = ${JSON.stringify(U.distanceAway("{d}"))}.replace('{d}', function() { return _firstKm(pick.km); }); }
    var box = map.getContainer(), W = box.clientWidth, H = box.clientHeight;
    var phone = window.matchMedia('(max-width: 800px)').matches;
    var you = at ? [at[1], at[0]] : null, room = { top: 70, bottom: 70, left: 60, right: 60 }, side = '';
    if (phone) {
      // The card will stand 16 above the foot: a photograph of 170 and its words.
      room = { top: 60, bottom: Math.min(H - 180, far ? 470 : 370), left: 48, right: 64 };
    } else if (W >= 700) {
      // The card stands beside the tree, on the side away from you.
      side = you && you[0] > pick.c[0] ? 'left' : 'right';
      room[side] = 420;
    } else {
      side = you && you[1] > pick.c[1] ? 'below' : 'above';
      room[side === 'below' ? 'bottom' : 'top'] = Math.min(H - 170, far ? 500 : 400);
    }
    var b = new maplibregl.LngLatBounds(pick.c, pick.c);
    if (you) { b.extend(you); }
    var shown = false;
    function show() {
      if (shown || _firstMoved) { return; }
      shown = true;
      T.card()(p, pick.c, { near: near, why: (feed.trees[pick.id] || [])[1] || '', side: side,
        ask: far ? ${JSON.stringify(U.knowCloserTree)} : '', add: ${JSON.stringify(U.addTree)} });
      if (window.at && window.at.track) { window.at.track('first-tree', at ? 'allowed' : 'denied'); }
    }
    // The flight to your own place ends here, or its moveend would open the card.
    map.stop();
    map.once('moveend', show);
    map.fitBounds(b, { padding: room, maxZoom: you ? 13.2 : 11, linear: false,
      duration: Math.min(1600, 600 + Math.log(Math.max(1, pick.km || 1)) / Math.LN10 * 350) });
  }
  function byIdOf(id) {
    for (var i = 0; i < DATA.features.length; i++) { if (DATA.features[i].properties.id === id) { return DATA.features[i]; } }
  }
}
// A finger on the map is somebody already looking for themselves.
map.on('dragstart', function() { _firstMoved = true; });
if (_geo) {
  _geo.on('geolocate', function(e) { if (e && e.coords) { _firstTree([e.coords.latitude, e.coords.longitude]); } });
  _geo.on('error', function(e) { if (e && e.code === 1) { _firstTree(null); } });
}
// Refused before: MapLibre's button is off then and says nothing, so the row
// "Trees near me" would do nothing at all.
function _firstIfRefused() {
  try {
    navigator.permissions.query({ name: 'geolocation' }).then(function(s) { if (s.state === 'denied') { _firstTree(null); } }, function() {});
  } catch (e) {}
}
`;
}
