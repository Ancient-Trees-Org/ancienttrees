#!/usr/bin/env python3
"""One heavy job on the Mac at a time: a simulator walk, an emulator, a Gradle build.

Why (2026-12-11, Hidde: "Ja, bouw ze"): the release check of 2026-12-10 ran
its signed-out ButtonWalk at 03:00 when nacht-qa started an Android emulator
and a Gradle build beside it, and the iOS test runner fell over under the load
(no app crash). The night list said a release check was on; nothing stopped
nacht-qa all the same. A 16 GB Mac takes one heavy job (memory note
"one emulator at a time").

The lock is one file in the main checkout's out/, so every worktree sees the
same one. It names who holds it and until when; a lock past its time is free,
so a holder that died never blocks the next night.

    python3 scripts/heavy_lock.py --status
    python3 scripts/heavy_lock.py --take qa --hours 3     exit 1 when another holds it
    python3 scripts/heavy_lock.py --free qa
    python3 scripts/heavy_lock.py --wait release-check --until 07:00 --hours 3
                                                          waits for it, then takes it

release_check.py takes it as "release-check" for every stage it runs and keeps
it until 07:00 the next morning when started in the evening (the fixing between
stages counts too), until all stages pass. nacht-qa takes it as "qa" before any
CI-red work and skips that work when the release check holds it.
"""
import argparse
import datetime
import json
import os
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent.parent


def main_checkout():
    """The main checkout (worktrees share its .git), so all see one lock."""
    try:
        common = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=HERE, capture_output=True,
                                text=True, timeout=10).stdout.strip()
    except Exception:
        return HERE
    if not common:
        return HERE
    p = pathlib.Path(common)
    if not p.is_absolute():
        p = (HERE / p).resolve()
    return p.parent


LOCK = main_checkout() / "out" / "heavy-lock.json"


def now():
    return datetime.datetime.now()


def read():
    try:
        d = json.loads(LOCK.read_text())
    except Exception:
        return None
    try:
        if datetime.datetime.fromisoformat(d["until"]) <= now():
            return None
    except Exception:
        return None
    return d


def write(d):
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    tmp = LOCK.with_suffix(".tmp")
    tmp.write_text(json.dumps(d, indent=1))
    os.replace(tmp, LOCK)


def default_until(hours):
    """Started between 18:00 and 07:00: held until 07:00, the night's end. Else `hours` from now."""
    t = now()
    if t.hour >= 18 or t.hour < 7:
        end = t.replace(hour=7, minute=0, second=0, microsecond=0)
        if t.hour >= 18:
            end += datetime.timedelta(days=1)
        return end
    return t + datetime.timedelta(hours=hours)


def take(who, hours=3, until=None):
    """Take or extend the lock. False when somebody else holds it."""
    held = read()
    if held and held.get("who") != who:
        return False
    end = until or default_until(hours)
    if held and held.get("who") == who:
        end = max(end, datetime.datetime.fromisoformat(held["until"]))
    write({"who": who, "since": (held or {}).get("since") or now().isoformat(timespec="seconds"),
           "until": end.isoformat(timespec="seconds"), "pid": os.getpid()})
    return True


def free(who):
    held = read()
    if held and held.get("who") == who:
        LOCK.unlink(missing_ok=True)
        return True
    return False


def holder():
    held = read()
    return held.get("who") if held else None


def wait(who, hours=3, give_up=None, every=60):
    """Wait until the lock is free (or ours), then take it. False when give_up passed first."""
    said = False
    while not take(who, hours):
        if give_up and now() >= give_up:
            return False
        if not said:
            print(f"heavy lock held by {holder()}; waiting", flush=True)
            said = True
        time.sleep(every)
    return True


def clock(s):
    h, m = (int(x) for x in s.split(":"))
    t = now().replace(hour=h, minute=m, second=0, microsecond=0)
    return t if t > now() else t + datetime.timedelta(days=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--take")
    ap.add_argument("--free")
    ap.add_argument("--wait")
    ap.add_argument("--hours", type=float, default=3)
    ap.add_argument("--until", help="HH:MM: give up waiting at this time")
    a = ap.parse_args()
    if a.take:
        if take(a.take, a.hours):
            print(f"heavy lock taken by {a.take} until {read()['until']}")
            return 0
        h = read()
        print(f"heavy lock held by {h['who']} until {h['until']}; do no heavy work now")
        return 1
    if a.free:
        print("freed" if free(a.free) else "not held by " + a.free)
        return 0
    if a.wait:
        ok = wait(a.wait, a.hours, clock(a.until) if a.until else None)
        print(f"heavy lock taken by {a.wait}" if ok else f"gave up: still held by {holder()}")
        return 0 if ok else 1
    h = read()
    print(f"held by {h['who']} until {h['until']}" if h else "free")
    return 0


if __name__ == "__main__":
    sys.exit(main())
