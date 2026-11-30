#!/usr/bin/env python3
"""map_style_dark.py - derive the dark map style from the light one.

Written 2026-09-03, the day the app shipped and the first thing two people in
dark mode met was a cream-white map filling the whole screen. Everything that
floats on that map is a translucent material, so a bright map also made the
bottom sheet grey, the "Map" pill white and the tree page's map inset a lit
postage stamp on a black page. One cause, four symptoms.

WHY A MAPPING RATHER THAN AN INVERSION. Inverting a map's colours gives blue
land and brown water; every reference night map is hand-picked instead. Google's
own night style array reads land #242f3e, water #17263c (darker than the land,
so water recedes), and every label halo set to the background colour. OpenFreeMap
publishes a dark style over the same OpenMapTiles source we use, on the same
layer ids. This file copies their two structural rules and keeps our own hues:
moss where the light style is green, and the app's own dark ground under it.

WHY A SCRIPT RATHER THAN A SECOND FILE BY HAND. Two hand-maintained styles drift,
and the drift is silent because nobody opens the dark one in daylight. The light
style stays the source of truth; this reads it, swaps 17 colours and writes the
dark twin. An unmapped colour is an ERROR rather than a pass-through, so adding
a layer to the light style makes this fail loudly instead of leaving one cream
shape on a black map.

    python3 scripts/map_style_dark.py          # write it
    python3 scripts/map_style_dark.py --check   # fail if it is out of date
"""

import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIGHT = ROOT / "site" / "public" / "assets" / "map-style.json"
DARK = ROOT / "site" / "public" / "assets" / "map-style-dark.json"

# NEUTRAL SLATE, NOT OLIVE BLACK (Hidde, 2026-11-30: "Voorstel live zetten").
# Until then the base was #0D0F0C, near black with the app's green in it, and
# every road and canal was a darker olive on top: a tester called the app at
# night "really ugly, everything very dark", and the pins sank into it. Every
# drawn map we compared darkens to grey or blue-grey with lighter roads and
# colour only where it means something: Google's night land #242F3E, Strava's
# #2A323D, Gaia GPS #3C413D, Apple Maps neutral grey. This sits between Google
# and Strava, neutral so the green of a park (and of our pins) is the only green.
# The things floating on the map are lighter still (Brand.raised for the
# back-to-me button), which is Apple's rule for depth in the dark.
BASE = "#222528"

COLOURS = {
    # ground, and every label halo, which is Google's night rule: a halo the
    # colour of the background reads as a gap around the letter rather than as
    # an outline drawn on top of the map.
    "#F7F6F1": BASE,
    # Water DARKER than the land and bluer, so it recedes at night. Google's
    # night style does the same: land #242f3e, water #17263c.
    "#D6E2E6": "#121E2B",
    "#C4D5DB": "#182A3B",
    # Green stays green, because green is what this product is looking for. A
    # wood is slightly more prominent than a park in the light style and stays
    # slightly more prominent here, which in dark means slightly lighter.
    "#E4EDD6": "#1F3022",
    "#D8E5C6": "#233727",
    # Ice and glacier: neutral, barely above the ground.
    "#F2F4F5": "#2A2E31",
    # Built ground. Residential is a shade above the base, buildings a shade
    # above that, which is the light style's own order read the other way up.
    "#EFEDE5": "#25282B",
    "rgb(242,243,240)": "#25282B",
    "#EDEBE3": "#2C3034",
    # The road network is the one thing that must read at a glance, so the
    # carriageway is clearly lighter than the land and the casing sits between
    # the two as an edge rather than as an outline.
    "#E9E7DF": "#3B4046",
    "#E2DFD5": "#2D3237",
    "#DEDBD1": "#353A40",
    "#C9C6BC": "#5A6168",
    # Labels. The two big ones are Brand.ink and Brand.inkSoft, so a place name
    # on the map is the same white as a place name on a card.
    "#26301E": "#E6EADD",
    "#5C6350": "#A2AA97",
    "#8A8B80": "#8E959C",
    "#8FA8B0": "#6F8EA2",
}


def convert(style):
    out = json.loads(json.dumps(style))
    out["name"] = style.get("name", "Ancient Trees") + " dark"
    unmapped = []
    for layer in out["layers"]:
        paint = layer.get("paint", {})
        for key, value in paint.items():
            if "color" not in key or not isinstance(value, str):
                continue
            if value not in COLOURS:
                unmapped.append(f'{layer["id"]}.{key} = {value}')
                continue
            paint[key] = COLOURS[value]
    if unmapped:
        raise SystemExit(
            "map_style_dark: no dark colour for:\n  "
            + "\n  ".join(unmapped)
            + "\nAdd it to COLOURS. A pass-through would leave one cream shape "
              "on a black map and nobody would see it until a reader did.")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="exit 1 when the file on disk is not what this writes")
    args = ap.parse_args()

    built = convert(json.loads(LIGHT.read_text()))
    text = json.dumps(built, indent=1, sort_keys=True) + "\n"

    if args.check:
        if not DARK.exists() or DARK.read_text() != text:
            sys.exit("map-style-dark.json is out of date: "
                     "python3 scripts/map_style_dark.py")
        print("map-style-dark.json is up to date")
        return 0

    DARK.write_text(text)
    print(f"wrote {DARK.relative_to(ROOT)} ({len(built['layers'])} layers, "
          f"{len(COLOURS)} colours mapped)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
