#!/usr/bin/env python3
"""How long the Android app holds the screen at a cold start, on a phone made slow.

    python3 scripts/android_frames.py a.apk [b.apk ...]   # compare, signed out, start to wall
    python3 scripts/android_frames.py a.apk --starts 5 --slow 3

Play counts a frame over 700 ms as frozen. This Mac's emulator is several times faster
than a cheap phone, so --slow N runs N busy loops per core beside the app at the main
thread's own priority: the app gets about 1/(N+1) of each core. Needs a rooted image
(the Android_11 emulator). Starts alternate between the builds, so a busy Mac weighs on
all of them. Prints per build the slowest frame and the frames over 700 ms of each start,
from Android's own counters (dumpsys gfxinfo), the source Play reads as well.
"""
import argparse
import pathlib
import re
import statistics
import subprocess
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from emulator_lock import ADB, emulator  # noqa: E402

PKG = "app.ancienttrees.map"
FROZEN_MS = 700


def adb(*a, timeout=120):
    return subprocess.run([ADB, *a], capture_output=True, text=True, timeout=timeout)


def sh(cmd, timeout=120):
    return adb("shell", cmd, timeout=timeout).stdout


def frames(text):
    """(milliseconds, count) for every filled bucket of gfxinfo's first HISTOGRAM line."""
    m = re.search(r"^HISTOGRAM: (.*)$", text, re.M)
    pairs = re.findall(r"(\d+)ms=(\d+)", m.group(1)) if m else []
    return [(int(ms), int(n)) for ms, n in pairs if int(n)]


def install(apk):
    r = adb("install", "-r", "-d", str(apk))
    if r.returncode:
        sys.exit("install failed: " + r.stdout + r.stderr)
    # As Play delivers it: the shipped profile compiled ahead of the first start.
    sh(f"am broadcast -a androidx.profileinstaller.action.INSTALL_PROFILE {PKG}/androidx.profileinstaller.ProfileInstallReceiver")
    time.sleep(1)
    sh(f"am force-stop {PKG}; cmd package compile -m speed-profile -f {PKG}")


def loops(n):
    cores = int(sh("nproc").strip() or 4)
    sh("for i in $(seq %d); do nohup nice -n -10 sh -c 'echo $$ > /dev/cpuset/top-app/tasks; "
       "while :; do :; done' slowphone >/dev/null 2>&1 & done" % (n * cores))


def stop_loops():
    sh("pkill -f slowphone")


def start(wait, fresh=True):
    # A new phone's first start by default: nearly every Android visitor is one.
    sh(f"pm clear {PKG}" if fresh else f"am force-stop {PKG}")
    sh(f"am start -W -n {PKG}/app.ancienttrees.MainActivity")
    time.sleep(wait)
    return frames(sh(f"dumpsys gfxinfo {PKG}"))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("apks", nargs="+", type=pathlib.Path)
    p.add_argument("--starts", type=int, default=4)
    p.add_argument("--slow", type=int, default=3)
    p.add_argument("--again", action="store_true", help="a later start, with the app's data kept")
    p.add_argument("--wait", type=float, default=9)
    a = p.parse_args()
    got = {x: [] for x in a.apks}
    with emulator("android_frames"):
        adb("root")
        adb("wait-for-device")
        if "uid=0" not in sh("id"):
            sys.exit("this emulator has no root; start Android_11")
        try:
            for i in range(a.starts):
                for apk in a.apks:
                    if len(a.apks) > 1 or i == 0:
                        install(apk)
                    loops(a.slow)
                    f = start(a.wait, not a.again)
                    stop_loops()
                    got[apk].append(f)
                    print(apk.stem, i + 1, "over 100 ms:", [x for x in f if x[0] >= 100], flush=True)
        finally:
            stop_loops()
    for apk, runs in got.items():
        worst = [max((ms for ms, _ in f), default=0) for f in runs]
        froze = [sum(n for ms, n in f if ms >= FROZEN_MS) for f in runs]
        print(f"{apk.stem}: slowest frame {statistics.median(worst):.0f} ms (median of {len(runs)}), "
              f"frames over {FROZEN_MS} ms per start {froze}")


if __name__ == "__main__":
    main()
