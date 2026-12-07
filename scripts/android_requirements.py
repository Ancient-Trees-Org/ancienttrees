#!/usr/bin/env python3
"""android_requirements.py - a new Android build never asks more of a phone than the last released one.

Google Play installs and updates the app only on devices that have every hardware feature
the manifest requires, including the ones Android IMPLIES from a permission (CAMERA implies
a rear autofocus camera unless the manifest says otherwise). No emulator test sees this: the
emulator has every feature. Build 10 (2026-12-07) asked for a camera through the new in-app
camera and Play showed 366 device models lost against build 9, caught only on Play's own
review screen. This check reads what the built app requires (aapt2 badging, implied features
included) and compares it with data/android-requirements.json, the last released build's.

    python3 scripts/android_requirements.py                 # check the debug apk the unit stage built
    python3 scripts/android_requirements.py --apk <file>    # check another apk
    python3 scripts/android_requirements.py --record <versionCode>   # after Play releases a build

Exit 1 when the build requires a feature the baseline did not, raises minSdk, or drops a
screen size or a processor type. A requirement that is truly needed is recorded on purpose
with --record, never slipped through. The session that adds a build to
data/android-releases.json runs --record in the same change.
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SDK = pathlib.Path.home() / "Library" / "Android" / "sdk"
APK = ROOT / "android" / "app" / "build" / "outputs" / "apk" / "debug" / "app-debug.apk"
BASELINE = ROOT / "data" / "android-requirements.json"


def aapt2():
    tools = sorted((SDK / "build-tools").glob("*/aapt2"))
    if not tools:
        sys.exit(f"no aapt2 under {SDK / 'build-tools'}")
    return str(tools[-1])


def badging(apk):
    r = subprocess.run([aapt2(), "dump", "badging", str(apk)], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"aapt2 could not read {apk}: {r.stderr.strip()[:300]}")
    return r.stdout


def requirements(text):
    """What a phone must have, from aapt2 badging output."""
    required = set()
    for line in text.splitlines():
        m = re.match(r"\s*uses-(?:implied-)?feature: name='([^']+)'", line)
        if m:
            required.add(m.group(1))
    m = re.search(r"minSdkVersion:'(\d+)'", text)
    screens = re.search(r"supports-screens:(.*)", text)
    abis = re.search(r"native-code:(.*)", text)
    return {
        "required_features": sorted(required),
        "min_sdk": int(m.group(1)) if m else None,
        "supports_screens": sorted(re.findall(r"'([^']+)'", screens.group(1))) if screens else [],
        "native_code": sorted(re.findall(r"'([^']+)'", abis.group(1))) if abis else [],
    }


def compare(now, base):
    """Each way the new build would reach fewer phones than the baseline."""
    bad = []
    for f in sorted(set(now["required_features"]) - set(base["required_features"])):
        bad.append(f"requires {f}, which build {base['build']} did not: Play leaves out every device "
                   f"without it (declare it android:required=\"false\" if the app copes without)")
    if base.get("min_sdk") and now["min_sdk"] and now["min_sdk"] > base["min_sdk"]:
        bad.append(f"minSdk {base['min_sdk']} -> {now['min_sdk']}: older Android versions lose the app")
    for s in sorted(set(base["supports_screens"]) - set(now["supports_screens"])):
        bad.append(f"no longer supports {s} screens")
    for a in sorted(set(base["native_code"]) - set(now["native_code"])):
        bad.append(f"no longer ships {a} code: phones with that processor lose the app")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apk", default=str(APK))
    ap.add_argument("--record", type=int, metavar="VERSIONCODE")
    a = ap.parse_args()
    apk = pathlib.Path(a.apk)
    if not apk.exists():
        sys.exit(f"no apk at {apk} (build it first: gradlew assembleDebug)")
    now = requirements(badging(apk))
    if a.record:
        BASELINE.write_text(json.dumps(dict(
            _note="What the last build released on Google Play asks of a phone. Written by "
                  "scripts/android_requirements.py --record <versionCode> when a build is released; "
                  "a new build may not ask more (release check stage android-requirements).",
            build=a.record, recorded=datetime.date.today().isoformat(), **now), indent=1) + "\n")
        print(f"baseline: build {a.record}, requires {', '.join(now['required_features']) or 'nothing'}")
        return
    base = json.loads(BASELINE.read_text())
    bad = compare(now, base)
    if bad:
        print(f"this build reaches FEWER devices than build {base['build']}:")
        for b in bad:
            print("  " + b)
        sys.exit(1)
    print(f"ok: asks nothing of a phone that build {base['build']} did not "
          f"({', '.join(now['required_features'])}; minSdk {now['min_sdk']})")


if __name__ == "__main__":
    main()
