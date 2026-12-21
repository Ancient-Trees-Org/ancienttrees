// THE ONE WAY A MAP SHOWS A TAPPED TREE, on every map of the website: the city
// map, /explore in every language, the country and state maps, and your own
// map on the profile (Hidde, 2026-10-24, after the Airbnb card went onto the
// city map and nowhere else: "kun je altijd de city maps en de explore map
// gelijk houden ... kan dat gewoon een en hetzelfde ding worden?"). It is the
// fourth time the map interaction was asked to be the same everywhere, so the
// interaction lives here once and qa.py's check_one_tree_card_on_every_map()
// refuses a map that builds its own or that jumps straight to a page.
//
// Airbnb's map (CONVENTIONS.md, "Tapping a pin on a map that has a list in a
// sheet"): the pin is marked, a card with the photograph appears, the card
// opens the listing, its heart saves, a tap on the map or Escape lets it go.
// On a desktop the card stands beside the pin, never over it. On a phone it is
// the map's width less 16 a side, 16 above the bottom with the sheet stepped
// away (2026-10-25), and
// the map's own buttons lift above it (--map-pop-lift); the map only moves
// when the pin would sit behind the card.
//
// The card itself is the one tree card (TreeCard.astro). A page that has the
// tree's card in its list hands that element over (the city page); a map with
// thousands of trees and no list of them gets the same markup from
// /api/cards.json through atCollection.card (collection-js.ts), the card the
// saved list already draws.
//
// Ships as text inside mapScript()'s body, like PILES_JS: nothing in it can
// import, so the two build-time words it needs are interpolated here.
import { icon } from "./icons";
import { ui } from "./i18n";

