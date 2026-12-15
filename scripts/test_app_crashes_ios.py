#!/usr/bin/env python3
"""The iPhone's own exit reports reach health.py (2026-11-24): ExitWatch.swift
sends app_exit_abnormal with no reason, and every such row was dropped, so
the iPhone's own route could never ring. And a report rings until it is
answered, not for 48 hours.

    python3 scripts/test_app_crashes_ios.py
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import app_crashes  # noqa: E402

NOW = datetime.datetime.now(datetime.timezone.utc)


def row(inst, days_ago, os_name="iOS 18.7", reason=None, last="tree_opened", build="42"):
    t = (NOW - datetime.timedelta(days=days_ago)).isoformat()
    # The columns load() selects, in order.
    return [t, inst, "app_exit_abnormal", reason, None, None, None, os_name, "43",
            "1.0.5", "[]", build, last]


def run():
    orig_q, orig_fixes = app_crashes._q, app_crashes.load_fixes
    app_crashes.load_fixes = lambda: []
    try:
        def rows_of(raw):
            app_crashes._q = lambda sql: raw
            return app_crashes.load(days=14, all_installs=True)

        one = rows_of([row("aaaaaaaa1", 1)])
        assert len(one) == 1, "the iPhone's exit report was dropped"
        r = one[0]
        assert r["reason"] == app_crashes.IOS_EXIT and r["build"] == "42", r
        assert r["signature"] == "exit on screen after tree_opened", r["signature"]
        assert app_crashes.health_line(one) is None, "one iPhone exit alone rang"

        two = rows_of([row("aaaaaaaa1", 1), row("bbbbbbbb2", 2)])
        line = app_crashes.health_line(two)
        assert line and "exit on screen after tree_opened" in line, line

        # An Android crash a week old still rings: until answered, not 48 hours.
        old = rows_of([row("cccccccc3", 7, os_name="Android 16", reason="crash", build="5")])
        assert app_crashes.health_line(old), "a week-old unanswered Android crash went quiet"

        # The query names the SDK's own build and system fields, so a
        # $exception from Kit/CrashReporter.swift carries its build (2026-11-30).
        seen = {}
        app_crashes._q = lambda sql: seen.setdefault("sql", sql) and []
        app_crashes.load(days=1, all_installs=True)
        for field in ("properties.$app_build", "properties.$os", "properties.$app_version"):
            assert field in seen["sql"], "load() no longer reads " + field

        # PostHog answers 100 rows when no LIMIT is named, and Android's
        # background kills filled them all: "No crashes" over nine real ones
        # (2026-12-15). The LIMIT is named, the kills are cut in the query,
        # and a full answer is an error rather than a clean one.
        assert "LIMIT %d" % app_crashes.ROW_LIMIT in seen["sql"], "load() names no LIMIT"
        assert "properties.on_screen) = 'yes'" in seen["sql"], "memory kills are fetched again"
        app_crashes._q = lambda sql: [row("eeeeeeee5", 1)] * app_crashes.ROW_LIMIT
        try:
            app_crashes.load(days=1, all_installs=True)
        except RuntimeError:
            pass
        else:
            raise AssertionError("a cut-off answer passed as a whole one")
        # The SDK's crash is filed under the phone Measure knows.
        sdk = ["2026-12-13T07:43:46Z", "sdk-own-id", "$exception", None, None, None, None, "iPadOS 27.2.1",
               "51", "1.0.7", "[]", None, None, "[]", "46BE4EA6-AFD4"]
        assert rows_of([sdk])[0]["install"] == "46BE4EA6", "a crash is not tied to its phone"

        # Our own proof crash (an install that sent debug events) is cut,
        # unless --all asks for our testing.
        app_crashes._q = lambda sql: seen.__setitem__("ours", sql) or []
        app_crashes.load(days=1, all_installs=False)
        assert "properties.install_id" in seen["ours"], "our own $exception is not cut"

        # An iPhone frame from PostHog's crash handler has only addresses; its
        # line comes from our symbol map of that build (build 46's here).
        import gzip
        import json
        uuid = "E0825B1E-20FB-347F-949A-12D85EC7A05D"
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data",
                            "crash-symbols", uuid + ".json.gz")
        with gzip.open(path, "rt", encoding="utf-8") as f:
            m = json.load(f)
        off, idx = next(r for r in m["rows"] if ".swift:" in m["strings"][r[1]])
        want = m["strings"][idx].split(" < ")[0]
        base = 0x104C38000
        exc = json.dumps([{"type": "EXC_BAD_ACCESS", "stacktrace": {"frames": [
            {"instruction_addr": "0x%016x" % (base + off), "image_addr": "0x%016x" % base,
             "module": "AncientTrees", "in_app": True, "platform": "apple"}]}}])
        imgs = json.dumps([{"type": "macho", "code_file": "AncientTrees", "debug_id": uuid,
                            "image_addr": "0x%016x" % base}])
        line = app_crashes._exception_line(exc, imgs)
        assert line == "EXC_BAD_ACCESS @ " + want, line
        # As PostHog's server stores it: the addresses inside
        # junk_drawer.raw_frame, and the Swift trap's message in value.
        exc_server = json.dumps([{"type": "Fatal error",
                                  "value": "Swift/ContiguousArrayBuffer.swift:692: Fatal error: Index out of range",
                                  "stacktrace": {"frames": [
            {"in_app": True, "junk_drawer": {"raw_frame": {
                "instruction_addr": "0x%016x" % (base + off), "image_addr": "0x%016x" % base,
                "module": "AncientTrees", "function": None, "lineno": None}}}]}}])
        line2 = app_crashes._exception_line(exc_server, imgs)
        assert line2 == "Fatal error (Index out of range) @ " + want, line2
        assert app_crashes.signature({"trace": line2, "reason": "exception"}) == "Fatal error @ " + want

        # Without a map for the build it still says where, as an offset.
        imgs2 = json.dumps([{"debug_id": "00000000-0000-0000-0000-000000000000",
                             "image_addr": "0x%016x" % base}])
        assert app_crashes._exception_line(exc, imgs2) == "EXC_BAD_ACCESS @ AncientTrees+0x%x" % off

        # The rate per build: red only with enough phones and over the line.
        app_crashes._q = lambda sql: [["46", 400, 12], ["45", 10, 3], [None, 5, 0]]
        rates = app_crashes.exit_rates()
        assert [r["build"] for r in rates] == ["46", "45"], rates
        rl = app_crashes.rate_line(rates)
        assert rl and "build 46" in rl and "build 45" not in rl, rl
        app_crashes._q = lambda sql: [["46", 400, 4]]
        assert app_crashes.rate_line(app_crashes.exit_rates()) is None

        # Every read asks PostHog for a fresh answer, never its cache of the
        # same query (2026-11-30: the proof crash stayed invisible to it).
        import inspect
        assert "fresh=True" in inspect.getsource(orig_q), "app_crashes reads PostHog's cache"

        # Freezes: one phone is noted, two that never came back ring, and an
        # answer silences it. Without a line of ours the system's is named.
        stack = "libsystem_kernel.dylib+0x1;SwiftUICore+0x2;SwiftUI+0x3"
        hang = lambda phones, how: ["app_hang", "iOS 26", "52", "hang @ x", how, "U", len(phones), phones, 9.0, stack, "24B156"]
        app_crashes._q = lambda sql: [hang(["a"], "ended"), hang(["b"], "passed")]
        got = app_crashes.hangs(all_installs=True)
        assert len(got) == 1 and got[0]["signature"] == "hang in SwiftUICore, no line of ours", got
        assert app_crashes.hang_line(got) is None
        app_crashes._q = lambda sql: [hang(["a", "b"], "ended")]
        got = app_crashes.hangs(all_installs=True)
        assert "2 never came back" in (app_crashes.hang_line(got) or ""), got
        app_crashes.load_fixes = lambda: [{"platform": "ios", "signature": got[0]["signature"], "first_fixed_build": "53"}]
        assert app_crashes.hang_line(got) is None

        # An Android memory kill in the background is still not ours.
        mem = rows_of([row("dddddddd4", 1, os_name="Android 16", reason="memory")])
        assert mem == [], mem
    finally:
        app_crashes._q, app_crashes.load_fixes = orig_q, orig_fixes
    print("ok: iPhone exits are kept and ring at two; unanswered crashes ring past 48 hours")


if __name__ == "__main__":
    run()
