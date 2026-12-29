#!/usr/bin/env python3
"""release_check.py - the release check: is this app build safe to put out?

Hidde, 2026-12-06: "voordat ik iets release een test systeem aan kunnen zetten
die zorgt dat we zo zeker mogelijk zijn dat de app veilig is te releasen en dat
deze in de nacht kan runnen als ik m aanvraag zonder dat ik nog iets hoef te
doen zodat volgende ochtend alles klaar is". Builds 47 and 48 each shipped one
crash a real phone found in a day: a screen too deep for a small iPhone's stack,
and trees opened in a row. Neither was tested for. This runs everything we have,
plus the checks those two crashes taught, in one go, and writes one page that
starts with yes or no.

    python3 scripts/release_check.py --platform ios          # everything for iOS
    python3 scripts/release_check.py --platform android
    python3 scripts/release_check.py --platform both
    python3 scripts/release_check.py --list --platform ios   # the stages
    python3 scripts/release_check.py --run <dir> --stage ios-depth   # one stage again, same run
    python3 scripts/release_check.py --run <dir> --failed    # every stage that did not pass, again
    python3 scripts/release_check.py --run <dir> --report    # the page again

A run lives in out/release-check/<stamp>/: one JSON and one log per stage,
summary.json and report.html. Each stage has its own time limit, so one stuck
simulator never eats the night (2026-11-27: one Gradle call sat two and a half
hours). The stages run one at a time: one simulator or emulator, one heavy job
(the Mac froze with two on 2026-11-27). Runs from a worktree under
.claude/worktrees/ (the night prompt, RELEASE_CHECK.md, makes one off origin/main).

What it never does: upload, submit, send mail, or touch Hidde's phone. The
build it makes stays on the Mac; uploading is his button.

Exit 0 when every required stage passed, 1 otherwise.
"""
import argparse
import datetime
import html
import json
import os
import pathlib
import signal
import subprocess
import sys
import time

import heavy_lock
import release_coverage

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "release-check"
HISTORY = ROOT / "data" / "release-checks.json"
PROJECT = ROOT / "ios" / "AncientTrees" / "AncientTrees.xcodeproj"
DERIVED = pathlib.Path.home() / "Library" / "Developer" / "Xcode" / "DerivedData" / "at-release-check"
FIT_SCRATCH = DERIVED.parent / "at-release-check-fit"
JBR = "/Applications/Android Studio.app/Contents/jbr/Contents/Home"
ADB = str(pathlib.Path.home() / "Library" / "Android" / "sdk" / "platform-tools" / "adb")
PY = sys.executable

# The two iPhones of the check. The small old one is where build 47 died (iPhone
# SE, iOS 18); the big new one is what most people carry. Both are in
# devices_tidy.py's fixed set, and neither is the simulator a session keeps
# booted for Hidde.
SMALL_OLD = ("iPhone SE (sweep) iOS 18.6", "38108FF1-DE62-47F0-AD6F-51D6FF04B614")
BIG_NEW = ("iPhone 17 Pro iOS 26.5", "C3B37B9B-73D1-4F62-992B-CD3A2A233DE3")

MIN = 60

# The app's languages besides English (Localizable.xcstrings).
LANGUAGES = [("nl", "Dutch"), ("de", "German"), ("fr", "French"), ("es", "Spanish"),
             ("it", "Italian"), ("pt", "Portuguese"), ("ja", "Japanese"), ("ko", "Korean")]


def xcode(action, device, only=None, skip=None, env=None):
    cmd = ["xcodebuild", action, "-project", str(PROJECT), "-scheme", "AncientTrees",
           "-destination", f"platform=iOS Simulator,id={device[1]}",
           "-derivedDataPath", str(DERIVED), "CODE_SIGNING_ALLOWED=NO"]
    if action != "build-for-testing":
        # Clones of the simulator left one in "Invalid device state" after a crash (2026-12-06).
        cmd += ["-parallel-testing-enabled", "NO"]
    for o in only or []:
        cmd.append(f"-only-testing:{o}")
    for s in skip or []:
        cmd.append(f"-skip-testing:{s}")
    return {"cmd": cmd, "env": env or {}}


def py(*args):
    return {"cmd": [PY, *args], "env": {}}


def gradle(*tasks):
    # A fresh worktree has no android/local.properties, so the SDK comes from the
    # environment (the first night run, 2026-12-06, failed every stage on this).
    return {"cmd": ["./gradlew", "--no-daemon", *tasks],
            "env": {"JAVA_HOME": JBR, "ANDROID_HOME": str(pathlib.Path.home() / "Library" / "Android" / "sdk")},
            "cwd": "android"}


