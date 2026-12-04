// The web Feed, proposal v2 (2026-11-30). A mockup on the live page's own
// header, CSS and sign-in sheet; posts are the real public.feed() rows, the
// same call /visitors makes. States come from the address so the overview can
// frame each one: ?in=1 signed in, ?view=one, ?menu=1, ?gate=1, ?at=strip.
(function () {
  var Q = new URLSearchParams(location.search);
  var IN = Q.get('in') === '1';
  var view = Q.get('view') === 'one' ? 'one' : 'grid';
  var chip = 'everyone';
  // Where People you may know sits in the grid (2026-12-04): tile | rail.
  var PEOPLE = Q.get('people') || 'app';
  var I = window.FD_ICONS;
  var page = document.querySelector('.fd-page');
  var list = document.getElementById('fd-list');
  var rail = document.getElementById('fd-rail');
  var note = document.getElementById('fd-note');
  var more = document.getElementById('fd-more');
  var rows = [], here = null, ready = false;

  function ic(name, cls) { return I[name].replace('<svg ', '<svg class="' + cls + '" '); }
  function esc(t) { return String(t == null ? '' : t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function ago(iso) {
    var s = (Date.now() - new Date(iso).getTime()) / 1000;
    if (s < 3600) return Math.max(1, Math.round(s / 60)) + 'm';
    if (s < 86400) return Math.round(s / 3600) + 'h';
    if (s < 604800) return Math.round(s / 86400) + 'd';
    return Math.round(s / 604800) + 'w';
  }

  // ---- signed in or out: the live header's own switch -------------------
  function paintAccount() {
    var html = document.documentElement;
    if (IN) {
      html.dataset.signedIn = '1';
      var bell = document.getElementById('bar-bell');
      if (bell) { bell.hidden = false; var d = bell.querySelector('.bell-dot'); if (d) d.hidden = false; }
      var face = document.querySelector('.bar-face .acct-face');
      if (face && !face.dataset.fd) { face.dataset.fd = '1'; face.classList.add('has-initial'); face.textContent = 'H'; }
      document.querySelectorAll('.sum-mobile .bell-dot, .nav-activity .bell-dot').forEach(function (d) { d.hidden = false; });
    } else {
      delete html.dataset.signedIn;
    }
  }

  // ---- the posts ---------------------------------------------------------
  function load() {
    return fetch(window.FD_SB + '/rest/v1/rpc/feed', {
      method: 'POST',
      headers: { apikey: window.FD_KEY, Authorization: 'Bearer ' + window.FD_KEY, 'Content-Type': 'application/json' },
      body: JSON.stringify({ n: 60 })
    }).then(function (r) { return r.json(); }).then(function (r) {
      // The web shows checked posts only (Hidde, 2026-11-26).
      rows = r.filter(function (x) { return x.checked !== false; }); ready = true;
    });
  }

  function who(r) { return r.author_name || 'A visitor'; }
  function face(r, cls) {
    return r.author_avatar
      ? '<span class="' + cls + '"><img src="' + esc(r.author_avatar) + '" alt=""></span>'
      : '<span class="' + cls + ' is-initial">' + esc(who(r).charAt(0)) + '</span>';
  }
  function save(r, big) {
    return '<button class="save-btn heart-btn heart-card' + (big ? ' fd-save-big' : '') + '" type="button" aria-pressed="false" aria-label="Save ' + esc(r.tree_name) + '">' +
      ic('save', 'heart hi-off') + ic('saved', 'heart hi-on') + '<span class="sr-only">Save</span></button>';
  }
  function like(r) {
    if (!/^[0-9a-f-]{36}$/i.test(r.key)) return '';
    return '<span class="nfv-like"><button type="button" class="photo-like" aria-pressed="false" aria-label="Like this photo">' +
      ic('heart', 'pl-off') + ic('hearted', 'pl-on') + '</button></span>';
  }
  function badge(r) { return r.kind === 'tree' ? '<span class="fd-new"><span class="ff-seal">' + FD_ICONS.seal + '</span>First find</span>' : ''; }
  function nameBtn(r, inner, cls) {
    if (!r.author_name) return '<span class="' + cls + '">' + inner + '</span>';
    return '<button type="button" class="' + cls + ' fd-ask">' + inner + '</button>';
  }

  // The live /visitors tile, plus the app's "First find".
  function tile(r) {
    var img = '<img src="' + esc(r.photo_url) + '"' + (r.photo_w ? ' width="' + r.photo_w + '" height="' + r.photo_h + '"' : '') + ' alt="">';
    var line = face(r, 'nfv-av') + '<span class="nfv-name">' + esc(who(r)) + '</span><span class="nfv-when">' + ago(r.published_at) + '</span>';
    return '<div class="shelf-card nfv-card"><a class="nfv-tree" href="' + esc(r.url) + '"><span class="shelf-ph">' + img + badge(r) +
      '<span class="nfv-tag">' + esc(r.place) + '</span></span><b>' + esc(r.tree_name) + '</b></a>' + save(r) +
      '<div class="nfv-by">' + nameBtn(r, line, 'nfv-who') + like(r) + '</div></div>';
  }

  // One post big: who and what above, the photograph at 4:5, the tree under it.
  function post(r) {
    var verb = r.kind === 'tree' ? 'added a new tree' : 'photographed a tree';
    var top = face(r, 'fd-face') + '<span class="fd-who"><b>' + esc(who(r)) + '</b><span>' + verb + ' · ' + ago(r.published_at) + '</span></span>';
    return '<article class="fd-post"><div class="fd-post-top">' + nameBtn(r, top, 'fd-by') + like(r) + '</div>' +
      '<div class="fd-ph-wrap"><a href="' + esc(r.url) + '" class="shelf-ph fd-ph"><img src="' + esc(r.photo_url) + '" alt="">' +
      badge(r) + '<span class="nfv-tag">' + esc(r.place) + '</span></a>' + save(r, true) + '</div>' +
      '<a class="fd-title" href="' + esc(r.url) + '">' + esc(r.tree_name) + '</a></article>';
  }

  // People you may know: public profiles among the posts' authors.
  function people() {
    var seen = {}, out = [];
    rows.forEach(function (r) {
      if (!r.author_name || seen[r.author_name]) return;
      var mine = rows.filter(function (x) { return x.author_name === r.author_name; });
      var places = {}; mine.forEach(function (x) { places[x.place] = (places[x.place] || 0) + 1; });
      var top = Object.keys(places).sort(function (a, b) { return places[b] - places[a]; })[0];
      seen[r.author_name] = 1;
      // The app's line (SuggestedPeople.reason): "Photographed 4 trees in Utrecht".
      var n = places[top];
      var all = mine.length; out.push({ r: r, why: 'Photographed ' + all + (all === 1 ? ' tree' : ' trees') });
    });
    return out.slice(0, 6);
  }
  function stripHtml() {
    return '<section class="fd-strip" aria-label="People you may know"><div class="fd-strip-h"><h2>People you may know</h2><a class="fd-find" href="/people">' + ic('search', 'fd-fi') + '<span>Find people</span></a></div><div class="fd-cards">' +
      people().map(function (p) {
        return '<div class="fd-person"><button type="button" class="fd-x" aria-label="Not now">' + ic('x', 'fd-xi') + '</button><a class="fd-person-link" href="#">' + face(p.r, 'fd-pface') +
          '<b>' + esc(p.r.author_name) + '</b><span>' + esc(p.why) + '</span></a><button type="button" class="profile-follow-btn">Follow</button></div>';
      }).join('') + '</div></section>';
  }
  function railHtml() {
    if (!IN) {
      return '<div class="fd-join"><h2>Follow people who find trees</h2>' +
        '<a href="/account" class="profile-follow-btn fd-join-btn">Sign in</a></div>';
    }
    return '<div class="fd-rail-h"><h2>People you may know</h2><a class="fd-find" href="/people">' + ic('search', 'fd-fi') + '<span>Find people</span></a></div>' +
      people().slice(0, 5).map(function (p) {
        return '<div class="fd-row">' + face(p.r, 'fd-rface') + '<span class="fd-rtext"><b>' + esc(p.r.author_name) + '</b><span>' + esc(p.why) + '</span></span><button type="button" class="fd-follow-link">Follow</button></div>';
      }).join('');
  }

  // Option A, a tile among the trees (Pinterest's and Instagram's own module
  // inside a grid): the size of a photograph, so the columns carry it like
  // any other and nothing breaks across them.
  function peopleTile() {
    return '<section class="fd-ptile" aria-label="People you may know"><h2>People you may know</h2>' +
      people().slice(0, 4).map(function (p) {
        return '<div class="fd-row">' + face(p.r, 'fd-rface') + '<span class="fd-rtext"><b>' + esc(p.r.author_name) + '</b><span>' + esc(p.why) + '</span></span><button type="button" class="fd-follow-link">Follow</button></div>';
      }).join('') + '<a class="fd-find fd-ptile-find" href="/people">' + ic('search', 'fd-fi') + '<span>Find people</span></a></section>';
  }
  // The app's place (Feed.swift, Hidde 2026-11-26/27): never opening the page,
  // after five to eight rows, where the columns end most level.
  function evenCut(items) {
    var n = cols(), lo = 5 * n, hi = 8 * n, h = [], best = { cut: Math.min(lo, items.length), gap: Infinity };
    if (items.length <= lo) return items.length;
    for (var i = 0; i < n; i++) h.push(0);
    for (var j = 0; j < Math.min(hi, items.length); j++) {
      var r = items[j], k = h.indexOf(Math.min.apply(null, h));
      h[k] += (r.photo_h && r.photo_w ? r.photo_h / r.photo_w : 1.33) + 0.32;
      var gap = Math.max.apply(null, h) - Math.min.apply(null, h);
      if (j + 1 >= lo && gap < best.gap - 0.01) best = { cut: j + 1, gap: gap };
    }
    return best.cut;
  }
  function railHere() { return PEOPLE === 'rail' && window.innerWidth >= 1100; }

  // ---- layout ------------------------------------------------------------
  function shown() {
    if (chip === 'following') {
      var follow = people().slice(0, 2).map(function (p) { return p.r.author_name; });
      return rows.filter(function (r) { return follow.indexOf(r.author_name) >= 0; });
    }
    if (chip === 'near' && here) {
      return rows.filter(function (r) { return r.latitude != null && km(here, r) <= 100; });
    }
    return rows;
  }
  function km(a, r) {
    var R = 6371, dl = (r.latitude - a.lat) * Math.PI / 180, dn = (r.longitude - a.lng) * Math.PI / 180;
    var x = Math.sin(dl / 2) * Math.sin(dl / 2) + Math.cos(a.lat * Math.PI / 180) * Math.cos(r.latitude * Math.PI / 180) * Math.sin(dn / 2) * Math.sin(dn / 2);
    return 2 * R * Math.asin(Math.sqrt(x));
  }
  function cols() {
    var w = list.clientWidth;
    return w >= 1100 ? 5 : w >= 860 ? 4 : w >= 560 ? 3 : 2;
  }
  function masonry(items, tileAt) {
    var n = cols(), c = [], h = [];
    for (var i = 0; i < n; i++) { c.push([]); h.push(0); }
    items.forEach(function (r, i) {
      if (i === tileAt) {
        var j = h.indexOf(Math.min.apply(null, h));
        c[j].push(peopleTile()); h[j] += 1.45;
      }
      var k = h.indexOf(Math.min.apply(null, h));
      c[k].push(tile(r));
      h[k] += (r.photo_h && r.photo_w ? r.photo_h / r.photo_w : 1.33) + 0.32;
    });
    return '<div class="vp-grid">' + c.map(function (x) { return '<div class="vp-col">' + x.join('') + '</div>'; }).join('') + '</div>';
  }
  function render() {
    if (!ready) return;
    page.classList.toggle('is-one', view === 'one');
    page.classList.toggle('is-in', IN);
    var items = shown();
    if (!items.length) {
      list.innerHTML = '<p class="fd-empty">' + (chip === 'near' ? 'Nothing new within 100 km of you yet.' : chip === 'following' ? 'Nobody you follow has added anything yet.' : 'Nothing new yet.') + '</p>' + (IN ? stripHtml() : '');
    } else if (view === 'grid') {
      // People you may know after the first rows, signed in only (the app's six).
      // A: a tile in the columns after the first row. B: the rail beside the
      // grid on a wide screen (a phone has no room, so it takes the tile).
      var tileAt = PEOPLE === 'tile' && IN && chip === 'everyone' && !railHere() ? cols() + (cols() <= 2 ? 2 : 1) : -1;
      if (PEOPLE === 'app' && IN && chip === 'everyone') {
        var cut = evenCut(items);
        list.innerHTML = masonry(items.slice(0, cut)) + (items.length > cut ? stripHtml() + masonry(items.slice(cut)) : '');
      } else list.innerHTML = masonry(items, tileAt);
    } else {
      var html = items.map(post);
      // On a phone there is no rail, so the strip goes between posts as in the app.
      if (IN && chip === 'everyone' && window.innerWidth < 1100) html.splice(8, 0, stripHtml());
      list.innerHTML = html.join('');
    }
    page.classList.toggle('has-rail', view === 'one' || railHere());
    rail.innerHTML = view === 'one' || railHere() ? railHtml() : '';
    more.style.display = 'none';
  }

  // ---- controls ----------------------------------------------------------
  // The live sign-in sheet (signin-js's atOpenSignIn), as the map's Favourites
  // chip uses it: the chip switches on after the sign-in. Its own words, as
  // the app's Following chip asks with the general sheet (Feed.swift choose(),
  // nudge.require(.general)); no new strings.
  function askSignIn(following) {
    if (!window.atOpenSignIn) return;
    window.atOpenSignIn(null, null, following ? { kind: 'filter', filter: 'following' } : null);
  }
  function setChip(c) {
    chip = c;
    document.querySelectorAll('.fd-chips .mf').forEach(function (b) {
      var on = b.dataset.chip === c;
      b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    render();
  }
  document.querySelector('.fd-chips').addEventListener('click', function (e) {
    var b = e.target.closest('.mf'); if (!b) return;
    var c = b.dataset.chip;
    note.hidden = true;
    if (c === 'following' && !IN) { askSignIn(true); return; }
    if (c === 'near') {
      if (!navigator.geolocation) return;
      navigator.geolocation.getCurrentPosition(function (p) {
        here = { lat: p.coords.latitude, lng: p.coords.longitude }; setChip('near');
      }, function () {
        note.textContent = 'Turn on your location to see the trees people added within 100 km.'; note.hidden = false;
      }, { timeout: 8000 });
      return;
    }
    setChip(c);
  });
  document.querySelector('.fd-lanes').addEventListener('click', function (e) {
    var b = e.target.closest('.lane'); if (!b) return;
    view = b.dataset.view;
    document.querySelectorAll('.fd-lanes .lane').forEach(function (l) {
      var on = l === b; l.classList.toggle('on', on); l.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    var u = new URL(location.href);
    if (view === 'one') u.searchParams.set('view', 'one'); else u.searchParams.delete('view');
    history.replaceState(null, '', u);
    render();
  });
  document.addEventListener('click', function (e) {
    if (e.target.closest('.fd-ask') && !IN) { e.preventDefault(); askSignIn(); }
    var x = e.target.closest('.fd-x'); if (x) x.closest('.fd-person').remove();
    var f = e.target.closest('.profile-follow-btn:not(.fd-join-btn), .fd-follow-link');
    if (f) { f.classList.toggle('on'); f.textContent = f.classList.contains('on') ? 'Following' : 'Follow'; }
    var s = e.target.closest('.fd-page .save-btn, .fd-page .photo-like');
    if (s) { e.preventDefault(); e.stopPropagation(); if (!IN) { askSignIn(); return; } s.setAttribute('aria-pressed', s.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); }
  }, true);

  if (view === 'one') document.querySelector('.lane[data-view="one"]').click();

  paintAccount();
  setTimeout(paintAccount, 300); setTimeout(paintAccount, 1200);
  load().then(function () {
    render();
    if (Q.get('menu') === '1') { var d = document.querySelector('header.bar details.nav-drop:not(.nav-search)'); if (d) d.open = true; }
    if (Q.get('gate') === '1') setTimeout(function () { document.querySelector('.mf[data-chip="following"]').click(); }, 600);
    if (Q.get("at") === "strip") { var go = function () { var s = document.querySelector(".fd-ptile, .fd-strip"); if (s) window.scrollTo(0, s.getBoundingClientRect().top + window.scrollY - window.innerHeight / 2 + 160); }; setTimeout(go, 2500); setTimeout(go, 6000); }
  });
  var w = window.innerWidth;
  window.addEventListener('resize', function () { if (Math.abs(window.innerWidth - w) > 40) { w = window.innerWidth; render(); } });
})();
