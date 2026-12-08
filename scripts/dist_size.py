#!/usr/bin/env python3
"""How big is the built site, and what makes it so.

GitHub Pages allows a site of 1 GB. On 2026-12-08 the artifact was 3.2 GB
("Uploaded artifact size of 3196794752 bytes exceeds the allowed size of
1 GB") and two deploys that day died in "Deploy to GitHub Pages" with
"Timeout reached, aborting!", so the live site stayed on an older build.

Prints the site's size by kind (photographs per width, originals, pages,
feeds, the rest) and, with --limit-mb, exits 1 when the whole is over it, so
deploy.yml stops before the upload instead of timing out after it.

Sizes are uncompressed bytes on disk; the Pages artifact is a compressed tar.
Measured 2026-12-08: 5,260 MB here was a 3,200 MB artifact (photographs
2,350 MB, which do not compress; English pages 2,271 MB, which do, ~300 KB of
every tree page being the same inline script). At that size four of nine
deploys stalled; at a 2,840 MB artifact the same morning none did. deploy.yml
warns above 1,000 MB and fails above 6,000 MB, so a sudden doubling (a width
added for every photograph, originals copied twice) stops here; bring the
ceiling DOWN as the site shrinks, never up without Hidde.

    python3 scripts/dist_size.py [--dist site/dist] [--warn-mb 1000] [--limit-mb 6000]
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
    ap.add_argument("--warn-mb", type=float, default=0,
                    help="a warning annotation (no failure) above this many MB")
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
    photos = sum(v for k, v in size.items() if k.startswith("photos"))
    print("photographs %.0f MB, everything else %.0f MB" % (photos / 1e6, (total - photos) / 1e6))
    if args.warn_mb and total > args.warn_mb * 1e6 and not (args.limit_mb and total > args.limit_mb * 1e6):
        print("::warning::The site is %.0f MB uncompressed (%.0f MB of it photographs); "
              "GitHub Pages allows 1 GB. Proposal for Hidde in LOG.md, 2026-12-08."
              % (total / 1e6, photos / 1e6))
    if args.limit_mb and total > args.limit_mb * 1e6:
        print("::error::The site is %.0f MB, over the %.0f MB ceiling in deploy.yml "
              "(GitHub Pages allows 1 GB; a bigger site stalls in the deploy). "
              "Find what grew in the table above."
              % (total / 1e6, args.limit_mb))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