def stage(name, what, run, limit, catches=(), required=True):
    return {"name": name, "what": what, "run": run, "limit": limit,
            "catches": list(catches), "required": required}


# Where the walks nobody gave a stage of their own go. Which ones is read from the tests
# themselves (release_coverage.py), so a new walk is in the check the day it is written
# (Hidde, 2026-12-29); this was a list by hand and missed five on that day.
OTHERS = "every walk without a stage of its own"


def with_others(stages, make, platform):
    named = set()
    for s in stages:
        if s != OTHERS:
            for word in s["run"]["cmd"]:
                w = word.removeprefix("-only-testing:AncientTreesUITests/").split("/")[0].split("#")[0]
                named.add(w)
    return [make(release_coverage.other_walks(platform, named)) if s == OTHERS else s for s in stages]


def ios_stages():
    unit = "AncientTreesTests"
    ui = "AncientTreesUITests"

    def others(walks):
        return stage("ios-other-walks", "the walks each bug report left behind",
                     xcode("test-without-building", SMALL_OLD, only=[f"{ui}/{w}" for w in walks]), 60 * MIN,
                     ["ios:walk:ReviewNotReallyWalk"])

    return with_others([
        stage("ios-ledger", "every crash a person had names the check that catches it",
              py("scripts/crash_ledger.py", "--check"), 2 * MIN),
        stage("ios-coverage", "the check knows every walk, page and control, and its own test holds",
              py("scripts/test_release_coverage.py"), 2 * MIN),
        stage("ios-depth-list", "the screen-depth test builds every view of the app",
              py("scripts/screen_depth_list.py"), 2 * MIN),
        stage("ios-depth-source", "TreeDetail's sections stay type-erased (build 47)",
              py("scripts/test_treedetail_depth.py"), 2 * MIN, ["ios:source:test_treedetail_depth"]),
        stage("ios-pushed-stores", "every pushed page gets the app's stores itself (build 48's crash)",
              py("scripts/test_pushed_pages_get_stores.py"), 2 * MIN, ["ios:source:test_pushed_pages_get_stores"]),
        stage("ios-placeholders", "every translation keeps its placeholder slots in order (build 50's Japanese Feed crash)",
              py("scripts/test_app_translation_placeholders.py"), 2 * MIN,
              ["ios:source:test_app_translation_placeholders"]),
        stage("ios-build","the app and its tests compile, small old iPhone",
              xcode("build-for-testing", SMALL_OLD), 30 * MIN),
        stage("ios-depth", "every screen builds on a stack smaller than an old iPhone leaves (build 47's crash)",
              xcode("test-without-building", SMALL_OLD, only=[f"{unit}/ScreenDepthTests"]), 10 * MIN,
              ["ios:depth:ScreenDepthTests"]),
        stage("ios-unit", "every unit test, small old iPhone",
              xcode("test-without-building", SMALL_OLD, only=[unit], skip=[f"{unit}/ScreenDepthTests"]), 25 * MIN,
              ["ios:unit:VotesTests", "ios:unit:MyTreesTests", "ios:upgrade:UpgradeTests"]),
        stage("ios-rapid-small", "trees opened one after another from the map (build 48's crash), small old iPhone",
              xcode("test-without-building", SMALL_OLD, only=[f"{ui}/RapidTreeOpensWalk"]), 15 * MIN,
              ["ios:walk:RapidTreeOpensWalk"]),
        stage("ios-stress-small", "ninety random actions, small old iPhone",
              xcode("test-without-building", SMALL_OLD, only=[f"{ui}/StressWalk"]), 20 * MIN,
              ["ios:walk:StressWalk"]),
        stage("ios-flows", "every flow walked with a finger, always a way back",
              xcode("test-without-building", SMALL_OLD, only=[f"{ui}/FlowWalk"]), 40 * MIN,
              ["ios:walk:FlowWalk"]),
        # Two stages since 2026-12-29: more screens (Activity, a profile, your own tree), and
        # one of 2 h for both halves would have run out.
        stage("ios-buttons-signed-out", "every button on the main screens answers, signed out",
              dict(xcode("test-without-building", SMALL_OLD, only=[f"{ui}/ButtonWalk/testEveryButtonAnswersSignedOut"]),
                   location=(SMALL_OLD[1], "52.0907,5.1214")), 120 * MIN),
        stage("ios-buttons-signed-in", "every button on the main screens answers, signed in",
              dict(xcode("test-without-building", SMALL_OLD, only=[f"{ui}/ButtonWalk/testEveryButtonAnswersSignedIn"]),
                   location=(SMALL_OLD[1], "52.0907,5.1214")), 120 * MIN),
        # In no stage until 2026-12-29: only GitHub ran it.
        stage("ios-map-and-tabs", "the map, its list and sheet, search, pins, the tabs and the way back",
              xcode("test-without-building", SMALL_OLD, only=[f"{ui}/AncientTreesUITests"]), 40 * MIN),
        # Every other walk launches with -no-wall; this is the first screen every new
        # person meets (Hidde, 2026-12-09: "de harde inlogwall zit er bij beide in?").
        stage("ios-wall", "the sign-in wall: nothing behind it, email through to check-your-email, never signed in",
              xcode("test-without-building", SMALL_OLD,
                    only=[f"{ui}/SignInWallWalk", f"{ui}/SignInFormWalk"]), 10 * MIN),
        stage("ios-signed-out", "signed out, every account control asks first",
              xcode("test-without-building", SMALL_OLD, only=[f"{ui}/SignedOutWalk"]), 20 * MIN),
        stage("ios-signed-in", "the real test account: save, read back, clean up",
              xcode("test-without-building", SMALL_OLD, only=[f"{ui}/SignedInRoundTrip"],
                    env={"RELEASE_CHECK_SESSION": "1"}), 20 * MIN),
        stage("ios-faults", "offline, slow, server error, expired session, garbage feed",
              # RefusedWalk needs location refused on the simulator. Nothing here set it,
              # so it passed or failed on what the last run left behind (2026-12-24).
              dict(xcode("test-without-building", SMALL_OLD, only=[f"{ui}/FaultWalk", f"{ui}/RefusedWalk"]),
                   refuse_location=SMALL_OLD[1]), 25 * MIN),
        OTHERS,
    ] + [
        # EVERY LANGUAGE (Hidde, 2026-12-10, after build 50 crashed in French and
        # Japanese): the random walk and every flow again with the app in that language.
        stage(f"ios-lang-{code}", f"ninety random actions and every flow with the app in {name}",
              xcode("test-without-building", SMALL_OLD, only=[f"{ui}/StressWalk", f"{ui}/FlowWalk"],
                    env={"TEST_RUNNER_AT_LANG": code}), 20 * MIN,
              ["ios:walk:StressWalk", "ios:walk:FlowWalk"])
        for code, name in LANGUAGES
    ] + [
        stage("ios-rapid-big", "trees opened in a row, big new iPhone",
              xcode("test", BIG_NEW, only=[f"{ui}/RapidTreeOpensWalk"]), 30 * MIN,
              ["ios:walk:RapidTreeOpensWalk"]),
        stage("ios-fit-small", "nothing cut off or drifting at the left and right edges, small and large text",
              # Required since 2026-12-09: CI's look and floor jobs fail on the same
              # findings and release.py refuses to archive while CI is red, so a "yes"
              # here with this red was a yes release.py would refuse.
              # ITS OWN BUILD FOLDER (2026-12-22): appfit builds in /tmp/dd by default, and
              # macOS clears files in /tmp nobody touched for three days, so half a module
              # cache was left and the app "did not build" with nothing wrong in it.
              dict(py("scripts/appfit.py", "--device", "iPhone SE (sweep)"),
                   env={"CLAUDE_SCRATCHPAD": str(FIT_SCRATCH)}), 40 * MIN),
    ], others, "ios")


