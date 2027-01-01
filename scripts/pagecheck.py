#!/usr/bin/env python3
"""Do the pages RUN, and do they answer the hand? A real Chrome opens a fixed
set of pages and waits; then (2026-12-08) taps every kind of button and
zooms and drags the maps (run_hand_walks below).

Hidde, 2026-11-06 ("ons platform wordt steeds groter, dit soort fouten worden
steeds duurder", then "dit lijkt me een goed systeem doe het"): that afternoon
/explore crashed every visitor's tab a few seconds after loading (Chrome
"Error code 5"). The trees list painted its hearts with a function that
refiltered the map, the refilter redrew the list, forever. Every check in the
deploy passed, because qa.py and preflight read the HTML and the data and
never run a line of the JavaScript; the smoke test runs Chrome, but after the
site is live, and its hang was read as a fault of the test.

So this opens each page in Chrome at desktop and phone width, waits long
enough for the late work to happen (the card catalogue arrives after a few
seconds, which is exactly when that loop started), and fails when:
  - the tab crashed (the renderer died: Chrome's "Aw, Snap" / error code 5),
  - the page stopped answering (the main thread is stuck in a loop),
  - an uncaught JavaScript error came from our own scripts.
A failing page is opened once more before it counts, so one slow start is not
a blocked deploy; a broken page fails both times.

Two uses, one page set:
  python3 scripts/pagecheck.py                 the built site in site/dist,
                                               served locally (deploy.yml,
                                               BEFORE the upload: a failure
                                               keeps the old site live)
  python3 scripts/pagecheck.py --at-once 3     the same checks shared between
                                               three Chromes (deploy.yml)
  python3 scripts/pagecheck.py --live          https://ancienttrees.app
                                               (pages-live.yml, every hour)
  python3 scripts/pagecheck.py --base URL      any other origin

Needs Python Playwright (pip install playwright==1.60.0). It drives the Chrome
the machine already has (channel "chrome", as GitHub's ubuntu runners carry
google-chrome), else Playwright's own Chromium if one is installed.

Exit 0 when every page ran, 1 when one did not, 2 when no browser could start.
"""
import argparse
import faulthandler
import functools
import hashlib
import os
import re
import signal
import subprocess
import sys
import tempfile
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "site" / "dist"
LIVE = "https://ancienttrees.app"

# The pages people land on, and every kind of map: the explore map over the
# United Kingdom is the 2026-11-06 crash, kept as its own line. The tree is the
# one uptime.yml fetches (lon_001); if it is ever retired, change both.
PAGES = [
    ("/", "home"),
    ("/explore", "explore map"),
    ("/explore#map=5.5/54.5/-3", "explore map over the United Kingdom"),
    ("/london", "city page"),
    ("/london/totteridge-yew", "tree page"),
    ("/united-kingdom", "country page"),
    ("/cities", "cities index"),
    ("/contribute", "contribute"),
    ("/feed", "the Feed (was /visitors)"),
    # The one map's mine view (mapPageScript({kind: "mine"})): it draws
    # signed out too, an empty world, so a fault in it shows here.
    ("/account", "your trees, the mine map"),
]
WIDTHS = [(1280, 800, "desktop"), (390, 844, "phone")]

# How long a page gets to do its late work before it is judged, and how long a
# stuck main thread is given to answer before it counts as hung.
SETTLE_S = 8
ANSWER_MS = 5000
LOAD_MS = 30000


class Pages(SimpleHTTPRequestHandler):
    """site/dist the way GitHub Pages serves it: /london is london.html
    FIRST, and london/index.html only when there is no london.html. The
    first deploy with this check (2026-11-06) served the folder's index
    first, and /london never finished loading, while the live /london was
    fine (GitHub answers it with london.html, 708 KB, checked with curl)."""

    def log_message(self, *a):
        pass

    def translate_path(self, path):
        clean = path.split("?", 1)[0].split("#", 1)[0]
        p = Path(super().translate_path(clean))
        if not p.suffix and not clean.endswith("/") and p.with_suffix(".html").is_file():
            return str(p.with_suffix(".html"))
        if p.is_dir() and (p / "index.html").is_file():
            return str(p / "index.html")
        return str(p)


def serve(dist):
    handler = functools.partial(Pages, directory=str(dist))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, "http://127.0.0.1:%d" % server.server_address[1]


def launch(pw):
    args = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--no-sandbox"]
    for kw in ({"channel": "chrome"}, {}):
        try:
            return pw.chromium.launch(args=args, **kw)
        except Exception as e:
            last = e
    raise last


def check(browser, base, path, size):
    """One page at one width: None when it ran, else what went wrong."""
    w, h, _ = size
    ctx = browser.new_context(viewport={"width": w, "height": h})
    page = ctx.new_page()
    origin = base.split("://", 1)[-1]
    crashed, errors = [], []
    page.on("crash", lambda *a: crashed.append(True))

    def on_error(e):
        stack = (getattr(e, "stack", "") or "") + " " + str(e)
        # Ours only: a page's own inline script, or a file served from it.
        # A failure inside the map library's WebGL start on a headless machine
        # is the machine, not the page (web_errors.py sees those as well).
        if origin in stack and "Failed to initialize WebGL" not in stack:
            errors.append(str(e).splitlines()[0][:200])
    page.on("pageerror", on_error)
    try:
        try:
            page.goto(base + path, wait_until="domcontentloaded", timeout=LOAD_MS)
        except Exception as e:
            if crashed:
                return "the tab crashed while loading"
            return "did not load (%s)" % str(e).splitlines()[0][:120]
        deadline = time.time() + SETTLE_S
        while time.time() < deadline:
            if crashed:
                return "the tab crashed (Chrome error code 5)"
            try:
                page.wait_for_function("true", timeout=ANSWER_MS)
            except Exception:
                if crashed:
                    return "the tab crashed (Chrome error code 5)"
                return "the page stopped answering (a script is stuck in a loop)"
            time.sleep(1)
        if crashed:
            return "the tab crashed (Chrome error code 5)"
        if errors:
            return "JavaScript error: " + errors[0]
        # Every share button answers (Hidde, 2026-12-08: the map's share in
        # the head did nothing, its page never loaded share-js.ts). A stand-in
        # system sheet records the call; a button that never reaches it is
        # dead.
        dead = page.evaluate("""() => {
            const calls = [];
            try { Object.defineProperty(navigator, 'share', { configurable: true,
                value: (d) => { calls.push(d); return Promise.resolve(); } }); } catch (e) { return []; }
            const dead = [];
            document.querySelectorAll('[data-share]').forEach((b) => {
                if (!b.offsetParent && getComputedStyle(b).position !== 'fixed') return;
                const n = calls.length;
                b.click();
                if (calls.length === n) dead.push((b.getAttribute('aria-label') || b.className).slice(0, 40));
            });
            return dead;
        }""")
        if dead:
            return "a share button does nothing when tapped (%s)" % ", ".join(dead[:3])
        # The share card (share-card-js.ts, 2026-12-18) is drawn in the page and
        # only for a signed-in reader, so it is drawn once here: a lying
        # photograph gives a lying card. scripts/test_share_card_web.py tests
        # what "Share your photo" does with it.
        card = page.evaluate("""async () => {
            if (!document.getElementById('addphoto')) return '';
            if (!window.atShareCard) return 'its script is not on the page';
            try {
                const c = document.createElement('canvas'); c.width = 1600; c.height = 1200;
                c.getContext('2d').fillRect(0, 0, 1600, 1200);
                const photo = await new Promise(ok => c.toBlob(ok, 'image/jpeg'));
                const b = await createImageBitmap(await atShareCard(photo, 'The Poplar of Borneostraat', 'Heemstede, Netherlands'));
                return b.width === 1440 && b.height === 1080 ? '' : 'it is ' + b.width + ' by ' + b.height;
            } catch (e) { return String(e); }
        }""")
        if card:
            return "the share card is not drawn (%s)" % card
        return None
    finally:
        try:
            ctx.close()
        except Exception:
            pass


# THE MAP WALK (Hidde, 2026-11-20: "welke vraag moet ik jou stellen dat je
# overal dezelfde kaart ervaring goed fixed ... binnen web niet [afwijken]").
# Every website map is one component (tree-map-js.ts, tree-pins-js.ts,
# map-card-js.ts), but that day a CSS line broke the city map's pins on Kyoto
# while every source check stayed green. So the same steps run on every kind of
# map, at a desktop and a laptop width, and any map that answers differently
# stops the deploy:
#   - every pin is a MapLibre marker standing absolute (the Kyoto fault);
#   - the map's buttons are the same: zoom, one find-me (not on a map inside a
#     page), no full screen;
#   - pointing at a pin lights it, and no other pin moves;
#   - pointing at a row in the list lights its pin, and no pin moves;
#   - a click on a pin opens the tree card beside it, never over the pin, and
#     its photograph loads;
#   - a full map keeps its place in the address (#map=).
# (path, label, inside a page: no find-me, no scroll zoom, no address)
MAP_WALK = [
    ("/kyoto", "city map", False),
    ("/explore#map=12/35.01/135.76", "explore map", False),
    ("/japan", "country map", False),
    # A full map since 542da792a (Hidde, 2026-11-28: "Ja, staatpagina's"): the
    # country page's skeleton, so it is walked as the country map is.
    ("/united-states/california", "state map", False),
]
WALK_WIDTHS = [(1440, 900, "desktop"), (1024, 768, "laptop")]

