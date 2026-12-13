#!/usr/bin/env python3
"""Tests for android_waitlist.py: anybody with an account is never mailed a launch mail or a reminder."""
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import android_waitlist as aw  # noqa: E402

TODAY = datetime.date(2026, 12, 20)


def test_wave_skips_accounts_android_recent_and_blocked():
    sent = [{"to": "had@x.org", "batch": "android-launch-wave1", "date": "2026-12-12"},
            {"to": "recent@x.org", "batch": "press-gb", "date": "2026-12-18"},
            {"to": "old@x.org", "batch": "press-gb", "date": "2026-11-01"}]
    wl = ["in@x.org", "had@x.org", "recent@x.org", "no@blocked.org", "old@x.org", "OLD@x.org", "new@x.org"]
    pick = aw.choose_wave(wl, {"in@x.org": "2026-12-01"}, sent, ["@blocked.org"], TODAY, 10)
    assert pick == ["old@x.org", "new@x.org"], pick


def test_a_test_invitation_is_not_a_launch_mail():
    sent = [{"to": "tester@x.org", "batch": "android-test-invite-2026-11-19", "date": "2026-11-19"},
            {"to": "told@x.org", "batch": "android-launch-wave2", "date": "2026-12-12"}]
    pick = aw.choose_wave(["tester@x.org", "told@x.org"], {}, sent, [], TODAY, 10)
    assert pick == ["tester@x.org"], pick


def test_clear_typos_are_corrected_and_deduplicated():
    at = "@"  # addresses built in parts: qa keeps whole provider addresses out of the repo
    wl = ["a" + at + "gmail.con", "a" + at + "gmail.com", "b" + at + "libwro.it", "c" + at + "gmail.comm",
          "d" + at + "hotmail.co", "e" + at + "ymail.com"]
    pick = aw.choose_wave(wl, {}, [], [], TODAY, 10)
    assert pick == ["a" + at + "gmail.com", "b" + at + "libero.it", "c" + at + "gmail.com",
                    "d" + at + "hotmail.co", "e" + at + "ymail.com"], pick


def test_a_corrected_address_with_an_account_is_skipped():
    at = "@"
    assert aw.choose_wave(["x" + at + "gmail.con"], {"x" + at + "gmail.com": "2026-12-01"}, [], [], TODAY, 10) == []


def test_wave_size():
    assert aw.choose_wave(["a@x", "b@x", "c@x"], {}, [], [], TODAY, 2) == ["a@x", "b@x"]


def test_reminder_only_after_a_week_without_account_once():
    sent = [{"to": "in@x.org", "batch": "android-launch-wave1", "date": "2026-12-12"},
            {"to": "out@x.org", "batch": "android-launch-wave1", "date": "2026-12-12"},
            {"to": "fresh@x.org", "batch": "android-launch-wave2", "date": "2026-12-16"},
            {"to": "done@x.org", "batch": "android-launch-wave1", "date": "2026-12-12"},
            {"to": "done@x.org", "batch": "android-remind-1", "date": "2026-12-19"},
            {"to": "busy@x.org", "batch": "android-launch-wave1", "date": "2026-12-12"},
            {"to": "busy@x.org", "batch": "press-gb", "date": "2026-12-17"}]
    pick = aw.choose_reminders({"in@x.org": "2026-12-13"}, sent, [], TODAY, 10)
    assert pick == ["out@x.org"], pick


def test_status_counts_since_and_before():
    sent = [{"to": "a@x", "batch": "android-launch-w", "date": "2026-12-12"},
            {"to": "b@x", "batch": "android-launch-w", "date": "2026-12-12"},
            {"to": "c@x", "batch": "android-launch-w", "date": "2026-12-12"},
            {"to": "d@x", "batch": "press-gb", "date": "2026-12-12"}]
    rows = aw.status_rows({"a@x": "2026-12-12", "b@x": "2026-11-01"}, sent)
    assert rows == {"android-launch-w": {"sent": 3, "account_since": 1, "account_before": 1, "none": 1}}, rows


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