def android_stages():
    def others(walks):
        return stage("android-other-walks", "the walks each bug report left behind, and a save on the real test account",
                     py("scripts/android_walk.py", "--no-build", "--limit", "1500", "--only", *walks), 60 * MIN)

    return with_others([
        stage("android-ledger", "every crash a person had names the check that catches it",
              py("scripts/crash_ledger.py", "--check"), 2 * MIN),
        stage("android-unit", "every unit test, and the app and its tests compile",
              gradle("assembleDebug", "assembleDebugAndroidTest", "testDebugUnitTest"), 30 * MIN,
              ["android:unit:GroupedSectionTest"]),
        # No emulator sees this: it has every feature. Build 10 asked for a camera and Play
        # would have dropped 366 device models (2026-12-07).
        stage("android-requirements", "asks nothing of a phone the last released build did not",
              py("scripts/android_requirements.py"), 2 * MIN),
        stage("android-languages", "every language of the app reaches every phone (no language split)",
              py("scripts/android_languages.py"), 1 * MIN),
        stage("android-release-build", "the release bundle as Google Play takes it (R8 on)",
              gradle("bundleRelease"), 25 * MIN),
        stage("android-emulator", "one emulator running (the one already up, else the medium phone)",
              py("scripts/release_check.py", "--emulator"), 10 * MIN),
        stage("android-rapid", "trees opened one after another from the map",
              py("scripts/android_walk.py", "--no-build", "--only", "FlowWalk#rapidTreeOpens"), 15 * MIN,
              ["android:walk:rapidTreeOpens"]),
        stage("android-cold-start", "tapping through the first seconds of a cold start (build 9's freeze)",
              py("scripts/android_walk.py", "--no-build", "--only", "FlowWalk#coldStartTaps"), 10 * MIN,
              ["android:walk:coldStartTaps"]),
        # Android ends the app in the background when it needs memory (142 times on 53
        # phones in 30 days); the person must come back where they were (2026-12-07).
        stage("android-kill-restore", "back on the same tree after Android ended the app in the background",
              py("scripts/android_kill_restore.py"), 10 * MIN),
        stage("android-monkey", "3,000 random touches from Android's own monkey, fixed seed",
              py("scripts/release_check.py", "--monkey"), 20 * MIN),
        # Every other walk launches with -no-wall (Hidde, 2026-12-09: "de harde
        # inlogwall zit er bij beide in?").
        stage("android-wall", "the sign-in wall: nothing behind it, email through to check-your-email, never signed in",
              py("scripts/android_walk.py", "--no-build", "--only", "SignInWallWalk", "SignInFormWalk"), 10 * MIN),
        stage("android-flows", "every flow walked with a finger",
              py("scripts/android_walk.py", "--no-build", "--only", "FlowWalk"), 60 * MIN,
              ["android:walk:FlowWalk"]),
        stage("android-buttons", "every button on the main screens answers",
              # 16 screens, signed out and in, 1 to 12 minutes each: about 70 to 100 minutes
              # on the medium phone (the first night run ran out of its hour, 2026-12-06).
              py("scripts/android_walk.py", "--no-build", "--only", "ButtonWalk"), 180 * MIN),
        # --limit under the stage's own time: a walk that stops answering then still has
        # room for a restarted emulator and its one retry.
        stage("android-feed-tiles", "the feed's tiles open what they show",
              py("scripts/android_walk.py", "--no-build", "--limit", "480", "--only", "FeedTileWalk"), 20 * MIN),
        # Hidde, 2026-12-08: "is die meegenomen", the swipe up on a pin's card.
        stage("android-card-swipe", "a swipe up on a tapped pin's card opens the tree",
              py("scripts/android_walk.py", "--no-build", "--limit", "220", "--only", "CardSwipeWalk"), 10 * MIN),
        # Until 2026-12-27 these ran on GitHub only, never in this check.
        OTHERS,
    ], others, "android")