WALK_JS = r"""
() => {
  const box = document.querySelector('.maplibregl-map');
  const marks = Array.from(document.querySelectorAll('.maplibregl-marker.pin-tree'));
  marks.forEach((m, i) => { if (!m.dataset.walk) m.dataset.walk = 'w' + i + '_' + Math.random().toString(36).slice(2, 6); });
  const r = box ? box.getBoundingClientRect() : null;
  const pins = marks.map(m => {
    const b = m.getBoundingClientRect();
    return {k: m.dataset.walk, x: b.left + b.width / 2, y: b.top + b.height / 2,
            w: b.width, h: b.height, pos: getComputedStyle(m).position,
            // A pin under a filter chip cannot be tapped by anybody; the walk
            // tapped the chip instead (California, 2026-12-24).
            free: m.contains(document.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2)),
            active: m.classList.contains('active'), name: m.getAttribute('aria-label') || '',
            id: m.getAttribute('data-pin-of') || ''};
  });
  return {
    map: r ? {l: r.left, t: r.top, r: r.right, b: r.bottom} : null,
    pins: pins,
    zoom: document.querySelectorAll('.maplibregl-ctrl-zoom-in').length,
    geo: document.querySelectorAll('.maplibregl-ctrl-geolocate').length,
    full: document.querySelectorAll('.maplibregl-ctrl-fullscreen').length,
    hash: location.hash,
  };
}
"""


def _inside(p, m, pad=60):
    return m["l"] + pad < p["x"] < m["r"] - pad and m["t"] + pad < p["y"] < m["b"] - pad


def _moved(before, after, skip=()):
    """Pins present both times that moved more than 2 px."""
    now = {p["k"]: p for p in after["pins"]}
    out = []
    for p in before["pins"]:
        q = now.get(p["k"])
        if q and p["k"] not in skip and (abs(q["x"] - p["x"]) > 2 or abs(q["y"] - p["y"]) > 2):
            out.append(p["name"] or p["k"])
    return out


