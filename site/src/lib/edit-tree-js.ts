// The script behind components/EditTreeSheet.astro: Edit tree for a tree you
// added yourself, Suggest an edit for one of ours (Hidde, 2026-11-30; contract
// drafts/design-2026-11-30-edit-tree/SPEC.md, reference Screens/EditTree.swift).
//
//   window.atEditTree.own(sid, { onSaved, onRemoved })
//       reads YOUR sightings row with your own session (RLS: own row only; a
//       row that is not yours never comes back), opens the form on it, and
//       PATCHes that row on Save. Photos added, deleted or given another month
//       are written at once, as in the app; Cancel does not undo them.
//   window.atEditTree.suggest(el)
//       opens the form on the tree the element's data-* describe, and on Send
//       inserts one tree_reports row (reason "suggested edit", one line per
//       changed field, lat/lng only when the pin moved).
//   window.atEditTree.pending(el)
//       the tree page's two yellow cards: "Your changes are pending" for the
//       owner while their row differs from the feed's `seen`, and "Your
//       suggestion is pending" while their own suggested edit is open.
//
// Nothing is kept in the browser (hard rule 11): the form holds what you type
// until Save or Send, and the account holds the rest.
//
// No backslash anywhere in this file: it is one template literal, and a
// single one would arrive in the page as something else (inline-scripts check).
import { SUPABASE_URL, SUPABASE_KEY } from "./site-config";

