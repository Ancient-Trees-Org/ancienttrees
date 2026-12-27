#!/usr/bin/env python3
"""What a machine can see in a photograph before and after it goes up.

2026-12-18 (Hidde, the Elephant-Trunk Fig of Tilaran: "how come so many things
went wrong?"): the page's gallery photograph carried plain bands above and
below, a screenshot by our own rule, and its lead was the fig next door, the
same shot that tree led with. Every step had a person or an agent who should
have seen it; none of them was asked by a script. Three rules here, all blind
to what a judge wrote:

  bars  plain bands along two opposite edges: a screenshot or a picture saved
        from somewhere else. It waits until a judge looked: their own phone's
        album or plain bars are cut off and it goes up, a sign of somebody
        else's photograph is a hold (Hidde, 2026-12-21: "we could just cut it
        out and save the trouble"; BRIEF_READER_JUDGE.md "A screenshot").
        Measured on the file as sent, BEFORE trim_black() cuts black ones off:
        that trim hid the evidence for a month.
  far   the photograph's own place is over a kilometre from our pin. The judge
        of a boab wrote "Its GPS is 80 km off, so no pin moved" and put it on
        the Boab Prison Tree's page all the same: the distance was only ever a
        question about the pin, never about the tree (Hidde, 2026-12-18, "why
        not?"). A place can be wrong too (sent from home, a rough pin of ours),
        so it waits for a look and is never thrown away. Further photographs
        carry no place of their own, so this reads the main one only.
  twin  the same picture, or nearly, on two trees (or sent for two trees by
        one reader): one of the two pages is wrong. It waits until somebody
        looked at both.

  small a long edge under MIN_EDGE pixels (Hidde, 2026-12-26, the OMG Tree of
        Bartonville, 194 by 227 stretched over the page: "officially too
        small for the website"). It stays off the page, lead and gallery.
        About quality only: size still says nothing about who took it.

  blurry a photograph with no sharp part anywhere, however many pixels it has
        (Hidde, 2026-12-27, the Boller Oak, a thumbnail blown up to 1,206
        pixels that led its page: "dit is echt te lage kwaliteit"). Mist,
        dusk and blossom measure soft too, so it waits for a look: a blurred
        one stays off, lead and gallery, a good one goes in with --allow blurry.

    python3 scripts/photo_checks.py --live              every rule over everything live (exit 1 on a hit)
    python3 scripts/photo_checks.py --file <image>...   the bands on these files
    python3 scripts/photo_checks.py --allow bars <photo or sighting id> "<their yes, or what the bands are>" [--crop left,top,right,bottom]
                       (--crop: the photograph inside the screen, in pixels of the file as sent; without it the plain bands go by themselves)
    python3 scripts/photo_checks.py --turn <sighting id> 90|180|270 "<what shows it lies on its side>"
                       (degrees CLOCKWISE that put the ground at the bottom; the compare sheets and the page use it)
    python3 scripts/photo_checks.py --allow far <sighting id> "<what in the picture shows it is this tree>"
    python3 scripts/photo_checks.py --allow twin <photo or sighting id> "<why both pages may show it>"

A NEW RULE FOR PHOTOGRAPHS IS RUN ONCE OVER WHAT IS LIVE ALREADY. The
screenshot rule came on 2026-11-26 and the same-trunk rule on 2026-12-17;
nobody ran either over the pages, and 18 photographs sat there wrong. So every
photo rule is a row in data/photo-checks.json with the day it was run over all
live photographs (`swept`), and preflight refuses a row without one.

The fingerprint is a difference hash of 16 by 16: the same picture differs by
0 to 7 of 256, the nearest pair of different pictures on 2026-12-18 by 61, so
40 is well clear of both. The bands need two opposite edges: plain sky along
the top alone is ordinary.
"""
import glob
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

LEDGER = os.path.join(ROOT, "data", "photo-checks.json")
CACHE = os.path.join(ROOT, "out", "tmp", "photo-fingerprints.json")
TWIN = 40          # of 256 bits
FLAT = 2.2         # a row whose colours vary less than this is a band
BAR = 0.015        # the share of the side a band must cover, on both edges


MIN_SHARP = 14     # sharpness(); of 2,023 live readers' photographs six lay under it
MIN_EDGE = 300     # pixels on the long edge; under it a page can only show blocks
FAR_M = 1000       # metres between the photograph's place and our pin


