// THE COUNTRIES under Collected and Want to visit, behind one icon at the end
// of the tabs, the app's CountryFilter.swift (Hidde, 2026-12-23: "dat de landen
// selectie niet altijd open staat maakt het ook wat rustiger"). A row of chips
// stood here. The icon opens a list; with a country chosen it is filled, with
// the name beside it, in ink. One country is nothing to choose: no icon.
// Markup: components/CountryFilter.astro. Used by /account and /profile.
//   atCountries(paneId, countries, total)   what a lane holds, once it is known
// A tree without data-k (one somebody added) stays under All countries.
import { icon } from "./icons";
import { countryOptions } from "./countries";
import { OURS } from "./profile-stats-js";

const CODES = Object.fromEntries(countryOptions().map((c) => [OURS[c.name] ?? c.name, c.code]));

export const COUNTRY_FILTER_JS = `
<script>
(function() {
  var btn = document.getElementById('country-filter'), sheet = document.getElementById('country-sheet');
  if (!btn || !sheet) return;
  var CODES = ${JSON.stringify(CODES)}, CHECK = ${JSON.stringify(icon("check", "bold"))}, GLOBE = ${JSON.stringify(icon("globe-hemisphere-east", "bold"))};
  var panes = ['pane-mine', 'pane-saved'], has = {}, on = null;
  var word = btn.querySelector('span'), list = sheet.querySelector('.cf-list');
  function esc(t) { return String(t).replace(/[&"<>]/g, function(c) { return { '&': '&amp;', '"': '&quot;', '<': '&lt;', '>': '&gt;' }[c]; }); }
  function pane() { return panes.filter(function(p) { return !document.getElementById(p).hidden; })[0]; }
  function paint() {
    var p = pane(), h = has[p];
    btn.hidden = !h || h.names.length < 2;
    btn.classList.toggle('on', on !== null);
    word.textContent = on || '';
    btn.setAttribute('aria-label', 'Country' + (on ? ', ' + on : ''));
    panes.forEach(function(id) {
      Array.prototype.forEach.call(document.getElementById(id).querySelectorAll('li'), function(li) {
        li.hidden = id === p && on !== null && li.getAttribute('data-k') !== on;
      });
    });
  }
  function row(name, label, n) {
    return '<li><button type="button" data-c="' + esc(name) + '" aria-pressed="' + ((name || null) === on) + '"><i>'
      + (name ? (CODES[name] ? '<img src="/flags/' + CODES[name].toLowerCase() + '.svg" alt="">' : '') : GLOBE)
      + '</i><b>' + esc(label) + '</b><span>' + n + '</span><em>' + CHECK + '</em></button></li>';
  }
  btn.onclick = function() {
    var h = has[pane()];
    list.innerHTML = row('', 'All countries', h.total) + h.names.map(function(k) { return row(k, k, h.n[k]); }).join('');
    sheet.showModal();
  };
  list.onclick = function(e) {
    var b = e.target.closest('button');
    if (!b) return;
    on = b.getAttribute('data-c') || null;
    sheet.close(); paint();
  };
  ['lane-mine', 'lane-saved'].forEach(function(id) {
    document.getElementById(id).addEventListener('click', function() { setTimeout(function() { on = null; paint(); }); });
  });
  window.atCountries = function(id, countries, total) {
    var n = {};
    countries.forEach(function(k) { if (k) n[k] = (n[k] || 0) + 1; });
    has[id] = { n: n, total: total, names: Object.keys(n).sort(function(a, b) { return n[b] - n[a] || (a < b ? -1 : 1); }) };
    if (on !== null && id === pane() && !n[on]) on = null;
    paint();
  };
})();
</script>
`;
