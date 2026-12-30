#!/usr/bin/env python3
"""appfit.py - measure the app's layout, the way qa.py measures the website's.

The website has had a fit check since 2026-08-18: the smoke test loads six pages
in a 375px frame and fails the deploy if anything runs past the right edge. The
app had nothing, so every layout fault reached Hidde's telephone before it
reached a check. This is that check for the app.

    python3 scripts/appfit.py            # run the UI test, then judge
    python3 scripts/appfit.py --dump X   # judge a dump made earlier

It reads the element frames that SweepFrames.swift prints for every screen and
looks for the three faults a screenshot does not reliably show a human:

  CLIPPED   something starts on the screen and ends past its edge. The reader
            sees a word cut in half. Horizontal shelves are exempt, because a
            shelf is MEANT to run off the edge, and they are detected rather
            than listed by hand: a scroll view whose own children reach past its
            right edge is a shelf.

  SMALL     a control under Apple's own 44 by 44 point minimum. Missing one of
            these is not a matter of taste, it is somebody's thumb missing the
            button three times in a row at the foot of a tree.

  EDGE      a photograph touching the screen edge on a page made of shelves
            (Discover), where everything stays inside the margin.
  DRIFT     two things that are meant to line up and are four points apart. This
            is the one Hidde keeps seeing and the one eyes are worst at: a
            heading at x=20 over a card at x=16 reads as "off" without reading
            as anything nameable. Only NEAR misses are reported, because a real
            inset is deliberate and large; a drift is small and is a mistake.
  TRAIL     the same near miss on the RIGHT edge (2026-10-20): cards ending at
            W-16 and one ending at W-20. Same exemptions, mirrored, plus
            leading-aligned text, whose right end is only where its words stop.

Every finding names the screen and the element, so the fix is a grep away.
"""

import argparse
import collections
import json
import os
import pathlib
import re
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
APP_DIR = ROOT / "ios" / "AncientTrees"

# The thresholds live in scripts/layout_rules.py since 2026-08-20, because the
# website's smoke test now applies the same three rules and a bar written down
# twice is two bars (Hidde: "zorgen dat de CI voor app en web dezelfde kwaliteit
# nastreven"). Same names, same numbers, both platforms.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from layout_rules import MIN_TAP, DRIFT_MAX, SAME  # noqa: E402

ROW = re.compile(
    r"^(?P<indent> *)(?:→)?(?P<type>[A-Za-z][\w ()'-]*?), "
    r"0x[0-9a-f]+, \{\{(?P<x>-?[\d.]+), (?P<y>-?[\d.]+)\}, "
    # `(?P<rest> .*)` here would need a SPACE after the frame and the dump has a
    # COMMA: `}}, identifier: 'heart'`. Every labelled element in the app failed
    # to parse because of it, so the first working version of this check
    # measured nothing but anonymous containers and reported the app clean.
    r"\{(?P<w>-?[\d.]+), (?P<h>-?[\d.]+)\}\}(?P<rest>.*)$")
LABEL = re.compile(r"label: '(.*?)'")
IDENT = re.compile(r"identifier: '(.*?)'")

TAPPABLE = {"Button", "Link", "Switch", "Slider", "SegmentedControl"}
# Elements that carry no visual of their own, so a drift in them is a container
# artefact rather than something a reader can see. SwiftUI's own spelling, taken
# from a real dump: "ScrollView", not "Scroll View", and the first version of
# this list used the wrong one throughout, which is why a ScrollView was
# reported as a drift on the sign-in sheet.
INVISIBLE = {"Application", "Window", "Other", "ScrollView", "CollectionView",
             "Table", "Cell", "NavigationBar", "TabBar", "Any", "Group"}
SCROLLERS = ("ScrollView", "CollectionView", "Table")

# What a person can actually SEE. Only these are judged, because a fault in a
# container repeats itself down every anonymous box inside it: one scroll view
# hanging 20 points over the edge reported itself 24 times, once per nameless
# wrapper, and none of those 24 lines named the thing a reader would notice.
# The leaf is the finding; the container is only how it got there.
VISIBLE = {"StaticText", "Image", "TextField", "SecureTextField", "SearchField",
           "TextView", "Toggle", "ProgressIndicator", "Icon"} | TAPPABLE

# iOS draws its own furniture into the same tree and some of it is enormous: a
# 2196 point wide backdrop behind the tab bar, and a dimming overlay hanging 120
# points off the left. Ours are never a multiple of the screen wide, and they do
# not carry Apple's identifiers.
SYSTEM_IDS = {"AdditionalDimmingOverlay", "PopoverDimmingView"}
# Apple's own furniture inside a sheet, by label: the little grey handle at the
# top is 24 points tall and always will be.
SYSTEM_LABELS = {"Sheet Grabber", "Legal"}

# Furniture we do not lay out and cannot fix. Apple draws its own "Legal" link
# into every MapKit view at 29 by 11 points, and a tab bar centres its items in
# equal columns rather than aligning them to the page's margin, so both would
# report forever without anything to do about either.
# And the navigation bar: Back, a toolbar's Cancel and Share are placed and
# sized by Apple (a toolbar button is 36 tall, Back starts at 16 whatever the
# page's inset is), so judging them judges iOS. Added 2026-08-21, when the
# first read of a green-free workflow found six of its findings were these.
# And the KEYBOARD. The search screen joined the measured list on 2026-08-25 and
# brought iOS's own keyboard with it, which reported a 37 by 54 dictation button
# and a shift key starting 4.5 points in. Both are Apple's, on a view we do not
# lay out and cannot change, and a check that reports the keyboard on every
# search screen forever is a check people learn to skim.
# A Form is Apple's too. Its section headers sit at 16 while our own pages
# start their content at 20, which is not a drift anybody introduced: it is the
# inset UIKit has used for grouped tables since before SwiftUI existed, and it
# is what every Settings screen on the phone looks like.
NOT_OURS = ("Map", "TabBar", "NavigationBar", "Keyboard", "KeyboardKey",
            "Table", "CollectionView")

# And Apple's onboarding overlays, which are not INSIDE the Keyboard element at
# all: the QuickPath introduction ("Speed up your typing by sliding your finger
# across the letters") hangs beside it, carrying a 224 by 21 Continue button that
# fails the 44 point floor. It shows the first time a keyboard appears on a fresh
# simulator, so it failed the gate on the CI runner (a fresh simulator every
# time) and never once on this desk, which is the worst kind of finding: real in
# the log, unreproducible where the fix would be made. Matched by an ancestor's
# identifier because the button itself carries none (2026-08-26).
NOT_OURS_IDS = ("UIContinuousPathIntroductionView",)

# What OFFSCREEN judges: words and what a person taps. Not photographs, which
# are cropped by design, and not the containers they sit in.
OFFSCREEN_TYPES = ("StaticText", "Button", "Link", "TextField", "SecureTextField")

# THE FLOATING BAR IS IN NO PAGE'S GRID, and only the DRIFT check cares. It
# still has to fit the screen and still has to clear 44 points; what it does
# not have to do is start where a page's text starts, because it floats OVER
# every page rather than sitting in one. It is inset symmetrically from both
# screen edges and distributes its icons inside itself.
#
# The evidence that this is the check asking the wrong question rather than a
# real fault: on 2026-08-26 it reported the bar on seven screens at once, and
# those screens start their content at 16, at 20 and at 28. No single value
# satisfies all three, so matching one means failing the other two forever.
# Moving the bar from 16 to 20 that evening silenced six findings and created
# seven.
# tab-feed joined 2026-12-10: the Feed tab came after this list, so its button
# was judged as page content and its centre-ish right edge read as a TRAIL.
FLOATS_OVER_PAGES = ("tab-map", "tab-discover", "tab-feed", "tab-my-trees", "tab-collect")

