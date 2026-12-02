#!/usr/bin/env python3
"""Tests for scripts/judge_gap.py (the red-run gap in reader-judge.yml).

    python3 scripts/test_judge_gap.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from judge_gap import gap_open  # noqa: E402


def run(i, c):
    return {"id": i, "conclusion": c}


def judged_by(ids):
    return lambda rid: rid in ids


def test_the_morning_of_2026_12_02():
    # 06:50, 06:40 green with nothing new (judge step skipped), 06:28 red,
    # ... reds through the night, 03:00 judged.
    runs = [run(7, "success"), run(6, "success"), run(5, "failure"),
            run(4, "failure"), run(3, "success"), run(2, "failure"), run(1, "success")]
    assert gap_open(runs, judged_by({1})) is True


def test_a_run_that_judged_after_the_red_one_closes_it():
    runs = [run(4, "success"), run(3, "success"), run(2, "failure"), run(1, "success")]
    assert gap_open(runs, judged_by({3})) is False


def test_no_failure_means_no_gap_and_no_job_lookups():
    calls = []
    runs = [run(3, "success"), run(2, "success")]
    assert gap_open(runs, lambda rid: calls.append(rid) or False) is False
    assert calls == []


def test_newest_run_red():
    assert gap_open([run(2, "failure"), run(1, "success")], judged_by({1})) is True


def test_empty():
    assert gap_open([], judged_by(set())) is False


if __name__ == "__main__":
    n = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            n += 1
    print(f"test_judge_gap: {n} passed")
