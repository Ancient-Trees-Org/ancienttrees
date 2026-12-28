#!/usr/bin/env python3
"""Every ancienttrees.app link in a mail opens, or the mail does not go.

2026-12-28: 715 of the press mails standing ready for January linked to a tree
page that had gone. On 2026-12-24 a tree without anything from a reader lost
its web page (the Google cut), the lists had been written before it, and nobody
looked again. A dead link in a first mail wastes the contact.

    python3 scripts/press_links.py --link bri_003           # the address to put in a mail
    python3 scripts/press_links.py --link bristol/old-oak   # the same, from an old address
    python3 scripts/press_links.py --check drafts/batches/press-x.json ...
    python3 scripts/press_links.py --waiting                # every batch not sent yet, previews too
    python3 scripts/press_links.py --fix [file ...]         # dead tree and place links replaced

The site is asked, never the repository: a page exists once it is deployed.
/api/trees.json carries the address of each tree's page, /api/gone.json says
which tree an old address was. A tree without a page gets /explore#tree=<id>,
the world map with its card open. Not /<city>#tree=<id>, which the feed gives
for a city with a page: that map opens the card only of a tree with a page
(openOnTree in map-page-script.ts reads those alone), so the reader lands on
the city and has to look (seen in eight cities, 2026-12-28).

Three places refuse a dead link: outreach_send.py holds the mail,
outreach_continue.py --at names it, and press_markets.py --done does not record
a list that carries one. A link that could not be checked counts as dead: a
mail can wait, a first mail cannot be taken back. scripts/test_press_links.py.
"""
import glob
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://ancienttrees.app"
# A backslash ends a link too, so the raw text of a JSON file can be read, where
# "\\n" stands right before the https. An
# address in a mail (info@ancienttrees.app) and a subdomain are not links.
LINK = re.compile(r"(?:https?://|(?<![\w@./-]))(?:www\.)?ancienttrees\.app(?:[/#?][^\s\"<>()\[\]|\\]*)?", re.I)
# Everything else still waits (on_hold, approved_by_hidde, needs_decision, a draft).
OVER = ("sent_complete", "closed", "done", "superseded_hidde_replied_himself")

_pages, _site = {}, {}


def links(text):
    """Every link to our own site in a text, as written."""
    return [m.rstrip(".,;:!?'*`") for m in LINK.findall(text or "")]


def full(link):
    """https://ancienttrees.app/... for a link however it was written."""
    rest = re.sub(r"^(https?://)?(www\.)?ancienttrees\.app", "", link, flags=re.I)
    return SITE + (rest if rest[:1] in ("/", "") else "/" + rest)