# THE PILLS ON A PHOTOGRAPH are inset from the photograph's corner, not set on
# the page's margin: Airbnb's one top-left badge, our TreeCard tag row
# (2026-10-04). The white "Seen" pill joined MineCard on 2026-10-08 and the
# check read its deliberate 10 point inset as a 10 point drift. Exempt from
# DRIFT only, by the identifiers SeenTag and the season chip carry.
# The tree page's map inset joined on 2026-10-20, the first time the RIGHT edge
# was measured: it sits 10 in from the hero photograph's bottom-right corner,
# Airbnb's photo-and-map swap, and read as a 10 point TRAIL against the page's
# 20. Inset from the photograph, like the pills; both hero branches carry it.
# "Pending" on a tree you added (2026-12-14) is the same pill, 6 in from its tile.
ON_A_PHOTO = ("tree-card-seen", "tree-map-swap", "tile-pending")


def inside(el, types, idents=()):
    p = el.parent
    while p is not None:
        if p.type in types or (idents and p.ident in idents):
            return True
        p = p.parent
    return False


class El:
    __slots__ = ("type", "x", "y", "w", "h", "label", "ident", "depth", "parent",
                 "_horizontal")

    def __init__(self, m):
        self.type = m.group("type").strip()
        self.x, self.y = float(m.group("x")), float(m.group("y"))
        self.w, self.h = float(m.group("w")), float(m.group("h"))
        rest = m.group("rest") or ""
        self.label = (LABEL.search(rest).group(1) if LABEL.search(rest) else "")
        self.ident = (IDENT.search(rest).group(1) if IDENT.search(rest) else "")
        self.depth = len(m.group("indent"))
        self.parent = None
        self._horizontal = False

    @property
    def right(self):
        return self.x + self.w

    @property
    def bottom(self):
        return self.y + self.h

    def name(self):
        who = self.ident or self.label or ""
        who = who.replace("\n", " ")
        if len(who) > 44:
            who = who[:41] + "..."
        return f"{self.type}{(' ' + repr(who)) if who else ''}"


def parse(dump):
    """Split the dump into screens, each a list of elements with parents set."""
    screens = []
    current = None
    for line in dump.splitlines():
        if line.startswith("<<<SWEEP "):
            parts = line.split(" ")
            name, size = parts[1], parts[2]
            root = next((p[5:] for p in parts[3:] if p.startswith("root=")), None)
            w, h = size.split("x")
            current = {"name": name, "w": float(w), "h": float(h), "els": [],
                       "root": root}
            continue
        if line.startswith("SWEEP>>>"):
            if current:
                screens.append(drop_scaled_background(drop_pushed_away_page(under_root(link(current)))))
            current = None
            continue
        if current is None:
            continue
        m = ROW.match(line)
        if m:
            current["els"].append(El(m))
    return screens


def drop_scaled_background(screen):
    """Throw away the page sitting SHRUNK behind a presented sheet.

    Found 2026-08-31, the first time this gate was pointed at iOS 18. It
    reported thirteen faults there against nought on iOS 26, and every one of
    them was this: iOS 18 scales the presenting view down behind a card sheet,
    so a 44 point button measures 40.2 and a control at x=32 reads at x=45.3.
    Both are the SAME factor, and the arithmetic settles it rather than any
    judgement: 101.5/111.0 and 40.2/44.0 are both 0.914, and scaling x about
    the middle of a 375 point screen predicts 45.3 against 45.3 measured.

    The button is 44. We were measuring it through a lens.

    Left alone, this is the worst kind of finding: it names real controls, it
    is reproducible, and acting on it would mean growing good layout to satisfy
    an artefact. The screen tells you plainly once you look at the tree, which
    is where the container is: `Other {{16.0, 30.0}, {343.0, 610.1}}` in a 375
    wide window, inset by the same amount on both sides.

    So: a near-full-screen element, high in the tree, inset evenly on left and
    right and scaled to between 0.88 and 0.97 of the window, is the presenting
    view rather than content. Its whole subtree goes. On a runtime that does
    not do this, nothing matches and nothing is dropped.
    """
    els = screen["els"]
    W, H = screen["w"], screen["h"]
    if not els or W <= 0 or H <= 0:
        return screen
    for el in els:
        if el.depth > 12:
            continue
        wr, hr = el.w / W, el.h / H
        if not (0.88 <= wr <= 0.97 and 0.88 <= hr <= 0.97):
            continue
        # Evenly inset left and right is what makes it a SCALED view rather
        # than a card that happens to be wide.
        if abs(el.x - (W - el.right)) > 2.0:
            continue
        doomed = {id(el)}
        for other in els:
            p = other.parent
            while p is not None:
                if id(p) in doomed:
                    doomed.add(id(other))
                    break
                p = p.parent
        kept = [e for e in els if id(e) not in doomed]
        if kept:
            screen["els"] = kept
            screen["scaled_background"] = round(wr, 4)
        return screen
    return screen


def drop_pushed_away_page(screen):
    """Throw away the page a push slid aside (iOS 18, 2026-12-23).

    UIKit parks the page underneath 30 per cent of the width off the left edge.
    iOS 26 leaves it out of the tree, iOS 18 keeps it, so Settings under
    Notifications was read as 80 things hanging off the left edge. A whole page
    parked at exactly that place goes with all it holds; a card of ours that
    hangs off the edge is not as wide and as tall as the screen."""
    W, H = screen["w"], screen["h"]
    doomed = set()
    for el in screen["els"]:
        if (id(el.parent) in doomed or (W > 0 and abs(el.x + 0.3 * W) <= 1.5
                                        and abs(el.w - W) <= 1 and el.h >= 0.9 * H)):
            doomed.add(id(el))
    kept = [e for e in screen["els"] if id(e) not in doomed]
    if kept:
        screen["els"] = kept
    return screen


def under_root(screen):
    """Keep only the elements under the screen's named root, when it has one.

    A sheet is measured on its own. Before this, the paywall's list was judged
    against Explore's hero chip behind it, and the contribute form against the
    profile it was opened from: a "drift" from something nobody could see.
    The whole tree is still dumped, because an element's own debugDescription
    prints the whole application regardless; the cut is made here, by
    ancestry, which the indentation gives us (2026-08-21).
    """
    root = screen.get("root")
    if not root:
        return screen
    roots = [el for el in screen["els"] if el.ident == root]
    if not roots:
        print(f"  (no element named {root!r} on {screen['name']}; judging the whole screen)")
        return screen
    top = roots[0]

    def under(el):
        p = el
        while p is not None:
            if p is top:
                return True
            p = p.parent
        return False

    screen["els"] = [el for el in screen["els"] if under(el)]
    # iOS 26 draws a sheet that is not at its large detent as a floating card,
    # eight points in from each edge, and draws the content inside it through
    # the same transform: a 44 point button in a 359 point wide sheet measures
    # 42.1. That is Apple's sheet, not our layout, so the measurements are read
    # back to layout points, and a control is small only when it is small in
    # the points we laid it out in.
    if 0 < top.w < screen["w"] * 0.99:
        screen["scale"] = top.w / screen["w"]
    return screen


