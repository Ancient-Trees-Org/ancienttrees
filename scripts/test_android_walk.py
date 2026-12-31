#!/usr/bin/env python3
"""The Android walks tell "Android hung" from "the app failed" (2026-12-26).

CI was red on 2026-12-25 because Android never created a screen a test had asked for
(SignedInRoundTrip) and never finished closing one (ButtonWalk). Those are run once more
in a fresh process; anything else that fails is red at once.

Run: python3 scripts/test_android_walk.py
"""
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import android_walk as w  # noqa: E402

WALKS = w.ROOT / "android/app/src/androidTest/java/app/ancienttrees"


def block(cls, test, code, stack=""):
    s = f"INSTRUMENTATION_STATUS: class=app.ancienttrees.{cls}\n"
    if stack:
        s += f"INSTRUMENTATION_STATUS: stack={stack}\n"
    return s + f"INSTRUMENTATION_STATUS: test={test}\nINSTRUMENTATION_STATUS_CODE: {code}\n"


HUNG = ("org.junit.runners.model.TestTimedOutException: test timed out after 4 minutes\n"
        "\tat android.app.Instrumentation.startActivitySync(Instrumentation.java:631)\n"
        "\tat androidx.test.core.app.ActivityScenario.launchInternal(ActivityScenario.java:367)\n")
SLOW_APP = ("org.junit.runners.model.TestTimedOutException: test timed out after 4 minutes\n"
            "\tat androidx.compose.ui.test.ComposeUiTest.waitUntil(ComposeUiTest.kt:1)\n")
CASCADE = "java.lang.IllegalStateException: No compose hierarchies found in the app.\n"


def fake(answers):
    """instrument() answering from a list; returns the commands it was asked."""
    asked = []

    def run(cmd, timeout):
        asked.append(cmd)
        return answers[len(asked) - 1]
    w.instrument = run
    w.alive = lambda: True
    return asked


def test_a_hang_in_android_is_run_once_more():
    first = (block("FlowWalk", "a", 1) + block("FlowWalk", "a", 0) + block("SignedInRoundTrip", "save", -2, HUNG)
             + block("SignedInRoundTrip", "collect", -2, CASCADE))
    asked = fake([first, block("SignedInRoundTrip", "save", 0) + block("SignedInRoundTrip", "collect", 0)])
    got = w.walked(["am"], [], 1)
    assert len(asked) == 2
    assert "app.ancienttrees.SignedInRoundTrip#save,app.ancienttrees.SignedInRoundTrip#collect" in asked[1]
    assert [c for _, c in w.results(got)] == ["0", "0", "0"], w.results(got)


def test_what_fails_twice_stays_red():
    fake([block("X", "save", -2, HUNG), block("X", "save", -2, HUNG)])
    assert [c for _, c in w.results(w.walked(["am"], [], 1))] == ["-2"]


def test_a_failure_of_the_app_is_never_run_again():
    for stack in (SLOW_APP, CASCADE, "java.lang.AssertionError: Condition still not satisfied\n"):
        asked = fake([block("X", "save", -2, stack)])
        assert [c for _, c in w.results(w.walked(["am"], [], 1))] == ["-2"]
        assert len(asked) == 1, stack


GONE = ("onError: commandError=true message=Attempt to invoke interface method 'boolean "
        "android.app.IActivityManager.startInstrumentation(...)' on a null object reference\n")
INSTRUMENT, ALIVE = w.instrument, w.alive


class Said:
    returncode = 0

    def __init__(self, stdout):
        self.stdout = stdout


def test_a_phone_whose_android_died_is_restarted():
    """2026-12-27: the shell still answered echo while Android was gone, and 21 screens failed."""
    w.alive = ALIVE
    was = w.adb, w.revive
    revived = []
    try:
        w.adb = lambda *a, **kw: Said("ok\n" if "echo" in a else GONE if "instrument" in a else "")
        w.revive = lambda: revived.append(1) or True
        assert not w.alive()
        got = INSTRUMENT(["shell", "am", "instrument"], 1)
        assert revived and w.REVIVED in got, got
        w.adb = lambda *a, **kw: Said("0\n" if "get-current-user" in a else "OK (1 test)\n")
        assert w.alive()
        revived.clear()
        assert w.REVIVED not in INSTRUMENT(["shell", "am", "instrument"], 1) and not revived
    finally:
        w.adb, w.revive = was


def test_a_phone_that_no_longer_draws_is_not_alive():
    """The display service hung: the activity manager answered, a screenshot never came."""
    def adb(*a, **kw):
        if "screencap" in a:
            raise w.subprocess.TimeoutExpired("adb", 45)
        return Said("0\n")
    was, w.adb, w.alive = w.adb, adb, ALIVE
    try:
        assert not w.alive()
    finally:
        w.adb = was


def test_walks_on_a_phone_that_died_run_once_more_and_no_more():
    asked = fake([w.REVIVED, block("X", "a", 0)])
    assert [c for _, c in w.results(w.walked(["am"], [], 1))] == ["0"] and len(asked) == 2
    asked = fake([w.REVIVED, block("X", "a", -2)])
    assert [c for _, c in w.results(w.walked(["am"], [], 1))] == ["-2"] and len(asked) == 2


