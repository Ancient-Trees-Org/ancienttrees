#!/usr/bin/env python3
"""emulator_lock.py - one session at a time on the one Android emulator.

Found 2026-11-10: a flow walk failed with "Process crashed" because another
session ran `am force-stop app.ancienttrees.map` on the same emulator in the
middle of it. Several Android sessions share Hidde's one emulator, so every
script that installs, starts or photographs the app takes this lock first and
waits while another holds it. The lock is the operating system's (flock), so a
session that dies lets go by itself.

    from emulator_lock import emulator
    with emulator("android_parity"):
        ...

    python3 scripts/emulator_lock.py --who      # who holds it now

THE EMULATOR, NEVER HIS PHONE (2026-11-24): with Hidde's Samsung on the USB
cable and no emulator running, a bare `adb` reached the phone, and a ButtonWalk
uninstalled his Play copy of the app ("another build's signature") and put a
debug build in its place. Holding the lock now pins ANDROID_SERIAL to a running
emulator (every adb and gradle call underneath inherits it) and refuses when
none runs. A script meant for his phone does not take this lock.
"""
import contextlib
import fcntl
import os
import pathlib
import subprocess
import sys
import time

LOCK = pathlib.Path.home() / "Library" / "Caches" / "ancienttrees-emulator.lock"
ADB = str(pathlib.Path(os.environ.get("ANDROID_HOME") or pathlib.Path.home() / "Library" / "Android" / "sdk") / "platform-tools" / "adb")


def emulators(listing):
    """Serials of emulators in `adb devices` output; a phone on a cable is never one."""
    out = []
    for line in listing.splitlines()[1:]:
        parts = line.split()
        if len(parts) >= 2 and parts[1] == "device" and parts[0].startswith("emulator-"):
            out.append(parts[0])
    return out


def pin_to_emulator():
    """ANDROID_SERIAL set to a running emulator, or exit: never a real phone."""
    try:
        listing = subprocess.run([ADB, "devices"], capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.TimeoutExpired) as e:
        sys.exit(f"adb did not answer ({e}); start the emulator first")
    found = emulators(listing)
    wanted = os.environ.get("ANDROID_SERIAL")
    if wanted and wanted not in found:
        sys.exit(f"ANDROID_SERIAL={wanted} is not a running emulator; refusing (a real phone is never tested on)")
    if not found:
        sys.exit("no emulator running; refusing to use a phone on the cable. Start the emulator first.")
    # One emulator at a time (Hidde, 2026-11-27: "zullen we onthouden dat niet tegelijk
    # meer te doen"): two emulators beside a Gradle build froze his 16 GB Mac and every
    # run was lost. Stop the other one first.
    if len(found) > 1:
        sys.exit(f"{len(found)} emulators are running ({', '.join(found)}); the Mac freezes with two. Stop all but one first.")
    os.environ["ANDROID_SERIAL"] = wanted or found[0]
    return os.environ["ANDROID_SERIAL"]


def has_route(text):
    """`ip route get 8.8.8.8` on the emulator found a way out."""
    return "unreachable" not in text.lower() and " dev " in text


def online(serial):
    """THE EMULATOR HAS NETWORK (2026-12-08): the release check of build 12 failed the
    Feed, Discover and a flow because the emulator said "Network is unreachable" and the
    app sat on its loading screen. Those were the emulator's failures, not the app's."""
    try:
        r = subprocess.run([ADB, "-s", serial, "shell", "ip", "route", "get", "8.8.8.8"],
                           capture_output=True, text=True, timeout=15)
        if not has_route(r.stdout + r.stderr):
            return False
        # A ROUTE IS NOT A NAME (2026-12-31): started on a hotspot, the emulator kept that
        # hotspot's name server after the Mac moved to wifi. It had a route and found no
        # host; seven tests of build 22 failed on it.
        r = subprocess.run([ADB, "-s", serial, "shell", "ping", "-c", "1", "-W", "3", "ancienttrees.app"],
                           capture_output=True, text=True, timeout=15)
    except subprocess.TimeoutExpired:
        return False
    return finds_names(r.stdout + r.stderr)


def finds_names(ping):
    """The address behind the name is enough: a network that drops the ping itself is fine."""
    return ping.lstrip().startswith("PING ")


def comes_online(serial, seconds=60, look=online, sleep=time.sleep):
    """A phone that has only just started gets its network a few seconds later: CI asked
    within the second it had booted and both button walks ended there (2026-12-26)."""
    end = time.time() + seconds
    while not look(serial):
        if time.time() >= end:
            return False
        sleep(3)
    return True


def clear_locks(avd):
    """A killed emulator leaves lock files, and the next start stops with "A snapshot
    operation ... is pending" (2026-11-29, again 2026-12-08)."""
    ini = pathlib.Path.home() / ".android" / "avd" / (avd + ".ini")
    folder = None
    if ini.exists():
        for line in ini.read_text().splitlines():
            if line.startswith("path="):
                folder = pathlib.Path(line[5:].strip())
    for f in (folder.glob("*.lock*") if folder and folder.exists() else []):
        f.unlink(missing_ok=True)


@contextlib.contextmanager
def emulator(who, wait_minutes=30, restart=None):
    """[restart] starts the pinned emulator again, True once it has booted: tried once
    for a phone that booted without network (CI, 2026-12-28, run 52263144678). One that
    has none after that either still ends the walk."""
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    f = open(LOCK, "a+")
    deadline = time.time() + wait_minutes * 60
    told = False
    while True:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            break
        except BlockingIOError:
            if not told:
                f.seek(0)
                print(f"emulator busy ({f.read().strip() or 'unknown'}); waiting", flush=True)
                told = True
            if time.time() > deadline:
                f.close()
                sys.exit(f"emulator still busy after {wait_minutes} minutes")
            time.sleep(5)
    f.seek(0)
    f.truncate()
    f.write(f"{who}, pid {os.getpid()}, since {time.strftime('%H:%M:%S')}\n")
    f.flush()
    try:
        serial = pin_to_emulator()
        up = comes_online(serial)
        if not up and restart:
            print(f"note: {serial} booted without network; starting it once more", flush=True)
            up = restart() and comes_online(serial)
        if not up:
            sys.exit(f"{serial} has no network (no route out); every screen that loads trees would "
                     "fail for the emulator's sake. Cold-boot it: release_check.py --emulator does.")
        yield
    finally:
        f.seek(0)
        f.truncate()
        fcntl.flock(f, fcntl.LOCK_UN)
        f.close()


if __name__ == "__main__":
    if "--who" in sys.argv:
        print(LOCK.read_text().strip() if LOCK.exists() and LOCK.read_text().strip() else "free")
