#!/usr/bin/env python3
"""Every page the iOS app pushes gets the app's stores itself (build 48, 2026-12-04).

Build 48 crashed on phones running iOS 27 when tree pages were pushed and popped
quickly: SwiftUI built a pushed page without the navigation stack's environment
and stopped at "No Observable object of type Account found". Build 49 hands every
store to ContentView's destination itself (.appObjects(self)). The simulators
this Mac has (iOS 18 and 26) never show the bug, and RapidTreeOpensWalk passed on
build 48's code on both (2026-12-06), so the walk cannot prove it; this scan can.

The rule: inside every `.navigationDestination(...) { ... }` closure in the app,
the pushed view gets `.appObjects(` or `.environment(` . A new push without them
fails the release check's preflight (scripts/release_check.py, stage
ios-pushed-stores) and qa.py.

    python3 scripts/test_pushed_pages_get_stores.py      # exit 1 when one is bare
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
APP = ROOT / "ios" / "AncientTrees" / "AncientTrees"


def closure_after(text, start):
    """The text of the first { ... } block at or after start, braces balanced."""
    i = text.find("{", start)
    if i < 0:
        return ""
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return text[i:j + 1]
    return text[i:]


def bare_pushes():
    out = []
    for f in sorted(APP.rglob("*.swift")):
        text = f.read_text(errors="replace")
        for m in re.finditer(r"\.navigationDestination\(", text):
            body = closure_after(text, m.end())
            # A store is an object (.environment(account)); a key path value
            # (.environment(\.floatingBarDepth, 0)) is not, and build 48 had only that.
            if ".appObjects(" not in body and not re.search(r"\.environment\(\s*[A-Za-z_]", body):
                line = text.count("\n", 0, m.start()) + 1
                out.append(f"{f.relative_to(ROOT)}:{line}")
    return out


def main():
    bare = bare_pushes()
    for b in bare:
        print(f"pushed page without the app's stores: {b} (add .appObjects(root) or the "
              f".environment(...) of every store it reads; build 48's Account crash)")
    if not bare:
        print("every pushed page gets the app's stores")
    return 1 if bare else 0


if __name__ == "__main__":
    sys.exit(main())
