#!/usr/bin/env python3
"""android_walk.py - the Android walks (androidTest/) on the emulator.

FlowWalk.kt walks the iPhone's flows (ios FlowWalk.swift) with the same
identifiers, ButtonWalk.kt taps every button on the iPhone's screens (ios
ButtonWalk.swift), and SignedInRoundTrip.kt saves on the real test account.
Takes the emulator lock (emulator_lock.py) so no other session stops the app
mid-walk, prints one line per test, and pulls the frames each step left into
out/android-walk/ so the judging is reading a strip of pictures.

    python3 scripts/android_walk.py                     # every walk
    python3 scripts/android_walk.py --only FlowWalk     # one class
    python3 scripts/android_walk.py --only FlowWalk#settings
    python3 scripts/android_walk.py --no-build
Exit 1 when a test fails.

ButtonWalk runs ONE SCREEN AT A TIME, each with its own limit (2026-11-27: one
Gradle call for all 29 tests sat at 0 of 29 for two and a half hours on one
stuck launch). A screen whose launch Android never finished on the API 37
emulator ("keyDispatchingTimedOut" while the app's main thread idled) is run
once more and said as such; a second time it counts as a failure.

NO ADB CALL WAITS FOREVER (2026-11-29: the build 9 chain sat 1 h 16 min on one
`adb shell am force-stop` after the emulator itself stopped answering, and Hidde
had asked for a chain that finishes without him). Every adb call has a limit
(ADB_LIMIT); a screen that runs out of time checks the emulator, and one that no
longer answers is restarted the way it was started (revive()) and the screen is
walked once more.

The debug build is installed over whatever is on the phone; a build signed with
another key (a release build) is uninstalled first, as android_parity.py does.
CI runs this same script (android.yml, since 2026-12-26: gradle's one long call went
red on a different test each day because Android never opened or closed a screen).

ANDROID HANGING IS NOT THE APP FAILING (2026-12-26): when a test timed out inside
ActivityScenario's own launch or close (hung_in_android), the tests that failed are
run once more in a fresh process and a note says so. What fails twice is red, so a
fault in the app is never hidden.

    python3 scripts/android_walk.py --no-button          # CI's walk: all but ButtonWalk
    python3 scripts/android_walk.py --only ButtonWalk#everyButtonAnswersSignedIn
    --no-location   leaves location unasked, so the map's arrow asks and is walked
"""
import argparse
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from emulator_lock import emulator  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SDK = pathlib.Path(os.environ.get("ANDROID_HOME") or pathlib.Path.home() / "Library" / "Android" / "sdk")
ADB = str(SDK / "platform-tools" / "adb")
JBR = "/Applications/Android Studio.app/Contents/jbr/Contents/Home"
PACKAGE = "app.ancienttrees.map"
RUNNER = PACKAGE + ".test/androidx.test.runner.AndroidJUnitRunner"
APKS = ROOT / "android/app/build/outputs/apk"
OUT = ROOT / "out" / "android-walk"


def test_session():
    """The test account's session (scripts/test_session.py), or "" without the service key."""
    if os.environ.get("AT_SESSION"):  # CI made and masked it already
        return os.environ["AT_SESSION"]
    env = dict(os.environ)
    # On the Mac the service key lives in ~/.ancienttrees-supabase.env (never in the repo).
    keys = pathlib.Path.home() / ".ancienttrees-supabase.env"
    if "SUPABASE_SERVICE_KEY" not in env and keys.exists():
        for line in keys.read_text().splitlines():
            k, _, v = line.strip().removeprefix("export ").partition("=")
            if k and v:
                env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "test_session.py")], capture_output=True, text=True, env=env)
    line = r.stdout.strip().splitlines()[-1] if r.returncode == 0 and r.stdout.strip() else ""
    return line if line.count("|") == 3 else ""


ADB_LIMIT = 180         # seconds for any adb call that is not a walk itself
BOOT_LIMIT = 420        # seconds a restarted emulator may take to boot


