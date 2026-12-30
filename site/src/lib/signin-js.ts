// The one sign-in surface's script. Three jobs, shared by every page that
// includes SignInModal.astro:
//
// 1. Parse a magic-link token out of the URL hash ON ANY PAGE, store the
//    session, and clean the URL. The link's redirect_to is the page the
//    visitor was on, so signing in never loses their place; until now only
//    /account could catch the token.
// 2. Open the dialog from anything carrying data-signin, or from script via
//    atOpenSignIn() (the save heart's first-save funnel uses this).
// 3. The inline email flow, same OTP endpoint the account page uses.
import { SUPABASE_URL, SUPABASE_KEY, APPLE_JS, APPLE_SERVICES_ID, APPLE_JS_RETURN } from "./site-config";

// THE TOKEN IS CAUGHT IN THE HEAD, BEFORE ANY PAGE SCRIPT ASKS WHO YOU ARE.
//
// Hidde, 2026-09-18, on the whole flow: it is clunky which pages you land on.
// One cause was invisible and underneath most of it. A magic link and a Google
// return both come back as an ORDINARY PAGE LOAD with the tokens in the
// fragment, and this token was parsed at the FOOT of the body. Every script
// that asks C.session() runs earlier than that: the hearts (tree-actions-js),
// the ticks (visited-sync-js), the worth-it vote, the settings page. All of
// them asked before the answer existed, got null, and painted the page as
// signed out. So you came back from Google onto the tree you were reading and
// your own saves were invisible, the tick was blank and /account/settings said
// you were not signed in, until you reloaded by hand.
//
// It was hidden by the two pages that happened to be fine. /account parses the
// fragment itself, and the nav's "Account" swap is a type="module" script,
// which the browser defers until after everything else, so those two were
// right while the rest of the site was wrong.
//
// Parsing it here fixes the class rather than the cases: whatever a page asks,
// it now gets the right answer on the first ask. It is deliberately the
// smallest thing that can run this early, with no dependency on anything.
export const SIGNIN_CATCH_JS = `
<script>
(function() {
  var h = {};
  location.hash.slice(1).split('&').forEach(function(kv) {
    var p = kv.split('=');
    if (p[0]) h[decodeURIComponent(p[0])] = decodeURIComponent(p[1] || '');
  });
  // A link that failed comes back as #error=...&error_code=otp_expired (used
  // twice, older than the hour, or opened by a mail scanner first). It used to
  // be dropped in silence: the visitor landed on the page signed out with no
  // word why (Hidde, 2026-09-24). Clean the url and let the foot of the page
  // open the sheet saying so.
  if (!h.access_token && (h.error || h.error_code)) {
    history.replaceState(null, '', location.pathname + location.search);
    window.atSignInFailed = h.error_code || h.error;
    return;
  }
  // THE SECOND LEG OF A RETURN (2026-11-12, below): the page the sign-in was
  // asked from, reached by location.replace with no token in the url. The act
  // waiting for it is handed on exactly as if the token had landed here.
  if (!h.access_token) {
    try {
      var r = JSON.parse(localStorage.getItem('ancienttrees_pending') || 'null');
      if (r && r.relay && r.at && Date.now() - r.at < 1800000
          && (r.go || r.back || '').split('#')[0] === location.pathname + location.search) {
        // No session read here: relay is written only in the instant after the
        // token below stored it, and qa's check_the_session_is_known_before_
        // anything_asks wants every session read after this catch.
        localStorage.removeItem('ancienttrees_pending');
        r.relay = 0;
        document.documentElement.dataset.signedIn = '1';
        window.atJustSignedIn = r;
      }
    } catch (e) {}
    return;
  }
  try {
    localStorage.setItem('ancienttrees_session', JSON.stringify({
      access_token: h.access_token,
      refresh_token: h.refresh_token || '',
      expires_at: Math.floor(Date.now() / 1000) + parseInt(h.expires_in || '3600', 10)
    }));
  } catch (e) {}
  history.replaceState(null, '', location.pathname + location.search);
  document.documentElement.dataset.signedIn = '1';
  // What they were doing when they were asked to sign in, read here and handed
  // to the foot of the page, which is where the code that can finish it lives.
  var want = null;
  try {
    want = JSON.parse(localStorage.getItem('ancienttrees_pending') || 'null');
    localStorage.removeItem('ancienttrees_pending');
  } catch (e) {}
  // Half an hour, because a magic link is read in another app and sometimes on
  // another device, and replaying a press from yesterday is a surprise.
  if (!want || !want.at || Date.now() - want.at > 1800000) want = {};
  // BACK TO WHERE THEY WERE GOING (Hidde, 2026-11-12: "als je inlogt kom je
  // op de pagina waar ze al op hadden geklikt"; Auth0's returnTo, Google's
  // continue=). Supabase returns to redirect_to, which is the path without its
  // query, so /profile?u=X came back as /profile, the visitor's OWN profile,
  // and a tap that was going somewhere (a name on the home page) came back to
  // where it started. The sheet wrote the exact address it was opened on
  // (back) or the one the tap was for (go); when the token lands anywhere
  // else, the act is put back with relay set and the page goes there, where
  // the leg above hands it on. Same-site paths only, never a full url.
  var dest = want.go || want.back || '';
  var same = false;
  try { same = dest.charAt(0) === '/' && new URL(dest, location.href).origin === location.origin; } catch (e) {}
  if (same) {
    if (dest.split('#')[0] !== location.pathname + location.search) {
      try {
        want.relay = 1;
        localStorage.setItem('ancienttrees_pending', JSON.stringify(want));
        window.atRelaying = true;
        location.replace(dest);
        return;
      } catch (e) {}
    } else if (dest.indexOf('#') > -1 && !location.hash) {
      history.replaceState(null, '', dest);
    }
  }
  window.atJustSignedIn = want;
})();
</script>
`;

