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
CI runs the same tests through gradle's connectedDebugAndroidTest (android.yml).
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
SDK = pathlib.Path.home() / "Library" / "Android" / "sdk"
ADB = str(SDK / "platform-tools" / "adb")
JBR = "/Applications/Android Studio.app/Contents/jbr/Contents/Home"
PACKAGE = "app.ancienttrees.map"
RUNNER = PACKAGE + ".test/androidx.test.runner.AndroidJUnitRunner"
APKS = ROOT / "android/app/build/outputs/apk"
OUT = ROOT / "out" / "android-walk"


def test_session():
    """The test account's session (scripts/test_session.py), or "" without the service key."""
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
    """The emulator answers a shell command within 15 seconds."""
    try:
        return adb("shell", "echo", "ok", timeout=15).stdout.strip() == "ok"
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
            print(f"note: the emulator on {serial} stopped answering; restarting it")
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
    if "Success" not in r.stdout:
        sys.exit(f"adb install {apk.name} failed:\n{r.stdout[-800:]}{r.stderr[-800:]}")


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


def instrument(cmd, timeout):
    try:
        return adb(*cmd, timeout=timeout).stdout
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        if alive():
            try:
                adb("shell", "am", "force-stop", PACKAGE, timeout=30)
            except subprocess.TimeoutExpired:
                pass
            return out + f"\nINSTRUMENTATION_RESULT: shortMsg=no answer in {timeout} s\n"
        if revive():
            return out + f"\nINSTRUMENTATION_RESULT: shortMsg={REVIVED}\n"
        sys.exit(f"the emulator stopped answering and did not come back within {BOOT_LIMIT} s")


def run_all(cmd, session, a):
    """Every asked walk; ButtonWalk screen by screen, each with its own limit."""
    whole_button = not a.only or "ButtonWalk" in a.only
    # --screens with ButtonWalk alone walks those screens the same way, each with its
    # own limit and the emulator's retry (2026-11-29).
    only_screens = [x for x in (a.screens or "").split(",") if x]
    if not whole_button or (only_screens and [o for o in a.only if o != "ButtonWalk"]):
        return Out(instrument(cmd, 3600))
    head = ["shell", "am", "instrument", "-w", "-r"]
    if session:
        head += ["-e", "AT_SESSION", "'" + session + "'"]
    out = ""
    others = [o for o in a.only if o != "ButtonWalk"]
    if not a.only and not only_screens:
        out += instrument(head + ["-e", "notClass", "app.ancienttrees.ButtonWalk", RUNNER], OTHERS)
    elif others:
        out += instrument(head + ["-e", "class", ",".join("app.ancienttrees." + o for o in others), RUNNER], OTHERS)
    for screen in (only_screens or button_screens()):
        for t in ("everyButtonAnswersSignedOut", "everyButtonAnswersSignedIn"):
            one = head + ["-e", "screens", screen, "-e", "class", "app.ancienttrees.ButtonWalk#" + t, RUNNER]
            got = instrument(one, PER_SCREEN)
            focus = never_focused(got)
            clock = not focus and test_clock_race(got)
            if "keyDispatchingTimedOut" in got or REVIVED in got or focus or clock:
                why = ("the emulator was restarted" if REVIVED in got else
                       "Android never gave the window focus (emulator, app idle)" if focus else
                       "the test rule's clock recomposed off the main thread (test, not app)" if clock else
                       "Android never finished the launch (emulator)")
                print(f"note: ButtonWalk {screen} {t}: {why}; once more")
                got = instrument(one, PER_SCREEN)
            # Said as each screen ends, so a walk stopped by an outer limit still tells
            # what it had walked (release check of 2026-12-06: three hours, no word).
            print(f"screen {screen} {t}: {'ok' if 'OK (1 test)' in got else 'FAIL'}", flush=True)
            out += got
    return Out(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", default=[], help="Class or Class#method, e.g. FlowWalk#settings")
    ap.add_argument("--no-build", action="store_true")
    ap.add_argument("--screens", help="ButtonWalk only: these screens, e.g. map,tree")
    a = ap.parse_args()
    env = dict(os.environ, JAVA_HOME=JBR, ANDROID_HOME=str(SDK))
    if not a.no_build:
        r = subprocess.run(["./gradlew", "-q", "assembleDebug", "assembleDebugAndroidTest"], cwd=ROOT / "android",
                           env=env, capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit("build failed:\n" + r.stdout[-2000:] + r.stderr[-2000:])
    # SIGNED IN FOR REAL (SignedInRoundTrip.kt): the test account, never a fake.
    session = test_session()
    print("signed-in round trip: " + ("on the test account" if session else "skipped, no service key"))
    cmd = ["shell", "am", "instrument", "-w", "-r"]
    if session:
        # Quoted for the device shell: the session carries "|" between its parts.
        cmd += ["-e", "AT_SESSION", "'" + session + "'"]
    if a.screens:
        cmd += ["-e", "screens", a.screens]
    if a.only:
        cmd += ["-e", "class", ",".join("app.ancienttrees." + o for o in a.only)]
    cmd.append(RUNNER)
    with emulator("android_walk"):
        install(APKS / "debug" / "app-debug.apk")
        install(APKS / "androidTest" / "debug" / "app-debug-androidTest.apk")
        for perm in ("ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION"):
            adb("shell", "pm", "grant", PACKAGE, "android.permission." + perm)
        adb("shell", "rm", "-rf", "/data/local/tmp/walk")
        r = run_all(cmd, session, a)
        # The frames each step left (FlowWalk.shoot), out of the app's own files.
        if OUT.exists():
            shutil.rmtree(OUT)
        OUT.mkdir(parents=True)
        adb("pull", "/data/local/tmp/walk/.", str(OUT))
    failed = 0
    test = None
    for line in r.stdout.splitlines():
        m = re.match(r"INSTRUMENTATION_STATUS: (test|class|stack)=(.*)", line)
        if m and m.group(1) == "test":
            test = m.group(2)
        m = re.match(r"INSTRUMENTATION_STATUS_CODE: (-?\d+)", line)
        if m and test and m.group(1) in ("0", "-1", "-2", "-3", "-4"):
            code = m.group(1)
            word = {"0": "ok  ", "-3": "skip", "-4": "skip"}.get(code, "FAIL")
            failed += word == "FAIL"
            print(f"{word} {test}")
            test = None
    for m in re.finditer(r"INSTRUMENTATION_STATUS: stack=(.*?)(?=INSTRUMENTATION_STATUS)", r.stdout, re.S):
        print("   " + m.group(1).strip().splitlines()[0][:300])
    if "Process crashed" in r.stdout or "INSTRUMENTATION_RESULT: shortMsg" in r.stdout:
        print("the app process ended mid-walk (crash, or something stopped it)")
        failed += 1
    print(f"frames: {OUT} ({len(list(OUT.glob('*.png')))})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