def adb(*a, timeout=ADB_LIMIT, **kw):
    return subprocess.run([ADB, *a], capture_output=True, text=True, timeout=timeout, **kw)


def alive():
    """ANDROID ITSELF answers, not only its shell (2026-12-27): on the map-pin screen the
    system behind the shell died, `echo` still said ok, so nobody restarted the emulator
    and twenty-one screens in a row failed on a phone that was gone. The current user
    comes from the activity manager, the same service that starts a walk.
    And ITS SCREEN DRAWS (the night after): the display service hung, YouTube and the home
    screen with it, while everything else answered. A screenshot takes half a second then,
    or never comes."""
    try:
        return (adb("shell", "am", "get-current-user", timeout=30).stdout.strip().isdigit()
                and adb("shell", "screencap", "-p", "/dev/null", timeout=45).returncode == 0)
    except subprocess.TimeoutExpired:
        return False


def clear_stale_locks(cmd):
    """A killed emulator leaves its AVD's lock files, and the next start then stops with
    "A snapshot operation ... is pending" (2026-11-29). Remove them once it is dead."""
    m = re.search(r"-avd (\S+)", cmd)
    if not m:
        return
    ini = pathlib.Path.home() / ".android" / "avd" / (m.group(1) + ".ini")
    folder = None
    if ini.exists():
        for line in ini.read_text().splitlines():
            if line.startswith("path="):
                folder = pathlib.Path(line[5:].strip())
    for f in (folder.glob("*.lock*") if folder and folder.exists() else []):
        f.unlink(missing_ok=True)


def revive():
    """Restart a hung emulator with the command it was started with; True once it has booted."""
    serial = os.environ.get("ANDROID_SERIAL", "")
    if not serial.startswith("emulator-"):
        return False
    port = serial.split("-", 1)[1]
    ps = subprocess.run(["ps", "-axo", "pid=,command="], capture_output=True, text=True).stdout
    for line in ps.splitlines():
        pid, _, cmd = line.strip().partition(" ")
        if "qemu-system" in cmd and re.search(r"-port %s\b" % re.escape(port), cmd):
            print(f"note: restarting the emulator on {serial}", flush=True)
            os.kill(int(pid), 9)
            time.sleep(5)
            clear_stale_locks(cmd)
            # Through the `emulator` wrapper with the same arguments: the qemu
            # binary on its own does not start (2026-11-29).
            argv = [str(SDK / "emulator" / "emulator")] + cmd.split()[1:]
            subprocess.Popen(argv, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True, cwd=str(SDK / "emulator"))
            end = time.time() + BOOT_LIMIT
            while time.time() < end:
                time.sleep(10)
                try:
                    if adb("shell", "getprop", "sys.boot_completed", timeout=10).stdout.strip() == "1":
                        time.sleep(20)
                        return True
                except subprocess.TimeoutExpired:
                    pass
            return False
    return False


def install(apk):
    r = adb("install", "-r", "-t", str(apk))
    if "Success" in r.stdout:
        return
    if "INCOMPATIBLE" in r.stdout + r.stderr or "signatures do not match" in r.stdout + r.stderr:
        print("another build's signature on the phone; uninstalling it for the debug build")
        adb("uninstall", PACKAGE)
        r = adb("install", "-r", "-t", str(apk))
    if "VERSION_DOWNGRADE" in r.stdout + r.stderr:
        # A newer version from another branch is on the phone (2026-12-29: 21 there, 19 here).
        print("a newer version was on the phone; the build under test goes over it")
        r = adb("install", "-r", "-t", "-d", str(apk))
    if "Success" not in r.stdout:
        sys.exit(f"adb install {apk.name} failed:\n{r.stdout[-800:]}{r.stderr[-800:]}")


def own_language():
    """The walks look for English words, and a language chosen for this app outlives an install
    (2026-12-29: French, left by a look at the French texts, failed three walks)."""
    adb("shell", "cmd", "locale", "set-app-locales", PACKAGE, "--user", "0", "--locales", "''")


