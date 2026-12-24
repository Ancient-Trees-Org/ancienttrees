#!/usr/bin/env python3
"""appstore_shots.py - the screenshots App Store Connect asks for.

Apple wants 6.9 inch iPhone screenshots, 1320 by 2868, and reuses them for every
smaller size, so one set is the whole requirement for an iPhone-only app. This
takes them from the simulator at exactly that size and checks the dimensions
before saying it is done, because a set that is one pixel off is refused at
upload with no explanation of which file.

    python3 scripts/appstore_shots.py            # build, boot, shoot
    python3 scripts/appstore_shots.py --no-build

They come out unframed and without captions, which is what a first submission
needs: a plain screenshot is allowed, and a designed frame with marketing copy
over it is a decision about how this app presents itself, which is Hidde's.

WHY THESE FIVE. They are the app's promise in order: the trees near you, one
tree worth crossing town for, the collection you build, the places to browse,
and a city laid out. Apple shows the first three in search results, so the
argument has to be made by then.
"""

import argparse
import os
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUNDLE = "app.ancienttrees.AncientTrees"
DEVICE = "iPhone 17 Pro Max"
WANT = (1320, 2868)
ORIGIN = "-at=52.3731,4.8922"

# name, launch arguments, seconds to wait before the shutter.
# WHAT IS ON THE SCREEN MATTERS AS MUCH AS THE SIZE, and the first version of
# this table got that wrong in three places out of five. It was right about
# every dimension and wrong about every subject, which is exactly the failure
# this script warns about at the end of its own run.
#
# What was wrong, on 2026-08-28, once somebody looked:
#   the tree page opened ams_005, the Cycad of the Hortus, which is a potted
#     plant in a glasshouse behind a paid ticket, and which CLAUDE.md itself
#     names as the thing that is not a tree
#   My trees was headed "test", because the demo session has no name and the
#     app falls back to the local part of its address
#   the city page led with the Heimanseik, whose card is a green panel reading
#     "No photograph yet" at the largest size on the screen
#
# So every subject here is now chosen and the reason is written down, because
# the data moves under it: a tree can lose its photograph, a city can gain one.
# A made-up reader, never a real name in an advert (Hidde, 2026-10-14).
ALEX = ["-signed-in", "-as=Alex", "-followers=38", "-following=24"]
PHOTO = ("https://caimvxiyrtifilimlkqw.supabase.co/storage/v1/object/public/photos/"
         "rom_011-the-himalayan-cedar-of-the-german-institute-1200.jpg")

SHARP = ROOT / "site/public/photos/fuk_018-the-camphor-of-kofuji-tenmangu.jpg"

SHOTS = [
    # 1.0.9 (2026-12-24): the scenes the store shows, which had drifted from this
    # list. Pick trees that HAVE a photograph and look at every panel: "At their
    # best now" is empty in Rome, Sydney and Tokyo in December, not in Lisbon.
    # The pin card open, over a full map: Rome round its cedar looked bare (Hidde,
    # 2026-12-24).
    ("1-map", ["-tab=0", "-select=par_005", "-at=48.8790,2.3089"], 14),
    # Signed out: a made-up session cannot load the notes, and the page says so.
    ("2-tree", ["-tab=0", "-open=tree:rom_011", "-at=41.8890,12.4700"], 14),
    ("5-my-trees", ["-tab=2", *ALEX, "-country=GB", "-avatar=" + PHOTO,
                    # The numbers row (Hidde, 2026-12-24: "het profiel heeft geen
                    # stats"): a made-up reader has none on the server. The demo
                    # says 9 collected, so nine trees stand here.
                    "-people-demo", "-rich-demo",
                    "-collected=rom_010,rom_015,rom_006,rom_018,rom_008,rom_003,rom_005,rom_001,rom_011",
                    "-at=41.8890,12.4700"], 28),
    ("4-discover", ["-tab=1", *ALEX, "-at=38.7169,-9.1399"], 14),
    # The Feed, with green and sunny posts chosen by hand (Hidde, 2026-12-24:
    # "iets zonnigere ... minder winter"). Choose anew: the posts must be among
    # the last 144.
    ("3-city", ["-tab=4", *ALEX, "-at=41.8890,12.4700",
                "-feed-trees=tao_001,syd_019,ehi_001,mel_028,per_007,mhl_001"], 22),
    # On a fresh install: the demo trees outlive a launch. The photograph is
    # Hidde's own of a camphor by a shrine (SHARP below): the bundled hero-1 is a
    # small file blown up, and the store's web page showed it blurred.
    ("6-add", ["-tab=2", *ALEX, "-mine-demo", "-mine-photo=hero-1",
               "-open=mine:00000000-0000-0000-0000-0000000000a1", "-at=33.5577,130.1953"], 14),
]


