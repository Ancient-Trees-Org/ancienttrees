#!/usr/bin/env python3
"""The night agent stays off, and a note nobody read wakes the reader judge
(Hidde, 2026-12-28). Run: python3 scripts/test_night_off.py"""
import datetime
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import claude_gate  # noqa: E402
import reader_poll  # noqa: E402
import tree_notes  # noqa: E402


def ago(hours):
    return (datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(hours=hours)).isoformat()


class NightOff(unittest.TestCase):
    def test_no_agent_even_with_notes_waiting(self):
        with mock.patch.object(claude_gate, "unread_notes", return_value=5):
            self.assertEqual(claude_gate.main(), 1)

    def poll(self, hours):
        with mock.patch.dict(os.environ, {"SUPABASE_SERVICE_KEY": "x"}), \
                mock.patch.object(reader_poll, "get", return_value=[]), \
                mock.patch.object(reader_poll, "late_photos", return_value=0), \
                mock.patch.object(sys, "argv", ["reader_poll.py", "--minutes", "25"]), \
                mock.patch.object(tree_notes, "unread", return_value=[("k", {"updated_at": ago(hours)})]):
            return reader_poll.main()

    def test_an_old_note_wakes_the_judge(self):
        self.assertEqual(self.poll(13), 0)

    def test_a_fresh_note_waits_for_the_next_run(self):
        self.assertEqual(self.poll(1), 1)


if __name__ == "__main__":
    unittest.main()
