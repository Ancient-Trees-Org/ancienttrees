#!/usr/bin/env python3
"""Every button on the iPhone app answers: ButtonWalk at night on Hidde's Mac.

It ran daily on GitHub (buttonwalk.yml) until 2026-12-28, where 9 of the last 16
red runs only meant that GitHub had no Mac free. nacht-qa runs it now, as its last
simulator work: one half a night (signed out or signed in, the one that waited
longest), on the release check's own build and phone. A half that passed on this
exact app code is not walked again. The release check still walks both.

    python3 scripts/ios_buttons.py            the half whose turn it is
    python3 scripts/ios_buttons.py --status

Exit 0 passed or nothing to do, 1 a button is dead or the build failed (the last
line names the log), 2 not run (the Mac is busy, or too little night left).
"""
import datetime
import json
import subprocess
import sys

import heavy_lock
import release_check as rc

HALVES = ("SignedOut", "SignedIn")
STATE = heavy_lock.main_checkout() / "out" / "ios-buttons.json"
STOP = (6, 40)          # nacht-qa stops at 06:45
LONGEST = 120           # minutes for one half
SHORTEST = 45           # less night than this: do not start
WHO = "knoppentest"


def app_code():
    return subprocess.run(["git", "rev-parse", "HEAD:ios"], cwd=rc.ROOT, capture_output=True,
                          text=True).stdout.strip()


def turn(state, code):
    """The half that waited longest, or None when both passed on this code."""
    open_ = [h for h in HALVES if not (state.get(h, {}).get("status") == "pass"
                                       and state[h].get("code") == code)]
    return min(open_, key=lambda h: state.get(h, {}).get("when", ""), default=None)


def minutes_left(now):
    """Until STOP in the night; the whole time by day."""
    if 7 <= now.hour < 18:
        return LONGEST
    end = now.replace(hour=STOP[0], minute=STOP[1], second=0, microsecond=0)
    if now.hour >= 18:
        end += datetime.timedelta(days=1)
    return min(LONGEST, int((end - now).total_seconds() // 60))


def main():
    try:
        state = json.loads(STATE.read_text())
    except (OSError, ValueError):
        state = {}
    if "--status" in sys.argv:
        print(json.dumps(state, indent=1))
        return 0
    code = app_code()
    half = turn(state, code)
    if not half:
        print("ios_buttons: both halves passed on this app code, nothing to do")
        return 0
    if minutes_left(datetime.datetime.now()) < SHORTEST:
        print("ios_buttons: not run, too little night left")
        return 2
    if not heavy_lock.take(WHO):
        print(f"ios_buttons: not run, {heavy_lock.holder()} holds the Mac")
        return 2
    try:
        folder = rc.OUT.parent / "ios-buttons"
        folder.mkdir(parents=True, exist_ok=True)
        build = next(s for s in rc.ios_stages() if s["name"] == "ios-build")
        done = rc.run_stage(build, folder)
        if done["status"] == "pass":
            left = max(1, minutes_left(datetime.datetime.now()))
            walk = dict(rc.xcode("test-without-building", rc.SMALL_OLD,
                                 only=[f"AncientTreesUITests/ButtonWalk/testEveryButtonAnswers{half}"]),
                        location=(rc.SMALL_OLD[1], "52.0907,5.1214"))
            done = rc.run_stage(rc.stage(f"ios-buttons-{half}", "every button answers", walk,
                                         left * rc.MIN), folder)
        state[half] = {"status": done["status"], "code": code,
                       "when": datetime.datetime.now().isoformat(timespec="seconds"),
                       "minutes": done["seconds"] // 60}
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(state, indent=1) + "\n")
        print(f"ios_buttons: {half} {done['status']}, log {folder / (done['name'] + '.log')}")
        return 0 if done["status"] == "pass" else 1
    finally:
        heavy_lock.free(WHO)


if __name__ == "__main__":
    sys.exit(main())
