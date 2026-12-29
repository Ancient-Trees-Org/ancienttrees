#!/usr/bin/env python3
"""Nightly, and every two hours when the disk is low: clear what builds and sessions leave on the Mac.

Hidde, 2026-12-15 ("clean this up automatically every week"), after the disk
was down to 6.5 GB free. Nightly since 2026-12-23. Wider since 2026-12-25, when
it went from 70 to 7 GB free in a day while the nightly run freed 1 GB: builds
had names it did not know (calmdd, tapdd53), 12 GB of downloaded press pages
was nobody's, and devices_tidy.py never ran, because its hook only fires for
sessions opened in this repository and his open in ~/Documents/Ancienttrees.

What goes, for good, once nothing in it changed for 2 days (12 hours when less
than 40 GB is free):

1. Xcode build output, known by what is in it (info.plist plus Build/) and not
   by its name: in out/ and out/tmp/, in the scratchpad of a Claude session
   (two levels deep), and the folders in Xcode's own DerivedData, except its
   shared *.noindex caches. Xcode rebuilds it.
2. *.mp4, *.mov and *.xcresult in out/release-check/<run>/, once a newer check
   passed (ready in data/release-checks.json) for every platform of that run.
   Reports, logs and screenshots stay. (No age: the newer check is the test.)
3. The "Clone N of ..." test phones Xcode makes for parallel tests, shut down.
4. Web pages the press search downloaded (p-* in PAGES). What was read from
   them is in out/press-wave, and a page can be downloaded again.
5. Under 40 GB free: devices_tidy.py, which has its own rules for simulators,
   Android snapshots and worktrees that are clean and on origin/main.

And without deleting anything: share_photos.py lets every worktree's
photographs share their disk space with the main folder's (2026-12-29).

It never works beside a build or test: it waits up to 6 hours for the heavy
lock and for xcodebuild and Gradle builds to end, else leaves it to the next
run. Under 15 GB free it does not wait, because a full disk breaks that build
too. Anything with an open file is skipped.

    python3 scripts/weekly_cleanup.py --dry-run      # says what would go
    python3 scripts/weekly_cleanup.py
    python3 scripts/weekly_cleanup.py --scheduled    # the timer: at 04:00 always, else only when low

Runs from ~/Library/LaunchAgents/app.ancienttrees.weekly-cleanup.plist every
two hours (or at the next wake); log in
~/Library/Logs/ancienttrees-weekly-cleanup.log.
"""
import argparse
import datetime
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time

import heavy_lock
import share_photos

ROOT = pathlib.Path(__file__).resolve().parent.parent
IDLE_HOURS = 48
IDLE_HOURS_LOW = 12
LOW_GB = 40
CRITICAL_GB = 15
DERIVED = pathlib.Path.home() / "Library/Developer/Xcode/DerivedData"
CLONES = pathlib.Path.home() / "Library/Developer/XCTestDevices"
SESSIONS = pathlib.Path(f"/private/tmp/claude-{os.getuid()}")
PAGES = SESSIONS / "presswave"
STAMP = ROOT / "out" / "cleanup-last"
WHO = "weekly-cleanup"
RUN = re.compile(r"^\d{4}-\d\d-\d\d-\d{4}-(ios|android|both)$")


def platforms(name):
    return {"ios", "android"} if name == "both" else {name}


def newest(folder):
    """The latest change anywhere in the folder."""
    last = folder.lstat().st_mtime
    for d, dirs, files in os.walk(folder):
        for f in dirs + files:
            try:
                last = max(last, os.lstat(os.path.join(d, f)).st_mtime)
            except OSError:
                pass
    return last


def is_build(p):
    return p.is_dir() and not p.is_symlink() and (p / "info.plist").is_file() and (p / "Build").is_dir()


def build_folders(root, limit):
    found = []
    for base in (root / "out", root / "out" / "tmp"):
        if base.is_dir():
            found += [p for p in sorted(base.iterdir()) if is_build(p)]
    for pattern in ("s/*/scratchpad/", "-*/*/scratchpad/"):
        for depth in ("*", "*/*"):
            found += [p for p in sorted(SESSIONS.glob(pattern + depth)) if is_build(p)]
    if DERIVED.is_dir():
        found += [p for p in sorted(DERIVED.iterdir())
                  if p.is_dir() and not p.is_symlink() and not p.name.endswith(".noindex")]
    return [p for p in found if newest(p) < limit]


def old_pages(limit):
    if not PAGES.is_dir() or PAGES.is_symlink():
        return []
    return [p for p in PAGES.glob("p-*")
            if p.is_file() and not p.is_symlink() and p.stat().st_mtime < limit]


def simctl(*args):
    return subprocess.run(["/usr/bin/xcrun", "simctl", "--set", str(CLONES), *args],
                          capture_output=True, text=True, check=True).stdout


def test_clones(limit):
    if not CLONES.is_dir():
        return []
    try:
        devices = json.loads(simctl("list", "devices", "-j"))["devices"]
    except (OSError, subprocess.CalledProcessError, ValueError) as e:
        print(f"  could not list the test phones, left alone: {e}")
        return []
    return [CLONES / d["udid"] for devs in devices.values() for d in devs
            if d["name"].startswith("Clone ") and d["state"] == "Shutdown"
            and (CLONES / d["udid"]).is_dir() and newest(CLONES / d["udid"]) < limit]


