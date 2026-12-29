#!/usr/bin/env python3
"""Put a reader's photograph on the tree's page, once a viewing pass said yes.

The judgement is not here. A viewing pass (the photo-judge agent) looks at
each file in data/sighting-queue.json and returns verdicts; this applies
them, one process, one file at a time, the way photo_verdicts.py does for the
Commons queue and for the same reason: several passes writing the same files
lose each other's work.

    python3 scripts/sightings_publish.py verdicts.json [more.json] [--send]
    python3 scripts/sightings_publish.py --vouched [--send]
    python3 scripts/sightings_publish.py --pins    (only the pin catch-up below)
    python3 scripts/sightings_publish.py --compare [sighting id ...]   (sheets to look at first)

THE SAME TRUNK AS THE PHOTOGRAPHS ALREADY ON THE PAGE (Hidde, 2026-12-16: "are
you sure its the same tree the pictures dont seem to match"). A slim upright
tree beside the Proviantgarden mulberry in Copenhagen went live as the
mulberry, a low sprawling tree on props, because it stood 10 m from our pin and
nobody laid the two photographs side by side. Distance says which trees are
near, never which tree this is. So for a tree that has photographs, --compare
writes one sheet per waiting photograph (the reader's, then each on the page)
to out/tmp/compare/, and the verdict must also carry:
  compared_with   the file names the sheet printed, all of them
  same_tree_seen  trunk, habit, height and setting, new against old
  same_tree       yes, no or cannot_tell
"no" is refused: that is other_tree, or a hold with the question. "cannot_tell"
(night, a crowd, a leaf or sign close-up) goes in the gallery, never the lead.

THE SETTING IS NOT THE TREE (Hidde, 2026-12-17, the Osage oranges by Central
Park West: "volgens mij heb je weer eens niet dezelfde bomen bij elkaar gezet").
A stand of trees seen from the meadow and a lone crooked trunk below the wall
went up as one tree on "the same low stone wall with the brick towers behind",
a wall four kilometres long, by the judge that wanted it to fit. So:
  anchor           {feature, in_new, in_old}: one thing about the tree itself
                   (a fork, a lean, a scar, a limb) and where it is in each
                   photograph; a wall, building or path alone is refused
  old_shows_one_tree  "no" when the page's photograph shows no one tree to
                   compare with: then nothing goes up, look at our lead first
  cannot_tell_why  close_up, night or crowd
NO REAL REASON FOR DOUBT, THEN IT GOES UP (Hidde, 2026-12-20): a trunk that
you or the blind look cannot match is no hold by itself. It holds only when a
look says two different trees, or the photograph's own GPS speaks against it
(against()). A "yes" still needs its anchor, and a BLIND LOOK: --compare also writes
out/tmp/compare/blind/<code>.jpg (A the new one, B1.. the page's, no names),
which goes to the trunk-blind agent (.claude/agents/trunk-blind.md) and only
that file; it writes <code>.json beside it with its own same_tree and anchor
{feature, in_a, in_b}. Its "yes" is needed too: anything else is a hold.

A PHOTOGRAPH WE TOOK OFF STILL COUNTS (Hidde, 2026-12-16, the Ashcombe Sweet
Chestnut, the same day: one photograph in an open park, the other before a
house). The judge had held our own correct lead on the reader's word, so this
check found no photograph left to compare and let a different tree through. A
held lead and the one in photo_replaced are now on the sheet too. When the new
photograph shows another tree than one of those, it only goes up with:
  ours_was_wrong  {"why": what shows our photograph was the wrong tree,
                   "sources": [at least one http link, not the reader's word]}
Without that evidence it is other_tree, and our photograph goes back.

PINS (2026-10-05): every accepted photograph moves its tree's pin to the
photograph's GPS fix when our pin says approximate; see move_pin().

Input: a JSON array of {sighting_id, verdict, reason, species_seen,
species_match, description_seen, description_match}, verdict one of
approve, add, strip, hold, reject, other_tree. OTHER_TREE (2026-11-17) is a
photograph of a different tree than the one it was sent for: it becomes a
lead in data/leads/_sightings.json, judged as a new tree (to_lead()); reject
is only for no tree, a duplicate, or a bad frame. STRIP (2026-11-15) puts a photograph that
belongs on the page but must not lead it (the tree's sign, a close-up of bark
or leaves) behind the lead in the gallery: never reject a reader's photo of
the tree's own sign.

WHO CHECKS: the viewing pass, never the reader (Hidde, 2026-09-11: "i dont
want the user to input the species though they can if they want... i want
you to check the specie if it matches before you put it live. also you
should sort of judge if it matches the description"). A reader may name a
species in the app and it arrives as a hint; nothing requires it. Both
checks below are made against OUR record of the tree, which the queue
carries as tree_species, recognise, tree_girth_cm, tree_height_m
and story.

THE PHOTOGRAPH MUST FIT THE DESCRIPTION, as well as the species. A big
camphor is still the wrong photograph for "the oldest and largest tree in
the park" if the one in frame is a modest one beside a path. So an approval
also says what in the photograph matches what we wrote (`description_seen`:
the size, the shape, the setting, the thing the recognition line points at)
and `description_match`: yes, no, unsure. Only "yes" publishes.

THE SPECIES IS COMPARED BEFORE ANYTHING SHIPS (Hidde, 2026-09-11: "heb je
soort vergelijker als vaste stap ingebouwd"). An approval must say what the
viewing pass SAW in the photograph (`species_seen`: leaf, bark, crown, in a
few words) and whether that matches the tree's recorded species
(`species_match`: yes, no, unsure). Only "yes" publishes. The case that made
it a gate rather than a habit: on 2026-09-11 a night run approved a photograph
for the Sudajii of Omiya Gate whose pale, smooth trunk is not a Castanopsis,
because it judged light and composition and never asked what tree it was
looking at. A reader picks from a list of nearby trees, and picking the wrong
one is the ordinary mistake, not a rare one. An approval missing either
field is refused and stays in the queue. Every verdict is recorded in
data/sightings-processed.json so a photograph is never judged twice; a hold
is a verdict too (two similar trees stand nearby, the picture cannot settle
which), and stays a hold until somebody knows more.

The verdicts are approve, add, hold and reject. ADD (2026-09-12) publishes the
photograph BESIDE the one the tree already has rather than in place of it, for
the case the other two get wrong: a good picture of a tree that already has a
good picture, answering a different question. A wide shot says where a tree
stands and a close-up says what it is, and until trees could carry more than
one the only ways to handle the second were to displace the first or to throw
it away. It takes the same two checks an approval does, because an extra ships
on a page exactly as the lead does.

An approval does five things, in this order, and stops at the first that
fails:
  1. Opens the file, applies the phone's EXIF orientation to the PIXELS and
     drops the tag (qa.py refuses a self-hosted file with orientation != 1,
     because a browser would turn the tree on its side), resizes to LONG on
     the long edge, writes site/public/photos/<tree_id>-<slug>.jpg.
  2. Writes the tree's photo block: our own url, a gift licence in the form
     images.ts already prints as a name alone, the DISPLAY NAME as the credit
     (never the email), width and height (the app feed refuses a null), and
     source "contributor" with contributor_user_id, both, because preflight
     refuses one without the other and photo_takedown.py keeps the deletion
     promise through that id.
  3. Removes the vendored copies of the photograph it replaces, so qa's
     orphan check does not find dead weight in site/public/photos.
  4. Records the outcome.
  5. Writes the reader a short mail, through mailcheck, saying the photograph
     is on the page and asking for the next tree. DRY unless --send; the
     night run passes --send with the outreach credentials it already holds.

Needs Pillow for step 1 (pip install pillow; the night run installs it).
Needs SUPABASE_SERVICE_KEY to resolve the reader's address for step 5, and
the OUTREACH_* credentials to send; absent either, the mail is printed.
"""
import datetime
import glob
import json
import os
import re
import unicodedata
import smtplib
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import people  # noqa: E402  account ids as codes in public files (2026-10-19)
import ask_hidde  # noqa: E402
import photo_checks  # noqa: E402
import ours  # noqa: E402
import season_seen as seasons_seen  # noqa: E402  what a photo shows (2026-12-08)

import mailer
from email.message import EmailMessage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
QUEUE = os.path.join(ROOT, "data", "sighting-queue.json")
PROCESSED = os.path.join(ROOT, "data", "sightings-processed.json")
LEADS = os.path.join(ROOT, "data", "leads", "_sightings.json")


def _coded(path):
    if not path:
        return path
    head, sep, tail = str(path).partition("/")
    if not sep or people.is_ref(head):
        return path
    return people.ref(head) + "/" + tail


def to_lead(entry, reason, today):
    """OTHER_TREE (Hidde, 2026-11-17: "1 route"): a photograph sent for one of
    our trees that shows a different tree is a reader's tree of its own, not a
    reject (CLAUDE.md, plm_006). It joins data/leads/_sightings.json as a
    waiting lead, so the reader judge decides it under the closed list like
    any tree a reader adds. Returns False when it is a lead already."""
    doc = load(LEADS, {"leads": []})
    if any(l.get("sighting_id") == entry["sighting_id"] for l in doc.get("leads", [])):
        return False
    doc.setdefault("leads", []).append({
        "sighting_id": entry["sighting_id"], "user_id": entry.get("user_id"),
        "mine": bool(entry.get("mine")), "name": "", "species": entry.get("species"),
        "age": None, "girth_cm": entry.get("girth_cm"), "girth_hugs": entry.get("girth_hugs"),
        "note": entry.get("note") or "",
        "latitude": entry.get("latitude"), "longitude": entry.get("longitude"),
        "near": entry.get("city"), "location_kind": entry.get("location_kind"),
        # Coded: the queue carries the raw storage path, whose first part is
        # the account id, and this file is public (qa's reader-traces check
        # stopped the push on four of these, 2026-11-17).
        "photo": _coded(entry.get("photo_path")), "sign_photo": _coded(entry.get("sign_path")),
        "sign_file": entry.get("sign_file"), "extra_files": entry.get("extra_files") or [],
        "nearest_published_m": entry.get("distance_m"),
        "sent_for": entry.get("tree_id"),
        "status": "lead",
        "why": ("sent as a photograph of %s, but it shows a different tree (%s), so it "
                "matches no tree we map: judge it as a new tree." % (entry.get("tree_id"), reason[:200])),
        "seen": today,
    })
    save(LEADS, doc)
    return True
MANIFEST = os.path.join(ROOT, "data", "photo-manifest.json")
PHOTOS = os.path.join(ROOT, "site", "public", "photos")
SENT_PATH = os.path.join(ROOT, "data", "outreach-sent.json")
BASE_URL = "https://ancienttrees.app"
LONG = 1600
FALLBACK_NAME = "a reader of Ancient Trees"
# A reader's fix further than this from our own approximate pin is not taken
# on trust: either the pin is badly wrong or the reader picked the wrong tree,
# and telling those apart needs somebody to look. Printed, never applied.
READER_PIN_MAX_M = 300