export const EDIT_TREE_JS = `
<script>
(function() {
  var SB = "${SUPABASE_URL}", KEY = "${SUPABASE_KEY}";
  var dlg = document.getElementById('et-sheet');
  if (!dlg) return;
  var W = dlg.dataset;
  var words = (document.getElementById('et-words') || {}).dataset || {};
  var form = dlg.querySelector('.et-form');
  var $ = function(sel) { return dlg.querySelector(sel); };
  var photoDlg = document.getElementById('et-photo');
  var confirmDlg = document.getElementById('et-confirm');
  var pinDlg = document.getElementById('et-pin');
  var LANG = (document.documentElement.lang || 'en').slice(0, 2);
  var MAX_EXTRAS = 3;

  var mode = null, row = null, ctx = {}, orig = {}, cur = { lat: 0, lng: 0 }, busy = false;

  function session() {
    if (window.atCollection && window.atCollection.session) return window.atCollection.session();
    return null;
  }
  function headers(s, json) {
    var h = { 'apikey': KEY, 'Authorization': 'Bearer ' + s.access_token };
    if (json) { h['Content-Type'] = 'application/json'; h['Prefer'] = 'return=minimal'; }
    return h;
  }
  function trim(v) { return String(v == null ? '' : v).trim(); }
  function oneLine(v) { return trim(v).split(String.fromCharCode(10)).join(' ').split(String.fromCharCode(13)).join(''); }

  // "4.2", "4,2", "4.2 m" and "420 cm" are the same trunk; a bare number
  // under 30 is metres. contribute.astro's parser and Sightings.girthCm.
  function girthCm(v) {
    var t = (v || '').toLowerCase().replace(',', '.').trim();
    if (!t) return null;
    var isCm = /cm$/.test(t), isM = !isCm && /m$/.test(t);
    var n = parseFloat(t.replace(/[^0-9.]/g, ''));
    if (!(n > 0)) return null;
    var r = Math.round(isCm ? n : (isM || n < 30 ? n * 100 : n));
    return (r >= 10 && r <= 5000) ? r : null;
  }
  // 420 -> "4.2", 415 -> "4.15", 400 -> "4" (Sightings.metres).
  function metres(cm) {
    if (!cm) return '';
    return String(Math.round(cm) / 100);
  }

  // "25", "25,5" and "25 m" are one tree; anything else is sent as written.
  function heightM(v) {
    var t = (v || '').toLowerCase().replace(',', '.').trim();
    if (!/^[0-9]+([.][0-9]+)? *m?$/.test(t)) return null;
    var n = Math.round(parseFloat(t) * 10) / 10;
    return (n >= 0.5 && n <= 130) ? n : null;
  }
  function line(lines, k, a, b) { lines.push(k + ': ' + (a || '(none)') + ' -> ' + (b || '(none)')); }
  // In centimetres, as the iPhone writes it (EditTree.swift SuggestEdit).
  function cm(v) { return v && (girthCm(v) ? String(girthCm(v)) : v); }
  function high(v) { return v && (heightM(v) ? String(heightM(v)) : v); }
  function measureLines(lines, a, b) {
    if (b.age !== a.age) line(lines, 'age', a.age, b.age);
    if (b.girth !== a.girth) line(lines, 'girth_cm', cm(a.girth), cm(b.girth));
    if (b.height !== a.height) line(lines, 'height_m', high(a.height), high(b.height));
  }

  function monthShort(m, y) {
    if (!(m >= 1 && m <= 12)) return '';
    var d = new Date(2000, m - 1, 15);
    var s = d.toLocaleDateString(LANG, { month: 'short' });
    return y ? s + ' ' + y : s;
  }
  function monthLong(m) {
    return new Date(2000, m - 1, 15).toLocaleDateString(LANG, { month: 'long' });
  }
  (function() {
    var sel = photoDlg && photoDlg.querySelector('.et-month');
    if (!sel) return;
    Array.prototype.forEach.call(sel.options, function(o) { o.textContent = monthLong(+o.value); });
  })();

  // THE SPECIES CHOOSER: the list the app's chooser reads (/api/species.json),
  // offered as you type. Loaded once, the first time the form opens.
  var speciesLoaded = false;
  function loadSpecies() {
    if (speciesLoaded) return;
    speciesLoaded = true;
    fetch('/api/species.json').then(function(r) { return r.ok ? r.json() : null; }).then(function(j) {
      var list = document.getElementById('et-species-list');
      if (!j || !list) return;
      var rows = Array.isArray(j) ? j : (j.species || []);
      var seen = {}, html = [];
      rows.forEach(function(x) {
        var c = x.common || x.c || x.name || '', l = x.latin || x.l || x.scientific || '';
        if (!c) return;
        var v = l ? c + ' (' + l + ')' : c;
        if (seen[v]) return;
        seen[v] = 1;
        var o = document.createElement('option');
        o.value = v;
        html.push(o.outerHTML);
      });
      list.innerHTML = html.join('');
    }).catch(function() {});
  }

  function values() {
    return {
      name: oneLine($('.et-name').value),
      species: trim($('.et-species').value),
      age: trim($('.et-age').value),
      girth: trim($('.et-girth').value),
      height: trim($('.et-height').value),
      note: $('.et-note').value,
      desc: trim($('.et-desc').value)
    };
  }
  // THE PAGE'S TEXT, read where it stands, so it costs no second copy in the
  // page. No text on this page (/t, /account): no Description field.
  function pageStory() {
    var el = document.querySelector('.td-story');
    return el ? trim(el.textContent) : '';
  }
  function moved() {
    return Math.abs(cur.lat - orig.lat) > 0.000001 || Math.abs(cur.lng - orig.lng) > 0.000001;
  }
  function dirty() {
    var v = values();
    return v.name !== orig.name || v.species !== orig.species || v.age !== orig.age
      || v.girth !== orig.girth || v.height !== orig.height || (mode === 'own' && v.note !== orig.note) || v.desc !== orig.desc || moved();
  }
  function status(text) {
    var el = $('.et-status');
    el.textContent = text || '';
    el.hidden = !text;
  }

  // THE SMALL MAP: not to be touched, the pin where it stands now.
  var mini = null, miniPin = null;
  // The one map (window.atEditMap in tree-map-js.ts), which answers null
  // where the browser cannot draw one.
  function oneMap(box, c, zoom, still) {
    return window.atEditMap ? window.atEditMap(box, c, zoom, still) : null;
  }
  function paintMap() {
    var box = $('.et-map');
    var c = [cur.lng, cur.lat];
    if (!mini) {
      mini = oneMap(box, c, 16, true);
      if (!mini) { box.hidden = true; return; }
      var el = document.createElement('div');
      el.className = 'pin pin-dot';
      miniPin = new maplibregl.Marker({ element: el }).setLngLat(c).addTo(mini);
    } else {
      mini.jumpTo({ center: c, zoom: 16 });
      miniPin.setLngLat(c);
      setTimeout(function() { mini.resize(); }, 30);
    }
  }

  function show(m) {
    mode = m;
    dlg.classList.toggle('is-suggest', m === 'suggest');
    Array.prototype.forEach.call(dlg.querySelectorAll('[data-own]'), function(el) { el.hidden = m !== 'own'; });
    Array.prototype.forEach.call(dlg.querySelectorAll('[data-suggest]'), function(el) { el.hidden = m !== 'suggest'; });
    $('.et-title').textContent = m === 'own' ? W.edit : W.suggest;
    $('.et-save').textContent = m === 'own' ? W.save : W.send;
    $('.et-save').disabled = false;
    status('');
    loadSpecies();
    if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
    grow();
    $('.et-body').scrollTop = 0;
    paintMap();
  }
  // The description's box is as tall as its text, so none of it is hidden
  // (Hidde, 2026-12-17: six rows showed the story from its middle).
  function grow() {
    var ta = $('.et-desc');
    ta.style.height = 'auto';
    if (ta.scrollHeight) ta.style.height = (ta.scrollHeight + ta.offsetHeight - ta.clientHeight) + 'px';
  }
  $('.et-desc').addEventListener('input', grow);
  window.addEventListener('resize', function() { if (dlg.open) grow(); });
  function fill(v) {
    $('.et-name').value = v.name || '';
    $('.et-species').value = v.species || '';
    $('.et-age').value = v.age || '';
    $('.et-girth').value = metres(v.girth_cm);
    $('.et-height').value = v.height_m || '';
    $('.et-note').value = v.note || '';
    $('.et-desc').value = v.desc || '';
    $('.et-desc-field').hidden = !v.desc;
    cur = { lat: +v.lat, lng: +v.lng };
    orig = values();
    orig.lat = cur.lat; orig.lng = cur.lng;
    $('.et-place').textContent = v.place || W.yourpin;
  }

  // ---- A tree you added: your own sightings row -------------------------
  function own(sid, opts) {
    var s = session();
    if (!s || !sid) return;
    ctx = opts || {};
    fetch(SB + '/rest/v1/sightings?select=id,user_id,tree_id,name,species,age,girth_cm,note,lat,lng,photo,sign_photo,extra_photos,extra_photo_months,taken_at'
          + '&id=eq.' + encodeURIComponent(sid), { headers: headers(s) })
      .then(function(r) { return r.ok ? r.json() : null; })
      .then(function(rows) {
        if (!rows || !rows[0]) return;
        row = rows[0];
        // The place line under the map, "in Amsterdam" as the app's form says
        // it (EditTree.swift), when the page knows it (your tree's page, /t).
        if (ctx.place) row.place = ctx.place;
        // Only on your tree's own page with us: there the text is this tree's.
        var src = document.querySelector('[data-et-tree]');
        ctx.page = src && src.dataset.sid && src.dataset.sid.toLowerCase() === String(row.id).toLowerCase() ? src.dataset : null;
        row.desc = ctx.page ? pageStory() : '';
        fill(row);
        show('own');
        paintPhotos();
      }).catch(function() {});
  }

  function sign(path, then) {
    var s = session();
    if (!s || !path) return;
    fetch(SB + '/storage/v1/object/sign/sightings/' + path, {
      method: 'POST', headers: headers(s, true), body: JSON.stringify({ expiresIn: 3600 })
    }).then(function(r) { return r.ok ? r.json() : null; }).then(function(j) {
      if (j && j.signedURL) then(j.signedURL.indexOf('http') === 0 ? j.signedURL : SB + '/storage/v1' + j.signedURL);
    }).catch(function() {});
  }
  var urls = {};
  function tile(path, caption, ref) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'et-tile et-shot';
    b.dataset.ref = ref;
    var box = document.createElement('span');
    box.className = 'et-tile-box';
    var img = document.createElement('img');
    img.alt = '';
    box.appendChild(img);
    var cap = document.createElement('span');
    cap.className = 'et-tile-cap';
    cap.textContent = caption || ' ';
    b.appendChild(box); b.appendChild(cap);
    if (urls[path]) img.src = urls[path];
    else sign(path, function(u) { urls[path] = u; img.src = u; });
    return b;
  }
  function leadMonth() {
    var d = new Date(row.taken_at);
    return isNaN(d) ? null : { m: d.getMonth() + 1, y: d.getFullYear() };
  }
  function paintPhotos() {
    var strip = $('.et-strip');
    Array.prototype.forEach.call(strip.querySelectorAll('.et-shot'), function(el) { el.remove(); });
    var extras = row.extra_photos || [], months = row.extra_photo_months || [];
    $('.et-add').hidden = extras.length >= MAX_EXTRAS;
    if (row.photo) {
      var lm = leadMonth();
      strip.appendChild(tile(row.photo, lm ? monthShort(lm.m, lm.y) : '', 'lead'));
    }
    extras.forEach(function(p, n) { strip.appendChild(tile(p, monthShort(months[n]), String(n))); });
  }
  function patch(body, done) {
    var s = session();
    if (!s || !row) return;
    body.updated_at = new Date().toISOString();
    fetch(SB + '/rest/v1/sightings?id=eq.' + encodeURIComponent(row.id), {
      method: 'PATCH', headers: headers(s, true), body: JSON.stringify(body)
    }).then(function(r) {
      if (!r.ok) throw new Error(r.status);
      done(true);
    }).catch(function() { done(false); });
  }

  // A file goes with its large copy, when there is one (sightings-large).
  function dropFile(p, s) {
    ['sightings', 'sightings-large'].forEach(function(b) {
      fetch(SB + '/storage/v1/object/' + b + '/' + p, { method: 'DELETE', headers: headers(s) }).catch(function() {});
    });
  }

  // One photograph: large, Taken in, and Delete for a further one.
  var viewing = null;
  dlg.addEventListener('click', function(e) {
    var t = e.target.closest && e.target.closest('.et-shot');
    if (!t || !row) return;
    viewing = t.dataset.ref;
    var path = viewing === 'lead' ? row.photo : (row.extra_photos || [])[+viewing];
    photoDlg.querySelector('img').src = urls[path] || '';
    var m = viewing === 'lead' ? (leadMonth() || {}).m : (row.extra_photo_months || [])[+viewing];
    photoDlg.querySelector('.et-month').value = String(m || (new Date().getMonth() + 1));
    photoDlg.querySelector('.et-photo-del').hidden = viewing === 'lead';
    photoDlg.showModal();
  });
  photoDlg.querySelector('.et-month').addEventListener('change', function(e) {
    var m = +e.target.value;
    if (viewing === 'lead') {
      var d = new Date(row.taken_at);
      if (isNaN(d)) d = new Date();
      d.setDate(Math.min(d.getDate(), 28));
      d.setMonth(m - 1);
      var iso = d.toISOString();
      patch({ taken_at: iso, taken_basis: 'photo' }, function(ok) {
        if (ok) { row.taken_at = iso; paintPhotos(); } else status(W.failed);
      });
    } else {
      var n = +viewing, files = row.extra_photos || [];
      var ms = (row.extra_photo_months || []).slice(0, files.length);
      while (ms.length < files.length) ms.push(null);
      ms[n] = m;
      patch({ extra_photo_months: ms }, function(ok) {
        if (ok) { row.extra_photo_months = ms; paintPhotos(); } else status(W.failed);
      });
    }
  });
  photoDlg.querySelector('.et-photo-del').addEventListener('click', function() {
    ask(words.photoTitle, words.photoBody, words.photoYes, words.cancel, function() {
      var n = +viewing, files = (row.extra_photos || []).slice(), ms = (row.extra_photo_months || []).slice();
      var gone = files.splice(n, 1)[0];
      if (ms.length > n) ms.splice(n, 1);
      var anyMonth = ms.some(function(x) { return x != null; });
      patch({ extra_photos: files.length ? files : null, extra_photo_months: anyMonth ? ms : null }, function(ok) {
        if (!ok) { status(W.failed); return; }
        row.extra_photos = files.length ? files : null;
        row.extra_photo_months = anyMonth ? ms : null;
        var s = session();
        if (s && gone) dropFile(gone, s);
        photoDlg.close();
        paintPhotos();
      });
    });
  });

  // Add a photograph: the same downsizing and private bucket as Add a photo.
  $('.et-file').addEventListener('change', function(e) {
    var f = e.target.files && e.target.files[0];
    var s = session();
    e.target.value = '';
    if (!f || !s || !row || !window.atDownsize) return;
    var files = (row.extra_photos || []).slice();
    if (files.length >= MAX_EXTRAS) return;
    (window.atPhotoDate || function(x, cb) { cb(null); })(f, function(taken) {
      window.atDownsize(f, 1600, function(blob, why) {
        if (!blob) { if (why !== 'not-theirs') status(W.failed); return; }
        var used = files.map(function(p) { var m = /-extra-([0-9]+)[.]jpg$/.exec(p); return m ? +m[1] : 0; });
        var k = Math.max.apply(null, [0].concat(used)) + 1;
        var path = row.user_id + '/' + row.id + '-extra-' + k + '.jpg';
        fetch(SB + '/storage/v1/object/sightings/' + path, {
          method: 'POST', body: blob,
          headers: { 'apikey': KEY, 'Authorization': 'Bearer ' + s.access_token,
                     'Content-Type': 'image/jpeg', 'x-upsert': 'true' }
        }).then(function(r) {
          if (!r.ok) throw new Error('upload');
          if (window.atSendLarge) window.atSendLarge(blob, path, SB, KEY, s.access_token);
          var ms = (row.extra_photo_months || []).slice(0, files.length);
          while (ms.length < files.length) ms.push(null);
          var d = taken ? new Date(taken) : null;
          ms.push(d && !isNaN(d) ? d.getMonth() + 1 : null);
          files.push(path);
          var anyMonth = ms.some(function(x) { return x != null; });
          urls[path] = URL.createObjectURL(blob);
          patch({ extra_photos: files, extra_photo_months: anyMonth ? ms : null }, function(ok) {
            if (!ok) { status(W.failed); return; }
            row.extra_photos = files;
            row.extra_photo_months = anyMonth ? ms : null;
            paintPhotos();
          });
        }).catch(function() { status(W.failed); });
      }, true);
    });
  });

  // Remove this tree: the row and its files, after the same question the app asks.
  $('.et-remove').addEventListener('click', function() {
    var title = (W.removeTitle || '').replace('{n}', row && row.name ? row.name : '');
    ask(title, words.removeBody, words.removeYes, words.keepIt, function() {
      var s = session();
      if (!s || !row) return;
      var gone = row;
      fetch(SB + '/rest/v1/sightings?id=eq.' + encodeURIComponent(gone.id), {
        method: 'DELETE', headers: headers(s, true)
      }).then(function(r) {
        if (!r.ok) throw new Error(r.status);
        [gone.photo, gone.sign_photo].concat(gone.extra_photos || []).filter(Boolean).forEach(function(p) {
          dropFile(p, s);
        });
        // And the lead's public copy (2026-12-23: it stayed).
        if (gone.photo) fetch(SB + '/storage/v1/object/shared-sightings/' + gone.photo, { method: 'DELETE', headers: headers(s) }).catch(function() {});
        close();
        if (ctx.onRemoved) ctx.onRemoved(gone.id);
      }).catch(function() { status(W.failed); });
    });
  });

  // ---- One of ours: Suggest an edit -------------------------------------
  function suggest(el) {
    var d = el.dataset;
    var go = function() {
      ctx = { tree: d.tree, name: d.name, city: d.city };
      row = null;
      fill({ name: d.name, species: d.species, age: d.age, girth_cm: +d.girth || null, height_m: d.height,
             lat: d.lat, lng: d.lng, place: d.place, desc: pageStory() });
      show('suggest');
    };
    var C = window.atCollection;
    var signIn = function() { if (window.atOpenSignIn) window.atOpenSignIn(d.name, 'feedback'); };
    if (C && C.gate) C.gate(go, signIn); else signIn();
  }
  function sendSuggestion() {
    var v = values(), lines = [];
    if (v.name !== orig.name) line(lines, 'name', orig.name, v.name);
    if (v.species !== orig.species) line(lines, 'species', orig.species, v.species);
    measureLines(lines, orig, v);
    var pin = moved();
    if (pin) line(lines, 'pin', orig.lat.toFixed(5) + ',' + orig.lng.toFixed(5), cur.lat.toFixed(5) + ',' + cur.lng.toFixed(5));
    if (v.desc !== orig.desc && v.desc) lines.push(descLine(v.desc));
    if (!lines.length) { close(); return; }
    busy = true;
    $('.et-save').disabled = true;
    postEdit(ctx, lines, pin, function(ok) {
      busy = false;
      if (!ok) { $('.et-save').disabled = false; status(W.failed); return; }
      close();
      suggested();
    });
  }
  // THE FACTS ROW'S ADD (Hidde, 2026-12-17): age, girth and height only, what
  // the page has filled in, sent as the same suggested edit. Who is signed in
  // is the server's answer, asked at the press (hard rule 11).
  function measures(el) {
    var box = document.getElementById('fact-dlg'), d = el.dataset;
    if (!box) return;
    var f = box.querySelector('form'), say = box.querySelector('.et-status'), send = box.querySelector('[type=submit]');
    var was = { age: trim(d.age), girth: metres(+d.girth || 0), height: trim(d.height) };
    var go = function() {
      f.elements.age.value = was.age; f.elements.girth.value = was.girth; f.elements.height.value = was.height;
      say.hidden = true; send.disabled = false;
      f.onsubmit = function(e) {
        e.preventDefault();
        if (send.disabled) return;
        var lines = [];
        measureLines(lines, was, { age: oneLine(f.elements.age.value), girth: trim(f.elements.girth.value), height: trim(f.elements.height.value) });
        if (!lines.length) { box.close(); return; }
        send.disabled = true;
        postEdit({ tree: d.tree, name: d.name, city: d.city }, lines, false, function(ok) {
          send.disabled = false;
          if (!ok) { say.textContent = W.failed; say.hidden = false; return; }
          box.close();
          suggested();
        });
      };
      box.showModal();
    };
    var C = window.atCollection;
    var signIn = function() { if (window.atOpenSignIn) window.atOpenSignIn(d.name, 'feedback'); };
    if (C && C.gate) C.gate(go, signIn); else signIn();
  }
  // The whole new text, last and under its own line, in the page's language
  // when that is not English (tree_reports.py shows it to the judge).
  function descLine(text) {
    return 'description' + (LANG === 'en' ? '' : ' (' + LANG + ')') + ':' + String.fromCharCode(10) + text;
  }
  function postEdit(t, lines, pin, done) {
    var s = session();
    if (!s) { done(false); return; }
    var body = { reason: 'suggested edit', tree_id: t.tree, tree: t.tree + ' (' + t.name + ')',
                 city: t.city, page: location.pathname, detail: lines.join(String.fromCharCode(10)) };
    if (pin) { body.lat = cur.lat; body.lng = cur.lng; }
    fetch(SB + '/rest/v1/tree_reports', { method: 'POST', headers: headers(s, true), body: JSON.stringify(body) })
      .then(function(r) { done(r.ok); }).catch(function() { done(false); });
  }
  function suggested() {
    if (window.atSnack) window.atSnack(W.thanks);
    var card = document.querySelector('.et-pending-suggest');
    if (card) card.hidden = false;
    try { at.track('suggested-edit'); } catch (e) {}
  }

  // ---- Save, Cancel, closing --------------------------------------------
  function saveOwn() {
    var v = values(), body = {};
    if (v.name !== orig.name && v.name) body.name = v.name;
    if (v.species !== orig.species) body.species = v.species || null;
    if (v.age !== orig.age) body.age = v.age || null;
    if (v.girth !== orig.girth) {
      if (!v.girth) body.girth_cm = null;
      else if (girthCm(v.girth)) body.girth_cm = girthCm(v.girth);
    }
    if (v.note !== orig.note) body.note = v.note;
    if (moved()) { body.lat = cur.lat; body.lng = cur.lng; }
    var desc = ctx.page && v.desc && v.desc !== orig.desc ? v.desc : '';
    if (!Object.keys(body).length && !desc) { close(); return; }
    busy = true;
    $('.et-save').disabled = true;
    function failed() { busy = false; $('.et-save').disabled = false; status(W.failed); }
    function saveRow() {
      if (!Object.keys(body).length) { busy = false; close(); return; }
      patch(body, function(ok) {
        if (!ok) { failed(); return; }
        busy = false;
        Object.keys(body).forEach(function(k) { row[k] = body[k]; });
        close();
        if (ctx.onSaved) ctx.onSaved(row);
      });
    }
    if (!desc) { saveRow(); return; }
    postEdit(ctx.page, [descLine(desc)], false, function(ok) {
      if (!ok) { failed(); return; }
      orig.desc = v.desc;   // sent: a second Save after a failed row does not send it twice
      suggested();
      saveRow();
    });
  }
  form.addEventListener('submit', function(e) {
    e.preventDefault();
    if (busy) return;
    if (mode === 'own') saveOwn(); else sendSuggestion();
  });
  function close() { leaving = true; if (dlg.open) dlg.close(); leaving = false; }
  var leaving = false;
  function cancel() {
    if (!dirty()) { close(); return; }
    ask(words.discardTitle, '', words.discard, words.keepEditing, close);
  }
  $('.et-cancel').addEventListener('click', cancel);
  // Escape and a tap on the backdrop are Cancel too, so changes are asked about
  // first (iOS's interactiveDismissDisabled while there are changes).
  dlg.addEventListener('cancel', function(e) { e.preventDefault(); cancel(); });
  dlg.addEventListener('click', function(e) { if (e.target === dlg) { e.stopPropagation(); cancel(); } });
  // A form full of fields is not dragged away: no swipe-down on this sheet.
  dlg.addEventListener('touchstart', function(e) { e.stopPropagation(); }, { passive: true });

  // One question with two answers, the one sheet's confirmation.
  var onYes = null;
  function ask(title, body, yes, no, then) {
    document.getElementById('et-confirm-h').textContent = title || '';
    var p = document.getElementById('et-confirm-p');
    p.textContent = body || '';
    p.hidden = !body;
    document.getElementById('et-confirm-yes').textContent = yes || '';
    document.getElementById('et-confirm-no').textContent = no || '';
    onYes = then;
    confirmDlg.showModal();
  }
  document.getElementById('et-confirm-yes').addEventListener('click', function() {
    var f = onYes; onYes = null; confirmDlg.close(); if (f) f();
  });
  document.getElementById('et-confirm-no').addEventListener('click', function() { onYes = null; confirmDlg.close(); });

  // ---- Move the pin: the map dragged under a fixed pin ------------------
  var pinMap = null;
  $('.et-move').addEventListener('click', function() {
    if (!window.atEditMap || typeof pinDlg.showModal !== 'function') return;
    pinDlg.showModal();
    if (!pinMap) {
      pinMap = oneMap(pinDlg.querySelector('.et-pin-map'), [cur.lng, cur.lat], 17, false);
      if (!pinMap) { pinDlg.close(); return; }
      pinMap.on('load', function() { pinMap.resize(); });
    } else {
      pinMap.jumpTo({ center: [cur.lng, cur.lat], zoom: 17 });
      setTimeout(function() { pinMap.resize(); }, 30);
    }
  });
  pinDlg.querySelector('.et-pin-cancel').addEventListener('click', function() { pinDlg.close(); });
  pinDlg.querySelector('.et-pin-done').addEventListener('click', function() {
    var c = pinMap.getCenter();
    cur = { lat: +c.lat.toFixed(6), lng: +c.lng.toFixed(6) };
    pinDlg.close();
    paintMap();
  });

  // ---- The tree page: who may edit, and what is pending ------------------
  // The owner's ⋯ shows only when the account says the row is theirs; signed
  // out, or somebody else's tree, nothing shows (SPEC.md "Who sees it").
  function same(a, b) { return trim(a) === trim(b); }
  function near(a, b) { return b == null || Math.abs(+a - +b) <= 0.00005; }
  function pendingOwn(r, seen) {
    if (!seen) return false;
    return !same(r.name, seen.name) || !same(r.species, seen.species) || !same(r.age, seen.age)
      || (+r.girth_cm || 0) !== (+seen.girth_cm || 0) || !near(r.lat, seen.lat) || !near(r.lng, seen.lng);
  }
  function pending(el) {
    var s = session();
    if (!s || !el) return;
    var d = el.dataset;
    var ownCard = document.querySelector('.et-pending-own');
    var sugCard = document.querySelector('.et-pending-suggest');
    var more = document.querySelectorAll('.et-owner');
    if (d.sid && more.length) {
      fetch(SB + '/rest/v1/sightings?select=id,name,species,age,girth_cm,lat,lng&id=eq.' + encodeURIComponent(d.sid),
            { headers: headers(s) })
        .then(function(r) { return r.ok ? r.json() : null; })
        .then(function(rows) {
          var r = rows && rows[0];
          if (!r) return;
          Array.prototype.forEach.call(more, function(o) { o.hidden = false; });
          var seen = null;
          try { seen = d.seen ? JSON.parse(d.seen) : null; } catch (e) {}
          if (ownCard) ownCard.hidden = !pendingOwn(r, seen);
        }).catch(function() {});
    }
    if (sugCard && d.tree) {
      fetch(SB + '/rest/v1/tree_reports?select=id&reason=eq.suggested%20edit&outcome=is.null&tree_id=eq.' + encodeURIComponent(d.tree),
            { headers: headers(s) })
        .then(function(r) { return r.ok ? r.json() : null; })
        .then(function(rows) { if (rows && rows.length) sugCard.hidden = false; })
        .catch(function() {});
    }
  }

  // The ⋯ menus (tree page, your own tree's page, your cards on /account).
  function shut(t) {
    var m = t.closest('.et-menu');
    if (!m) return;
    m.hidden = true;
    var dots = m.parentNode.querySelector('.et-more');
    if (dots) dots.setAttribute('aria-expanded', 'false');
  }
  document.addEventListener('click', function(e) {
    var t = e.target.closest && e.target.closest('.et-more, .et-menu-edit, .et-suggest, .td-add');
    Array.prototype.forEach.call(document.querySelectorAll('.et-menu:not([hidden])'), function(m) {
      if (t && m.parentNode.contains(t)) return;
      m.hidden = true;
      var dots = m.parentNode.querySelector('.et-more');
      if (dots) dots.setAttribute('aria-expanded', 'false');
    });
    if (!t) return;
    if (t.classList.contains('td-add')) {
      measures(document.querySelector('[data-et-tree]'));
      return;
    }
    if (t.classList.contains('et-suggest')) {
      shut(t);
      var src = document.querySelector('[data-et-tree]');
      if (src) suggest(src);
      return;
    }
    if (t.classList.contains('et-more')) {
      var menu = t.parentNode.querySelector('.et-menu');
      if (menu) { menu.hidden = !menu.hidden; t.setAttribute('aria-expanded', menu.hidden ? 'false' : 'true'); }
      return;
    }
    shut(t);
    var sid = t.dataset.sid;
    var opts = {};
    if (window.atOwnTreeOpts && t.closest('.own-tree')) {
      // Your tree's own page (/t): it redraws after Save and goes home after Remove.
      opts = window.atOwnTreeOpts;
    } else if (t.closest('.mine-card, .mine-more')) {
      opts.onSaved = opts.onRemoved = function() {
        var s = session();
        if (s && window.atLoadMine) window.atLoadMine(s.access_token);
      };
    } else {
      opts.onSaved = function() { var src = document.querySelector('[data-et-tree]'); if (src) pending(src); };
      opts.onRemoved = function() { Array.prototype.forEach.call(document.querySelectorAll('.et-owner'), function(o) { o.hidden = true; }); };
    }
    own(sid, opts);
  });

  window.atEditTree = { own: own, suggest: suggest, pending: pending };

  var src = document.querySelector('[data-et-tree]');
  if (src) {
    var C = window.atCollection;
    if (C && C.verify) { try { Promise.resolve(C.verify()).then(function() { pending(src); }); } catch (e) { pending(src); } }
    else pending(src);
    document.addEventListener('at:signedout', function() {
      ['.et-owner', '.et-pending-own', '.et-pending-suggest'].forEach(function(sel) {
        var x = document.querySelector(sel); if (x) x.hidden = true;
      });
    });
  }
})();
</script>
`;