def walk(browser, base, path, embedded, size):
    """The map walk on one map at one width: a list of what went wrong."""
    w, h, _ = size
    ctx = browser.new_context(viewport={"width": w, "height": h})
    page = ctx.new_page()
    bad = []
    try:
        page.goto(base + path, wait_until="domcontentloaded", timeout=LOAD_MS)
        if not page.evaluate("() => { try { return !!document.createElement('canvas').getContext('webgl'); } catch (e) { return false; } }"):
            return None  # no WebGL on this machine: the walk cannot see a map
        try:
            page.wait_for_function(
                "() => document.querySelectorAll('.maplibregl-marker.pin-tree').length >= 3",
                timeout=25000)
        except Exception:
            return ["no pins appeared on the map within 25 seconds"]
        time.sleep(2.5)
        s0 = page.evaluate(WALK_JS)
        m = s0["map"]
        loose = [p["name"] or p["k"] for p in s0["pins"] if p["pos"] != "absolute"]
        if loose:
            bad.append("%d pin(s) are not position:absolute (%s), so they stack and jump" % (len(loose), loose[0]))
        if s0["zoom"] != 1:
            bad.append("%d zoom buttons, not 1" % s0["zoom"])
        want_geo = 0 if embedded else 1
        if s0["geo"] != want_geo:
            bad.append("%d find-me buttons, not %d" % (s0["geo"], want_geo))
        if s0["full"]:
            bad.append("a full-screen button, which no other map has")
        # The search field fills its pill (2026-11-22, Hidde: only the text
        # took a click, the cross sat halfway, because the form was a block).
        narrow = page.evaluate("""() => Array.from(document.querySelectorAll('form.at-search')).filter(f => {
            const i = f.querySelector('input'); const a = f.getBoundingClientRect(), b = i.getBoundingClientRect();
            return a.width > 0 && b.width < a.width - 110; }).map(f => f.className)""")
        if narrow:
            bad.append("the search field fills only part of its pill (%s), so most of it takes no click" % narrow[0])

        # Pointing at a pin.
        seen = [p for p in s0["pins"] if p["free"] and _inside(p, m)]
        if not seen:
            bad.append("no pin stands inside the map to point at")
            return bad
        target = seen[len(seen) // 2]
        page.mouse.move(target["x"], target["y"])
        time.sleep(0.8)
        s1 = page.evaluate(WALK_JS)
        lit = [p for p in s1["pins"] if p["k"] == target["k"]]
        if not lit or not lit[0]["active"]:
            bad.append("pointing at a pin does not light it (%s)" % target["name"])
        moved = _moved(s0, s1, skip=(target["k"],))
        if moved:
            bad.append("pointing at a pin moved %d other pin(s) (%s)" % (len(moved), moved[0]))
        page.mouse.move(m["l"] + 8, m["b"] - 8)
        time.sleep(0.8)

        # Pointing at a row in the list beside the map.
        rows = page.evaluate("""(m) => Array.from(document.querySelectorAll('[data-tree-id]'))
          .filter(e => { const b = e.getBoundingClientRect();
            return b.width > 40 && b.height > 20 && b.top >= 0 && b.bottom <= innerHeight
              && !(b.left >= m.l && b.right <= m.r && b.top >= m.t && b.bottom <= m.b)
              && !e.closest('.maplibregl-map'); })
          .slice(0, 1).map(e => { const b = e.getBoundingClientRect();
            return {x: b.left + b.width / 2, y: b.top + Math.min(b.height / 2, 30), id: e.getAttribute('data-tree-id')}; })""", m)
        if rows:
            s2 = page.evaluate(WALK_JS)
            page.mouse.move(rows[0]["x"], rows[0]["y"])
            time.sleep(0.8)
            s3 = page.evaluate(WALK_JS)
            moved = _moved(s2, s3)
            if moved:
                bad.append("pointing at a row in the list moved %d pin(s) (%s)" % (len(moved), moved[0]))
            act = [p for p in s3["pins"] if p["active"]]
            if len(act) > 1:
                bad.append("pointing at one row lit %d pins" % len(act))
            # By the tree's id, not its name: a country's pins carry no name and
            # MapLibre then calls them "Map marker" (2026-12-24).
            elif act and act[0]["id"] != rows[0]["id"]:
                bad.append("pointing at a row lit another tree's pin (%s, not %s)" % (act[0]["id"] or act[0]["name"], rows[0]["id"]))
            page.mouse.move(m["l"] + 8, m["b"] - 8)
            time.sleep(0.8)

        # A click on a pin opens the card beside it.
        s4 = page.evaluate(WALK_JS)
        live = [p for p in s4["pins"] if p["free"] and _inside(p, m)]
        if live:
            t = live[len(live) // 2]
            page.mouse.click(t["x"], t["y"])
            try:
                page.wait_for_selector(".map-pop", timeout=5000)
            except Exception:
                bad.append("a click on a pin opened no tree card (%s)" % t["name"])
            else:
                time.sleep(1.0)
                pop = page.evaluate("""(k) => {
                  const c = document.querySelector('.map-pop').getBoundingClientRect();
                  const pin = document.querySelector('[data-walk="' + k + '"]');
                  const p = pin ? pin.getBoundingClientRect() : null;
                  const img = document.querySelector('.map-pop .tree-card-photo img');
                  return {c: {l: c.left, t: c.top, r: c.right, b: c.bottom},
                          p: p ? {x: p.left + p.width / 2, y: p.top + p.height / 2} : null,
                          img: img ? {src: img.currentSrc || img.src} : null};
                }""", t["k"])
                if pop["p"]:
                    c, p = pop["c"], pop["p"]
                    if c["l"] < p["x"] < c["r"] and c["t"] < p["y"] < c["b"]:
                        bad.append("the tree card covers its own pin (%s)" % t["name"])
                if pop["img"]:
                    try:
                        page.wait_for_function(
                            "() => { const i = document.querySelector('.map-pop .tree-card-photo img'); return i && i.complete && i.naturalWidth > 0; }",
                            timeout=8000)
                    except Exception:
                        bad.append("the tree card's photograph did not load (%s)" % t["name"])
            page.keyboard.press("Escape")
            time.sleep(0.5)

        # A full map keeps its place in the address.
        if not embedded:
            page.mouse.move((m["l"] + m["r"]) / 2, (m["t"] + m["b"]) / 2 + 40)
            page.mouse.wheel(0, -300)
            time.sleep(2.0)
            if not page.evaluate("() => location.hash").startswith("#map="):
                bad.append("the map does not keep its place in the address (#map=)")
        return bad
    except Exception as e:
        return bad + ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        try:
            ctx.close()
        except Exception:
            pass


# THE TREE VIEW of the one map (map-page-script.ts mapPageScript({kind:
# "tree"}), Hidde, 2026-11-29: "zelfs voor de kleine kaart op de detail
# pagina ... het zijn andere views op hetzelfde script"): the small map in the
# photograph's corner (every width since 2026-12-17) is a plain dot; pressed it
# fills the photograph's place, draws the trees around it as every map does,
# carries no buttons of its own, and a tap on a neighbour opens it on its
# city's map.
# The page's own tree is the chosen pin among them, never a dot beside a
# neighbour's full pin (Hidde, 2026-12-17).
# This beech has six trees inside that small frame (the Wertheimpark wingnut
# before it lost its page in the Google cut, 2026-12-24).
TREE_VIEW_WALK = ("/copenhagen/weeping-beech-of-assistens", "/explore#tree=")


def walk_tree_view(browser, base):
    path, opens = TREE_VIEW_WALK
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    bad = []
    try:
        page.goto(base + path, wait_until="domcontentloaded", timeout=LOAD_MS)
        if not page.evaluate("() => { try { return !!document.createElement('canvas').getContext('webgl'); } catch (e) { return false; } }"):
            return None
        # Small: this tree's ordinary pin, the trees around it dots.
        page.wait_for_selector(".td-inset .maplibregl-marker.pin-tree", timeout=25000)
        small = page.evaluate("() => Array.from(document.querySelectorAll('.td-inset .maplibregl-marker.pin-tree')).map(m => m.classList.contains('active'))")
        if small != [False]:
            bad.append("the small map in the photograph's corner shows one ordinary pin, the rest dots; it has %d pin(s), %d chosen" % (len(small), sum(small)))
        page.click(".td-inset-hit")
        try:
            page.wait_for_function(
                "() => document.querySelectorAll('.td-inset .maplibregl-marker.pin-tree:not(.active)').length >= 2",
                timeout=25000)
        except Exception:
            return ["the small map drew no trees around this one within 25 seconds"]
        # A click off screen lands nowhere.
        page.evaluate("() => document.querySelector('.td-inset').scrollIntoView({block: 'center'})")
        time.sleep(1.5)
        s = page.evaluate("""() => {
          const box = document.querySelector('.td-inset').getBoundingClientRect();
          const own = document.querySelectorAll('.td-inset .maplibregl-marker.pin-tree.active').length;
          const pins = Array.from(document.querySelectorAll('.td-inset .maplibregl-marker.pin-tree:not(.active)')).map(m => {
            const b = m.getBoundingClientRect();
            const x = b.left + b.width / 2, y = b.top + b.height / 2;
            // Under the photograph's corner button a pin cannot be tapped by
            // anybody, and the walk tapped just that one (2026-12-17).
            return {x: x, y: y, pos: getComputedStyle(m).position, free: m.contains(document.elementFromPoint(x, y))};
          });
          return {box: {l: box.left, t: box.top, r: box.right, b: box.bottom}, pins: pins, own: own,
                  buttons: document.querySelectorAll('.td-inset .maplibregl-ctrl-zoom-in, .td-inset .maplibregl-ctrl-geolocate').length};
        }""")
        # The page's own tree is the chosen pin (2026-12-17, the Ashcombe chestnut).
        if s["own"] != 1:
            bad.append("the page's own tree is not the one chosen pin on its small map (%d)" % s["own"])
        if s["buttons"]:
            bad.append("the small map carries %d map button(s); it has none" % s["buttons"])
        if any(p["pos"] != "absolute" for p in s["pins"]):
            bad.append("a pin on the small map is not position:absolute")
        b = s["box"]
        inside = [p for p in s["pins"] if p["free"] and b["l"] + 12 < p["x"] < b["r"] - 12 and b["t"] + 12 < p["y"] < b["b"] - 12]
        if not inside:
            bad.append("no neighbour pin stands inside the small map to tap")
            return bad
        page.mouse.click(inside[0]["x"], inside[0]["y"])
        try:
            page.wait_for_url(lambda u: opens in u, timeout=10000)
        except Exception:
            bad.append("a tap on a neighbour did not open it on its city's map (%s)" % page.url[:120])
        return bad
    except Exception as e:
        return bad + ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        try:
            ctx.close()
        except Exception:
            pass


# A SECOND SEARCH AFTER A CITY PICKED ON THE MAP (Hidde, 2026-12-07: "i looked
# for australia but cant click it in search results", "it was after i search
# for other stuff"): the soft swap to the city removed the header field's
# listeners, so it showed no results. The walk picks London from the header
# search on /explore, then searches Australia there and picks it.
def walk_search_after_fly(browser, base):
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    try:
        page.goto(base + "/explore", wait_until="domcontentloaded", timeout=LOAD_MS)
        if not page.evaluate("() => { try { return !!document.createElement('canvas').getContext('webgl'); } catch (e) { return false; } }"):
            return None
        for word, row, lands in (("london", "London", "/london"), ("australia", "Australia", "/explore")):
            page.click("#bar-q")
            page.fill("#bar-q", "")
            page.type("#bar-q", word, delay=30)
            sel = "#bar-q ~ .ats-drop:not([hidden]) .ats-row b"
            try:
                page.wait_for_function(
                    "([s, r]) => Array.from(document.querySelectorAll(s)).some(b => b.textContent === r)",
                    arg=[sel, row], timeout=15000)
            except Exception:
                return ["the header search showed no %s row for '%s' (at %s)" % (row, word, page.url[:100])]
            page.locator(sel, has_text=row).first.click()
            try:
                page.wait_for_url(lambda u: lands in u, timeout=15000)
            except Exception:
                return ["picking %s did not reach %s (at %s)" % (row, lands, page.url[:100])]
            time.sleep(1.5)
        try:
            page.wait_for_function("() => /Australia/.test((document.getElementById('ex-h1') || {}).textContent || '')",
                                   timeout=15000)
        except Exception:
            return ["after London, Australia did not open on the map"]
        return []
    except Exception as e:
        return ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        try:
            ctx.close()
        except Exception:
            pass


# A CLICK ON THE SEARCH FIELD ALWAYS OPENS ITS LIST (Hidde, 2026-12-15: "als ik
# al in de map zit en iets wil zoeken de zoekbalk niet klikbaar"). Left and
# entered again within 150 ms, the field kept the caret and lost its list, and
# no further click brought it back. Then a town without trees picked on the map
# itself: the map moves, and the list must close and open again on a click.
def walk_search_click_again(browser, base, size):
    phone = size[0] < 800
    ctx = browser.new_context(viewport={"width": size[0], "height": size[1]}, is_mobile=phone, has_touch=phone)
    page = ctx.new_page()
    q = "#ex-q" if phone else "#bar-q"
    is_open = "(q) => { const d = document.querySelector(q + ' ~ .ats-drop'); return !!d && !d.hidden; }"
    press = page.tap if phone else page.click

    def opens():
        try:
            page.wait_for_function(is_open, arg=q, timeout=10000)
            return True
        except Exception:
            return False
    bad = []
    try:
        page.goto(base + "/explore", wait_until="domcontentloaded", timeout=LOAD_MS)
        if not page.evaluate("() => { try { return !!document.createElement('canvas').getContext('webgl'); } catch (e) { return false; } }"):
            return None
        page.wait_for_function("() => window.atMainMap && window.atMainMap.loaded()", timeout=LOAD_MS)
        press(q)
        if not opens():
            return ["the first click on the search field opened no list"]
        page.evaluate("(q) => { const i = document.querySelector(q); i.blur(); i.focus(); }", q)
        page.wait_for_timeout(400)
        if not page.evaluate(is_open, q):
            bad.append("the field left and entered again at once lost its list")
        page.evaluate("(q) => { document.querySelector(q + ' ~ .ats-drop').hidden = true; }", q)
        press(q)
        if not opens():
            bad.append("a click on the field while it has the caret opened no list")
        page.fill(q, "")
        page.type(q, "bernburg", delay=30)
        row = page.locator(q + " ~ .ats-drop:not([hidden]) .ats-row[href*='#@']").first
        row.wait_for(timeout=15000)
        (row.tap if phone else row.click)()
        page.wait_for_timeout(800)
        if page.evaluate(is_open, q):
            bad.append("a town without trees, picked on the map, left the list open over it")
        press(q)
        if not opens():
            bad.append("after that town a click on the field opened no list")
        return bad
    except Exception as e:
        return bad + ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        try:
            ctx.close()
        except Exception:
            pass


# A PIN'S CARD ON A TRANSLATED MAP OPENS A PAGE THAT EXISTS (2026-12-21): its
# link had no leading slash, so on /de/explore most trees opened
# /de/<city>/<tree>, a 404. #tree= opens the card without aiming at a pin.
def walk_translated_card(browser, base):
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    try:
        bad = []
        # Since the Google cut (2026-12-24) /de/explore forwards to /explore and
        # keeps the part after the #, so a link shared before still opens.
        for tree in ("lon_001", "cop_007"):
            page.goto("about:blank")
            page.goto(base + "/de/explore#tree=" + tree, wait_until="commit", timeout=LOAD_MS)
            page.wait_for_selector(".map-pop .tree-name a", timeout=30000)
            href = page.evaluate("() => document.querySelector('.map-pop .tree-name a').href")
            status = ctx.request.get(href).status
            if status != 200:
                bad.append("the card of %s on /de/explore opens %s, which answers %s" % (tree, href, status))
        return bad
    except Exception as e:
        return ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        try:
            ctx.close()
        except Exception:
            pass


# A COUNTRY PICKED IN THE SEARCH ELSEWHERE lands on /explore#country=<name>
# (Hidde, 2026-12-07): the map stood on the timezone guess, the panel saying
# "No trees mapped here yet", until the map had loaded (seconds on a phone).
# From the first moment the map exists it must be on the country.
def walk_country_arrival(browser, base):
    ctx = browser.new_context(viewport={"width": 375, "height": 812}, is_mobile=True, has_touch=True)
    page = ctx.new_page()
    try:
        page.goto(base + "/explore#country=Australia", wait_until="commit", timeout=LOAD_MS)
        bad = []
        t0 = time.time()
        while time.time() - t0 < 30:
            s = page.evaluate("""() => { const m = window.atMainMap; if (!m) return null;
              const c = m.getCenter();
              const empty = Array.from(document.querySelectorAll('.split *')).some(e =>
                e.children.length === 0 && /No trees mapped here yet/.test(e.textContent) && e.offsetParent);
              return {lat: c.lat, lng: c.lng, loaded: m.loaded(), empty: empty}; }""")
            if s:
                if not (105 < s["lng"] < 165 and s["lat"] < 0):
                    bad.append("the map stood at %.1f, %.1f before reaching Australia" % (s["lat"], s["lng"]))
                if s["empty"]:
                    bad.append("the panel said 'No trees mapped here yet' while Australia was searched")
                if s["loaded"]:
                    # The prose that used to sit under the list is gone for
                    # good (Hidde, 2026-12-15: "random text"; 2026-12-08 it
                    # was only hidden under a searched country).
                    if page.evaluate("() => !!document.querySelector('.explore-prose')"):
                        bad.append("the map's old text ('What is on this map', 'The tightest walks') is back under the list")
                if bad or s["loaded"]:
                    return bad
            time.sleep(0.2)
        return bad
    except Exception as e:
        return ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        try:
            ctx.close()
        except Exception:
            pass


# THE EMPTY CARD, ONLY WHERE THERE IS PLAINLY NOTHING (Hidde, 2026-12-29): a
# street with a tree of ours round the corner keeps "No trees mapped here yet"
# away and names the nearest tree; the middle of the ocean shows the card.
# Beyond the edge of the screen from the Totteridge Yew (PAGES), within 5 km.
NEAR_A_TREE = (-0.1802, 51.6323)


def walk_empty_card(browser, base):
    ctx = browser.new_context(viewport={"width": 375, "height": 812}, is_mobile=True, has_touch=True)
    page = ctx.new_page()
    bad = []
    try:
        page.goto(base + "/explore#map=11/52.37/4.9", wait_until="domcontentloaded", timeout=LOAD_MS)
        page.wait_for_function("() => window.atMainMap && document.querySelector('#ex-panel .tree-rows')", timeout=LOAD_MS)
        page.evaluate("() => atMainMap.jumpTo({center: [%s, %s], zoom: 17})" % NEAR_A_TREE)
        page.wait_for_timeout(500)
        if page.evaluate("() => !!document.querySelector('#ex-panel .exc-ask')"):
            bad.append("the empty card stands over a street with a tree of ours within 5 km")
        if not page.evaluate("() => !!document.querySelector('#ex-panel .exc-cityhead')"):
            bad.append("a street without a tree in view does not name the nearest one")
        page.evaluate("() => atMainMap.jumpTo({center: [-35, 35], zoom: 9})")
        page.wait_for_timeout(500)
        if not page.evaluate("() => !!document.querySelector('#ex-panel .exc-ask')"):
            bad.append("the middle of the Atlantic does not ask for a first tree")
        return bad
    except Exception as e:
        return bad + ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        try:
            ctx.close()
        except Exception:
            pass


# A LINK TO A TREE WITHOUT A PAGE, ON ITS CITY'S MAP (Hidde, 2026-12-28, "Ja,
# los dat op"): /krakow#tree=kra_002 showed Krakow and no tree, in every city,
# from the Google cut of 12-24 on. The app's share link and the notifications
# use that address. The tree comes from the feed, so it never goes stale.
def walk_tree_on_city_map(browser, base, size):
    ctx = browser.new_context(viewport={"width": size[0], "height": size[1]})
    page = ctx.new_page()
    try:
        rows = ctx.request.get(base + "/api/trees.json", timeout=LOAD_MS).json()["trees"]
        tree = next((t for t in rows if "#tree=" in t["url"] and not t["url"].startswith("/explore")), None)
        if not tree:
            return []  # no city with a page has a tree without one
        page.goto(base + tree["url"], wait_until="commit", timeout=LOAD_MS)
        try:
            page.wait_for_function("""n => { const c = document.querySelector('.map-pop');
              return c && c.offsetParent !== null && c.textContent.includes(n); }""", arg=tree["name"], timeout=25000)
        except Exception:
            return ["%s does not open the card of %s within 25 seconds" % (tree["url"], tree["name"])]
        # And the map stays on it: the city's own frame must not take it back.
        time.sleep(2)
        at = page.evaluate("() => { const c = window.atMainMap.getCenter(); return [c.lat, c.lng, window.atMainMap.getZoom()]; }")
        if abs(at[0] - tree["lat"]) > 0.02 or abs(at[1] - tree["lng"]) > 0.02 or at[2] < 13:
            return ["%s opens the card, but the map stands at %.3f, %.3f, zoom %.1f" % ((tree["url"],) + tuple(at))]
        return []
    except Exception as e:
        return ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        try:
            ctx.close()
        except Exception:
            pass


# A PHOTOGRAPH THAT FAILS IS ASKED FOR AGAIN (Hidde, 2026-12-29: the Feed on
# his phone full of question marks while every file was there). Every feed
# picture is refused the first time it is asked for; the ones on screen must
# still arrive, and a phone's grid must take the 400 px copies.
def walk_feed_photos(browser, base):
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3)
    page = ctx.new_page()
    refused, asked = set(), []
    def gate(route):
        u = route.request.url
        asked.append(u)
        if u in refused:
            return route.continue_()
        refused.add(u)
        return route.abort()
    try:
        page.route("**/object/public/feed/**", gate)
        page.goto(base + "/feed", wait_until="commit", timeout=LOAD_MS)
        page.wait_for_selector("#fd-list .shelf-ph img", state="attached", timeout=LOAD_MS)
        until = time.time() + 15
        while not refused and time.time() < until:
            page.wait_for_timeout(200)
        # `complete` alone is also true of an image that failed.
        see = """() => { const on = Array.from(document.querySelectorAll('#fd-list .shelf-ph img'))
          .filter(i => i.getBoundingClientRect().top < innerHeight);
          return on.length > 1 && on.every(i => i.naturalWidth > 0 && getComputedStyle(i).visibility === 'visible'); }"""
        if not refused:
            return ["/feed asked for no feed picture, so the second try was not tested"]
        try:
            page.wait_for_function(see, timeout=20000)
        except Exception:
            return ["/feed: a photograph that failed once never came back"]
        big = [u for u in asked if "/public/feed/s/" not in u]
        if big:
            return ["/feed on a phone fetches the 800 px file for a small tile: %s" % big[0].rsplit("/", 1)[-1]]
        return []
    except Exception as e:
        return ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        try:
            ctx.close()
        except Exception:
            pass


# THE MINE VIEW with trees on it (mapPageScript({kind: "mine"}), 2026-11-30):
# signed out, /account only shows an empty world. With SUPABASE_SERVICE_KEY the
# walk signs the test account in (test_session.py, ours, private, left out of
# every count), collects one tree and saves another for the length of the
# walk, and checks that your map draws the collected tree on Collected and the
# saved one on Want to visit (Hidde, 2026-11-20: "de kaart volgt de tab").
# Both rows are deleted again whatever happens.
# FAR FROM EVERYTHING ELSE IN THE ACCOUNT, on purpose (2026-12-15). The app's
# tests keep trees of their own on it (Amsterdam, Baarn, Copenhagen, Chapel
# Hill), and zoomed out, two trees close together share one pin, a saved one
# first. With the walk's tree in Amsterdam, one save an app test left behind at
# 18:25 UTC took its pin and stopped two deploys, while the map was right.
# So: Cape Town and Buenos Aires, where no test leaves anything, and both
# inside the first view (Melbourne is not).
MINE_WALK = {"collected": ("cpt_001", "Wedding Tree"), "saved": ("bai_001", "Gomero de la Recoleta")}


def _rest(method, path, key, token, body=None):
    import json
    import urllib.request
    from inbox import SUPA
    req = urllib.request.Request(SUPA + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None)
    req.add_header("apikey", key)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Content-Type", "application/json")
    req.add_header("Prefer", "resolution=merge-duplicates,return=minimal")
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status


def walk_mine(browser, base):
    key = os.environ.get("SUPABASE_SERVICE_KEY")
    if not key:
        return None
    sys.path.insert(0, str(ROOT / "scripts"))
    import json
    import test_session
    try:
        access, refresh, _uid, expires = test_session.sign_in(key)
    except SystemExit as e:
        return ["the test account could not sign in (%s)" % e]
    got, saved = MINE_WALK["collected"], MINE_WALK["saved"]
    bad = []
    ctx = None
    try:
        _rest("POST", "/rest/v1/visited?on_conflict=user_id,tree_id", key, access, [{"tree_id": got[0]}])
        _rest("POST", "/rest/v1/saves?on_conflict=user_id,tree_id", key, access, [{"tree_id": saved[0]}])
        ctx = browser.new_context(viewport={"width": 1280, "height": 800})
        stored = json.dumps({"access_token": access, "refresh_token": refresh,
                             "expires_at": int(time.time()) + expires})
        ctx.add_init_script("try { localStorage.setItem('ancienttrees_session', %s); } catch (e) {}" % json.dumps(stored))
        page = ctx.new_page()
        page.goto(base + "/account", wait_until="domcontentloaded", timeout=LOAD_MS)
        if not page.evaluate("() => { try { return !!document.createElement('canvas').getContext('webgl'); } catch (e) { return false; } }"):
            return None
        names = "() => Array.from(document.querySelectorAll('.maplibregl-marker.pin-tree')).map(m => m.getAttribute('aria-label') || '').join(' | ')"
        try:
            page.wait_for_function("(w) => Array.from(document.querySelectorAll('.maplibregl-marker.pin-tree')).some(m => (m.getAttribute('aria-label') || '').indexOf(w) !== -1)",
                                   arg=got[1], timeout=25000)
        except Exception:
            return ["your map did not draw the tree you collected on Collected (pins: %s)" % page.evaluate(names)[:160]]
        if saved[1] in page.evaluate(names):
            bad.append("your map draws a tree you only saved on Collected")
        page.click("#lane-saved")
        try:
            page.wait_for_function("(w) => Array.from(document.querySelectorAll('.maplibregl-marker.pin-tree')).some(m => (m.getAttribute('aria-label') || '').indexOf(w) !== -1)",
                                   arg=saved[1], timeout=10000)
        except Exception:
            bad.append("your map did not draw the tree you saved on Want to visit (pins: %s)" % page.evaluate(names)[:160])
        return bad
    except Exception as e:
        return bad + ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        if ctx:
            try:
                ctx.close()
            except Exception:
                pass
        for table, tid in (("visited", got[0]), ("saves", saved[0])):
            try:
                _rest("DELETE", "/rest/v1/%s?tree_id=eq.%s" % (table, tid), key, access)
            except Exception:
                pass


# ---------------------------------------------------------------------------
# THE WEB'S BUTTON WALK AND MAP MOVES (Hidde, 2026-12-08: "Controleer
# deze test ook of de kaart werkt. In- en uitzoomen of teksten kunnen worden
# ingetypt ... app en web dezelfde quality assurance"). The app has had
# ButtonWalk.swift since November; the website only knew whether a page
# crashed, so the map's Share sat dead for weeks. Three walks, signed out,
# nothing written anywhere: every button on the pages people land on must
# change something when tapped, and every map must zoom with its buttons and
# the wheel and move when dragged (our own sheets and bars sit over the map,
# so a CSS slip can block it). Typing into every field was dropped the same
# day (Hidde: "bouw ook alleen nuttige tests voor web"): the search field is
# typed into by walk_search_after_fly() and the sign-in field by
# signedin_walk.py, and no other field has ever broken.
# The routes they cover are listed with the app's and Android's in
# data/qa-routes.json.

BUTTON_PAGES = ["/", "/explore", "/london", "/london/totteridge-yew", "/united-kingdom",
                "/contribute", "/feed", "/account"]
BUTTON_WIDTHS = [(1280, 800, "desktop"), (390, 844, "phone")]
# Buttons that rightly change nothing a page can see, each with its reason.
# Keep this short: every line is a button nobody checks.
BUTTON_QUIET = {}

_MARK_BUTTONS = r"""
() => {
  const seen = new Set(), out = [];
  const all = Array.from(document.querySelectorAll('button, [role="button"]'));
  window.__pwShown = (b) => {
    if (b.disabled || b.closest('[hidden], [aria-hidden="true"], [inert], .maplibregl-ctrl, template, dialog:not([open])')) return false;
    // A closed <details> keeps its panel in the page (the phone's menu and
    // search slide); only its summary is a control then.
    const d = b.closest('details:not([open])');
    if (d && !b.closest('summary')) return false;
    // A tab already chosen (the Feed's grid lane) does nothing when chosen
    // again, by every platform's convention.
    if (b.getAttribute('aria-selected') === 'true' || b.getAttribute('aria-current') || (b.classList.contains('lane') && b.classList.contains('on'))) return false;
    const r = b.getBoundingClientRect(), cs = getComputedStyle(b);
    if (r.width < 4 || r.height < 4 || cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return false;
    if (r.right <= 0 || r.left >= innerWidth) return false;
    return !!(b.offsetParent || cs.position === 'fixed');
  };
  all.forEach((b, i) => {
    b.dataset.pwI = String(i);
    if (!window.__pwShown(b)) return;
    const act = b.dataset.act || b.dataset.f || b.dataset.kind || b.dataset.lane || '';
    const sig = b.id ? '#' + b.id : (b.tagName.toLowerCase() + '.' + Array.from(b.classList).sort().join('.') + (act ? '[' + act + ']' : ''));
    if (seen.has(sig)) return;
    seen.add(sig);
    out.push({ i: i, sig: sig, label: (b.getAttribute('aria-label') || b.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40) });
  });
  return out;
}
"""

_TAP_BUTTON = r"""
async (i) => {
  const b = document.querySelector('[data-pw-i="' + i + '"]');
  if (!b || !b.isConnected) return 'gone';
  // Judged again at the moment of the tap: an earlier tap may have closed
  // the sheet this button sits in (the sign-in X on /contribute).
  if (!window.__pwShown(b)) return 'gone';
  let n = 0;
  const mo = new MutationObserver((ms) => { n += ms.length; });
  mo.observe(document.documentElement, { subtree: true, childList: true, attributes: true, characterData: true });
  const href = location.href, focus = document.activeElement;
  const calls = window.__pwCalls || 0;
  b.click();
  await new Promise((r) => setTimeout(r, 500));
  mo.disconnect();
  const changed = n > 0 || location.href !== href || document.activeElement !== focus || (window.__pwCalls || 0) !== calls;
  return changed ? 'ok' : 'dead';
}
"""

# Stand-ins for what leaves the page, so a tap that only shares, opens a
# window or asks the network still counts, and nothing really goes out.
_STUBS = r"""
window.__pwCalls = 0;
try { Object.defineProperty(navigator, 'share', { configurable: true, value: () => { window.__pwCalls++; return Promise.resolve(); } }); } catch (e) {}
window.open = function () { window.__pwCalls++; return null; };
(function () { const f = window.fetch; window.fetch = function () { window.__pwCalls++; return f.apply(this, arguments); }; })();
"""


def _settle(page):
    page.keyboard.press("Escape")
    page.evaluate("() => document.querySelectorAll('dialog[open]').forEach((d) => { try { d.close(); } catch (e) {} })")


def walk_buttons(browser, base, path, size):
    """Every kind of button on one page, tapped once: a list of the dead."""
    w, h, label = size
    ctx = browser.new_context(viewport={"width": w, "height": h}, is_mobile=label == "phone",
                              has_touch=label == "phone")
    ctx.add_init_script(_STUBS)
    page = ctx.new_page()
    # A tap that sends the page elsewhere (Continue with Google sets
    # location.href to the sign-in host) is an answer even before the new
    # page commits; the deploy of 2026-12-08 14:41 was stopped because the
    # walk only looked at location.href. Count the request, and stop sign-ins
    # at our door so nothing leaves.
    navs = [0]
    page.on("request", lambda r: navs.__setitem__(0, navs[0] + 1)
            if r.is_navigation_request() and r.frame == page.main_frame else None)
    page.route("**/auth/v1/authorize*", lambda route: route.abort())
    dead = []
    try:
        page.goto(base + path, wait_until="domcontentloaded", timeout=LOAD_MS)
        page.wait_for_timeout(4000)
        todo = page.evaluate(_MARK_BUTTONS)
        for b in todo:
            if b["sig"] in BUTTON_QUIET:
                continue
            before = navs[0]
            try:
                got = page.evaluate(_TAP_BUTTON, b["i"])
            except Exception:
                # The tap left the page: that is an answer. Come back for the rest.
                got = "ok"
                try:
                    page.goto(base + path, wait_until="domcontentloaded", timeout=LOAD_MS)
                    page.wait_for_timeout(3000)
                    page.evaluate(_MARK_BUTTONS)
                except Exception:
                    break
            if got == "dead" and navs[0] != before:
                got = "ok"
            if got == "dead":
                dead.append("%s (%s)" % (b["label"] or b["sig"], b["sig"]))
            try:
                if page.url.split("#")[0] != (base + path).split("#")[0]:
                    page.goto(base + path, wait_until="domcontentloaded", timeout=LOAD_MS)
                    page.wait_for_timeout(3000)
                    page.evaluate(_MARK_BUTTONS)
                else:
                    _settle(page)
            except Exception:
                pass
        return dead, len(todo)
    except Exception as e:
        return ["the walk stopped: %s" % str(e).splitlines()[0][:160]], 0
    finally:
        try:
            ctx.close()
        except Exception:
            pass


MAP_MOVE_PAGES = ["/explore#map=6/52.2/5.3", "/london"]


def walk_map_moves(browser, base, path):
    """The map answers the hand: + zooms in, - zooms out, the wheel zooms, a
    drag moves it. None when the machine has no WebGL."""
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    state = "() => { const m = window.atMainMap; if (!m) return null; const c = m.getCenter(); return {z: m.getZoom(), lng: c.lng, lat: c.lat}; }"
    bad = []
    try:
        page.goto(base + path, wait_until="domcontentloaded", timeout=LOAD_MS)
        if not page.evaluate("() => { try { return !!document.createElement('canvas').getContext('webgl'); } catch (e) { return false; } }"):
            return None
        try:
            page.wait_for_function("() => window.atMainMap && window.atMainMap.loaded()", timeout=25000)
        except Exception:
            return ["the map never finished loading"]
        page.wait_for_timeout(1500)
        s0 = page.evaluate(state)
        if page.locator(".maplibregl-ctrl-zoom-in").count():
            page.click(".maplibregl-ctrl-zoom-in")
            page.wait_for_timeout(900)
            s1 = page.evaluate(state)
            if not s1["z"] > s0["z"] + 0.3:
                bad.append("the + button did not zoom in (%.2f to %.2f)" % (s0["z"], s1["z"]))
            page.click(".maplibregl-ctrl-zoom-out")
            page.wait_for_timeout(900)
            s2 = page.evaluate(state)
            if not s2["z"] < s1["z"] - 0.3:
                bad.append("the - button did not zoom out (%.2f to %.2f)" % (s1["z"], s2["z"]))
        else:
            bad.append("the map has no zoom buttons")
        box = page.locator("#map").bounding_box() or page.locator(".maplibregl-map").first.bounding_box()
        cx, cy = box["x"] + box["width"] * 0.6, box["y"] + box["height"] * 0.5
        s3 = page.evaluate(state)
        page.mouse.move(cx, cy)
        page.mouse.wheel(0, -600)
        page.wait_for_timeout(1200)
        s4 = page.evaluate(state)
        if not s4["z"] > s3["z"] + 0.1:
            bad.append("the mouse wheel did not zoom (%.2f to %.2f)" % (s3["z"], s4["z"]))
        page.mouse.move(cx, cy)
        page.mouse.down()
        for k in range(1, 11):
            page.mouse.move(cx - 18 * k, cy - 8 * k)
            page.wait_for_timeout(20)
        page.mouse.up()
        page.wait_for_timeout(900)
        s5 = page.evaluate(state)
        if abs(s5["lng"] - s4["lng"]) < 1e-6 and abs(s5["lat"] - s4["lat"]) < 1e-6:
            bad.append("dragging did not move the map")
        return bad
    except Exception as e:
        return bad + ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        try:
            ctx.close()
        except Exception:
            pass


def _pretend_account(ctx, calls):
    """A made-up session and a made-up Supabase: nothing leaves the machine."""
    import json

    def answer(route):
        url = route.request.url
        calls.append(url)
        body = []
        if "/auth/v1/token" in url:
            n = sum("/auth/v1/token" in c for c in calls)
            body = {"access_token": "new%d" % n, "refresh_token": "r%d" % n, "expires_in": 3600}
        elif "/auth/v1/user" in url:
            body = {"id": "00000000-0000-0000-0000-000000000000", "email": "walk@example.org"}
        route.fulfill(status=200, content_type="application/json", body=json.dumps(body),
                      headers={"access-control-allow-origin": "*", "access-control-allow-headers": "*",
                               "access-control-allow-methods": "*"})
    ctx.route("**/auth/v1/**", answer)
    ctx.route("**/rest/v1/**", answer)
    # Planted once: a sign-out has to be able to take it away.
    ctx.add_init_script("""try { if (!sessionStorage.getItem('pw-planted') && !localStorage.getItem('ancienttrees_session')) {
        localStorage.setItem('ancienttrees_session', JSON.stringify({access_token: 'old', refresh_token: 'r0',
          expires_at: Math.floor(Date.now() / 1000) + 3600})); }
        sessionStorage.setItem('pw-planted', '1'); } catch (e) {}""")


def walk_stays_signed_in(browser, base):
    """Nobody signed in is asked to sign in again (Hidde, 2026-12-20: "ik moet
    voor me gevoel vaak inloggen"). The access token lasts an hour and was
    renewed on load only, so a tab open for longer asked at the next tap; and
    signing out on one device ended the session on every other."""
    tree, bad = "/london/totteridge-yew", []
    token = "() => (JSON.parse(localStorage.getItem('ancienttrees_session') || '{}')).access_token || ''"
    asked = "() => { const d = document.getElementById('signin-dialog'); return !!(d && d.open); }"

    def renewals(calls):
        return sum("/auth/v1/token" in c for c in calls)
    ctxs = []

    def context():
        ctx, calls = browser.new_context(viewport={"width": 1280, "height": 800}), []
        ctxs.append(ctx)
        _pretend_account(ctx, calls)
        return ctx, calls

    def opened(ctx, path, clock=False):
        page = ctx.new_page()
        if clock:
            page.clock.install()
        page.goto(base + path, wait_until="domcontentloaded", timeout=LOAD_MS)
        page.wait_for_function("() => window.atCollection && window.atRenew", timeout=10000)
        page.wait_for_timeout(1500)
        return page
    try:
        # An hour passes with the page open and nobody touching it.
        ctx, calls = context()
        page = opened(ctx, tree, clock=True)
        page.clock.fast_forward(61 * 60 * 1000)
        page.wait_for_timeout(1500)
        if page.evaluate(token) != "new1":
            bad.append("a tab open for an hour did not renew its session")
        # The tap comes before the minute's check: a laptop just opened.
        ctx, calls = context()
        page = opened(ctx, tree)
        page.evaluate("""() => { const k = 'ancienttrees_session', s = JSON.parse(localStorage.getItem(k));
            s.expires_at = 1; localStorage.setItem(k, JSON.stringify(s));
            Array.from(document.querySelectorAll('.save-btn')).find((b) => b.offsetParent).click(); }""")
        page.wait_for_timeout(2000)
        if page.evaluate(asked):
            bad.append("a save in a tab open for over an hour asked a signed-in person to sign in")
        if not any("/rest/v1/saves" in c for c in calls):
            bad.append("a save in a tab open for over an hour never reached the account")
        # Two tabs wake together: the refresh token works once.
        ctx, calls = context()
        one, two = opened(ctx, tree), opened(ctx, tree)
        # The second tab reads the store 150 ms late, as a busy machine's does:
        # by luck alone this failed once in many runs (2026-12-24).
        two.evaluate("""() => { const k = 'ancienttrees_session', g = Storage.prototype.getItem, seen = [];
            setInterval(() => { seen.push([Date.now(), g.call(localStorage, k)]); if (seen.length > 200) seen.shift(); }, 5);
            Storage.prototype.getItem = function(x) {
              if (x !== k || this !== localStorage) return g.call(this, x);
              const old = seen.filter((e) => e[0] <= Date.now() - 150);
              return old.length ? old[old.length - 1][1] : g.call(this, x); }; }""")
        one.evaluate("""() => { const k = 'ancienttrees_session', s = JSON.parse(localStorage.getItem(k));
            s.expires_at = 1; localStorage.setItem(k, JSON.stringify(s)); }""")
        one.wait_for_timeout(400)
        for p in (one, two):
            p.evaluate("() => { window.atRenew(); }")
        one.wait_for_timeout(2000)
        if renewals(calls) != 1:
            bad.append("two open tabs spent the same refresh token %d times, which ends the session" % renewals(calls))
        # Signing out is for this browser only.
        ctx, calls = context()
        page = opened(ctx, "/account/settings")
        page.evaluate("() => { document.getElementById('signout').click(); document.getElementById('out-yes').click(); }")
        page.wait_for_timeout(1000)
        outs = [c for c in calls if "/auth/v1/logout" in c]
        if not outs or not all("scope=local" in c for c in outs):
            bad.append("signing out here signs the account out on every device (%s)" % (outs or "no logout sent"))
        if page.evaluate(token):
            bad.append("signing out left the session in the browser")
        return bad
    except Exception as e:
        return bad + ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        for ctx in ctxs:
            try:
                ctx.close()
            except Exception:
                pass


def walk_delete_account(browser, base):
    """What Settings says after Delete account is what the server knows (a
    reader, 2026-12-28, was told it failed over an account that was gone)."""
    import json
    cors = {"access-control-allow-origin": "*", "access-control-allow-headers": "*", "access-control-allow-methods": "*"}
    user = {"id": "00000000-0000-0000-0000-000000000000", "email": "walk@example.org"}
    gone = {"code": 403, "error_code": "user_not_found"}
    bad = []
    for what, delete, after, want, signed_in in (
            ("the delete's answer got lost", None, (403, gone), "Your account is deleted", False),
            ("the server refused and still has it", 500, (200, user), "Deletion failed", True),
            ("no answer at all", None, None, "No clear answer", True)):
        ctx = browser.new_context(viewport={"width": 375, "height": 740})
        try:
            _pretend_account(ctx, [])
            tried = []

            def reply(route, status, body):
                route.fulfill(status=status, content_type="application/json", headers=cors, body=json.dumps(body))

            def on_delete(route):
                if route.request.method == "OPTIONS":
                    return reply(route, 200, {})
                tried.append(1)
                return route.abort() if delete is None else reply(route, delete, {})

            def on_user(route):
                if not tried or route.request.method == "OPTIONS":
                    return reply(route, 200, user)
                return route.abort() if after is None else reply(route, *after)
            ctx.route("**/rest/v1/rpc/delete_user", on_delete)
            ctx.route("**/auth/v1/user", on_user)
            ctx.route("**/storage/v1/**", lambda route: reply(route, 200, {}))
            page = ctx.new_page()
            page.goto(base + "/account/settings", wait_until="domcontentloaded", timeout=LOAD_MS)
            page.wait_for_function("() => window.atCollection && window.atRenew", timeout=10000)
            page.wait_for_timeout(1000)
            page.locator("#del-open").click()
            page.locator("#del-confirm").fill("DELETE")
            page.locator("#del-acct").click()
            try:
                page.get_by_text(want).first.wait_for(state="visible", timeout=6000)
            except Exception:
                bad.append("%s: the page did not say '%s'" % (what, want))
            kept = page.evaluate("() => !!localStorage.getItem('ancienttrees_session')")
            if kept != signed_in:
                bad.append("%s: %s" % (what, "still signed in" if kept else "signed out"))
        except Exception as e:
            bad.append("%s: the walk stopped: %s" % (what, str(e).splitlines()[0][:160]))
        finally:
            ctx.close()
    return bad


def walk_app_mail_link(browser, base):
    """The link in the app's sign-in mail goes back to the app (2026-12-27).
    The page used to spend it at once and signed people in on the website,
    while the app they came from stayed at its sign-in screen with the mail's
    code used up too. And the iPhone's Google button starts at our own page."""
    import json
    bad = []
    ios = "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
    droid = "Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Mobile Safari/537.36"
    cors = {"access-control-allow-origin": "*", "access-control-allow-headers": "*", "access-control-allow-methods": "*"}

    def opened(kw, status=200):
        ctx, spent = browser.new_context(**kw), []

        def answer(route):
            if route.request.method == "POST" and "/verify" in route.request.url:
                spent.append(route.request.post_data)
            route.fulfill(status=status, content_type="application/json", headers=cors,
                          body=json.dumps({"access_token": "A", "refresh_token": "R", "expires_in": 3600}))
        ctx.route("**/auth/v1/**", answer)
        page = ctx.new_page()
        page.goto(base + "/auth?token_hash=H&type=signup", wait_until="domcontentloaded", timeout=LOAD_MS)
        page.wait_for_timeout(1000)
        return ctx, page, spent
    try:
        for who, ua in (("iPhone", ios), ("Android", droid)):
            ctx, page, spent = opened({"viewport": {"width": 375, "height": 812}, "user_agent": ua})
            if spent:
                bad.append("%s: opening the mail's link spent it before anybody chose" % who)
            page.click("#auth-open")
            page.wait_for_timeout(800)
            if not (page.get_attribute("#auth-open", "href") or "").startswith(
                    "ancienttrees://auth-callback#access_token=A&refresh_token=R"):
                bad.append("%s: the button does not hand the sign-in to the app" % who)
            if len(spent) != 1:
                bad.append("%s: the link was spent %d times" % (who, len(spent)))
            if page.evaluate("() => localStorage.getItem('ancienttrees_session')") or page.is_visible("#auth-web"):
                bad.append("%s: the website kept the sign-in it gave to the app" % who)
            ctx.close()
        ctx, page, spent = opened({"viewport": {"width": 1280, "height": 800}})
        if spent or page.is_visible("#auth-open") or not page.is_visible("#auth-app-desk"):
            bad.append("computer: the page should point at the code, spend nothing and offer no app")
        page.click("#auth-web")
        page.wait_for_timeout(2000)
        if "access_token" not in (page.evaluate("() => localStorage.getItem('ancienttrees_session')") or ""):
            bad.append("computer: choosing the website did not sign in there")
        ctx.close()
        ctx, page, spent = opened({"viewport": {"width": 375, "height": 812}, "user_agent": ios}, status=403)
        page.click("#auth-open")
        page.wait_for_timeout(800)
        if not page.is_visible("#auth-no"):
            bad.append("a used link says nothing")
        ctx.close()
        ctx, went = browser.new_context(), []
        ctx.route("**/auth/v1/authorize**", lambda r: (went.append(r.request.url), r.fulfill(status=200, body="google")))
        page = ctx.new_page()
        page.goto(base + "/auth/google", wait_until="domcontentloaded", timeout=LOAD_MS)
        page.wait_for_timeout(1000)
        if not any("provider=google" in u and "prompt=select_account" in u
                   and "redirect_to=ancienttrees%3A%2F%2Fauth-callback" in u for u in went):
            bad.append("/auth/google does not go on to Google (%s)" % went)
        ctx.close()
        return bad
    except Exception as e:
        return bad + ["the walk stopped: %s" % str(e).splitlines()[0][:160]]


def walk_open_in_app(browser, base):
    """On an iPhone the sheet's "Open in the app" goes to the tree that was
    tapped, else to the page's own tree or city, else nowhere in particular
    (Hidde, 2026-12-21: from the home page it always opened General Sherman,
    the first card on it)."""
    bad = []
    ctx = browser.new_context(
        viewport={"width": 390, "height": 844},
        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 "
                   "(KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1")
    href = """() => { const d = document.getElementById('signin-dialog'), a = document.getElementById('signin-openapp');
        return d && d.open && a && !a.hidden ? a.href.split('.app/open')[1] : 'no sheet'; }"""
    save = """() => { const ids = new Set(), b = Array.from(document.querySelectorAll('.save-btn[data-tree]'))
        .filter((x) => !ids.has(x.dataset.tree) && ids.add(x.dataset.tree))[1];
        if (!b) return ''; b.click(); return b.dataset.tree; }"""
    try:
        for path, own in (("/", ""), ("/species", ""), ("/london", "?city=london"), ("/london/totteridge-yew", "tree")):
            page = ctx.new_page()
            page.goto(base + path, wait_until="domcontentloaded", timeout=LOAD_MS)
            page.wait_for_function("() => window.atCollection && window.atOpenSignIn", timeout=10000)
            if own == "tree":
                own = "?tree=" + page.evaluate("() => document.querySelector('[data-et-tree]').dataset.tree")
            page.evaluate("() => window.atOpenSignIn()")
            got = page.evaluate(href)
            if got != own:
                bad.append("%s: signing in offers the app at '%s', not '%s'" % (path, got, own))
            if path in ("/", "/london"):
                page.evaluate("() => document.getElementById('signin-dialog').close()")
                page.wait_for_timeout(300)
                tree = page.evaluate(save)
                page.wait_for_timeout(1000)
                got = page.evaluate(href)
                if not tree or got != "?tree=" + tree:
                    bad.append("%s: saving %s offers the app at '%s'" % (path, tree or "(no second card)", got))
            page.close()
        return bad
    except Exception as e:
        return bad + ["the walk stopped: %s" % str(e).splitlines()[0][:160]]
    finally:
        ctx.close()


# SEVERAL CHROMES AT ONCE (Hidde, 2027-01-01, "Bouw ze alle drie"). One Chrome
# did every check in turn and most of it is waiting for a page to settle:
# eight minutes of each deploy while a reader's tree waited to go live. With
# --at-once N, N copies of this script walk the same list and each check is
# done by whichever asks for it first (a file made with O_EXCL says it is
# taken), so nothing is checked twice and a new check needs no list to be
# added to. A check that is not behind turn() simply runs in every copy.
# scripts/test_pagecheck_split.py proves that none is dropped.
CLAIMS = None
# One Chrome did it all in under eight minutes, so a share that takes twelve is
# stuck: it then prints the line it is stuck on and the check is red.
STUCK_S = 12 * 60


def turn(*what):
    """True when this check is ours to do; always, when there is one Chrome."""
    if CLAIMS is None:
        return True
    name = re.sub(r"[^A-Za-z0-9]+", "_", " ".join(what)) + "-" + hashlib.sha1(
        "\0".join(what).encode()).hexdigest()[:8]
    try:
        os.close(os.open(os.path.join(CLAIMS, name), os.O_CREAT | os.O_EXCL))
        return True
    except FileExistsError:
        return False


def run_hand_walks(browser, base, failures):
    """The two walks above, each failure once more before it counts."""
    for path in BUTTON_PAGES:
        for size in BUTTON_WIDTHS:
            if not turn("buttons", path, size[2]):
                continue
            dead, n = walk_buttons(browser, base, path, size)
            if dead:
                again, n = walk_buttons(browser, base, path, size)
                dead = [d for d in dead if d in again]
            for d in dead:
                failures.append((path, "every button", size[2], "a button does nothing when tapped: " + d))
                print("  FAIL  buttons %-30s %-7s %s" % (path, size[2], d))
            if not dead:
                print("  ok    buttons %-30s %-7s %d kinds tapped" % (path, size[2], n))
    for path in MAP_MOVE_PAGES:
        if not turn("map moves", path):
            continue
        what = walk_map_moves(browser, base, path)
        if what is None:
            print("  skip  map moves %s: no WebGL on this machine" % path)
            continue
        if what:
            what = walk_map_moves(browser, base, path) or []
        for one in what:
            failures.append((path, "map zoom and drag", "desktop", one))
            print("  FAIL  map moves %-30s %s" % (path, one))
        if not what:
            print("  ok    map moves %s: +, -, wheel, drag" % path)
    if turn("walk_stays_signed_in"):
        what = walk_stays_signed_in(browser, base)
        if what:
            what = walk_stays_signed_in(browser, base)
        for one in what:
            failures.append(("/london/totteridge-yew", "stays signed in", "desktop", one))
            print("  FAIL  stays signed in: %s" % one)
        if not what:
            print("  ok    stays signed in: an open tab, two tabs, sign out here only")
    if turn("walk_delete_account"):
        what = walk_delete_account(browser, base)
        if what:
            what = walk_delete_account(browser, base)
        for one in what:
            failures.append(("/account/settings", "delete account", "phone", one))
            print("  FAIL  delete account: %s" % one)
        if not what:
            print("  ok    delete account: gone, still there and no answer each say so")
    if turn("walk_open_in_app"):
        what = walk_open_in_app(browser, base)
        if what:
            what = walk_open_in_app(browser, base)
        for one in what:
            failures.append(("/", "open in the app", "phone", one))
            print("  FAIL  open in the app: %s" % one)
        if not what:
            print("  ok    open in the app: the tapped tree, else the page's own")
    if turn("walk_app_mail_link"):
        what = walk_app_mail_link(browser, base)
        if what:
            what = walk_app_mail_link(browser, base)
        for one in what:
            failures.append(("/auth", "the app's mail link", "phone", one))
            print("  FAIL  the app's mail link: %s" % one)
        if not what:
            print("  ok    the app's mail link goes back to the app, and /auth/google on to Google")
    return browser


def run_walk(browser, pw, base, failures):
    if turn("walk_mine"):
        what = walk_mine(browser, base)
        if what:
            # The app's tests sign in to this same account, each with a fresh
            # password, so two at once can undo each other's sign-in. Once more
            # from a new one; a real fault fails twice.
            print("  again your map /account, after: %s" % what[0])
            time.sleep(30)
            what = walk_mine(browser, base)
        if what is None:
            print("  skip  your map walk: no SUPABASE_SERVICE_KEY or no WebGL")
        elif what:
            for one in what:
                failures.append(("/account", "your own map", "desktop", one))
                print("  FAIL  your map /account %s" % one)
        else:
            print("  ok    your map /account, Collected and Want to visit")
    if turn("walk_tree_view"):
        what = walk_tree_view(browser, base)
        if what is None:
            print("  skip  tree view walk: no WebGL on this machine")
        elif what:
            again = walk_tree_view(browser, base)
            for one in again or []:
                failures.append((TREE_VIEW_WALK[0], "tree page's small map", "desktop", one))
                print("  FAIL  tree view %-30s %s" % (TREE_VIEW_WALK[0], one))
            if not again:
                print("  ok    tree view %s" % TREE_VIEW_WALK[0])
        else:
            print("  ok    tree view %s" % TREE_VIEW_WALK[0])
    if turn("walk_search_after_fly"):
        what = walk_search_after_fly(browser, base)
        if what is None:
            print("  skip  search after a city: no WebGL on this machine")
        elif what:
            for one in what:
                failures.append(("/explore", "header search after a city", "desktop", one))
                print("  FAIL  search after a city %s" % one)
        else:
            print("  ok    search after a city, London then Australia")
    for size in ((1280, 800), (375, 812)):
        name = "phone" if size[0] < 800 else "desktop"
        if not turn("search click", name):
            continue
        what = walk_search_click_again(browser, base, size)
        if what is None:
            print("  skip  a click opens the search: no WebGL on this machine")
        elif what:
            for one in what:
                failures.append(("/explore", "a click opens the search", name, one))
                print("  FAIL  a click opens the search, %s: %s" % (name, one))
        else:
            print("  ok    a click opens the search, %s" % name)
    if turn("walk_translated_card"):
        what = walk_translated_card(browser, base)
        for one in what:
            failures.append(("/de/explore", "a pin's card on a translated map", "desktop", one))
            print("  FAIL  a pin's card on a translated map: %s" % one)
        if not what:
            print("  ok    a pin's card on a translated map opens a page that exists")
    if turn("walk_country_arrival"):
        what = walk_country_arrival(browser, base)
        if what:
            for one in what:
                failures.append(("/explore#country=Australia", "a searched country", "phone", one))
                print("  FAIL  country arrival %s" % one)
        else:
            print("  ok    country arrival, on Australia from the start")
    if turn("walk_feed_photos"):
        what = walk_feed_photos(browser, base)
        if what:
            for one in what:
                failures.append(("/feed", "a photograph that fails once", "phone", one))
                print("  FAIL  the Feed's photographs: %s" % one)
        else:
            print("  ok    the Feed's photographs, one that fails comes back")
    if turn("walk_empty_card"):
        what = walk_empty_card(browser, base)
        if what:
            for one in what:
                failures.append(("/explore", "the empty card", "phone", one))
                print("  FAIL  the empty card: %s" % one)
        else:
            print("  ok    the empty card, only over a place with plainly nothing")
    for size in ((1280, 800), (375, 812)):
        name = "phone" if size[0] < 800 else "desktop"
        if not turn("tree on its city's map", name):
            continue
        what = walk_tree_on_city_map(browser, base, size)
        if what:
            what = walk_tree_on_city_map(browser, base, size)
        for one in what:
            failures.append(("/<city>#tree=", "a tree without a page on its city's map", name, one))
            print("  FAIL  a tree on its city's map, %s: %s" % (name, one))
        if not what:
            print("  ok    a tree without a page opens on its city's map, %s" % name)
    for path, label, embedded in MAP_WALK:
        for size in WALK_WIDTHS:
            if not turn("map walk", path, size[2]):
                continue
            what = walk(browser, base, path, embedded, size)
            if what is None:
                print("  skip  map walk %-30s %-7s no WebGL on this machine" % (path, size[2]))
                continue
            if what:
                if not browser.is_connected():
                    browser = launch(pw)
                again = walk(browser, base, path, embedded, size)
                if again:
                    for one in again:
                        failures.append((path, label + ", map walk", size[2], one))
                        print("  FAIL  map walk %-30s %-7s %s" % (path, size[2], one))
                    continue
            print("  ok    map walk %-30s %s" % (path, size[2]))
    # About two and a half minutes (measured 2026-12-08 on the live site).
    browser = run_hand_walks(browser, base, failures)
    return browser


def run_pages(browser, pw, base, failures):
    for path, label in PAGES:
        for size in WIDTHS:
            if not turn("page", path, size[2]):
                continue
            what = check(browser, base, path, size)
            if what:
                # A crashed renderer can take the browser down with it.
                if not browser.is_connected():
                    browser = launch(pw)
                again = check(browser, base, path, size)
                if again:
                    failures.append((path, label, size[2], again))
                    print("  FAIL  %-34s %-7s %s" % (path, size[2], again))
                    if not browser.is_connected():
                        browser = launch(pw)
                    continue
            print("  ok    %-34s %s" % (path, size[2]))
    return browser


def run(base, only_walk=False):
    from playwright.sync_api import sync_playwright
    failures = []
    with sync_playwright() as pw:
        try:
            browser = launch(pw)
        except Exception as e:
            print("pagecheck: no browser could start (%s)" % str(e).splitlines()[0][:160])
            return 2
        if not only_walk:
            browser = run_pages(browser, pw, base, failures)
        browser = run_walk(browser, pw, base, failures)
        if CLAIMS:
            # The verdict is in. Chrome can take eight minutes to close after
            # this many pages (2027-01-01, three of three on the Mac), so a
            # share ends its own Chrome instead.
            code = verdict(base, failures)
            sys.stdout.flush()
            end_own_chrome()
            os._exit(code)
        browser.close()
    return verdict(base, failures)


def end_own_chrome():
    """Kill every process this one started, and what those started. Chrome
    runs in a process group of its own, so the parent ids are the way."""
    kids = {}
    for line in subprocess.run(["ps", "-Ao", "pid=,ppid="], capture_output=True, text=True).stdout.splitlines():
        pid, parent = map(int, line.split())
        kids.setdefault(parent, []).append(pid)
    todo = list(kids.get(os.getpid(), []))
    while todo:
        pid = todo.pop()
        todo += kids.get(pid, [])
        try:
            os.kill(pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass


def verdict(base, failures):
    if failures:
        print("\npagecheck: %d failure(s) on %s:" % (len(failures), base))
        for path, label, width, what in failures:
            print("  %s (%s, %s): %s" % (path, label, width, what))
        return 1
    if CLAIMS:  # a share of the list; run_at_once() says how the whole went
        return 0
    print("\npagecheck: all %d pages ran at both widths, and every map walked the same, on %s"
          % (len(PAGES), base))
    return 0


def run_at_once(base, only_walk, n):
    """n copies of this script, each with its own Chrome, sharing one list.
    Red when any of them is red or dies."""
    with tempfile.TemporaryDirectory(prefix="pagecheck-") as claims:
        cmd = [sys.executable, "-u", os.path.abspath(__file__), "--base", base, "--claims", claims]
        if only_walk:
            cmd.append("--walk")
        began = time.time()
        logs = [tempfile.TemporaryFile("w+", encoding="utf-8") for _ in range(n)]
        copies = [subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT) for f in logs]
        codes = [c.wait() for c in copies]
        for i, f in enumerate(logs, 1):
            f.seek(0)
            print("Chrome %d of %d, exit %d\n%s" % (i, n, codes[i - 1], f.read()))
        done = len(os.listdir(claims))
    print("pagecheck: %d checks in %d Chromes at once, %.0f s, %s"
          % (done, n, time.time() - began, "all ran" if not any(codes) else "NOT all good, see above"))
    return 1 if any(codes) or not done else 0


def main():
    global CLAIMS
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--live", action="store_true", help="check %s" % LIVE)
    ap.add_argument("--base", help="check this origin instead of site/dist")
    ap.add_argument("--dist", default=str(DIST), help="the built site to serve")
    ap.add_argument("--walk", action="store_true", help="only the map walk")
    ap.add_argument("--at-once", type=int, default=1, metavar="N",
                    help="share the checks between N Chromes (deploy.yml)")
    ap.add_argument("--claims", help=argparse.SUPPRESS)
    a = ap.parse_args()
    CLAIMS = a.claims
    if CLAIMS:
        faulthandler.dump_traceback_later(STUCK_S, exit=True)

    def go(base):
        return run_at_once(base, a.walk, a.at_once) if a.at_once > 1 else run(base, a.walk)
    if a.live or a.base:
        return go((a.base or LIVE).rstrip("/"))
    dist = Path(a.dist)
    if not (dist / "index.html").exists():
        print("pagecheck: no built site at %s (run astro build first)" % dist)
        return 1
    server, base = serve(dist)
    try:
        return go(base)
    finally:
        server.shutdown()


if __name__ == "__main__":
    sys.exit(main())