# NO LEAD IS SPELT "none" BY THE QUEUE (2026-10-09). sightings_inbox.py's
# tree_index() writes photo_status "none" for a tree whose photo block carries
# no url, and this file tested current_photo against (None, "", "missing"),
# so a vouched photograph for a tree with NO picture at all was judged to
# have one and went in as an extra. That is how Hidde's overrule on the City
# Hall Maple (2026-10-05) ran and still left rey_003 reading "missing": the
# photograph sat in photos[] under a lead that did not exist. One test, read
# by the vouched path and by the inbox's ranking.
# A `held` lead is not shown (showable() in site/src/lib/images.ts), so the
# page is photo-less and the strip's first picture becomes the hero: live first
# put a reader's unlooked-at photograph at the top of Bilbao's bil_001 that way
# (2026-11-16), and the judge offered `add` where `approve` was meant.
NO_LEAD = (None, "", "missing", "none", "held")


def has_lead(status):
    return status not in NO_LEAD


def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")
    return s or "tree"


def load(path, default):
    try:
        return json.load(open(path, encoding="utf-8"))
    except Exception:
        return default


def save(path, doc, indent=1):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=indent)
        fh.write("\n")


def credit_name(display_name):
    name = (display_name or "").strip()
    return name if name else FALLBACK_NAME


def photo_block(entry, width, height, reason, today, fname=None, season_seen=None, people_subject=False,
                sign_subject=False, people_shown=False, tree_small=False):
    """The photo dict the tree gets. Pure, so it can be tested without a file."""
    # NO NAME ON IT (Hidde, 2026-09-04: "laten we niet mensen hun naam noemen,
    # laten we alleen hun fotos gebruiken als ze goed zijn, het kan mensen
    # afschrikken als hun naam erbij staat"). This retires the credit half of
    # the 2026-09-02 decision, and it moves in the same direction as the rule
    # that has stood since 2026-08-11: a person who sends us something is not
    # published. A named photographer who ASKED to be credited is a different
    # case and keeps their name (images.ts, isAGift): they were written to,
    # they answered, and the name is the whole of what they get.
    #
    # The account id stays, because the takedown sweep needs it and it is not
    # a name.
    # THE URL FOLLOWS THE FILE (2026-10-02). An extra is written to disk under a
    # name carrying the sighting id so it cannot overwrite the lead, and this
    # block used to rebuild the url from the stem alone, so the extra's url was
    # the lead's url, apply_to_city's duplicate check dropped it, and the file
    # sat in site/public/photos with nothing pointing at it until QA failed
    # the deploy and a run deleted it. That lost the Paris Turkey Oak close-up
    # a reader sent on 2026-10-01, the first add verdict ever applied.
    fname = fname or f"{entry['tree_id']}-{slugify(entry['tree_name'])}.jpg"
    return {
        "url": f"{BASE_URL}/photos/{fname}",
        "license": "Provided by a reader through the Ancient Trees app, all rights reserved",
        "attribution": None,
        "status": "approved",
        "width": width,
        "height": height,
        # The month it was taken, so the tree page files it under its season
        # (site/src/lib/seasons.ts; Hidde, 2026-10-31). From taken_at, which
        # the app reads from the file's own date for a photo chosen from the
        # library, so last winter's picture counts for winter.
        **({"taken_month": int(entry["taken_at"][5:7])}
           if re.match(r"\d{4}-\d{2}", entry.get("taken_at") or "") else {}),
        # What the photograph shows (snow, bare, blossom, fresh_leaf, green,
        # turning), from the verdict: it files the photo by season before its
        # month does (scripts/season_seen.py; Hidde, 2026-12-08).
        **({"season_seen": season_seen} if season_seen else {}),
        # People posing in front of the tree are the subject: a stand-in lead
        # on a page with nothing else, never the lead beside a photograph of
        # the tree itself, never on the feed (Hidde, 2026-12-10).
        **({"people_subject": True} if people_subject else {}),
        # A sign, plaque or label is the subject: the same, and the Feed shows
        # another frame of the send or nothing (Hidde, 2026-12-18).
        **({"sign_subject": True} if sign_subject else {}),
        # Somebody you notice stands in it: stays in the Feed, but never leads
        # over a photograph of the tree without people (Hidde, 2026-12-24).
        **({"people_shown": True} if people_shown else {}),
        # The tree stands small or half hidden and something else fills the
        # frame: never leads, and the Feed takes any other photograph of the
        # visit first (Hidde, 2026-12-28, the Old Jarrah behind a car park).
        **({"tree_small": True} if tree_small else {}),
        "source": "contributor",
        "contributor_user_id": people.ref(entry["user_id"]),
        "sighting_id": entry["sighting_id"],
        "note": (f"Photographed by a reader and sent through the app "
                 f"({(entry.get('taken_at') or '')[:10] or 'date unknown'}); a viewing pass "
                 f"approved it on {today}: {reason.strip() or 'meets the Cadiz standard'}. "
                 f"Not an open licence: ask before reuse elsewhere. No name is printed "
                 f"beside it (2026-09-04). Comes off the page when the account is "
                 f"deleted (scripts/photo_takedown.py)."),
    }