PER_SCREEN = 1200       # seconds: a ButtonWalk screen takes 1 to 12 minutes
OTHERS = 2400           # seconds: every other walk together takes about 15


def button_screens():
    """The screens ButtonWalk.kt walks, read from its own list."""
    src = (ROOT / "android/app/src/androidTest/java/app/ancienttrees/ButtonWalk.kt").read_text()
    return re.findall(r'^\s*"([a-z-]+)" to listOf\(', src, re.M)


class Out:
    def __init__(self, stdout):
        self.stdout = stdout


REVIVED = "the emulator stopped answering and was restarted"
STUCK_DIR = ROOT / "out" / "android-walk-stuck"


def keep_evidence():
    """What the phone showed and logged when a walk ran out of its time (release check,
    2026-12-28): one screen of thirty-two sat twenty minutes, was stopped, and by the
    time anybody looked the phone's log had rolled past it. Never fails a walk itself."""
    try:
        STUCK_DIR.mkdir(parents=True, exist_ok=True)
        name = time.strftime("%Y-%m-%d-%H%M%S")
        # adbd writes the command it was given, the test account's session with it.
        log = [x for x in adb("logcat", "-d", "-t", "8000", timeout=60).stdout.splitlines() if "AT_SESSION" not in x]
        (STUCK_DIR / f"{name}.log").write_text("\n".join(log))
        adb("shell", "screencap", "-p", "/data/local/tmp/stuck.png", timeout=45)
        adb("pull", "/data/local/tmp/stuck.png", str(STUCK_DIR / f"{name}.png"), timeout=45)
        print(f"note: out of time; the screen and the log at that moment: {STUCK_DIR / name}.*", flush=True)
    except (OSError, subprocess.TimeoutExpired) as e:
        print(f"note: out of time, and nothing could be kept of it: {type(e).__name__}", flush=True)


NO_VERDICT = "WALK_WITHOUT_VERDICT: "


def ended_early(got):
    """Why the walk has no verdict of its own, in words; "" when it ended by itself.
    Our own time limit is never called a crash of the app."""
    out_of_time = re.search(r"shortMsg=(no answer in \d+ s)", got)
    if out_of_time:
        return f"{out_of_time.group(1)}: the walk ran out of its time and was stopped (no crash)"
    if "Process crashed" in got or "INSTRUMENTATION_RESULT: shortMsg" in got:
        return "the app process ended mid-walk (crash, or something stopped it)"
    # SILENCE IS NOT A PASS (2026-12-31, build 22): Android itself went down at the 36th of
    # 44 rounds, the last eight said nothing, and the check called the stage passed.
    silent = re.findall(r"^" + NO_VERDICT + r"(.*)$", got, re.M)
    if silent:
        return "no verdict, so not passed: " + ", ".join(silent)
    if "INSTRUMENTATION_ABORTED" in got:
        return "Android itself went down mid-walk"
    return ""


def never_focused(got):
    """The same API 37 emulator fault ButtonWalk.kt describes, reported as an ANR kill
    instead of keyDispatchingTimedOut (2026-11-29, Discover three times): the app ended
    and the system log says the window waited 60 s for focus. Its main thread was idle
    in nativePollOnce, so it is the emulator's, and the screen is walked once more."""
    if "Process crashed" not in got and "INSTRUMENTATION_RESULT: shortMsg" not in got:
        return False
    try:
        log = adb("logcat", "-d", "-t", "400", timeout=60).stdout
    except subprocess.TimeoutExpired:
        return False
    hit = "for FocusEvent(hasFocus=true)" in log and "ANR in Window" in log
    if hit:
        try:
            adb("logcat", "-c", timeout=30)
        except subprocess.TimeoutExpired:
            pass
    return hit