def _test_session_env():
    """The test account's session for SignedInRoundTrip (it reads AT_SESSION; xcodebuild strips
    TEST_RUNNER_). The service key comes from ~/.ancienttrees-supabase.env as on every Mac script.
    Without it the walk skips, and a skipped walk is not a pass: the stage then fails on purpose."""
    env = dict(os.environ)
    keyfile = pathlib.Path.home() / ".ancienttrees-supabase.env"
    if keyfile.exists():
        for line in keyfile.read_text().splitlines():
            if line.startswith("SUPABASE_SERVICE_KEY="):
                env["SUPABASE_SERVICE_KEY"] = line.split("=", 1)[1].strip().strip('"')
    try:
        out = subprocess.run([PY, "scripts/test_session.py"], cwd=ROOT, env=env, capture_output=True,
                             text=True, timeout=60)
        token = out.stdout.strip().splitlines()[-1] if out.returncode == 0 and out.stdout.strip() else ""
    except Exception:
        token = ""
    return {"TEST_RUNNER_AT_SESSION": token} if token.count("|") >= 3 else {"RELEASE_CHECK_NO_SESSION": "1"}


def stages_for(platform):
    if platform == "ios":
        return ios_stages()
    if platform == "android":
        return android_stages()
    return ios_stages() + android_stages()


# ---- the Android monkey, as a stage of its own -------------------------------

AVD = "Medium_Phone_API_37.0"


def running_emulators():
    """Emulator serials only. A bare `adb shell` with Hidde's phone on the cable says
    "more than one device", which read as "no emulator" and started a second copy of the
    running one, which never booted (release check of build 12, 2026-12-08)."""
    sys.path.insert(0, str(ROOT / "scripts"))
    from emulator_lock import emulators
    try:
        listing = subprocess.run([ADB, "devices"], capture_output=True, text=True, timeout=20).stdout
    except subprocess.TimeoutExpired:
        return []
    return emulators(listing)


