// What somebody added, as numbers, on a profile (Hidde, 2026-12-22): fills the
// row and the sheet that components/ProfileStats.astro draws. The counts are the
// server's, profile_stats() (supabase/profile-stats.sql), never counted here;
// places, species and the oldest tree are read from the trees' ids and
// /api/cards.json, as the iPhone reads them (Kit/ProfileStats.swift) and Android
// (account/ProfileStats.kt). Until that SQL is pasted the row stays hidden.
import { SUPABASE_URL, SUPABASE_KEY } from "./site-config";
import { icon } from "./icons";

const flat = (s: string) => s.replace(/\n/g, "").replace(/'/g, "");

export const PROFILE_STATS_JS = `
<script>
(function() {
  var C = window.atCollection, SB = '${SUPABASE_URL}', KEY = '${SUPABASE_KEY}';
  var CHEV = '${flat(icon("caret-right", "bold", "ic"))}', TREE = '${flat(icon("tree", "regular", "ic"))}';
  function el(id) { return document.getElementById(id); }
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"']/g, function(c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function num(n) { return Number(n || 0).toLocaleString('en-US'); }
  function track(n, v) { try { if (window.at && at.track) at.track(n, v); } catch (e) {} }
  function fill(root, s) {
    root.querySelectorAll('[data-stat]').forEach(function(b) {
      var k = b.getAttribute('data-stat'), n = s[k] || 0;
      if (k === 'hearts') b.hidden = s.hearts == null;   // nothing until the server counts them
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
      onList();
      C.catalogue().then(function(cards) { where((s.trees || []).map(function(id) { return cards[id]; }).filter(Boolean)); });
    }
  };

  function where(trees) {
    var by = {}, lands = {}, kinds = {}, old = null;
    trees.forEach(function(c) {
      by[c.c] = (by[c.c] || 0) + 1; lands[c.k] = 1;
      if (common(c)) kinds[common(c)] = 1;
      if (c.yr && (!old || c.yr > old.yr)) old = c;
    });
    var places = Object.keys(by).sort(function(a, b) { return by[b] - by[a] || (a < b ? -1 : 1); });
    el('ps-where').hidden = !places.length;
    if (!places.length) return;
    var nl = Object.keys(lands).length;
    el('ps-where-line').textContent = (places.length === 1 ? '1 place' : places.length + ' places') + ' · ' +
      (nl === 1 ? '1 country' : nl + ' countries') + ' · ' + Object.keys(kinds).length + ' species';
    el('ps-places').innerHTML = places.slice(0, 5).map(function(p) {
      return '<li><span>' + esc(p) + '</span><i style="width:' + Math.max(8, Math.round(90 * by[p] / by[places[0]])) + 'px"></i><b>' + by[p] + '</b></li>';
    }).join('');
    el('ps-old').hidden = !old;
    if (!old) return;
    var inner = '<span class="ps-pic">' + (old.p ? '<img src="' + esc(old.p) + '" alt="" width="64" height="64" loading="lazy">' : TREE) + '</span>' +
      '<span class="ps-old-t"><b>' + esc(old.n) + '</b><span>About ' + num(old.yr) + ' years · ' + esc(old.c) + '</span></span>' + (old.u ? CHEV : '');
    el('ps-old-card').innerHTML = old.u ? '<a class="ps-box ps-old-a" href="' + esc(old.u) + '">' + inner + '</a>' : '<div class="ps-box ps-old-a">' + inner + '</div>';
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