def link(screen):
    """Set each element's parent from the indentation."""
    stack = []
    for el in screen["els"]:
        while stack and stack[-1].depth >= el.depth:
            stack.pop()
        el.parent = stack[-1] if stack else None
        stack.append(el)
    return screen


# Pages made of shelves, by their sweep name: one left edge, nothing bleeds.
SHELF_PAGES = {"explore"}


# UISwitch as iOS 26 and as iOS 18 draw it.
NATIVE_SWITCH = ((63, 28), (51, 31))


def apples_switches(screen):
    """UISWITCH HAS ONE SIZE AND CANNOT BE MADE TALLER (2026-12-22): 63 by 28 on
    iOS 26, 51 by 31 on iOS 18, as the segmented control's 32 (check). A switch
    of any other size is ours and still judged.

    SwiftUI's Toggle reports a second Switch around the words and the switch.
    Its ends are the glyph's and the switch's, never a margin; its height is
    Apple's only when the words are one line. Returns (ids free of the size
    rule, ids free of the edge rule)."""
    scale = screen.get("scale", 1.0)
    size, edge = set(), set()
    for el in screen["els"]:
        # At full size too: a wall drawn over a scaled-down sheet is not scaled.
        if el.type == "Switch" and any(abs(el.w - w * k) <= 1 and abs(el.h - h * k) <= 1
                                       for w, h in NATIVE_SWITCH for k in (scale, 1.0)):
            size.add(id(el))
            edge.add(id(el))
            row = el.parent
            while row is not None and row.type != "Switch":
                row = row.parent
            if row is not None:
                edge.add(id(row))
                if abs(row.h - el.h) <= 1:
                    size.add(id(row))
    return size, edge


def _under_the_search(el, els):
    """True for the map's own button while the search lies over it: the open
    search is an opaque page whose results list (a ScrollView, 'map-search')
    covers the map, so nobody sees or reaches for that button. The nightly
    iOS 18 run was red on it five times with nothing wrong on the screen
    (2026-12-30). With the search closed the button is judged as ever."""
    return inside(el, (), ("tree-map",)) and any(
        e.type == "ScrollView" and e.ident == "map-search"
        and e.x <= el.x and e.y <= el.y and e.right >= el.right and e.bottom >= el.bottom
        for e in els)


def in_shelf(el):
    """True when something above this element is a horizontal scroller."""
    p = el.parent
    while p is not None:
        if getattr(p, "_horizontal", False):
            return True
        p = p.parent
    return False


def _under(el, ancestor):
    p = el.parent
    while p is not None:
        if p is ancestor:
            return True
        p = p.parent
    return False


def mark_shelves(screen):
    """Find the horizontal shelves, and ONLY the horizontal shelves.

    The first version called any scroller a shelf as soon as one child spilled a
    single point over its edge, and a row of buttons whose first one starts at
    x=-3.5 spills exactly like that. The tree page's action bar was therefore
    exempted from every check, and the check missed a heart button hanging four
    points off the right of the screen, which is the precise bug this whole file
    exists to catch.

    A real shelf is not a few points wider than its frame, it is wider than it
    by more than rounding: there are more cards than fit.

    The line was half a screen of overflow, and that was too generous by
    accident. Two walk cards at 230 points plus a 12 point gap span 472 in a
    375 point scroller, which is a shelf by any reading and did not clear
    375 * 1.5, so the second card was reported CLIPPED. It only passed before
    2026-08-25 because a padlock wrapper stretched every card to full width and
    inflated the span, which is to say the check was being satisfied by the bug
    it should have been reporting. Ten percent still excludes what the 1.5 rule
    was written for: the tree page's action bar spills about four points, and
    the heart hanging off its right edge stays a finding.
    """
    kids = collections.defaultdict(list)
    for el in screen["els"]:
        if el.parent is not None:
            kids[id(el.parent)].append(el)
    for el in screen["els"]:
        el._horizontal = False
        if el.type in SCROLLERS and el.w > 0:
            children = kids.get(id(el), [])
            if not children:
                continue
            span = max(c.right for c in children) - min(c.x for c in children)
            if el.ident.endswith("-shelf"):
                # A lazy stack inside a declared shelf reports a box as wide as
                # the cards it has drawn, not the row: the Highlights' was 252
                # with one card and 402 with four (CI, 2026-11-12, every card
                # past the second called CLIPPED). So a declared shelf measures
                # everything inside it, which only a declared one may.
                inner = [d for d in screen["els"] if d is not el and _under(d, el)]
                if inner:
                    span = max(span, max(d.right for d in inner) - min(d.x for d in inner))
            # A row DECLARED as a shelf by its identifier ("...-shelf") scrolls
            # by design even when it is only a little wider than the screen:
            # the map's four filter chips spill 13 points on iOS 18, which is
            # how a chip row says it scrolls (2026-10-13). Undeclared rows keep
            # the ten percent rule, so the tree page's four-point spill stays a
            # finding.
            declared = el.ident.endswith("-shelf") and span > el.w
            el._horizontal = declared or span > el.w * 1.1


def centred(el, W):
    """True for something laid out around the screen's centre line.

    Centred content shares a centre, not a left edge: a headline, a sentence
    and a button all centred in the same margins start at 34.5, 43 and 30,
    because each starts where its own width puts it. The location primer is
    built that way, as permission screens are, and the left-edge rule has
    nothing to say about it. Full-width things are not centred in this sense,
    because they also have a left edge to keep.
    """
    return abs((el.x + el.w / 2) - W / 2) <= 2.0 and el.w < W * 0.88


def centred_in_button(el, els):
    """True for a label centred inside the button that holds it (2026-10-10).

    A button's words start wherever the button's width and the words' own
    width put them, exactly as centred() says of a centred headline, so the
    tree page's "Take me there · 2166 km" starting at 28.5 inside a button that
    starts at 20 is the label being centred, not the page losing its edge.
    """
    if el.type not in ("StaticText", "Image"):
        return False
    for b in els:
        if b is el or b.type != "Button":
            continue
        if (b.x <= el.x and el.x + el.w <= b.x + b.w + 0.5 and b.y <= el.y
                and el.y + el.h <= b.y + b.h + 0.5
                and abs((el.x + el.w / 2) - (b.x + b.w / 2)) <= 2.0):
            return True
        # A GLYPH AND ITS WORD ARE CENTRED TOGETHER (2026-12-16): "Collect" in
        # the tree page's bar ends at W-31 because the camera stands before it,
        # and the pair sits exactly in the middle. Only what lies inside this
        # same button counts, and the pair must be centred as strictly.
        if b.x <= el.x and el.right <= b.right + 0.5 and b.y <= el.y and el.bottom <= b.bottom + 0.5:
            pair = [e for e in els if e.type in ("StaticText", "Image") and e.w > 0
                    and b.x <= e.x and e.right <= b.right + 0.5
                    and b.y <= e.y and e.bottom <= b.bottom + 0.5]
            if (any(e.type == "Image" for e in pair)
                    and abs((min(e.x for e in pair) + max(e.right for e in pair)) / 2
                            - (b.x + b.w / 2)) <= 2.0):
                return True
    return False


