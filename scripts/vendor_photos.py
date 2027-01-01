#!/usr/bin/env python3
"""Copy the photographs onto our own domain, because Wikimedia rate-limits.

Hidde, 2026-08-27: the tree photographs stopped loading in the app. Measured
the same hour, a burst of 24 thumbnails fetched the way a card grid fetches
them came back 13 x HTTP 429 and 11 x 200. Wikimedia does not block us and
never has; it rate-limits, which CURATION.md recorded on 2026-08-08 as
"roughly one request every three seconds runs clean". Nothing broke. The app
grew past the threshold: more photographs, more cities, and shelves that put
ten cards on screen at once.

Serving them ourselves is the only fix that removes the cause. A retrying
image loader in the app treats the symptom and keeps the dependency; loading
fewer at a time makes the app worse to use.

Licences: every Creative Commons and public-domain licence here permits
redistribution, and attribution is unaffected because the credit lives in the
tree data and renders from there either way. Anything that does NOT permit it
is skipped by name rather than by guess, and the skip is printed.

Rate: one request every RATE seconds, single-threaded, on purpose. This script
is the thing that must not get rate-limited, and it runs once.

Usage:
  python3 scripts/vendor_photos.py --dry-run     # what it would do
  python3 scripts/vendor_photos.py               # fetch what is missing
  python3 scripts/vendor_photos.py --limit 20    # a slice
"""
import argparse
import glob
import hashlib
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "public", "photos")
RATE = 3.0
UA = "AncientTrees/1.0 (https://ancienttrees.app; info@ancienttrees.app) photo-vendoring"

# The CARD size only, and that is the whole point rather than a saving.
#
# The bug is a burst: a grid asks for two dozen images at once and Wikimedia
# rate-limits everything past about twelve. A hero does not burst. Checked in
# the app before deciding: `.full` (960) is read on exactly one screen,
# TreeDetail, one image at a time, while `.card` (500) is what Home's shelves,
# the map list and Collect all load by the screenful.
#
# So vendoring the hero as well would have tripled the repository to roughly
# 308 MB to fix a problem the hero does not have. 500 only, at Wikimedia's own
# rendering, is 62 MB and fixes the thing that is actually broken.
WIDTHS = (500,)

# The widths the MANIFEST may record, which is not the same list. Fetching a
# second width from Wikimedia for all 374 of them would add roughly 326 MB to
# this repository (measured 2026-09-03 over six files: their 1280 renderings
# average 5.1x the bytes of their 500, and re-encoding buys nothing because
# those files are already efficiently encoded). So nothing here fetches a 1280.
#
# What DOES exist at 1280 is our own photographs, the ones somebody sent us,
# resized from the original we hold. thumbUrl() has to be told about those or
# it falls through to the original, which is how a 6.6 MB file ended up being
# the hero on a phone. The manifest is built from what is on disk, so listing a
# width here is a permission to notice it, never a promise that it exists.
KNOWN_WIDTHS = (500, 1000, 1280)

# A licence that does not permit us to host a copy. Matched on the recorded
# licence string, and anything unrecognised is skipped rather than assumed.
def may_rehost(lic):
    l = (lic or "").strip().lower()
    if not l:
        return False, "no licence recorded"
    if "all rights reserved" in l:
        return False, "all rights reserved"
    if l.startswith("cc0") or l.startswith("cc by") or "public domain" in l:
        return True, ""
    if l.startswith("kogl"):          # Korea Open Government Licence Type 1
        return True, ""
    if l.startswith("licence ouverte"):   # the French state's open licence
        return True, ""
    if "own photograph" in l:
        return True, ""
    if "permission" in l:
        # Written permission to use the photograph covers hosting it.
        #
        # This said the opposite for one afternoon, and Hidde corrected it:
        # "daar hadden ze al toestemming voor gegeven". He is right, and the
        # caution was not merely redundant, it was backwards. Somebody who
        # says "use my photograph on your page" does not mean "and fetch it
        # from my server every time"; keeping our own copy is the politer half
        # of the arrangement, not the bolder one. mailcheck.py agreed from the
        # other direction and refused the mail as ASKING TWICE, which is the
        # thing most likely to lose a contributor who has already said yes.
        return True, ""
    return False, "licence not recognised: %s" % lic


