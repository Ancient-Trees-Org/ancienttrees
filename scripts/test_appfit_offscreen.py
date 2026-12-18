#!/usr/bin/env python3
"""appfit's OFFSCREEN rule: fixed text or a control cut off at the top or the
foot of the screen (ios.yml scheduled runs red 2026-12-15 to 12-17: the sign-in
wall at the largest text size on an iPhone SE; once the mail box's overlap was
fixed the wall stood 85 points taller than the screen, its icon at y=-10 and the
Privacy link past the bottom, and no rule looked up or down).

    python3 scripts/test_appfit_offscreen.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import appfit  # noqa: E402

H = 667.0


def screen(*rows):
    lines = [f"<<<SWEEP signin-wall 375.0x{H}",
             f"Window, 0x1, {{{{0.0, 0.0}}, {{375.0, {H}}}}}"]
    lines += ["  " + r for r in rows]
    lines.append("SWEEP>>>")
    return appfit.parse("\n".join(lines))[0]


def offscreen(*rows):
    return [f for f in appfit.check(screen(*rows), large=True) if f[0] == "OFFSCREEN"]


# The wall's frames from the sweep of 2026-12-18 03:25, before the header could step down.
TOO_TALL = (
    "Button, 0x2, {{24.0, 249.5}, {327.0, 48.0}}, identifier: 'signin-apple', label: 'Continue with Apple'",
    "Button, 0x3, {{24.0, 437.5}, {327.0, 129.0}}, identifier: 'signin-mail', label: 'Get our weekly tree mail'",
    "StaticText, 0x4, {{25.2, 590.2}, {324.5, 119.5}}, label: 'By continuing you agree to the Terms and the Privacy notice.'",
)

# And after: the same parts, all on the screen.
FITS = (
    "Button, 0x2, {{24.0, 194.5}, {327.0, 48.0}}, identifier: 'signin-apple', label: 'Continue with Apple'",
    "Button, 0x3, {{24.0, 382.5}, {327.0, 129.0}}, identifier: 'signin-mail', label: 'Get our weekly tree mail'",
    "StaticText, 0x4, {{25.2, 535.5}, {324.5, 119.5}}, label: 'By continuing you agree to the Terms and the Privacy notice.'",
)


def test_the_terms_line_past_the_foot_is_found():
    got = offscreen(*TOO_TALL)
    assert any("By continuing" in (f[1].label or "") for f in got), got


def test_a_control_above_the_top_is_found():
    got = offscreen("Button, 0x5, {{155.5, -40.0}, {64.0, 64.0}}, identifier: 'top-thing'")
    assert any(f[1].ident == "top-thing" for f in got), got


def test_the_wall_that_fits_is_clean():
    assert not offscreen(*FITS)


def test_a_list_running_past_the_foot_is_not_a_fault():
    got = offscreen(
        "ScrollView, 0x10, {{0.0, 0.0}, {375.0, 667.0}}",
        "  StaticText, 0x11, {{20.0, 640.0}, {335.0, 60.0}}, label: 'A row a flick away'",
    )
    assert not got, got


def test_a_photograph_is_not_judged():
    assert not offscreen("Image, 0x12, {{0.0, 600.0}, {375.0, 200.0}}")


def test_a_page_waiting_wholly_below_is_not_judged():
    assert not offscreen("StaticText, 0x13, {{20.0, 900.0}, {335.0, 40.0}}, label: 'Unseen'")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
