#!/usr/bin/env python3
"""appfit's DRIFT and TRAIL rules and a page drawn ahead below the screen
(ios.yml red from 2026-12-09: the tree page is laid out under the screen while
a pin's card shows, so it can rise from the card at once, 12b41ac9c; appfit
judged the card at the 16 point edge against ten lines of that unseen page at
20, and called the card the drift).

    python3 scripts/test_appfit_below_screen.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import appfit  # noqa: E402

H = 874.0


def dump(*rows):
    lines = [f"<<<SWEEP map-pin 402.0x{H}",
             f"Window, 0x1, {{{{0.0, 0.0}}, {{402.0, {H}}}}}"]
    lines += ["  " + r for r in rows]
    lines.append("SWEEP>>>")
    return "\n".join(lines)


CARD = (
    "Button, 0x6, {{16.0, 549.3}, {370.0, 246.7}}, identifier: 'place-card'",
    "Button, 0x7, {{16.0, 68.0}, {370.0, 50.0}}, identifier: 'map-search-field'",
)


def page_at(top, x=20.0):
    """A tree page's scroll view with ten lines on the x margin, its top at `top`."""
    rows = [f"ScrollView, 0x10, {{{{0.0, {top}}}, {{402.0, {H}}}}}",
            f"  Other, 0x11, {{{{0.0, {top}}}, {{402.0, 1391.3}}}}"]
    for i in range(10):
        rows.append(f"    StaticText, 0x{20 + i:x}, {{{{{x}, {top + 300 + i * 60}}}, "
                    f"{{362.0, 40.0}}}}, label: 'Line {i}'")
    return rows


def drift(*rows):
    screen = appfit.parse(dump(*rows))[0]
    return [f for f in appfit.check(screen) if f[0] in ("DRIFT", "TRAIL")]


def test_a_page_waiting_below_the_screen_is_not_the_grid():
    got = drift(*CARD, *page_at(914.0))
    assert not got, [(f[0], f[1].ident, f[2]) for f in got]


def test_the_same_page_on_the_screen_still_judges_the_card():
    got = drift(*CARD, *page_at(0.0))
    assert any(f[0] == "DRIFT" and f[1].ident == "place-card" for f in got), got


def test_the_waiting_pages_pinned_bar_is_not_the_grid_either():
    got = drift(*CARD, *page_at(914.0),
                "Button, 0x40, {{20.0, 1730.0}, {238.0, 48.0}}, identifier: 'tree-take-me-there'",
                "Button, 0x41, {{330.0, 1728.0}, {52.0, 52.0}}, identifier: 'save-heart'")
    assert not got, [(f[0], f[1].ident, f[2]) for f in got]


def test_the_feed_tab_is_part_of_the_floating_bar():
    assert "tab-feed" in appfit.FLOATS_OVER_PAGES


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