def test_clock_race(got):
    """The Compose test rule's own clock, not the app (release check, 2026-12-06 22:56,
    ButtonWalk map-full signed out): TestMonotonicFrameClock resumed a recomposition on a
    DefaultDispatcher worker, Compose logged "Detected multithreaded access to
    SnapshotStateObserver", and the main thread's next draw threw "performMeasureAndLayout
    called during measure layout". On a phone the Recomposer runs on the main thread's
    AndroidUiDispatcher and that clock does not exist, so the screen is walked once more."""
    # The same race can also arrive as the test's own assertion instead of a crash
    # (release check 2026-12-08, ButtonWalk feed signed out: "calling recordModificationsOf
    # and applyChanges concurrently is not supported"; walked again, both ok). Walked once
    # more; a second time it still fails, so a real fault in the app is never hidden.
    if "recordModificationsOf and applyChanges concurrently" in got:
        return True
    if "Process crashed" not in got and "INSTRUMENTATION_RESULT: shortMsg" not in got:
        return False
    try:
        log = adb("logcat", "-d", "-t", "3000", timeout=60).stdout
    except subprocess.TimeoutExpired:
        return False
    hit = "Detected multithreaded access to SnapshotStateObserver" in log and "TestMonotonicFrameClock" in log
    if hit:
        try:
            adb("logcat", "-c", timeout=30)
        except subprocess.TimeoutExpired:
            pass
    return hit


STUCK = "STUCK IN ANDROID"


def hung_in_android(got):
    """A test that timed out inside Android's own opening or closing of the screen: the
    stack stands in ActivityScenario, waiting for an activity that was never created or
    never went. SignedInRoundTrip on CI, 2026-12-25."""
    for m in re.finditer(r"INSTRUMENTATION_STATUS: stack=(.*?)(?=INSTRUMENTATION_STATUS)", got, re.S):
        s = m.group(1)
        if "TestTimedOutException" in s and re.search(r"ActivityScenario\.(launchInternal|moveToState|close)", s):
            return True
    return False


def button_stuck(got):
    """ButtonWalk's watchdog ended the process because Android hung; the line it left, or ""."""
    if "Process crashed" not in got and "INSTRUMENTATION_RESULT: shortMsg" not in got:
        return ""
    try:
        log = adb("logcat", "-d", "-s", "ButtonWalkStall:*", timeout=60).stdout
        adb("logcat", "-c", timeout=30)
    except subprocess.TimeoutExpired:
        return ""
    return next((x.split(STUCK, 1)[1].strip() for x in reversed(log.splitlines()) if STUCK in x), "")


def results(got):
    """(class#test, code) per finished test, in order."""
    out, cls, test = [], None, None
    for line in got.splitlines():
        m = re.match(r"INSTRUMENTATION_STATUS: (test|class)=(.*)", line)
        if m:
            cls, test = (m.group(2), test) if m.group(1) == "class" else (cls, m.group(2))
        m = re.match(r"INSTRUMENTATION_STATUS_CODE: (-?\d+)", line)
        if m and test and m.group(1) in ("0", "-1", "-2", "-3", "-4"):
            out.append((f"{cls}#{test}", m.group(1)))
            test = None
    return out


def without(got, names):
    """The output with those tests' own blocks taken out, for a second run to speak for them."""
    keep, block = [], []
    for line in got.splitlines(True):
        block.append(line)
        if line.startswith("INSTRUMENTATION_STATUS_CODE:"):
            text = "".join(block)
            c = re.search(r"STATUS: class=(.*)", text)
            t = re.search(r"STATUS: test=(.*)", text)
            if not (c and t and f"{c.group(1).strip()}#{t.group(1).strip()}" in names):
                keep.append(text)
            block = []
    return "".join(keep + block)