class _Stay(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def _get(url):
    """(status, where it sends you on to, body). Status 0: no answer."""
    opener = urllib.request.build_opener(_Stay)
    for wait in (1, 3, None):
        try:
            with opener.open(urllib.request.Request(url, headers={"User-Agent": "ancienttrees-link-check"}), timeout=20) as r:
                body = r.read().decode("utf-8", "replace")
            on = re.search(r'http-equiv="refresh" content="0; ?url=([^"]+)"', body[:2000])
            return 200, on.group(1) if on else "", body
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429:
                return e.code, e.headers.get("Location") or "", ""
        except (OSError, ValueError):
            pass
        if wait:
            time.sleep(wait)
    return 0, "", ""


def page(url, get=None):
    """The status a person ends on, redirects followed."""
    url = url.split("#")[0]
    if url not in _pages:
        at = url
        for _ in range(5):
            status, on, _body = (get or _get)(at)
            if not on:
                break
            at = urllib.parse.urljoin(at, on).split("#")[0]
        _pages[url] = status if not on else 0
    return _pages[url]


def site(get=None):
    """What is live: {"trees": {id: address}, "gone": gone.json}."""
    if not _site:
        docs = []
        for name in ("trees", "gone"):
            status, _on, body = (get or _get)(SITE + "/api/%s.json" % name)
            if status != 200:
                raise RuntimeError("%s/api/%s.json does not answer (%s)" % (SITE, name, status))
            docs.append(json.loads(body))
        _site.update(trees={t["id"]: t["url"] for t in docs[0]["trees"]}, gone=docs[1])
    return _site


def problem(link, get=None):
    """Why a link may not go out, or None when it opens on what it promises."""
    url = full(link)
    status = page(url, get)
    if status != 200:
        return "no answer, could not be checked" if status == 0 else "answers %s" % status
    tree = re.search(r"#tree=(.+)$", url)
    if tree:
        tid = urllib.parse.unquote(tree.group(1))
        try:
            known = site(get)["trees"].get(tid)
        except (RuntimeError, ValueError, KeyError) as e:
            return "could not be checked: %s" % e
        where = urllib.parse.urlparse(url).path.strip("/")
        if not known:
            return "no tree %s on the map" % tid
        if where != "explore":
            return "the map of /%s does not open the card of %s, /explore does" % (where, tid)
    return None


def dead(text, get=None):
    """{link: why} for the links in a text (or texts) that may not go out."""
    texts = [text] if isinstance(text, str) else text
    found = sorted({l for t in texts for l in links(t)})
    if not found:
        return {}
    if any("#tree=" in l for l in found):
        try:
            site(get)
        except (RuntimeError, ValueError, KeyError):
            pass  # problem() says so per link
    with ThreadPoolExecutor(12) as pool:
        list(pool.map(lambda u: page(u, get), sorted({full(l).split("#")[0] for l in found})))
    return {l: why for l in found for why in [problem(l, get)] if why}


def _tree(tid, get=None):
    """The page of a tree, or the world map with its card open."""
    url = site(get)["trees"][tid]
    return SITE + ("/explore#tree=" + urllib.parse.quote(tid) if "#" in url else url)


def link_for(what, get=None):
    """The address that opens on this tree or place today; None when unknown.

    `what` is a tree id, or an address of ours, old or new."""
    s = site(get)
    if "#tree=" in what:
        what = urllib.parse.unquote(what.split("#tree=")[1])
    if what in s["trees"]:
        return _tree(what, get)
    path = urllib.parse.unquote(urllib.parse.urlparse(full(what) if "ancienttrees.app" in what else SITE + "/" + what.strip("/")).path).strip("/")
    path = s["gone"]["a"].get(path, path)
    if path in s["gone"]["t"]:
        return _tree(s["gone"]["t"][path], get)
    if path in s["gone"]["p"]:
        name, lat, lng = s["gone"]["p"][path]
        return "%s/explore#@%s,%s,13z,%s" % (SITE, lat, lng, urllib.parse.quote(name))
    if page(SITE + "/" + path, get) == 200:
        return SITE + "/" + path
    # Our addresses leave out the leading "The" of a name; some lists put it in.
    return link_for(path.replace("/the-", "/", 1), get) if "/the-" in path else None


def repaired(text, get=None):
    """(the text with each dead link replaced, {old: new}, {link: why} left)."""
    new, left = {}, {}
    for link, why in dead(text, get).items():
        to = link_for(link, get) if why.startswith(("answers", "the map of")) else None
        if to:
            new[link] = to
        else:
            left[link] = why

    def swap(m):
        bare = m.group(0).rstrip(".,;:!?'*`")
        return new.get(bare, bare) + m.group(0)[len(bare):]
    return LINK.sub(swap, text), new, left


def waiting():
    """The files of every batch that has not been sent: the batch, and its preview."""
    out = []
    for path in sorted(glob.glob(os.path.join(ROOT, "drafts", "batches", "*.json"))):
        try:
            doc = json.load(open(path, encoding="utf-8"))
        except ValueError:
            continue
        if isinstance(doc, dict) and doc.get("mails") and doc.get("status") not in OVER:
            out.append(path)
    # A preview is named after its batch; one that covers several (press-gr-
    # 2026-12-28) has no batch of that name and counts as waiting.
    here = {os.path.basename(p)[:-5] for p in out}
    for path in sorted(glob.glob(os.path.join(ROOT, "drafts", "batch-press-*-preview.md"))):
        name = os.path.basename(path)[len("batch-"):-len("-preview.md")]
        if name in here or not os.path.exists(os.path.join(ROOT, "drafts", "batches", name + ".json")):
            out.append(path)
    return out


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main(argv):
    if "--link" in argv:
        to = link_for(argv[argv.index("--link") + 1])
        print(to or "no such tree or place on the site")
        return 0 if to else 1
    if not {"--check", "--waiting", "--fix"} & set(argv):
        print(__doc__)
        return 0
    files = [a for a in argv if not a.startswith("--")] or waiting()
    texts = {p: read(p) for p in files}
    bad = dead(list(texts.values()))
    if "--fix" in argv:
        for p, text in texts.items():
            now, new, _left = repaired(text)
            if now != text:
                if p.endswith(".json"):
                    json.loads(now)
                with open(p, "w", encoding="utf-8") as fh:
                    fh.write(now)
                print("%4d replaced  %s" % (sum(text.count(o) > 0 for o in new), os.path.basename(p)))
                texts[p] = now
        bad = dead(list(texts.values()))
    n = 0
    for p, text in texts.items():
        for l in links(text):
            if l in bad:
                n += 1
                print("DEAD %s  %s  (%s)" % (os.path.basename(p), l, bad[l]))
    print("%d files, %d links, %d different; %d dead"
          % (len(texts), sum(len(links(t)) for t in texts.values()), len({l for t in texts.values() for l in links(t)}), n))
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
