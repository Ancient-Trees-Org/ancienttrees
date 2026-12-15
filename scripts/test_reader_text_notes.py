#!/usr/bin/env python3
"""The words somebody typed in an app become their note only when the build
they typed in said so (reader_text_notes.py, 2026-12-15)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reader_text_notes as r  # noqa: E402

assert not r.says_so("1.0.4", None, "iOS 27")
assert r.says_so("1.0.5", "47", "iOS 27")
assert r.says_so("1.0.10", "60", "iOS 18")
assert not r.says_so("0.1.0", None, "Android 14")
assert r.says_so("0.1.0", "2", "Android 14")
assert not r.says_so(None, None, None)

AT = "2026-12-14T03:25:55.871442+00:00"
T = 1797218755
sends = {"u": [(T, True)], "old": [(T, False)], "far": [(T - 3600, True)],
         "two": [(T - 400, True), (T + 1, False)]}
assert r.app_said_so(sends, "U", AT)
assert not r.app_said_so(sends, "old", AT)
assert not r.app_said_so(sends, "far", AT), "another tree, an hour earlier"
assert not r.app_said_so(sends, "two", AT), "the nearest send is the one that counts"
assert not r.app_said_so(sends, "nobody", AT), "no event is not a yes"
print("test_reader_text_notes: ok")
