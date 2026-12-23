#!/usr/bin/env python3
"""How big is the built site, and what makes it so.

GitHub Pages allows a site of 1 GB and a deploy of 10 minutes. On 2026-12-08
the artifact was 3.2 GB ("Uploaded artifact size of 3196794752 bytes exceeds
the allowed size of 1 GB") and four of nine deploys that day stalled in
"Deploy to GitHub Pages" until "Timeout reached, aborting!", so the live site
stayed on an older build. Since 2026-12-09 the photographs load from the
Supabase bucket (scripts/photo_bucket.py) and the build leaves them out of the
upload (deploy.yml, "Leave the photographs out of the upload").

Prints the site's size by kind, on disk and compressed. The compressed column
is what the upload counts (upload-pages-artifact packs the folder and the
artifact store zips it; JPEG and PNG barely shrink, pages shrink about eight
times), estimated here with zlib at the zip default level. --warn-mb and
--limit-mb read the compressed total: a warning annotation above the one, and
exit 1 above the other, so deploy.yml stops before the upload instead of
timing out after it.

Measured: 2026-12-08, 5,260 MB on disk was a 3,200 MB artifact, photographs
2,352 MB of it. 2026-12-23: 977 MB, and 392 MB once the script every page
repeats became shared files (scripts/shared_scripts.py). Bring the ceiling DOWN as
the site shrinks, never up without Hidde.

    python3 scripts/dist_size.py [--dist site/dist] [--warn-mb 600] [--limit-mb 800]
"""
import argparse
import collections
import os
import re
import sys
import zlib
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

WIDTH = re.compile(r"-(\d{3,4})\.jpe?g$", re.I)
STORED = (".jpg", ".jpeg", ".png", ".webp", ".avif", ".gif", ".woff", ".woff2", ".gz", ".br", ".zip")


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


def packed(path):
    """Bytes this file takes in a zip at the default level (stored ones as they are)."""
    size = os.path.getsize(path)
    if path.lower().endswith(STORED):
        return size
    with open(path, "rb") as fh:
        return min(size, len(zlib.compress(fh.read(), 6)))


def measure(dist):
    size, packed_size, count = collections.Counter(), collections.Counter(), collections.Counter()
    files = []
    for root, _dirs, names in os.walk(dist):
        for f in names:
            path = os.path.join(root, f)
            if os.path.islink(path):
                continue
            files.append((kind(os.path.relpath(path, dist).replace(os.sep, "/")), path))
    with ThreadPoolExecutor(4) as pool:
        for (k, path), p in zip(files, pool.map(lambda kp: packed(kp[1]), files)):
            size[k] += os.path.getsize(path)
            packed_size[k] += p
            count[k] += 1
    return size, packed_size, count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", default=os.path.join(ROOT, "site", "dist"))
    ap.add_argument("--limit-mb", type=float, default=0,
                    help="exit 1 when the compressed site is larger than this many MB (10^6 bytes)")
    ap.add_argument("--warn-mb", type=float, default=0,
                    help="a warning annotation (no failure) above this many compressed MB")
    args = ap.parse_args()
    if not os.path.isdir(args.dist):
        print("no built site at %s" % args.dist)
        return 1
    size, packed_size, count = measure(args.dist)
    total, total_packed = sum(size.values()), sum(packed_size.values())
    print("%-32s %8s %10s %12s" % ("kind", "files", "MB on disk", "MB packed"))
    for k, v in sorted(size.items(), key=lambda kv: -packed_size[kv[0]]):
        print("%-32s %8d %10.1f %12.1f" % (k, count[k], v / 1e6, packed_size[k] / 1e6))
    print("%-32s %8d %10.1f %12.1f" % ("TOTAL", sum(count.values()), total / 1e6, total_packed / 1e6))
    photos = sum(v for k, v in packed_size.items() if k.startswith("photos"))
    print("packed: photographs %.0f MB, everything else %.0f MB" % (photos / 1e6, (total_packed - photos) / 1e6))
    over_limit = args.limit_mb and total_packed > args.limit_mb * 1e6
    if args.warn_mb and total_packed > args.warn_mb * 1e6 and not over_limit:
        print("::warning::The site packs to %.0f MB, close to GitHub Pages' 1 GB (warning from %.0f MB). "
              "Biggest kinds in the table above." % (total_packed / 1e6, args.warn_mb))
    if over_limit:
        print("::error::The site packs to %.0f MB, over the %.0f MB ceiling in deploy.yml "
              "(GitHub Pages allows 1 GB; a bigger site stalls in the deploy). "
              "Find what grew in the table above." % (total_packed / 1e6, args.limit_mb))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