def fit(blob, width, quality=82):
    """Downscale when the source had no rendering of its own at this width.

    The comment above is right about WIKIMEDIA: fetching its own 500px beats
    re-compressing its 960, and that is why nothing is re-encoded there. It was
    silently wrong about every other source, because the fallback is the
    ORIGINAL url, so a photograph from a society register or a botanic garden
    was written verbatim into a file named -500.

    Measured 2026-09-24: 94 such files, 93.6 MB between them, one of them 5431
    pixels wide and 4.9 MB, every one of them served to a phone as a card
    thumbnail. Cadiz, the calibration city, held six.

    A re-encode is worse than a source rendering and enormously better than
    shipping the master, so it applies only where the master is what we got.
    """
    # NONE MEANS DO NOT WRITE IT (2026-10-10). Without Pillow this used to
    # hand back the master, and the daily photos job, which never installed
    # Pillow, wrote a 1600 pixel original into a -500 file; qa then refused
    # every push in the repository until a session resized it by hand. A file
    # we could not size is skipped and fetched again on the next run.
    try:
        from PIL import Image, ImageOps
    except ImportError:
        return None
    try:
        im = Image.open(io.BytesIO(blob))
        if im.width <= width * 1.15:
            return blob
        im = ImageOps.exif_transpose(im)
        if im.mode != "RGB":
            im = im.convert("RGB")
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=quality, optimize=True, progressive=quality < 82)
        return buf.getvalue()
    except Exception:
        return None


def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")
    return s[:48]


def wikimedia_at(url, width):
    """Wikimedia's own thumbnail URL at this width, or None if not Wikimedia.

    Only the buckets Wikimedia actually serves: re-probed 2026-09-03 on two
    different files, 250/330/500/960/1280/1920 are live and 320/400/640/800/
    1000/1024/1600/2000/2560 all return 400."""
    if "upload.wikimedia.org/wikipedia/commons/" not in url or "/thumb/" in url:
        return None
    head, _, tail = url.partition("/wikipedia/commons/")
    fname = tail.split("/")[-1]
    if not re.search(r"\.(jpe?g|png|gif)$", fname, re.I):
        return None
    buckets = [250, 330, 500, 960, 1280, 1920]
    w = next((b for b in buckets if width <= b), 1920)
    return "%s/wikipedia/commons/thumb/%s/%dpx-%s" % (head, tail, w, fname)


def fetch(url, tries=3):
    for a in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = 10 * (a + 1)
                print("    429, backing off %ds" % wait, flush=True)
                time.sleep(wait)
                continue
            if e.code in (400, 404):
                return None
            raise
        except Exception:
            time.sleep(4 * (a + 1))
    return None


def same_picture(a, b):
    """Do these two files show the same photograph? A 24 by 24 grey thumbnail,
    mean difference under 12 of 255 (measured 2026-11-15: matching pairs come
    out under 3, the twelve wrong ones between 40 and 75). Without Pillow, or
    a file to read, the answer is no: the original then serves, which is heavy
    but never the wrong picture."""
    try:
        from PIL import Image
        sa = list(Image.open(a).convert("L").resize((24, 24)).getdata())
        sb = list(Image.open(b).convert("L").resize((24, 24)).getdata())
    except Exception:
        return False
    return sum(abs(x - y) for x, y in zip(sa, sb)) / len(sa) < 12


def has_own_photo(t):
    """Only a tree whose photographs are ours loses a stale tree-named set:
    an external photograph's widths are main()'s business (made_from)."""
    shots = [t.get("photo") or {}] + list(t.get("photos") or [])
    return bool(shots) and all("ancienttrees.app/photos/" in ((p or {}).get("url") or "") for p in shots if (p or {}).get("url"))


