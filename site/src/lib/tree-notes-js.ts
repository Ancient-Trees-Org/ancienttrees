// NOTES FROM VISITORS on a tree page (2026-10-24; CONVENTIONS.md, "Notes from
// visitors on a tree page"). komoot's Tips and AllTrails' reviews in shape:
// one note per person per tree, dated, no replies between readers, no stars
// (since 2026-12-08 a heart on a note and our own answer under it, the
// owner's response on Google Maps: CONVENTIONS.md "A heart and our answer on
// a visitor's note"; supabase/note-hearts-answers.sql); live
// for everyone the moment it is written (Hidde: "zet gewoon live en we kunnen
// altijd wegmodereren later"), the night run reads it afterwards
// (scripts/tree_notes.py). Table and function: supabase/tree-notes.sql.
//
// What this script does, in order:
//   1. Reads every note on this tree (tree_notes_for, anon-readable; the name
//      and picture only from a public profile) and lists them; with none it
//      keeps the grey empty card the page rendered. It borrowed the nearest
//      tree's note as an example until 2026-11-03 (Hidde: "it doesnt make
//      sense that my note about a certain tree shows up at another tree").
//   2. Signed in, reads your own row (RLS: own rows only), so your note shows
//      as "Your note" even when your profile is private, and the sheet opens
//      prefilled to edit it.
//   3. The one button opens the sheet; the sheet upserts against
//      (user_id, tree_id), closes, and the list redraws at once.
//
// Every sentence comes from TreeDetail.astro as a data attribute (the same
// pattern as ADD_PHOTO_JS): this script serves eight languages and types none.
// If the table is not there yet (the SQL waits for Hidde's paste), the
// function 404s and the whole section hides rather than show a broken block.
import { SUPABASE_URL, SUPABASE_KEY } from "./site-config";