class NeedsALook(ValueError):
    """A photograph that may not be written until somebody looked."""


def _open(src):
    from PIL import Image, ImageOps
    im = Image.open(src)
    im.draft("RGB", (500, 500))
    return ImageOps.exif_transpose(im).convert("RGB")


def bars(src):
    """(top, bottom, left, right) shares of the picture that are plain bands,
    or None when no two opposite edges both carry one."""
    from PIL import Image, ImageStat
    im = src if hasattr(src, "size") else _open(src)
    def run(m):
        w, h = m.size
        def flat(y):
            return max(ImageStat.Stat(m.crop((2, y, w - 2, y + 1))).stddev) < FLAT
        a = next((y for y in range(h) if not flat(y)), h)
        b = next((y for y in range(h) if not flat(h - 1 - y)), h)
        return a / h, b / h
    top, bottom = run(im.resize((100, 200), Image.BILINEAR))
    if top >= 1:      # one plain colour: no photograph, and no bands either
        return None
    # Turned a quarter left: the right edge is on top now.
    right, left = run(im.rotate(90, expand=True).resize((100, 200), Image.BILINEAR))
    if min(top, bottom) >= BAR or min(left, right) >= BAR:
        return top, bottom, left, right
    # A home bar or an album's buttons break the band at the very edge (the
    # Fortingall screenshot, 2026-12-20, passed the reading above).
    r = photo_between_bands(im)
    if r:
        return r[1], 1 - r[3], r[0], 1 - r[2]
    return None


def photo_between_bands(im):
    """(left, top, right, bottom) of the photograph inside a screenshot, as
    shares, or None. Two opposite edges carry plain bands of one colour and the
    photograph is the longest stretch between them, so an album's buttons and
    thumbnails count as band. THE REFERENCE for the three places that ask the
    reader before sending (Hidde, 2026-12-20): site/src/lib/image-downsize-js.ts,
    ios Kit/ScreenshotBars.swift, android ui/ScreenshotBars.kt. Change it in all
    four; scripts/test_photo_checks.py compares their numbers."""
    from PIL import Image
    W, H = 100, 200

    def cut(m):
        px = m.resize((W, H), Image.BILINEAR).tobytes()
        flat, mean = [], []
        for y in range(H):
            line, means, worst = px[y * W * 3:(y + 1) * W * 3], [], 0
            for c in range(3):
                v = line[c + 6:-6:3]
                a = sum(v) / len(v)
                means.append(a)
                worst = max(worst, sum((x - a) ** 2 for x in v) / len(v))
            flat.append(worst < 1.5)
            mean.append(means)

        def apart(a, b):
            return max(abs(x - y) for x, y in zip(a, b))
        t = next((i for i in range(12) if flat[i]), None)
        b = next((H - 1 - i for i in range(12) if flat[H - 1 - i]), None)
        if t is None or b is None or apart(mean[t], mean[b]) >= 10:
            return None
        first = last = start = run = bands = 0
        for y in range(H + 1):
            band = y < H and flat[y] and apart(mean[y], mean[t]) < 10
            bands += band
            if band or y == H:
                run += 1
                if run == 3 or y == H:
                    end = y - run + 1
                    if end - start > last - first:
                        first, last = start, end
            else:
                if run >= 3:
                    start = y
                run = 0
        if first < 5 or H - last < 5 or last - first < 40 or bands < 10:
            return None
        return (first + 1) / H, (last - 1) / H
    r = cut(im)
    if r:
        return 0, r[0], 1, r[1]
    r = cut(im.transpose(Image.TRANSPOSE))
    return (r[0], 0, r[1], 1) if r else None


def fingerprint(src):
    """256 bits that stay the same when a picture is resized or re-saved."""
    from PIL import Image
    im = src if hasattr(src, "size") else _open(src)
    g = im.convert("L").resize((17, 16), Image.BILINEAR).tobytes()
    v = 0
    for y in range(16):
        for x in range(16):
            v = v << 1 | (g[y * 17 + x] > g[y * 17 + x + 1])
    return v


def apart(a, b):
    return bin(a ^ b).count("1")


