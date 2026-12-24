#!/usr/bin/env python3
"""The mail to a new ambassador asks only what we really doubt (2026-12-24).

    python3 scripts/test_ambassador_standard_mail.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ambassador as a  # noqa: E402
from contributor_reply import mailcheck_ok  # noqa: E402

TREES = [{"id": "x_1", "name": "The Rough Oak", "location_precision": "approximate"},
         {"id": "x_2", "name": "The Doubted Oak", "location_precision": "approximate"},
         {"id": "x_3", "name": "The Settled Oak", "location_precision": "confirmed"}]


def test_a_rough_pin_alone_asks_nothing():
    assert a.first_looks(TREES, {}) == ""
    assert a.first_looks(TREES, {"x_3": "old doubt"}) == "", "a confirmed pin is settled"


def test_one_real_doubt_is_one_question():
    got = a.first_looks(TREES, {"x_2": "two oaks stand there"})
    assert "the Doubted Oak" in got and "Rough" not in got and got.count("?") == 1, got


def test_the_mail_passes_the_check_with_and_without_a_question():
    for looks in ("", a.first_looks(TREES, {"x_2": "why"})):
        body = a.REQUEST_BODY.format(place="Perth", listlink="https://ancienttrees.app/perth", looks=looks)
        ok, problems = mailcheck_ok(body, app_user=True)
        assert ok, problems


if __name__ == "__main__":
    test_a_rough_pin_alone_asks_nothing()
    test_one_real_doubt_is_one_question()
    test_the_mail_passes_the_check_with_and_without_a_question()
    print("test_ambassador_standard_mail: ok")
