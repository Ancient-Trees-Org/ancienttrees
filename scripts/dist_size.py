#!/usr/bin/env python3
"""How big is the built site, and what makes it so.

GitHub Pages allows a site of 1 GB. On 2026-12-08 the artifact was 3.2 GB
("Uploaded artifact size of 3196794752 bytes exceeds the allowed size of
1 GB") and two deploys that day died in "Deploy to GitHub Pages" with
"Timeout reached, aborting!", so the live site stayed on an older build.

Prints the site's size by kind (photographs per width, originals, pages,
feeds, the rest) and, with --limit, exits 1 when the whole is over it, so
deploy.yml stops before the upload instead of timing out after it.

    python3 scripts/dist_size.py [--dist site/dist] [--limit-mb 1000]
"""
import argparse
import collections
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

WIDTH = re.compile(r"-(\d{3,4})\.jpe?g$", re.I)


def kind(rel):
    low = rel.lower()
    if low.startswith("photos/"):
        m = WIDTH.search(low)
        if m:
            return "photos -%s" % m.group(1)
        return "photos original"
    if low.endswith(".html"):
        top = rel.split("/", 1)[0]
        if len(top) == 2 and top.isalpha():
            return "pages /%s/" % top
        return "pages (English)"
    if low.endswith(".json") or low.endswith(".geojson"):
        return "feeds and json"
    if low.startswith("_astro/"):
        return "_astro (scripts, css, fonts)"
    if low.endswith(".xml"):
        return "sitemaps"
    if low.endswith((".jpg", ".jpeg", ".png", ".webp", ".svg", ".avif")):
        return "other images"
    return "other"


def measure(dist):
    size = collections.Counter()
    count = collections.Counter()
    for root, _dirs, files in os.walk(dist):
        for f in files:
            path = os.path.join(root, f)
            if os.path.islink(path):
                continue
            rel = os.path.relpath(path, dist).replace(os.sep, "/")
            k = kind(rel)
            size[k] += os.path.getsize(path)
            count[k] += 1
    return size, count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", default=os.path.join(ROOT, "site", "dist"))
    ap.add_argument("--limit-mb", type=float, default=0,
                    help="exit 1 when the site is larger than this many MB (10^6 bytes)")
    args = ap.parse_args()
    if not os.path.isdir(args.dist):
        print("no built site at %s" % args.dist)
        return 1
    size, count = measure(args.dist)
    total = sum(size.values())
    print("%-32s %8s %10s" % ("kind", "files", "MB"))
    for k, v in sorted(size.items(), key=lambda kv: -kv[1]):
        print("%-32s %8d %10.1f" % (k, count[k], v / 1e6))
    print("%-32s %8d %10.1f" % ("TOTAL", sum(count.values()), total / 1e6))
    if args.limit_mb and total > args.limit_mb * 1e6:
        print("::error::The site is %.0f MB, over the %.0f MB limit (GitHub Pages "
              "allows 1 GB; a bigger upload times out in the deploy)."
              % (total / 1e6, args.limit_mb))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
