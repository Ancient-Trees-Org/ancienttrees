// The three behaviours the app's tree page has and the web page did not, ported
// 2026-09-24 (Hidde, on the page redesign: "do all functionalities also work
// like the app?"). Each one names the Swift it copies.
//
//   1. THE MAP IN THE CORNER (TreeDetail.swift `hero`, MapInset.swift). A small
//      live map sits on the photograph; tapping it swaps the two, so the map
//      fills the hero and the photograph shrinks into the corner; tapping that
//      swaps back. A second button opens the full map, which on the web is the
//      city map opened on this tree (#tree=<id>). The same corner at every
//      width since 2026-12-17 (Hidde: "de kaart kan ook altijd op deze plek
//      blijven"); before, a desktop had it in the side column.
//   2. TAKE ME THERE (Kit/Directions.swift). On an iPhone the first tap asks
//      Apple Maps or Google Maps and remembers the answer, which is what the
//      app does. Everywhere else the link simply opens Google Maps, walking.
//   3. SHOW US WHERE IT IS (PlacePin.swift). On an approximate pin, a full
//      screen map with the pin fixed in the middle: drag the map until the
//      pin sits on the tree, and send. Same row, same words, as the app sends:
//      kind correction, the coordinate in location_hint.
//
// One map element, small in the corner or filling the photograph's place, so the
// page never runs two WebGL maps, and the smoke test's maplibregl-canvas is
// there at every width.

import { MAP_STYLE, MAP_CREDIT, SUPABASE_URL, SUPABASE_KEY } from "./site-config";
import { PIN_SPEC } from "./map";
import type { AroundRow } from "./pins-around";