export function mapCardJs(lang = "en"): string {
  return `
function atMapCard(map, opts) {
  opts = opts || {};
  var phone = window.matchMedia('(max-width: 800px)');
  // How far beside the pin the card stands on a desktop: a DOM pin with its
  // drawing is wider than a circle pin.
  var gap = opts.gap || 24;
  var el = null, at = null, openedAt = 0, panning = false, first = null;
  function close() {
    if (!el) return;
    el.remove(); el = null; at = null; first = null;
    document.documentElement.style.removeProperty('--map-pop-lift');
    if (window.atSheetAway) window.atSheetAway(false);
    if (opts.onClose) opts.onClose();
  }
  function place() {
    if (!el || !at) return;
    var p = map.project(at);
    var W = map.getContainer().clientWidth, H = map.getContainer().clientHeight;
    // Its place first: without one the card is as wide as its words, so as high as another card.
    if (phone.matches) { el.style.left = '16px'; }
    var w = el.offsetWidth, h = el.offsetHeight;
    if (phone.matches) {
      var mr = map.getContainer().getBoundingClientRect();
      var st = window.atSheetTop ? window.atSheetTop() : null;
      var bottom = (st !== null ? Math.min(mr.bottom, st) : mr.bottom) - mr.top;
      el.style.top = Math.max(16, bottom - h - 16) + 'px';
      document.documentElement.style.setProperty('--map-pop-lift', (h + 12) + 'px');
      return;
    }
    // Right of the pin when there is room, else left; 16 from every edge.
    // On a map too narrow for either (a laptop with the list beside it),
    // above the pin, else below it, as Airbnb's card does: it never covers
    // its own pin (Hidde, 2026-11-20, on Kyoto at 1024 wide, where the card
    // was pushed against the left edge, over the chosen pin).
    var x, y;
    // The first tree's card stands on the side away from you (first-tree-js.ts).
    if (first && first.side === 'left' && p.x - gap - w >= 16) { x = p.x - gap - w; }
    else if (first && (first.side === 'above' || first.side === 'below')) { x = undefined; }
    else if (p.x + gap + w <= W - 16) { x = p.x + gap; }
    else if (p.x - gap - w >= 16) { x = p.x - gap - w; }
    if (x !== undefined) {
      y = Math.min(Math.max(16, p.y - h / 2), H - h - 16);
    } else {
      x = Math.min(Math.max(16, p.x - w / 2), W - w - 16);
      var above = p.y - gap - h, below = p.y + gap;
      if (first && first.side === 'below' && below + h <= H - 16) { above = -1; }
      y = above >= 16 ? above : (below + h <= H - 16 ? below : Math.max(16, H - h - 16));
      // No side has room (a pin in the middle of a small map): the map moves
      // the pin aside so the card can stand beside it, as Airbnb's map does,
      // rather than the card covering it (2026-11-26, the California state
      // map stopped every deploy). Sideways first, else down below the card.
      if (above < 16 && below + h > H - 16 && !panning) {
        var dx = 0, dy = 0;
        if (W >= 40 + gap + w + 16) { dx = 40 - p.x; }
        else if (H >= 16 + h + gap + 40) { dy = 16 + h + gap + 20 - p.y; }
        if (dx || dy) {
          panning = true;
          map.once('moveend', function() { panning = false; place(); });
          map.panBy([-dx, -dy], { duration: 250 });
        }
      }
    }
    el.style.left = Math.max(16, x) + 'px';
    el.style.top = y + 'px';
  }
  function firstWords(copy, f) {
    var meta = copy.querySelector('.tree-meta');
    if (f.near) {
      if (!meta) {
        meta = document.createElement('p'); meta.className = 'tree-meta';
        (copy.querySelector('.tree-card-top') || copy).insertAdjacentElement('afterend', meta);
      }
      var n = document.createElement('span'); n.className = 'map-pop-near'; n.innerHTML = f.near;
      if (meta.textContent) { meta.appendChild(document.createTextNode(' \\u00b7 ')); }
      meta.appendChild(n);
    }
    if (f.why) {
      var w = document.createElement('p'); w.className = 'map-pop-why'; w.textContent = f.why;
      (meta || copy.querySelector('.tree-card-top') || copy).insertAdjacentElement('afterend', w);
    }
    if (f.ask) {
      var row = document.createElement('div'); row.className = 'map-pop-ask';
      var q = document.createElement('span'); q.textContent = f.ask;
      var add = document.createElement('a'); add.textContent = f.add; add.className = 'map-pop-add';
      add.href = '/contribute?kind=tree'; add.setAttribute('data-ev', 'first-tree-add');
      row.appendChild(q); row.appendChild(add); copy.appendChild(row);
    }
  }
  // card: a .tree-card element (copied) or its markup; lngLat: [lng, lat].
  // extra: the first tree's distance, its one sentence and the ask (first-tree-js.ts).
  function open(card, lngLat, href, extra) {
    first = extra || null;
    // The sheet steps away while the card is up (Airbnb), so the card stands
    // alone 16 above the bottom; a page without the hook keeps the peek.
    if (phone.matches) {
      if (window.atSheetAway) { window.atSheetAway(true); }
      else if (window.atSheetPeek) { window.atSheetPeek(); }
    }
    if (el) { el.remove(); }
    el = document.createElement('div');
    el.className = 'map-pop' + (phone.matches ? ' map-pop--phone' : '');
    var copy;
    if (typeof card === 'string') {
      var box = document.createElement('div'); box.innerHTML = card; copy = box.firstElementChild;
    } else {
      copy = card.cloneNode(true);
      copy.removeAttribute('id');
      copy.classList.remove('active');
      // The list may be hidden (the city map zoomed out lists the cities in
      // view), and the copy must not inherit that.
      copy.style.removeProperty('display');
    }
    if (!copy) { el = null; return; }
    // The card is on screen now: its photograph loads now, not lazily (a
    // list card further down the page had not fetched it yet, so the card
    // opened on a grey box for a moment).
    Array.prototype.forEach.call(copy.querySelectorAll('img[loading="lazy"]'), function(im) { im.loading = 'eager'; });
    // The copy kept the list card's sizes (560 on a desktop), so a sharp
    // screen asked for 1120 and got the 1600 pixel original, ~900 KB for a
    // 320 card (Hidde, 2026-12-08: "de foto duurt lang om te laden"). The
    // pop is 320 wide on a desktop (.map-pop in style.css), the screen on a phone.
    Array.prototype.forEach.call(copy.querySelectorAll('.tree-card-photo img[srcset]'), function(im) {
      im.sizes = phone.matches ? '100vw' : '320px';
    });
    el.appendChild(copy);
    if (first) { firstWords(copy, first); }
    var x = document.createElement('button');
    x.type = 'button';
    x.className = 'map-pop-close';
    x.setAttribute('aria-label', ${JSON.stringify(ui(lang).photoClose)});
    x.innerHTML = ${JSON.stringify(icon("x"))};
    x.addEventListener('click', function(e) { e.stopPropagation(); close(); });
    // With a photograph the pair floats on it; without one, the save already
    // sits on the name's row, so the cross joins it there (2026-10-20).
    // (The catalogue's card does not carry TreeCard's no-photo class.)
    if (!copy.querySelector('.tree-card-photo')) { copy.classList.add('tree-card-nophoto'); }
    var row = copy.classList.contains('tree-card-nophoto') && copy.querySelector('.tree-card-top');
    if (row) { row.appendChild(x); } else { el.appendChild(x); }
    // The card opens the tree page; its heart still saves, as on every card.
    el.addEventListener('click', function(e) {
      if (e.target.closest('.heart-card, .map-pop-close, a')) return;
      if (href) window.location.href = href;
    });
    map.getContainer().appendChild(el);
    at = lngLat; openedAt = Date.now();
    if (window.atPaintSaves) window.atPaintSaves();
    if (window.atPaintSeen) window.atPaintSeen();
    if (first && window.atPaintUnits) window.atPaintUnits();
    place();
    // Painting the saves and seen marks can close the card again before this
    // line (web_errors, 2026-11-20 to 11-25: "el is null" on city maps in
    // Chrome and Safari), so the card is read only while it is still up.
    if (phone.matches && el) {
      var mr = map.getContainer().getBoundingClientRect();
      var cardTop = el.getBoundingClientRect().top - mr.top;
      var p = map.project(at);
      // You and the first tree were given their places before its card opened.
      if (!first && (p.y > cardTop - 48 || p.y < 48)) {
        map.easeTo({ center: at, duration: 600, offset: [0, Math.round(cardTop / 2 - mr.height / 2)] });
      }
    }
  }
  map.on('move', place);
  map.on('resize', place);
  // A tap on the map lets the tree go. A tap on a circle pin is ALSO a tap on
  // the map, so the click that opened the card does not close it.
  map.on('click', function() { if (el && Date.now() - openedAt > 350) close(); });
  document.addEventListener('keydown', function(e) { if (e.key === 'Escape' && el) close(); });
  return { open: open, close: close, place: place, isOpen: function() { return Boolean(el); }, phone: phone };
}

`;
}
