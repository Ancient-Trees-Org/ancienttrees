#!/usr/bin/env python3
"""Every iPhone translation keeps its placeholder slots in order (build 50, 2026-12-09).

Build 50 crashed on opening the Feed in Japanese: "Photographed %lld trees in %@"
read "%@で%lld本...", the place first with no position numbers, so the number went
into the text slot. A translation that moves a slot must number it (%1$lld, %2$@).
Fixed on main by fca28c121; qa.py's check_app_translations_keep_their_placeholders
refuses the next one, and this script runs that same check for the release check
(scripts/release_check.py, stage ios-placeholders).

    python3 scripts/test_app_translation_placeholders.py      # exit 1 when one is wrong
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import qa  # noqa: E402


def main():
    bad = qa.check_app_translations_keep_their_placeholders()
    for b in bad:
        print(b)
    if not bad:
        print("every translation keeps its slots in order")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