def cropped_by_its_card(el, W):
    """A `.fill` photograph wider than the card that clips it (2026-10-10).

    XCUITest reports the size the picture wants, not the crop a person sees,
    so a wide photo in a card reads as hanging past the card on both sides.
    Overflow nobody can see is not a fault: only an Image, only inside a
    parent that itself fits the screen. Used by CLIPPED and, since 2026-12-09,
    by DRIFT and TRAIL too: the map's pin card turned 3:2 that day and a wide
    photograph in it read as starting at 9.5 against the page's 16, while the
    screenshot showed it sitting exactly in the card.
    """
    if el.type != "Image" or el.parent is None:
        return False
    p = el.parent
    if p.x < -SAME or p.right > W + SAME:
        return False
    # THE PIN CARD'S SQUARE (2026-12-24): 96 wide, 8 inside the card, with the words
    # beside it, so the parent is the whole card and never narrower than the picture.
    # A 3:2 photograph reads 150 wide from x=-3 and is seen as the square. Only at
    # exactly that height and centred on exactly that square; anything else is judged.
    if (p.ident == "place-card" and abs(el.h - 96) <= 1
            and abs(el.y - (p.y + 8)) <= 1
            and abs((el.x + el.w / 2) - (p.x + 8 + 48)) <= 1):
        return True
    return el.w > p.w


def check(screen, large=False):
    findings = []
    W = screen["w"]
    mark_shelves(screen)
    switches, _ = apples_switches(screen)
    els = screen["els"]
    # The floating bar, by the identifiers its own items carry. It is drawn
    # over every page, so anything it covers is unusable however well laid out.
    bars = [e for e in els if e.ident in FLOATS_OVER_PAGES]

    for el in els:
        if (el.w <= 0 or el.h <= 0 or el.ident in SYSTEM_IDS
                or el.label in SYSTEM_LABELS
                or el.label in FRAMEWORK_CONTROLS
                or map_annotation(el)):
            continue
        if el.type not in VISIBLE or inside(el, NOT_OURS, NOT_OURS_IDS):
            continue
        # Nothing of ours is half again as wide as the phone. What is, is
        # Apple's: the backdrop behind the tab bar measures 2196 points.
        if el.w > W * 1.5:
            continue
        on_screen = el.x < W - SAME and el.y < screen["h"]
        if not on_screen:
            continue

        # Off the LEFT edge counts too, and is how the tree page's "Take me
        # there" button sat at x=-3.5 without anyone noticing.
        # A wide photograph cropped by a card that sits on the screen reads as
        # hanging past it on BOTH sides (cropped_by_its_card); the right edge
        # had that exemption since 2026-10-10, this one since 2026-12-14
        # (Discover on iOS 18, an Image at x=-21 inside a tile at 16).
        if el.x < -SAME and not in_shelf(el) and not cropped_by_its_card(el, W):
            findings.append(("CLIPPED", el,
                             f"starts at x={el.x:.0f}, so it hangs off the left edge"))

        # EDGE: A PHOTOGRAPH AGAINST THE SCREEN'S EDGE ON A PAGE OF SHELVES
        # (Hidde, 2026-10-10: "het klopt weer niet op de discover pagina").
        # Edge to edge is for a page that IS a grid, My trees; a page made of
        # shelves keeps one left edge, the margin, as the App Store, Airbnb and
        # AllTrails do and as the website's BAND check already insists.
        # Discover bled three grids to the edge between rounded shelves and
        # its left edge jumped in and out down the page. Judged on the tile
        # (the image's parent) when the image is a crop inside it. Horizontal
        # shelves are exempt: they scroll, and start at the margin at rest.
        if (el.type == "Image" and screen["name"].split("@")[0] in SHELF_PAGES
                and not in_shelf(el)):
            box = el.parent if (el.parent is not None and el.w > el.parent.w) else el
            if box.x < 8:
                findings.append(("EDGE", el,
                                 f"a photograph starts at x={box.x:.0f} on a page of "
                                 f"shelves; keep it inside the 16 point margin"))

        # A PHOTOGRAPH CROPPED BY ITS OWN CARD (2026-10-10). A `.fill` image
        # reports the size its picture wants, and XCUITest lists it even when
        # SwiftUI hides it, so a landscape photograph in a 3:4 tile in the
        # third column of a grid read as 48 points off the screen while the
        # tile around it, which is what clips it, sat exactly on the edge.
        # The same reasoning as the shelf exemption: overflow nobody can see
        # is not a fault. Only an Image, only inside a parent that itself fits.
        if cropped_by_its_card(el, W):
            continue

        if el.right > W + SAME and not in_shelf(el):
            findings.append(("CLIPPED", el,
                             f"ends at {el.right:.0f} on a {W:.0f} point screen, "
                             f"so {el.right - W:.0f} points are off the edge"))

        # OFF THE TOP OR THE FOOT, WHERE NOTHING SCROLLS (2026-12-18). The
        # sign-in wall at the largest text size on an iPhone SE stood 85
        # points taller than the screen: the icon at y=-10 and the Privacy
        # link past the bottom, and every rule above looked only sideways.
        # Only text and controls that are partly on the screen and inside no
        # scroll container: in a list the next line below the edge is a
        # flick away, here it is gone.
        if (el.type in OFFSCREEN_TYPES and el.bottom > 0
                and not inside(el, ("ScrollView", "Table", "CollectionView"))):
            if el.bottom > screen["h"] + SAME:
                findings.append(("OFFSCREEN", el,
                                 f"ends at y={el.bottom:.0f} on a {screen['h']:.0f} point "
                                 f"screen and nothing here scrolls"))
            elif el.y < -SAME:
                findings.append(("OFFSCREEN", el,
                                 f"starts at y={el.y:.0f}, above the screen, and "
                                 f"nothing here scrolls"))

        # BURIED: a control that is on the screen, the right size and in the
        # right column, and that a person still cannot use because the
        # floating bar is drawn on top of it.
        #
        # This is the check that was missing, and it is the reason a sheet
        # opening too low reached his telephone with the stats row and the top
        # of the list under the bar (2026-08-27: "hoe kan dit er doorheen
        # glippen"). Every other rule here asks a question about geometry.
        # None of them asks whether you can reach the thing.
        # NOT WHAT YOU CAN SCROLL CLEAR. A card at the bottom of a list is
        # under the bar in this photograph and one flick away from not being,
        # which is true of every list on every phone and is not a fault. Only
        # something that CANNOT move is buried: a sheet's fixed header, an
        # action bar, a control pinned to the screen. That distinction is the
        # whole value of the check, and without it the first run reported the
        # heart on the last visible card on nearly every screen.
        if (el.ident not in FLOATS_OVER_PAGES and el.type in TAPPABLE
                and not inside(el, ("ScrollView", "Table", "CollectionView"))
                and not _under_the_search(el, els)):
            for bar in bars:
                overlap = min(el.bottom, bar.bottom) - max(el.y, bar.y)
                across = min(el.right, bar.right) - max(el.x, bar.x)
                if overlap > 6 and across > el.w * 0.5:
                    findings.append(("BURIED", el,
                                     f"sits under the floating bar for "
                                     f"{overlap:.0f} points, so it cannot be tapped"))
                    break

        min_tap = MIN_TAP * screen.get("scale", 1.0)
        # APPLE'S OWN SEGMENTED CONTROL IS 32 POINTS TALL and always has been:
        # it is the height UIKit ships, the height Photos, Files and the App
        # Store all show, and it cannot be made 44 without drawing our own.
        # Reporting it, and its segments, means three findings on every screen
        # that carries one, forever, about a control nobody here laid out.
        # This is the same judgement as the keyboard above rather than a new
        # one: the gate is about OUR geometry.
        if el.type == "SegmentedControl" or inside(el, ("SegmentedControl",)):
            continue
        if id(el) in switches:
            continue
        # A LINK INSIDE A SENTENCE is a line of text, not a control (2026-10-02).
        # The sign-in sheet's "By continuing you agree to the Terms and the
        # Privacy notice" carries two markdown links, each the height of a
        # footnote line, and the gate reported them as 4 SMALL findings on
        # every run since the sheet was redesigned on 2026-10-01. Apple's own
        # consent sheets (Sign in with Apple, the App Store's terms line) set
        # their terms exactly this way, and a 44-point inline link does not
        # exist. Matched narrowly: a Link whose label is one of our own page
        # URLs and whose height is a line of text, so a small BUTTON is still
        # reported. The same judgement as the segmented control above.
        if (el.type == "Link" and str(el.ident or el.label).startswith("https://ancienttrees.app/")
                and el.h < 28 * screen.get("scale", 1.0)):
            continue
        if el.type in TAPPABLE and (el.w < min_tap - SAME or el.h < min_tap - SAME):
            findings.append(("SMALL", el,
                             f"{el.w:.0f} by {el.h:.0f}, under Apple's 44 by 44"))

    # OFFSCREEN judges the largest text size only for now, the run it was
    # found and checked clean on (iPhone SE, iOS 18, 2026-12-18). At ordinary
    # sizes a sheet at a lower detent may hold fixed content past the foot;
    # widen it after one clean ordinary sweep on every phone.
    if not large:
        findings = [f for f in findings if f[0] != "OFFSCREEN"]
    findings += edge_drift(screen, els, "left")
    findings += edge_drift(screen, els, "right")
    if large:
        # At the largest text sizes alignment is not the question (a heading
        # that wraps moves by design); what breaks is words running into words
        # and off the screen. SMALL stays: a control only grows with the text.
        findings = [f for f in findings if f[0] in ("CLIPPED", "SMALL", "BURIED", "OFFSCREEN")
                    # The terms link inside the sign-in sentence grows with
                    # the text past the 28 point line the SMALL exemption
                    # allows; it is still a line of text, not a button.
                    and not (f[0] == "SMALL" and f[1].type == "Link"
                             and str(f[1].ident or f[1].label).startswith("https://ancienttrees.app/"))]
        findings += overlaps(screen)
    return findings