def write_manifest():
    """Map each original photo URL to its vendored basename.

    thumbUrl() takes (url, width) and nothing else, which is what makes it a
    pure function both surfaces can share. It cannot know a tree id, so the
    lookup has to arrive as data. Built from what is actually on disk rather
    than from what the fetch intended, so a half-finished run produces a
    manifest that is true rather than one that promises files that are not
    there.
    """
    on_disk = set(os.listdir(OUT))
    man = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "cities", "*.json"))):
        with open(f, encoding="utf-8") as fh:
            city = json.load(fh)
        for t in city.get("trees", []):
            tree_base = "%s-%s" % (t["id"], slugify(t.get("name")))
            # A photograph on our own domain may have its widths beside it
            # under its OWN name (the Amics' Barcelona set, 2026-11-04); the
            # tree's name holds the widths of the photo that was vendored first,
            # which may now sit in the strip. Own name first, then the tree's,
            # and each set of widths belongs to one photograph only.
            claimed = set()
            for p in [t.get("photo") or {}] + list(t.get("photos") or []):
                url = (p or {}).get("url") or ""
                if not url:
                    continue
                own = (url.rsplit("/", 1)[-1][:-4]
                       if "ancienttrees.app/photos/" in url and url.endswith(".jpg") else None)
                for base in [b for b in (own, tree_base) if b and b not in claimed]:
                    widths = [w for w in KNOWN_WIDTHS if "%s-%d.jpg" % (base, w) in on_disk]
                    if not widths:
                        continue
                    # THE TREE'S NAME IS NOT THE PHOTOGRAPH'S (Hidde,
                    # 2026-11-15, the Birnam Oak: "hier gaat duidelijk iets
                    # mis"). A reader's photograph became the lead and took the
                    # tree-named widths, which were made from the Geograph frame
                    # now in the strip, so the autumn tile, every card and the
                    # app's thumbnail showed July's picture for November's.
                    # Twelve trees had it. A photograph on our own domain sits
                    # here whole, so the tree-named copy goes to it only when
                    # the pixels say it is the same picture.
                    if own and base == tree_base and not same_picture(
                            os.path.join(OUT, "%s-%d.jpg" % (base, widths[0])), os.path.join(OUT, own + ".jpg")):
                        continue
                    man[url] = {"base": base, "widths": widths}
                    claimed.add(base)
                    break
            # Tree-named widths no photograph on the tree is (an old lead that
            # left the tree, the Porto ginkgo's Commons frame): nothing may
            # show them, and preflight refuses a file nothing points at.
            # The whole name, never its beginning: "<tree>-<sighting>.jpg" is
            # another photograph than "<tree>.jpg" (2026-12-16, lon_048). And
            # every copy, the build's own 250, 800 and the phone cache's 1200
            # included, or the cached one comes back and stops the deploy.
            if tree_base not in claimed and not any(
                    ((p or {}).get("url") or "").endswith("/photos/%s.jpg" % tree_base)
                    for p in [t.get("photo") or {}] + list(t.get("photos") or [])):
                for w in sorted(set(KNOWN_WIDTHS) | {SMALL, LARGE, PHONE}):
                    stale = os.path.join(OUT, "%s-%d.jpg" % (tree_base, w))
                    if os.path.exists(stale) and has_own_photo(t):
                        os.remove(stale)
                        print("   removed %s-%d.jpg: no photograph on %s is that picture" % (tree_base, w, t["id"]))
    out = os.path.join(ROOT, "data", "photo-manifest.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump({"_note": "Original photo URL -> the vendored copy under "
                            "site/public/photos. Written by scripts/vendor_photos.py "
                            "--manifest from the files actually on disk. thumbUrl() "
                            "reads it so the website and the app feed both point at "
                            "our own domain instead of at Wikimedia, which rate-limits "
                            "a card grid into HTTP 429.",
                   "photos": man}, fh, indent=1, ensure_ascii=False)
    print("manifest: %d photographs vendored, %d widths"
          % (len(man), sum(len(v["widths"]) for v in man.values())))
    return 0


# The width every photograph on our own domain gets beside it, lead and strip:
# 500, the card size every shelf already loads. A 1000 as well was measured on
# 2026-11-18 at 395 KB a file, 148 MB for the 374 readers' photographs then
# live, against 44 MB for the 500s; that is the repo-size call of 2026-09-03
# and stays Hidde's.
OWN_WIDTHS = (500,)


