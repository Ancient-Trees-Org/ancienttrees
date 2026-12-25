#!/usr/bin/env python3
"""A run GitHub had no machine for is no verdict on the build (Hidde, 2026-12-25).

    python3 scripts/test_quality_runs.py
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import quality  # noqa: E402

NONE = {"conclusion": "cancelled", "steps": []}
FAILED = {"conclusion": "failure", "steps": [{"name": "Build and test"}]}
GOOD = {"conclusion": "success", "steps": [{"name": "Build and test"}]}
SKIP = {"conclusion": "skipped", "steps": []}


def main():
    assert quality.never_ran({}, [NONE, NONE, SKIP])
    assert quality.never_ran({}, [NONE, GOOD]), "one job ran green, the other never started"
    assert not quality.never_ran({}, [NONE, FAILED]), "a failed step is a failure"
    assert not quality.never_ran({}, [GOOD]), "nothing stopped, so nothing to excuse"
    now = datetime.datetime.now(datetime.timezone.utc)
    jobs = {1: [NONE], 2: [NONE, SKIP], 3: [FAILED], 4: [GOOD]}
    real_runs, real_never = quality.runs, quality.never_ran
    try:
        quality.never_ran = lambda r, _j=None: real_never(r, jobs[r["databaseId"]])
        row = lambda i, c: {"databaseId": i, "conclusion": c, "status": "completed", "createdAt": now.isoformat()}
        quality.runs = lambda *_a, **_k: [row(1, "failure"), row(2, "failure"), row(4, "success")]
        assert quality.ci_cell("ios.yml", "iOS build", now)[0] == "green"
        quality.runs = lambda *_a, **_k: [row(1, "failure"), row(3, "failure"), row(4, "success")]
        assert quality.ci_cell("ios.yml", "iOS build", now)[0] == "red", "a real failure stays red"
    finally:
        quality.runs, quality.never_ran = real_runs, real_never
    print("test_quality_runs: ok")


if __name__ == "__main__":
    main()
