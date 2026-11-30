#!/usr/bin/env python3
"""A reader's reply draft counts as sent once we answered them in their thread
(Hidde, 2026-11-30: "hoe voorkom je dat je dubbele mails voorstelt").

reply-reader-1813 named no address, so sent_drafts.py read "no address to
check" and a session offered Hidde the stale draft a day after her reply had
gone in her own thread under another batch name. sent_drafts now looks up the
reader's address and reads the send log; automatic mails do not count as an
answer, a mail in their thread does.

    python3 scripts/test_sent_drafts_reader.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sent_drafts  # noqa: E402

A = "reader@example.org"
LOG = [
    {"date": "2026-11-28", "to": A, "subject": "Your tree is on Ancient Trees", "batch": "sighting-published"},
    {"date": "2026-11-29", "to": A, "subject": "Fixed, thanks to you", "batch": "bug-fixed"},
    {"date": "2026-11-29", "to": A, "subject": "Re: About what you sent us", "outlet": "X (reply)",
     "batch": "reply-x-2026-11-29", "in_reply_to": "<m@x>"},
    {"date": "2026-11-20", "to": "other@example.org", "subject": "Re: hi", "in_reply_to": "<o@x>"},
]


def main():
    # The thread reply after the draft settles it.
    assert sent_drafts.reply_in_log(LOG, A, "2026-11-28") == "2026-11-29"
    # Automatic mails alone are not an answer.
    assert sent_drafts.reply_in_log(LOG[:2], A, "2026-11-28") is None
    # A reply before the draft answered an earlier message of theirs.
    assert sent_drafts.reply_in_log(LOG, A, "2026-11-30") is None
    # Someone else's reply never counts.
    assert sent_drafts.reply_in_log(LOG, "other@example.org", "2026-11-21") is None
    # The contributor-reply route counts too.
    assert sent_drafts.reply_in_log([{"date": "2026-11-29", "to": A, "subject": "About what you sent us",
                                      "batch": "contributor-reply"}], A, "2026-11-28") == "2026-11-29"
    print("ok  test_sent_drafts_reader")


if __name__ == "__main__":
    main()
