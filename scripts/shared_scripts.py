#!/usr/bin/env python3
"""Move the script every page repeats into files the browser keeps.

2026-12-23: the built site packed to 977 MB against the 1,000 MB ceiling
(dist_size.py; GitHub Pages allows 1 GB), growing by about 9 MB a day, nearly
all of it the same inline script on 15,000 pages. Hidde: "Ja, begin met
pagina's". This runs in deploy.yml after qa.py, which reads the scripts inline,
and before pagecheck.py, which runs the final pages in a real Chrome.

An inline <script> that stands word for word on MIN_PAGES pages or more becomes
/js/<hash of its text>.js, and its tag <script src="/js/<hash>.js"></script> in
the same spot. Without async or defer the browser runs it there and then, in
the old order, so nothing about WHEN a script runs changes.

What stays inline, and why:
  - everything in <head>: the error listener and the listener recorder must be
    in place first, and a file there would hold up the first paint;
  - on a map page (class "split"), everything between Base.astro's data-at-page
    marks. soft-nav-js.ts runs those again when another city is picked, in the
    same instant and with its recorder on; it skips a file already loaded;
  - a script with any attribute (JSON data, modules, the marks themselves);
  - a short one, where a request costs more than it saves.

OLD FILES STAY FOR KEEP_DAYS. A page kept by a browser, a CDN or Google's
renderer still names the scripts of the build it came from, so the files of
earlier builds are fetched from the live site and shipped again
(/js/manifest.json holds the last day each was used). If the live list cannot
be read the build stops rather than break those pages; a 404 on the list means
there is no earlier build with it.

    python3 scripts/shared_scripts.py [--dist site/dist] [--live URL | --first]
"""
import argparse
import collections
import datetime
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = "https://ancienttrees.app"
FOLDER = "js"
MIN_CHARS = 1500
MIN_PAGES = 20
KEEP_DAYS = 30

# Comments first, so a script inside one is passed over and never matched.
TOKEN = re.compile(r"<!--.*?-->|<script\b([^>]*)>(.*?)</script\s*>", re.S | re.I)
MARK = re.compile(r'data-at-page="(main|scripts)-(start|end)"')
SPLIT = re.compile(r'<[a-z]+[^>]*\sclass="(?:[^"]*\s)?split(?:\s[^"]*)?"', re.I)


def name(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16] + ".js"


def movable(html):
    """(start, end, text) of every inline script that may become a file."""
    head = html.lower().find("</head>")
    if head < 0:
        return []
    swapped = bool(SPLIT.search(html))
    out, inside = [], False
    for m in TOKEN.finditer(html):
        if m.group(1) is None:
            continue
        mark = MARK.search(m.group(1))
        if mark:
            inside = mark.group(2) == "start"
            continue
        if m.start() < head or (swapped and inside) or m.group(1).strip():
            continue
        if len(m.group(2)) >= MIN_CHARS:
            out.append((m.start(), m.end(), m.group(2)))
    return out


def read(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


def scan(paths):
    count, texts = collections.Counter(), {}
    for p in paths:
        for n, text in {name(t): t for _, _, t in movable(read(p))}.items():
            count[n] += 1
            texts[n] = text
    return count, texts


def rewrite(job):
    paths, shared = job
    changed = saved = 0
    for p in paths:
        html, out, at = read(p), [], 0
        for start, end, text in movable(html):
            n = name(text)
            if n in shared:
                out += [html[at:start], '<script src="/%s/%s"></script>' % (FOLDER, n)]
                at = end
        if at:
            new = "".join(out) + html[at:]
            with open(p, "w", encoding="utf-8", newline="") as fh:
                fh.write(new)
            changed += 1
            saved += len(html) - len(new)
    return changed, saved


def fetch(url):
    """The bytes, or None on a 404. Anything else, three times, is an error."""
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "site-build"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            err = e
        except OSError as e:
            err = e
        time.sleep(2 * (attempt + 1))
    raise RuntimeError("%s: %s" % (url, err))


def keep_old(folder, live, today, manifest):
    """Bring back the files earlier builds used in the last KEEP_DAYS."""
    raw = fetch("%s/%s/manifest.json?%d" % (live, FOLDER, time.time()))
    if raw is None:
        return 0
    oldest = (today - datetime.timedelta(days=KEEP_DAYS)).isoformat()
    old = {n: d for n, d in json.loads(raw).items()
           if re.fullmatch(r"[0-9a-f]{16}\.js", n) and d >= oldest and n not in manifest}
    with ThreadPoolExecutor(8) as pool:
        for n, body in zip(old, pool.map(lambda n: fetch("%s/%s/%s" % (live, FOLDER, n)), old)):
            if body is None or name(body.decode("utf-8")) != n:
                raise RuntimeError("/%s/%s is on the live list and does not match its name" % (FOLDER, n))
            with open(os.path.join(folder, n), "wb") as fh:
                fh.write(body)
            manifest[n] = old[n]
    return len(old)


def run(dist, live, today=None, jobs=None):
    today = today or datetime.date.today()
    pages = [os.path.join(r, f) for r, _, fs in os.walk(dist) for f in fs if f.endswith(".html")]
    jobs = jobs or min(4, os.cpu_count() or 1)
    parts = [p for p in (pages[i::jobs * 4] for i in range(jobs * 4)) if p]
    count, texts = collections.Counter(), {}
    with ProcessPoolExecutor(jobs) as pool:
        for c, t in pool.map(scan, parts):
            count.update(c)
            texts.update(t)
        shared = {n for n, k in count.items() if k >= MIN_PAGES}
        folder = os.path.join(dist, FOLDER)
        os.makedirs(folder, exist_ok=True)
        manifest = {n: today.isoformat() for n in shared}
        for n in shared:
            with open(os.path.join(folder, n), "w", encoding="utf-8", newline="") as fh:
                fh.write(texts[n])
        old = keep_old(folder, live, today, manifest) if live else 0
        with open(os.path.join(folder, "manifest.json"), "w", encoding="utf-8") as fh:
            json.dump(manifest, fh, indent=0, sort_keys=True)
        done = list(pool.map(rewrite, [(p, shared) for p in parts]))
    changed, saved = sum(d[0] for d in done), sum(d[1] for d in done)
    print("shared scripts: %d files, %d kept from earlier builds; %d of %d pages lighter, %.0f MB less on disk"
          % (len(shared), old, changed, len(pages), saved / 1e6))
    return shared, changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", default=os.path.join(ROOT, "site", "dist"))
    ap.add_argument("--live", default=LIVE)
    ap.add_argument("--first", action="store_true", help="do not look for earlier files (a local test)")
    args = ap.parse_args()
    if not os.path.isdir(args.dist):
        print("no built site at %s" % args.dist)
        return 1
    shared, _ = run(args.dist, None if args.first else args.live.rstrip("/"))
    if not shared:
        print("::error::no shared script found: Base.astro changed shape, see scripts/shared_scripts.py")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