def test_our_own_time_limit_is_said_and_never_called_a_crash():
    """Release check of 2026-12-28: a stopped walk read as a crash of the app."""
    said = w.ended_early("\nINSTRUMENTATION_RESULT: shortMsg=no answer in 1200 s\n")
    assert "1200 s" in said and "no crash" in said, said
    assert "crash, or" in w.ended_early("INSTRUMENTATION_RESULT: shortMsg=Process crashed.\n")
    assert w.ended_early("OK (1 test)") == ""


def test_a_round_that_said_nothing_is_never_a_pass():
    """Release check of build 22, 2026-12-31: Android went down, eight rounds stayed silent, READY."""
    assert w.system_gone("INSTRUMENTATION_ABORTED: System has crashed.\n")
    assert w.system_gone("onError: commandError=true message=null\n")
    assert not w.system_gone("OK (1 test)")
    said = w.ended_early(block("X", "a", 0) + f"\n{w.NO_VERDICT}people everyButtonAnswersSignedOut\n")
    assert "people everyButtonAnswersSignedOut" in said, said
    assert w.ended_early("INSTRUMENTATION_ABORTED: System has crashed.\n")


def test_a_walk_out_of_time_leaves_its_screen_and_log():
    assert isinstance(w.STUCK_DIR, pathlib.Path)  # once shadowed by the STUCK marker below it
    asked = []

    def adb(*a, timeout=0, **kw):
        asked.append(a)
        if "instrument" in a:
            raise w.subprocess.TimeoutExpired("adb", timeout)
        return w.subprocess.CompletedProcess(a, 0, "adbd: -e AT_SESSION secret\nthe log", "")
    was = w.adb, w.alive, w.STUCK_DIR
    with tempfile.TemporaryDirectory() as d:
        w.adb, w.alive, w.STUCK_DIR = adb, (lambda: True), pathlib.Path(d)
        try:
            got = INSTRUMENT(["shell", "am", "instrument"], 5)
            kept = [f.read_text() for f in pathlib.Path(d).glob("*.log")]
        finally:
            w.adb, w.alive, w.STUCK_DIR = was
    assert kept == ["the log"], kept
    assert "no answer in 5 s" in got
    # Kept before the app is stopped, or there is nothing left to see.
    order = [" ".join(a) for a in asked]
    assert [i for i, a in enumerate(order) if "logcat" in a][0] < [i for i, a in enumerate(order) if "force-stop" in a][0]


def test_every_walk_opens_the_app_the_same_way():
    """walkRule() and openApp() (Launches.kt), never the rule or the launch by hand."""
    for f in sorted(WALKS.glob("*.kt")):
        if f.name == "Launches.kt":
            continue
        text = f.read_text()
        assert "createEmptyComposeRule(" not in text, f"{f.name}: use walkRule()"
        assert "ActivityScenario.launch" not in text, f"{f.name}: use openApp()"


def test_the_old_map_is_gone_before_the_next_and_a_dead_driver_ends_the_walk():
    """2026-12-28: maps piling up hung the emulator's graphics driver, twenty minutes a time."""
    launches = (WALKS / "Launches.kt").read_text()
    closed = launches.split("fun waitUntilClosed()")[1].split("\nfun openApp")[0]
    assert "freeOldMaps()" in closed.split("private fun freeOldMaps")[0]
    assert "stuckInMapDriver()" in (WALKS / "ButtonWalk.kt").read_text()
    assert "beat == asked" in (WALKS / "ButtonWalk.kt").read_text(), "a stall no interrupt frees ends the process"


def test_a_stand_in_app_never_stays_in_front_of_the_next_walk():
    """CI 2026-12-28: OneWindowWalk's mail app stayed open in the test package's own window
    group, where ActivityScenario opens its helpers, and SendWaitsWalk never came back in front."""
    manifest = (WALKS.parents[2] / "AndroidManifest.xml").read_text()
    import re
    for a in re.findall(r"<activity .*?/>", manifest, re.S):
        assert 'android:taskAffinity=""' in a, a
    assert "finish();" in (WALKS / "MailAppStandIn.java").read_text().split("onStop()")[-1]


def test_a_newer_version_on_the_phone_does_not_stop_the_walk():
    """2026-12-29: version 21 of another branch refused the 19 under test."""
    import types
    calls, real = [], w.adb

    def adb(*args, **_):
        calls.append(args)
        ok = "-d" in args
        return types.SimpleNamespace(stdout="Success" if ok else "Performing Streamed Install",
                                     stderr="" if ok else "Failure [INSTALL_FAILED_VERSION_DOWNGRADE: ...]")
    try:
        w.adb = adb
        w.install(pathlib.Path("app-debug.apk"))
    finally:
        w.adb = real
    assert not [c for c in calls if c[0] == "uninstall"], "its data stays"


if __name__ == "__main__":
    failed = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"ok   {name}")
            except AssertionError as e:
                failed += 1
                print(f"FAIL {name} {e}")
    sys.exit(1 if failed else 0)
