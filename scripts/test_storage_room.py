#!/usr/bin/env python3
"""Tests for storage_room.py: the alarm when the file storage fills up."""
import datetime
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storage_room as sr  # noqa: E402

D = datetime.date(2026, 12, 30)


def state(gb, day="2026-12-30"):
    return {"day": day, "buckets": {"small": {"files": 1, "bytes": 10 ** 9},
                                    "large": {"files": 9, "bytes": int((gb - 1) * 1e9)}}}


class Room(unittest.TestCase):
    def test_line_at_seventy(self):
        self.assertTrue(sr.assess(state(69.9), D)[0])
        ok, line = sr.assess(state(70), D)
        self.assertIs(ok, False)
        self.assertIn("70.0 of 100 GB (70%)", line)
        self.assertIn("large (69.0 GB)", line)

    def test_a_measurement_that_stopped_is_red(self):
        self.assertTrue(sr.assess(state(8, "2026-12-27"), D)[0])
        self.assertIs(sr.assess(state(8, "2026-12-26"), D)[0], False)

    def test_full_and_old_still_says_full(self):
        self.assertIn("80%", sr.assess(state(80, "2026-12-01"), D)[1])

    def test_never_measured(self):
        self.assertIsNone(sr.assess({"day": "2026-12-30"}, D)[0])

    def test_counts_every_bucket_folder_and_page(self):
        def call(path, body=None):
            if path == "/storage/v1/bucket":
                return [{"name": "a"}, {"name": "b"}]
            if path.endswith("/b"):
                return []
            if body["prefix"] == "":
                return [{"id": None, "name": "u1"}, {"id": "x", "name": "f", "metadata": {"size": 5}}]
            n = sr.PAGE if body["offset"] == 0 else 2
            return [{"id": "x", "name": str(i), "metadata": {"size": 1}} for i in range(n)]
        self.assertEqual(sr.measure(call), {"a": {"files": sr.PAGE + 3, "bytes": sr.PAGE + 7},
                                            "b": {"files": 0, "bytes": 0}})

    def test_half_a_count_is_no_count(self):
        def call(path, body=None):
            if path == "/storage/v1/bucket":
                return [{"name": "a"}]
            raise OSError("down")
        with self.assertRaises(OSError):
            sr.measure(call)


if __name__ == "__main__":
    unittest.main()
