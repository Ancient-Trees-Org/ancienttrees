#!/usr/bin/env python3
"""appfit's BURIED rule and the open search (ios.yml's nightly iOS 18 look, red
2026-12-29 and 12-30 on 'map-recentre'): the search is an opaque page over the
map, the keyboard lifts the floating bar, and the bar then lies over a map button
that is behind the search page and on nobody's screen. With the search closed, the
same button under the same bar is the fault the rule was written for.

    python3 scripts/test_appfit_buried.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import appfit  # noqa: E402

# Frames of the sweep of 2026-12-30 on the iPhone SE, the map's button where the
# bar stands, as GitHub's phones had it.
MAP = (
    "Other, 0x2, {{0.0, 0.0}, {375.0, 667.0}}, identifier: 'tree-map'",
    "  Button, 0x3, {{319.0, 352.0}, {44.0, 44.0}}, identifier: 'map-recentre', label: 'Back to my location'",
)
RESULTS = "ScrollView, 0x4, {{0.0, 136.5}, {375.0, 530.5}}, identifier: 'map-search'"
LANES = "ScrollView, 0x5, {{0.0, 86.0}, {375.0, 44.0}}, identifier: 'map-search'"
OWN = "Button, 0x6, {{319.0, 352.0}, {44.0, 44.0}}, identifier: 'search-thing', label: 'Pinned on the search page'"
BAR = "Button, 0x7, {{301.0, 345.0}, {58.0, 58.0}}, identifier: 'tab-collect', label: 'Add a tree'"


def buried(*rows):
    lines = ["<<<SWEEP search 375.0x667.0", "Window, 0x1, {{0.0, 0.0}, {375.0, 667.0}}"]
    lines += ["  " + r for r in rows] + ["SWEEP>>>"]
    return [f[1].ident for f in appfit.check(appfit.parse("\n".join(lines))[0]) if f[0] == "BURIED"]


def test_the_maps_button_behind_the_open_search_is_no_fault():
    assert buried(*MAP, LANES, RESULTS, BAR) == []


def test_the_same_button_on_the_bare_map_is_buried():
    assert buried(*MAP, BAR) == ["map-recentre"]


def test_the_row_of_chips_alone_covers_nothing():
    assert buried(*MAP, LANES, BAR) == ["map-recentre"]


def test_a_button_of_the_search_page_itself_is_still_buried():
    assert buried(*MAP, LANES, RESULTS, OWN, BAR) == ["search-thing"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