def own_copies(dry_run=False):
    """Small copies of every photograph we host ourselves, made from the
    original already on disk (no fetch, no rate limit).

    Hidde, 2026-11-18, the New from visitors row and a tree's strip: "something
    feels off with the quality of the photos ... weve made this mistake
    before". 395 photographs on our own domain, nearly all of them readers',
    had no small copy, because the fetch loop below only ever looked at a
    tree's LEAD and named its copies after the tree. So thumbUrl() found
    nothing and every card, strip thumbnail and visitor tile loaded the
    1600 pixel original and let the browser shrink it seven times, which
    shimmers on leaves and weighs 750 KB a tile. The same fault as 2026-09-24
    (masters served as cards), arriving through a door that loop never
    opened. qa's check_every_own_photo_has_a_card_copy() keeps it shut."""
    made = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "cities", "*.json"))):
        with open(f, encoding="utf-8") as fh:
            city = json.load(fh)
        for t in city.get("trees", []):
            for p in [t.get("photo") or {}] + list(t.get("photos") or []):
                url = (p or {}).get("url") or ""
                if "ancienttrees.app/photos/" not in url or not url.endswith(".jpg"):
                    continue
                own = url.rsplit("/", 1)[-1][:-4]
                src = os.path.join(OUT, own + ".jpg")
                if not os.path.exists(src):
                    continue
                for w in OWN_WIDTHS:
                    out = os.path.join(OUT, "%s-%d.jpg" % (own, w))
                    if os.path.exists(out):
                        continue
                    if dry_run:
                        made += 1
                        continue
                    with open(src, "rb") as fh:
                        blob = fh.read()
                    # Never a copy as big as the original: fit() hands the
                    # master back when it is no wider than this width, and a
                    # file under that name would only duplicate it.
                    fitted = fit(blob, w)
                    if fitted is None or fitted is blob:
                        continue
                    with open(out, "wb") as fh:
                        fh.write(fitted)
                    made += 1
    print("own photographs: %d small copies %s" % (made, "to make" if dry_run else "made"))
    return made


# A copy for the row thumbnails, made by the BUILD from the 500 beside it and
# never committed (.gitignore). Hidde, 2026-11-20, "ok do it": a 64 point
# thumbnail in a city's tree list loaded the 500 file, four times the pixels
# it shows (photocheck.py --live, HEAVY), about 1.7 MB a list where 0.4 would
# do. Committed, the copies would add ~57 MB to every checkout; made here they
# cost a few seconds of the deploy. images.ts offers a 250 only when the file
# is really on disk, so a build that skips this step serves the 500 as before;
# preflight and qa count a -250 as pointed at whenever its -500 is.
SMALL = 250

# And an 800 from the original we host, made the same way and never committed
# (.gitignore), for a card on a sharp screen: a 320 map card at 2x wants 640,
# a 560 list card 1120 and settles for this. Without it images.ts fell through
# to the original itself, 1600 pixels and 700 KB to 1 MB (median 685 KB over
# 1,625 originals, measured 2026-12-08), which a map card loaded on every tap
# (Hidde, 2026-12-08: "de foto duurt lang om te laden"). Measured on 60
# originals that day: 1000 at q82 was 333 KB a file (540 MB for the site),
# 800 at q78 progressive 200 KB (p90 305). The hero keeps the original.
LARGE = 800
LARGE_QUALITY = 78
# And a 1200 for the app, whose card and hero span the phone (~1180 pixels on
# a 3x screen): the feed's hero asked for 1280, found no copy and handed the
# app the original, 924 KB for one card on the map (2026-12-08, the same day).
# Median ~320 KB at q78 on the 60-photo sample. qa's
# check_the_app_never_loads_our_original() keeps it.
PHONE = 1200


# COPIES MADE BEFORE ARE NOT MADE AGAIN (Hidde, 2027-01-01, "Bouw ze alle
# drie"). Every deploy made all 7,400 copies afresh, three to four minutes,
# for a handful of new photographs. deploy.yml keeps this folder in the Actions
# cache. A copy is stored under the hash of the photograph it was made from,
# so a photograph replaced under its old name can never keep its old copy.
KEPT = os.path.join(ROOT, "out", "small-copies")
SAVE_FROM = 300     # the cache is written again once this many are new (7 s of work)