def answers(serial):
    try:
        return subprocess.run([ADB, "-s", serial, "shell", "echo", "ok"], capture_output=True, text=True,
                              timeout=15).stdout.strip() == "ok"
    except subprocess.TimeoutExpired:
        return False


def qemu_pids(ps_output, avd):
    """The emulator processes of this phone in `ps -axo pid=,command=` output, whether
    adb sees them or not. The release check of 2026-12-09 found two of them at once:
    a boot that gave up after eight minutes left its emulator running where adb could
    not see it, the next boot started a second one, and the phone came up without
    network. test_release_check_emulator.py."""
    pids = []
    for line in ps_output.splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) != 2 or not parts[0].isdigit():
            continue
        args = parts[1].split()
        if not args or "qemu-system" not in pathlib.Path(args[0]).name:
            continue
        if any(a == "-avd" and b == avd for a, b in zip(args, args[1:])):
            pids.append(int(parts[0]))
    return pids


def stop_stray_emulators():
    """Stop every emulator process of this phone, seen by adb or not."""
    ps = subprocess.run(["ps", "-axo", "pid=,command="], capture_output=True, text=True).stdout
    pids = qemu_pids(ps, AVD)
    for pid in pids:
        print(f"stopping a leftover {AVD} emulator (pid {pid})")
        subprocess.run(["kill", "-9", str(pid)], capture_output=True)
    if pids:
        time.sleep(5)


def start_emulator():
    """One emulator for the Android stages: the one already running if it answers and has
    network, else the medium phone from a cold boot."""
    sys.path.insert(0, str(ROOT / "scripts"))
    from emulator_lock import clear_locks, online
    # One heavy job: the check's own iPhones go down before an emulator comes up.
    for _, udid in (SMALL_OLD, BIG_NEW):
        subprocess.run(["xcrun", "simctl", "shutdown", udid], capture_output=True)
    up = running_emulators()
    if up and answers(up[0]) and online(up[0]):
        print(f"an emulator is running ({up[0]}) and has network")
        return 0
    for serial in up:
        print(f"{serial} does not answer or has no network; stopping it for a cold boot")
        subprocess.run([ADB, "-s", serial, "emu", "kill"], capture_output=True, timeout=60)
    if up:
        time.sleep(10)
    # One emulator, never two: adb lists only the ones that answer it.
    stop_stray_emulators()
    clear_locks(AVD)
    emu = pathlib.Path.home() / "Library" / "Android" / "sdk" / "emulator" / "emulator"
    # Cold: a snapshot brought the network back broken once (2026-12-08). Headless, as
    # the emulator that did boot that day: started with a window from the check, it ran
    # eight minutes without adb ever seeing it, twice.
    subprocess.Popen([str(emu), "-avd", AVD, "-no-snapshot-save", "-no-snapshot-load", "-no-boot-anim",
                      "-no-window", "-no-audio", "-port", "5556", "-memory", "4096",
                      # The Mac's own graphics chip (2026-12-28). Left to itself, Android 37
                      # draws on the processor (900% of it), and after twenty minutes to an
                      # hour and a half its display service hung and took every stage after
                      # it along, twice in one night. On the chip: 150%, and the walks that
                      # had hung for an hour ran in three minutes.
                      "-gpu", "host"],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
                     cwd=str(emu.parent))
    end = time.time() + 8 * MIN
    while time.time() < end:
        time.sleep(10)
        up = running_emulators()
        if not up:
            continue
        try:
            booted = subprocess.run([ADB, "-s", up[0], "shell", "getprop", "sys.boot_completed"],
                                    capture_output=True, text=True, timeout=10).stdout.strip() == "1"
        except subprocess.TimeoutExpired:
            booted = False
        if booted:
            time.sleep(20)
            if not online(up[0]):
                print(f"{AVD} booted without network")
                return 1
            print(f"{AVD} booted ({up[0]}) with network")
            return 0
    print(f"{AVD} did not boot in eight minutes; stopping it")
    stop_stray_emulators()
    return 1


