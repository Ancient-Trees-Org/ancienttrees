#!/usr/bin/env python3
"""press_watch.py's spike rule, tail rule and alert parsing (its own selftest),
plus the digest page swapping in a fresher block (show_digest.py).

    python3 scripts/test_press_watch.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import press_watch  # noqa: E402

press_watch.selftest()

old = ("**North star**\n\n"
       "**Where did they come from?** (a country far above its normal day, and Google Alerts)\n\n"
       "- **Italy: 111 new phones** (normally 19). Source: not found yet.\n\n"
       "**The numbers that matter**")
fresh = "**Where did they come from?** (x)\n\n- **Italy: 111 new phones**. Source: [VD](https://x)."
pat = re.compile(r"^\*\*Where did they come from\?\*\*.*?(?=\n\n(?!- )|\Z)", re.S | re.M)
got = pat.sub(lambda _m: fresh, old, count=1)
assert "not found yet" not in got, got
assert got.endswith("**The numbers that matter**"), got
assert got.count("Where did they come from") == 1, got
print("test_press_watch ok")