export const SIGNIN_JS = `
<script>
(function() {
  var SB = '${SUPABASE_URL}';
  var SBK = '${SUPABASE_KEY}';
  // 1. the returning magic link is caught in the HEAD now, by SIGNIN_CATCH_JS
  //    at the top of this file, for the reason written there. What is left
  //    here is the half that needs the rest of the page: finishing the act
  //    that asked for the sign-in.
  if (window.atJustSignedIn) landed();
  else settleIfSignedIn();

  // WHAT HAPPENS ON THE PAGE YOU LAND ON (2026-09-18). Hidde: signing in and
  // out is clunky about which pages you land on. Two halves were missing. The
  // first is fixed in the head (SIGNIN_CATCH_JS): the page now knows you are
  // signed in before any of its own scripts ask. This is the second.
  //
  // THE ACT THAT ASKED FOR THE SIGN-IN WAS DROPPED. You press Save, the sheet
  // says "Sign in to save the Totteridge Yew", you sign in, and the tree is not
  // saved: you are returned to the page you were on and have to press it again.
  // The convention is not ours to invent and we already record it
  // (CONVENTIONS.md, landing after you have added something): you land on the
  // thing, and its state is written ON it and stays there while it is true. So
  // the save is finished and the heart says Saved, which IS the
  // acknowledgement. Our own app has always worked this way, dismissing its
  // sheet back onto the tree; only the website lost the thread.
  //
  // A vote is deliberately NOT replayed. A save and a tick are one press and
  // the account was the only thing in the way; an opinion is not something to
  // post on somebody's behalf because they signed in afterwards.
  // YOUR FLAG, SET AT SIGN-IN (Hidde, 2026-10-29). Until you choose one, the
  // flag after your name is the country you appear to be in (countries.ts);
  // it used to be written only on /account, so almost nobody had one. Now
  // every sign-in writes it once. A chosen flag or "Don't show" is never
  // touched: atSettleCountry only fills an empty one.
  function settleFlag() {
    var s, uid;
    try {
      s = JSON.parse(localStorage.getItem('ancienttrees_session') || 'null');
      var b = s.access_token.split('.')[1].replace(/-/g, '+').replace(/_/g, '/');
      uid = JSON.parse(atob(b)).sub;
    } catch (e) { return; }
    if (!uid) return;
    function go() { window.atSettleCountry(SB, SBK, s.access_token, uid); }
    if (window.atSettleCountry) return go();
    var el = document.createElement('script');
    el.src = '/country.js';
    el.onload = function() { if (window.atSettleCountry) go(); };
    document.head.appendChild(el);
  }
  // AND ON EVERY VISIT WHILE SIGNED IN (Hidde, 2026-10-31: "Yes, build it").
  // A sign-in is rare: a stored session comes back for weeks without one, so
  // 47 of 53 accounts still had no flag two days after the sign-in fix. The
  // app already fills it on every profile load. One read per page, and a write
  // only while the flag is empty. A spent token waits for atRenew.
  function settleIfSignedIn() {
    try {
      var s = JSON.parse(localStorage.getItem('ancienttrees_session') || 'null');
      if (s && s.expires_at > Date.now() / 1000 + 60) settleFlag();
    } catch (e) {}
  }

  // THE MAIL BOX (Hidde, 2026-12-08, "Ja, bouw het"; supabase/mail-consent.sql).
  // Under every way in since 2026-12-17: Google and Apple ask it too, as they
  // leave. A tick travels two ways, because it is made before there is
  // an account: in the email request's data, which Supabase keeps on a NEW
  // account and the database trigger records; and in the pending intent this
  // page already keeps for the half hour a link is valid, so Google, Apple and
  // an EXISTING account record it on landing (landed() below). Nothing new on
  // the device.
  window.atMailBox = function(p) {
    var box = document.getElementById(p + '-mail');
    if (!box) return null;
    if (!box.checked) {
      // A tick from an earlier try, taken off again, is not a yes.
      try {
        var was = JSON.parse(localStorage.getItem('ancienttrees_pending') || 'null');
        if (was && was.mail) { delete was.mail; localStorage.setItem('ancienttrees_pending', JSON.stringify(was)); }
      } catch (e) {}
      return null;
    }
    var words = box.parentNode.textContent.trim();
    try {
      var want = JSON.parse(localStorage.getItem('ancienttrees_pending') || 'null') || {};
      if (!want.at) want.at = Date.now();
      want.mail = { where: box.getAttribute('data-where') || 'web-signup', words: words };
      localStorage.setItem('ancienttrees_pending', JSON.stringify(want));
    } catch (e) {}
    return { mail_yes: box.getAttribute('data-where') || 'web-signup', mail_words: words };
  };
  function recordMailYes(m) {
    try {
      var s = JSON.parse(localStorage.getItem('ancienttrees_session') || 'null');
      if (!s || !s.access_token) return;
      fetch(SB + '/rest/v1/rpc/set_mail_consent', {
        method: 'POST',
        headers: { 'apikey': SBK, 'Authorization': 'Bearer ' + s.access_token, 'Content-Type': 'application/json' },
        body: JSON.stringify({ p_weekly: true, p_product: true, p_where: String(m.where || 'web-signup'), p_words: String(m.words || '') })
      }).catch(function() {});
    } catch (e) {}
  }

  function landed() {
    var want = window.atJustSignedIn;
    if (want && want.mail) recordMailYes(want.mail);
    // The END of the funnel, which had no event: signin-open and
    // signin-link-sent said who was asked and who typed an address, and nothing
    // said who arrived back signed in.
    try { at.track('signin-done', want.kind || 'direct'); } catch (e) {}
    settleFlag();
    // An ambassador request has no tree: the city page's own script reads
    // this on DOMContentLoaded and reopens the confirm step (AmbassadorLine).
    if (want.kind === 'ambassador') { window.atPendingAmbassador = want.city || true; return; }
    if (want.kind === 'filter') { window.atPendingFilter = want.filter; return; }
    // The Plus question's "Tell me" (PlusAsk.astro reads it on DOMContentLoaded).
    if (want.kind === 'plus') { window.atPendingPlus = true; return; }
    // Follow: /profile reads this once it knows who is signed in.
    if (want.kind === 'follow') { window.atPendingFollow = want.user; return; }
    // A visitor's name: the row's own script opens the profile once it has
    // asked the server who sent it (visitors-row-js atGoVisitor).
    if (want.kind === 'visitor') {
      window.atPendingVisitor = want.sighting;
      if (window.atGoVisitor) window.atGoVisitor();
      return;
    }
    if (!want.tree) return;
    if (!document.querySelector('[data-tree="' + want.tree + '"]')) return;
    // The account's answer FIRST. Both lists were fetched by their own scripts
    // a moment ago and neither hands back a handle to wait on, so this asks
    // again: two requests, only on the sign-in landing, only when there is an
    // act to finish. Replaying ahead of them would be painted straight back off
    // by the answer landing after it, and atPushVisited does nothing at all
    // until the visited list has arrived.
    var jobs = [];
    if (window.atSyncSaves) jobs.push(Promise.resolve(window.atSyncSaves()));
    if (window.atSyncVisited) jobs.push(Promise.resolve(window.atSyncVisited()));
    Promise.all(jobs).then(function() {
      if (want.kind === 'save' && window.atSaveTree) {
        window.atSaveTree(want.tree, true);
      } else if (want.kind === 'collect' && window.atOpenCollect) {
        // The seal asks a question rather than ticking (2026-10-10), so the
        // act that finishes is the question: the sheet reopens on its tree.
        window.atOpenCollect(want.tree);
      } else if (want.kind === 'visit' && window.atPushVisited) {
        if (!(window.atHasVisited && window.atHasVisited(want.tree))) {
          window.atPushVisited(want.tree, true);
          try { at.track('visit'); } catch (e) {}
        }
        if (window.atPaintSeen) window.atPaintSeen();
        if (window.atPaintPassport) window.atPaintPassport();
      }
    }).catch(function() {});
  }

  // Keep the session alive. Supabase hands out an access token that lasts an
  // hour and a refresh token that lasts far longer, and until 2026-08-18
  // nothing ever used the second one. So an hour after signing in, session()
  // started returning null everywhere: saves stopped syncing to the account,
  // the union on /account stopped running, and nothing said so. Hidde hit it
  // exactly that way ("im logged in saving trees but nothing is showing up"),
  // and on a second device there was nothing to show.
  //
  // Renewed on load when the token is spent or within five minutes of it, and
  // SINCE 2026-12-20 WHILE THE PAGE STAYS OPEN TOO: every minute it is in
  // view, and the moment somebody comes back to the tab. It ran on load only,
  // so a tab left open for an hour asked a signed-in person to sign in at
  // their next tap (Hidde: "ik moet voor me gevoel vaak inloggen").
  //
  // One tab at a time (navigator.locks), and each reads the store again once
  // it is its turn: a refresh token works once, and a second tab spending the
  // same one late ends the whole session.
  var renewing = null, settled = false;
  function storedSession() {
    try { return JSON.parse(localStorage.getItem('ancienttrees_session')); } catch (e) { return null; }
  }
  function due(s) { return !!(s && s.refresh_token && !(s.expires_at > Date.now() / 1000 + 300)); }
  function renewed() {
    var s = storedSession();
    // The scripts that decided before this answer existed ask again, and the
    // ones that hold the old token take the new one.
    try { document.dispatchEvent(new CustomEvent('at:renewed', { detail: s && s.access_token })); } catch (e) {}
    if (settled) return;
    settled = true;
    // And the bar, which painted itself before this answer existed and so
    // said Sign in to somebody who was signed in (Hidde, 2026-09-25: "in
    // het menu staat nog steeds sign in, als ik naar mijn account ga ben
    // ik wel ingelogd").
    if (window.atPaintNav) window.atPaintNav(true);
    if (window.atSyncSaves) window.atSyncSaves();
    settleFlag();
  }
  function askForRenewal() {
    var s = storedSession();
    if (!due(s)) { if (s) renewed(); return Promise.resolve(); }
    var stop = window.AbortController ? new AbortController() : null;
    var timer = stop && setTimeout(function() { stop.abort(); }, 20000);
    return fetch(SB + '/auth/v1/token?grant_type=refresh_token', {
      method: 'POST',
      headers: { 'apikey': SBK, 'Content-Type': 'application/json' },
      body: JSON.stringify({ refresh_token: s.refresh_token }),
      signal: stop ? stop.signal : undefined
    }).then(function(r) {
      if (r.ok) return r.json();
      // Only 400/401/403 mean the refresh token is spent or revoked. A 429 or
      // 5xx is a server blip: keep the session and try again in a minute.
      return (r.status === 400 || r.status === 401 || r.status === 403) ? null : 'blip';
    }).then(function(j) {
      clearTimeout(timer);
      if (j === 'blip') return;
      var now = storedSession();
      // Signed out while this was on its way: that stands.
      if (!now) return;
      // Renewed or signed in by another tab meanwhile: theirs stands.
      if (now.refresh_token !== s.refresh_token) { renewed(); return; }
      if (!j || !j.access_token) {
        // The refresh token is spent or revoked. Clear it rather than leave
        // a dead session that makes the site look signed in.
        try { localStorage.removeItem('ancienttrees_session'); } catch (e) {}
        if (window.atPaintNav) window.atPaintNav(false);
        try { document.dispatchEvent(new CustomEvent('at:signedout')); } catch (e) {}
        return;
      }
      try {
        localStorage.setItem('ancienttrees_session', JSON.stringify({
          access_token: j.access_token,
          refresh_token: j.refresh_token || s.refresh_token,
          expires_at: Math.floor(Date.now() / 1000) + (j.expires_in || 3600)
        }));
      } catch (e) {}
      renewed();
    });
  }
  // atRefreshing: the one door (collection-js verify) waits for this answer
  // before it decides who is signed in. Without it the door ran first, saw
  // the spent token, and kept "signed out" for the whole page: back after an
  // hour, the bar said signed in and every save opened sign-in (2026-11-17).
  window.atRenew = function() {
    if (renewing) return renewing;
    if (!due(storedSession())) return Promise.resolve();
    var turn;
    try {
      // The turn is kept half a second after the new session is stored: another
      // tab can read the store a moment late, and would spend the same token
      // (live page check, 2026-12-24). This tab goes on without that wait.
      turn = navigator.locks ? new Promise(function(done) {
        navigator.locks.request('ancienttrees-renew', function() {
          return askForRenewal().then(done, done).then(function() {
            return new Promise(function(next) { setTimeout(next, 500); });
          });
        }).catch(function() { askForRenewal().then(done, done); });
      }) : askForRenewal();
    } catch (e) { turn = askForRenewal(); }
    renewing = window.atRefreshing = Promise.resolve(turn).catch(function() {}).then(function() { renewing = null; });
    return renewing;
  };
  settled = !!storedSession() && !due(storedSession());
  window.atRenew();
  function renewInView() { if (!document.hidden) window.atRenew(); }
  setInterval(renewInView, 60000);
  document.addEventListener('visibilitychange', renewInView);
  window.addEventListener('pageshow', renewInView);
  window.addEventListener('online', renewInView);

  // Google, added 2026-08-20. One redirect: Supabase talks to Google, Google
  // sends the person back to Supabase, and Supabase returns them here with the
  // tokens in the fragment, which the code at the top of this file already
  // catches on whatever page they were on. Nothing else to wire.
  window.atOAuth = function(provider) {
    var back = location.origin + location.pathname;
    // Measured, because until 2026-09-18 this route emitted nothing and the
    // email route below was the funnel's only event. It had fired ZERO times
    // ever while twelve accounts existed, so every account on the site had
    // arrived by a path nothing recorded and nobody could say which.
    try { at.track('signin-oauth', provider); } catch (e) {}
    // Google's account chooser every time (Hidde, 2026-11-24: "i cant switch
    // account and i dont know the account it suggests"); without it Google
    // takes the account the browser is signed in to.
    location.href = SB + '/auth/v1/authorize?provider=' + provider
      + (provider === 'google' ? '&prompt=select_account' : '')
      + '&redirect_to=' + encodeURIComponent(back);
  };
  document.addEventListener('click', function(e) {
    var g = e.target.closest('#signin-google, #acct-google');
    if (g) { e.preventDefault(); window.atMailBox(g.id.split('-')[0]); window.atOAuth('google'); }
    // Apple, 2026-09-12, through the identical redirect. The app signs in with
    // Apple natively and a browser has no native credential to present, so the
    // web takes the ordinary OAuth route and the only difference from Google is
    // the word. It sits on the SECOND screen (SignInPanel.astro says why), so
    // this listener fires only after More options. The buttons render only where
    // APPLE_SIGNIN is on, so it is dormant rather than wrong while that is off.
    var a = e.target.closest('#signin-apple, #acct-apple');
    if (a) { e.preventDefault(); window.atMailBox(a.id.split('-')[0]); if (${APPLE_JS}) atAppleJS(); else window.atOAuth('apple'); }
  });

  // APPLE'S OWN SCRIPT, FOR THE NAME (2026-11-02, site-config.ts APPLE_JS).
  // The redirect never carries a name, so the first Apple sign-in on the web
  // left a generated one ("Tall Ginkgo 6205"). Apple's script answers our page
  // directly, with the name on the first authorisation, and its id token goes
  // to the same token endpoint the app posts to. The session then arrives
  // the way a Google return does, in the fragment of a reload, so the head
  // catch and everything after it run unchanged. Anything but a cancel falls
  // back to the redirect: a sign-in without a name beats no sign-in.
  var APPLE_LANG = { nl: 'nl_NL', de: 'de_DE', fr: 'fr_FR', es: 'es_ES', it: 'it_IT', pt: 'pt_PT', ja: 'ja_JP' };
  function appleScript() {
    if (window.AppleID) return Promise.resolve();
    return new Promise(function(ok, no) {
      var loc = APPLE_LANG[(document.documentElement.lang || 'en').slice(0, 2)] || 'en_US';
      var s = document.createElement('script');
      s.src = 'https://appleid.cdn-apple.com/appleauth/static/jsapi/appleid/1/' + loc + '/appleid.auth.js';
      s.onload = function() { ok(); };
      s.onerror = function() { no(new Error('apple script')); };
      document.head.appendChild(s);
    });
  }
  function sha256hex(text) {
    return crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)).then(function(buf) {
      return Array.prototype.map.call(new Uint8Array(buf), function(b) {
        return ('0' + b.toString(16)).slice(-2);
      }).join('');
    });
  }
  // "Hidde Burgmans" becomes "Hidde B.", the app's Profiles.shortName.
  function shortName(first, last) {
    first = (first || '').trim(); last = (last || '').trim();
    if (!first) return last.slice(0, 40);
    return (last ? first + ' ' + last.charAt(0) + '.' : first).slice(0, 40);
  }
  // The server's starting name, which a provider's name replaces (the app's
  // Profiles.isGeneratedName); a name somebody chose is never touched.
  function generated(n) { return /^[A-Z][a-z]+ [A-Z][a-z]+ [0-9]{4}$/.test(n || ''); }
  function nameTheAccount(token, name) {
    if (!name) return Promise.resolve();
    var uid;
    try {
      var b = token.split('.')[1].replace(/-/g, '+').replace(/_/g, '/');
      uid = JSON.parse(atob(b)).sub;
    } catch (e) { return Promise.resolve(); }
    var h = { apikey: SBK, Authorization: 'Bearer ' + token };
    return fetch(SB + '/rest/v1/profiles?select=display_name&user_id=eq.' + encodeURIComponent(uid), { headers: h })
      .then(function(r) { return r.ok ? r.json() : []; })
      .then(function(rows) {
        var now = rows && rows[0] ? rows[0].display_name : '';
        if (now && !generated(now)) return;
        h['Content-Type'] = 'application/json';
        h.Prefer = 'resolution=merge-duplicates';
        return fetch(SB + '/rest/v1/profiles?on_conflict=user_id', {
          method: 'POST', headers: h, body: JSON.stringify([{ user_id: uid, display_name: name }])
        });
      })
      .catch(function() {});
  }
  function atAppleJS() {
    try { at.track('signin-oauth', 'apple-js'); } catch (e) {}
    var raw = Array.prototype.map.call(crypto.getRandomValues(new Uint8Array(16)), function(b) {
      return ('0' + b.toString(16)).slice(-2);
    }).join('');
    appleScript()
      .then(function() { return sha256hex(raw); })
      .then(function(hashed) {
        window.AppleID.auth.init({
          clientId: '${APPLE_SERVICES_ID}', scope: 'name email',
          redirectURI: '${APPLE_JS_RETURN}', nonce: hashed, usePopup: true
        });
        return window.AppleID.auth.signIn();
      })
      .then(function(res) {
        var idt = res && res.authorization && res.authorization.id_token;
        if (!idt) throw new Error('no token');
        var nm = res.user && res.user.name ? shortName(res.user.name.firstName, res.user.name.lastName) : '';
        return fetch(SB + '/auth/v1/token?grant_type=id_token', {
          method: 'POST', headers: { apikey: SBK, 'Content-Type': 'application/json' },
          body: JSON.stringify({ provider: 'apple', id_token: idt, nonce: raw })
        }).then(function(r) {
          if (!r.ok) throw new Error('token ' + r.status);
          return r.json();
        }).then(function(s) {
          return nameTheAccount(s.access_token, nm).then(function() {
            history.replaceState(null, '', location.pathname + location.search
              + '#access_token=' + encodeURIComponent(s.access_token)
              + '&refresh_token=' + encodeURIComponent(s.refresh_token || '')
              + '&expires_in=' + encodeURIComponent(s.expires_in || 3600));
            location.reload();
          });
        });
      })
      .catch(function(err) {
        var why = (err && (err.error || err.message)) || '';
        if (why === 'popup_closed_by_user' || why === 'user_cancelled_authorize') return;
        window.atOAuth('apple');
      });
  }

  // WHERE "OPEN IN THE APP" LANDS: the tree that was tapped, else the tree or
  // the city this page is about, else the app as it stands. Never a tree that
  // merely happens to be on the page: until 2026-12-21 this took the first
  // [data-tree] it found, so from the home page every tap opened General
  // Sherman, the first card there (Hidde). pagecheck walk_open_in_app.
  // Another domain, so iOS opens the app (site-config OPEN_APP_URL).
  function appHref(want) {
    var page = document.querySelector('[data-et-tree]');
    var city = document.querySelector('[data-app-city]');
    var at = location.hash.indexOf('#tree=') === 0 ? location.hash.slice(6) : '';
    try { at = decodeURIComponent(at); } catch (e) { at = ''; }
    var tree = (want && want.tree) || (page && page.getAttribute('data-tree')) || at;
    return 'https://open.ancienttrees.app/open'
      + (tree ? '?tree=' + encodeURIComponent(tree)
        : city ? '?city=' + encodeURIComponent(city.getAttribute('data-app-city')) : '');
  }

  // ONE WIRING, RUN PER SURFACE. The dialog and the account page render the
  // same panel (SignInPanel.astro) with different id prefixes, because both
  // are on /account at once and two elements cannot share an id. Everything
  // below therefore takes the prefix rather than naming the dialog's ids, so a
  // behaviour cannot exist on one surface and not the other.
  function wire(p) {
    var el = function(n) { return document.getElementById(p + '-' + n); };
    if (!el('more')) return;

    // CONTINUE IN THE APP takes the loud slot on an iPhone and nowhere else,
    // demoting Google, which holds it everywhere else.
    var ua = navigator.userAgent || '';
    var isIOS = /iPhone|iPad|iPod/.test(ua)
      || (ua.indexOf('Macintosh') > -1 && navigator.maxTouchPoints > 1);
    if (isIOS && el('openapp')) {
      var open = el('openapp');
      var loud = document.querySelector('#' + p + '-google.oauth-loud');
      if (loud) { loud.classList.remove('oauth-loud'); loud.classList.add('oauth-quiet'); }
      // Where it lands is decided again at every opening (atOpenSignIn).
      open.setAttribute('href', appHref());
      open.hidden = false;
      // The rule separates continuing from signing in, so it belongs directly
      // under the app button rather than where the sign-in layout left it.
      var rule = el('rule');
      if (rule) {
        rule.hidden = false;
        if (open.nextSibling !== rule) open.parentNode.insertBefore(rule, open.nextSibling);
      }
      // The headline becomes the offer the button makes, and the subtitle goes
      // with it: "Sign in to save X" under "works better in the app" answers a
      // question nobody asked.
      var title = el('title');
      if (title && title.getAttribute('data-app')) {
        title.setAttribute('data-generic', title.getAttribute('data-app'));
        title.textContent = title.getAttribute('data-app');
      }
      var sub = el('sub');
      if (sub) sub.hidden = true;
      var host = open.closest('.signin-dialog') || open.parentNode;
      if (host && host.classList) host.classList.add('signin-dialog--app');
      // "Get the app" at the foot is the same offer as the button at the top.
      var al = open.parentNode.querySelector('.signin-applink');
      if (al) al.hidden = true;
    }

    // THE SECOND SCREEN: every remaining route, and "More options" gone.
    el('more').addEventListener('click', function() {
      ['apple', 'emailbtn'].forEach(function(n) { if (el(n)) el(n).hidden = false; });
      el('more').hidden = true;
    });
    // The address is asked for only once somebody has chosen to type one.
    if (el('emailbtn')) el('emailbtn').addEventListener('click', function() {
      if (el('rest')) el('rest').hidden = false;
      el('emailbtn').hidden = true;
      if (el('email')) el('email').focus();
    });

    // THE CODE FROM THE MAIL (SignInCode.astro, 2026-12-15). The last digit
    // sends; a wrong code keeps the step and empties the field, as in the apps. The
    // session then arrives the way Apple's and a link's do, in the fragment of
    // a reload, so the head catch and the tap they came for run unchanged.
    var cf = el('code-form');
    if (!cf) return;
    var field = el('code'), no = el('code-no'), asking = false;
    var digits = parseInt(cf.getAttribute('data-digits'), 10) || 8, last = '';
    function say(text) { no.textContent = text || ''; no.hidden = !text; }
    function tryCode() {
      if (asking) return;
      var code = field.value.replace(/[^0-9]/g, '');
      if (code.length < 6) { say(cf.getAttribute('data-short')); field.focus(); return; }
      asking = true; say('');
      cf.setAttribute('aria-busy', 'true');
      fetch(SB + '/auth/v1/verify', {
        method: 'POST', headers: { apikey: SBK, 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: el('email').value.trim(), token: code, type: 'email' })
      }).then(function(r) {
        if (!r.ok) throw new Error('code ' + r.status);
        return r.json();
      }).then(function(s) {
        if (!s || !s.access_token) throw new Error('no session');
        try { at.track('signin-code', 'in'); } catch (e) {}
        history.replaceState(null, '', location.pathname + location.search
          + '#access_token=' + encodeURIComponent(s.access_token)
          + '&refresh_token=' + encodeURIComponent(s.refresh_token || '')
          + '&expires_in=' + encodeURIComponent(s.expires_in || 3600));
        location.reload();
      }).catch(function() {
        asking = false;
        cf.removeAttribute('aria-busy');
        // Left standing, every digit typed after it sent the same code again (2026-12-17).
        field.value = last = '';
        field.focus();
        say(cf.getAttribute('data-wrong'));
        try { at.track('signin-code', 'wrong'); } catch (e) {}
      });
    }
    field.addEventListener('input', function() {
      // Digits only: a code pasted as "1234 5678" signs in.
      var d = field.value.replace(/[^0-9]/g, '').slice(0, digits);
      if (d !== field.value) field.value = d;
      if (d === last) return; // a digit too many changes nothing
      last = d;
      say('');
      if (d.length === digits) tryCode();
    });
    cf.addEventListener('submit', function(ev) { ev.preventDefault(); tryCode(); });
    el('code-open').addEventListener('click', function() {
      this.hidden = true;
      el('code-box').hidden = false;
      field.focus();
      try { at.track('signin-code', 'opened'); } catch (e) {}
    });
  }
  // A mail just went out: the code step closed and empty.
  window.atCodeStep = function(p) {
    var f = document.getElementById(p + '-code');
    if (!f) return;
    f.value = '';
    f.dispatchEvent(new Event('input'));
    document.getElementById(p + '-code-no').hidden = true;
    // Closed again: the magic link leads, the code opens from its own line (Hidde, 2026-12-30).
    document.getElementById(p + '-code-box').hidden = true;
    document.getElementById(p + '-code-open').hidden = false;
  };
  wire('signin');
  wire('acct');

  var dlg = document.getElementById('signin-dialog');
  if (!dlg) return;
  window.atOpenSignIn = function(treeName, reason, want) {
    // What the person was trying to DO, kept for the page they come back to.
    // Written here rather than at each gate so a new gate cannot forget it, and
    // cleared below the moment they dismiss the sheet instead of signing in.
    // And WHERE (2026-11-12): the exact address the sheet was opened on, query
    // and map state included, so the return lands on it and not on the bare
    // path Supabase hands back; want.go when the tap was on its way to another
    // page. The head (SIGNIN_CATCH_JS) takes them there.
    try {
      var keep = { at: Date.now(), back: location.pathname + location.search + location.hash };
      if (want && want.go) keep.go = want.go;
      if (want && want.tree) {
        keep.kind = want.kind; keep.tree = want.tree;
      } else if (want && want.kind === 'filter' && want.filter) {
        // The map's Favourites or My trees chip (2026-10-07): switched on
        // after the sign-in rather than forgotten by it.
        keep.kind = 'filter'; keep.filter = want.filter;
      } else if (want && want.kind === 'ambassador' && want.city) {
        // The open seat (Hidde, 2026-10-07: "it should fire a login screen
        // and after that confirm ambassadorship"): the city, so the page
        // they land back on reopens the confirm step rather than swallowing
        // the tap.
        keep.kind = 'ambassador'; keep.city = want.city;
      } else if (want && want.kind === 'plus') {
        // "Tell me" on the Plus question (2026-11-04): the page they land back
        // on reopens that step; nothing is pressed for them.
        keep.kind = 'plus'; keep.city = want.city || '';
      } else if (want && want.kind === 'follow' && want.user) {
        // Follow on somebody's profile (2026-10-28): who, so the profile
        // they land back on follows them, as a save is finished after it.
        keep.kind = 'follow'; keep.user = want.user;
      } else if (want && want.kind === 'visitor' && want.sighting) {
        // A name in the home page's New from visitors row (2026-11-12): the
        // account id comes only to a signed-in caller, so the row finds the
        // profile once the sign-in lands and opens it (visitors-row-js).
        keep.kind = 'visitor'; keep.sighting = want.sighting;
      }
      localStorage.setItem('ancienttrees_pending', JSON.stringify(keep));
    } catch (e) {}
    var toApp = document.getElementById('signin-openapp');
    if (toApp) toApp.setAttribute('href', appHref(want));
    // Name the tree that was just saved. A 'feedback' reason (the gated
    // vote/report/contribute flows) swaps both lines: nothing was saved, so the
    // save wording would be a lie. On a phone the headline is already the app
    // offer and stays that way.
    var sub = document.getElementById('signin-sub');
    var title = document.getElementById('signin-title');
    var appMode = !!document.querySelector('#signin-openapp:not([hidden])');
    // The ambassador seat names what was pressed (2026-10-08), the app's
    // SignInReason.ambassador.
    var amb = want && want.kind === 'ambassador';
    // Follow names the person, the app's SignInReason.follow.
    var fol = reason === 'follow';
    if (title && !appMode && fol) {
      title.textContent = (title.getAttribute('data-follow') || '').replace('%s', treeName || '');
    } else if (title && !appMode) {
      title.textContent = title.getAttribute(
        amb ? 'data-ambassador'
        : reason === 'contribute' ? 'data-contribute'
        : reason === 'feedback' ? 'data-feedback'
        : reason === 'expired' ? 'data-expired' : 'data-generic') || title.textContent;
    }
    if (sub && !appMode) {
      if (amb) {
        sub.textContent = sub.getAttribute('data-ambassador') || sub.getAttribute('data-generic');
      } else if (fol) {
        sub.textContent = sub.getAttribute('data-follow') || sub.getAttribute('data-generic');
      } else if (reason === 'contribute') {
        sub.textContent = sub.getAttribute('data-contribute') || sub.getAttribute('data-generic');
      } else if (reason === 'expired') {
        sub.textContent = sub.getAttribute('data-expired') || sub.getAttribute('data-generic');
      } else if (reason === 'feedback') {
        sub.textContent = sub.getAttribute('data-feedback') || sub.getAttribute('data-generic');
      } else {
        var tpl = treeName ? sub.getAttribute('data-named') : null;
        sub.textContent = tpl ? tpl.replace('%s', treeName) : sub.getAttribute('data-generic');
      }
    }
    // Back to the FIRST screen, because a dialog is reopened on the same page
    // and would otherwise remember a state the visitor did not choose.
    var rest = document.getElementById('signin-rest');
    var moreBtn = document.getElementById('signin-more');
    if (rest) rest.hidden = true;
    if (moreBtn) moreBtn.hidden = false;
    var eb = document.getElementById('signin-emailbtn');
    if (eb) eb.hidden = true;
    var ap = document.getElementById('signin-apple');
    if (ap) ap.hidden = true;
    if (dlg.showModal) { dlg.showModal(); } else { location.href = '/account'; }
    // The TOP of the funnel, and the number that decides what the low account
    // count means (2026-09-18). Without it, "few people sign in" cannot be
    // told apart from "few people are ever asked to", which are opposite
    // problems with opposite fixes. The detail says what asked: a save, a
    // gated vote or report, or the plain sign-in link in the bar.
    // And it counts a PERSON ASKING, never a page showing (2026-10-09). The
    // contribute page opens this dialog by itself on load for anybody signed
    // out, which is the gate working, and for a fortnight every such load
    // counted as a sign-in open: 340 of 394, 228 of them on one day. A number
    // that cannot tell a tap from a pageview answers nothing, so an auto-open
    // passes want.quiet and is not counted.
    if (!(want && want.quiet)) {
      try { at.track('signin-open', reason || (treeName ? 'save' : 'direct')); } catch (e) {}
    }
  };
  document.addEventListener('click', function(e) {
    var t = e.target.closest('[data-signin]');
    if (t) { e.preventDefault(); window.atOpenSignIn(); }
  });

  // SIGNING IN NEVER TAKES YOU OFF YOUR PAGE. Hidde, 2026-09-18: "hij moet
  // zich vertonen over de pagina waar je bent zodat je terug kan naar waar je
  // was." The nav's account entries pointed at /account, so signing in from a
  // tree page meant leaving it, and the only way back was the back button.
  // The heart has opened this sheet in place since the day it was built; the
  // nav simply never did, because for most of the site there was no sheet to
  // open (it is Base's now, which is the other half of this change).
  //
  // Signed IN they still go to /account, because then it is a real page with
  // your trees on it rather than a sign-in form. On /account itself there is
  // nothing to open a sheet over, so those links are left alone.
  // A sign-in link that failed (caught in the head, see SIGNIN_CATCH_JS):
  // open the sheet saying the link expired, with the way to a new one on it.
  if (window.atSignInFailed) {
    window.atSignInFailed = null;
    window.atOpenSignIn(null, 'expired');
  }
  document.addEventListener('click', function(e) {
    var a = e.target.closest ? e.target.closest('a[href^="/account"]') : null;
    if (!a) return;
    if (document.documentElement.dataset.signedIn === '1') return;
    if (location.pathname === '/account' || location.pathname === '/account/') return;
    e.preventDefault();
    var d = a.closest('details');
    if (d) d.open = false;
    window.atOpenSignIn();
  });
  // CLOSING IT IS A NO. Every dismissal ends here (the corner, the backdrop,
  // Escape, and the swipe below all call close()), so the act it was going to
  // finish is dropped in one place rather than in four.
  dlg.addEventListener('close', function() {
    // The close event arrives a task AFTER close(). If the sheet has been
    // opened again by then for a new act (a second tap in the same instant),
    // the intent in storage is the new one, and wiping it here would lose it
    // (2026-10-07, found by the smoke harness tapping two gates back to back).
    if (dlg.open) return;
    // Unless a link is already in their inbox. That sheet is CLOSED on purpose
    // by somebody going off to read their mail, often on the other device, and
    // the save they asked for should still be waiting when the link brings them
    // back.
    var sent = document.getElementById('signin-sent');
    if (sent && !sent.hidden) return;
    try { localStorage.removeItem('ancienttrees_pending'); } catch (e) {}
  });
  document.getElementById('signin-close').addEventListener('click', function() { dlg.close(); });
  dlg.addEventListener('click', function(e) { if (e.target === dlg) dlg.close(); });

  // SWIPE IT AWAY. The handle has been drawing a promise since the sheet took
  // this shape and nothing honoured it (Hidde, 2026-09-18). Material 3 settles
  // a modal bottom sheet to a detent or to hidden, so a downward drag is a
  // dismissal; ours has one stop, so it is open or gone. Apple's sheets are
  // the same gesture, which is why no invention was needed here.
  //
  // Phone only. Above 600px this is a centred dialog and a drag would mean
  // nothing; the close button, the backdrop and Escape work at every width.
  (function() {
    var mq = window.matchMedia('(max-width: 600px)');
    var y0 = 0, dy = 0, t0 = 0, active = false;
    function rest() { dlg.classList.remove('is-dragging'); dlg.style.transform = ''; }
    dlg.addEventListener('touchstart', function(e) {
      if (!mq.matches || e.touches.length !== 1) return;
      // A finger landing on a scrolled sheet scrolls it. Only a sheet already
      // at its top can be dragged away, which is the map sheet's rule too and
      // is what stops the two gestures fighting.
      if (dlg.scrollTop > 0) return;
      active = true; y0 = e.touches[0].clientY; dy = 0; t0 = Date.now();
      dlg.classList.add('is-dragging');
    }, { passive: true });
    dlg.addEventListener('touchmove', function(e) {
      if (!active) return;
      dy = e.touches[0].clientY - y0;
      // Down only: there is nothing above this sheet to drag it into.
      if (dy <= 0) { dy = 0; dlg.style.transform = ''; return; }
      e.preventDefault();
      dlg.style.transform = 'translateY(' + dy + 'px)';
    }, { passive: false });
    function release() {
      if (!active) return;
      active = false;
      dlg.classList.remove('is-dragging');
      // Far enough, or a flick. The flick matters: a short fast swipe is how
      // people actually dismiss a sheet, and distance alone refuses it.
      var far = dy > dlg.offsetHeight * 0.25;
      var flick = dy > 40 && (Date.now() - t0) < 300;
      if (far || flick) {
        dlg.style.transform = 'translateY(100%)';
        setTimeout(function() { dlg.close(); }, 220);
      } else {
        dlg.style.transform = '';
      }
    }
    dlg.addEventListener('touchend', release);
    dlg.addEventListener('touchcancel', release);
    // A reopened sheet must not inherit where the last drag left it.
    dlg.addEventListener('close', rest);
  })();
  var holdForSuggestion = window.atWireEmailSuggest ? window.atWireEmailSuggest('signin') : function() { return false; };
  // Back from "check your inbox" to the field, the address still in it.
  document.getElementById('signin-change').addEventListener('click', function() {
    document.getElementById('signin-sent').hidden = true;
    document.getElementById('signin-ask').hidden = false;
    var rest = document.getElementById('signin-rest');
    if (rest) rest.hidden = false;
    var f = document.getElementById('signin-email');
    f.focus();
    f.select();
  });
  document.getElementById('signin-form').addEventListener('submit', function(ev) {
    ev.preventDefault();
    var email = document.getElementById('signin-email').value.trim();
    if (!email) return;
    if (holdForSuggestion()) return;
    var otp = { email: email, create_user: true };
    var mail = window.atMailBox('signin');
    if (mail) otp.data = mail;
    fetch(SB + '/auth/v1/otp?redirect_to=' + encodeURIComponent(location.origin + location.pathname), {
      method: 'POST',
      headers: { 'apikey': SBK, 'Content-Type': 'application/json' },
      body: JSON.stringify(otp)
    }).then(function(r) {
      // The send-email hook refuses an address whose domain cannot receive
      // mail ("undeliverable:<corrected address or nothing>", 2026-11-18): say
      // so, and the "Did you mean" line under the field stays where it is.
      if (r.status === 422) return r.json().then(function(b) {
        if (String((b && b.msg) || '').indexOf('undeliverable:') !== 0) throw new Error('otp');
        try { at.track('email-undeliverable'); } catch (e) {}
        var f = document.getElementById('signin-email');
        f.setCustomValidity(document.getElementById('signin-form').getAttribute('data-nomail') || '');
        document.getElementById('signin-form').reportValidity();
        f.addEventListener('input', function clear() { f.setCustomValidity(''); f.removeEventListener('input', clear); });
      });
      if (!r.ok) throw new Error('otp');
      document.getElementById('signin-sent-to').textContent = email;
      document.getElementById('signin-ask').hidden = true;
      document.getElementById('signin-sent').hidden = false;
      window.atCodeStep('signin');
      try { at.track('signin-link-sent'); } catch (e) {}
    }).catch(function() {
      var f = document.getElementById('signin-email');
      f.setCustomValidity('That did not work; try again in a minute.');
      document.getElementById('signin-form').reportValidity();
      setTimeout(function() { f.setCustomValidity(''); }, 3000);
    });
  });
})();
</script>
`;
