#!/usr/bin/env python3
"""Replies to every reader mail reach the reader judge (Hidde, 2026-11-30:
"are there no other bugs or feedback reported by users gone lost to us?").

Before this, only replies to five subjects were filed; a reader answering
"Fixed, thanks to you", an ambassador answering "Looking after <place>", a
tester answering the Android invitation, and Google Play's mail about tester
feedback or a review all stayed in the inbox with nothing reading them.

    python3 scripts/test_reader_mail_subjects.py
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reader_mail_replies as r  # noqa: E402

UTC = datetime.timezone.utc
NEW = datetime.datetime(2026, 12, 1, 9, tzinfo=UTC)
OLD = datetime.datetime(2026, 11, 27, 9, tzinfo=UTC)


def main():
    # The original five, at any date.
    assert r.ours("Re: Your tree is on Ancient Trees: The Fir", OLD)
    assert r.ours("Re: About what you sent us: beech", None)
    # The new ones, from NEW_SINCE on.
    for s in ("Re: Fixed, thanks to you", "Re: The fix is in the app now", "RE: Opgelost, dankzij jou",
              "Re: Looking after Warlingham", "Re: Your Lisbon trees", "Re: Your Bilbao badge","Re: New on the New Orleans list",
              "Re: Your photo has its own page: The Gum of X", "Re: Your gum on Henry Lane",
              "Re: Help us test the Android app", "Re: The Android test has moved"):
        assert r.ours(s, NEW), s
        assert not r.ours(s, OLD), "answered by hand before the change: " + s
    # Not ours.
    assert not r.ours("Re: Interview request", NEW)
    assert not r.ours("Re: Your Ancient Trees sign-in link", NEW)
    # Google Play alerts.
    assert r.play_alert("noreply-play-console@google.com", "Google Play Console",
                        "Nieuwe testfeedback voor Ancient Trees", NEW)
    assert r.play_alert("noreply@google.com", "Google Play Console", "New review for Ancient Trees", NEW)
    assert not r.play_alert("noreply-play-console@google.com", "Google Play Console",
                            "Your app update is live", NEW)
    assert not r.play_alert("no-reply@accounts.google.com", "Google", "Security alert: new sign-in review", NEW)
    assert not r.play_alert("noreply-play-console@google.com", "Google Play Console", "New review", OLD)
    assert not r.play_alert("play@evil.example.com", "Google Play Console", "New review", NEW)
    print("ok  test_reader_mail_subjects")


if __name__ == "__main__":
    main()