class Kept:
    """fit(), remembered on disk by what went in."""

    def __init__(self, folder=None):
        self.folder = folder or KEPT
        self.used, self.new = set(), 0
        os.makedirs(self.folder, exist_ok=True)

    def fit(self, blob, width, quality=82):
        name = "%s-%d-%d.jpg" % (hashlib.sha256(blob).hexdigest()[:32], width, quality)
        path = os.path.join(self.folder, name)
        if os.path.exists(path):
            self.used.add(name)
            with open(path, "rb") as fh:
                return fh.read()
        fitted = fit(blob, width, quality)
        if fitted is None or fitted is blob:
            return fitted
        with open(path + ".part", "wb") as fh:
            fh.write(fitted)
        os.replace(path + ".part", path)    # never half a picture under its name
        self.used.add(name)
        self.new += 1
        return fitted

    def close(self):
        """Drop what no photograph uses any more, and tell deploy.yml whether
        the cache is worth writing again."""
        for name in set(os.listdir(self.folder)) - self.used:
            os.remove(os.path.join(self.folder, name))
        print("small copies: %d from the store, %d new" % (len(self.used) - self.new, self.new))
        if os.environ.get("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
                fh.write("save=%s\n" % ("yes" if self.new >= SAVE_FROM else "no"))


def small_copies():
    kept = Kept()
    try:
        with open(os.path.join(ROOT, "data", "photo-manifest.json"), encoding="utf-8") as fh:
            man = json.load(fh).get("photos", {})
    except (OSError, ValueError):
        man = {}
    made = 0
    for rec in man.values():
        if 500 not in rec.get("widths", []):
            continue
        src = os.path.join(OUT, "%s-500.jpg" % rec["base"])
        out = os.path.join(OUT, "%s-%d.jpg" % (rec["base"], SMALL))
        if os.path.exists(out) or not os.path.exists(src):
            continue
        with open(src, "rb") as fh:
            blob = fh.read()
        fitted = kept.fit(blob, SMALL)
        if fitted is None or fitted is blob:
            continue
        with open(out, "wb") as fh:
            fh.write(fitted)
        made += 1
    print("row thumbnails: %d copies at %d made" % (made, SMALL))
    for width in (LARGE, PHONE):
        sharp = 0
        for rec in man.values():
            if width in rec.get("widths", []):
                continue
            src = os.path.join(OUT, "%s.jpg" % rec["base"])
            out = os.path.join(OUT, "%s-%d.jpg" % (rec["base"], width))
            if width == LARGE and not os.path.exists(src):
                # A Wikimedia photograph has no original on disk, only the 500
                # and the 1200 from the phone cache (photos.yml). Without an
                # 800 a 180 pt card on a 3x phone (540 px) skipped the 500 and
                # loaded the 1200, 450 KB to 950 KB (photocheck, home page,
                # 2026-12-08 to 12-11 red). So the 800 comes from the 1200.
                src = os.path.join(OUT, "%s-%d.jpg" % (rec["base"], PHONE))
            if os.path.exists(out) or not os.path.exists(src):
                continue
            with open(src, "rb") as fh:
                blob = fh.read()
            fitted = kept.fit(blob, width, LARGE_QUALITY)
            # An original no wider than 1.15 times this is served as it is.
            if fitted is None or fitted is blob:
                continue
            with open(out, "wb") as fh:
                fh.write(fitted)
            sharp += 1
        print("sharp copies: %d at %d made" % (sharp, width))
    kept.close()
    return 0


def recompress(blob, width):
    """Always re-encoded, even when no narrower: fit() hands back a file no
    wider than 1.15 times the width as it came, and Wikimedia's 1280 came
    at 1.2 MB for 1280 pixels (akl_003, 2026-12-08). The weight is the point
    of this copy, so it is written at LARGE_QUALITY whatever its width."""
    try:
        from PIL import Image, ImageOps
    except ImportError:
        return None
    try:
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(blob)))
        if im.mode != "RGB":
            im = im.convert("RGB")
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=LARGE_QUALITY, optimize=True, progressive=True)
        out = buf.getvalue()
        return out if len(out) < len(blob) else blob
    except Exception:
        return None