def walked(head, which, timeout):
    """One instrumentation of [which]; the failed tests once more when Android hung."""
    got = instrument(head + which + [RUNNER], timeout)
    failed = [n for n, code in results(got) if code in ("-1", "-2")]
    if REVIVED in got:
        # What ran on the phone that died says nothing; all of it, once, on the new one.
        print("note: the emulator was restarted; these walks once more", flush=True)
        return instrument(head + which + [RUNNER], timeout)
    if failed and hung_in_android(got):
        if not alive():
            revive()
        print("note: Android never opened or closed a screen (stack in ActivityScenario); once more, "
              "in a fresh process: " + ", ".join(n.split(".")[-1] for n in failed), flush=True)
        got = without(got, set(failed)) + instrument(head + ["-e", "class", ",".join(failed), RUNNER], timeout)
    return got


def system_gone(got):
    """Android is down: `am instrument` found no activity manager to start the walk with, or
    the system fell over under the walk and every one after it answers with nothing."""
    if "INSTRUMENTATION_ABORTED: System has crashed" in got or "commandError=true message=null" in got:
        return True
    return "startInstrumentation" in got and "null object reference" in got


def instrument(cmd, timeout):
    try:
        got = adb(*cmd, timeout=timeout).stdout
        if not system_gone(got):
            return got
        # Back by itself, or restarted here: either way the caller walks this one again.
        if alive() or revive():
            return got + f"\nINSTRUMENTATION_RESULT: shortMsg={REVIVED}\n"
        sys.exit(f"Android went down in the emulator and did not come back within {BOOT_LIMIT} s")
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        if alive():
            keep_evidence()
            try:
                adb("shell", "am", "force-stop", PACKAGE, timeout=30)
            except subprocess.TimeoutExpired:
                pass
            return out + f"\nINSTRUMENTATION_RESULT: shortMsg=no answer in {timeout} s\n"
        if revive():
            return out + f"\nINSTRUMENTATION_RESULT: shortMsg={REVIVED}\n"
        sys.exit(f"the emulator stopped answering and did not come back within {BOOT_LIMIT} s")


def head_of(session):
    head = ["shell", "am", "instrument", "-w", "-r"]
    # Quoted for the device shell: the session carries "|" between its parts.
    return head + (["-e", "AT_SESSION", "'" + session + "'"] if session else [])


