// What somebody added, as numbers, on a profile (Hidde, 2026-12-22): fills the
// row and the sheet that components/ProfileStats.astro draws. The counts are the
// server's, profile_stats() (supabase/profile-stats.sql), never counted here;
// countries, species and the oldest trees are read from the trees' ids and
// /api/cards.json, as the iPhone reads them (Kit/ProfileStats.swift) and Android
// (account/ProfileStats.kt). Until that SQL is pasted the row stays hidden.
import { SUPABASE_URL, SUPABASE_KEY } from "./site-config";
import { icon } from "./icons";
import { countryOptions } from "./countries";

// "United Kingdom" to "gb": the flag beside a country's name, spelled our way.
export const OURS: Record<string, string> = { "Czechia": "Czech Republic", "Türkiye": "Turkey", "Congo - Kinshasa": "Democratic Republic of the Congo", "Myanmar (Burma)": "Myanmar" };
const CODES = Object.fromEntries(countryOptions().map((c) => [OURS[c.name] ?? c.name, c.code]));

const flat = (s: string) => s.replace(/\n/g, "").replace(/'/g, "");

export const PROFILE_STATS_JS = `
<script>
(function() {
  var C = window.atCollection, SB = '${SUPABASE_URL}', KEY = '${SUPABASE_KEY}';
  var CHEV = '${flat(icon("caret-right", "bold", "ic"))}', TREE = '${flat(icon("tree", "regular", "ic"))}',
      HEART = '${flat(icon("heart", "fill", "ic"))}', SEAL = '${flat(icon("seal-check", "fill", "ic"))}', CODES = ${JSON.stringify(CODES)};
  function el(id) { return document.getElementById(id); }
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"']/g, function(c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function num(n) { return Number(n || 0).toLocaleString('en-US'); }
  function track(n, v) { try { if (window.at && at.track) at.track(n, v); } catch (e) {} }
  function fill(root, s) {
    root.querySelectorAll('[data-stat]').forEach(function(b) {
      var k = b.getAttribute('data-stat'), n = s[k] || 0;
      b.querySelector('b').textContent = num(n);
      var w = b.querySelector('[data-one]');
      w.textContent = w.getAttribute(n === 1 ? 'data-one' : 'data-many');
      var seal = b.querySelector('.ff-seal');
      if (seal) seal.hidden = !n;
    });
  }
  function common(c) { return String(c.sp || '').replace(/\\s*\\(.*\\)\\s*$/, '').trim(); }

  // name: '' on your own. token: your own session, or nothing for a public profile.
  window.atProfileStats = function(uid, name, token) {
    var row = el('ps-row'), dlg = el('ps-sheet');
    if (!row || !dlg || !uid) return;
    fetch(SB + '/rest/v1/rpc/profile_stats', { method: 'POST',
      headers: { 'apikey': KEY, 'Authorization': 'Bearer ' + (token || KEY), 'Content-Type': 'application/json' },
      body: JSON.stringify({ uid: uid }) })
      .then(function(r) { return r.ok ? r.json() : null; })
      .then(function(s) {
        if (!s || !(s.found || s.photos || s.collected)) return;
        fill(row, s);
        row.hidden = false;
        window.dispatchEvent(new Event('resize'));   // the phone sheet measures its header
        row.onclick = function() { track('stats-open', name ? 'other' : 'mine'); open(s); };
        // Back from signing in after "Tell me when it's here": the press is finished.
        if (window.atPendingPlus) { window.atPendingPlus = null; open(s); tell(); }
      }).catch(function() {});

    function open(s) {
      el('ps-h').textContent = name ? name + "'s trees" : 'Your trees';
      fill(dlg, s);
      if (!dlg.open) dlg.showModal();
      onList(); land();
      C.catalogue().then(function(cards) { parts(s, cards); });
    }
  };

  // Hidde's order (2026-12-22): the counts, the leaderboard, the most loved
  // photograph, then what you collected. A part with nothing in it stays hidden.
  function kinds(trees, fact) {
    var by = {};
    trees.forEach(function(c) { var k = fact(c); if (k) (by[k] = by[k] || []).push(c); });
    return Object.keys(by).sort(function(a, b) { return by[b].length - by[a].length || (a < b ? -1 : 1); })
      .map(function(k) { return { n: k, t: by[k] }; });
  }
  function put(id, html, n) {
    var box = el(id);
    box.hidden = !html;
    (box.querySelector('.ps-in') || box.querySelector('.ps-grid')).innerHTML = html;
    var c = box.querySelector('h4 span');
    if (c) c.textContent = n || '';
  }
  function pic(c) { return '<span class="ps-pic">' + (c && c.p ? '<img src="' + esc(c.p) + '" alt="" loading="lazy">' : TREE) + '</span>'; }
  function link(c, cls, inner) { return c.u ? '<a class="' + cls + '" href="' + esc(c.u) + '">' + inner + '</a>' : '<div class="' + cls + '">' + inner + '</div>'; }
  function month(d) { return new Date(d + 'T12:00:00Z').toLocaleDateString('en-US', { month: 'long', year: 'numeric', timeZone: 'UTC' }); }

  function parts(s, cards) {
    var trees = (s.trees || []).map(function(id) { return cards[id]; }).filter(Boolean);
    var p = s.popular, pt = p && cards[p.tree];
    put('ps-popular', !pt ? '' : link(pt, 'ps-box ps-old-a ps-pop', '<span class="ps-pic"><img src="' + esc(p.photo) + '" alt="" loading="lazy"></span><span class="ps-t"><b>' +
      esc(pt.n) + '</b><span>' + esc(pt.c) + '</span></span><span class="ps-h">' + HEART + num(p.hearts) + '</span>'));
    var lands = kinds(trees, function(c) { return c.k; });
    put('ps-lands', lands.map(function(l) {
      return '<li>' + (CODES[l.n] ? '<img class="ps-flag" src="/flags/' + CODES[l.n].toLowerCase() + '.svg" alt="">' : '') + esc(l.n) + '</li>';
    }).join(''), lands.length);
    // Smaller as there are more (ProfileStatsPage.swift countries).
    el('ps-lands').querySelector('.ps-grid').className = 'ps-grid' + (lands.length > 10 ? ' ps-five ps-tiny' : lands.length > 4 ? ' ps-five' : '');
    var old = trees.filter(function(c) { return c.yr; }).sort(function(a, b) { return b.yr - a.yr; }).slice(0, 3);
    put('ps-old', old.map(function(c, i) {
      return link(c, 'ps-old-a', (old.length > 1 ? '<i>' + (i + 1) + '</i>' : '') + pic(c) + '<span class="ps-t"><b>' + esc(c.n) + '</b><span>' +
        esc([c.ag, c.c].filter(Boolean).join(' · ')) + '</span></span>' + (c.u ? CHEV : ''));
    }).join(''));
    function kind(c) { var n = common(c); return /^Unknown|^Mixed species$/.test(n) ? '' : n; }
    var sp = kinds(trees, kind), all = el('ps-all'), have = {};
    sp.forEach(function(k) { have[k.n] = 1; });
    // The ones still to collect, grey, most common first: ten trees or more on the
    // map, never a genus alone (ProfileStats.swift missing).
    var named = !sp.length ? [] : kinds(Object.keys(cards).map(function(id) { return cards[id]; }).filter(function(c) {
      return /\\(/.test(c.sp || '') && !/ sp\\./.test(c.sp); }), kind);
    // What part of them all they have, in whole percent (ProfileStats.swift share).
    var got = named.filter(function(k) { return have[k.n]; }).length;
    el('ps-share').textContent = got ? Math.max(1, Math.floor(got * 100 / named.length)) + '% of all species on Ancient Trees' : '';
    var grey = named.filter(function(k) {
      return k.t.length >= 10 && !have[k.n]; });
    // One picture per species, the one the species wears everywhere else.
    var faces = {}, pages = {};
    try { pages = JSON.parse(el('ps-pages').textContent); } catch (e) {}
    try { faces = JSON.parse(el('ps-faces').textContent); } catch (e) {}
    function face(k) { var f = cards[faces[k.n]]; return pic(f && f.p ? f : k.t.filter(function(c) { return c.p; })[0]); }
    // One without a photograph anywhere comes last, yours too (Hidde, 2026-12-23).
    function last(ks) {
      function seen(k) { var f = cards[faces[k.n]]; return (f && f.p) || k.t.some(function(c) { return c.p; }); }
      return ks.filter(seen).concat(ks.filter(function(k) { return !seen(k); }));
    }
    function species(mine, rest) {
      put('ps-kinds', last(mine.concat(rest)).map(function(k) {
        // Each leads to its page, where its trees are (the apps, which know
        // where you are, show the nearest first: ProfileStatsPage.swift find).
        var not = !have[k.n], inner = face(k) + '<span class="ps-name">' + esc(k.n) + '</span>' + (not ? '<span class="ps-sr">Not collected yet</span>' : '');
        return '<li' + (not ? ' class="ps-not"' : '') + '>' + (pages[k.n] ? '<a href="/species/' + esc(pages[k.n]) + '">' + inner + '</a>' : inner) + '</li>';
      }).join(''), sp.length);
    }
    var first = last(sp).slice(0, 8), next = last(grey).slice(0, 12 - first.length);
    species(first, next);
    all.hidden = sp.length + grey.length <= first.length + next.length;
    // What is used on this page: which part, never which tree (ProfileStatsPage.swift tap).
    [['ps-popular', 'popular'], ['ps-old', 'oldest'], ['ps-kinds', 'species']].forEach(function(x) {
      el(x[0]).onclick = function(e) {
        var a = e.target.closest('a');
        if (a) track('stats-tap', x[1] + (x[1] !== 'species' ? '' : a.parentNode.className === 'ps-not' ? '-grey' : '-mine'));
      };
    });
    all.onclick = function() { track('stats-tap', 'species-all'); species(sp, grey); all.hidden = true; };
    put('ps-looks', (s.ambassador || []).map(function(a) {
      return '<li class="ps-looks-li">' + SEAL + '<span class="ps-t"><b>' + esc(a.place) + '</b><span>Since ' + esc(month(a.since)) + '</span></span></li>';
    }).join(''));
  }

  // The country under Worldwide: where the computer says it is (/country.js).
  function land() {
    var b = el('ps-land');
    if (!b) return;
    function show() {
      var code = window.atCountryGuess && window.atCountryGuess();
      if (!code) return;
      Object.keys(CODES).forEach(function(n) { if (CODES[n] === code) b.textContent = n; });
      el('ps-land-flag').innerHTML = '<img src="/flags/' + code.toLowerCase() + '.svg" alt="">';
    }
    if (window.atCountryGuess) { show(); return; }
    var j = document.createElement('script');
    j.src = '/country.js'; j.onload = show;
    document.head.appendChild(j);
  }

  // THE LEADERBOARD, NOT HERE YET: the press puts the account on the list the
  // Plus question keeps (plus_waitlist, PlusAsk.astro), so nothing new is stored.
  var btn = el('ps-tell');
  function listed() { btn.hidden = true; el('ps-listed').hidden = false; }
  function ask() { el('ps-sheet').close(); if (window.atOpenSignIn) window.atOpenSignIn(null, 'feedback', { kind: 'plus' }); }
  function onList() {
    if (!btn || !C) return;
    C.gate(function(s) {
      fetch(SB + '/rest/v1/plus_waitlist?select=user_id', { headers: { 'apikey': KEY, 'Authorization': 'Bearer ' + s.access_token } })
        .then(function(r) { return r.ok ? r.json() : []; })
        .then(function(rows) { if (rows.length) listed(); }).catch(function() {});
    }, function() {});
  }
  function tell() {
    if (!btn || !C) return;
    C.gate(function(s) {
      btn.disabled = true;
      fetch(SB + '/rest/v1/plus_waitlist', { method: 'POST',
        headers: { 'apikey': KEY, 'Authorization': 'Bearer ' + s.access_token, 'Content-Type': 'application/json', 'Prefer': 'resolution=ignore-duplicates,return=minimal' },
        body: '{}' }).then(function(r) {
        btn.disabled = false;
        if (r.status === 401 || r.status === 403) { C.forget(); ask(); return; }
        // 409: already on the list from another device, which is the same answer.
        if (r.ok || r.status === 409) { track('plus-tellme', 'leaderboard'); listed(); }
      }).catch(function() { btn.disabled = false; });
    }, ask);
  }
  if (btn) btn.addEventListener('click', tell);
})();
</script>`;