def recordings(root):
    base = root / "out" / "release-check"
    if not base.is_dir():
        return []
    runs = json.loads((root / "data" / "release-checks.json").read_text())["runs"]
    out = []
    for run in sorted(base.iterdir()):
        m = RUN.match(run.name)
        if not m or run.is_symlink() or not run.is_dir():
            continue
        passed = set()
        for r in runs:
            if r.get("ready") is True and r["run"][:15] > run.name[:15]:
                passed |= platforms(r["platform"])
        if not platforms(m.group(1)) <= passed:
            continue
        for d, dirs, files in os.walk(run):
            for x in [x for x in dirs if x.endswith(".xcresult")]:
                dirs.remove(x)
                out.append(pathlib.Path(d, x))
            out += [pathlib.Path(d, f) for f in files if f.endswith((".mp4", ".mov"))]
    return out


def building():
    ps = subprocess.run(["/bin/ps", "axo", "command"], capture_output=True, text=True, check=True).stdout
    return any(re.match(r"\S*/xcodebuild(\s|$)", c) or "GradleWrapperMain" in c for c in ps.splitlines())


def open_files():
    # lsof exits 1 on harmless warnings; no output at all means it failed.
    out = subprocess.run(["/usr/sbin/lsof", "-n", "-P", "-Fn"], capture_output=True, text=True,
                         errors="replace").stdout
    if not out:
        raise RuntimeError("lsof gave nothing, so I cannot tell what is in use")
    return [l[1:] for l in out.splitlines() if l.startswith("n/")]


def in_use(path, opened):
    p = str(path)
    return any(o == p or o.startswith(p + "/") for o in opened)


def free_gb():
    return shutil.disk_usage(ROOT).free / 1e9


def clean(root, dry, hours):
    limit = time.time() - hours * 3600
    opened = open_files()
    failed = 0
    clones = test_clones(limit)
    found = build_folders(root, limit) + recordings(root) + clones
    for p in found:
        name = p.relative_to(root) if p.is_relative_to(root) else p
        if in_use(p, opened):
            print(f"  skipped, in use: {name}")
        elif dry:
            print(f"  would delete: {name}")
        else:
            try:
                if p in clones:
                    simctl("delete", p.name)
                elif p.is_dir() and not p.is_symlink():
                    shutil.rmtree(p)
                else:
                    p.unlink()
                print(f"  deleted: {name}")
            except (OSError, subprocess.CalledProcessError) as e:
                failed += 1
                print(f"  FAILED: {name}: {e}")
    pages = [p for p in old_pages(limit) if str(p) not in opened]
    gone = 0
    for p in pages:
        try:
            if not dry:
                p.unlink()
            gone += 1
        except OSError as e:
            failed += 1
            print(f"  FAILED: {p}: {e}")
    if pages:
        print(f"  {'would delete' if dry else 'deleted'}: {gone} downloaded press pages")
    if not found and not pages:
        print("  nothing old enough to delete")
    return 1 if failed else 0


def due(hour, free, last_run_hours_ago):
    """The timer fires every two hours: a full night at 04:00, one missed by sleep, or a low disk."""
    return hour == 4 or free < LOW_GB or last_run_hours_ago is None or last_run_hours_ago > 30


def tidy_devices(dry):
    # Without optional locks git status leaves the index alone, which is what
    # devices_tidy.py reads to tell when a worktree was last used.
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "devices_tidy.py")] + ([] if dry else ["--apply"]),
                       capture_output=True, text=True, env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"})
    for line in (r.stdout + r.stderr).splitlines():
        print("  " + line)
    return r.returncode


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--scheduled", action="store_true")
    a = ap.parse_args()
    if a.scheduled:
        ago = (time.time() - STAMP.stat().st_mtime) / 3600 if STAMP.exists() else None
        if not due(datetime.datetime.now().hour, free_gb(), ago):
            return 0
    print(f"{datetime.datetime.now():%Y-%m-%d %H:%M} cleanup{' (dry run)' if a.dry_run else ''}", flush=True)
    if a.dry_run:
        low = free_gb() < LOW_GB
        code = clean(ROOT, True, IDLE_HOURS_LOW if low else IDLE_HOURS)
        code = max(code, share_photos.share(ROOT, True))
        return max(code, tidy_devices(True)) if low else code
    give_up = time.time() + 6 * 3600
    while True:
        if free_gb() < CRITICAL_GB:
            print(f"  under {CRITICAL_GB} GB free, so not waiting for builds or tests")
            break
        if not building() and heavy_lock.take(WHO, hours=1):
            break
        if time.time() > give_up:
            print("  a build or test was running for 6 hours; left for the next run")
            return 0
        time.sleep(300)
    try:
        before = free_gb()
        low = before < LOW_GB
        code = clean(ROOT, False, IDLE_HOURS_LOW if low else IDLE_HOURS)
        if low:
            code = max(code, tidy_devices(False))
        code = max(code, share_photos.share(ROOT))
        STAMP.parent.mkdir(exist_ok=True)
        STAMP.touch()
        print(f"  free space: {before:.1f} GB before, {free_gb():.1f} GB after")
        return code
    finally:
        heavy_lock.free(WHO)


if __name__ == "__main__":
    sys.exit(main())
