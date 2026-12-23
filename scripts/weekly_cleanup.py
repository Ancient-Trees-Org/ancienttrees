#!/usr/bin/env python3
"""Nightly (weekly until 2026-12-23): clear old Xcode build folders and release check recordings on the Mac.

Hidde, 2026-12-15 ("clean this up automatically every week"), after the disk
was down to 6.5 GB free. Nightly and after 2 days since 2026-12-23, when it went
from 63 to 7 GB free in three days. Three things go, for good, and nothing else:

1. Xcode build output in which no file changed for 2 days: dd and dd-* in out/
   and out/tmp/ (info.plist plus Build/), and the folders in Xcode's own
   DerivedData, except its shared *.noindex caches, and dd* (info.plist plus
   Build/) in the scratchpad of a Claude session. Xcode rebuilds it.
2. *.mp4, *.mov and *.xcresult in out/release-check/<run>/, once a newer check
   passed (ready in data/release-checks.json) for every platform of that run.
   Reports, logs and screenshots stay.
3. The "Clone N of ..." test phones Xcode makes for parallel tests, shut down
   and unchanged for 2 days. The simulators themselves are devices_tidy.py's.

It never works beside a build or test: it waits up to 6 hours for the heavy
lock and for xcodebuild and Gradle builds to end, else leaves it to the next night.
A folder with an open file is skipped. Worktrees are never touched.

    python3 scripts/weekly_cleanup.py --dry-run    # says what would go
    python3 scripts/weekly_cleanup.py

Runs every night at 04:00 (or at the next wake) from
~/Library/LaunchAgents/app.ancienttrees.weekly-cleanup.plist; log in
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

ROOT = pathlib.Path(__file__).resolve().parent.parent
DAYS = 2
DERIVED = pathlib.Path.home() / "Library/Developer/Xcode/DerivedData"
CLONES = pathlib.Path.home() / "Library/Developer/XCTestDevices"
SESSIONS = pathlib.Path(f"/private/tmp/claude-{os.getuid()}")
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


def build_folders(root):
    limit = time.time() - DAYS * 86400
    found = []
    for base in (root / "out", root / "out" / "tmp"):
        if base.is_dir():
            found += [p for p in sorted(base.iterdir())
                      if (p.name == "dd" or p.name.startswith("dd-"))
                      and (p / "info.plist").is_file() and (p / "Build").is_dir()]
    for pattern in ("s/*/scratchpad/dd*", "-*/*/scratchpad/dd*"):
        found += [p for p in sorted(SESSIONS.glob(pattern))
                  if (p / "info.plist").is_file() and (p / "Build").is_dir()]
    if DERIVED.is_dir():
        found += [p for p in sorted(DERIVED.iterdir()) if not p.name.endswith(".noindex")]
    return [p for p in found if p.is_dir() and not p.is_symlink() and newest(p) < limit]


def simctl(*args):
    return subprocess.run(["/usr/bin/xcrun", "simctl", "--set", str(CLONES), *args],
                          capture_output=True, text=True, check=True).stdout


def test_clones():
    if not CLONES.is_dir():
        return []
    limit = time.time() - DAYS * 86400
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


def clean(root, dry):
    opened = open_files()
    failed = 0
    clones = test_clones()
    found = build_folders(root) + recordings(root) + clones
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
    if not found:
        print("  nothing old enough to delete")
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    print(f"{datetime.datetime.now():%Y-%m-%d %H:%M} nightly cleanup{' (dry run)' if a.dry_run else ''}", flush=True)
    if a.dry_run:
        return clean(ROOT, True)
    give_up = time.time() + 6 * 3600
    while True:
        if not building() and heavy_lock.take(WHO, hours=1):
            break
        if time.time() > give_up:
            print("  a build or test was running for 6 hours; left for the next night")
            return 0
        time.sleep(300)
    try:
        before = free_gb()
        code = clean(ROOT, False)
        print(f"  free space: {before:.1f} GB before, {free_gb():.1f} GB after")
        return code
    finally:
        heavy_lock.free(WHO)


if __name__ == "__main__":
    sys.exit(main())
