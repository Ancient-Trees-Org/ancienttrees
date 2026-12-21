#!/usr/bin/env python3
"""A reply draft is sent only when an answer went (2026-12-21: six replies to
new ambassadors read as sent because the automatic invitation had gone to the
same people that day), and his own reply counts beside an automatic mail."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sent_drafts as sd  # noqa: E402

A, DAY = "a@x.org", "2026-12-20"
AUTO = {"to": A, "date": DAY, "subject": "Ambassador for London?", "batch": "ambassador-invite"}
SUBJ = {"ambassador for london?"}


def go(rows, reply=True, tags=()):
    return sd.went(rows, {A}, SUBJ, DAY, set(tags), reply)


assert go([AUTO]) == {}, "an automatic mail is no answer"
assert A in go([AUTO], reply=False), "a first mail still counts for a first-mail draft"
assert A in go([AUTO, {"to": A, "date": "2026-12-21", "subject": "Re: Ambassador for London?"}])
assert A in go([{"to": A, "date": DAY, "subject": "Hello", "batch": sd.HAND}]), "his own mail counts"
assert A in go([{"to": A, "date": "2026-12-19", "subject": "x", "batch": "b1"}], tags=["b1"]), "its own batch counts"
assert go([{"to": A, "date": "2026-12-19", "subject": "Re: old"}]) == {}, "an answer from before the draft does not"

assert go([{"to": A, "date": DAY, "subject": "About what you sent us", "batch": "contributor-reply"}]) == {}, "a script's question about a submission does not answer their mail"

assert not sd.is_copy([AUTO], A, "Re: Ambassador for London?", DAY), "his answer is not the invitation's copy"
assert sd.is_copy([AUTO], A, "Ambassador for  London?", "2026-12-21"), "a copy dated in UTC is the same mail"
assert sd.is_copy([{"to": A, "date": DAY}], A, "Re: anything", DAY), "a row without a subject is trusted"
assert not sd.is_copy([AUTO], "b@x.org", "Ambassador for London?", DAY)
print("ok  test_sent_drafts_replies")