def sh(*args, check=True):
    return subprocess.run(args, capture_output=True, text=True, check=check)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-build", action="store_true")
    # One panel at a time, because changing one screen should not cost six
    # simulator launches. Learned on 2026-08-29, when the hero band changed
    # Discover and the only way to retake it was to retake everything.
    ap.add_argument("--only", default=None, help="one screenshot name")
    ap.add_argument("--out", default=str(ROOT / "out" / "appstore"))
    args = ap.parse_args()

    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import appsweep
    from worktree_guard import guard
    guard("taking the App Store screenshots")

    udid = appsweep.udid_for(DEVICE, "com.apple.CoreSimulator.SimDeviceType.iPhone-17-Pro-Max")
    appsweep.boot(udid)
    # Light, ordinary text size: the store is not the place to show either
    # setting off, and a screenshot at accessibility sizes reads as broken.
    sh("xcrun", "simctl", "ui", udid, "appearance", "light", check=False)
    sh("xcrun", "simctl", "ui", udid, "content_size", "medium", check=False)

    # NOT inside the repository. This folder is in iCloud Drive, which stamps
    # every file it manages with a fileprovider attribute, and codesign then
    # refuses the bundle with "resource fork, Finder information, or similar
    # detritus not allowed". Cost twenty minutes to find on 2026-08-27 and it
    # would have cost the same again to anybody who built here.
    dd = pathlib.Path(os.environ.get("CLAUDE_SCRATCHPAD", "/tmp")) / "at-appstore-dd"
    app = dd / "Build/Products/Debug-iphonesimulator/AncientTrees.app"
    if not args.no_build:
        appsweep.build(dd)
    if not app.exists():
        sys.exit(f"no built app at {app}; run without --no-build")
    sh("xcrun", "simctl", "uninstall", udid, BUNDLE, check=False)
    sh("xcrun", "simctl", "install", udid, str(app))
    inside = pathlib.Path(sh("xcrun", "simctl", "get_app_container", udid, BUNDLE, "app").stdout.strip())
    for hero in inside.rglob("hero-1.jpg"):   # the simulator's copy, never ours
        hero.write_bytes(SHARP.read_bytes())
    sh("xcrun", "simctl", "status_bar", udid, "override", "--time", "09:41",
       "--batteryState", "discharging", "--batteryLevel", "100", "--cellularBars", "4", "--wifiBars", "3")

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    bad = []
    shots = [s for s in SHOTS if args.only in (None, s[0])]
    if not shots:
        sys.exit(f"no shot called {args.only}; have: " + ", ".join(s[0] for s in SHOTS))
    for name, extra, wait in shots:
        sh("xcrun", "simctl", "terminate", udid, BUNDLE, check=False)
        # THE FIRST -at WINS, not the last, which cost a whole set of
        # screenshots on 2026-08-29: the map panel was supposed to open on
        # Cadiz and opened on Amsterdam, because the shot's own origin was
        # appended after the default and never read. A shot that names a place
        # gets that place and no default at all.
        origin = [] if any(a.startswith("-at=") for a in extra) else [ORIGIN]
        sh("xcrun", "simctl", "launch", udid, BUNDLE, *origin, "-reset-blocks", "-reset-collection", "-no-wall",
           "-no-cover", "-no-location-ask", "-no-nudge", "-no-review-prompt", "-demo-names", *extra)
        time.sleep(wait)
        f = out / f"{name}.png"
        sh("xcrun", "simctl", "io", udid, "screenshot", str(f))
        size = sh("sips", "-g", "pixelWidth", "-g", "pixelHeight", str(f)).stdout
        w = int([l for l in size.splitlines() if "pixelWidth" in l][0].split(":")[1])
        h = int([l for l in size.splitlines() if "pixelHeight" in l][0].split(":")[1])
        ok = (w, h) == WANT
        print(f"  {name:12} {w}x{h} {'' if ok else '  WRONG SIZE'}")
        if not ok:
            bad.append(name)

    print(f"\n{len(shots)} screenshots in {out}")
    if bad:
        sys.exit(f"wrong size: {', '.join(bad)}. Apple wants {WANT[0]}x{WANT[1]} for 6.9 inch.")
    print("Every one is 1320x2868, which is what App Store Connect asks for.")
    print("LOOK at them before uploading: a screenshot mid-load is still the right size.")


if __name__ == "__main__":
    main()