def monkey():
    """Android's own monkey on the debug build: 3,000 events, fixed seed, no system keys."""
    sys.path.insert(0, str(ROOT / "scripts"))
    from emulator_lock import emulator
    apk = ROOT / "android" / "app" / "build" / "outputs" / "apk" / "debug" / "app-debug.apk"
    with emulator("release_check monkey"):
        inst = subprocess.run([ADB, "install", "-r", str(apk)], capture_output=True, text=True, timeout=5 * MIN)
        print(inst.stdout[-500:], inst.stderr[-500:])
        if inst.returncode != 0:
            return 1
        subprocess.run([ADB, "logcat", "-b", "crash", "-c"], capture_output=True, timeout=30)
        # Past the sign-in wall first (build 12): the monkey's own launcher intent then
        # brings this task to the front, so its 3,000 touches land on the app rather
        # than on one sign-in screen. The wall has its own walk.
        subprocess.run([ADB, "shell", "am", "start", "-n", "app.ancienttrees.map/app.ancienttrees.MainActivity",
                        "--esa", "args", "'-no-wall,-no-cover'"], capture_output=True, timeout=60)
        time.sleep(15)
        # No flips, trackball or navigation keys: a phone has none, and on the API 37
        # emulator a flip cannot be injected (/dev/input/event0 EACCES), which aborted
        # the first night run at event 536 with no crash of ours (2026-12-06).
        cmd = [ADB, "shell", "monkey", "-p", "app.ancienttrees.map", "-s", "20261206",
               "--throttle", "120", "--pct-syskeys", "0", "--pct-appswitch", "0",
               "--pct-flip", "0", "--pct-trackball", "0", "--pct-nav", "0", "--pct-majornav", "0",
               "--ignore-security-exceptions", "-v", "3000"]
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=18 * MIN)
        print(out.stdout[-4000:])
        print(out.stderr[-2000:])
        # The monkey's random touches reach the quick settings and can switch the network
        # off (2026-12-09: every stage after it stopped on "no network"). Back on.
        for c in (["cmd", "connectivity", "airplane-mode", "disable"], ["svc", "wifi", "enable"], ["svc", "data", "enable"]):
            subprocess.run([ADB, "shell", *c], capture_output=True, timeout=60)
        crash =subprocess.run([ADB, "logcat", "-d", "-b", "crash"], capture_output=True, text=True,
                               timeout=60).stdout
        ours = "Process: app.ancienttrees.map" in crash
        if ours:
            print("app crash during the monkey:\n" + crash[-4000:])
        dead = ours or "// CRASH" in out.stdout or "// NOT RESPONDING" in out.stdout or "Monkey aborted" in out.stdout
        return 1 if dead or out.returncode != 0 else 0


# ---- running ---------------------------------------------------------------

def run_stage(s, folder):
    log = folder / f"{s['name']}.log"
    started = time.time()
    if s["run"].get("env", {}).get("RELEASE_CHECK_SESSION"):
        s = dict(s, run=dict(s["run"], env=_test_session_env()))
    if s["run"].get("env", {}).get("RELEASE_CHECK_NO_SESSION"):
        log.write_text("no test-account session (scripts/test_session.py needs SUPABASE_SERVICE_KEY in "
                       "~/.ancienttrees-supabase.env); the walk would skip, which is not a pass\n")
        result = {"name": s["name"], "what": s["what"], "status": "fail", "required": s["required"],
                  "seconds": 0, "catches": s["catches"],
                  "finished": datetime.datetime.now().isoformat(timespec="seconds"), "tail": log.read_text()}
        (folder / f"{s['name']}.json").write_text(json.dumps(result, indent=1))
        print(f"FAIL     {s['name']}  (no test-account session)", flush=True)
        return result
    env = dict(os.environ, **s["run"].get("env", {}))
    if "CLAUDE_SCRATCHPAD" in s["run"].get("env", {}):
        pathlib.Path(env["CLAUDE_SCRATCHPAD"]).mkdir(parents=True, exist_ok=True)
    cwd = ROOT / s["run"].get("cwd", ".")
    status = "fail"
    if s["run"].get("location"):
        # THE PHONE HAS TO BE SOMEWHERE (2026-12-24): a simulator without a location
        # answers the map's arrow with nothing, and the walk called the arrow dead on
        # three screens in one day. With one, it moved the map every time.
        udid, at = s["run"]["location"]
        subprocess.run(["xcrun", "simctl", "boot", udid], capture_output=True)
        subprocess.run(["xcrun", "simctl", "bootstatus", udid], capture_output=True, timeout=180)
        subprocess.run(["xcrun", "simctl", "location", udid, "set", at], capture_output=True)
    if s["run"].get("refuse_location"):
        udid = s["run"]["refuse_location"]
        # privacy only answers on a booted simulator; booting a booted one says so and is fine.
        subprocess.run(["xcrun", "simctl", "boot", udid], capture_output=True)
        subprocess.run(["xcrun", "simctl", "bootstatus", udid], capture_output=True, timeout=180)
        subprocess.run(["xcrun", "simctl", "privacy", udid, "revoke", "location", "app.ancienttrees.AncientTrees"],
                       capture_output=True)
    try:
        with open(log, "w") as f:
            f.write("$ " + " ".join(s["run"]["cmd"]) + "\n\n")
            f.flush()
            # Its own process group, so a stage that runs out of time takes its children
            # with it (2026-12-07: an adb instrument outlived the walk that started it).
            p = subprocess.Popen(s["run"]["cmd"], cwd=cwd, env=dict(env, PYTHONUNBUFFERED="1"), stdout=f,
                                 stderr=subprocess.STDOUT, start_new_session=True)
            try:
                rc = p.wait(timeout=s["limit"])
            except subprocess.TimeoutExpired:
                os.killpg(p.pid, signal.SIGTERM)
                try:
                    p.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    os.killpg(p.pid, signal.SIGKILL)
                raise
        status = "pass" if rc == 0 else "fail"
    except subprocess.TimeoutExpired:
        status = "timeout"
    except FileNotFoundError as e:
        log.write_text(f"could not start: {e}\n")
        status = "fail"
    result = {"name": s["name"], "what": s["what"], "status": status, "required": s["required"],
              "seconds": round(time.time() - started), "catches": s["catches"],
              "finished": datetime.datetime.now().isoformat(timespec="seconds"),
              "tail": tail(log)}
    (folder / f"{s['name']}.json").write_text(json.dumps(result, indent=1))
    print(f"{status.upper():8} {s['name']}  ({result['seconds']} s)", flush=True)
    return result


