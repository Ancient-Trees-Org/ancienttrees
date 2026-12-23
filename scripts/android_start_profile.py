#!/usr/bin/env python3
"""Record which code a cold start of the Android app runs, so the phone prepares it at install.

    python3 scripts/android_start_profile.py            # build, record, write the profile
    python3 scripts/android_start_profile.py --no-build # record with the build already made

Writes android/app/src/main/baseline-prof.txt, which Gradle compiles into every
release (Android's "Baseline Profile"). Until 2026-12-22 the app shipped only its
libraries' profile and none for its own code. Run it again when the start screen,
the map tab or the sign-in wall changes a lot; an old profile does no harm, code it
names that is gone is skipped.
Since 2026-12-23 a signed-out start builds no map, so a recording made signed out
loses the map's own lines: keep the ones of 2026-12-22, or record signed in as well.

How: an unshrunk release build (-PstartProfile, so names are as written) starts a few
times on the emulator, Android's own runtime notes what ran, and `pm dump-profiles`
prints it. The same steps Google's Baseline Profile plugin takes, without the extra
module and dependency. Takes the emulator lock; the app's data on it is kept.
"""
import pathlib
import re
import subprocess
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from android_release import ANDROID, gradle  # noqa: E402
from emulator_lock import ADB, emulator  # noqa: E402

PKG = "app.ancienttrees.map"
APK = ANDROID / "app" / "build" / "outputs" / "apk" / "release" / "app-release.apk"
OUT = ANDROID / "app" / "src" / "main" / "baseline-prof.txt"
STARTS = 4
# A profile that lost most of its lines was a start that did not happen.
MIN_OURS = 300


def sh(cmd, timeout=60):
    return subprocess.run([ADB, "shell", cmd], capture_output=True, text=True, timeout=timeout).stdout


def rules(text):
    """The profile's lines worth shipping, sorted: no compiler-made lambda numbers from
    the runtime itself, no framework classes (the phone has its own profile for those) and
    no AndroidX: Compose and the rest bring their own (40,000 of 50,000 lines)."""
    keep = set()
    for line in text.splitlines():
        line = line.strip()
        if re.match(r"^[HSP]*\[*L(android|java|javax|dalvik|sun|libcore|com/android|androidx)/", line):
            continue
        if re.match(r"^[HSP]*L[\w/$-]+;", line) and "$$ExternalSynthetic" not in line:
            keep.add(line)
    return sorted(keep, key=lambda l: (l.lstrip("HSP"), l))


def main():
    if "--no-build" not in sys.argv:
        gradle("assembleRelease", "-PstartProfile")
    with emulator("android_start_profile"):
        r = subprocess.run([ADB, "install", "-r", str(APK)], capture_output=True, text=True)
        if r.returncode:
            sys.exit("install failed: " + r.stdout + r.stderr)
        sh(f"cmd package compile --reset {PKG}")
        for _ in range(STARTS):
            sh(f"am force-stop {PKG}")
            sh(f"am start -W -n {PKG}/app.ancienttrees.MainActivity")
            time.sleep(7)
            sh(f"am broadcast -a androidx.profileinstaller.action.SAVE_PROFILE {PKG}/androidx.profileinstaller.ProfileInstallReceiver")
            time.sleep(1)
        said = sh(f"pm dump-profiles --dump-classes-and-methods {PKG}")
        text = sh(f"cat /data/misc/profman/{PKG}-primary.prof.txt")
        sh(f"am force-stop {PKG}")
    got = rules(text)
    ours = [l for l in got if "Lapp/ancienttrees/" in l]
    print(f"{len(got)} lines, {len(ours)} of our own code")
    if len(ours) < MIN_OURS:
        sys.exit("too little of our own code; nothing written. " + said[-300:])
    OUT.write_text("\n".join(got) + "\n")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
