#!/usr/bin/env python3
"""The digest page is up to date or hidden (Hidde, 2026-12-22)."""
import datetime
import json
import os
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import digest_state as ds  # noqa: E402


class State(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        d = self.dir.name
        self.patches = [mock.patch.object(ds, "STATE", os.path.join(d, "state.json")),
                        mock.patch.object(ds, "CHANGED", os.path.join(d, "changed.json")),
                        mock.patch.object(ds, "behind", lambda: list(self.late)),
                        mock.patch.object(ds, "prints", lambda: dict(self.files))]
        self.files, self.late = {"a": "1"}, []
        for p in self.patches:
            p.start()
        self.yesterday = (datetime.datetime.now(datetime.timezone.utc).date()
                          - datetime.timedelta(days=1)).isoformat()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.dir.cleanup()

    def test_no_build_is_hidden(self):
        self.assertTrue(ds.problems())

    def test_clean_build_is_fresh(self):
        self.assertTrue(ds.done(ds.begin(), "1", self.yesterday))
        self.assertEqual(ds.problems(), [])

    def test_hidden_while_building(self):
        ds.done(ds.begin(), "1", self.yesterday)
        ds.begin()
        self.assertTrue(ds.problems())

    def test_a_change_during_the_build_keeps_it_hidden(self):
        t = ds.begin()
        with open(ds.CHANGED, "w") as fh:
            json.dump({"at": time.time()}, fh)
        self.assertFalse(ds.done(t, "1", self.yesterday))
        self.assertTrue(ds.problems())

    def test_a_checkout_behind_main_is_not_up_to_date(self):
        ds.done(ds.begin(), "1", self.yesterday)
        self.late = ["data/cities/x.json"]
        self.assertEqual(ds.problems(), ["main has newer data/cities/x.json"])

    def test_taking_in_main_keeps_his_answer(self):
        main = {"judgements": [{"id": "a", "hidde": None, "verdict": "publish"}, {"id": "b", "hidde": "ja"}]}
        here = {"judgements": [{"id": "a", "hidde": "eens", "agreed": True, "verdict": None}, {"id": "c"}]}
        got = {r["id"]: r for r in ds.merge_judgements(main, here)["judgements"]}
        self.assertEqual((got["a"]["hidde"], got["a"]["verdict"]), ("eens", "publish"))
        self.assertEqual(set(got), {"a", "b", "c"})

    def test_a_file_changed_later_is_found(self):
        ds.done(ds.begin(), "1", self.yesterday)
        self.files["a"] = "2"
        self.assertEqual(ds.problems(), ["a changed since"])

    def test_a_tests_own_ledger_starts_nothing(self):
        ds.done(ds.begin(), "1", self.yesterday)
        ds.changed("test", os.path.join(self.dir.name, "ledger.json"))
        self.assertEqual(ds.problems(), [])

    def test_a_page_with_holes_is_not_up_to_date(self):
        whole = " ".join(ds.NEEDED)
        self.assertEqual(ds.holes(whole), [])
        self.assertEqual(ds.holes(whole.replace("Tree notes", "")), ["Tree notes"])
        self.assertTrue(ds.holes(whole + " YOUR NUMBERS ARE MISSING"))
        ds.incomplete(["Tree notes"])
        self.assertTrue(ds.problems())

    def test_a_dead_key_from_the_caller_is_not_used(self):
        import inbox
        import show_digest
        path = os.path.join(self.dir.name, "supabase.env")
        with open(path, "w") as fh:
            fh.write("export SUPABASE_SERVICE_KEY=good\n")
        with mock.patch.object(inbox, "ENV_FILE", path), \
                mock.patch.dict(os.environ, {"SUPABASE_SERVICE_KEY": "dead"}):
            show_digest.own_key()
            self.assertEqual(os.environ["SUPABASE_SERVICE_KEY"], "good")

    def test_an_older_day_is_found(self):
        ds.done(ds.begin(), "1", "2026-01-01")
        self.assertTrue(ds.problems())


if __name__ == "__main__":
    unittest.main()