def ledger():
    try:
        with open(LEDGER, encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return {"rules": {}, "allowed": []}


def allowed(rule, *names):
    """The ledger row that lets one of these names (a file name, a sighting
    id, an extra's "<sid>-extra-<n>") through this rule, or None."""
    want = {os.path.splitext(os.path.basename(str(n)))[0].lower() for n in names if n}
    for r in ledger().get("allowed", []):
        if r.get("rule") == rule and r.get("photo", "").lower() in want:
            return r
    return None


def crop_of(text):
    """[left, top, right, bottom] in pixels from "0,308,738,1262"."""
    try:
        box = [int(x) for x in text.split(",")]
    except ValueError:
        box = []
    if len(box) != 4 or min(box) < 0 or box[2] - box[0] < 300 or box[3] - box[1] < 300:
        sys.exit("photo_checks: --crop left,top,right,bottom in pixels, at least 300 by 300")
    return box


def allow(rule, name, why, crop=None):
    import datetime
    doc = ledger()
    if rule not in ("bars", "twin", "far", "blurry") or len(why.strip()) < 12:
        sys.exit("photo_checks: --allow bars|twin|far|blurry <photo or sighting id> \"why, in a sentence\"")
    key = os.path.splitext(os.path.basename(name))[0]
    row = {"rule": rule, "photo": key, "why": why.strip(), "date": datetime.date.today().isoformat()}
    if crop:
        row["crop"] = crop_of(crop)
    doc.setdefault("allowed", []).append(row)
    with open(LEDGER, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print(f"photo_checks: {key} may pass the {rule} rule")
    return 0


def turn(name, degrees, why):
    """Record that a photograph lies on its side, and which way is up.

    Hidde, 2026-12-23, on the Brockwell Oak ("what I also see is that this
    picture is tilted. what does that mean?"): Android's in-app camera saved a
    phone held sideways as portrait, with no tag to undo it. The judge and the
    blind look both compared a tree lying down with one standing up, matched
    nothing, and held our own oak as another tree."""
    import datetime
    if str(degrees) not in ("90", "180", "270") or len(why.strip()) < 12:
        sys.exit("photo_checks: --turn <sighting id> 90|180|270 \"what shows it lies on its side\"")
    key = os.path.splitext(os.path.basename(name))[0].lower()
    doc = ledger()
    rows = [r for r in doc.get("allowed", []) if not (r.get("rule") == "turn" and r.get("photo", "").lower() == key)]
    rows.append({"rule": "turn", "photo": key, "why": why.strip(),
                 "date": datetime.date.today().isoformat(), "clockwise": int(degrees)})
    doc["allowed"] = rows
    with open(LEDGER, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print(f"photo_checks: {key} is turned {degrees} degrees clockwise from here on; run --compare again")
    return 0


def upright(im, *names):
    """The picture the right way up: the file's own tag, then a recorded turn."""
    from PIL import ImageOps
    im = ImageOps.exif_transpose(im)
    row = allowed("turn", *names)
    return im.rotate(-row["clockwise"], expand=True) if row else im


def live(cities=None, photos=None):
    """Every photograph shown on a page that we hold a copy of."""
    cities = cities or os.path.join(ROOT, "data", "cities")
    photos = photos or os.path.join(ROOT, "site", "public", "photos")
    try:
        with open(os.path.join(ROOT, "data", "photo-manifest.json"), encoding="utf-8") as fh:
            man = json.load(fh)["photos"]
    except FileNotFoundError:
        man = {}
    out = []
    for path in sorted(glob.glob(os.path.join(cities, "*.json"))):
        slug = os.path.basename(path)[:-5]
        with open(path, encoding="utf-8") as fh:
            trees = json.load(fh).get("trees", [])
        for t in trees:
            for n, b in enumerate([t.get("photo") or {}] + list(t.get("photos") or [])):
                url = (b or {}).get("url")
                if not url or b.get("status") not in (None, "approved", "found_needs_check"):
                    continue
                f = os.path.join(photos, url.rsplit("/", 1)[-1])
                if "/photos/" not in url or url in man or not os.path.exists(f):
                    f = next((p for p in (os.path.join(photos, f"{man[url]['base']}-{w}.jpg")
                                          for w in sorted(man[url].get("widths", [])) if w >= 250)
                              if os.path.exists(p)), None) if url in man else None
                if f:
                    # Sharpness is read from the full file: a thumbnail of a blurred picture is sharp.
                    full = os.path.join(photos, url.rsplit("/", 1)[-1])
                    out.append({"city": slug, "id": t.get("id"), "n": n, "file": f, "url": url,
                                "full": full if "/photos/" in url and os.path.exists(full) else f,
                                "reader": b.get("source") == "contributor", "sid": b.get("sighting_id")})
    return out


def _cached():
    try:
        with open(CACHE, encoding="utf-8") as fh:
            return json.load(fh)
    except (FileNotFoundError, ValueError):
        return {}


def measured(rows):
    """The same rows with `print` (fingerprint) and, for a reader's, `bars`.
    Kept beside the file's size, so a second run takes no time."""
    known, new = _cached(), {}
    def one(r):
        st = os.stat(r["file"])
        key = f"{os.path.basename(r['file'])}:{st.st_size}:{int(r['reader'])}:s2"
        if len(known.get(key) or ()) < 3:
            try:
                im = _open(r["file"])
                new[key] = [format(fingerprint(im), "x"), bars(im) if r["reader"] else None,
                            sharpness(r.get("full") or im) if r["reader"] else None]
            except OSError:
                return None
        v = new.get(key) or known[key]
        return dict(r, print=int(v[0], 16), bars=v[1], sharp=v[2])
    with ThreadPoolExecutor(os.cpu_count() or 4) as ex:
        out = [r for r in ex.map(one, rows) if r]
    if new:
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        tmp = f"{CACHE}.{os.getpid()}"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(dict(known, **new), fh)
        os.replace(tmp, CACHE)
    return out


def bar_problem(src, *names):
    """Why this file may not go up as it was sent, or None."""
    b = bars(src)
    if not b or allowed("bars", src if isinstance(src, str) else None, *names):
        return None
    where = "above and below" if min(b[0], b[1]) >= BAR else "on both sides of"
    return (f"plain bands {where} it: a screenshot. Look at it. Hold it "
            "(doubt_photo, scripts/hold_reply.py) only when something shows it is somebody else's (a name, "
            "likes, another app or site, text or a watermark, found online). Otherwise cut it out: "
            "photo_checks.py --allow bars <sighting id> \"what is round it\" [--crop left,top,right,bottom]")


def sent_by(user, sid):
    """[(label, city/tree or None, file)] of everything else this reader sent
    that is on this machine, from the leads and the queue."""
    if not user:
        return []
    import people
    me = user if people.is_ref(user) else people.ref(user)
    out = []
    done = _json("data", "sightings-processed.json").get("done", {})
    rows = [(x, None) for x in _json("data", "leads", "_sightings.json").get("leads", [])]
    rows += [(x, f"{x.get('city_slug')}/{x.get('tree_id')}") for x in _json("data", "sighting-queue.json").get("queue", [])]
    for x, tree in rows:
        who, other = x.get("user_id"), x.get("sighting_id")
        if not who or not other or other.lower() == sid.lower():
            continue
        if (who if people.is_ref(who) else people.ref(who)) != me:
            continue
        d = done.get(other) or {}
        tree = x.get("published_as") or (f"{d['city_slug']}/{d['tree_id']}" if d.get("city_slug") else tree)
        for f in glob.glob(os.path.join(ROOT, "out", "sightings", f"{other}*.jpg")):
            out.append((f"their other sending {other[:8]}", tree, f))
    return out


def _json(*parts):
    try:
        with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return {}


def twin_problem(src, city, tree_id, sid="", user=None, names=(), rows=None):
    """Why this picture may not go on this tree, or None: another tree already
    shows it, or the same reader sent it for another tree."""
    if allowed("twin", src, sid, *names):
        return None
    mine = fingerprint(src)
    here = f"{city}/{tree_id}"
    for r in (rows if rows is not None else measured(live())):
        if f"{r['city']}/{r['id']}" != here and apart(mine, r["print"]) <= TWIN:
            return _twin_words(f"{r['city']}/{r['id']}", r["file"])
    for label, tree, f in sent_by(user, (sid or "").split("-extra-")[0]):
        if tree == here:
            continue
        try:
            same = apart(mine, fingerprint(f)) <= TWIN
        except OSError:
            continue
        if same:
            return _twin_words(f"{label} ({tree or 'a tree still waiting'})", f)
    return None


def _twin_words(where, f):
    return (f"the same picture is at {where}: {os.path.relpath(f, ROOT)}. One of the two is the wrong tree: look "
            "at both, put it on the right one only (the other: other_tree), or when both may show it: "
            "photo_checks.py --allow twin <sighting id> \"why\"")


def metres(a_lat, a_lon, b_lat, b_lon):
    import math
    return math.hypot(a_lat - b_lat, (a_lon - b_lon) * math.cos(math.radians(a_lat))) * 111320


def far_problem(city, tree_id, fix, sid=""):
    """Why a photograph taken at `fix` (lat, lon) may not go on this tree, or None."""
    if not fix or None in fix or allowed("far", sid):
        return None
    t = next((t for t in _json("data", "cities", f"{city}.json").get("trees", []) if t.get("id") == tree_id), {})
    loc = t.get("location") or {}
    if loc.get("latitude") is None or loc.get("longitude") is None:
        return None
    d = metres(loc["latitude"], loc["longitude"], *fix)
    return None if d <= FAR_M else _far_words(d)


def _far_words(d):
    return (f"it was taken {d / 1000:.1f} km from our pin. Look whether this is our tree at all: another tree is "
            "a tree of its own (other_tree); our tree with a wrong place in the file or a wrong pin: "
            "photo_checks.py --allow far <sighting id> \"what in the picture shows it\"")


def far_live():
    """[(city, tree id, n, sighting id, metres)] of live photographs taken far from their pin."""
    done, out = _json("data", "sightings-processed.json").get("done", {}), []
    for path in sorted(glob.glob(os.path.join(ROOT, "data", "cities", "*.json"))):
        with open(path, encoding="utf-8") as fh:
            trees = json.load(fh).get("trees", [])
        for t in trees:
            loc = t.get("location") or {}
            for n, b in enumerate([t.get("photo") or {}] + list(t.get("photos") or [])):
                d = done.get((b or {}).get("sighting_id") or "") or {}
                if d.get("lat") is None or d.get("lon") is None or loc.get("latitude") is None or not b.get("url"):
                    continue
                m = metres(loc["latitude"], loc["longitude"], d["lat"], d["lon"])
                if m > FAR_M and not allowed("far", b["sighting_id"]):
                    out.append((os.path.basename(path)[:-5], t["id"], n, b["sighting_id"], m))
    return out


def small_problem(src, *names):
    """Why this file is too small for any page, or None."""
    import photo_size
    size = src.size if hasattr(src, "size") else photo_size.size(src)
    if not size or max(size) >= MIN_EDGE or allowed("small", src if isinstance(src, str) else None, *names):
        return None
    return (f"too small for the website ({size[0]} by {size[1]} pixels, the long edge needs {MIN_EDGE}). Leave the "
            "photograph off (`photo_unused` too_small on a new tree's lead); the tree itself is judged as usual")


def small_live(cities=None):
    """[(city, tree id, n, width, height)] of live photographs too small for a
    page. Read from the recorded size: the copy on disk may be a thumbnail."""
    out = []
    for path in sorted(glob.glob(os.path.join(cities or os.path.join(ROOT, "data", "cities"), "*.json"))):
        with open(path, encoding="utf-8") as fh:
            trees = json.load(fh).get("trees", [])
        for t in trees:
            for n, b in enumerate([t.get("photo") or {}] + list(t.get("photos") or [])):
                w, h = (b or {}).get("width"), (b or {}).get("height")
                if not (w and h and b.get("url")) or max(w, h) >= MIN_EDGE:
                    continue
                if b.get("status") in (None, "approved") and not allowed("small", b["url"], b.get("sighting_id")):
                    out.append((os.path.basename(path)[:-5], t.get("id"), n, w, h))
    return out


def sharpness(src):
    """How sharp the sharpest tenth of a photograph is, at 1,200 pixels: the
    mean edge strength per block of 48, 90th percentile. The Boller Oak's
    blown-up thumbnail has 10. Pillow only: the build servers have no numpy."""
    from PIL import Image, ImageFilter
    # Never _open(): it shrinks the file first, and a shrunk blur looks sharp.
    im = (src if hasattr(src, "size") else Image.open(src)).convert("L")
    if max(im.size) > 1200:
        im.thumbnail((1200, 1200), Image.LANCZOS)
    edges = im.filter(ImageFilter.Kernel((3, 3), (0, -1, 0, -1, 4, -1, 0, -1, 0), scale=1, offset=128))
    blocks = sorted(edges.point([min(255, abs(v - 128) * 4) for v in range(256)]).reduce(48).getdata())
    return blocks[int(len(blocks) * 0.9)] / 4


def blurry_problem(src, *names):
    """Why this file waits for a look because nothing in it is sharp, or None."""
    if allowed("blurry", src if isinstance(src, str) else None, *names):
        return None
    s = sharpness(src)
    if s >= MIN_SHARP:
        return None
    return (f"nothing in it is sharp (sharpness {s:.0f}, it needs {MIN_SHARP}). Look at it at full size: "
            "blurred or a blown-up thumbnail stays off the page (`photo_unused` too_blurry on a new tree's lead, and "
            "a draft asks for the original); the tree itself is judged as usual. A good photograph that is soft by "
            "nature (mist, dusk, blossom): photo_checks.py --allow blurry <sighting id> \"why\"")


def problem(src, city, tree_id, sid="", user=None, names=(), rows=None, fix=None):
    return (small_problem(src, sid, *names)
            or blurry_problem(src, sid, *names)
            or bar_problem(src, sid, *names)
            or far_problem(city, tree_id, fix, sid)
            or twin_problem(src, city, tree_id, sid, user, names, rows))


def live_problems(rows=None):
    """Both rules over everything that is on a page, and the rules nobody ran
    over the pages yet. Each line starts with the place, so one faulty place
    is held and the site goes on (hold_places.py)."""
    rows = measured(live()) if rows is None else rows
    out = []
    for r in rows:
        if r.get("bars") and not allowed("bars", r["file"], r["url"], r["sid"]):
            out.append(f"{r['city']}/{r['id']}: photograph {r['n']} ({os.path.basename(r['file'])}) has plain "
                       "bands along two edges, a screenshot by our rule. Take it off and ask its maker, or "
                       "photo_checks.py --allow bars")
    for r in rows:
        if r.get("sharp") is not None and r["sharp"] < MIN_SHARP and not allowed("blurry", r["file"], r["url"], r["sid"]):
            out.append(f"{r['city']}/{r['id']}: photograph {r['n']} ({os.path.basename(r['file'])}) has nothing sharp "
                       f"in it ({r['sharp']:.0f} of {MIN_SHARP}). Look: take it off, or photo_checks.py --allow blurry")
    for i, a in enumerate(rows):
        for b in rows[i + 1:]:
            if apart(a["print"], b["print"]) > TWIN or (a["city"], a["id"]) == (b["city"], b["id"]):
                continue
            if allowed("twin", a["file"], a["url"], a["sid"], b["file"], b["url"], b["sid"]):
                continue
            out.append(f"{a['city']}/{a['id']}: photograph {a['n']} is the same picture as {b['city']}/{b['id']} "
                       f"photograph {b['n']} ({os.path.basename(a['file'])}, {os.path.basename(b['file'])}). One "
                       "page shows the wrong tree: look, and take it off that one")
    for city, tid, n, sid, m in far_live():
        out.append(f"{city}/{tid}: photograph {n} ({sid[:8]}): {_far_words(m)}")
    for city, tid, n, w, h in small_live():
        out.append(f"{city}/{tid}: photograph {n} is {w} by {h} pixels, too small for the website (the long edge "
                   f"needs {MIN_EDGE}). Take it off")
    for name, r in ledger().get("rules", {}).items():
        if not r.get("swept"):
            out.append(f"data/photo-checks.json: the photo rule '{name}' was never run over the photographs that "
                       "are live. Run it once, fix what it finds, write the day in `swept`")
    return out


def main(argv):
    if argv[:1] == ["--turn"] and len(argv) == 4:
        return turn(argv[1], argv[2], argv[3])
    if argv[:1] == ["--allow"] and len(argv) == 4:
        return allow(argv[1], argv[2], argv[3])
    if argv[:1] == ["--allow"] and len(argv) == 6 and argv[4] == "--crop" and argv[1] == "bars":
        return allow(argv[1], argv[2], argv[3], argv[5])
    if argv[:1] == ["--file"] and argv[1:]:
        for f in argv[1:]:
            b = bars(f)
            print(f"{f}: " + ("bands " + ", ".join(f"{x:.1%}" for x in b) if b else "no bands"))
        return 0
    if argv[:1] == ["--live"]:
        rows = measured(live())
        hits = live_problems(rows)
        for line in hits:
            print("  " + line)
        print(f"photo_checks: {len(rows)} live photographs, {len(hits)} to look at")
        return 1 if hits else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