# THE LARGEST TEXT SIZES (escaped bug of 2026-11-25: My trees' follower count
# ran over the person's name at a large text size, found by the release walk's
# hand pass because no machine ran the app that way). `--large-text` sets the
# simulator's text size to this before the sweep and judges words that run
# into other words, which no rule above asks.
LARGE_TEXT = "accessibility-extra-large"
OVERLAP_MIN = 4.0  # points both ways; a descender brushing a line is not one


def _ancestor(a, b):
    p = b.parent
    while p is not None:
        if p is a:
            return True
        p = p.parent
    return False


def _scroller(el):
    p = el.parent
    while p is not None:
        if p.type in SCROLLERS:
            return p
        p = p.parent
    return None


def _chain(el):
    out = []
    while el is not None:
        out.append(el)
        el = el.parent
    return out[::-1]  # root first


def _stacked_layers(a, b, W, H):
    """True when a and b sit in two different screen-sized siblings."""
    ca, cb = _chain(a), _chain(b)
    i = 0
    while i < min(len(ca), len(cb)) and ca[i] is cb[i]:
        i += 1
    if i >= len(ca) or i >= len(cb):
        return False
    la, lb = ca[i], cb[i]
    full = lambda e: e.w >= W - SAME and e.h >= H * 0.85  # noqa: E731
    return full(la) and full(lb)


def _tag_on_its_tile(tag, tile):
    """True when `tile` is the text that names the whole tile `tag` sits on:
    the same parent, exactly the parent's frame, the tag wholly inside it."""
    p = tag.parent
    return (tag.ident in ON_A_PHOTO and p is not None and tile.parent is p
            and abs(tile.x - p.x) < SAME and abs(tile.y - p.y) < SAME
            and abs(tile.w - p.w) < SAME and abs(tile.h - p.h) < SAME
            and tag.x >= tile.x and tag.right <= tile.right
            and tag.y >= tile.y and tag.bottom <= tile.bottom)


def overlaps(screen):
    """OVERLAP: two pieces of text drawn over each other."""
    W, H = screen["w"], screen["h"]
    texts = [e for e in screen["els"]
             if e.type == "StaticText" and e.w > 0 and e.h > 0
             and e.x < W - SAME and e.y < H and e.bottom > 0
             and e.label not in SYSTEM_LABELS
             and not inside(e, NOT_OURS, NOT_OURS_IDS) and not in_shelf(e)]
    out = []
    for i, a in enumerate(texts):
        for b in texts[i + 1:]:
            if _ancestor(a, b) or _ancestor(b, a):
                continue
            # ONLY TEXT THAT MOVES TOGETHER. A list scrolling under the
            # floating tab bar, a page's facts under its pinned "Take me
            # there" bar, a page behind a sheet: one of the two scrolls clear
            # of the other, the BURIED rule's reasoning. The first large-text
            # sweep (2026-11-26) reported 40 of those and nothing else; text
            # in one scroll container (or both fixed) cannot move apart.
            if _scroller(a) is not _scroller(b):
                continue
            if inside(a, (), FLOATS_OVER_PAGES) or inside(b, (), FLOATS_OVER_PAGES):
                continue
            # A full-screen cover over a page ("Where is it really?" over the
            # tree page): the two paths part at two screen-sized layers, and
            # the page below is not what anybody reads.
            if _stacked_layers(a, b, W, H):
                continue
            # A tag on a photo tile, and the tile's own words: a collected tile
            # is one element named after its city, the size of the whole tile,
            # so a pill on it always lies inside "Amsterdam" (2026-12-16, red
            # on iOS 18 twice with nothing overlapping on the screen).
            if _tag_on_its_tile(a, b) or _tag_on_its_tile(b, a):
                continue
            # The same words twice (a label and its accessibility copy) sit
            # on one frame; that is one piece of text, not two.
            if (a.label == b.label and abs(a.x - b.x) < SAME
                    and abs(a.y - b.y) < SAME):
                continue
            dx = min(a.right, b.right) - max(a.x, b.x)
            dy = min(a.bottom, b.bottom) - max(a.y, b.y)
            if dx > OVERLAP_MIN and dy > OVERLAP_MIN:
                out.append(("OVERLAP", a,
                            f"runs into {b.name()} by {dx:.0f} by {dy:.0f} points"))
    return out


def edge_of(el, W, side):
    """Distance from the screen's own edge on that side: x, or W minus right."""
    return el.x if side == "left" else W - el.right


