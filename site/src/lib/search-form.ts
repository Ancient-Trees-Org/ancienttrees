// The one search interaction (Hidde, 2026-08-01: "ik wil dezelfde interactie
// op home en hier en ik wil dat je die gelijk houdt"). Ported verbatim from
// search_form()/SEARCH_WIDGET_JS, build_site.py:2087-2225. One shared
// /search-index.json, so home and /explore cannot drift apart.
import { ui } from "./i18n";
import { chrome } from "./ui-strings";
import { icon } from "./icons";
import { SUPABASE_URL, SUPABASE_KEY } from "./site-config";

export function searchForm(ctx: string, inputId: string, formClass: string, lang: string, withButton = false): string {
  const { search, searchPlaceholder: placeholder } = chrome(lang);
  const ico = withButton
    ? `<button type="submit" class="search-ico" aria-label="${search}">` +
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">' +
      '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg></button>'
    : '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">' +
      '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg>';
  return (
    `<form class="${formClass} at-search" data-ctx="${ctx}" role="search" autocomplete="off">` +
    `${ico}` +
    `<input type="search" id="${inputId}" placeholder="${placeholder}"` +
    ` aria-label="${placeholder}" autocapitalize="off" autocorrect="off" spellcheck="false">` +
    `<div class="ats-drop" hidden></div></form>`
  );
}

/** The widget in the page's language, its heads and counts included
 * (2026-12-15). Place names stay as their pages write them. */
