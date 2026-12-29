// THE FEED ON THE WEBSITE (/feed; Hidde, 2026-12-03, on the v2 mockup in
// drafts/design-2026-11-30-web-feed/: "it looks great build it"). The app's
// Feed tab (Screens/Feed.swift, ui/Feed.kt) on the web, grown out of the See
// all page of New from visitors, which now redirects here.
//
// What it copies from the app, word for word where there are words:
//   - chips Everyone / Following / Near you (100 km), the map's chips (.mf);
//   - grid (the /visitors masonry tile) or one by one (face, who, verb and
//     when, the whole photograph at 4:5, the tree's name), switched by the
//     app's two glyphs (Material GridView / ViewAgenda) with a line under the
//     one on screen (CONVENTIONS.md "A feed shown big or as a grid");
//   - First find on a tree a reader added (the profile's chip and seal);
//   - People you may know, signed in only (rpc suggested_more, the app's
//     SuggestedPeople): in the grid a row between the photographs, never a
//     right column (Hidde, 2026-12-08, "Ja, 1300 zonder kolom"); one by one
//     beside the list from 1100 wide, Instagram's right column;
//   - Following signed out asks with the general sign-in sheet, as the app's
//     chip does (nudge.require(.general)), and the chip is on after it.
//
// Every row from the server's feed() (supabase/feed.sql), keyset paged, only
// checked posts (Hidde, 2026-11-26), nothing from the build and nothing kept
// in the browser (hard rule 11). The tile, save and heart are /visitors'
// own functions, so the home row, and this page cannot drift.
import { SUPABASE_URL, SUPABASE_KEY } from "./site-config";
import { visitorSaveFn, visitorTileFn } from "./visitors-page-js";

export const FEED_PAGE = 24;
export const NEAR_KM = 100;

export interface FeedStrings {
  visitor: string; save: string; saved: string; justShared: string;
  added: string; photographed: string; firstFind: string;
  peopleH: string; findPeople: string; follow: string; following: string; notNow: string;
  joinH: string; signIn: string; treesOne: string; treesMany: string;
  emptyAll: string; emptyFollowing: string; emptyNoOne: string; emptyNear: string;
  locationOff: string; failed: string;
}
export interface FeedIcons { seal: string; x: string; search: string; }

