#!/usr/bin/env python3
"""screen_depth_list.py - keep ScreenDepthTests' list of screens complete.

ScreenDepthTests.swift builds the body type of every view struct in the app on a
thread with a small stack (the build 47 crash class: a body type nested so deep
that Swift ran out of stack building it, on small old iPhones only, never in the
simulator). A view nobody listed would escape the check, so this script reads
every `struct X: View` in the app's sources and says which ones the test lacks.

    python3 scripts/screen_depth_list.py           # exit 1 when a view is missing
    python3 scripts/screen_depth_list.py --print   # the Swift lines to paste
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
APP = ROOT / "ios" / "AncientTrees" / "AncientTrees"
TEST = ROOT / "ios" / "AncientTrees" / "AncientTreesTests" / "ScreenDepthTests.swift"
STRUCT = re.compile(r"^(?:public |private |fileprivate )?struct ([A-Z][A-Za-z0-9]*)(<[^>]*>)?\s*:\s*View\b", re.M)


def views():
    found = set()
    for f in sorted(APP.rglob("*.swift")):
        for m in STRUCT.finditer(f.read_text(encoding="utf-8")):
            if m.group(2):          # generic views cannot be named without arguments
                continue
            if f.read_text(encoding="utf-8")[max(0, m.start() - 1):m.start()] not in ("", "\n"):
                continue
            found.add(m.group(1))
    # private and fileprivate structs cannot be reached from the test target
    privates = set()
    for f in APP.rglob("*.swift"):
        privates |= set(re.findall(r"^(?:private|fileprivate) struct ([A-Z][A-Za-z0-9]*)", f.read_text(encoding="utf-8"), re.M))
    return sorted(found - privates)


def listed():
    if not TEST.exists():
        return set()
    return set(re.findall(r"check\(([A-Z][A-Za-z0-9]*)\.self", TEST.read_text(encoding="utf-8")))


def main():
    all_views = views()
    if "--print" in sys.argv:
        for v in all_views:
            print(f"        check({v}.self)")
        return 0
    missing = [v for v in all_views if v not in listed()]
    if missing:
        print("ScreenDepthTests does not build these views: " + ", ".join(missing))
        print("Add them (python3 scripts/screen_depth_list.py --print lists every line).")
        return 1
    print(f"ScreenDepthTests covers all {len(all_views)} views")
    return 0


if __name__ == "__main__":
    sys.exit(main())