export function searchWidgetJs(lang = "en"): string {
  const U = ui(lang);
  const S = {
    title: U.emptyPlaceTitle, ask: U.emptyPlaceAsk, add: U.addTree, onMap: U.placeOnMap,
    nearest: U.nearestTree, kmFrom: U.kmFrom, none: U.searchNoMatch,
    explore: lang === "en" ? "/explore" : `/${lang}/explore`,
    recent: U.searchRecent, clearAll: U.searchClearAll, removeRecent: U.searchRemoveRecent,
    clear: U.searchClear, people: U.searchPeople,
    places: U.searchPlaces, species: chrome(lang).species, trees: U.searchTrees,
    nearYou: U.searchNearYou, nearMe: U.searchNearMe, nearMeSub: U.searchNearMeSub, start: U.searchStart,
    oneTree: U.searchOneTree, nTrees: U.searchNTrees, nCities: U.searchNCities, nPlaces: U.searchNPlaces, nMapped: U.searchNMapped,
  };
  return `
<script>
(function() {
  var STR = ${JSON.stringify(S)};
  // RECENT SEARCHES (Hidde, 2026-11-04: "i like all your proposals please
  // build"; drafts/design-2026-11-04 section 2). The account's last five
  // picks within 90 days, under the empty field, a cross per row and Clear
  // all, the Google Maps and Instagram convention. Table recent_searches
  // (supabase/recent-searches.sql), the rows the app's MapSearch reads and
  // writes too. Signed in only and through the one session door
  // (atCollection.gate): nothing is kept in the browser, only in this page's
  // memory, shared by every search field on it. A missing table (404/400)
  // answers with no rows and so no section.
  var SB = "${SUPABASE_URL}", KEY = "${SUPABASE_KEY}";
  var CLOCK = '${icon("clock-counter-clockwise", "bold")}', XI = '${icon("x", "bold")}';
  var REC = { rows: null, asked: false, s: null, paint: [] };
  function recHeaders(s, json) {
    var h = { 'apikey': KEY, 'Authorization': 'Bearer ' + s.access_token };
    if (json) { h['Content-Type'] = 'application/json'; h['Prefer'] = 'resolution=merge-duplicates,return=minimal'; }
    return h;
  }
  function recRepaint() { REC.paint.forEach(function(f) { try { f(); } catch (e) {} }); }
  function recLoad() {
    if (REC.asked) return;
    REC.asked = true;
    var c = window.atCollection;
    if (!c || !c.gate) { REC.rows = []; return; }
    c.gate(function(s) {
      REC.s = s;
      var since = new Date(Date.now() - 90 * 864e5).toISOString();
      fetch(SB + '/rest/v1/recent_searches?select=kind,key,label,sub&searched_at=gte.' + encodeURIComponent(since) +
            '&order=searched_at.desc&limit=5', { headers: recHeaders(s) })
        .then(function(r) { return r.ok ? r.json() : []; })
        .then(function(a) { REC.rows = Array.isArray(a) ? a : []; recRepaint(); })
        .catch(function() { REC.rows = []; });
    }, function() { REC.rows = []; });
  }
  function recSession() {
    var c = window.atCollection;
    return REC.s && c && c.session ? c.session() : null;
  }
  // A pick: to the top here at once, then upserted. keepalive, because a
  // pick usually leaves the page in the same moment.
  function recRecord(kind, key, label, sub) {
    var s = recSession();
    if (!s || !kind || !key) return;
    REC.rows = (REC.rows || []).filter(function(r) { return !(r.kind === kind && r.key === key); });
    REC.rows.unshift({ kind: kind, key: key, label: label, sub: sub });
    REC.rows = REC.rows.slice(0, 5);
    try {
      fetch(SB + '/rest/v1/recent_searches?on_conflict=user_id,kind,key', { method: 'POST', keepalive: true,
        headers: recHeaders(s, true),
        body: JSON.stringify({ kind: kind, key: key, label: label, sub: sub, searched_at: new Date().toISOString() }) })
        .catch(function() {});
    } catch (e) {}
  }
  function recRemove(kind, key) {
    var s = recSession();
    REC.rows = (REC.rows || []).filter(function(r) { return !(r.kind === kind && r.key === key); });
    if (!s) return;
    fetch(SB + '/rest/v1/recent_searches?kind=eq.' + encodeURIComponent(kind) + '&key=eq.' + encodeURIComponent(key),
          { method: 'DELETE', headers: recHeaders(s) }).catch(function() {});
  }
  function recClear() {
    var s = recSession();
    REC.rows = [];
    if (!s) return;
    // RLS keeps the delete to this person's rows; PostgREST wants a filter.
    fetch(SB + '/rest/v1/recent_searches?kind=not.is.null', { method: 'DELETE', headers: recHeaders(s) }).catch(function() {});
  }
  // Every .at-search on the page gets wired, so a second placement (a header
  // bar, the AllTrails pattern) needs no new script.
  // The fields stay wired across a soft page swap (soft-nav-js.ts): a map
  // page carries its own copy of this script among its page scripts, whose
  // listeners the swap removes, and the header's field (never swapped, and
  // already marked ready) went dead after a city picked on the map (Hidde,
  // 2026-12-07: "i looked for australia but cant click it"). So wiring is
  // never written down for removal, and the swap wires any field it brings.
  function wireAll() {
    var P = window.atPage, rec = P ? P.rec : 0;
    if (P) { P.rec = 0; }
    try { Array.prototype.forEach.call(document.querySelectorAll('form.at-search'), setup); }
    finally { if (P) { P.rec = rec; } }
  }
  wireAll();
  window.atSearchWire = wireAll;
  function setup(form) {
  if (form.getAttribute('data-ready')) return;
  form.setAttribute('data-ready', '1');
  var input = form.querySelector('input');
  var drop = form.querySelector('.ats-drop');
  var ctx = form.getAttribute('data-ctx');
  var IDX = null, loading = false, rows = [], active = -1;
  // Every other place there is: towns, counties, states, countries, postcodes
  // and slips of the finger (Hidde, 2026-12-17: "gewoon alles zoekbaar maken").
  // Asked of our own database (search_places, supabase/search-places.sql) only
  // when nothing of ours begins with what was typed; HAD keeps the answers of
  // this page. PINS is where our trees stand, for the nearest one. lastEmpty
  // remembers what the visitor met, so a search that ends there is logged as a
  // request: until 2026-10-25 only a clicked result was ever recorded, and a
  // dead end left no trace.
  var HAD = {}, askT = null, asked = null, PINS = null, pinsAsked = null, lastEmpty = null;
  function norm(s) {
    s = s.toLowerCase();
    try { s = s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); } catch (e) {}
    return s;
  }
  function escT(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function escA(s) { return escT(String(s == null ? '' : s)).replace(/"/g, '&quot;'); }
  // What a row is, for recent searches: its kind and the key both surfaces
  // share (city slug, country name, species name, tree id, "lat,lng").
  function rk(kind, key) { return ' data-rk="' + kind + '" data-rv="' + escA(key) + '"'; }
  // PEOPLE IN THE ONE SEARCH (Hidde, 2026-11-30: "Ja, bouw het"; CONVENTIONS.md
  // "People in the one search field"). Spotify's sections in one list, kept
  // quiet the way trees are: from three letters, only where a word of the
  // name begins, at most two, below everything of ours, and only for a
  // signed-in reader (names are signed-in only), public profiles only. Through
  // the server's door (search_public_people, supabase/search-public-people.sql),
  // the table read with public=true as fallback until that file is pasted.
  // Find people keeps the full list. The app's MapSearch draws the same rows.
  var PP = { q: null, rows: [], t: null };
  REC.paint.push(function() {
    if (document.activeElement !== input || !input.value.trim()) return;
    PP.q = null; show();
  });
  function peopleAsk(q) {
    if (PP.q === q) return;
    clearTimeout(PP.t);
    PP.q = q; PP.rows = [];
    if (q.length < 3) return;
    recLoad();
    var s = recSession();
    if (!s) return;
    var raw = input.value.trim();
    PP.t = setTimeout(function() {
      var h = { 'apikey': KEY, 'Authorization': 'Bearer ' + s.access_token, 'Content-Type': 'application/json' };
      var table = function() {
        return fetch(SB + '/rest/v1/profiles?select=user_id,display_name,avatar_url&public=is.true&display_name=ilike.*' +
                     encodeURIComponent(raw) + '*&limit=25', { headers: h })
          .then(function(r) { return r.ok ? r.json() : []; });
      };
      fetch(SB + '/rest/v1/rpc/search_public_people', { method: 'POST', headers: h, body: JSON.stringify({ q: raw, n: 6 }) })
        .then(function(r) { return r.ok ? r.json() : table(); }, table)
        .then(function(a) {
          if (PP.q !== q || !Array.isArray(a)) return;
          // Never yourself: the account id is the token's own subject.
          var me = null;
          try { me = JSON.parse(atob(s.access_token.split('.')[1].replace(/-/g, '+').replace(/_/g, '/'))).sub; } catch (e) {}
          PP.rows = a.filter(function(p) {
            var n = norm(p.display_name || '');
            return p.user_id !== me && (n.indexOf(q) === 0 || n.indexOf(' ' + q) !== -1);
          }).slice(0, 2);
          if (PP.rows.length && document.activeElement === input && norm(input.value.trim()) === q) show();
        })
        .catch(function() {});
    }, 250);
  }
  function peopleHtml() {
    if (!PP.rows.length) return '';
    return '<div class="ats-head">' + escT(STR.people) + '</div>' + PP.rows.map(function(p) {
      var name = String(p.display_name || '');
      var av = p.avatar_url
        ? '<span class="people-av ats-av" style="background-image:url(' + escA(String(p.avatar_url).replace(/[()'"]/g, '')) + ')"></span>'
        : '<span class="people-av ats-av">' + escT(name.charAt(0).toUpperCase()) + '</span>';
      return '<a class="ats-row ats-person" href="/profile?u=' + encodeURIComponent(p.user_id) + '">' + av +
             '<b>' + escT(name) + '</b></a>';
    }).join('');
  }
  function load() {
    if (IDX || loading) return;
    loading = true;
    fetch('/search-index.json').then(function(r) { return r.json(); })
      .then(function(j) { IDX = j; if (document.activeElement === input) show(); })
      .catch(function() { loading = false; });
  }
  function results(q) {
    // A hierarchy rather than one flat relevance list, which is what every
    // search-led map product does (Google Maps, AllTrails, Airbnb): places
    // first and always, then species, and an individual tree only when the
    // query is specific enough to be asking for one.
    var out = [];
    var places = [], species = [], trees = [];
    // A country answers to its name in every language too (IDX.kn, Hidde
    // 2026-12-08: "waarom kan ik suisse niet vinden"): Suisse, Zwitserland,
    // スイス. Start of any word, so Bretagne finds Grande-Bretagne; countries
    // are few enough that this never makes a wall.
    IDX.k.forEach(function(k) {
      var i = norm(k.country).indexOf(q);
      if (i === 0 || countryAlt(k.country)) places.unshift({kind: 'country', it: k});
      else if (i > 0) places.push({kind: 'country', it: k});
    });
    // A US state with its own page answers like a country, in every
    // language (IDX.r and IDX.sn, Hidde 2026-12-08): Californië, Kalifornien.
    (IDX.r || []).forEach(function(r) {
      if (norm(r.state).indexOf(q) === 0 || stateAlt(r.state)) places.push({kind: 'state', it: r});
    });
    IDX.c.forEach(function(c) {
      var i = norm(c.city).indexOf(q);
      if (i === 0) { places.push({kind: 'city', it: c}); return; }
      // The city's name in other languages (c.a), so Den Haag finds The Hague
      // and Firenze finds Florence. Start-of-name only, the same bar the
      // English name clears at i === 0, because a substring match across ten
      // spellings per city turns two letters into a wall of results. The row
      // still shows the English name: that is what the page is called.
      var alt = c.a && c.a.some(function(n) { return norm(n).indexOf(q) === 0; });
      if (alt) { places.push({kind: 'city', it: c}); return; }
      if (i > 0 || norm(c.country).indexOf(q) === 0 || countryAlt(c.country) ||
          (c.st && (norm(c.st).indexOf(q) === 0 || stateAlt(c.st)))) places.push({kind: 'city', it: c});
    });
    // A species answers to its common name OR its scientific name (2026-10-03,
    // a reader asked for Latin names). The convention is iNaturalist's
    // autocomplete, which matches either and says which one it matched. Latin
    // matches on the start of any word, so "robur" finds Quercus robur the way
    // a botanist would type it; the common name keeps its start-of-name bar.
    // Its name in any of our languages answers too (s.a, 2026-10-31: Hidde
    // often does not know the English name), on the start of any word, and
    // the row then says which name matched, iNaturalist's matched_term.
    function countryAlt(country) {
      return ((IDX.kn && IDX.kn[country]) || []).some(function(n) {
        var x = norm(n); return x.indexOf(q) === 0 || x.indexOf(' ' + q) !== -1 || x.indexOf('-' + q) !== -1;
      });
    }
    function stateAlt(state) {
      return ((IDX.sn && IDX.sn[state]) || []).some(function(n) {
        var x = norm(n); return x.indexOf(q) === 0 || x.indexOf(' ' + q) !== -1 || x.indexOf('-' + q) !== -1;
      });
    }
    function wordStart(name) { var x = norm(name); return x.indexOf(q) === 0 || x.indexOf(' ' + q) !== -1 || x.indexOf('-' + q) !== -1; }
    IDX.s.forEach(function(s) {
      var l = norm(s.l || '');
      if (norm(s.n).indexOf(q) === 0) species.push({kind: 'species', it: s});
      else if (l && (l.indexOf(q) === 0 || l.indexOf(' ' + q) !== -1)) species.push({kind: 'species', it: s});
      else {
        var hit = (s.a || []).filter(wordStart)[0];
        if (hit) species.push({kind: 'species', it: s, via: hit});
      }
    });
    // Trees only earn a slot once the query is specific: at least four
    // characters, matching the start of a word in the name, and never
    // crowding out a place that matched.
    if (q.length >= 4) {
      IDX.t.forEach(function(t) {
        var n = norm(t.n);
        if (n.indexOf(q) === 0 || n.indexOf(' ' + q) !== -1) trees.push({kind: 'tree', it: t});
      });
    }
    // Two species beside six places, six when no place matched: the app's
    // budget (MapSearch.swift), ported back so "quercus" shows the oaks rather
    // than two of them. The lists were already the same eight rows otherwise.
    var p = places.slice(0, 6);
    out = p.concat(species.slice(0, p.length ? 2 : 6));
    var room = 8 - out.length;
    if (room > 0) out = out.concat(trees.slice(0, Math.min(room, places.length ? 2 : 5)));
    return out;
  }

  function loadPins() {
    if (!pinsAsked) {
      pinsAsked = fetch('/api/pins.json').then(function(r) { return r.ok ? r.json() : []; })
        .then(function(j) { PINS = j; }, function() { PINS = []; });
    }
    return pinsAsked;
  }
  function askPlaces(q) {
    if (asked === q) return;
    asked = q;
    clearTimeout(askT);
    var raw = input.value.trim().slice(0, 80);
    askT = setTimeout(function() {
      // Whose 72500 comes first: the country in the browser's own language.
      var near = (String(navigator.language || '').split('-')[1] || '').toUpperCase();
      var a = fetch(SB + '/rest/v1/rpc/search_places', { method: 'POST',
        headers: { 'apikey': KEY, 'Content-Type': 'application/json' },
        body: JSON.stringify({ q: raw, n: 6, near: near || null }) })
        .then(function(r) { return r.ok ? r.json() : []; }, function() { return []; });
      Promise.all([a, loadPins()]).then(function(got) {
        HAD[q] = Array.isArray(got[0]) ? got[0] : [];
        if (document.activeElement === input && norm(input.value.trim()) === q) show();
      });
    }, 180);
  }
  function km(a, b, c, d) {
    var R = Math.PI / 180, h = Math.pow(Math.sin((c - a) * R / 2), 2) +
      Math.cos(a * R) * Math.cos(c * R) * Math.pow(Math.sin((d - b) * R / 2), 2);
    return 12742 * Math.asin(Math.sqrt(h));
  }
  function hide() {
    if (lastEmpty) { at.track('search-' + lastEmpty.kind + '-' + ctx, lastEmpty.q.slice(0, 60)); lastEmpty = null; }
    drop.hidden = true; active = -1;
  }
  function fill(s, v) { return s.replace(/\\{(\\w+)\\}/g, function(m, k) { return v[k] !== undefined ? v[k] : m; }); }
  function cnt(s, n) { return escT(fill(s, { n: n })); }
  function treeN(n) { return cnt(n === 1 ? STR.oneTree : STR.nTrees, n); }
  // One list of our own rows under their heads; lastKind lets a caller
  // continue a section it already opened.
  function listHtml(res, lastKind) {
    return res.map(function(r) {
      var name, sec, head = '';
      if (r.kind === 'country') {
        name = r.it.country;
        sec = cnt(STR.nCities, r.it.cities) + ' &middot; ' + treeN(r.it.n);
      } else if (r.kind === 'state') {
        name = r.it.state;
        sec = cnt(STR.nPlaces, r.it.places) + ' &middot; ' + treeN(r.it.n) + ' &middot; United States';
      } else if (r.kind === 'city') {
        name = r.it.city;
        sec = treeN(r.it.n) + ' &middot; ' + escT(r.it.country);
      } else if (r.kind === 'species') {
        name = r.it.n;
        // The scientific name under the common one, in italics, which is how
        // iNaturalist lays out a taxon row; it is also the only way a person
        // who typed the Latin can see why this row answered.
        sec = (r.via ? escT(r.via) + ' &middot; ' : '') +
              (r.it.lh ? r.it.lh + ' &middot; ' : '') + cnt(STR.nMapped, r.it.count);
      } else {
        name = r.it.n;
        sec = escT(r.it.c);
      }
      var label = (r.kind === 'country' || r.kind === 'state' || r.kind === 'city') ? STR.places
                : r.kind === 'species' ? STR.species : STR.trees;
      if (label !== lastKind) { head = '<div class="ats-head">' + escT(label) + '</div>'; lastKind = label; }
      // A place row says which place it is, so the search on /explore can
      // move the map there instead of leaving it (go() below).
      var pk = r.kind === 'country' ? ' data-pk="country" data-pv="' + escT(r.it.country).replace(/"/g, '&quot;') + '"'
             : r.kind === 'city' ? cityPk(r.it)
             : r.kind === 'tree' ? ' data-pk="tree" data-pv="' + escA(r.it.i) + '"' : '';
      // A country opens the map on that country, never its page (Hidde,
      // 2026-11-01: "interessanter om op de kaart te komen", as Airbnb does).
      // A city still opens its page, which is itself a map with the walk; a
      // place with one tree has none and opens the map (cityHref).
      var href = r.kind === 'country' ? STR.explore + '#country=' + encodeURIComponent(r.it.country)
        : r.kind === 'city' ? cityHref(r.it) : '/' + r.it.u;
      var key = r.kind === 'country' ? r.it.country : r.kind === 'city' ? r.it.u : r.kind === 'species' ? r.it.n : r.it.i;
      // A state opens its page and is not kept in recent searches: their
      // table takes city, country, species, tree and place only
      // (supabase/recent-searches.sql).
      var rec = r.kind === 'state' ? '' : rk(r.kind, key);
      return head + '<a class="ats-row"' + pk + rec + ' href="' + href + '"><b>' + escT(name) + '</b><span>' + sec + '</span></a>';
    }).join('');
  }
  // The row of ours a place from the list stands for: our city of that name on
  // that spot, our state page, our country. Ours always wins over "show on map".
  function oursFor(p) {
    var w = norm(p.name);
    if (p.kind === 'k') {
      var k = IDX.k.filter(function(x) { return x.country === p.name; })[0];
      return k ? {kind: 'country', it: k} : null;
    }
    if (p.kind === 'r' && p.country === 'United States') {
      var s = (IDX.r || []).filter(function(x) { return x.state === p.name; })[0];
      return s ? {kind: 'state', it: s} : null;
    }
    if (p.kind !== 't' && p.kind !== 'n') return null;
    var c = IDX.c.filter(function(x) {
      return x.p && x.country === p.country && km(x.p[0], x.p[1], p.lat, p.lng) < 60 &&
        (norm(x.city) === w || (x.a || []).some(function(n) { return norm(n) === w; }));
    })[0];
    return c ? {kind: 'city', it: c} : null;
  }
  function placeRow(p) {
    var land = p.kind === 'k' ? '' : (p.region && p.region !== p.name ? p.region + ', ' : '') + p.country;
    // A town and a postcode area at a town's zoom; a county or a country as
    // far out as it needs. Only a town is kept in recent searches.
    return row(p.name, (land ? escT(land) + ' &middot; ' : '') + escT(STR.onMap),
               STR.explore + '#@' + p.lat + ',' + p.lng + ',' + p.zoom + 'z,' + encodeURIComponent(p.name), null,
               p.kind === 't' ? rk('place', (+p.lat).toFixed(4) + ',' + (+p.lng).toFixed(4)) : '');
  }
  // What the list answers: our own places first in it, then the rest on the
  // map. A town we hold no tree for, asked for by name, gets the grey card of an
  // empty notes section (the same ask, the same look) and the nearest tree
  // (Hidde, 2026-10-25). A guess at a typing error gets rows and no card.
  function placeAnswer(q, res) {
    var ours = [], rest = [], seen = {};
    (HAD[q] || []).forEach(function(p) {
      var o = oursFor(p), id = o ? o.kind + (o.it.u || '') : p.kind === 't' ? p.name + p.lat : p.name + p.country;
      if (seen[id]) return;
      seen[id] = 1;
      // "jamiaca" is Jamaica, though a guess further down is a place of ours.
      if (o && p.how === 'close' && rest.length) return;
      if (o) ours.push(o); else rest.push(p);
    });
    if (!ours.length && !rest.length) return '';
    var how = HAD[q][0].how, top = HAD[q][0], html = '', near = null, close = Infinity;
    // Cedar, Linden and Olive are towns as well: the tree was meant.
    if (res.some(function(r) { return r.kind === 'species'; })) {
      return listHtml(res, null) + (ours.length ? listHtml(ours, null) : '') +
        (rest.length ? '<div class="ats-head">' + escT(STR.places) + '</div>' + rest.slice(0, 3).map(placeRow).join('') : '');
    }
    if (!ours.length && top.kind === 't' && how !== 'close' && how !== 'part') {
      var pages = {};
      IDX.t.forEach(function(t) { pages[t.i] = t; });
      var best = Infinity;
      (PINS || []).forEach(function(x) {
        if (Math.abs(x[2] - top.lat) > Math.max(1, best / 100)) return;
        var d = km(top.lat, top.lng, x[2], x[1]);
        if (d < close) close = d;
        if (d < best && pages[x[0]]) { best = d; near = pages[x[0]]; }
      });
      if (!near) (PINS || []).forEach(function(x) {
        var d = km(top.lat, top.lng, x[2], x[1]);
        if (d < best && pages[x[0]]) { best = d; near = pages[x[0]]; }
      });
      // A town with one of our trees inside 5 km is not empty, whatever its name.
      if (close >= 5 && PINS && PINS.length) {
        lastEmpty = {kind: 'empty', q: q};
        html += '<div class="ats-card td-notes-empty">' +
          '<span class="td-notes-empty-ic" aria-hidden="true">${icon("tree", "regular")}</span>' +
          '<p class="td-notes-empty-t">' + escT(fill(STR.title, {place: top.name})) + '</p>' +
          '<p class="td-notes-empty-s">' + escT(STR.ask) + '</p>' +
          '<div class="td-notes-empty-act"><a class="addphoto-btn quiet td-note-ask ats-go" data-ev="empty-place-add" href="/contribute?kind=tree&city=' +
          encodeURIComponent(top.name) + '">${icon("plus", "bold")}<span>' + escT(STR.add) + '</span></a></div></div>';
      }
      best = Math.round(best);
    }
    if (ours.length) html += listHtml(ours.slice(0, 6), null);
    if (rest.length) {
      html += (ours.length ? '' : '<div class="ats-head">' + escT(STR.places) + '</div>') +
        rest.slice(0, Math.max(2, 5 - ours.length)).map(placeRow).join('');
    }
    if (near) {
      html += '<div class="ats-head">' + escT(STR.nearest) + '</div>' +
              row(near.n, escT(fill(STR.kmFrom, {km: best, place: top.name})) + ' &middot; ' + escT(near.c), '/' + near.u,
                  null, rk('tree', near.i));
    }
    // Our places that only contain the letters (Oberndorf for "bern") go: the
    // visitor meant the town. Trees follow the nearest tree.
    return html + listHtml(res.filter(function(r) { return r.kind === 'tree'; }), null);
  }

  // The zero-query state: what the dropdown shows the moment the field is
  // focused and still empty (Hidde, 2026-08-14, asking whether it is
  // conventional; it is). Google Maps, Airbnb, AllTrails and Booking all do
  // this, for the same reason it matters here: an empty field asks the
  // visitor to already know what we hold, and nobody arriving knows we have
  // Cadiz. Order is theirs too: what you looked at last, then where you are,
  // then somewhere to start.
  // WHAT YOU LOOKED AT LAST, on the account (2026-11-04). The browser-local
  // three rows of 2026-09-02 stay gone: the browser holds nothing but the
  // session token, and these rows live in recent_searches. Each is read
  // against today's index, so its sub line is today's and a place that is no
  // longer ours drops out.
  function recents() {
    if (!REC.rows || !IDX) return [];
    var out = [];
    REC.rows.forEach(function(r) {
      var it, h;
      if (r.kind === 'city') {
        it = IDX.c.filter(function(c) { return c.u === r.key; })[0];
        if (it) h = { n: it.city, s: treeN(it.n) + ' &middot; ' + escT(it.country), u: cityHref(it), pk: cityPk(it) };
      } else if (r.kind === 'country') {
        it = IDX.k.filter(function(k) { return k.country === r.key; })[0];
        if (it) h = { n: it.country, s: cnt(STR.nCities, it.cities) + ' &middot; ' + treeN(it.n),
                      u: STR.explore + '#country=' + encodeURIComponent(it.country),
                      pk: ' data-pk="country" data-pv="' + escA(it.country) + '"' };
      } else if (r.kind === 'species') {
        it = IDX.s.filter(function(s) { return s.n === r.key; })[0];
        if (it) h = { n: it.n, s: (it.lh ? it.lh + ' &middot; ' : '') + cnt(STR.nMapped, it.count), u: '/' + it.u };
      } else if (r.kind === 'tree') {
        it = IDX.t.filter(function(t) { return t.i === r.key; })[0];
        if (it) h = { n: it.n, s: escT(it.c), u: '/' + it.u, pk: ' data-pk="tree" data-pv="' + escA(it.i) + '"' };
      } else if (r.kind === 'place') {
        var ll = String(r.key).split(',');
        if (ll.length === 2 && r.label) h = { n: r.label, s: escT(r.sub || STR.onMap),
          u: STR.explore + '#@' + ll[0] + ',' + ll[1] + ',' + encodeURIComponent(r.label) };
      }
      if (h) { h.kind = r.kind; h.key = r.key; out.push(h); }
    });
    return out;
  }
  // Where a place of ours opens. One with a single tree has no page, and its
  // address only redirects to that tree (lib/place-page.ts), so it opens the
  // map on the place, at the zoom a city flies to, with the tree on it (Hidde,
  // 2026-12-20, Etoy). c.o says so (search-index.json).
  function cityHref(c) {
    return c.o ? STR.explore + '#@' + c.o[0].toFixed(5) + ',' + c.o[1].toFixed(5) + ',13z,' + encodeURIComponent(c.city) : '/' + c.u;
  }
  // A city with a page is flown to on a map (atMapPlace); one without is the
  // link above on every page.
  function cityPk(c) { return c.o ? '' : ' data-pk="city" data-pv="' + escA(c.u) + '"'; }
  function row(name, sub, url, cls, attrs) {
    return '<a class="ats-row' + (cls ? ' ' + cls : '') + '"' + (attrs || '') + ' href="' + url + '">' +
           '<b>' + escT(name) + '</b><span>' + sub + '</span></a>';
  }
  function recentHtml(rec) {
    return '<div class="ats-head ats-head-rec">' + escT(STR.recent) +
      '<button type="button" class="ats-clear">' + escT(STR.clearAll) + '</button></div>' +
      rec.map(function(r) {
        return '<div class="ats-rec"><a class="ats-row"' + (r.pk || '') + rk(r.kind, r.key) + ' href="' + r.u + '">' +
          '<span class="ats-ic">' + CLOCK + '</span>' +
          '<span class="ats-rec-t"><b>' + escT(r.n) + '</b><span>' + r.s + '</span></span></a>' +
          '<button type="button" class="ats-x"' + rk(r.kind, r.key) + ' aria-label="' +
          escA(STR.removeRecent.replace('{name}', r.n)) + '">' + XI + '</button></div>';
      }).join('') + '<div class="ats-sep"></div>';
  }
  REC.paint.push(function() { if (document.activeElement === input && !input.value.trim()) showEmpty(); });
  function showEmpty() {
    load();
    recLoad();
    if (!IDX) return;
    var html = '';
    var rec = recents();
    if (rec.length) html += recentHtml(rec);
    html += '<div class="ats-head">' + escT(STR.nearYou) + '</div>' +
            row(STR.nearMe, escT(STR.nearMeSub), STR.explore + '#near', 'ats-near');
    // The most VISITED pages, not the deepest (Hidde, 2026-09-26): the v field is
    // their search traffic, refreshed daily. Tree count only breaks ties and
    // fills in for pages nobody has visited yet. The app sorts the same way.
    var top = IDX.c.slice().sort(function(a, b) {
      return (b.v || 0) - (a.v || 0) || b.n - a.n;
    }).slice(0, 5);
    html += '<div class="ats-head">' + escT(STR.start) + '</div>';
    html += top.map(function(c) {
      return row(c.city, treeN(c.n) + ' &middot; ' + escT(c.country), cityHref(c),
                 null, rk('city', c.u));
    }).join('');
    drop.innerHTML = html;
    drop.hidden = false;
    rows = Array.prototype.slice.call(drop.querySelectorAll('.ats-row'));
    active = -1;
  }

  function show() {
    var q = norm(input.value.trim());
    if (!q) { PP.q = null; PP.rows = []; showEmpty(); return; }
    load();
    peopleAsk(q);
    if (!IDX) return;
    var res = results(q);
    // "the new forest" is our New Forest; The Hague answered above already.
    if (!res.length && /^the .{3}/.test(q)) res = results(q.slice(4));
    active = -1;
    lastEmpty = null;
    // The empty-place answer comes up when none of OUR places begins with what
    // was typed: "Bern" finds Oberndorf and a linden in Vilnius by their
    // letters, but the visitor meant the town.
    var strong = res.some(function(r) {
      if (r.kind === 'state') return norm(r.it.state).indexOf(q) === 0 ||
        ((IDX.sn && IDX.sn[r.it.state]) || []).some(function(n) { return norm(n).indexOf(q) === 0; });
      if (r.kind === 'country') return norm(r.it.country).indexOf(q) === 0 ||
        ((IDX.kn && IDX.kn[r.it.country]) || []).some(function(n) { return norm(n).indexOf(q) === 0; });
      if (r.kind !== 'city') return false;
      // A US place found by its state's name ("florida") is ours as surely:
      // without this, Colombia's Floridablanca led the list.
      if (r.it.st && (norm(r.it.st).indexOf(q) === 0 ||
          ((IDX.sn && IDX.sn[r.it.st]) || []).some(function(n) { return norm(n).indexOf(q) === 0; }))) return true;
      // And a place found by its country's name where the country has no
      // row of its own ("noorwegen" finds Norway's places).
      if (norm(r.it.country).indexOf(q) === 0 ||
          ((IDX.kn && IDX.kn[r.it.country]) || []).some(function(n) { return norm(n).indexOf(q) === 0; })) return true;
      // A name in another language counts only whole: Brno's "Bërno" begins
      // with "bern", and nobody typing Bern means Brno.
      return norm(r.it.city).indexOf(q) === 0 || (r.it.a && r.it.a.some(function(n) { return norm(n) === q; }));
    });
    var html = '', waits = false;
    if (!strong && q.length >= 3) {
      if (HAD[q]) html = placeAnswer(q, res);
      else { askPlaces(q); waits = true; }
    } else { asked = null; clearTimeout(askT); }
    if (!html) {
      if (!res.length) {
        // Somebody's name and nothing of ours: the people alone, no "no match".
        if (PP.rows.length) html = '';
        // Two letters match half the world's towns; wait for a third.
        else if (q.length < 3) { drop.hidden = true; rows = []; return; }
        // The answer is on its way: what stands there stays, and Enter waits.
        else if (waits) { rows = []; return; }
        else {
          lastEmpty = {kind: 'none', q: q};
          html = '<div class="ats-empty">' + escT(fill(STR.none, {q: input.value.trim()})) + '</div>';
        }
      } else {
        html = listHtml(res, null);
      }
    }
    html += peopleHtml();
    drop.innerHTML = html;
    drop.hidden = false;
    rows = Array.prototype.slice.call(drop.querySelectorAll('.ats-row'));
  }
  function shut() {
    drop.hidden = true; active = -1;
    input.blur();
    // The phone's full-screen search (the bar's details) closes, so the
    // map it covered can be seen moving (no page load closes it now).
    var dt = input.closest ? input.closest('details[open]') : null;
    if (dt) { dt.open = false; }
  }
  function go(row) {
    lastEmpty = null;
    // Only what was picked is recorded, never what was typed.
    var kind = row.getAttribute('data-rk');
    if (kind) {
      var nb = row.querySelector('b'), sb = row.querySelector('b + span');
      recRecord(kind, row.getAttribute('data-rv'), nb ? nb.textContent : '', sb ? sb.textContent : '');
    }
    at.track('search-' + ctx, norm(input.value.trim()).slice(0, 60));
    // On the map a place stays on the map (Airbnb, and our app): the map
    // frames it and the field keeps its name. A tree opens on the map with
    // its card (Google Maps, 2026-11-26). Anywhere else, and for a species,
    // the row is a link.
    var pk = row.getAttribute('data-pk');
    if (pk && window.atMapPlace && window.atMapPlace(pk, row.getAttribute('data-pv'))) {
      var b = row.querySelector('b');
      if (b) input.value = b.textContent;
      syncClr();
      shut();
      return;
    }
    // A town without trees and "Trees near me" are a hash on the map. Picked
    // on that map no page loads, so nothing closed the list: it stayed open
    // over the map it had just moved (2026-12-15).
    if (row.hash && row.pathname === location.pathname) { shut(); }
    window.location.href = row.getAttribute('href');
  }
  function mark(i) {
    rows.forEach(function(r) { r.classList.remove('active'); });
    if (i >= 0 && rows[i]) { rows[i].classList.add('active'); rows[i].scrollIntoView({block: 'nearest'}); }
    active = i;
  }
  // The clear cross, ours rather than the browser's (2026-11-22): grey, at
  // the pill's end, only while there is text. Clearing sends an input event,
  // so the map ends its search as it does for typing.
  var clr = document.createElement('button');
  clr.type = 'button'; clr.className = 'ats-clr'; clr.hidden = true;
  clr.setAttribute('aria-label', STR.clear); clr.innerHTML = XI;
  form.insertBefore(clr, drop);
  function syncClr() { clr.hidden = !input.value; }
  clr.addEventListener('mousedown', function(e) { e.preventDefault(); });
  clr.addEventListener('click', function() {
    input.value = '';
    input.dispatchEvent(new Event('input', { bubbles: true }));
    input.focus();
  });
  // The whole pill is the field: a press anywhere on it that is not the
  // cross, a button or the dropdown puts the caret in the input.
  form.addEventListener('mousedown', function(e) {
    if (e.target === input || drop.contains(e.target)) return;
    if (e.target.closest && e.target.closest('button')) return;
    e.preventDefault();
    input.focus();
    if (drop.hidden) { show(); }
  });
  // The index is fetched when a pointer comes near, so the first letters
  // typed find it there instead of waiting on the network.
  form.addEventListener('pointerenter', load);
  form.addEventListener('touchstart', load, { passive: true });
  input.addEventListener('input', syncClr);
  input.addEventListener('input', show);
  // A CLICK ON THE FIELD ALWAYS OPENS ITS LIST (Hidde, 2026-12-15: on the map
  // "de zoekbalk niet klikbaar"). The list opened on focus alone, and the
  // close 150 ms after a blur also ran when the field had been entered again
  // meanwhile: the field then had the caret and no list, and since a click on
  // a focused field gives no new focus, every further click did nothing.
  var hideT = null;
  input.addEventListener('focus', function() { clearTimeout(hideT); load(); show(); });
  input.addEventListener('click', function() { if (drop.hidden) { show(); } });
  input.addEventListener('blur', function() { clearTimeout(hideT); hideT = setTimeout(hide, 150); });
  input.addEventListener('keydown', function(e) {
    if (drop.hidden || !rows.length) return;
    if (e.key === 'ArrowDown') { e.preventDefault(); mark((active + 1) % rows.length); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); mark((active - 1 + rows.length) % rows.length); }
    else if (e.key === 'Escape') { hide(); }
  });
  drop.addEventListener('mousedown', function(e) {
    // The cross on a recent row, and Clear all: the field keeps focus and
    // the empty state redraws without them.
    var x = e.target.closest ? e.target.closest('.ats-x, .ats-clear') : null;
    if (x) {
      e.preventDefault();
      if (x.classList.contains('ats-clear')) recClear();
      else recRemove(x.getAttribute('data-rk'), x.getAttribute('data-rv'));
      showEmpty();
      return;
    }
    var b = e.target.closest ? e.target.closest('.ats-go') : null;
    if (b) {
      e.preventDefault();
      at.track(b.getAttribute('data-ev'), norm(input.value.trim()).slice(0, 60));
      lastEmpty = null;
      window.location.href = b.getAttribute('href');
      return;
    }
    var a = e.target.closest ? e.target.closest('.ats-row') : null;
    if (a) { e.preventDefault(); go(a); }
  });
  form.addEventListener('submit', function(e) {
    e.preventDefault();
    if (rows.length) { go(rows[active >= 0 ? active : 0]); }
    // Nothing typed yet: the search button puts you in the field, as
    // Google's and Airbnb's do, rather than doing nothing (Hidde, 2026-12-08,
    // the web's button walk found it dead).
    else if (input && !String(input.value || '').trim()) { input.focus(); }
  });
  }
})();
</script>
`;
}

export const SEARCH_WIDGET_JS = searchWidgetJs("en");
