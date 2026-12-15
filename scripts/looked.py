#!/usr/bin/env python3
"""What Hidde really had on his screen, read from the preview server's own log.

Hidde, 2026-12-15 ("Ja, repareer het"): building a new digest page marked the
previous one as seen, opened or not. Of the 45 reader photographs marked seen on
2026-12-14 and 12-15, 36 had never been loaded on any page.

Every build gets its own number and a list of what stood on it (a manifest in
out/digest/pages/). The page carries that number and asks the server for
/looked?page=<number> once it has been on screen for 20 seconds after a hand
touched it, and the photo page asks /looked?photo=<sighting id> for each photograph that was in view for
a second. The server (scripts/preview_servers.py) has no such file and answers
404; the line in its log is the record. Nothing is kept in the browser.

A session that opens a page only to check its own work adds ?check to the
address, and the page reports nothing. No log, or a page nobody opened, marks
nothing: a photograph shown twice costs a glance, one never shown is lost.
"""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "out", "preview-logs", "app.ancienttrees.preview.log")
PAGES = os.path.join(ROOT, "out", "digest", "pages")
KEEP_PAGES = 60

PAGE_HIT = re.compile(r'"GET /looked\?page=([0-9]{14}) ')
PHOTO_HIT = re.compile(r'"GET /looked\?photo=([0-9a-fA-F-]{36}) ')

# Nothing counts before a hand moved the mouse, scrolled, tapped or typed on the
# page. A closed browser pane in the Claude app still calls its page "visible"
# and still draws it (measured 2026-12-15), so a page a session left open behind
# a closed pane would otherwise have counted as read.
HAND_JS = """function hand(go){var ev=['pointermove','wheel','keydown','touchstart'];
function h(e){if(!e.isTrusted)return;ev.forEach(function(n){removeEventListener(n,h,true)});go()}
ev.forEach(function(n){addEventListener(n,h,{capture:true,passive:true})})}"""

PAGE_JS = """<script>(function(){if(/[?&]check\\b/.test(location.search))return;
""" + HAND_JS + """
hand(function(){var left=20,t=setInterval(function(){if(document.visibilityState!=='visible')return;
if(--left<=0){clearInterval(t);fetch('/looked?page=%s',{cache:'no-store'}).catch(function(){})}},1000)})})()</script>"""

PHOTO_JS = """<script>(function(){if(/[?&]check\\b/.test(location.search)||!window.IntersectionObserver)return;
""" + HAND_JS + """
hand(function(){var timers={},io=new IntersectionObserver(function(es){es.forEach(function(e){
var id=e.target.dataset.photo;clearTimeout(timers[id]);if(!e.isIntersecting)return;
timers[id]=setTimeout(function(){if(document.visibilityState!=='visible')return;
io.unobserve(e.target);fetch('/looked?photo='+id,{cache:'no-store'}).catch(function(){})},1000)})},{threshold:.5});
function all(){document.querySelectorAll('[data-photo]').forEach(function(x){io.unobserve(x);io.observe(x)})}
all();document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible')all()})})})()</script>"""


def number(built_at):
    """The page's number: its build time without punctuation."""
    return re.sub(r"\D", "", built_at)[:14]


def _hits(pattern):
    try:
        with open(LOG, encoding="utf-8", errors="replace") as fh:
            return set(pattern.findall(fh.read()))
    except OSError:
        return set()


def opened_pages():
    return _hits(PAGE_HIT)


def seen_photos():
    return {p.lower() for p in _hits(PHOTO_HIT)}


def write_page(built_at, sightings, photos, kept=False):
    os.makedirs(PAGES, exist_ok=True)
    with open(os.path.join(PAGES, number(built_at) + ".json"), "w", encoding="utf-8") as fh:
        json.dump({"built_at": built_at, "kept": kept, "sightings": sightings, "photos": photos}, fh)
    for old in sorted(glob.glob(os.path.join(PAGES, "*.json")))[:-KEEP_PAGES]:
        os.remove(old)


def pages():
    """Every page still on file, oldest first."""
    out = []
    for path in sorted(glob.glob(os.path.join(PAGES, "*.json"))):
        try:
            out.append(json.load(open(path, encoding="utf-8")))
        except Exception:
            continue
    return out
