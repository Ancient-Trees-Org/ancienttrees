#!/usr/bin/env python3
"""android_languages.py - every language of the app reaches every phone.

Hidde, build 13 (2026-12-09): "ik heb de android app op spaans gezet maar er
gebeurt werkelijk niks". A bundle split by language gives a phone only its
system languages, so a language chosen for the app alone (Android 13+, the
Language row in Settings) had no strings to show. The bundle keeps every
language in its base (build.gradle.kts `bundle { language { enableSplit = false } }`).

Exit 1 when the build file splits by language again. Checked by hand on
2026-12-09: bundletool's apks for Hidde's Samsung had base-nl.apk before the
change and no language split after. Run by the release check (android-languages).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GRADLE = ROOT / "android" / "app" / "build.gradle.kts"


def languages() -> list[str]:
    m = re.search(r"localeFilters \+= listOf\(([^)]*)\)", GRADLE.read_text())
    return re.findall(r'"([a-z]{2})"', m.group(1)) if m else []


def split_off(gradle: str) -> bool:
    """True when the build file keeps languages out of the splits."""
    return bool(re.search(r"language\s*\{\s*enableSplit\s*=\s*false\s*\}", gradle))


def main() -> int:
    if not split_off(GRADLE.read_text()):
        print("build.gradle.kts splits the bundle by language: a phone gets only its system languages")
        return 1
    print(f"the bundle keeps all {len(languages())} languages in its base")
    return 0


if __name__ == "__main__":
    sys.exit(main())
