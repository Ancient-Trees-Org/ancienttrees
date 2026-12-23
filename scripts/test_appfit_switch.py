#!/usr/bin/env python3
"""appfit and Apple's own switch: 63 by 28 is what UIKit ships, a small switch
of our own is still a finding (night check, 2026-12-22).

    python3 scripts/test_appfit_switch.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import appfit  # noqa: E402


def small(row, switch):
    dump = "\n".join([
        "<<<SWEEP notifications 375.0x667.0",
        "Window, 0x1, {{0.0, 0.0}, {375.0, 667.0}}",
        f"  Switch, 0x2, {row}, identifier: 'push-yours', label: 'Your trees', value: 1",
        f"    Switch, 0x3, {switch}, value: 1",
        "SWEEP>>>"])
    screen = appfit.parse(dump)
    screen = screen[0] if isinstance(screen, list) else screen
    return [f for f in appfit.check(screen) if f[0] == "SMALL"]


native = small("{{34.0, 275.5}, {309.0, 28.0}}", "{{282.0, 275.5}, {63.0, 28.0}}")
assert not native, native
own = small("{{34.0, 275.5}, {309.0, 20.0}}", "{{300.0, 275.5}, {40.0, 20.0}}")
assert len(own) == 2, own
print("ok   appfit leaves Apple's switch alone and still reports a small one of ours")