export function feedPageJs(S: FeedStrings, I: FeedIcons): string {
  return `
<script>
(function () {
  var SB = ${JSON.stringify(SUPABASE_URL)}, KEY = ${JSON.stringify(SUPABASE_KEY)};
  var S = ${JSON.stringify(S)}, I = ${JSON.stringify(I)};
  var A_VISITOR = S.visitor, JUST_SHARED = S.justShared;
  ${visitorSaveFn(S.save, S.saved)}
  ${visitorTileFn()}
  var N = ${FEED_PAGE}, NEAR = ${NEAR_KM};
  var rows = [], cursor = null, done = false, busy = false, failed = false;
  var token = null, me = null, follows = null, people = null, here = null;
  document.addEventListener('at:renewed', function(e) { if (token && e.detail) token = e.detail; });
  var chip = 'everyone', view = 'grid';
  var page, list, rail, more, end, note, cols = [], ncols = 0, shown = [];
  function esc(t) { return String(t == null ? '' : t)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function api(path, opt) {
    opt = opt || {};
    var h = { 'apikey': KEY, 'Authorization': 'Bearer ' + (token || KEY), 'Content-Type': 'application/json' };
    return fetch(SB + path, { method: opt.method || 'GET', headers: h, body: opt.body ? JSON.stringify(opt.body) : undefined })
      .then(function (r) { if (!r.ok) throw r.status; return r.status === 204 ? null : r.json(); });
  }
  function km(a, b) {
    var R = 6371, d = Math.PI / 180, x = (b.lat - a.lat) * d, y = (b.lng - a.lng) * d;
    var h = Math.sin(x / 2) * Math.sin(x / 2) + Math.cos(a.lat * d) * Math.cos(b.lat * d) * Math.sin(y / 2) * Math.sin(y / 2);
    return 2 * R * Math.asin(Math.sqrt(h));
  }

  // ---- which rows show ----------------------------------------------------
  function passes(x) {
    if (chip === 'following') return !!(follows && x.r.author_id && follows[x.r.author_id]);
    if (chip === 'near') return !!(here && x.lat != null && km(here, { lat: x.lat, lng: x.lng }) <= NEAR);
    return true;
  }

  // ---- the two looks --------------------------------------------------------
  // In the grid a phone takes the 400 px copy: twice the ~185 px tile, a
  // quarter of the bytes (5.3 MB became 1.3 MB for the first page,
  // 2026-12-29), so \`sizes\` says 130 px there and a 3x screen does not reach
  // for the 800. Wider screens get the tile's own width. One by one the
  // photograph fills the screen and stays 800; only the first two do not wait
  // for the scroll.
  var GRID = '(max-width: 460px) 130px, (max-width: 600px) 50vw, (max-width: 1040px) 34vw, 400px';
  function img(c, big, first) {
    return c.w && c.h
      ? nfvImg(c.p, big ? '' : GRID, 'width="' + c.w + '" height="' + c.h + '"' + (first ? '' : ' loading="lazy"'))
      : nfvImg(c.p, big ? '' : GRID, 'class="vp-noratio" loading="lazy"');
  }
  function badge(x) {
    return x.tree ? '<span class="fd-new"><span class="ff-seal">' + I.seal + '</span>' + esc(S.firstFind) + '</span>' : '';
  }
  function tile(x) {
    var el = document.createElement('div');
    el.className = 'shelf-card nfv-card';
    el.innerHTML = nfvTile(x.r, x.c, img(x.c), 'feed-grid', 'fd-ask', '');
    var ph = el.querySelector('.shelf-ph');
    if (ph && x.tree) ph.insertAdjacentHTML('afterbegin', badge(x));
    return el;
  }
  function face(r, cls) {
    var name = r.author_name || A_VISITOR;
    return r.author_avatar && r.author_name
      ? '<span class="' + cls + '"><img src="' + esc(r.author_avatar) + '" alt="" loading="lazy"></span>'
      : '<span class="' + cls + ' is-initial">' + esc(name.charAt(0).toUpperCase()) + '</span>';
  }
  function post(x, i) {
    var r = x.r, c = x.c, name = r.author_name || A_VISITOR;
    var when = atAgo(r.published_at, false);
    var who = face(r, 'fd-face') + '<span class="fd-who"><b>' + esc(name) + '</b><span>' +
      esc(x.tree ? S.added : S.photographed) + (when ? ' · ' + esc(when) : '') + '</span></span>';
    var by = r.author_name && r.author_id
      ? '<a class="fd-by" href="/profile?u=' + encodeURIComponent(r.author_id) + '">' + who + '</a>'
      : r.author_name ? '<button type="button" class="fd-by fd-ask">' + who + '</button>'
      : '<span class="fd-by">' + who + '</span>';
    var pid = esc(String(r.sighting_id).toLowerCase());
    var like = r.like ? '<span class="nfv-like" data-photo-like="' + pid + '"></span>' : '';
    var el = document.createElement('article');
    el.className = 'fd-post';
    el.innerHTML = '<div class="fd-post-top">' + by + like + '</div>' +
      '<div class="fd-ph-wrap"><a class="shelf-ph fd-ph" href="' + esc(c.u) + '" data-ev="feed-one"' + (r.like ? ' data-dbl-heart="' + pid + '"' : '') + '>' +
        img(c, true, i < 2) + badge(x) + (c.c ? '<span class="nfv-tag">' + esc(c.c) + '</span>' : '') + '</a>' +
        nfvSave(r.tree_id, c, esc) + '</div>' +
      '<a class="fd-title" href="' + esc(c.u) + '"><b>' + esc(c.n) + '</b>' +
        '<span class="fd-line" data-line="' + esc(r.tree_id) + '">' + esc(lineFor(r.tree_id)) + '</span></a>';
    return el;
  }
  // The story's first sentence under the tree's name, as the app's Feed post
  // prints it (Feed.swift; /api/story-lines/<lang>.json, lib/visitor-cards.ts).
  // Asked for once, the first time a post is drawn; posts drawn before it
  // arrives are filled when it does. A tree without one shows nothing.
  var LINES = null, linesAsked = false;
  function lineFor(id) {
    if (!linesAsked) {
      linesAsked = true;
      var lang = (document.documentElement.lang || 'en').slice(0, 2);
      fetch('/api/story-lines/' + lang + '.json').then(function (r) { return r.ok ? r.json() : {}; }, function () { return {}; })
        .then(function (m) {
          LINES = m || {};
          document.querySelectorAll('.fd-line[data-line]').forEach(function (s) {
            if (!s.textContent) s.textContent = LINES[s.getAttribute('data-line')] || '';
          });
        });
    }
    return (LINES && LINES[id]) || '';
  }

  // ---- People you may know (signed in) ------------------------------------
  function trees(n) { return n === 1 ? S.treesOne : S.treesMany.replace('{n}', n); }
  function loadPeople() {
    if (!token || people) return Promise.resolve();
    people = [];
    return api('/rest/v1/rpc/suggested_more', { method: 'POST', body: { skip: [], n: 12 } })
      .then(function (l) { people = Array.isArray(l) ? l : []; }, function () {});
  }
  function personFace(p, cls) {
    return face({ author_name: p.display_name, author_avatar: p.avatar_url }, cls);
  }
  function followBtn(p, cls) {
    return '<button type="button" class="' + cls + '" data-follow="' + esc(p.user_id) + '">' + esc(S.follow) + '</button>';
  }
  // FIND PEOPLE, not See all (Hidde, 2026-12-03: "je gaat naar een
  // zoekopdracht, niet see all"): the link opens Find people's search, so it
  // says so, with the magnifier, as the app's page is called Find people.
  function findLink() {
    return '<a class="fd-find" href="/account#people">' + I.search + '<span>' + esc(S.findPeople) + '</span></a>';
  }
  function strip() {
    if (!people || !people.length) return null;
    var el = document.createElement('section');
    el.className = 'fd-strip';
    el.innerHTML = '<div class="fd-strip-h"><h2>' + esc(S.peopleH) + '</h2>' + findLink() + '</div>' +
      '<div class="fd-cards">' + people.slice(0, 8).map(function (p) {
        return '<div class="fd-person"><button type="button" class="fd-x" aria-label="' + esc(S.notNow) + '">' + I.x + '</button>' +
          '<a class="fd-person-link" href="/profile?u=' + encodeURIComponent(p.user_id) + '">' + personFace(p, 'fd-pface') +
          '<b>' + esc(p.display_name) + '</b><span>' + esc(trees(p.trees)) + '</span></a>' +
          followBtn(p, 'profile-follow-btn') + '</div>';
      }).join('') + '</div>';
    return el;
  }
  function railHtml() {
    if (!token) {
      return '<div class="fd-join"><h2>' + esc(S.joinH) + '</h2><button type="button" class="profile-follow-btn fd-join-btn">' + esc(S.signIn) + '</button></div>';
    }
    if (!people || !people.length) return '';
    return '<div class="fd-rail-h"><h2>' + esc(S.peopleH) + '</h2>' + findLink() + '</div>' +
      people.slice(0, 5).map(function (p) {
        return '<div class="fd-row"><a class="fd-row-link" href="/profile?u=' + encodeURIComponent(p.user_id) + '">' + personFace(p, 'fd-rface') +
          '<span class="fd-rtext"><b>' + esc(p.display_name) + '</b><span>' + esc(trees(p.trees)) + '</span></span></a>' +
          followBtn(p, 'fd-follow-link') + '</div>';
      }).join('');
  }

  // ---- laying it out --------------------------------------------------------
  // The page at most 1300 wide (Hidde, 2026-12-08, "Ja, 1300 zonder kolom",
  // after AllTrails' 1240 and Unsplash's 1296 were measured on a 2560 screen).
  // THE SCREEN'S HEIGHT DECIDES three or four (Hidde, same day, on a laptop
  // with three: "je moet het wel kunnen zien dat er een nieuwe rij begint. Dus
  // of dat 3 of 4 breed is, geen idee"): our photographs are mostly upright
  // phone shots (3 by 4), so three of about 400 made one row taller than a
  // laptop screen. Three when the first row and the top of the next fit on
  // the screen the page opens on, else four (from a list of 1000 wide).
  function columns() {
    var w = list.clientWidth;
    if (w < 560) return 2;
    if (w < 1000) return 3;
    var gap = 16, peek = 120, caption = 56;
    var tile = (w - 2 * gap) / 3 * 4 / 3 + caption;
    var top = list.getBoundingClientRect().top + scrollY;
    return top + tile + gap + peek <= innerHeight ? 3 : 4;
  }
  // WHERE PEOPLE YOU MAY KNOW STANDS. In the grid a row between the
  // photographs on every width, never a right column (Hidde, 2026-12-08: the
  // rail took a third of a laptop's photographs): where the columns end
  // closest between row three and six, the last two photographs of each
  // column cut a little (a fifth at most) so the columns end on one line
  // above it (a row under uneven columns looked unnatural). One by one, the
  // right column beside the list from 1100 wide, as Instagram's desktop feed
  // (Hidde, same day: "daar had hij moeten blijven"), else the row after the
  // eighth post as the app has it.
  function railHere() { return view === 'one' && innerWidth >= 1100; }
  function wantStrip() { return !!token && chip === 'everyone' && !!people && people.length > 0 && !railHere(); }
  var stripped = false, firstSet = [], seen = [];
  function drop(el) {
    var low = cols[0];
    for (var k = 1; k < cols.length; k++) if (cols[k].offsetHeight < low.offsetHeight) low = cols[k];
    low.appendChild(el);
  }
  function spread() {
    var h = cols.map(function (c) { return c.offsetHeight; });
    return Math.max.apply(null, h) - Math.min.apply(null, h);
  }
  function level() {
    var b = cols.map(function (c) { return c.offsetHeight; });
    var target = Math.round(b.reduce(function (a, v) { return a + v; }, 0) / b.length);
    cols.forEach(function (c, i) {
      var need = target - b[i], last = [].slice.call(c.children, -2).reverse();
      last.forEach(function (t) {
        var im = need && t.querySelector('.shelf-ph img');
        if (!im) return;
        var h = im.offsetHeight, d = Math.max(-h * 0.2, Math.min(h * 0.2, need));
        im.style.aspectRatio = 'auto'; im.style.objectFit = 'cover'; im.style.height = (h + d) + 'px';
        need -= d;
      });
    });
  }
  function cutAt(k) {
    stripped = true;
    var s = strip();
    if (!s) return;
    var rest = firstSet.slice(k);
    rest.forEach(function (el) { el.remove(); });
    level();
    list.appendChild(s);
    newCols();
    rest.forEach(drop);
  }
  function bestCut() {
    var b = seen[0];
    seen.forEach(function (x) { if (x.s < b.s) b = x; });
    return b.k;
  }
  function place(x, i) {
    if (view === 'one') {
      if (i === 8 && wantStrip()) { var s1 = strip(); if (s1) list.appendChild(s1); }
      list.appendChild(post(x, i));
      return;
    }
    var el = tile(x);
    drop(el);
    if (stripped || !wantStrip()) return;
    firstSet.push(el);
    var k = i + 1;
    if (k >= 3 * ncols) seen.push({ k: k, s: spread() });
    if (k >= 6 * ncols) cutAt(bestCut());
  }
  function newCols() {
    var g = document.createElement('div');
    g.className = 'vp-grid fd-grid';
    cols = [];
    for (var i = 0; i < ncols; i++) { var c = document.createElement('div'); c.className = 'vp-col'; g.appendChild(c); cols.push(c); }
    list.appendChild(g);
  }
  function paint() {
    if (window.atPaintSaveButtons) window.atPaintSaveButtons();
    if (window.atPhotoLikes) window.atPhotoLikes.load();
  }
  function render() {
    page.classList.toggle('is-one', view === 'one');
    list.innerHTML = '';
    shown = [];
    stripped = false; firstSet = []; seen = [];
    ncols = columns();
    if (view === 'grid') newCols();
    rows.forEach(function (x) { if (passes(x)) { place(x, shown.length); shown.push(x); } });
    page.classList.toggle('has-rail', railHere());
    rail.innerHTML = railHere() ? railHtml() : '';
    status();
    paint();
  }
  function append(added) {
    added.forEach(function (x) { if (passes(x)) { place(x, shown.length); shown.push(x); } });
    status();
    paint();
  }
  function status() {
    // A page laid out inside the range: the row goes at the best point seen
    // so far (2026-12-14, "doet het heel vaak niet"). Waiting for six full
    // rows meant 4 columns needed 24 photographs, the first page carries 24
    // rows of which only the checked ones show (about 20), so the row waited
    // for page two, which loads only on scrolling, and then went in above
    // the reader, out of sight.
    if (view === 'grid' && !stripped && seen.length && wantStrip()) cutAt(bestCut());
    var empty = done && !shown.length;
    note.hidden = !empty;
    if (empty) {
      note.textContent = failed ? S.failed
        : chip === 'near' ? S.emptyNear
        : chip === 'following' ? (follows && Object.keys(follows).length ? S.emptyFollowing : S.emptyNoOne)
        : S.emptyAll;
      if (chip === 'following' && token && !(follows && Object.keys(follows).length)) {
        var s = strip(); if (s) list.appendChild(s);
      }
    }
    more.hidden = done;
    end.hidden = !(done && shown.length);
  }

  // ---- loading --------------------------------------------------------------
  function add(raw) {
    raw = Array.isArray(raw) ? raw : [];
    var added = [];
    raw.forEach(function (f) {
      var x = nfvFrom(f);
      if (!x.c.p || !x.r.checked) return;
      x.tree = f.kind === 'tree';
      x.lat = f.latitude; x.lng = f.longitude;
      rows.push(x); added.push(x);
    });
    var last = raw[raw.length - 1];
    if (last) cursor = { at: last.published_at, id: last.key };
    if (raw.length < N) done = true;
    append(added);
  }
  function next() {
    if (busy || done) return;
    busy = true;
    var body = { n: N };
    if (cursor) { body.before_at = cursor.at; body.before_key = cursor.id; }
    api('/rest/v1/rpc/feed', { method: 'POST', body: body }).then(add, function () { failed = true; done = true; status(); })
      .then(function () {
        busy = false;
        // A filter that keeps few rows keeps asking while the end is in sight.
        if (!done && more.getBoundingClientRect().top < innerHeight + 1200) next();
      });
  }
  function loadFollows() {
    if (!token || follows) return Promise.resolve();
    var who = fetch(SB + '/auth/v1/user', { headers: { 'apikey': KEY, 'Authorization': 'Bearer ' + token } })
      .then(function (r) { return r.ok ? r.json() : null; });
    return who.then(function (u) {
      me = u && u.id;
      if (!me) return;
      return api('/rest/v1/follows?select=followee&follower=eq.' + me + '&limit=1000').then(function (l) {
        follows = {}; (l || []).forEach(function (f) { follows[f.followee] = 1; });
      });
    }).catch(function () { follows = {}; });
  }

  // ---- controls -------------------------------------------------------------
  function setChip(c) {
    chip = c;
    document.querySelectorAll('.fd-chips .mf').forEach(function (b) {
      var on = b.dataset.chip === c;
      b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    render();
    if (!done && more.getBoundingClientRect().top < innerHeight + 1200) next();
  }
  function askSignIn(want) { if (window.atOpenSignIn) window.atOpenSignIn(null, null, want || null); }
  function setView(v, keep) {
    view = v;
    document.querySelectorAll('.fd-lanes .lane').forEach(function (l) {
      var on = l.dataset.view === v; l.classList.toggle('on', on); l.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    if (!keep) {
      var u = new URL(location.href);
      if (v === 'one') u.searchParams.set('view', 'one'); else u.searchParams.delete('view');
      history.replaceState(history.state, '', u);
    }
    render();
  }
  function follow(b) {
    var id = b.dataset.follow, on = b.classList.contains('on');
    if (!token || !me) { askSignIn(); return; }
    b.classList.toggle('on', !on);
    b.textContent = on ? S.follow : S.following;
    var call = on
      ? api('/rest/v1/follows?follower=eq.' + me + '&followee=eq.' + id, { method: 'DELETE' })
      : api('/rest/v1/follows', { method: 'POST', body: { follower: me, followee: id } });
    call.then(function () { if (follows) { if (on) delete follows[id]; else follows[id] = 1; } }, function () {
      b.classList.toggle('on', on); b.textContent = on ? S.following : S.follow;
    });
  }
  function bind() {
    document.querySelector('.fd-chips').addEventListener('click', function (e) {
      var b = e.target.closest('.mf'); if (!b) return;
      var c = b.dataset.chip;
      if (c === chip && c !== 'everyone') { setChip('everyone'); return; }
      if (c === 'following' && !token) { askSignIn({ kind: 'filter', filter: 'following' }); return; }
      if (c === 'near') {
        if (here) { setChip('near'); return; }
        if (!navigator.geolocation) { note.textContent = S.locationOff; note.hidden = false; return; }
        navigator.geolocation.getCurrentPosition(function (p) {
          here = { lat: p.coords.latitude, lng: p.coords.longitude }; setChip('near');
        }, function () { note.textContent = S.locationOff; note.hidden = false; }, { timeout: 10000 });
        return;
      }
      if (c === 'following') { loadFollows().then(function () { setChip('following'); }); return; }
      setChip(c);
    });
    document.querySelector('.fd-lanes').addEventListener('click', function (e) {
      var b = e.target.closest('.lane'); if (b && b.dataset.view !== view) setView(b.dataset.view);
    });
    document.addEventListener('click', function (e) {
      var t = e.target.closest && e.target;
      if (!t) return;
      if (t.closest('.fd-ask') || t.closest('.fd-join-btn')) { e.preventDefault(); askSignIn(); return; }
      var x = t.closest('.fd-x');
      if (x) { var card = x.closest('.fd-person'); if (card) card.remove(); return; }
      var f = t.closest('[data-follow]');
      if (f) { e.preventDefault(); follow(f); }
    });
    var resized, listW = list.clientWidth;
    addEventListener('resize', function () {
      clearTimeout(resized);
      // The cut photographs carry heights in pixels, so a grid that changed
      // width is laid out again.
      resized = setTimeout(function () {
        var w = list.clientWidth;
        if ((view === 'grid' && (columns() !== ncols || w !== listW)) || railHere() !== page.classList.contains('has-rail')) { listW = w; render(); }
      }, 150);
    });
  }

  function start() {
    page = document.getElementById('fd-page');
    list = document.getElementById('fd-list');
    rail = document.getElementById('fd-rail');
    more = document.getElementById('fd-more');
    end = document.getElementById('fd-end');
    note = document.getElementById('fd-note');
    if (!page) return;
    bind();
    if (new URL(location.href).searchParams.get('view') === 'one') setView('one', true); else render();
    var go = function () {
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (es) { if (es[0].isIntersecting) next(); }, { rootMargin: '1200px 0px' }).observe(more);
      }
      next();
    };
    // The server decides who is signed in (atCollection.gate); signed in, the
    // names come with the account id, People you may know loads, and a
    // Following asked for before the sign-in is switched on.
    var C = window.atCollection;
    var signedIn = function (s) {
      token = s.access_token;
      var pend = window.atPendingFilter === 'following';
      if (pend) window.atPendingFilter = null;
      Promise.all([loadPeople(), pend ? loadFollows() : null]).then(function () {
        if (pend) setChip('following'); else render();
      });
      go();
    };
    if (C && C.gate) C.gate(signedIn, go); else go();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
</script>`;
}