// THE TREE VIEW of the one map page script (map-page-script.ts
// mapPageScript({kind: "tree"})), which ships the core this body runs on.
export function treeViewJs(lat: number, lng: number, id = "", around: AroundRow[] = []): string {
  return `
var LAT = ${lat}, LNG = ${lng}, TREE_ID = ${JSON.stringify(id)};
var PIN_DOT = [${PIN_SPEC.dotRadius}, ${PIN_SPEC.dotRing}];
// The trees around this one, written in at build (pins-around.ts).
var AROUND = ${JSON.stringify(around)}.map(function (r) {
  return {type: 'Feature', geometry: {type: 'Point', coordinates: [r[1], r[2]]},
          properties: {id: r[0], cs: r[3], pr: r[4], ic: r[5], paid: r[6], mn: r[7]}};
});
var mapEl = document.getElementById('map');
var hero = document.querySelector('.td-hero');
var insetHost = document.querySelector('.td-inset');
// NO PHOTOGRAPH: THE MAP IS THE PICTURE (2026-10-24, CONVENTIONS.md "A tree
// page without a photograph"). The one map fills the hero at every width,
// non-interactive, zoom 16.
var noPhoto = !!(hero && hero.querySelector('.td-nophoto'));
var map = null;
// No WebGL, no map (CAN_MAP_JS in ./map): the map's own buttons go, so
// nothing on the page offers what it cannot do; the rest runs as always.
if (!atCanMap()) {
  mapEl = null;
  document.querySelectorAll('.td-inset, .td-inset-hit, .td-pin-open').forEach(function (el) { el.style.display = 'none'; });
}

function interactive(on) {
  if (!map) return;
  ['dragPan', 'touchZoomRotate', 'doubleClickZoom', 'keyboard'].forEach(function (h) {
    if (map[h]) { on ? map[h].enable() : map[h].disable(); }
  });
}
// SMALL: this tree as an ordinary pin with its drawing, the trees around it
// as dots (Hidde, 2026-12-17: "gewoon de normale size pin ... met logo erin
// maar dat de rest dan de kleine variant is"; the chosen pin filled it). 1.5 km
// across: in a wood 500 m is one green square. Big it is the map every page
// has: full pins, this tree the chosen one.
function big() { return noPhoto || !!(hero && hero.classList.contains('td-show-map')); }
function zoomNow() {
  if (noPhoto) return 16;
  if (big()) return 15;
  var w = (mapEl && mapEl.clientWidth) || 96;
  return Math.log(78271.5 * Math.cos(LAT * Math.PI / 180) * w / 1500) / Math.LN2;
}
var pins = null, dot = null;
function dress() {
  if (!pins) return;
  var full = AROUND.some(function (f) { return f.properties.id === TREE_ID; });
  pins.quiet(!big());
  // On a phone's small map the dots shrink with the pin (style.css .td-inset).
  var tiny = !big() && mapEl.clientWidth < 120;
  map.setPaintProperty('around-dot', 'circle-radius', tiny ? 2.5 : PIN_DOT[0]);
  map.setPaintProperty('around-dot', 'circle-stroke-width', tiny ? 1 : PIN_DOT[1]);
  map.setPaintProperty('around-shadow', 'circle-radius', tiny ? 4.5 : PIN_DOT[0] + PIN_DOT[1] + 2);
  pins.setData(AROUND);
  pins.select(full ? TREE_ID : null);
  if (dot) dot.style.display = full ? 'none' : '';
}
if (mapEl) {
  // THE ONE MAP (tree-map-js.ts atTreeMap), the tree view (2026-11-29, Hidde:
  // "zelfs voor de kleine kaart op de detail pagina ... het zijn andere views
  // op hetzelfde script"): a map inside the page (embedded: no scroll zoom,
  // no locate, no address), no zoom buttons, the trees around
  // this one as every map draws them, and a tap on one opens it on its
  // city's map.
  var T = atTreeMap({
    container: mapEl, center: [LNG, LAT], zoom: zoomNow(), embedded: true, controls: false, card: false,
    source: 'around',
    iconOf: function (p) { return p.ic || 'broadleaf'; },
    open: function (p) {
      location.href = '/' + p.cs + '#tree=' + encodeURIComponent(p.id);
      return true;
    },
    ready: function (p) {
      pins = p;
      // This tree is the chosen pin on the big map, full and moss, and its
      // neighbours make room (tree-pins-js.ts); with no pin of its own on the
      // map it is the plain dot (2026-12-17, pins-around.ts).
      dress();
    }
  });
  map = T.map;
  dot = document.createElement('div');
  dot.className = 'pin pin-dot';
  new maplibregl.Marker({ element: dot }).setLngLat([LNG, LAT]).addTo(map);
  dress();
  map.on('load', function () { map.resize(); });
  // THE MAP AROUND IT (Hidde, 2026-11-01: "should be showing a view of the
  // actual map which you can then click"): the big map draws the trees around
  // this one as every map draws them, from the page's own list (AROUND,
  // pins-around.ts). A tap on one opens it on its city's map; the corner
  // button opens the full map on this tree.
  interactive(false);
  window.addEventListener('resize', recentre);
}

// The swap. The inset is a button over the photograph; while the map is big
// the photograph's own corner button swaps back.
function swap(toMap) {
  if (!hero) return;
  hero.classList.toggle('td-show-map', toMap);
  interactive(toMap);
  dress();
  // Redraw once the 0.22s grow has finished, and once more when the browser
  // says it has: a map redrawn mid-transition keeps the small frame's centre,
  // which parks the pin in the top-left corner of the big map.
  setTimeout(recentre, 260);
}
function recentre() { if (map) { map.resize(); map.jumpTo({ center: [LNG, LAT], zoom: zoomNow() }); } }
if (insetHost) insetHost.addEventListener('transitionend', function (e) {
  if (e.propertyName === 'width') recentre();
});
var insetBtn = document.querySelector('.td-inset-hit');
if (insetBtn && !noPhoto) insetBtn.addEventListener('click', function () { swap(true); });
var backBtn = document.querySelector('.td-photo-back');
if (backBtn) backBtn.addEventListener('click', function () { swap(false); });

// Back, the arrow on the photograph. The link is the city page, which is the
// honest destination for somebody who arrived from a search engine; when they
// came from a page of ours, back means the page they came from, as it does in
// the app and on AllTrails.
var backA = document.querySelector('.td-back');
if (backA) backA.addEventListener('click', function (e) {
  var ref = document.referrer;
  if (ref && ref.indexOf(location.origin) === 0 && history.length > 1) {
    e.preventDefault();
    history.back();
  }
});

// Take me there. iOS detection is the one signin-js.ts already uses, iPadOS
// included (it reports itself as a Mac with touch).
var ua = navigator.userAgent || '';
var isIOS = /iPhone|iPad|iPod/.test(ua) || (ua.indexOf('Macintosh') > -1 && navigator.maxTouchPoints > 1);
var pick = document.querySelector('.dir-pick');
var URLS = {
  apple: 'https://maps.apple.com/?daddr=' + LAT + ',' + LNG + '&dirflg=w',
  google: 'https://www.google.com/maps/dir/?api=1&destination=' + LAT + ',' + LNG + '&travelmode=walking'
};
function remembered() { try { return localStorage.getItem('at_maps_app'); } catch (e) { return null; } }
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a.dir-link');
  if (!a || !isIOS) return;
  var app = remembered();
  e.preventDefault();
  if (app && URLS[app]) { location.href = URLS[app]; return; }
  if (pick && pick.showModal) pick.showModal(); else location.href = URLS.google;
});
if (pick) {
  pick.addEventListener('click', function (e) {
    var b = e.target.closest('button');
    // The cross and the backdrop are the one sheet's (overlay-sheet-js.ts).
    if (!b || !URLS[b.value]) return;
    try { localStorage.setItem('at_maps_app', b.value); } catch (err) {}
    pick.close();
    location.href = URLS[b.value];
  });
}

// Show us where it is.
// Not Edit tree's own pin dialog (#et-pin, also .pin-dlg for its look), which
// stands earlier on the page: picking it sent "undefined (undefined)", 0 m
// (report 1000207, 2026-12-15).
var pinDlg = document.querySelector('.pin-dlg:not(.et-pin)');
var pinMap = null;
function session() {
  // The one answer, verified with the server (collection-js), when it is on the page.
  if (window.atCollection && window.atCollection.session) return window.atCollection.session();
  try {
    var s = JSON.parse(localStorage.getItem('ancienttrees_session'));
    return (s && s.expires_at > Date.now() / 1000) ? s : null;
  } catch (e) { return null; }
}
function metresFrom(a, b) {
  var R = 6371000, r = Math.PI / 180;
  var dLat = (b[1] - a[1]) * r, dLng = (b[0] - a[0]) * r;
  var h = Math.sin(dLat / 2) * Math.sin(dLat / 2)
    + Math.cos(a[1] * r) * Math.cos(b[1] * r) * Math.sin(dLng / 2) * Math.sin(dLng / 2);
  return Math.round(2 * R * Math.asin(Math.sqrt(h)));
}
if (pinDlg) {
  var sendBtn = pinDlg.querySelector('.pin-send');
  var moved = pinDlg.querySelector('.pin-moved');
  var note = pinDlg.querySelector('.pin-note');
  var acct = pinDlg.querySelector('.pin-acct');
  var metres = 0;
  function paintMoved() {
    if (!pinMap || !moved || !sendBtn) return;
    var c = pinMap.getCenter();
    metres = metresFrom([LNG, LAT], [c.lng, c.lat]);
    moved.textContent = metres < 5 ? pinDlg.dataset.zoom : pinDlg.dataset.moved.replace('{m}', metres);
    sendBtn.disabled = metres < 5;
  }
  document.addEventListener('click', function (e) {
    if (!e.target.closest || !e.target.closest('.td-pin-open') || !atCanMap()) return;
    // A browser without <dialog> keeps the link's own behaviour.
    if (typeof pinDlg.showModal !== 'function') return;
    e.preventDefault();
    pinDlg.showModal();
    if (acct) acct.hidden = !!session();
    if (!pinMap) {
      // The one map again (atTreeMap), as a place to drag under a fixed pin.
      pinMap = atTreeMap({ container: pinDlg.querySelector('.pin-map'), center: [LNG, LAT], zoom: 17,
                           embedded: true, scrollZoom: true, card: false, source: 'pin-move' }).map;
      pinMap.on('move', paintMoved);
      pinMap.on('load', function () { pinMap.resize(); });
    } else {
      setTimeout(function () { pinMap.resize(); }, 30);
    }
    paintMoved();
  });
  pinDlg.querySelector('.pin-cancel').addEventListener('click', function () { pinDlg.close(); });
  sendBtn.addEventListener('click', function () {
    // The one door (atCollection.gate): the server decides, never the browser.
    var C = window.atCollection;
    var ask = function () {
      pinDlg.close();
      if (window.atOpenSignIn) window.atOpenSignIn(pinDlg.dataset.name, 'feedback');
    };
    if (C && C.gate) C.gate(function (s) { sendPin(s); }, ask);
    else if (session()) sendPin(session()); else ask();
  });
  function sendPin(s) {
    var c = pinMap.getCenter();
    sendBtn.disabled = true;
    sendBtn.textContent = pinDlg.dataset.sending;
    fetch('${SUPABASE_URL}/rest/v1/submissions', {
      method: 'POST',
      headers: { 'apikey': '${SUPABASE_KEY}', 'Authorization': 'Bearer ' + s.access_token,
                 'Content-Type': 'application/json', 'Prefer': 'return=minimal' },
      body: JSON.stringify({
        kind: 'correction',
        city: pinDlg.dataset.city,
        tree: pinDlg.dataset.tree + ' (' + pinDlg.dataset.name + ')',
        location_hint: c.lat.toFixed(6) + ', ' + c.lng.toFixed(6),
        why: 'Moved the pin on the map, ' + metres + ' m from the published position. Our pin was marked approximate.',
        page: location.pathname
      })
    }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      pinDlg.classList.add('is-sent');
      note.textContent = pinDlg.dataset.done;
      try { at.track('pin-moved'); } catch (e) {}
    }).catch(function () {
      sendBtn.disabled = false;
      sendBtn.textContent = pinDlg.dataset.send;
      note.textContent = pinDlg.dataset.failed;
    });
  }
}
`;
}