def trim_black(im, dark=6, share=0.97, keep=0.4):
    """The black bars around a screenshot of a photograph, cut off.

    Some readers send a phone screenshot of a picture in their Photos app, so
    the file carries black bars above and below it (Hidde, 2026-11-19: "hoe
    komen die zwarte balken hier", the Fortingall yew and Reelig Glen on
    /visitors). A row or column counts as bar when nearly all of it is near
    black (the home indicator's thin line does not save it). Never cuts more
    than leaves `keep` of the picture: a night photograph stays whole.
    """
    g = im.convert("L")
    w, h = g.size
    px = g.load()
    def bar_row(y):
        xs = range(0, w, max(1, w // 200))
        return sum(px[x, y] < dark for x in xs) >= share * len(xs)
    def bar_col(x):
        ys = range(0, h, max(1, h // 200))
        return sum(px[x, y] < dark for y in ys) >= share * len(ys)
    def edge(n, is_bar, step):
        # How far the bar reaches in from one edge: a thin run that is not bar
        # (the home indicator, a status-bar clock) is stepped over when bar
        # goes on beyond it, up to 3 percent of the side.
        start = 0 if step > 0 else n - 1
        gap = max(2, n * 3 // 100)
        reach, miss, i = 0, 0, start
        while 0 <= i < n:
            if is_bar(i):
                reach = abs(i - start) + 1
                miss = 0
            else:
                miss += 1
                if miss > gap:
                    break
            i += step
        return reach
    top = edge(h, bar_row, 1)
    bot = h - edge(h, bar_row, -1)
    left = edge(w, bar_col, 1)
    right = w - edge(w, bar_col, -1)
    if top >= bot or left >= right:
        return im
    # Where a bar was cut, a few more rows: the JPEG edge between bar and
    # picture is dark grey, not black, and would stay as a thin line.
    pad_y, pad_x = max(3, h // 200), max(3, w // 200)
    if top: top += pad_y
    if bot < h: bot -= pad_y
    if left: left += pad_x
    if right < w: right -= pad_x
    if (top, bot, left, right) == (0, h, 0, w):
        return im
    if (bot - top) * (right - left) < keep * w * h:
        return im
    return im.crop((left, top, right, bot))


def trim_bands(im, keep=0.4):
    """Plain bands of any colour on two opposite edges, cut off. Only reached
    once a judge let them through (write_image refuses the file until then)."""
    found = photo_checks.bars(im)
    if not found:
        return im
    w, h = im.size
    top, bottom, left, right = (x + 0.01 if x >= photo_checks.BAR else 0 for x in found)
    if min(found[0], found[1]) < photo_checks.BAR:
        top = bottom = 0
    if min(found[2], found[3]) < photo_checks.BAR:
        left = right = 0
    if (1 - top - bottom) * (1 - left - right) < keep:
        return im
    return im.crop((round(left * w), round(top * h), round(w - right * w), round(h - bottom * h)))


def write_image(src, dest):
    """The reader's file, upright and at page size. Refuses one too
    small for a page or with plain bands (photo_checks.NeedsALook): every route to a page goes through here,
    a script written for one night included (2026-12-18, Tilaran)."""
    problem = (photo_checks.small_problem(src, dest) or photo_checks.blurry_problem(src, dest)
               or photo_checks.bar_problem(src, dest))
    if problem:
        raise photo_checks.NeedsALook(problem)
    try:
        from PIL import Image
    except ImportError:
        raise RuntimeError(
            "Pillow is not installed, and a reader's photograph must be rotated "
            "upright before it ships (qa refuses a self-hosted file whose EXIF "
            "tag would turn it again). Run: pip install pillow")
    im = photo_checks.upright(Image.open(src), src)
    if im.mode not in ("RGB",):
        im = im.convert("RGB")
    # The phone's album round the photograph (its buttons, its row of
    # thumbnails) is no plain band: the judge who looked gives the box
    # (photo_checks.py --allow bars ... --crop; the King Oak, 2026-12-21).
    row = photo_checks.allowed("bars", src, dest)
    if row and row.get("crop"):
        im = im.crop((*row["crop"][:2], min(row["crop"][2], im.width), min(row["crop"][3], im.height)))
    im = trim_bands(trim_black(im))
    w, h = im.size
    scale = LONG / max(w, h)
    if scale < 1:
        im = im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    im.save(dest, "JPEG", quality=86, optimize=True)  # no exif written: tag is gone
    return im.size


def url_still_used(url, cities_dir=None):
    """True when any tree still names this photograph (lead or strip).
    Called after apply_to_city() wrote the replacement, so only OTHER uses
    count: on 2026-11-28 the second olivastro (sar_002) took a reader's
    photograph and its old lead, a Commons file S'Ozzastru (sar_001) shares,
    lost its vendored copy from under sar_001."""
    needle = json.dumps(url)[1:-1]
    for path in glob.glob(os.path.join(cities_dir or os.path.join(ROOT, "data", "cities"), "*.json")):
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        if url not in text and needle not in text:
            continue
        # Shown, not merely mentioned: apply_to_city() has just written the old
        # url into photo_replaced, so a plain text search always said "still
        # used", the old copies stayed on disk and preflight stopped every
        # deploy (2026-12-16, lon_048).
        for t in json.loads(text).get("trees", []):
            if any((x or {}).get("url") == url for x in [t.get("photo")] + list(t.get("photos") or [])):
                return True
    return False


def drop_vendored(old_url):
    """Delete our vendored copies of the photograph being replaced, unless
    another tree still shows it."""
    if not old_url or url_still_used(old_url):
        return 0
    man = load(MANIFEST, {"photos": {}})
    rec = man.get("photos", {}).get(old_url)
    removed = 0
    if rec:
        for w in rec.get("widths", []):
            p = os.path.join(PHOTOS, f"{rec['base']}-{w}.jpg")
            if os.path.exists(p):
                os.remove(p)
                removed += 1
        del man["photos"][old_url]
        save(MANIFEST, man)
    elif "/photos/" in old_url and old_url.startswith(BASE_URL):
        p = os.path.join(PHOTOS, old_url.rsplit("/", 1)[-1])
        if os.path.exists(p):
            os.remove(p)
            removed += 1
    return removed


def _local_file(url):
    """Our own copy of a photograph on this site, or None."""
    name = (url or "").split("/photos/")[-1]
    path = os.path.join(PHOTOS, name)
    return path if "/photos/" in (url or "") and os.path.exists(path) else None


def same_picture(block, photos):
    """The url of a photograph on this tree that is the same file as `block`,
    byte for byte, or None.

    A reader who sends one photograph twice (a resend, a second tap) put it on
    the page twice under two names (Hidde, 2026-11-19, "double?", the Finer
    Holm Oak of Edinburgh Gardens and the Wishing Tree in Sydney), and the
    website's /visitors showed both. The second copy is never added.
    """
    import hashlib
    new = _local_file(block.get("url"))
    if not new:
        return None
    digest = hashlib.md5(open(new, "rb").read()).hexdigest()
    for x in photos:
        url = (x or {}).get("url")
        if not url or url == block.get("url"):
            continue
        f = _local_file(url)
        if f and hashlib.md5(open(f, "rb").read()).hexdigest() == digest:
            return url
    return None


def apply_to_city(entry, block, as_extra=False, as_strip=False):
    """Put the photograph on the tree, as the lead or beside it.

    AS_STRIP (2026-10-24, live first): appended to photos[] and nothing else;
    the lead is not touched. This is the knock's own move for a photograph
    nobody has looked at yet; the judge's `approve` later promotes it to the
    lead through the PROMOTION branch below, which takes it out of the strip.

    BESIDE THE ONE IT HAD (since 2026-10-23 as the lead, the old lead moving
    into the strip; see READER FIRST below). AS AN EXTRA (2026-09-12, when trees gained photos[]). The choice used to be
    replace or discard, and both are wrong for the ordinary case: a reader sends
    a good photograph of a tree that already has a good one, and the two answer
    different questions. The Camphor of Munakata Shrine is the worked example,
    a wide shot that shows where it stands and a close-up that shows what it is.
    Scarcity still governs which pictures are worth keeping; what changed is
    that keeping a second one no longer costs the first.
    """
    path = os.path.join(ROOT, "data", "cities", f"{entry['city_slug']}.json")
    city = json.load(open(path, encoding="utf-8"))
    old, promoted = None, []
    for t in city.get("trees", []):
        if t.get("id") == entry["tree_id"]:
            old = t.get("photo") or {}
            # Its own sighting's copies are the promotion's to tidy (below).
            twin = same_picture(block, [x for x in [old] + list(t.get("photos") or [])
                                        if (x or {}).get("sighting_id") != entry["sighting_id"]])
            if twin:
                print(f"sightings publish: {entry['sighting_id']} is the same picture as {twin}, not added again")
                drop_vendored(block["url"])
                return None
            if as_strip:
                extras = t.setdefault("photos", [])
                urls = {(x or {}).get("url") for x in extras} | {old.get("url")}
                if block["url"] not in urls:
                    extras.append(block)
                break
            if as_extra:
                extras = t.setdefault("photos", [])
                # preflight refuses the same url twice, and an `add` verdict
                # applied on two nights would otherwise produce exactly that.
                urls = {(x or {}).get("url") for x in extras} | {old.get("url")}
                if block["url"] not in urls:
                    # READER FIRST (Hidde, 2026-10-23: "if google appreciates
                    # them as lead better then make them lead"): the reader's
                    # photograph leads, the one it had moves into the strip.
                    # unique_photo() in thin_pages.py reads the lead only.
                    if old.get("url"):
                        extras.insert(0, old)
                    t["photo"] = block
                break
            if old.get("url") and old.get("url") != block["url"]:
                t["photo_replaced"] = {k: old.get(k) for k in ("url", "license", "attribution", "status")}
            # PROMOTION (2026-10-09): the same photograph may already sit in
            # photos[] as an extra (the has_lead bug above put one there under
            # no lead at all). Becoming the lead takes it out of the strip,
            # and its separately named file with it, or the page would show
            # the picture twice.
            kept = []
            for x in t.get("photos") or []:
                if (x or {}).get("sighting_id") == entry["sighting_id"] or (x or {}).get("url") == block["url"]:
                    promoted.append(x.get("url"))
                else:
                    kept.append(x)
            if t.get("photos") is not None:
                if kept:
                    t["photos"] = kept
                else:
                    del t["photos"]
            t["photo"] = block
            break
    else:
        raise KeyError(f"{entry['tree_id']} not in {path}")
    save(path, city, indent=2)  # data/cities convention, see preflight's check_city_indent
    for url in promoted:
        if url and url != block["url"]:
            drop_vendored(url)
    # Nothing is replaced by an extra, so nothing may be un-vendored either.
    return None if (as_extra or as_strip) else (old or {}).get("url")


def metres(lat1, lon1, lat2, lon2):
    import math
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(a))


def move_pin(tree, lat, lon, sighting_id, taken_at, today):
    """The reader's GPS fix becomes the pin, when ours admits it is approximate.

    Hidde, 2026-10-05, on the Reykjavik reader whose three photographs stood
    11, 20 and 92 metres from our pins: "verbeter de pins en doe dit standaard
    vanaf nu". The rule itself is CLAUDE.md's of 2026-09-08: a reader's fix
    beats a pin of ours that says approximate, and never one that says
    confirmed. Our own field says which kind it is, so this is arithmetic.

    It runs only for a photograph a viewing pass (or Hidde) has already
    accepted as THIS tree, which is what turns a coordinate into evidence: the
    pin then marks a spot somebody stood and photographed the tree from. The
    fix is the photograph's own location (LibraryPicker reads it off the asset;
    the camera takes it at the shutter), not where the phone was at upload.

    Pure on the tree dict, so it can be tested without a file. Returns a line
    for the log, or None when nothing moved.
    """
    if lat is None or lon is None:
        return None
    if tree.get("location_precision") != "approximate":
        return None
    # THEIR OWN TREE, THEIR MOVE (2026-12-28, the Pitau Road pohutukawa): the
    # reader who added the tree dragged the pin from where they stood across
    # the road onto the trunk; this put it back on the camera's spot, in the
    # property next door, and they reported the pin wrong again. A tree the
    # same account added itself takes their move (BRIEF_READER_JUDGE.md).
    if (tree.get("pin_source") or {}).get("moved_by_adder"):
        return f"NOT MOVED {tree.get('id')}: the reader who added it moved the pin themselves"
    loc = tree.setdefault("location", {})
    if loc.get("latitude") is None or loc.get("longitude") is None:
        return None
    d = metres(loc["latitude"], loc["longitude"], lat, lon)
    # OUR OWN PIN ECHOED BACK (2026-11-16, Balete Park): a photograph with no
    # location of its own arrives carrying the coordinate of the tree the
    # reader picked, digit for digit. That is our approximate pin, not a fix,
    # and calling it confirmed would be faked precision.
    if d < 0.5:
        return f"NOT MOVED {tree.get('id')}: the reader's coordinate is our own pin, not a GPS fix"
    if d > READER_PIN_MAX_M:
        return (f"NOT MOVED {tree.get('id')}: the reader stood {round(d)} m from our pin, "
                f"over {READER_PIN_MAX_M} m; look before trusting it")
    loc["latitude"], loc["longitude"] = round(lat, 6), round(lon, 6)
    tree["location_precision"] = "confirmed"
    tree["pin_source"] = {
        "kind": "reader GPS fix",
        "sighting_id": sighting_id,
        "moved_m": round(d),
        "date": today,
        "note": ("The pin marks where a reader stood to photograph this tree; the "
                 "photograph was checked to show it (CLAUDE.md 2026-09-08, made "
                 "automatic 2026-10-05)."),
    }
    return f"PIN {tree.get('id')}: moved {round(d)} m to the reader's fix, now confirmed"


def pin_from_reader(city_slug, tree_id, lat, lon, sighting_id, taken_at, today):
    """move_pin on the tree in its city file, saved only when it moved."""
    path = os.path.join(ROOT, "data", "cities", f"{city_slug}.json")
    if not os.path.exists(path):
        return None
    city = json.load(open(path, encoding="utf-8"))
    for t in city.get("trees", []):
        if t.get("id") == tree_id:
            line = move_pin(t, lat, lon, sighting_id, taken_at, today)
            if line and line.startswith("PIN "):
                save(path, city, indent=2)
            return line
    return None


def catch_up_pins(done, today):
    """Every photograph already published whose tree still has a rough pin.

    Runs on every call, so a fix recorded before this existed, or one whose
    move was refused once over the distance cap and has since been looked at,
    is picked up without anybody remembering it. Coordinates come from the
    processed record (written since 2026-10-05) or, for older ones, from
    Supabase when the service key is present.
    """
    lines = []
    want = {}
    for sid, rec in done.items():
        if rec.get("outcome") not in ("published", "added") or not rec.get("tree_id"):
            continue
        if rec.get("pin_checked"):
            continue
        # Sent for one tree, published as another (2026-12-16: the Carshalton
        # lawn chestnut's fix moved the Ashcombe's pin, 60 m away). The fix
        # belongs to the tree it became, whose page was written with it.
        became = (rec.get("published_as") or "").rsplit("/", 1)[-1]
        if became and became != rec["tree_id"]:
            rec["pin_checked"] = today
            continue
        want[sid] = rec
    if not want:
        return lines
    trees = {}
    import glob
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        slug = os.path.basename(path)[:-5]
        for t in (load(path, {}).get("trees") or []):
            trees[t.get("id")] = (slug, t.get("location_precision"))
    missing = [sid for sid, rec in want.items()
               if rec.get("lat") is None and trees.get(rec["tree_id"], (None, None))[1] == "approximate"]
    fetched = supa_coordinates(missing) if missing else {}
    # A pin the reader dragged on the map by hand is no GPS fix (preflight's
    # check_a_hand_placed_pin_is_not_a_fix; 2026-12-14, ftl_018 and imr_001).
    try:
        placed = {str(l.get("sighting_id") or "").lower()
                  for l in load(os.path.join(ROOT, "data", "leads", "_sightings.json"), {}).get("leads") or []
                  if l.get("location_kind") == "placed"}
    except Exception:
        placed = set()
    for sid, rec in want.items():
        if str(sid).lower() in placed:
            rec["pin_checked"] = today
            continue
        slug, prec = trees.get(rec["tree_id"], (None, None))
        if slug is None:
            continue
        if prec != "approximate":
            rec["pin_checked"] = today
            continue
        lat, lon, taken = rec.get("lat"), rec.get("lon"), rec.get("taken_at")
        if lat is None and sid in fetched:
            lat, lon, taken = fetched[sid]
            # The file is public: the day at most, never the clock time (qa).
            rec["lat"], rec["lon"], rec["taken_at"] = lat, lon, (taken or "")[:10] or None
        if lat is None:
            continue  # no coordinate known yet; try again next run
        line = pin_from_reader(slug, rec["tree_id"], lat, lon, sid, taken, today)
        if line:
            lines.append(line)
        rec["pin_checked"] = today
    return lines


SIGHTING_ID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$", re.I)


def sighting_row_ids(ids):
    """Only the ids that are rows of the sightings table (uuids). A tip sent
    without a photograph is recorded as "tip-<n>" and has no sightings row;
    one such id in the in.() list made Supabase refuse the whole request
    (22P02), so no pin moved to any reader's fix (found 2026-12-14)."""
    return [i for i in ids if SIGHTING_ID.match(str(i))]


def supa_coordinates(sighting_ids):
    """{sighting_id: (lat, lng, taken_at)} from Supabase, {} without the key."""
    key = os.environ.get("SUPABASE_SERVICE_KEY")
    sighting_ids = sighting_row_ids(sighting_ids)
    if not key or not sighting_ids:
        return {}
    import urllib.request
    out = {}
    for i in range(0, len(sighting_ids), 50):
        ids = ",".join(sighting_ids[i:i + 50])
        req = urllib.request.Request(
            f"{SUPA}/rest/v1/sightings?select=id,lat,lng,taken_at&id=in.({ids})",
            headers={"apikey": key, "Authorization": f"Bearer {key}"})
        try:
            rows = json.load(urllib.request.urlopen(req, timeout=20))
        except Exception as e:
            print(f"  pins: could not read coordinates ({e.__class__.__name__})")
            return out
        for r in rows:
            if r.get("lat") is not None and r.get("lng") is not None:
                out[str(r["id"]).lower()] = (r["lat"], r["lng"], r.get("taken_at"))
    return out


TRANSLIT = {"ß": "ss", "ø": "o", "æ": "ae", "œ": "oe", "ł": "l", "đ": "d", "ð": "d", "þ": "th", "ħ": "h"}


def page_slug(name):
    """slugify() in site/src/lib/slug.ts, the one rule the pages are built
    with. Not this file's slugify(), which names photo files and keeps "the"."""
    s = name.lower().replace("'", "").replace("’", "")
    if s.startswith("the "):
        s = s[4:]
    s = "".join(TRANSLIT.get(c, c) for c in s)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def page_url(t):
    """The tree's live page, from its name as published today (names change)."""
    path = os.path.join(ROOT, "data", "cities", f"{t['city_slug']}.json")
    name = t["tree_name"]
    if os.path.exists(path):
        for x in json.load(open(path, encoding="utf-8")).get("trees", []):
            if x.get("id") == t.get("tree_id"):
                name = x.get("name") or name
    return f"{BASE_URL}/{t['city_slug']}/{page_slug(name)}"


def mail_for(trees, first, display_name=None, seat_place=None, full_ask=None):
    """One mail for every photograph of one reader that went live since the
    last. `first` is their first mail from us: it carries the one ask, and a
    later mail is a thank-you only (the tree ask goes once per thread,
    HIS_VOICE.md 2026-10-20). Signed Ancient Trees, never as Hidde.
    `seat_place` adds the ambassador P.S. (ambassador_seat())."""
    name = (display_name or "").strip()
    hi = f"Hi {name}," if name else "Hi,"
    # One line per tree, however many of its photographs went live (2026-11-15:
    # two photos of the Coldwaltham Yew listed the yew twice).
    seen, unique = set(), []
    for t in trees:
        if t.get("tree_id") not in seen:
            seen.add(t.get("tree_id"))
            unique.append(t)
    pages = [(t["tree_name"], t["city"], page_url(t)) for t in unique]
    if len(pages) == 1:
        tree, city, page = pages[0]
        subject = f"Your photo is on the page of {tree}"
        said = f"Thanks for your photo of {tree} in {city}. It's on the tree's page now:\n{page}\n"
    else:
        subject = "Your photos are on the trees' pages"
        said = "Thanks for your photos. They're on the trees' pages now:\n" + "".join(
            f"{tree}, {city}\n{page}\n" for tree, city, page in pages)
    ask = ("\nIf you know another old tree that should be on the map, "
           "you can add it in the app the same way.\n") if first else ""
    if full_ask:
        ask = f"\n{full_ask[0]}. {full_ask[1]}\n"
    body = f"{hi}\n\n{said}{ask}\nThanks again,\nAncient Trees\n"
    if seat_place and not full_ask:
        import tree_approved
        body += tree_approved.ambassador_ps(seat_place)
    return subject, body


# THE AMBASSADOR ASK RIDES IN THIS MAIL (Hidde, 2026-12-01: "Yes, build it",
# after the Bilbao reader's invitation came two weeks late: they had
# photographed two Bilbao trees by 11-16, but each of our mails to them started
# a new week's rest and the separate invitation waited until 12-01). The mail
# that takes a reader to two photographed trees in one place asks in a P.S.,
# in the same words as the P.S. under the congratulation for an added tree
# (tree_approved.py), and that P.S. is their invitation: ambassador.py
# --invite-scan skips the place. A yes by reply is --grant --send, as for the
# invitation. False sends the photo mail without it and leaves the ask to
# --invite-scan.
AMBASSADOR_PS = True
AMBASSADOR_PS_NOTE = "asked in a P.S. under the photo-live mail (sightings_publish.py)"


def ambassador_seat(ref, pending, contributions=None, seat_open=None):
    """(place slug, place name, tree name) of the first place in this mail
    where the reader now has photographs on two or more trees (the bar of
    ambassador.py --invite-scan, read the same way by its _contributions())
    and the seat is open for them (tree_approved.seat_open: no ambassador
    there or the reader has three trees there; they are none anywhere, not asked
    in full before, not on the never-mail list). None when there is no such place."""
    if not AMBASSADOR_PS:
        return None
    if contributions is None:
        import ambassador
        contributions = ambassador._contributions()
    if seat_open is None:
        import tree_approved
        seat_open = tree_approved.seat_open
    uid = people.uid(ref) or ref
    for p in pending:
        slug = p.get("city_slug")
        if slug and len(contributions.get((uid, slug)) or []) >= 2 and seat_open(ref, slug):
            return slug, p.get("city") or slug, p.get("tree_name") or ""
    return None


# AT MOST ONE MAIL PER READER PER MAIL_GAP_DAYS (Hidde, 2026-10-23: "eerste
# live foto meteen een mail, daarna hooguit één per 30 dagen, gebundeld").
# A week since 2026-11-02 (Hidde: "Weekly"), after a benchmark: iNaturalist
# mails once a day, nobody waits a month, and a week is the same span as the
# one-week rest across every route (mailer.py), so the two rules agree.
# Codes and tree ids only, never an address: this repository is public.
MAILED = os.path.join(ROOT, "data", "photo-live-mailed.json")
MAIL_GAP_DAYS = 7


def queue_mail(entry, today):
    doc = load(MAILED, {"readers": {}})
    r = doc["readers"].setdefault(entry["user_id"], {"last": None, "pending": [], "sent": []})
    if any(p["sighting_id"] == entry["sighting_id"] for p in r["pending"] + r["sent"]):
        return
    r["pending"].append({k: entry.get(k) for k in
                         ("sighting_id", "tree_id", "tree_name", "city", "city_slug", "display_name")}
                        | {"live": today})
    save(MAILED, doc)


def still_on_the_page(p):
    """Is this queued photograph still on its tree's page? A photograph the
    judge held, rejected or unstripped after it went live must not be listed in
    the mail (2026-11-22, escaped bug: a reader was told six photos were on the
    pages when they had been taken out a week earlier)."""
    path = os.path.join(ROOT, "data", "cities", f"{p.get('city_slug')}.json")
    try:
        city = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        return False
    sid = str(p.get("sighting_id") or "")
    for t in city.get("trees", []):
        if t.get("id") != p.get("tree_id"):
            continue
        for x in [t.get("photo")] + list(t.get("photos") or []):
            if x and (x.get("sighting_id") == sid or sid[:8] and sid[:8] in str(x.get("url") or "")):
                return True
    return False


def new_tree_sightings():
    """Sighting ids that became a tree we did not have: tree_approved.py
    congratulates those, so the photo-live mail leaves them out."""
    try:
        import tree_approved
        return tree_approved.lead_sightings()
    except Exception as e:
        print(f"  photo mail: new-tree sightings unreadable ({e.__class__.__name__}), nothing sent")
        return None


def flush_mail(really, today):
    """Send what is due: a first mail at once, a bundle once the gap has passed."""
    doc = load(MAILED, {"readers": {}})
    # A TREE THE READER ADDED GETS ONE MAIL, THE CONGRATULATION (2026-12-06).
    # Its photograph is that same sighting, and it was mailed a second time
    # the next day as "Your photo is on the page of ..." (six readers, last
    # The Master Oak on 12-04 and 12-05). tree_approved.py owns those.
    congratulated = new_tree_sightings()
    if congratulated is None:
        return
    for r in doc["readers"].values():
        r["pending"] = [p for p in r["pending"] if still_on_the_page(p)
                        and str(p.get("sighting_id") or "").lower() not in congratulated]
    # ONE MAIL A DAY FROM US, WHATEVER THE ROUTE (2026-11-15, the Guardian
    # day: readers who had a congratulation, a reply or an ambassador answer
    # that afternoon were about to get this one as well). Somebody in the send
    # log today waits for tomorrow's knock.
    try:
        log = json.load(open(os.path.join(ROOT, "data", "outreach-sent.json"), encoding="utf-8"))
        mailed_today = {str(s.get("to") or "").lower() for s in log.get("sent", []) if s.get("date") == today}
    except (OSError, ValueError):
        mailed_today = set()
    contributions = None  # read once, only when a mail is about to go
    for ref, r in doc["readers"].items():
        if not r["pending"] or ours.is_ours(ref):
            continue
        if r["last"]:
            waited = (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(r["last"])).days
            if waited < MAIL_GAP_DAYS:
                print(f"  mail {ref}: {len(r['pending'])} photo(s) wait, last mail {waited} day(s) ago")
                continue
        addr = address_of(people.uid(ref))
        if not addr:
            print(f"  mail {ref}: no address resolved (no service key, or account gone)")
            continue
        if addr.lower() in mailed_today:
            print(f"  mail {ref}: mailed by us today already, tomorrow's knock")
            continue
        if AMBASSADOR_PS and contributions is None:
            import ambassador
            contributions = ambassador._contributions()
        seat = ambassador_seat(ref, r["pending"], contributions=contributions)
        full_ask = None
        if seat:
            import tree_approved
            if tree_approved.seat_kind(ref, seat[0]) == "ask":
                full_ask = tree_approved.ambassador_ask(ref, seat[0], seat[1])
        subject, body = mail_for(r["pending"], first=not r["last"],
                                 display_name=r["pending"][-1].get("display_name"),
                                 seat_place=seat[1] if seat else None,
                                 full_ask=full_ask)
        if send_mail(addr, subject, body, really, r["pending"][0]["sighting_id"]):
            r["sent"] += [{"sighting_id": p["sighting_id"], "tree_id": p["tree_id"], "mailed": today}
                          for p in r["pending"]]
            r["pending"], r["last"] = [], today
            if seat and really:
                import ambassador
                tree_approved.note_invited(ref, seat[0], seat[1], seat[2],
                                           note=ambassador.INVITE_ASKED_NOTE if full_ask else AMBASSADOR_PS_NOTE)
    save(MAILED, doc)


def mailcheck_ok(text):
    import subprocess
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        # The header declares who this goes to, which exempts it from the
        # App Store line (mailcheck's check_app_link): they sent the
        # photograph from inside the app. Everything above --- is header and
        # never reaches the reader.
        f.write("draft\naudience: app user\n---\n" + text)
        path = f.name
    try:
        out = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "mailcheck.py"), path],
                             capture_output=True, text=True, timeout=60)
        return out.returncode == 0, out.stdout.strip()
    finally:
        os.unlink(path)


def address_of(user_id):
    key = os.environ.get("SUPABASE_SERVICE_KEY")
    if not key:
        return None
    import urllib.request
    req = urllib.request.Request(f"{SUPA}/auth/v1/admin/users/{user_id}",
                                 headers={"apikey": key, "Authorization": "Bearer " + key})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return (json.loads(r.read()) or {}).get("email")
    except Exception:
        return None


# WHAT THE READER SEES ON THEIR OWN PHOTOGRAPH, written back onto their row.
# Their app and the website's My trees print "Your photo, waiting for a look"
# while the row says mine or sent, and "Your photo is on the tree's page" once
# it says published (Sightings.Sighting.photoState, my-trees-js). Without this
# the state could never change, because nothing else ever touches a sighting
# row after the phone writes it. Nothing is written on a dry run, like the mail.
# NO MAIL WHEN A PHOTOGRAPH GOES LIVE (Hidde, 2026-10-02: "do we still send
# emails to people when trees are live - i think we shouldnt"). The first
# stranger to send photographs through the app did so from a Sign in with
# Apple relay address, minutes after installing; a mail from us into that
# inbox is the one thing about the exchange they did not ask for. The app
# already shows the status on their own tree, which is where the answer
# belongs. The mail code stays for the day he wants it back.
# Asked again 2026-10-21 for photos on existing trees, he said yes and then
# withdrew it: "denk je niet dat mensen daar op een gegeven moment klaar mee
# zijn", "doe maar niet". Mail fatigue outweighs the thanks.
# 2026-10-23 he answered the fatigue himself: the first photograph mails at
# once, later ones wait and go together, at most one mail per 30 days
# (flush_mail); a week since 2026-11-02 (MAIL_GAP_DAYS). On since the same day, when he approved the text
# (drafts/photo-live-mail.md): "Ja, de tekst is goed, zet de mail aan."
MAIL_WHEN_LIVE = True
VERDICT_STATUS = {"approve": "published", "add": "published",
                  "reject": "declined", "hold": "checking",
                  # In the strip, for everyone, waiting for the look that may
                  # make it the lead: on the page, so "published" is the truth
                  # the app tells them.
                  "strip": "published"}


COMPARE_DIR = os.path.join(ROOT, "out", "tmp", "compare")
COMPARE_MAX = 6


def page_photos(entry):
    """[(name, local file or None, url)] of the photographs on this tree's page,
    lead first, without this sighting's own. One we took off ourselves (held, or
    in photo_replaced) is in it too: see taken_off()."""
    city = load(os.path.join(ROOT, "data", "cities", f"{entry['city_slug']}.json"), {"trees": []})
    tree = next((t for t in city.get("trees", []) if t.get("id") == entry["tree_id"]), {})
    man = load(MANIFEST, {"photos": {}}).get("photos", {})
    out = []
    for x in [tree.get("photo") or {}] + list(tree.get("photos") or []) + [tree.get("photo_replaced") or {}]:
        url = (x or {}).get("url")
        if not url or x.get("sighting_id") == entry["sighting_id"] or url in [u for _n, _p, u in out]:
            continue
        path = _local_file(url)
        if not path and url in man:
            for w in sorted(man[url].get("widths", []), reverse=True):
                p = os.path.join(PHOTOS, f"{man[url]['base']}-{w}.jpg")
                if os.path.exists(p):
                    path = p
                    break
        out.append((url.rsplit("/", 1)[-1], path, url))
    return out[:COMPARE_MAX]


def taken_off(entry):
    """Names of this tree's photographs that are no longer shown (a held one,
    or the lead that was replaced)."""
    city = load(os.path.join(ROOT, "data", "cities", f"{entry['city_slug']}.json"), {"trees": []})
    tree = next((t for t in city.get("trees", []) if t.get("id") == entry["tree_id"]), {})
    shots = [tree.get("photo") or {}] + list(tree.get("photos") or [])
    shown = {x.get("url") for x in shots if x and x.get("status") != "held"}
    return {x["url"].rsplit("/", 1)[-1] for x in shots + [tree.get("photo_replaced") or {}]
            if (x or {}).get("url") and x["url"] not in shown}


def compare_sheet(entry):
    """The reader's photograph beside those on the page, as one picture.
    Returns (sheet path or None, page_photos)."""
    others = page_photos(entry)
    src = os.path.join(ROOT, entry["file"])
    if not others or not os.path.exists(src):
        return None, others
    tiles = [("NEW, from the reader", src)] + [(f"ON THE PAGE {i}", p) for i, (_, p, _u) in enumerate(others, 1) if p]
    out = _sheet(tiles, os.path.join(COMPARE_DIR, f"{entry['sighting_id']}.jpg"))
    return out, others


def _sheet(tiles, out):
    """[(label, path)] laid out three across into one JPEG at `out`."""
    from PIL import Image, ImageDraw, ImageOps
    size, bar, cols = 700, 30, min(3, len(tiles))
    rows = -(-len(tiles) // cols)
    sheet = Image.new("RGB", (cols * size, rows * (size + bar)), "white")
    draw = ImageDraw.Draw(sheet)
    for i, (label, path) in enumerate(tiles):
        x, y = (i % cols) * size, (i // cols) * (size + bar)
        with Image.open(path) as im:
            im = ImageOps.contain(photo_checks.upright(im, path).convert("RGB"), (size - 10, size - 10))
        draw.text((x + 8, y + 8), label, fill="black")
        sheet.paste(im, (x + 5, y + bar))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sheet.save(out, "JPEG", quality=88)
    return out


def blind_dir():
    """Where the blind sheets and the trunk-blind agent's answers live."""
    return os.path.join(ROOT, "out", "tmp", "compare", "blind")

# What a same-trunk "yes" may rest on (Hidde, 2026-12-17, the Osage oranges by
# Central Park West: a stand of park-edge trees from the meadow and a lone
# crooked trunk below the wall went up as one tree because both had "the low
# stone wall and the brick towers behind"; that wall runs four kilometres).
# The anchor is one thing about the tree itself, seen in both photographs.
TRUNK_WORDS = ("trunk", "stem", "bole", "fork", "branch", "limb", "lean", "burr", "burl",
               "scar", "hollow", "cavity", "bark", "buttress", "root", "split", "prop",
               "knot", "wound", "girth", "crown", "lightning", "pollard", "stump", "twin",
               "graft", "lump", "bend", "kink", "crook", "brace", "cable")
# Frames where no trunk can be compared, the only ones that may go in the
# gallery on "cannot_tell". Another view of the whole tree that you cannot
# match is not one: that is a hold.
CANNOT_TELL_WHY = ("close_up", "night", "crowd")


def blind_code(sid):
    """The name of a sighting's blind sheet: says nothing of tree or reader."""
    import hashlib
    return hashlib.sha1(("blind:" + sid).encode()).hexdigest()[:10]


def blind_sheet(entry, others):
    """The same photographs as compare_sheet(), labelled A (the new one) and
    B1, B2 (the page), under a code: for the trunk-blind agent, who is told
    nothing about the tree, its story, its place or who sent it."""
    paths = [os.path.join(ROOT, entry["file"])] + [p for _n, p, _u in others if p]
    if len(paths) < 2 or not os.path.exists(paths[0]):
        return None
    tiles = [("A", paths[0])] + [(f"B{i}", p) for i, p in enumerate(paths[1:], 1)]
    return _sheet(tiles, os.path.join(blind_dir(), blind_code(entry["sighting_id"]) + ".jpg"))


def blind_answer(sid):
    """What the trunk-blind agent wrote for this sighting, or None."""
    return load(os.path.join(blind_dir(), blind_code(sid) + ".json"), None)


def _anchor_problem(anchor, new_key, old_key, who):
    a = anchor if isinstance(anchor, dict) else {}
    feature = (a.get("feature") or "").strip().lower()
    if not feature or not (a.get(new_key) or "").strip() or not (a.get(old_key) or "").strip():
        return (f"{who} needs anchor {{feature, {new_key}, {old_key}}}: one thing about the tree "
                "itself and where it is in each photograph")
    if not any(w in feature for w in TRUNK_WORDS):
        return (f"{who}'s anchor {feature!r} names no part of the tree: a wall, a building, a path "
                "or the skyline behind it is the setting, which many trees share")
    return None


# How far from a confirmed pin a photograph of the whole tree is still taken.
SAME_SPOT_M = 100


def against(entry):
    """What the photograph's place says against it being our tree, or None.

    Hidde, 2026-12-20, on eighteen photographs neither judge could match: "if
    there is no real reason for doubt i would say put it up ... unless the gps
    data says something contradictory". No location of its own (our pin echoed
    back, or none) contradicts nothing."""
    d = entry.get("distance_m")
    if entry.get("latitude") is None or d is None:
        return None
    if entry.get("location_kind") == "placed":
        return None  # a finger on the map or our own pin echoed back, not where the camera stood
    path = os.path.join(ROOT, "data", "cities", f"{entry.get('city_slug')}.json")
    tree = next((t for t in load(path, {}).get("trees", []) if t.get("id") == entry.get("tree_id")), {})
    reach = READER_PIN_MAX_M if tree.get("location_precision") == "approximate" else SAME_SPOT_M
    if d <= reach:
        return None
    return f"it was taken {round(d)} m from our pin, further than one tree explains ({reach} m)"


def seen_here(entry, done):
    """True when another photograph from the same spot did show our trunk: the
    fix is off then, not the tree (the Chiang Mai yang na, 2026-12-24: 193 m
    from our pin, a minute from one with our tree's burl in it)."""
    if entry.get("latitude") is None or entry.get("longitude") is None:
        return False
    return any(sid != entry.get("sighting_id") and d.get("outcome") == "added" and d.get("tree_id") == entry.get("tree_id")
               and d.get("lat") is not None and d.get("lon") is not None
               and abs(d["lat"] - entry["latitude"]) < 0.0003 and abs(d["lon"] - entry["longitude"]) < 0.0003
               for sid, d in done.items())


# Nearer to our pin than this, a doubt is about the trunk and not the place.
OTHER_SPOT_M = 50


def another_tree(entry, done):
    """Why a photograph nobody can match is a tree of its own, or None.

    Hidde, 2026-12-24, on a doubt we kept holding: "just put it as a new tree
    if youre doubting ... en ik zou zorgen dat dingen niet tegengehouden
    worden, maar gewoon live geknald worden". And 2026-12-25, on a gum in
    Adelaide held because our own pin was approximate and the app did not say
    whether its coordinate was a fix: "again just put it live and ask your
    question instead of the other way around". So neither is a reason to wait:
    a coordinate of its own, away from our pin, is enough. The question goes
    out after the tree is live. Only a pin placed by hand (`placed`: a finger,
    or ours echoed back) says nothing about where the photograph was taken. A
    photograph of the same visit that did show our trunk from the same spot
    says the fix is off, not the tree (the Chiang Mai yang na)."""
    if entry.get("location_kind") == "placed":
        return None
    d = entry.get("distance_m")
    if entry.get("latitude") is None or entry.get("longitude") is None or d is None or d <= OTHER_SPOT_M:
        return None
    if seen_here(entry, done):
        return None
    return f"it was taken {round(d)} m from our pin"


def same_tree_problem(r, others, off=(), entry=None, done=None):
    """Why this approval may not go up, or None. `others` is page_photos(),
    `off` the names among them that taken_off() gives. With the queue's
    `entry`, a trunk nobody can match is no reason to hold it unless its place
    speaks against it (against()); a "no" from either look always is."""
    doubt = None if entry is None or seen_here(entry, done or {}) else against(entry)
    unmatched_is_fine = entry is not None and not doubt
    if not others:
        return None
    named = r.get("compared_with") or []
    if isinstance(named, str):
        named = [named]
    missing = [n for n, _p, _u in others if n not in named]
    if missing:
        return ("compare it with the photographs on the page first (--compare, then name them in "
                "compared_with); not named: " + ", ".join(missing))
    if not (r.get("same_tree_seen") or "").strip():
        return "same_tree_seen is empty: say what trunk, habit, height and setting show, new against old"
    same = (r.get("same_tree") or "").strip().lower()
    only_off = all(n in off for n, _p, _u in others)
    if same == "no" and only_off:
        proof = r.get("ours_was_wrong") or {}
        links = [s for s in (proof.get("sources") or []) if str(s).startswith("http")]
        if (proof.get("why") or "").strip() and links:
            return None
        return ("it shows another tree than the photograph we took off this page, and nothing but the reader's "
                "word says ours was wrong: give ours_was_wrong {why, sources: [http link]}, or put our "
                "photograph back and make this other_tree")
    if same == "no":
        return "same_tree is 'no': the verdict is other_tree, or a hold with the photo_elsewhere question"
    if same not in ("yes", "cannot_tell"):
        return f"same_tree must be yes, no or cannot_tell (got {same or 'nothing'!r})"
    if entry is not None and (r.get("sighting_id") or "") in ask_hidde.said_yes():
        return None  # Hidde looked himself
    if same == "cannot_tell" and unmatched_is_fine:
        if r.get("verdict") == "approve" and not only_off:
            return "same_tree is 'cannot_tell', which never leads a page: use strip"
        sid = r.get("sighting_id") or ""
        if ((blind_answer(sid) or {}).get("same_tree") or "").strip().lower() == "no":
            return "the blind look sees two different trees: other_tree, or a hold with the photo_elsewhere question"
        return None
    if same == "cannot_tell":
        why = (r.get("cannot_tell_why") or "").strip().lower()
        if why not in CANNOT_TELL_WHY:
            return ("same_tree is 'cannot_tell' without cannot_tell_why one of " + ", ".join(CANNOT_TELL_WHY)
                    + ": a view of the whole tree that you cannot match to ours is a hold "
                    "(doubt_location, the photo_elsewhere question), never the gallery")
        if r.get("verdict") == "approve" and not only_off:
            return "same_tree is 'cannot_tell', which never leads a page: use strip"
        return None
    # same == "yes": an anchor of the judge's own, and the blind look agrees.
    if (r.get("old_shows_one_tree") or "").strip().lower() == "no" and not unmatched_is_fine:
        return ("the photograph on the page shows no one tree to compare with (old_shows_one_tree 'no'): "
                "hold this one and look at our lead first (lead_photo.py)")
    problem = _anchor_problem(r.get("anchor"), "in_new", "in_old", "same_tree 'yes'")
    if problem:
        return problem
    sid = r.get("sighting_id") or ""
    blind = blind_answer(sid) if sid else None
    if not blind:
        return (f"no blind look yet: --compare wrote out/tmp/compare/blind/{blind_code(sid)}.jpg; give only that "
                "file to the trunk-blind agent, which writes its .json beside it")
    b_same = (blind.get("same_tree") or "").strip().lower()
    if b_same != "no" and unmatched_is_fine and (
            b_same != "yes" or (blind.get("b_shows_one_tree") or "").strip().lower() == "no"):
        return None
    if (blind.get("b_shows_one_tree") or "").strip().lower() == "no":
        return ("the blind look found no one tree in the photograph on the page to compare with: "
                "hold this one and look at our lead first (lead_photo.py)")
    if b_same == "no":
        return ("the blind look sees two different trees: other_tree, or a hold with the "
                "photo_elsewhere question")
    if b_same != "yes":
        return ("the blind look could not match the trunks (" + (b_same or "no answer")
                + "): a hold with the photo_elsewhere question, never the page on one judge's yes"
                + (f"; {doubt}" if doubt else ""))
    return _anchor_problem(blind.get("anchor"), "in_a", "in_b", "the blind look")


# A sign, plaque or label named in a verdict's words (Hidde, 2026-12-18).
SIGN_WORD = re.compile(r"\b(sign|signs|signboard|plaque|name ?plate|label|placard|"
                       r"(information|interpretation|interpretive|notice|paris nature) (board|panel))\b", re.I)


# Somebody named in a verdict's words (Hidde, 2026-12-24).
PEOPLE_WORD = re.compile(r"\b(person|people|man|men|woman|women|child|children|boy|girl|visitors?|"
                         r"couple|walkers?|hikers?|tourists?|monk|selfie|pos(es|ing)|"
                         r"somebody|someone)\b", re.I)


# A tree far off, named in a verdict's words (Hidde, 2026-12-28).
SMALL_WORD = re.compile(r"\b(wide view|in the distance|at this distance|from afar|far away|small in the frame|"
                        r"across the (car ?park|parking|street|road|square|water|river|lake)|"
                        r"cars|parked car|car park (in front|fills))\b", re.I)


def without_people(photo):
    """True for a photograph that shows the tree and nobody you notice."""
    return bool((photo or {}).get("url")) and not any(
        photo.get(k) for k in ("people_shown", "people_subject", "sign_subject"))


def current_lead(entry):
    """The photograph that leads this sighting's tree now, or {}."""
    city = load(os.path.join(ROOT, "data", "cities", f"{entry['city_slug']}.json"), {"trees": []})
    return next((t.get("photo") or {} for t in city.get("trees", []) if t.get("id") == entry["tree_id"]), {})


def mark_subject(entry, **flags):
    """Write people_subject / people_shown / sign_subject / tree_small on a photograph already on the page."""
    flags = {k: True for k, v in flags.items() if v}
    path = os.path.join(ROOT, "data", "cities", f"{entry['city_slug']}.json")
    city = load(path, {"trees": []})
    hit = [x for t in city.get("trees", []) if t.get("id") == entry["tree_id"]
           for x in [t.get("photo") or {}] + list(t.get("photos") or [])
           if (x or {}).get("sighting_id") == entry["sighting_id"]]
    if flags and hit:
        for x in hit:
            x.update(flags)
        save(path, city, indent=2)
    return bool(flags and hit)


def in_strip(entry):
    """The file name of this sighting's photograph in the tree's strip, or None.

    Read from the city file, not from the queue: sightings_inbox.py rebuilds
    the queue on every knock from the rows without a verdict."""
    path = os.path.join(ROOT, "data", "cities", f"{entry['city_slug']}.json")
    city = load(path, {"trees": []})
    for t in city.get("trees", []):
        if t.get("id") != entry["tree_id"]:
            continue
        for x in t.get("photos") or []:
            if (x or {}).get("sighting_id") == entry["sighting_id"]:
                return (x.get("url") or "").rsplit("/", 1)[-1] or True
    return None


def is_lead(entry):
    """True when this sighting's photograph is already the tree's lead.

    The Préfargier cedars (2026-11-06): a reader's own tree went live with
    their photograph as the lead, the sighting stayed in the queue, and the
    next knock's live-first step saw "has a lead, not in the strip" and put
    the same photograph in the strip under a second file name, so the page
    showed it twice."""
    path = os.path.join(ROOT, "data", "cities", f"{entry['city_slug']}.json")
    city = load(path, {"trees": []})
    for t in city.get("trees", []):
        if t.get("id") == entry["tree_id"]:
            return (t.get("photo") or {}).get("sighting_id") == entry["sighting_id"]
    return False


def unstrip(entry):
    """Take this sighting's photograph out of the strip again (a hold, a
    reject, or Hidde's overrule). Returns the url removed, or None."""
    path = os.path.join(ROOT, "data", "cities", f"{entry['city_slug']}.json")
    city = load(path, None)
    if not city:
        return None
    gone = None
    for t in city.get("trees", []):
        if t.get("id") != entry["tree_id"]:
            continue
        kept = []
        for x in t.get("photos") or []:
            if (x or {}).get("sighting_id") == entry["sighting_id"]:
                gone = x.get("url")
            else:
                kept.append(x)
        if t.get("photos") is not None:
            if kept:
                t["photos"] = kept
            else:
                del t["photos"]
    if gone:
        save(path, city, indent=2)
        drop_vendored(gone)
    return gone


def withheld(entry):
    """A reader who asked for none of their photographs on the site
    (data/photos-withheld.json, Hidde 2026-11-22, feedback 1419)."""
    try:
        with open(os.path.join(ROOT, "data", "photos-withheld.json"), encoding="utf-8") as fh:
            codes = set(json.load(fh).get("people", {}))
    except FileNotFoundError:
        return False
    uid = entry.get("user_id")
    return bool(uid) and (uid in codes or people.ref(uid) in codes)


def live_first(queue, today, really):
    """LIVE FIRST, THEN CHECKED (Hidde, 2026-10-24: "laten we dan de conventie
    aanhouden", after reading that AllTrails, komoot, iNaturalist, Polarsteps
    and Untappd publish first and moderate after; CONVENTIONS.md "Notes from
    visitors on a tree page").

    Every photograph a reader sent of a tree we map goes into that tree's
    photo strip at the knock that reads it, for everyone, no look taken. The
    one step that stays behind a look is the promotion to LEAD photograph
    (this trunk, daylight): the entry stays in the queue, the judge's
    `approve` promotes it, `add` leaves it where it is, `hold` or `reject`
    takes it out again (main()). A wrong trunk at the top of a page is the
    fault that costs trust; a wrong frame in a strip is a report away.

    Only trees that already have a lead: on a photo-less page the strip's
    first picture IS the hero (usablePhotos), which would make the unlooked-at
    photograph the lead through the back door. Those keep the old path and
    are judged within hours. Ours (`mine`) never go up by themselves
    (2026-09-07)."""
    n, shown = 0, None
    for e in queue:
        if (e.get("mine") or withheld(e) or not has_lead(e.get("current_photo"))
                or in_strip(e) or is_lead(e)):
            continue
        src = os.path.join(ROOT, e["file"])
        if not os.path.exists(src):
            continue
        # Bands, or a picture another tree already shows: not live first. It
        # stays in the queue for the judge, as Te Matua Ngahere's page should
        # have done with a photograph of Tane Mahuta (2026-11-15 to 12-18).
        shown = photo_checks.measured(photo_checks.live()) if shown is None else shown
        wait = photo_checks.problem(src, e["city_slug"], e["tree_id"], e["sighting_id"],
                                    e.get("user_id"), rows=shown,
                                    fix=(e.get("latitude"), e.get("longitude")))
        if wait:
            print(f"  WAITS   {e['tree_id']} {e['tree_name'][:40]}: {wait}")
            continue
        stem = f"{e['tree_id']}-{slugify(e['tree_name'])}"
        fname = f"{stem}-{e['sighting_id'][:8]}.jpg"
        try:
            w, h = write_image(src, os.path.join(PHOTOS, fname))
        except Exception as ex:
            print(f"  {e['sighting_id'][:8]}: could not write the image ({ex.__class__.__name__}: {str(ex)[:80]})")
            continue
        block = photo_block(e, w, h, "", today, fname=fname)
        block["note"] = (f"Photographed by a reader and sent through the app "
                         f"({(e.get('taken_at') or '')[:10] or 'date unknown'}); in the strip "
                         f"since {today}, live first (CONVENTIONS.md 2026-10-24), the look that "
                         f"may make it the lead still to come. Not an open licence: ask before "
                         f"reuse elsewhere. No name is printed beside it (2026-09-04). Comes off "
                         f"the page when the account is deleted (scripts/photo_takedown.py).")
        block["live_first_on"] = today
        apply_to_city(e, block, as_strip=True)
        mark_status(e["sighting_id"], "strip", really)
        n += 1
        print(f"  STRIP   {e['tree_id']} {e['tree_name'][:40]}: {fname} {w}x{h} (undo: "
              f"sightings_publish.py --unstrip {e['sighting_id']})")
        if MAIL_WHEN_LIVE and really:
            queue_mail(e, today)
    print(f"sightings publish: {n} photograph(s) into the strip, live first; the lead look is the judge's")
    return n


def mark_status(sighting_id, verdict, really):
    status = VERDICT_STATUS.get(verdict)
    key = os.environ.get("SUPABASE_SERVICE_KEY")
    if not status or not really or not key or str(sighting_id).startswith("tip-"):
        return
    import urllib.request
    body = json.dumps({"status": status,
                       "updated_at": datetime.datetime.utcnow().isoformat() + "Z"}).encode()
    req = urllib.request.Request(f"{SUPA}/rest/v1/sightings?id=eq.{sighting_id}", data=body,
                                 method="PATCH",
                                 headers={"apikey": key, "Authorization": "Bearer " + key,
                                          "Content-Type": "application/json",
                                          "Prefer": "return=minimal"})
    try:
        urllib.request.urlopen(req, timeout=30).close()
    except Exception as e:
        print(f"  {sighting_id}: status not written back ({e.__class__.__name__})")


def send_mail(addr, subject, body, really, sighting_id,
              recent_ok="confirms that the tree or photograph they sent is live",
              batch="sighting-published"):
    sent_log = load(SENT_PATH, {"sent": []})
    dnc = {a.lower().strip() for a in sent_log.get("do_not_contact", [])}
    if addr.lower() in dnc or any(addr.lower().endswith(d) for d in dnc if d.startswith("@")):
        print(f"  mail to {addr}: on the do-not-contact list, not sent")
        return False
    ok, why = mailcheck_ok(body)
    if not ok:
        print(f"  mail to {addr}: held by mailcheck\n{why}")
        return False
    creds = {k: os.environ.get(f"OUTREACH_{k}") for k in ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS", "FROM")}
    if not really or not all(creds.values()):
        print(f"  mail to {addr} (dry run{'' if all(creds.values()) else ', no credentials'}):\n"
              f"    {subject}\n" + "\n".join("    " + l for l in body.splitlines()))
        return False
    if "burgmans.hidde" in creds["FROM"].lower():
        print("  REFUSED: mail would go out under a personal address")
        return False
    # ONE MAIL, ONCE (2026-12-06): the send log as the private store holds it
    # now, not the copy this run pulled. A run whose ledger push failed, or a
    # session on the Mac, would otherwise send the same mail again. "sent"
    # returns True so the caller marks it done: it reached them already.
    import sent_once
    seen = sent_once.check(addr, subject, ref=sighting_id)
    if seen == "blind":
        print(f"  mail to {addr}: send log unreadable, nothing sent this knock")
        return False
    if seen == "sent":
        print(f"  mail to {addr}: '{subject}' went already (send log), not again")
        return True
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = creds["FROM"], addr, subject
    msg.set_content(body)
    try:
        with mailer.connect(creds, timeout=60, kind=mailer.EXPECTED) as server:
            # A confirmation that what the reader just sent is live answers
            # their own action, so the week's rest does not hold it (Hidde,
            # 2026-11-14: "een bevestiging van het platform dat het live is
            # zou goed zijn", when the Istanbul reader's welcome mail and the
            # Villa Salina reader's thread would each have held theirs a week).
            server.send_message(msg, recent_ok=recent_ok)
    except Exception as e:
        print(f"  mail to {addr}: transport failed ({e.__class__.__name__})")
        return False
    sent_once.record({
        "date": datetime.date.today().isoformat(), "to": addr, "outlet": "reader (app)",
        "subject": subject, "batch": batch, "sighting_id": sighting_id})
    print(f"  SENT {addr}: {subject}")
    return True


def main():
    files = [a for a in sys.argv[1:] if not a.startswith("--")]
    really = "--send" in sys.argv
    # The mail step in nightly.yml, which holds the SMTP secrets and pulls the
    # do-not-contact list; publishing only queues (queue_mail).
    if "--flush-mail" in sys.argv:
        if MAIL_WHEN_LIVE:
            flush_mail(really, datetime.date.today().isoformat())
        return 0
    qdoc = load(QUEUE, {"queue": []})
    rows = []
    # --vouched: the photographs of a reader Hidde vouches for go live as they
    # are (data/sightings-vouched.json; 2026-10-05, "ook zijn semi slechte
    # foto's beter dan geen"). Lead when the tree has none, extra beside it
    # when it has; his word stands in for the species and description look.
    if "--live-first" in sys.argv:
        live_first(qdoc.get("queue", []), datetime.date.today().isoformat(), really)
        return 0
    if "--compare" in sys.argv:
        for e in qdoc.get("queue", []):
            if files and e["sighting_id"] not in files:
                continue
            sheet, others = compare_sheet(e)
            if not others:
                print(f"  {e['sighting_id']} {e['tree_name'][:40]}: no photograph on the page yet")
                continue
            print(f"  {e['sighting_id']} {e['tree_name'][:40]}: "
                  + (f"look at {os.path.relpath(sheet, ROOT)}" if sheet else f"file missing at {e['file']}"))
            for n, p, u in others:
                print(f"      {n}" + ("" if p else f"   NOT ON THE SHEET, open {u}"))
            blind = blind_sheet(e, others) if sheet else None
            if blind:
                print(f"      blind look: give the trunk-blind agent only {os.path.relpath(blind, ROOT)}")
        return 0
    if "--unstrip" in sys.argv:
        sid = sys.argv[sys.argv.index("--unstrip") + 1]
        e = next((q for q in qdoc.get("queue", []) if q["sighting_id"] == sid), None)
        done_e = load(PROCESSED, {"done": {}}).get("done", {}).get(sid)
        if not e and done_e and done_e.get("city_slug"):
            e = {"sighting_id": sid, "tree_id": done_e["tree_id"], "city_slug": done_e["city_slug"]}
        if not e:
            print(f"sightings publish: {sid} is not in the queue; name the city file by hand")
            return 1
        gone = unstrip(e)
        mark_status(sid, "hold", really)
        print(f"sightings publish: {'removed ' + gone if gone else 'nothing in the strip for ' + sid}")
        return 0
    if "--vouched" in sys.argv:
        for e in qdoc.get("queue", []):
            if not e.get("vouched"):
                continue
            rows.append({"sighting_id": e["sighting_id"],
                         "verdict": "add" if has_lead(e.get("current_photo")) else "approve",
                         "reason": f"Vouched for by Hidde: {e['vouched']}",
                         "species_seen": "vouched", "species_match": "vouched",
                         "description_seen": "vouched", "description_match": "vouched"})
        print(f"sightings publish: {len(rows)} vouched photograph(s) in the queue")
    elif not files and "--pins" not in sys.argv:
        print(__doc__)
        return 1
    for f in files:
        rows += json.load(open(f, encoding="utf-8"))
    queue = {e["sighting_id"]: e for e in qdoc.get("queue", [])}
    processed = load(PROCESSED, {"done": {}})
    done = processed.setdefault("done", {})
    today = datetime.date.today().isoformat()
    # STRIP (Hidde, 2026-11-15: "een foto van het bordje is toch een prima
    # tweede foto voor in de gallerij"): a photograph that belongs on the page
    # but must not lead it (the tree's sign, a close-up of bark or leaves)
    # goes behind the lead in the gallery and leaves the lead alone. `add`
    # would make it the lead (READER FIRST); a reject threw it away.
    counts = {"approve": 0, "add": 0, "strip": 0, "hold": 0, "reject": 0, "other_tree": 0}
    published = []
    for r in rows:
        sid, verdict, reason = r.get("sighting_id"), r.get("verdict"), (r.get("reason") or "")
        if verdict not in counts:
            print(f"  {sid}: unknown verdict {verdict!r}, skipped")
            continue
        entry = queue.get(sid)
        if not entry:
            print(f"  {sid}: not in the queue, skipped (run sightings_inbox.py first)")
            continue
        if verdict == "hold" and reason.strip().startswith("doubt_location"):
            far = another_tree(entry, done)
            if seen_here(entry, done):
                verdict = r["verdict"] = "strip"
                reason = reason.split(":", 1)[-1].strip() + " Another photograph from the same spot shows our trunk."
            elif far:
                verdict = "other_tree"
                reason = f"no look could match it to our trunk and {far}. {reason}"
        if verdict == "other_tree":
            # A different tree than the one it was sent for: a new tree's
            # lead, never a reject. `other_tree` in done is not reopened by
            # the inbox (it would match the same tree again); the judge sets
            # published or held once it decides the lead.
            fresh = to_lead(entry, reason, today)
            done[sid] = {"outcome": "other_tree", "date": today, "tree_id": entry["tree_id"],
                         "reason": reason[:300]}
            counts["other_tree"] += 1
            gone = unstrip(entry) if in_strip(entry) else None
            print(f"  OTHER   {entry['tree_id']} {entry['tree_name'][:40]}: now a lead"
                  + ("" if fresh else " (was one already)")
                  + (f", out of the strip: {gone.rsplit('/', 1)[-1]}" if gone else ""))
            continue
        if verdict not in ("approve", "add", "strip"):
            done[sid] = {"outcome": "held" if verdict == "hold" else "rejected",
                         "date": today, "tree_id": entry["tree_id"], "reason": reason[:300]}
            counts[verdict] += 1
            mark_status(sid, verdict, really)
            # Live first, then checked: a photograph the knock put in the strip
            # comes out again on a hold or a reject.
            gone = unstrip(entry) if in_strip(entry) else None
            print(f"  {verdict.upper():7} {entry['tree_id']} {entry['tree_name'][:40]}: {reason[:80]}"
                  + (f" (taken out of the strip: {gone.rsplit('/', 1)[-1]})" if gone else ""))
            continue
        seen = (r.get("species_seen") or "").strip()
        match = (r.get("species_match") or "").strip().lower()
        vouch = match == "vouched" and bool(entry.get("vouched"))
        if not vouch and (match != "yes" or not seen):
            print(f"  REFUSED {entry['tree_id']} {entry['tree_name'][:40]}: an approval needs "
                  f"species_seen and species_match 'yes' (got {match or 'nothing'!r}); "
                  f"a mismatch or doubt is a hold. Left in the queue.")
            continue
        fits = (r.get("description_seen") or "").strip()
        fit = (r.get("description_match") or "").strip().lower()
        if not vouch and (fit != "yes" or not fits):
            print(f"  REFUSED {entry['tree_id']} {entry['tree_name'][:40]}: an approval needs "
                  f"description_seen and description_match 'yes' (got {fit or 'nothing'!r}); "
                  f"a photograph that does not fit what we wrote about the tree is a hold. "
                  f"Left in the queue.")
            continue
        if not vouch:
            problem = same_tree_problem(r, page_photos(entry), taken_off(entry), entry, done)
            if problem:
                print(f"  REFUSED {entry['tree_id']} {entry['tree_name'][:40]}: {problem}. Left in the queue.")
                continue
            if (r.get("same_tree") or "").strip().lower() == "cannot_tell" and verdict == "add":
                verdict = "strip"
            reason = f"{reason.strip()} Species seen: {seen}. Fits the description: {fits}.".strip()
            if (r.get("same_tree_seen") or "").strip():
                reason += f" Beside the photographs on the page: {r['same_tree_seen'].strip()}."
            if isinstance(r.get("anchor"), dict) and r["anchor"].get("feature"):
                reason += f" The same trunk by: {r['anchor']['feature'].strip()}."
                blind = blind_answer(r.get("sighting_id") or "") or {}
                if (blind.get("same_tree") or "").strip().lower() != "yes":
                    reason += " The blind look could not tell; nothing about its place speaks against it."
                elif (blind.get("anchor") or {}).get("feature"):
                    reason += f" A blind look agreed, by: {blind['anchor']['feature'].strip()}."
        # What the photograph shows, for the Seasons row: one of
        # season-seen.json's states, or nothing when it shows no season.
        look = (r.get("season_seen") or "").strip() or None
        if look and look not in seasons_seen.states():
            print(f"  REFUSED {entry['tree_id']} {entry['tree_name'][:40]}: season_seen {look!r} is not "
                  f"one of {', '.join(seasons_seen.states())}. Left in the queue.")
            continue
        # POSED PEOPLE NEVER TAKE THE LEAD FROM THE TREE (Hidde, 2026-12-10:
        # "nooit als header tenzij als eerste"): `add` would make it the lead,
        # so beside a lead it goes to the gallery instead.
        posed = bool(r.get("people_subject"))
        if posed and verdict == "add":
            verdict = "strip"
            print(f"  POSED   {entry['tree_id']} {entry['tree_name'][:40]}: people as the subject, "
                  f"into the gallery behind the lead")
        # A SIGN IS NEVER THE PICTURE OF THE TREE (Hidde, 2026-12-18): not the
        # lead beside one, not a card in the Feed. The judge says which it is
        # whenever the words name a sign, so it is never forgotten.
        sign = r.get("sign_subject")
        if sign is None and not vouch and SIGN_WORD.search(" ".join(
                str(r.get(x) or "") for x in ("reason", "species_seen", "description_seen"))):
            print(f"  REFUSED {entry['tree_id']} {entry['tree_name'][:40]}: your words name a sign; add "
                  f"sign_subject true (the sign is what the photograph shows) or false (the tree is, "
                  f"a sign is somewhere in it). Left in the queue.")
            continue
        sign = bool(sign)
        if sign and verdict == "add":
            verdict = "strip"
            print(f"  SIGN    {entry['tree_id']} {entry['tree_name'][:40]}: a sign as the subject, "
                  f"into the gallery behind the lead")
        # THE LEAD SHOWS THE TREE, NOT PEOPLE (Hidde, 2026-12-24, the yang na of
        # Chiang Mai: "ik vind dat het platform om bomen moet gaan"). The judge
        # says whether somebody stands in it whenever the words name a person.
        shown = r.get("people_shown")
        if shown is None and not posed and not vouch and PEOPLE_WORD.search(" ".join(
                str(r.get(x) or "") for x in ("reason", "description_seen"))):
            print(f"  REFUSED {entry['tree_id']} {entry['tree_name'][:40]}: your words name a person; add "
                  f"people_shown true (somebody you notice is in the photograph) or false (nobody, or "
                  f"specks far off). Left in the queue.")
            continue
        shown = bool(shown) or posed
        if shown and verdict == "add" and without_people(current_lead(entry)):
            verdict = "strip"
            print(f"  PEOPLE  {entry['tree_id']} {entry['tree_name'][:40]}: somebody stands in it, "
                  f"into the gallery behind the lead without people")
        # THE TREE FILLS THE PICTURE (Hidde, 2026-12-28, the Old Jarrah as a
        # car park with a tree at the back). The judge says so whenever the
        # words point at a view from far off.
        small = r.get("tree_small")
        if small is None and not vouch and SMALL_WORD.search(" ".join(
                str(r.get(x) or "") for x in ("reason", "description_seen"))):
            print(f"  REFUSED {entry['tree_id']} {entry['tree_name'][:40]}: your words name a view from "
                  f"far off; add tree_small true (something else fills the frame: cars, a street, a "
                  f"lawn) or false (the tree does). Left in the queue.")
            continue
        small = bool(small)
        if small and verdict == "add" and not current_lead(entry).get("tree_small"):
            verdict = "strip"
            print(f"  SMALL   {entry['tree_id']} {entry['tree_name'][:40]}: the tree stands far off, "
                  f"into the gallery behind the lead")
        if withheld(entry):
            print(f"  REFUSED {entry['tree_id']} {entry['tree_name'][:40]}: this reader asked "
                  f"for none of their photographs on the site (data/photos-withheld.json).")
            continue
        src = os.path.join(ROOT, entry["file"])
        if not os.path.exists(src):
            print(f"  {sid}: file missing at {entry['file']}, run sightings_inbox.py again")
            continue
        wait = photo_checks.problem(src, entry["city_slug"], entry["tree_id"], sid, entry.get("user_id"),
                                    fix=(entry.get("latitude"), entry.get("longitude")))
        if wait:
            print(f"  REFUSED {entry['tree_id']} {entry['tree_name'][:40]}: {wait}. Left in the queue.")
            continue
        # A photograph already in the strip (live first) mailed them when it
        # went up; its promotion to the lead sends nothing more. queue_mail's
        # own 30-day bundling would catch most of these; this catches all.
        entry["_was_in_strip"] = bool(in_strip(entry))
        # An extra needs a name of its own or it would overwrite the lead's file.
        extra = verdict in ("add", "strip")
        if extra and in_strip(entry):
            # Already where `add` would put it (live first at the knock): the
            # verdict only closes the entry, and writes what the photo shows.
            mark_subject(entry, people_subject=posed, sign_subject=sign, people_shown=shown, tree_small=small)
            done[sid] = {"outcome": "added", "date": today, "tree_id": entry["tree_id"],
                         "city_slug": entry["city_slug"], "file": in_strip(entry), "reason": reason[:300],
                         "lat": entry.get("latitude"), "lon": entry.get("longitude")}
            counts["add"] += 1
            mark_status(sid, verdict, really)
            if look:
                print("  " + seasons_seen.set_seen(entry["city_slug"], entry["tree_id"], sid, look))
            print(f"  KEPT    {entry['tree_id']} {entry['tree_name'][:40]}: already in the strip, stays")
            continue
        if is_lead(entry):
            # ALREADY THE LEAD (2026-11-16): a reader-found tree went live with
            # this very photograph as its lead, and the sighting stayed in the
            # queue (fourteen of them that day). `add` would write it again
            # under a second name and push its own twin into the strip;
            # `approve` would rewrite the block, and for an accented name
            # (Préfargier) under a new file name. The verdict only closes it.
            lead = load(os.path.join(ROOT, "data", "cities", f"{entry['city_slug']}.json"), {"trees": []})
            url = next(((t.get("photo") or {}).get("url") or "" for t in lead.get("trees", [])
                        if t.get("id") == entry["tree_id"]), "")
            done[sid] = {"outcome": "published", "date": today, "tree_id": entry["tree_id"],
                         "city_slug": entry["city_slug"], "file": url.rsplit("/", 1)[-1],
                         "reason": reason[:300], "already_lead": True,
                         "lat": entry.get("latitude"), "lon": entry.get("longitude")}
            counts[verdict] += 1
            mark_status(sid, verdict, really)
            if look:
                print("  " + seasons_seen.set_seen(entry["city_slug"], entry["tree_id"], sid, look))
            print(f"  KEPT    {entry['tree_id']} {entry['tree_name'][:40]}: already the lead, stays")
            continue
        stem = f"{entry['tree_id']}-{slugify(entry['tree_name'])}"
        # THE TREE'S NAME BELONGS TO THE PHOTOGRAPH THAT HAD IT (2026-12-16,
        # lon_048): a reader's photograph that replaced a Commons lead took the
        # bare tree name, whose -500 and -1200 copies still showed the old one.
        fname = f"{stem}-{entry['sighting_id'][:8]}.jpg" if extra or page_photos(entry) else f"{stem}.jpg"
        try:
            w, h = write_image(src, os.path.join(PHOTOS, fname))
        except Exception as e:
            print(f"  {sid}: could not write the image ({e.__class__.__name__}: {str(e)[:80]})")
            continue
        block = photo_block(entry, w, h, reason, today, fname=fname, season_seen=look,
                            people_subject=posed, sign_subject=sign, people_shown=shown, tree_small=small)
        old_url = apply_to_city(entry, block, as_extra=verdict == "add", as_strip=verdict == "strip")
        dropped = drop_vendored(old_url) if old_url and old_url != block["url"] else 0
        done[sid] = {"outcome": "added" if extra else "published", "date": today,
                     "tree_id": entry["tree_id"], "city_slug": entry["city_slug"], "file": fname, "reason": reason[:300],
                     "lat": entry.get("latitude"), "lon": entry.get("longitude"),
                     # How many further photographs came with it: each needs a
                     # verdict of its own (reader_extras.py, preflight).
                     "extras": len(entry.get("extra_files") or [])}
        pin = pin_from_reader(entry["city_slug"], entry["tree_id"], entry.get("latitude"),
                              entry.get("longitude"), sid, entry.get("taken_at"), today)
        done[sid]["pin_checked"] = today
        if pin:
            print(f"  {pin}")
        counts[verdict] += 1
        mark_status(sid, verdict, really)
        published.append(entry)
        print(f"  {'ADDED' if extra else 'PUBLISHED'} {entry['tree_id']} {entry['tree_name'][:40]}: {fname} {w}x{h}"
              f"{f', replaced {old_url}' if old_url else ''}{f' ({dropped} vendored file(s) removed)' if dropped else ''}")
        if MAIL_WHEN_LIVE and really and not entry.get("_was_in_strip"):
            queue_mail(entry, today)
        elif not MAIL_WHEN_LIVE:
            print("  mail: off, a photograph going live sends no mail yet (MAIL_WHEN_LIVE)")
    # And any photograph published earlier whose tree still has a rough pin.
    for line in catch_up_pins(done, today):
        print(f"  {line}")
    # Judged entries leave the queue; the rest wait for the next pass.
    qdoc["queue"] = [e for e in qdoc.get("queue", []) if e["sighting_id"] not in done]
    save(QUEUE, qdoc)
    save(PROCESSED, processed)
    print(f"sightings publish: {counts['approve']} published, {counts['add']} added "
          f"beside an existing photograph, {counts['hold']} held, "
          f"{counts['reject']} rejected, {counts['other_tree']} another tree (now leads), "
          f"{counts['strip']} into the gallery behind the lead, "
          f"{len(qdoc['queue'])} still waiting")
    with_extras = [e["sighting_id"][:8] for e in published if e.get("extra_files")]
    if with_extras:
        print("Further photographs came with %s: python3 scripts/reader_extras.py --sheet out/tmp/x, "
              "look, --leave what stays off, then --apply (preflight refuses a push until each has a "
              "verdict)." % ", ".join(with_extras))
    if published:
        print("Now: python3 scripts/preflight.py, then commit data/cities, site/public/photos, "
              "data/photo-manifest.json, data/sighting-queue.json and data/sightings-processed.json together.")
        # Their words go on the page too (Hidde, 2026-10-22: "zonde om die
        # niet te gebruiken"): the notes these readers wrote that no story
        # quotes yet, printed here so the session that published the photo
        # writes the quote in the same commit.
        import subprocess
        for tid in sorted({e["tree_id"] for e in published}):
            subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "reader_words.py"),
                            "--tree", tid])
    return 0


if __name__ == "__main__":
    sys.exit(main())