def run_all(session, a):
    """Every asked walk; ButtonWalk screen by screen, each with its own limit."""
    buttons = [o for o in a.only if o.split("#")[0] == "ButtonWalk"]
    whole_button = (not a.only or buttons) and not a.no_button
    # --screens with ButtonWalk alone walks those screens the same way, each with its
    # own limit and the emulator's retry (2026-11-29).
    only_screens = [x for x in (a.screens or "").split(",") if x]
    if not whole_button or (only_screens and [o for o in a.only if o not in buttons]):
        which = ["-e", "class", ",".join("app.ancienttrees." + o for o in a.only)] if a.only else ["-e", "notClass", "app.ancienttrees.ButtonWalk"]
        if a.screens:
            which += ["-e", "screens", a.screens]
        return Out(walked(head_of(session), which, a.limit or 3600))
    head = head_of(session)
    out = ""
    others = [o for o in a.only if o not in buttons]
    if not a.only and not only_screens:
        out += walked(head, ["-e", "notClass", "app.ancienttrees.ButtonWalk"], a.limit or OTHERS)
    elif others:
        out += walked(head, ["-e", "class", ",".join("app.ancienttrees." + o for o in others)], a.limit or OTHERS)
    for screen in (only_screens or button_screens()):
        asked = {o.split("#")[1] for o in buttons if "#" in o}
        for t in ("everyButtonAnswersSignedOut", "everyButtonAnswersSignedIn"):
            if asked and t not in asked:
                continue
            one = head + ["-e", "screens", screen, "-e", "class", "app.ancienttrees.ButtonWalk#" + t, RUNNER]
            got = instrument(one, PER_SCREEN)
            focus = never_focused(got)
            clock = not focus and test_clock_race(got)
            stuck = "" if focus or clock else button_stuck(got)
            if "keyDispatchingTimedOut" in got or REVIVED in got or focus or clock or stuck:
                why = ("the emulator was restarted" if REVIVED in got else
                       "Android never gave the window focus (emulator, app idle)" if focus else
                       "the test rule's clock recomposed off the main thread (test, not app)" if clock else
                       "Android or the emulator's graphics driver hung at a screen, " + stuck if stuck else
                       "Android never finished the launch (emulator)")
                print(f"note: ButtonWalk {screen} {t}: {why}; once more")
                if REVIVED not in got and not alive():
                    revive()
                got = instrument(one, PER_SCREEN)
            # Said as each screen ends, so a walk stopped by an outer limit still tells
            # what it had walked (release check of 2026-12-06: three hours, no word).
            print(f"screen {screen} {t}: {'ok' if 'OK (1 test)' in got else 'FAIL'}", flush=True)
            out += got
            if not results(got):
                out += f"\n{NO_VERDICT}{screen} {t}\n"
    return Out(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", default=[], help="Class or Class#method, e.g. FlowWalk#settings")
    ap.add_argument("--no-build", action="store_true")
    ap.add_argument("--screens", help="ButtonWalk only: these screens, e.g. map,tree")
    ap.add_argument("--no-button", action="store_true", help="every walk but ButtonWalk")
    ap.add_argument("--no-location", action="store_true", help="do not grant location (a phone nobody answered)")
    ap.add_argument("--limit", type=int, help="seconds for the walks that are not ButtonWalk")
    a = ap.parse_args()
    env = dict(os.environ, ANDROID_HOME=str(SDK))
    if os.path.isdir(JBR):
        env["JAVA_HOME"] = JBR
    if not a.no_build:
        r = subprocess.run(["./gradlew", "-q", "assembleDebug", "assembleDebugAndroidTest"], cwd=ROOT / "android",
                           env=env, capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit("build failed:\n" + r.stdout[-2000:] + r.stderr[-2000:])
    # SIGNED IN FOR REAL (SignedInRoundTrip.kt): the test account, never a fake.
    session = test_session()
    print("signed-in round trip: " + ("on the test account" if session else "skipped, no service key"))
    with emulator("android_walk", restart=revive):
        # A phone the walk before this one left hanging fails this one too.
        if not alive() and not revive():
            sys.exit("the emulator does not draw its screen and did not come back; no walk was run")
        install(APKS / "debug" / "app-debug.apk")
        install(APKS / "androidTest" / "debug" / "app-debug-androidTest.apk")
        own_language()
        for perm in () if a.no_location else ("ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION"):
            adb("shell", "pm", "grant", PACKAGE, "android.permission." + perm)
        adb("shell", "rm", "-rf", "/data/local/tmp/walk")
        r = run_all(session, a)
        # The frames each step left (FlowWalk.shoot), out of the app's own files.
        if OUT.exists():
            shutil.rmtree(OUT)
        OUT.mkdir(parents=True)
        adb("pull", "/data/local/tmp/walk/.", str(OUT))
        # The whole report, every stack, beside the frames; never the test account's keys.
        text = r.stdout
        for part in filter(None, session.split("|")):
            text = text.replace(part, "***")
        (OUT / "instrument.txt").write_text(text)
    failed = 0
    for name, code in results(r.stdout):
        word = {"0": "ok  ", "-3": "skip", "-4": "skip"}.get(code, "FAIL")
        failed += word == "FAIL"
        print(f"{word} {name.split('.')[-1]}")
    if not results(r.stdout):
        print("no test ran at all")
        failed += 1
    for m in re.finditer(r"INSTRUMENTATION_STATUS: stack=(.*?)(?=INSTRUMENTATION_STATUS)", r.stdout, re.S):
        print("   " + m.group(1).strip().splitlines()[0][:300])
    if ended_early(r.stdout):
        print(ended_early(r.stdout))
        failed += 1
    print(f"frames: {OUT} ({len(list(OUT.glob('*.png')))})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