def phone_copies(budget=0):
    """The 1200 copy for a Wikimedia photograph we already host at 500.

    Hidde, 2026-12-08, "Ja, bouw het": the app's card and hero loaded
    Wikimedia's own 1280 rendering, sharp but up to 1.5 MB (Nellie's Tree),
    where our own photographs now get a 1200 at ~300 KB. Instagram shows a
    phone-wide photograph at 1080 (its help centre), so sharp at phone width
    is the norm and the fix is the weight, not the size: fetch Wikimedia's
    1280 once, fit it to 1200 at LARGE_QUALITY, keep it.

    Never committed (.gitignore): photos.yml fetches what is missing each
    night and keeps the files in the Actions cache, which deploy.yml restores
    before the build; images.ts offers a 1200 only when the file is there, so
    a build without the cache serves Wikimedia's 1280 as before. One request
    every RATE seconds, as the rest of this script; `budget` caps a run."""
    try:
        with open(os.path.join(ROOT, "data", "photo-manifest.json"), encoding="utf-8") as fh:
            man = json.load(fh).get("photos", {})
    except (OSError, ValueError):
        man = {}
    made = failed = 0
    for url, rec in sorted(man.items()):
        if PHONE in rec.get("widths", []):
            continue
        src = wikimedia_at(url, PHONE)
        if not src:
            continue
        out = os.path.join(OUT, "%s-%d.jpg" % (rec["base"], PHONE))
        if os.path.exists(out):
            continue
        if budget and made + failed >= budget:
            break
        blob = fetch(src)
        time.sleep(RATE)
        fitted = recompress(blob, PHONE) if blob else None
        if fitted is None:
            failed += 1
            continue
        with open(out, "wb") as fh:
            fh.write(fitted)
        made += 1
    print("phone copies of Wikimedia photographs: %d made, %d failed" % (made, failed))
    return 0


