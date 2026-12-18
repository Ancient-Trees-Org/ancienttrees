#!/usr/bin/env python3
"""Read a page of our own live site, the one way that works.

ancienttrees.app refuses (403) a request that carries Python's default
User-Agent. Every script that asked without a name got nothing, and the two
that keep a burst of pages away from Google (thin_pages.py's release lane,
qa.py's check_index_grows_with_the_trees) then skipped themselves in silence
(found 2026-12-17; Hidde: "Ja, repareer de rem"). qa's
check_our_own_site_is_read_by_name() refuses a bare urlopen of our domain.
"""
import os
import re
import urllib.request

BASE = "https://ancienttrees.app"
UA = "AncientTreesBot/1.0"


def read(path, timeout=20):
    """The text at `path` on the live site; raises when it cannot be read."""
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def sitemap_urls(timeout=20):
    """Every url Google is offered right now. An empty sitemap is an error,
    never "nothing is live"."""
    urls = set(re.findall(r"<loc>([^<]+)</loc>", read("/sitemap.xml", timeout)))
    if not urls:
        raise ValueError("the live sitemap holds no urls")
    return urls


def warn(text):
    """A skipped guard shows up on the build's own page, not only in its log."""
    print(("::warning::" if os.environ.get("GITHUB_ACTIONS") else "") + text)
