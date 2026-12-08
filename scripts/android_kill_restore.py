#!/usr/bin/env python3
"""android_kill_restore.py - after Android ends the app in the background, the person comes back where they were.

Android ends an app behind the person's back when it needs the memory (142 times on 53 of 228
Android phones in 30 days, 2026-12-07, most often right after a pin or a tree was opened, never on
screen). Before 2026-12-07 the app then started over on the bare map. This walks it on the emulator:
open a tree through a link, press Home, end the process the way the memory killer does
(`am kill`, which only touches a process in the background), come back from the launcher, and
check the tree's name is on screen again, the page or its card. Screenshots and screen dumps go
to out/kill-restore/.

    python3 scripts/android_kill_restore.py [--apk <debug apk>] [--tree lis_001]

Exit 1 when the tree is not back. Takes the emulator lock (scripts/emulator_lock.py).
"""
import argparse
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from emulator_lock import emulator, ADB  # noqa: E402

PKG = "app.ancienttrees.map"
MAIN = f"{PKG}/app.ancienttrees.MainActivity"
OUT = ROOT / "out" / "kill-restore"


def adb(*a, timeout=120):
    return subprocess.run([ADB, *a], capture_output=True, text=True, timeout=timeout).stdout


def tree_name(tree_id):
    for f in (ROOT / "data" / "cities").glob("*.json"):
        for t in json.load(open(f)).get("trees", []):
            if t.get("id") == tree_id:
                return t["name"]
    sys.exit(f"no tree {tree_id}")


def start_and_wait(limit=120):
    """Start from the launcher and wait for the app's own "catalogue N trees" line, as a
    first start after an install rebuilds its snapshot (25 s on the emulator, 2026-12-07)."""
    adb("logcat", "-c")
    # -no-wall: the sign-in wall (build 12) would stand in front of the deep link;
    # this test is about the saved state, the wall has its own walk.
    adb("shell", "am", "start", "-n", MAIN, "-a", "android.intent.action.MAIN", "-c", "android.intent.category.LAUNCHER",
        "--esa", "args", "'-no-wall'")
    end = time.time() + limit
    while time.time() < end:
        if " trees in " in adb("logcat", "-d", "-s", "AncientTrees"):
            time.sleep(6)
            return
        time.sleep(2)
    sys.exit("the catalogue never loaded; see logcat")


def screen(label):
    adb("shell", "uiautomator", "dump", "/sdcard/kr.xml")
    xml = adb("shell", "cat", "/sdcard/kr.xml")
    (OUT / f"{label}.xml").write_text(xml)
    png = subprocess.run([ADB, "exec-out", "screencap", "-p"], capture_output=True, timeout=60).stdout
    (OUT / f"{label}.png").write_bytes(png)
    return xml


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apk", default=str(ROOT / "android/app/build/outputs/apk/debug/app-debug.apk"))
    ap.add_argument("--tree", default="lis_001")
    a = ap.parse_args()
    name = tree_name(a.tree)
    OUT.mkdir(parents=True, exist_ok=True)
    with emulator("android_kill_restore"):
        installed = adb("install", "-r", a.apk, timeout=300)
        if "Success" not in installed:
            adb("uninstall", PKG)
            installed = adb("install", a.apk, timeout=300)
        if "Success" not in installed:
            sys.exit("install failed: " + installed[-300:])
        # A fresh install asks for location first; the system dialog would sit on top.
        for perm in ("ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION", "POST_NOTIFICATIONS"):
            adb("shell", "pm", "grant", PKG, "android.permission." + perm)
        adb("shell", "am", "force-stop", PKG)
        start_and_wait()
        adb("shell", "am", "start", "-a", "android.intent.action.VIEW", "-d",
            f"https://ancienttrees.app/open?tree={a.tree}", "--esa", "args", "'-no-wall'", PKG)
        time.sleep(10)
        before = screen("before")
        if name not in before:
            sys.exit(f"the link did not open {name}; see out/kill-restore/before.png")
        adb("shell", "input", "keyevent", "KEYCODE_HOME")
        time.sleep(4)
        pid = adb("shell", "pidof", PKG).strip()
        # am kill only ends a process Android counts as cached; right after Home it may
        # still be "previous". Then SIGKILL from inside the (debug) app's own user, which
        # is what the low-memory killer sends: the saved state was written at onStop.
        for _ in range(5):
            adb("shell", "am", "kill", PKG)
            time.sleep(3)
            if not adb("shell", "pidof", PKG).strip():
                break
        if adb("shell", "pidof", PKG).strip():
            adb("shell", "run-as", PKG, "kill", "-9", pid)
            time.sleep(3)
        if adb("shell", "pidof", PKG).strip():
            sys.exit("the process survived; nothing was tested")
        print(f"ended process {pid} in the background")
        start_and_wait()
        after = screen("after")
    if name in after:
        print(f"ok: {name} is back after Android ended the app (out/kill-restore/after.png)")
        return
    sys.exit(f"FAIL: {name} is gone after Android ended the app (out/kill-restore/after.png)")


if __name__ == "__main__":
    main()