def waiting_below_the_screen(el, H):
    """True for an element inside a container whose top is at or below the
    screen's bottom edge.

    A PAGE DRAWN AHEAD IS NOT THE GRID (2026-12-10). Since 12b41ac9c the tree
    page is laid out under the screen while a pin's card shows, so it can rise
    from the card at once. Its ten lines at the 20 point margin outvoted the
    card at Apple Maps' 16 and appfit called the card the drift, on every run.
    Nobody can see that page until it rises, and then it is measured as the
    "tree" screen. Judged on the container rather than the element itself, so a
    long page that merely runs on past the fold is still measured as before.
    """
    # Its pinned bar ("Take me there", the heart) hangs under the screen too,
    # outside any scroll view: something that cannot scroll and starts below
    # the screen is not on it.
    if el.y >= H - SAME and not inside(el, ("ScrollView", "Table", "CollectionView")):
        return True
    p = el.parent
    while p is not None:
        if p.type in ("ScrollView", "Other", "Table", "CollectionView") and p.y >= H - SAME:
            return True
        p = p.parent
    return False


def edge_drift(screen, els, side):
    """DRIFT on one edge, or TRAIL on the other (2026-10-20).

    The left edge was the only one measured until 2026-10-20, when the map
    tab's tapped-pin sheet reached Hidde with its cross floating off the right
    edge of the card under it ("slordig") and nothing had caught it. The right
    edge is the same question asked from the other side: things that end at
    W-16 and one that ends at W-20 is the same near miss as a heading at 20
    over a card at 16. Same exemptions, mirrored.
    """
    W = screen["w"]
    kind = "DRIFT" if side == "left" else "TRAIL"
    # Leading edges. Only real content: something with width, on screen, and of
    # a type a reader can actually see.
    lefts = collections.defaultdict(list)
    _, switches = apples_switches(screen)
    for el in els:
        if id(el) in switches:
            continue
        # The same exemptions the size loop above applies, and it did not:
        # Apple's keyboard and its own map furniture were exempt from CLIPPED
        # and SMALL and reported for DRIFT, so the search screen's finding was
        # the "Next keyboard" key (2026-08-25). One list of what is not ours.
        if el.ident in SYSTEM_IDS or el.label in SYSTEM_LABELS \
                or el.label in FRAMEWORK_CONTROLS or map_annotation(el):
            continue
        # WIDER THAN A TOUCH TARGET. 48, not 40.
        #
        # A 44 by 44 icon button's left edge is set by whatever encloses it, not
        # by the page: the search field is a capsule with the page's 16 points
        # outside it and 6 inside, so its back arrow starts at 22, and calling
        # that a 6 point drift asks for the icon to sit flush against the pill
        # (2026-08-25). This check is about the margins of text and cards, and
        # those are all far wider than a thumb.
        e = edge_of(el, W, side)
        if (el.type not in INVISIBLE and el.type not in NOT_OURS and el.w > 48 and el.h > 4
                and 0 <= e < W / 2 and not in_shelf(el)
                and el.ident not in FLOATS_OVER_PAGES and el.ident not in ON_A_PHOTO
                # A link inside a sentence ends where the sentence wraps, so its
                # edge is no margin (the exemption the size loop makes too;
                # 2026-12-17, "Privacy notice" against the mail box's words).
                and not (el.type == "Link" and el.h < 28 * screen.get("scale", 1.0)
                         and str(el.ident or el.label).startswith("https://ancienttrees.app/"))
                and not inside(el, NOT_OURS, NOT_OURS_IDS) and not centred(el, W)
                and not centred_in_button(el, els)
                and not cropped_by_its_card(el, W)
                and not waiting_below_the_screen(el, screen["h"])
                and not (side == "right" and ragged(el, els, W))):
            lefts[round(e * 2) / 2].append(el)
    findings = []
    if lefts:
        dominant = max(lefts, key=lambda x: len(lefts[x]))

        for x, group in sorted(lefts.items()):
            gap = abs(x - dominant)
            # Below two points is the shape of the glyphs, not the layout: a
            # line of text reports the bounds of its letters, so one string
            # starting at 0.5 and another at 1.5 is the difference between an F
            # and a J rather than a mistake anyone made.
            if 2.0 <= gap <= DRIFT_MAX:
                # THE MEASUREMENTS, not only the verdict. A DRIFT that says
                # "x=25.5 against x=22" tells you something is off and nothing
                # about whether it is a layout fault or the exemption missing
                # by a hair, and the difference decides whether you change the
                # screen or the check. Two runs on 2026-09-01 changed the
                # sign-in sheet on that finding, the second one breaking the
                # screen to satisfy it, and neither could see that the element
                # centres exactly on the screen's middle on iOS 18.6 while
                # measuring three points off it on 18.5 (the OS CI's floor job
                # runs, which no desk here has installed).
                #
                # centre and half-width are what centred() reads, so printing
                # them says in one line why the exemption did or did not apply.
                el = group[0]
                verb, at = (("starts", "x=") if side == "left"
                            else ("ends", "W-"))
                findings.append((kind, el,
                                 f"{verb} at {at}{x:g} while {len(lefts[dominant])} "
                                 f"other things on this screen {verb[:-1]} at {at}{dominant:g}"
                                 + (f", and {len(group) - 1} more like it" if len(group) > 1 else "")
                                 + f" [w={el.w:g}, centre={el.x + el.w / 2:g} "
                                   f"vs screen {W / 2:g}, w/W={el.w / W:.3f}]"))
    return findings


def ragged(el, els, W):
    """True for words whose right end is wherever the sentence runs out.

    Leading-aligned text has one edge, the left. Where a line of it ENDS is
    the length of the words, so "Oak" and "Pedunculate Oak" stacked at x=16
    end 90 points apart and neither is a fault. The right edge only means
    something for text set against it: a value at the end of a row, a
    trailing count. So text that starts on a left edge something else on the
    screen also starts on is read as leading-aligned and has no right edge
    to keep. Cards, buttons, fields and photographs keep both.
    """
    if el.type != "StaticText":
        return False
    # WORDS BESIDE A SMALL ICON (2026-12-29): "Saved in your trees. We're looking
    # into it for the map." behind its check mark. Nothing else starts where those
    # words start, and they too end where the line breaks. The row itself, read as
    # one element, begins with the icon.
    for o in els:
        if o.type == "Image" and o.w <= 24 and -4 <= o.y - el.y <= 12:
            if 0 < el.x - o.right <= 12 or (o.parent is el and abs(o.x - el.x) <= SAME):
                return True
    return any(o is not el and o.w > 0 and abs(o.x - el.x) <= SAME
               and o.type not in INVISIBLE for o in els)


DUMP_NAME = "appfit-frames.txt"

# Set once the app is built for testing, so a second phone reuses the build.
_BUILT = []
_RETRIED = []  # one second sweep per run, never a loop


