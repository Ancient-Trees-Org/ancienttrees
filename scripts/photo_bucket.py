#!/usr/bin/env python3
"""Keep the public Supabase bucket `photos` equal to site/public/photos.

Hidde, 2026-12-09, "Ja, verhuis ze": GitHub Pages allows a 1 GB site, and the
photographs alone were 2.35 GB of a 3.2 GB upload, so four of nine deploys
stalled on 2026-12-08. The photographs now load from this bucket
(site/src/lib/images.ts `hosted()`, PHOTO_BUCKET), the way AllTrails and komoot
keep theirs on a CDN beside the site. deploy.yml runs this after the small
copies are made and before the build, and a failure stops the deploy, so a
page never points at a file that is not there.

What it does, every run:
  - uploads every file that is missing in the bucket or has another size
    (a photograph replaced under the same name);
  - with --delete (main's deploy only), deletes from the bucket what is gone
    from the folder (a retired tree, a copyright take-down), but never more
    than DELETE_AT_MOST of the bucket in one run, so an empty or half-restored
    folder cannot wipe it.

The repository stays the one source: nothing is ever only in the bucket.
Needs SUPABASE_SERVICE_KEY.

    python3 scripts/photo_bucket.py --sync [--delete] [--dry]
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER = os.path.join(ROOT, "site", "public", "photos")
URL = "https://caimvxiyrtifilimlkqw.supabase.co"
BUCKET = "photos"
KEY = os.environ.get("SUPABASE_SERVICE_KEY", "")
# A day in browsers and the CDN; a file replaced under the same name is purged
# by Supabase's CDN on upload, and the next build's page names it again.
CACHE = "max-age=86400"
# Supabase stores an X-Robots-Tag with every object and defaults it to "none",
# which keeps a photograph out of Google Images (seen 2026-12-09 on the first
# upload; supabase/storage issue 1717). Our own photographs are what puts a
# page in Google, so each is sent with "all". HEAD still answers "none" (the
# same issue); GET, which is what a crawler does, answers "all". The tag is
# taken only when an object is CREATED: an overwrite (POST with x-upsert, or
# PUT) keeps the old one (tested 2026-12-09), so a version change deletes each
# file and creates it again, one at a time; the CDN's cached copy covers the
# second it is gone.
ROBOTS = "all"
# Bumped when every object must go up again with new headers (2026-12-09: the
# robots tag; "3" after "2" turned out to overwrite without effect). The
# bucket keeps the number in MARKER.
VERSION = "3"
MARKER = "_sync-version.txt"
DELETE_AT_MOST = 0.10
THREADS = 8
TYPES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
         ".webp": "image/webp", ".gif": "image/gif", ".svg": "image/svg+xml"}


def call(path, body=None, method=None, headers=None, raw=False, tries=4):
    data = body if raw else (json.dumps(body).encode() if body is not None else None)
    h = {"apikey": KEY, "Authorization": "Bearer " + KEY}
    if not raw:
        h["Content-Type"] = "application/json"
    h.update(headers or {})
    for attempt in range(tries):
        r = urllib.request.Request(URL + path, data=data, method=method or ("POST" if data else "GET"), headers=h)
        try:
            with urllib.request.urlopen(r, timeout=120) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429:
                raise
            if attempt == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if attempt == tries - 1:
                raise
        time.sleep(2 * (attempt + 1))


def settings():
    return {"public": True, "file_size_limit": 30_000_000,
            "allowed_mime_types": sorted(set(TYPES.values()) | {"text/plain"})}


def ensure_bucket(dry):
    try:
        have = json.loads(call(f"/storage/v1/bucket/{BUCKET}"))
        if not dry and sorted(have.get("allowed_mime_types") or []) != settings()["allowed_mime_types"]:
            call(f"/storage/v1/bucket/{BUCKET}", dict(settings(), id=BUCKET, name=BUCKET), "PUT")
        return True
    except urllib.error.HTTPError as e:
        if e.code not in (400, 404):
            raise
    if dry:
        print(f"photo_bucket: bucket {BUCKET} would be made, public (dry)")
        return False
    call("/storage/v1/bucket", dict(settings(), id=BUCKET, name=BUCKET))
    print(f"photo_bucket: bucket {BUCKET} made, public")
    return True


def remote(prefix=""):
    """{path: size} for every object under prefix, folders walked."""
    out = {}
    offset = 0
    while True:
        rows = json.loads(call(f"/storage/v1/object/list/{BUCKET}",
                               {"prefix": prefix, "limit": 1000, "offset": offset,
                                "sortBy": {"column": "name", "order": "asc"}}))
        for r in rows:
            name = (prefix + r["name"]) if prefix else r["name"]
            if r.get("id") is None:          # a folder
                out.update(remote(name + "/"))
            else:
                out[name] = int((r.get("metadata") or {}).get("size") or -1)
        if len(rows) < 1000:
            break
        offset += 1000
    return out


def local():
    out = {}
    for root, _dirs, files in os.walk(FOLDER):
        for f in files:
            if f.startswith(".") or os.path.splitext(f)[1].lower() not in TYPES:
                continue
            p = os.path.join(root, f)
            out[os.path.relpath(p, FOLDER).replace(os.sep, "/")] = os.path.getsize(p)
    return out


def upload(name, fresh=False):
    with open(os.path.join(FOLDER, name), "rb") as fh:
        blob = fh.read()
    kind = TYPES[os.path.splitext(name)[1].lower()]
    if fresh:
        call(f"/storage/v1/object/{BUCKET}", {"prefixes": [name]}, "DELETE")
    call(f"/storage/v1/object/{BUCKET}/{urllib.parse.quote(name)}", blob, "POST", raw=True,
         headers={"Content-Type": kind, "x-upsert": "true", "cache-control": CACHE, "x-robots-tag": ROBOTS})
    return len(blob)


def bucket_version():
    try:
        return call(f"/storage/v1/object/authenticated/{BUCKET}/{MARKER}").decode().strip()
    except urllib.error.HTTPError:
        return ""


def stamp_version():
    call(f"/storage/v1/object/{BUCKET}/{MARKER}", VERSION.encode(), "POST", raw=True,
         headers={"Content-Type": "text/plain", "x-upsert": "true", "cache-control": "no-cache"})


def sync(dry, delete):
    if not KEY:
        print("photo_bucket: no SUPABASE_SERVICE_KEY, nothing synced")
        return 1
    if not os.path.isdir(FOLDER):
        print("photo_bucket: no %s" % FOLDER)
        return 1
    have = remote() if ensure_bucket(dry) else {}
    have.pop(MARKER, None)
    mine = local()
    stale = bool(have) and bucket_version() != VERSION
    send = sorted(n for n, size in mine.items() if stale or have.get(n) != size)
    gone = sorted(set(have) - set(mine))
    print("photo_bucket: %d files here, %d in the bucket; %d to upload (%.0f MB)%s, %d gone from the folder"
          % (len(mine), len(have), len(send), sum(mine[n] for n in send) / 1e6,
             " (all again: the bucket's headers are from an older version)" if stale else "", len(gone)))
    if dry:
        return 0
    started, sent, failed = time.time(), 0, []

    def one(n):
        try:
            return upload(n, fresh=stale and n in have)
        except Exception as e:
            failed.append("%s (%s)" % (n, str(e)[:80]))
            return 0

    with ThreadPoolExecutor(THREADS) as pool:
        for i, size in enumerate(pool.map(one, send), 1):
            sent += size
            if i % 500 == 0:
                print("  %d of %d uploaded, %.0f MB, %.0f s" % (i, len(send), sent / 1e6, time.time() - started), flush=True)
    if failed:
        print("::error::photo_bucket: %d upload(s) failed, so pages could point at a missing file: %s"
              % (len(failed), "; ".join(failed[:5])))
        return 1
    if stale or not have:
        stamp_version()
    if gone and not delete:
        print("photo_bucket: %d gone from the folder left in the bucket (only main's deploy deletes)" % len(gone))
    elif gone:
        if len(gone) > max(20, DELETE_AT_MOST * len(have)):
            print("::warning::photo_bucket: %d files gone from the folder is more than %d%% of the bucket; "
                  "none deleted (a half-restored folder must not wipe it). Delete by hand if meant."
                  % (len(gone), DELETE_AT_MOST * 100))
        else:
            for i in range(0, len(gone), 500):
                call(f"/storage/v1/object/{BUCKET}", {"prefixes": gone[i:i + 500]}, "DELETE")
            print("photo_bucket: %d removed from the bucket: %s" % (len(gone), ", ".join(gone[:8])))
    print("photo_bucket: done, %.0f MB uploaded in %.0f s" % (sent / 1e6, time.time() - started))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sync", action="store_true")
    ap.add_argument("--dry", action="store_true", help="say what would change, change nothing")
    ap.add_argument("--delete", action="store_true",
                    help="also delete what is gone from the folder (main's deploy only)")
    args = ap.parse_args()
    if not args.sync:
        ap.print_help()
        return 2
    return sync(args.dry, args.delete)


if __name__ == "__main__":
    sys.exit(main())
