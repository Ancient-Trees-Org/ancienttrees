#!/usr/bin/env python3
"""The tree page's "help us place this pin" script picks its own dialog, never
Edit tree's pin dialog that shares the .pin-dlg look and stands earlier on the
page (report 1000207, 2026-12-15: every web pin move since 2026-11-30 arrived
as "undefined (undefined)", 0 m, no city).

Every <dialog class="pin-dlg ..."> in site/src/components that lacks
data-tree must carry a class the selector in tree-page-js.ts excludes.

    python3 scripts/test_pin_dialog.py
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def selector():
    src = open(os.path.join(ROOT, "site/src/lib/tree-page-js.ts"), encoding="utf-8").read()
    m = re.search(r"var pinDlg = document\.querySelector\('([^']+)'\)", src)
    assert m, "tree-page-js.ts no longer picks pinDlg with querySelector"
    return m.group(1)


def excluded(sel):
    return set(re.findall(r":not\(\.([\w-]+)\)", sel))


def dialogs():
    for f in glob.glob(os.path.join(ROOT, "site/src/components/*.astro")):
        src = open(f, encoding="utf-8").read()
        for m in re.finditer(r"<dialog\b([^>]*)>", src, re.S):
            attrs = m.group(1)
            cm = re.search(r'class="([^"]*)"', attrs)
            classes = set(cm.group(1).split()) if cm else set()
            if "pin-dlg" in classes:
                yield os.path.basename(f), classes, "data-tree=" in attrs


def main():
    sel = selector()
    out = excluded(sel)
    bad = []
    seen_tree = False
    for name, classes, has_tree in dialogs():
        if has_tree:
            seen_tree = True
            if classes & out:
                bad.append("%s: the tree page's pin dialog is excluded by %s" % (name, sel))
        elif not classes & out:
            bad.append("%s: a .pin-dlg without data-tree that %s would pick" % (name, sel))
    if not seen_tree:
        bad.append("no .pin-dlg with data-tree found in site/src/components")
    for b in bad:
        print("FAIL " + b)
    print("test_pin_dialog: %s" % ("ok" if not bad else "%d failure(s)" % len(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