export const TREE_NOTES_JS = `
<script>
(function() {
  var sec = document.getElementById('td-notes');
  if (!sec) return;
  var SB = "${SUPABASE_URL}", KEY = "${SUPABASE_KEY}";
  var treeId = sec.getAttribute('data-tree');
  var body = sec.querySelector('.td-notes-body');
  var btnsBox = sec.querySelector('.td-notes-btns');
  var T = function(k) { return sec.getAttribute('data-' + k) || ''; };
  var askBtn = document.getElementById('td-note-ask');
  var own = null;      // {body, created_at} from your own row
  // The one button lives where the next note will appear: inside the grey
  // empty card while there are none, under the list once there are (Hidde,
  // 2026-10-25). Taken out before the card is kept as the empty state, so
  // redrawing the card never makes a second, dead copy of it.
  if (askBtn && askBtn.parentNode) askBtn.parentNode.removeChild(askBtn);
  // Since 2026-11-27 the build writes the notes into the page, so the empty
  // card waits in a template beside them; without notes it is the body.
  var tpl = body.querySelector('template.td-notes-ghost');
  var ghost = tpl ? tpl.innerHTML : body.innerHTML;
  var built = !!tpl;
  function placeAsk() {
    if (!askBtn) return;
    // The app's words: "Edit your note" once you have one.
    var l = askBtn.querySelector('.td-note-ask-l');
    if (l) l.textContent = own ? T('edit-mine') : T('write');
    var act = body.querySelector('.td-notes-empty-act');
    (act || btnsBox || sec).appendChild(askBtn);
  }
  placeAsk();
  sec.addEventListener('click', function(e) {
    var b = e.target.closest && e.target.closest('.td-notes-all');
    if (!b) return;
    allOpen = true;
    sec.querySelectorAll('.td-note-later').forEach(function(n) { n.classList.remove('td-note-later'); });
    b.remove();
  });
  var LOCALE = document.documentElement.lang || 'en';
  var dlg = document.getElementById('note-dlg');
  var field = document.getElementById('note-field');
  var who = document.getElementById('note-who');
  var sendBtn = document.getElementById('note-send');
  var delBtn = document.getElementById('note-del');
  var cancelBtn = document.getElementById('note-cancel');
  var status = document.getElementById('note-status');
  var rows = [];       // every public note on this tree and its neighbours
  var allOpen = false; // the reader asked for every note
  var gone = false;    // the function is not there yet

  function session() {
    if (window.atCollection && window.atCollection.session) return window.atCollection.session();
    try {
      var s = JSON.parse(localStorage.getItem('ancienttrees_session'));
      return (s && s.expires_at > Date.now() / 1000) ? s : null;
    } catch (e) { return null; }
  }
  function headers(s, json) {
    var h = { 'apikey': KEY, 'Authorization': 'Bearer ' + (s ? s.access_token : KEY) };
    if (json) h['Content-Type'] = 'application/json';
    return h;
  }
  function dayOf(iso) {
    try { return new Date(iso).toLocaleDateString(LOCALE, { day: 'numeric', month: 'short', year: 'numeric' }); }
    catch (e) { return ''; }
  }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  // The face beside a note: the picture, else the initial, else the leaf for
  // "A visitor" (the bar's round profile picture, 28px; CONVENTIONS 2026-10-20).
  function face(r, mine) {
    var av = el('span', 'td-avatar');
    var name = mine ? null : r.author_name;
    if (r.author_avatar) {
      av.style.backgroundImage = 'url(' + String(r.author_avatar).replace(/[()'"]/g, '') + ')';
    } else if (name) {
      av.textContent = name.trim().charAt(0).toUpperCase();
    } else if (mine && window.atWho && window.atWho.avatar) {
      av.style.backgroundImage = 'url(' + String(window.atWho.avatar).replace(/[()'"]/g, '') + ')';
    } else if (mine && window.atWho && window.atWho.name) {
      av.textContent = window.atWho.name.trim().charAt(0).toUpperCase();
    } else {
      av.className += ' td-avatar-anon';
      av.setAttribute('aria-hidden', 'true');
      av.innerHTML = T('leaf-icon');
    }
    return av;
  }
  function card(r, mine, faded) {
    var li = el('div', 'td-note' + (mine ? ' td-note-mine' : '') + (faded ? ' td-note-borrowed' : ''));
    var meta = el('div', 'td-note-meta');
    var w = el('span', 'td-note-who');
    w.appendChild(face(r, mine));
    w.appendChild(el('b', null, mine ? T('yours') : (r.author_name || T('visitor'))));
    // A public profile's name opens that profile (Hidde, 2026-11-17;
    // reader-names-js.ts): a link signed in, a sign-in first signed out.
    // "A visitor" and your own note stay plain.
    if (!mine && r.author_name && window.atNameLink) {
      w = window.atNameLink(w, r.author_id || null, 'n:' + r.created_at, 'td-note-who-link');
    }
    meta.appendChild(w);
    var when = el('span', 'td-note-when', dayOf(r.created_at));
    // The heart on a note is a photo_likes row 'note-<id>' (one heart, one
    // likers sheet; photo-likes-js.ts fills the slot). Only once the note
    // has an id, i.e. after the SQL is pasted.
    if (r.note_id) {
      var slot = el('span', 'td-note-like');
      slot.setAttribute('data-photo-like', 'note-' + r.note_id);
      slot.setAttribute('data-like-kind', 'note');
      when.appendChild(slot);
    }
    meta.appendChild(when);
    li.appendChild(meta);
    // A reader's own em dash as a spaced hyphen, as the build writes it
    // (lib/notes-built.ts noDash; hard rule 3).
    li.appendChild(el('p', null, String(r.body || '').replace(/\\s*\\u2014\\s*/g, ' - ')));
    var tr = mine ? null : translateLink(r.body);
    if (tr) li.appendChild(tr);
    // Our answer, indented under the note with a thin line, as Ancient Trees.
    if (r.answer) {
      var ans = el('div', 'td-note-answer');
      var am = el('div', 'td-note-meta');
      var aw = el('span', 'td-note-who');
      var av = el('span', 'td-avatar td-avatar-us');
      av.setAttribute('aria-hidden', 'true');
      aw.appendChild(av);
      aw.appendChild(el('b', null, 'Ancient Trees'));
      am.appendChild(aw);
      if (r.answered_at) am.appendChild(el('span', null, dayOf(r.answered_at)));
      ans.appendChild(am);
      ans.appendChild(el('p', null, String(r.answer)));
      li.appendChild(ans);
    }
    return li;
  }
  // TRANSLATE UNDER A NOTE IN ANOTHER LANGUAGE (Hidde, 2026-12-15: "gewoon de
  // ingebouwde vertaaltool van google"; Google Maps' and Airbnb's "Translate"
  // under a review). The words stay as written; the link opens Google
  // Translate with the note filled in, in the page's language. Which language
  // a note is in is told here from its script and its commonest small words,
  // nothing is sent to ask. Unsure, or the page's own language: no link. The
  // apps do it in place, on the phone (NoteWords in Kit/NoteWords.swift and
  // ui/NoteWords.kt).
  var SMALL = {
    en: 'the and of is this it in to was with that for are its from by on at has tree very',
    nl: 'de het een van en is dat deze dit niet met voor zijn op te er ook naar bij boom die maar',
    de: 'der die das und ist ein eine nicht mit von den dem zu auf im sich auch dieser baum wurde ich',
    fr: 'le la les des est un une et du dans ce cette qui pour pas sur par arbre avec plus au il',
    es: 'el la los las de que y es un una en del por con para este se su más árbol está',
    it: 'il lo la gli di che e è un una nel della questo questa si con per del albero sono da alla',
    pt: 'o os as de que e é um uma do da em no na com para este esta não árvore mais se',
    sv: 'och det är en ett som att på av för med inte den trädet i till har',
    da: 'og det er en et som at på af for med ikke den træet i til har',
    pl: 'w na jest że się nie drzewo od jak ten oraz przy są',
    tr: 've bir bu için ile çok ağaç olan da de ağacı en'
  };
  function langOf(text) {
    var t = String(text || '');
    // Another script counts only when the note is written in it: a Japanese
    // name inside an English sentence is still English.
    var letters = t.replace(/https?:\\S+/g, ' ').replace(/[\\s\\d.,;:!?()'"\\u3001\\u3002-]/g, '').length || 1;
    var part = function(re) { return (t.match(re) || []).length / letters; };
    if (part(/[\\u3040-\\u30ff\\u4e00-\\u9fff]/g) > 0.4) return /[\\u3040-\\u30ff]/.test(t) ? 'ja' : 'zh';
    if (part(/[\\uac00-\\ud7af]/g) > 0.4) return 'ko';
    if (part(/[\\u0400-\\u04ff]/g) > 0.4) return 'ru';
    if (part(/[\\u0370-\\u03ff]/g) > 0.4) return 'el';
    if (part(/[\\u0600-\\u06ff]/g) > 0.4) return 'ar';
    if (part(/[\\u0590-\\u05ff]/g) > 0.4) return 'he';
    if (part(/[\\u0e00-\\u0e7f]/g) > 0.4) return 'th';
    if (part(/[\\u0900-\\u097f]/g) > 0.4) return 'hi';
    var ws = t.toLowerCase().replace(/https?:\\S+/g, ' ').match(/[a-z\\u00c0-\\u024f]+/g) || [];
    if (ws.length < 4) return '';
    var best = '', top = 0, second = 0;
    for (var l in SMALL) {
      var set = ' ' + SMALL[l] + ' ', n = 0;
      for (var i = 0; i < ws.length; i++) if (set.indexOf(' ' + ws[i] + ' ') >= 0) n++;
      if (n > top) { second = top; top = n; best = l; } else if (n > second) second = n;
    }
    return (top >= 2 && top > second && top / ws.length >= 0.15) ? best : '';
  }
  function translateLink(text) {
    var to = LOCALE.slice(0, 2).toLowerCase(), from = langOf(text);
    if (!from || from === to) return null;
    var a = el('a', 'td-note-tr', T('translate'));
    a.href = 'https://translate.google.com/?sl=auto&tl=' + to + '&op=translate&text=' + encodeURIComponent(text);
    a.target = '_blank';
    a.rel = 'noopener noreferrer nofollow';
    return a;
  }
  function sameNote(a, b) {
    return a && b && Math.abs(Date.parse(a.created_at) - Date.parse(b.created_at)) < 2000;
  }
  function render() {
    if (gone) { sec.hidden = true; return; }
    var here = rows.filter(function(r) { return r.tree_id === treeId; });
    var list = [];
    if (own) {
      // Your own note takes its id and our answer from the public row.
      var pub = here.filter(function(r) { return sameNote(r, own); })[0];
      if (pub) { own.note_id = pub.note_id; own.answer = pub.answer; own.answered_at = pub.answered_at; }
      list.push(card(own, true));
      here = here.filter(function(r) { return !sameNote(r, own); });
    }
    here.forEach(function(r) { list.push(card(r, false)); });
    // Three, and the rest behind one line (Google Maps' reviews).
    if (!allOpen) list.forEach(function(c, i) { if (i >= 3) c.className += ' td-note-later'; });
    body.innerHTML = '';
    if (list.length) {
      var ul = el('div', 'td-notes-list');
      list.forEach(function(c) { ul.appendChild(c); });
      body.appendChild(ul);
      if (list.length > 3 && !allOpen) {
        var more = el('button', 'td-notes-all', T('all').replace('{n}', list.length));
        more.type = 'button';
        more.insertAdjacentHTML('beforeend', T('go-icon'));
        body.appendChild(more);
      }
      placeAsk();
      if (window.atPhotoLikes && window.atPhotoLikes.load) { try { window.atPhotoLikes.load(); } catch (e) {} }
      return;
    }
    // Nobody here yet: the card as the page rendered it. It no longer
    // borrows a neighbour's note (Hidde, 2026-11-03: "it doesnt make sense
    // that my note about a certain tree shows up at another tree").
    body.innerHTML = ghost;
    placeAsk();
  }

  function load() {
    var s = session();
    var ids = [treeId];
    var all = fetch(SB + '/rest/v1/rpc/tree_notes_for', { method: 'POST', headers: headers(null, true), body: JSON.stringify({ ids: ids }) })
      .then(function(r) {
        if (r.status === 404) { gone = true; return []; }
        return r.ok ? r.json() : null;
      }).catch(function() { return null; });
    var mine = !s ? Promise.resolve(null)
      : fetch(SB + '/rest/v1/tree_notes?select=body,created_at,updated_at&tree_id=eq.' + encodeURIComponent(treeId), { headers: headers(s) })
        .then(function(r) { return r.ok ? r.json() : []; })
        .then(function(a) { return (a && a[0]) || null; })
        .catch(function() { return null; });
    Promise.all([all, mine]).then(function(res) {
      // No answer from Supabase: the notes the build wrote stay as they are.
      if (res[0] === null && built && !res[1]) return;
      rows = res[0] || [];
      own = res[1];
      render();
    });
  }

  // THE SHEET. Signed out, the gate opens sign-in and nothing else (hard rule
  // 11: the server decides who is signed in).
  function say(t) { if (status) { status.textContent = t; status.hidden = !t; } }
  function open() {
    var go = function(s) {
      field.value = own ? own.body : '';
      sendBtn.textContent = own ? T('save') : T('add');
      if (delBtn) delBtn.hidden = !own;
      say('');
      // Shown as: the display name only when the profile is public, else
      // "A visitor". Read from the profile the gate has already verified.
      who.textContent = T('shown-anon');
      // Your own row, by your id: without it this read the first row of the
      // whole table, somebody else's name (found 2026-11-30).
      var myId = null;
      try { myId = JSON.parse(atob(s.access_token.split('.')[1].replace(/-/g, '+').replace(/_/g, '/'))).sub; } catch (e) {}
      if (myId) fetch(SB + '/rest/v1/profiles?select=display_name,avatar_url,public&user_id=eq.' + encodeURIComponent(myId), { headers: headers(s) })
        .then(function(r) { return r.ok ? r.json() : []; })
        .then(function(a) {
          var p = a && a[0];
          if (!p) return;
          window.atWho = { name: p.display_name, avatar: p.avatar_url, isPublic: !!p.public };
          if (p.public && p.display_name) who.textContent = T('shown-as').replace('{name}', p.display_name);
        }).catch(function() {});
      if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
      setTimeout(function() { try { field.focus(); } catch (e) {} }, 50);
    };
    var out = function() {
      if (window.atOpenSignIn) { try { window.atOpenSignIn(); return; } catch (e) {} }
      if (window.atSnack) window.atSnack(T('signin-first'));
    };
    // The server decides who is signed in (hard rule 11): one door for
    // every gated tap, never the browser's stored session on its own.
    if (window.atCollection && window.atCollection.gate) window.atCollection.gate(go, out);
    else out();
  }
  function send() {
    var text = (field.value || '').trim();
    if (!text) { field.focus(); return; }
    var s = session();
    if (!s) { say(T('signin-first')); return; }
    sendBtn.disabled = true; say(T('saving'));
    var nowIso = new Date().toISOString();
    var h = headers(s, true);
    h['Prefer'] = 'resolution=merge-duplicates,return=representation';
    fetch(SB + '/rest/v1/tree_notes?on_conflict=user_id,tree_id', { method: 'POST', headers: h,
      body: JSON.stringify({ tree_id: treeId, body: text, updated_at: nowIso }) })
      .then(function(r) { if (!r.ok) throw new Error('note'); return r.json(); })
      .then(function(a) {
        var row = (a && a[0]) || {};
        own = { body: text, created_at: row.created_at || (own && own.created_at) || nowIso };
        sendBtn.disabled = false;
        dlg.close();
        render();
        try { sec.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); } catch (e) {}
      })
      .catch(function() { sendBtn.disabled = false; say(T('failed')); });
  }
  function remove() {
    var s = session();
    if (!s || !own) return;
    delBtn.disabled = true;
    fetch(SB + '/rest/v1/tree_notes?tree_id=eq.' + encodeURIComponent(treeId), { method: 'DELETE', headers: headers(s) })
      .then(function(r) { if (!r.ok) throw new Error('del'); own = null; delBtn.disabled = false; dlg.close(); load(); })
      .catch(function() { delBtn.disabled = false; say(T('failed')); });
  }
  if (askBtn) askBtn.addEventListener('click', open);
  if (sendBtn) sendBtn.addEventListener('click', send);
  if (delBtn) delBtn.addEventListener('click', remove);
  if (cancelBtn) cancelBtn.addEventListener('click', function() { dlg.close(); });
  load();
})();
</script>
`;