def run_test(device, scratch, large=False):
    """Run the dumping UI test and read the file it leaves behind.

    A FILE rather than the test's output, because XCTest does not forward a
    test's standard output to xcodebuild: the first version of this printed
    fourteen screens of measurements into a result bundle and reported that the
    test produced nothing.
    """
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import appsweep

    if "-" in device and len(device) == 36:
        udid = device
    else:
        # sweep_devices() carries the OS version in the name, so a phone is
        # looked up in that list rather than in DEVICES: the same model on two
        # runtimes is two phones and only the full name tells them apart.
        match = [d for d in appsweep.sweep_devices() if d[0] == device]
        if match:
            udid = appsweep.udid_for(*match[0])
        else:
            udid = appsweep.udid_for(
                device, dict(appsweep.DEVICES).get(device, ""))
        # A device simctl just created is not always immediately resolvable
        # by xcodebuild's own "-destination id=..." matching, which failed
        # outright ("Unable to find a device matching the provided
        # destination specifier") on the floor job's first run against a
        # brand new iOS 18 device, 2026-08-31. Booting registers it fully;
        # appsweep.py's own main() already does this before using a device
        # it just created, this brings run_test() in line with that.
        appsweep.boot(udid)
    if large:
        appsweep.boot(udid)
        subprocess.run(["xcrun", "simctl", "ui", udid, "content_size", LARGE_TEXT],
                       capture_output=True, text=True)
    device_dir =pathlib.Path.home() / "Library/Developer/CoreSimulator/Devices" / udid
    for stale in device_dir.rglob(DUMP_NAME):
        stale.unlink()

    from worktree_guard import guard
    guard("running the app's UI test")
    dd = pathlib.Path(scratch) / "dd"
    # BUILT ONCE, OUTSIDE THE CLOCK (2026-10-15). This used to be one
    # `xcodebuild test` per phone, so the 20-minute hang guard below timed the
    # build AND the sweep together. On the CI runner a GREEN run already took
    # 16 to 17 minutes per phone (2026-10-14, run 38581205917), and every run
    # that landed on a slower runner after it was killed at 20 and reported as
    # a hang. Locally the same sweep passes in four minutes with no screen
    # failing. Nothing hung; the budget had no headroom left.
    if not _BUILT:
        t0 = time.monotonic()
        print("building for testing", flush=True)
        try:
            b = subprocess.run(
                ["xcodebuild", "build-for-testing",
                 "-scheme", "AncientTrees",
                 "-destination", f"platform=iOS Simulator,id={udid}",
                 "-derivedDataPath", str(dd),
                 "CODE_SIGNING_ALLOWED=NO", "CODE_SIGNING_REQUIRED=NO",
                 "CODE_SIGN_IDENTITY="],
                cwd=APP_DIR, capture_output=True, text=True, timeout=1800)
        except subprocess.TimeoutExpired:
            sys.exit("xcodebuild build-for-testing hung past 30 minutes and was killed")
        if b.returncode != 0:
            for line in (b.stdout + b.stderr).splitlines():
                if "error:" in line or "BUILD FAILED" in line:
                    print("  " + line)
            sys.exit("the app did not build for testing")
        print(f"  built in {(time.monotonic() - t0) / 60:.1f} min", flush=True)
        _BUILT.append(True)
    t0 = time.monotonic()
    print(f"running SweepFrames on {device}, this takes a few minutes", flush=True)
    # A HARD TIMEOUT, found missing 2026-08-30 the expensive way: a hang here
    # ran the whole 110-minute CI job to its own timeout rather than failing
    # in the "few minutes" the comment above promises, and a job-level kill
    # leaves no error message at all, just a run stuck "in progress" for an
    # hour and forty minutes. It times the sweep alone now (the build is
    # above), and 30 minutes is about twice the slowest green sweep the CI
    # runner has produced, so a real hang still fails here while a slow
    # runner no longer does.
    try:
        r = subprocess.run(
            ["xcodebuild", "test-without-building",
             "-scheme", "AncientTrees",
             "-destination", f"platform=iOS Simulator,id={udid}",
             "-derivedDataPath", str(dd),
             "-only-testing:AncientTreesUITests/SweepFrames",
             # WITHOUT THIS THERE IS NOTHING TO READ. Xcode runs UI tests on a
             # throwaway CLONE of the simulator and deletes it when the run ends,
             # taking the file with it. The test passed three times and left
             # nothing behind before this line existed.
             "-parallel-testing-enabled", "NO",
             # testmanagerd drops the connection to the app under way on this
             # runner sometimes ("Lost connection to the application (pid
             # ...)"), same as the flake the main test job already retries
             # for with this exact flag pair (2026-09-01, CI run 33551233001:
             # the whole floor job's layout step died on this with no code
             # change anywhere near it). One retry is the standard mitigation
             # for a dropped XCTest connection, not a real second failure.
             "-retry-tests-on-failure", "-test-iterations", "2",
             # The CI runner has no signing identity and does not need one to run a
             # simulator test.
             "CODE_SIGNING_ALLOWED=NO", "CODE_SIGNING_REQUIRED=NO",
             "CODE_SIGN_IDENTITY="],
            cwd=APP_DIR, capture_output=True, text=True, timeout=1800)
    except subprocess.TimeoutExpired:
        _default_text(udid, large)
        subprocess.run(["xcrun", "simctl", "shutdown", udid],
                       capture_output=True, text=True)
        sys.exit("xcodebuild test hung past 30 minutes and was killed; "
                 "this used to run the whole CI job to its 110-minute "
                 "timeout instead of failing here")

    # ONE SIMULATOR BOOTED AT A TIME. xcodebuild boots the destination and
    # leaves it booted, so walking two phones meant the second one started
    # while the first was still running, and the runner cannot carry two.
    # That is not a guess: the workflow's own test step already records this
    # exact failure and its cause ("two apps launching at once took 60 to 110
    # seconds each and then 'did not have a process ID'"), and it is why the
    # layout gate went red in CI on 2026-08-26 while passing on every desk,
    # because a desk runs `--device` and measures one phone.
    _default_text(udid, large)
    subprocess.run(["xcrun", "simctl", "shutdown", udid],
                   capture_output=True, text=True)
    print(f"  swept in {(time.monotonic() - t0) / 60:.1f} min", flush=True)

    found = sorted(device_dir.rglob(DUMP_NAME), key=lambda p: p.stat().st_mtime)
    if not found:
        # SAY WHY, THEN TRY ONCE MORE (2026-11-18). The nightly run of 11-17
        # (44201890544) failed here with nothing printed: no "error:" line, no
        # "TEST FAILED", while the very next step rendered all 39 screens on
        # the same simulator and three runs that day were green. So the test
        # process went away without a word, the flake the retry flags above
        # cover only when XCTest itself notices. Print the tail so the next
        # one names its cause, and sweep a second time before calling it red.
        out = (r.stdout + r.stderr).splitlines()
        hits = [l for l in out if "error" in l.lower() or "fail" in l.lower()
                or "lost connection" in l.lower() or "crash" in l.lower()]
        print(f"  xcodebuild exit {r.returncode}; its own words:")
        for line in (hits[-15:] or out[-15:]):
            print("    " + line)
        if not _RETRIED:
            _RETRIED.append(True)
            print("  sweeping once more", flush=True)
            return run_test(device, scratch, large)
        sys.exit("the test left no measurements behind, twice")
    return found[-1].read_text()


def _default_text(udid, large):
    """Put the simulator's text size back, so the next sweep on it is normal."""
    if large:
        subprocess.run(["xcrun", "simctl", "ui", udid, "content_size", "large"],
                       capture_output=True, text=True)


SELF_PADDING = {
    # Components that put their OWN horizontal inset on. Giving one of these a
    # second .padding(.horizontal) stacks it, and the thing sits further in than
    # everything below it. Found 2026-08-24, when Hidde saw "By species" and
    # "the oldest tree we map" sitting at 32 while their cards sat at 16, and
    # asked the right question: "hoe voorkomen we dit soort slordigheden."
    #
    # A SOURCE check and not a pixel one on purpose. appfit measures what a
    # screen looks like and can only report a drift it happens to see on a
    # screen somebody photographed; this catches the mistake wherever it is
    # written, including on a screen no launch argument opens yet.
    "ShelfHeader",
}