def drop_leftovers():
    """Remove copies nothing points at that only the build's cache put back.

    2026-12-26 ("zorg dat publicaties niet meer vastlopen"): the Actions cache
    kept the 1200 copy of a photograph that had left the site (anu_001,
    2026-12-24), and preflight stopped the whole deploy on it. Only files git
    does not track go; a committed one is a real leftover and still stops.
    """
    import subprocess
    import preflight
    os.chdir(ROOT)
    tracked = set(subprocess.run(["git", "ls-files", "-z", "site/public/photos"], capture_output=True,
                                 text=True, check=True).stdout.split("\0"))
    n = 0
    for line in preflight.check_no_orphan_photos():
        name = line.split(": nothing points at it")[0]
        if name == line or name in tracked:
            continue
        os.remove(os.path.join(ROOT, name))
        print("   removed %s: from the cache, nothing points at it" % name)
        n += 1
    print("leftovers: %d removed" % n)
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--manifest", action="store_true",
                    help="rebuild data/photo-manifest.json from what is on disk")
    ap.add_argument("--small", action="store_true",
                    help="make the build-only 250 copies from the 500s (deploy.yml)")
    ap.add_argument("--phone", action="store_true",
                    help="fetch the missing 1200 copies of Wikimedia photographs (photos.yml, cached)")
    ap.add_argument("--leftovers", action="store_true",
                    help="remove cached copies nothing points at (deploy.yml, after --small)")
    args = ap.parse_args()

    os.makedirs(OUT, exist_ok=True)
    if args.leftovers:
        return drop_leftovers()
    if args.phone:
        return phone_copies(args.limit)
    if args.small:
        return small_copies()
    own_copies(dry_run=args.dry_run)
    if args.manifest:
        return write_manifest()
    todo, skipped, have = [], [], 0
    # Which original each vendored file was made from. Files are named by tree,
    # not by photograph, so on 2026-11-01 two Munich trees that took a new lead
    # photograph kept the old Commons file under the new photographer's credit
    # until it was deleted by hand. The manifest remembers the url a base was
    # made from; a different url now means the file on disk is stale.
    made_from = {}
    try:
        with open(os.path.join(ROOT, "data", "photo-manifest.json"), encoding="utf-8") as fh:
            for u, v in json.load(fh).get("photos", {}).items():
                made_from[v["base"]] = u
    except (OSError, ValueError):
        pass
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "cities", "*.json"))):
        with open(f, encoding="utf-8") as fh:
            city = json.load(fh)
        for t in city.get("trees", []):
            p = t.get("photo") or {}
            url = p.get("url")
            if not url or p.get("status") not in ("approved", "found_needs_check"):
                continue
            ok, why = may_rehost(p.get("license"))
            if not ok:
                skipped.append((t["id"], why))
                continue
            # A photograph on our own domain whose widths already sit beside it
            # under its OWN name is done, whatever the tree is called now: the
            # manifest reads the own name first (write_manifest). Without this a
            # renamed tree (bcn_061 became "...the Historic Botanical Garden
            # Gate") got a second, orphaned -500 file every run, and preflight
            # stopped the push and the deploy on it (2026-11-15).
            own = (url.rsplit("/", 1)[-1][:-4]
                   if "ancienttrees.app/photos/" in url and url.endswith(".jpg") else None)
            if own and all(os.path.exists(os.path.join(OUT, "%s-%d.jpg" % (own, w))) for w in WIDTHS):
                have += 1
                continue
            base = "%s-%s" % (t["id"], slugify(t.get("name")))
            old = made_from.get(base)
            if old and old != url and ("/photos/%s" % base) not in url:
                for w in WIDTHS:
                    stale = os.path.join(OUT, "%s-%d.jpg" % (base, w))
                    if os.path.exists(stale) and not args.dry_run:
                        os.remove(stale)
                others = [w for w in KNOWN_WIDTHS if w not in WIDTHS
                          and os.path.exists(os.path.join(OUT, "%s-%d.jpg" % (base, w)))]
                print("   new lead photo for %s: refetching%s" % (t["id"], (
                    "; STALE %s widths left on disk, regenerate them" % others) if others else ""))
                todo.append((t["id"], base, url, p))
                continue
            if all(os.path.exists(os.path.join(OUT, "%s-%d.jpg" % (base, w))) for w in WIDTHS):
                have += 1
                continue
            todo.append((t["id"], base, url, p))

    print("%d already vendored, %d to fetch, %d skipped on licence"
          % (have, len(todo), len(skipped)))
    for tid, why in skipped[:8]:
        print("   skip %-9s %s" % (tid, why))
    if args.dry_run:
        print("\n(dry run; nothing fetched. ~%.0f minutes at one request every %.0fs)"
              % (len(todo) * RATE / 60.0, RATE))
        return 0

    done = 0
    for tid, base, url, p in (todo[:args.limit] if args.limit else todo):
        # Fetch Wikimedia's OWN rendering at each width and save the bytes
        # verbatim. The first version fetched the 960 and downscaled it with
        # PIL, so every file was a re-compression of a re-compression: measured
        # against Wikimedia's own 500px the mean pixel difference was 8.89 of
        # 255, three times what dropping JPEG quality from 82 to 78 costs.
        # Hidde saw the softness before it shipped. Two requests per photograph
        # instead of one is the honest price, and there is no re-encoding at
        # all now, which is also why PIL is no longer imported here.
        got = 0
        for w in WIDTHS:
            out = os.path.join(OUT, "%s-%d.jpg" % (base, w))
            if os.path.exists(out):
                got += 1
                continue
            wm = wikimedia_at(url, w)
            src = wm or (p.get("hero") if w >= 960 else p.get("thumb")) or url
            blob = fetch(src)
            time.sleep(RATE)
            if not blob and wm:
                # Wikimedia has no rendering wider than its original, so a
                # small file answers 404 at 500px and one of them stopped the
                # whole run (2026-12-29, a 480 pixel poplar). Take the original.
                print("  %-9s no rendering at w=%d, taking the original" % (tid, w), flush=True)
                wm, src = None, url
                blob = fetch(src)
                time.sleep(RATE)
            if not blob or len(blob) < 1000:
                print("  %-9s FETCH FAILED w=%d %s" % (tid, w, str(src)[:60]), flush=True)
                continue
            # Wikimedia's own rendering is already this width and is written
            # verbatim; only a master from anywhere else needs sizing.
            fitted = blob if wm else fit(blob, w)
            if fitted is None:
                print("  %-9s NOT WRITTEN w=%d: could not downscale (is Pillow installed?)" % (tid, w), flush=True)
                continue
            blob = fitted
            with open(out, "wb") as fh:
                fh.write(blob)
            got += 1
        if got:
            done += 1
            print("  %-9s %s (%d/%d widths)" % (tid, base, got, len(WIDTHS)), flush=True)
    print("\nvendored %d photographs into site/public/photos" % done)
    # AND THE MANIFEST, ALWAYS. Fetching without rewriting it changes nothing
    # anybody can see: thumbUrl() looks a photograph up by its original url in
    # data/photo-manifest.json, so eleven files landed on disk on 2026-08-29 and
    # the feed went on pointing every one of them at Wikimedia. A two-step job
    # where the second step is optional is a job that gets half done.
    write_manifest()
    return 0


if __name__ == "__main__":
    sys.exit(main())
