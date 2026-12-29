#!/usr/bin/env python3
"""appfit's DRIFT and TRAIL rules and a photograph cropped by its own card
(ios.yml red on 2026-12-09: the map's pin card turned 3:2, and a wide
photograph in it measured 9.5 from both edges against the page's 16, while the
screenshot showed it sitting exactly inside the card).

    python3 scripts/test_appfit_cropped.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import appfit  # noqa: E402


def dump(*rows):
    lines = ["<<<SWEEP map-pin 375x667",
             "Window, 0x1, {{0.0, 0.0}, {375.0, 667.0}}"]
    lines += ["  " + r for r in rows]
    lines.append("SWEEP>>>")
    return "\n".join(lines)


PAGE = (
    "StaticText, 0x2, {{16.0, 360.0}, {343.0, 40.0}}, label: 'Dąb Fabrykant'",
    "StaticText, 0x3, {{16.0, 410.0}, {343.0, 20.0}}, label: 'Pedunculate Oak · 150-200 years'",
    "Other, 0x4, {{16.0, 600.0}, {343.0, 40.0}}",
    "StaticText, 0x5, {{16.0, 620.0}, {343.0, 20.0}}, label: 'Something else on the margin'",
)


def drift(*rows):
    screen = appfit.parse(dump(*PAGE, *rows))[0]
    return [f for f in appfit.check(screen) if f[0] in ("DRIFT", "TRAIL")]


def test_a_glyph_and_its_word_centred_together_are_not_a_drift():
    # The tree page's Collect button (2026-12-16): the camera and the word as one pair.
    button = "Button, 0x6, {{256.0, 470.0}, {103.0, 50.0}}, identifier: 'tree-add-photo-bar'"
    glyph = "  Image, 0x7, {{269.3, 487.0}, {19.7, 15.0}}, identifier: 'camera'"
    assert drift(button, glyph, "  StaticText, 0x8, {{297.0, 486.0}, {50.7, 18.0}}, label: 'Collect'") == []
    # The word slid a few points to the right is still a fault.
    off = drift(button, glyph, "  StaticText, 0x8, {{303.0, 486.0}, {52.0, 18.0}}, label: 'Collect'")
    assert off, "a word off the middle of its button went unseen"


def test_words_beside_an_icon_end_where_their_line_breaks():
    # Your own tree's "Saved in your trees" behind its check mark (2026-12-29).
    rows = ("Button, 0xa, {{16.0, 520.0}, {343.0, 50.0}}, label: 'Species'",
            "Button, 0xb, {{16.0, 575.0}, {343.0, 50.0}}, label: 'Age'")
    icon = "Image, 0x7, {{17.3, 471.7}, {15.0, 15.0}}, identifier: 'checkmark.circle.fill'"
    words = "StaticText, 0x8, {{41.0, 470.0}, {310.0, 38.0}}, label: 'Saved in your trees.'"
    whole = "StaticText, 0x6, {{17.3, 470.0}, {333.7, 38.0}}, identifier: 'mine-awaits', label: 'Saved in your trees.'"
    assert drift(*rows, whole, "  " + icon, "  " + words) == []
    # Without the icon the same box is a near miss, and so is a card beside one.
    assert [f[0] for f in drift(*rows, words)] == ["TRAIL"]
    assert [f[0] for f in drift(*rows, icon, words.replace("StaticText", "Button"))] == ["TRAIL"]


def test_a_wide_photo_cropped_by_its_card_is_not_a_drift():
    got = drift(
        "Button, 0x6, {{16.0, 470.0}, {343.0, 229.0}}, identifier: 'place-card'",
        "  Image, 0x7, {{9.5, 470.0}, {356.0, 229.0}}")
    assert not got, got


def test_a_photo_off_the_margin_with_nothing_clipping_it_still_drifts():
    got = drift(
        "Button, 0x6, {{9.5, 470.0}, {356.0, 229.0}}, identifier: 'place-card'",
        "  Image, 0x7, {{9.5, 470.0}, {356.0, 229.0}}")
    assert any(f[0] == "DRIFT" for f in got), got


def clipped(*rows):
    screen = appfit.parse(dump(*PAGE, *rows))[0]
    return [f for f in appfit.check(screen) if f[0] == "CLIPPED"]


# THE LEFT EDGE TOO (ios.yml red on iOS 18, 2026-12-12 to 12-14: Discover's
# thumbnails reported an Image at x=-21 while the screenshot showed every photo
# inside its tile). The right edge had this exemption since 2026-10-10; the
# left one was written before it and never got it.
def test_a_wide_photo_cropped_by_its_card_does_not_hang_off_the_left():
    got = clipped(
        "Button, 0x6, {{16.0, 470.0}, {60.0, 60.0}}, identifier: 'trending-row'",
        "  Image, 0x7, {{-21.0, 470.0}, {134.0, 60.0}}")
    assert not got, got


def test_a_card_that_hangs_off_the_left_is_still_clipped():
    got = clipped(
        "Button, 0x6, {{-21.0, 470.0}, {134.0, 60.0}}, identifier: 'trending-row'",
        "  Image, 0x7, {{-21.0, 470.0}, {134.0, 60.0}}")
    assert got, got


# THE PIN CARD OF 2026-12-23: a square of 96 beside the words. The Transplanted Olive's
# wide photograph measured x=-3 while the screenshot showed it inside its square.
PIN = "Button, 0x6, {{16.0, 476.0}, {343.0, 112.0}}, identifier: 'place-card'"


def test_the_pin_cards_square_crops_its_wide_photo():
    assert not clipped(PIN, "  Image, 0x7, {{-3.0, 484.0}, {150.0, 96.0}}")


def test_a_pin_card_photo_off_its_square_is_still_clipped():
    assert clipped(PIN, "  Image, 0x7, {{-20.0, 484.0}, {150.0, 96.0}}")
    assert clipped(PIN, "  Image, 0x7, {{-3.0, 470.0}, {150.0, 140.0}}")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