# MapLibre's own two controls. Both are hidden and neither is on screen, and
# both keep appearing in the accessibility tree whatever isHidden,
# isAccessibilityElement and accessibilityElementsHidden are set to, on every
# screen holding a map. Reported for hours as a 40 by 40 compass and a 26 by 26
# info button; three attempts to suppress them failed, and a check that cannot
# be satisfied is a check people learn to scroll past.
#
# Exempt with the reason rather than left to rot: the compass is hidden because
# our recentre control puts north back, and the map's credit is named in About
# on the Profile tab, which is where iOS apps keep it and where it can be read.
FRAMEWORK_CONTROLS = {"Compass", "About this map",
                      # The keyboard, by label as well as by type. Its keys
                      # report as plain Buttons rather than as anything named
                      # Keyboard, so the type exemption misses these three
                      # (found 2026-08-25, on the big phone, the first time the
                      # search screen was measured on anything but the SE).
                      "Next keyboard", "Dictate", "dictation", "shift",
                      "delete", "Emoji", "space", "return", "more"}


# THE BLUE DOT IS NOT A CONTROL. MapLibre draws the user's location as a 30 by
# 30 annotation view inside the map, labelled 'You Are Here', placed by the map
# rather than by us: the frame follows the coordinate and the dot is centred on
# it, so the moment the simulated location sits off the visible region its left
# edge reads as minus half its width. That is a CLIPPED and a SMALL on every
# screen holding a map, about something nobody taps and nobody laid out.
#
# Only ever seen on a desk, which is the worst shape a finding can have. UI
# tests launch with `-at=`, so CoreLocation is never asked and the dot never
# renders: the CI floor job saw 2 findings across 136 screens on 2026-09-08,
# while a simulator here with location granted reported 22 across 34 the next
# morning. A check that fires only where the fix would be made, about a fault
# that is not one, is the crying wolf this file keeps guarding against.
#
# Matched by ANCESTRY as well as by label, so a control of OURS that happens to
# say "You Are Here" is still measured.
USER_LOCATION = "You Are Here"


def map_annotation(el):
    """True for MapLibre's own user-location dot, inside MapLibre's own map.

    The map view reports as an anonymous `Other` carrying the label 'Map',
    never as anything of type Map, which is why NOT_OURS (a list of TYPES)
    has never matched it and why the compass and the credit button above had
    to be exempted by label instead of by where they sit.
    """
    if el.label != USER_LOCATION:
        return False
    p = el.parent
    while p is not None:
        if p.label == "Map" and p.type in INVISIBLE:
            return True
        p = p.parent
    return False


def check_double_padding():
    """Any self-padding component handed a second horizontal inset."""
    root = pathlib.Path(__file__).resolve().parent.parent / "ios"
    out = []
    pat = re.compile(
        r"\b(" + "|".join(SELF_PADDING) + r")\((?:[^()]|\([^()]*\))*\)"
        r"[^\n]*(?:\n[^\n]*?)??\.padding\(\.horizontal")
    for f in sorted(root.rglob("*.swift")):
        src = f.read_text(encoding="utf-8")
        for m in pat.finditer(src):
            line = src[:m.start()].count("\n") + 1
            out.append("%s:%d: %s already pads itself; this adds a second inset"
                       % (f.relative_to(root.parent), line, m.group(1)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--device", default=None,
                    help="one phone, by name or by udid. Omit it and EVERY "
                         "phone in appsweep's list is measured, which is what "
                         "CI does: the layout gate measured only the smallest "
                         "until 2026-08-25, and the big one was carrying four "
                         "findings nobody had ever seen, one of them a button "
                         "a point under Apple's floor")
    ap.add_argument("--os", default=None, dest="os_filter",
                    help="one iOS major version, e.g. 18. Omit it and every "
                         "installed runtime is measured, floor included: the "
                         "app promises iOS 18 upward and was only ever "
                         "measured on the newest until 2026-08-31.")
    ap.add_argument("--dump", default=None, help="a saved test output to judge")
    ap.add_argument("--json", action="store_true", help="findings as JSON")
    ap.add_argument("--no-build", action="store_true",
                    help="reuse the test build an earlier appfit step of the "
                         "same job left in the scratch folder")
    ap.add_argument("--large-text", action="store_true", dest="large",
                    help="sweep at the largest accessibility text size and judge "
                         "text running into text and off the screen (OVERLAP, "
                         "CLIPPED, SMALL, BURIED); alignment is not judged there")
    args = ap.parse_args()

    scratch = os.environ.get("CLAUDE_SCRATCHPAD", "/tmp")
    if args.no_build and list(pathlib.Path(scratch, "dd").glob("Build/Products/*.xctestrun")):
        _BUILT.append(True)

    # The source check runs first and needs no simulator: it catches the
    # mistake where it is written rather than where it happens to be seen.
    source_problems = check_double_padding()
    for p in source_problems:
        print("SOURCE  " + p)
    if source_problems:
        print()

    if args.dump:
        runs = [("from dump", pathlib.Path(args.dump).read_text())]
    else:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
        import appsweep
        # The two lists have to be one list before either is trusted.
        drift = appsweep.check_lists()
        for d in drift:
            print("LISTS   " + d)
        if drift:
            sys.exit("the sweep and the layout gate disagree about which "
                     "screens exist")
        appsweep.floor_note(args.os_filter)
        names = ([args.device] if args.device
                 else [d[0] for d in appsweep.sweep_devices(args.os_filter)])
        # `--device "iPhone SE (sweep)" --os 18`: that phone on that runtime,
        # by the full name sweep_devices() gives it.
        if args.device and args.os_filter:
            names = [d[0] for d in appsweep.sweep_devices(args.os_filter)
                     if d[0].startswith(args.device)][:1] or names
        runs = []
        for name in names:
            runs.append((name, run_test(name, scratch, args.large)))
            pathlib.Path(scratch, "appfit-dump.txt").write_text(runs[-1][1])

    total = []
    screens = []
    for device, dump in runs:
        got = parse(dump)
        if not got:
            sys.exit(f"no screens in the dump for {device}")
        for screen in got:
            screen["device"] = device
            screens.append(screen)
            total += [(screen["name"],) + f for f in check(screen, args.large)]

    if args.json:
        print(json.dumps([{"screen": s, "kind": k, "element": el.name(),
                           "frame": [el.x, el.y, el.w, el.h], "why": why}
                          for s, k, el, why in total], indent=1))
    else:
        by_screen = collections.defaultdict(list)
        for s, k, el, why in total:
            by_screen[s].append((k, el, why))
        seen_device = None
        for screen in screens:
            if screen.get("device") != seen_device:
                seen_device = screen.get("device")
                print(f"\n{seen_device}")
            rows = by_screen.get(screen["name"], [])
            mark = "ok  " if not rows else "FAIL"
            print(f"{mark} {screen['name']:<14} {len(screen['els'])} elements"
                  + (f", {len(rows)} findings" if rows else ""))
            for kind, el, why in rows:
                print(f"       {kind:<8} {el.name()}")
                print(f"                {why}")
        print(f"\n{len(total)} findings on {len(screens)} screens"
              f" across {len(runs)} phone(s)")

    sys.exit(1 if (total or source_problems) else 0)


if __name__ == "__main__":
    main()