def tail(log, lines=40):
    """The lines that say why: failures and the last lines of the log."""
    try:
        text = log.read_text(errors="replace").splitlines()
    except FileNotFoundError:
        return ""
    keys = ("error:", "failed", "Failed", "FAIL", "crash", "Crash", "XCTAssert", "Exception",
            "screen-depth", "AssertionError", "STOP", "** TEST", "** BUILD")
    picked = [l for l in text if any(k in l for k in keys)][-25:]
    return "\n".join(picked + ["..."] + text[-12:])[:6000]


def results(folder):
    out = {}
    for f in sorted(folder.glob("*.json")):
        if f.name in ("summary.json", "meta.json"):
            continue
        r = json.loads(f.read_text())
        out[r["name"]] = r
    return out


def commit():
    return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True,
                          text=True).stdout.strip()


def summarise(folder, platform):
    meta = json.loads((folder / "meta.json").read_text())
    rs = results(folder)
    order = [s["name"] for s in stages_for(meta["platform"])]
    missing = [n for n in order if n not in rs]
    bad = [r for r in rs.values() if r["required"] and r["status"] != "pass"]
    ready = not bad and not missing
    summary = {"platform": meta["platform"], "started": meta["started"], "commit": commit(),
               "ready": ready, "passed": sum(1 for r in rs.values() if r["status"] == "pass"),
               "stages": len(order), "not_run": missing, "failed": [r["name"] for r in bad],
               "finished": datetime.datetime.now().isoformat(timespec="seconds")}
    (folder / "summary.json").write_text(json.dumps(summary, indent=1))
    write_report(folder, summary, [rs.get(n) for n in order], order)
    record(summary, folder)
    return summary


def record(summary, folder):
    """One line per run in data/release-checks.json: the history of yes and no."""
    try:
        data = json.loads(HISTORY.read_text())
    except FileNotFoundError:
        data = {"_about": "Every release check (scripts/release_check.py): when, which platform, which commit, ready or not. Newest first.", "runs": []}
    row = {"run": folder.name, "platform": summary["platform"], "commit": summary["commit"],
           "ready": summary["ready"], "passed": summary["passed"], "stages": summary["stages"],
           "failed": summary["failed"], "not_run": summary["not_run"], "finished": summary["finished"]}
    data["runs"] = [row] + [r for r in data["runs"] if r["run"] != folder.name]
    HISTORY.write_text(json.dumps(data, indent=1) + "\n")


