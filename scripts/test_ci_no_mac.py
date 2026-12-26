#!/usr/bin/env python3
"""Only a job that never got a machine is run again (scripts/ci_no_mac.py)."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ci_no_mac import verdict  # noqa: E402

NO = ["The job was not acquired by Runner of type hosted even after multiple attempts"]


def job(i, c):
    return {"id": i, "name": f"j{i}", "conclusion": c}


class Again(unittest.TestCase):
    def test_no_machine_is_asked_for_again(self):
        self.assertTrue(verdict([job(1, "success"), job(2, "cancelled")], {2: NO}, 1)[0])

    def test_a_failed_test_stays_red(self):
        self.assertFalse(verdict([job(1, "failure"), job(2, "cancelled")], {1: ["exit code 65"], 2: NO}, 1)[0])

    def test_a_replaced_run_is_left_alone(self):
        self.assertFalse(verdict([job(1, "cancelled")], {1: ["Canceling since a higher priority request exists"]}, 1)[0])

    def test_it_stops_after_three(self):
        self.assertFalse(verdict([job(1, "cancelled")], {1: NO}, 3)[0])

    def test_green_is_left_alone(self):
        self.assertFalse(verdict([job(1, "success"), job(2, "skipped")], {}, 1)[0])


if __name__ == "__main__":
    unittest.main()