def write_report(folder, summary, rows, order):
    notes = (folder / "notes.md").read_text() if (folder / "notes.md").exists() else ""
    verdict = "Klaar om te releasen: ja" if summary["ready"] else "Klaar om te releasen: nee"
    colour = "#2f6b2f" if summary["ready"] else "#a33"
    trs = []
    for name, r in zip(order, rows):
        if r is None:
            trs.append(f"<tr><td>{name}</td><td>not run</td><td></td><td></td></tr>")
            continue
        mark = {"pass": "&#10003; passed", "fail": "&#10007; failed", "timeout": "&#9201; ran out of time"}[r["status"]]
        opt = "" if r["required"] else " <small>(advisory)</small>"
        detail = "" if r["status"] == "pass" else f"<details><summary>why</summary><pre>{html.escape(r['tail'])}</pre></details>"
        trs.append(f"<tr><td>{html.escape(r['what'])}{opt}<br><small>{name}</small></td><td>{mark}</td>"
                   f"<td>{r['seconds'] // 60} min</td><td>{detail}</td></tr>")
    ledger = subprocess.run([PY, "scripts/crash_ledger.py", "--table"], cwd=ROOT, capture_output=True,
                            text=True).stdout
    page = f"""<!doctype html><meta charset="utf-8"><title>Release check {summary['platform']}</title>
<style>body{{font:15px/1.45 -apple-system,system-ui,sans-serif;max-width:900px;margin:32px auto;padding:0 16px;color:#1d2a1d}}
h1{{color:{colour}}} table{{border-collapse:collapse;width:100%}} td{{border-top:1px solid #ddd;padding:8px 6px;vertical-align:top}}
pre{{white-space:pre-wrap;font-size:12px;background:#f6f6f2;padding:8px}} small{{color:#777}}</style>
<h1>{verdict}</h1>
<p>{html.escape(summary['platform'])}, commit {summary['commit']}, {summary['passed']} of {summary['stages']} stages passed.
Started {summary['started']}, finished {summary['finished']}.</p>
{"<h2>What the night did</h2><div>" + html.escape(notes).replace(chr(10), "<br>") + "</div>" if notes else ""}
<h2>Stages</h2><table>{''.join(trs)}</table>
<h2>Every crash a person had, and what catches it</h2><pre>{html.escape(ledger)}</pre>
"""
    (folder / "report.html").write_text(page)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--platform", choices=["ios", "android", "both"])
    ap.add_argument("--run", help="an existing run folder to add to")
    ap.add_argument("--stage", action="append", help="run only this stage (repeatable)")
    ap.add_argument("--failed", action="store_true", help="run every stage of the run that did not pass")
    ap.add_argument("--report", action="store_true", help="only write the page again")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--monkey", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--emulator", action="store_true", help=argparse.SUPPRESS)
    a = ap.parse_args()

    if a.monkey:
        return monkey()
    if a.emulator:
        return start_emulator()

    if a.run:
        folder = pathlib.Path(a.run)
        if not folder.is_absolute():
            folder = OUT / folder.name if (OUT / folder.name).exists() else ROOT / folder
        platform = json.loads((folder / "meta.json").read_text())["platform"]
    else:
        if not a.platform:
            ap.error("--platform or --run")
        platform = a.platform
        stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M") + "-" + platform
        folder = OUT / stamp
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "meta.json").write_text(json.dumps(
            {"platform": platform, "started": datetime.datetime.now().isoformat(timespec="seconds"),
             "commit": commit()}))

    all_stages = stages_for(platform)
    if a.list:
        for s in all_stages:
            print(f"{s['name']:20} {s['limit'] // 60:3} min  {s['what']}")
        return 0
    if a.report:
        s = summarise(folder, platform)
        print(folder / "report.html")
        return 0 if s["ready"] else 1

    chosen = all_stages
    if a.stage:
        chosen = [s for s in all_stages if s["name"] in a.stage]
    elif a.failed:
        done = results(folder)
        chosen = [s for s in all_stages if done.get(s["name"], {}).get("status") != "pass"]

    print(f"release check {platform} -> {folder}", flush=True)
    # ONE HEAVY JOB AT A TIME (2026-12-11): nacht-qa started an emulator and a
    # Gradle build beside this check at 03:00 and the iOS test runner fell over.
    # The lock is held until 07:00 when started in the evening, so the fixing
    # between stages is covered too; freed once every stage passed.
    heavy_lock.wait("release-check")
    for s in chosen:
        run_stage(s, folder)
    summary = summarise(folder, platform)
    if summary["ready"]:
        heavy_lock.free("release-check")
    print(("READY" if summary["ready"] else "NOT READY") + f": {summary['passed']} of {summary['stages']} passed; "
          f"failed {summary['failed'] or 'none'}; not run {summary['not_run'] or 'none'}")
    print(folder / "report.html")
    return 0 if summary["ready"] else 1


if __name__ == "__main__":
    sys.exit(main())
