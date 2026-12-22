#!/usr/bin/env python3
"""The weekly learner with made-up numbers: python3 scripts/test_push_learn.py
Real numbers exist only once tree messages go out (drafts/push-keuring.md)."""
import datetime
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import push_learn as L  # noqa: E402
import push_send as P  # noqa: E402

NOW = datetime.datetime(2027, 2, 1, 9, tzinfo=P.UTC)


def counts(sent=(0, 0), opened=(0, 0), got=0, off=0, back=None):
    return {"sent": dict(zip(L.FORMS, sent)), "opened": dict(zip(L.FORMS, opened)), "got": got, "off": off, "back": back}


class Brake(unittest.TestCase):
    def test_just_under_and_just_over(self):
        self.assertEqual(L.decide({}, counts(got=200, off=6)), ({}, None))  # 3 in 100 is not over 3
        change, note = L.decide({}, counts(got=200, off=7))
        self.assertEqual(change["brake"], {"got": 200, "off": 7})
        self.assertIn("Only you turn them on again", note)

    def test_too_few_people_never_brakes(self):
        self.assertEqual(L.decide({}, counts(got=99, off=50)), ({}, None))

    def test_braked_stays_braked_and_quiet(self):
        self.assertEqual(L.decide({"brake": {"got": 200, "off": 7}}, counts(got=300, off=30)), ({}, None))

    def test_the_sender_sends_no_tree_when_braked(self):
        from test_push_send import Push
        sent, wrote = [], []
        with mock.patch.object(L, "flags", lambda: {"brake": {"got": 1, "off": 1}}):
            Push.run_main(Push(), True, sent, wrote)
        self.assertEqual(sent, [])


class Form(unittest.TestCase):
    def test_too_early_is_no_leader(self):
        self.assertIsNone(L.better({"ask": 1999, "plain": 5000}, {"ask": 400, "plain": 50}))
        self.assertEqual(L.decide({}, counts(sent=(1999, 5000), opened=(400, 50))), ({}, None))

    def test_a_difference_within_chance_chooses_nothing(self):
        self.assertIsNone(L.better({"ask": 2000, "plain": 2000}, {"ask": 100, "plain": 90}))

    def test_a_clear_difference_goes_to_nine_in_ten(self):
        change, note = L.decide({}, counts(sent=(2000, 2000), opened=(120, 80)))
        self.assertEqual((change["form"]["chose"], change["form"]["ask"]), ("ask", 0.9))
        self.assertIn("with a question won (6% against 4% opened)", note)
        change, _ = L.decide({}, counts(sent=(2000, 2000), opened=(80, 120)))
        self.assertAlmostEqual(change["form"]["ask"], 0.1)
        self.assertEqual(L.form_share({"form": change["form"]}), change["form"]["ask"])

    def test_chosen_once(self):
        self.assertEqual(L.decide({"form": {"ask": 0.9}}, counts(sent=(9000, 1000), opened=(100, 300))), ({}, None))

    def test_both_forms_are_drawn_until_then(self):
        self.assertEqual(L.form_share({}), 0.5)


class Never(unittest.TestCase):
    def test_no_data_and_unreachable_change_nothing(self):
        self.assertEqual(L.decide({}, counts()), ({}, None))
        for gone in ("sent", "opened", "got", "off"):
            c = counts(sent=(3000, 3000), opened=(300, 100), got=500, off=100)
            c[gone] = None
            self.assertEqual(L.decide({}, c), ({}, None), gone)

    def test_a_larger_share_is_only_proposed(self):
        change, note = L.decide({}, counts(back=(60, 200, 30, 200)))
        self.assertIn("raise push_share? Your call.", note)
        self.assertEqual(set(change), {"asked_share"})  # remembered so it asks once, changes nothing else
        self.assertEqual(L.decide({}, counts(back=(30, 200, 30, 200))), ({}, None))
        self.assertEqual(L.decide({}, counts(back=(60, 99, 30, 200))), ({}, None))  # too few

    def test_the_digest_only_hears_it_for_two_days(self):
        rows = [{"key": "note", "value": {"text": "Tree messages stopped."}, "at": (NOW - datetime.timedelta(days=1)).isoformat()}]
        self.assertEqual(L.digest_line(rows, NOW), "**Tree notifications**: Tree messages stopped.")
        self.assertIsNone(L.digest_line(rows, NOW + datetime.timedelta(days=2)))
        self.assertIsNone(L.digest_line([], NOW))

    def test_flags_unreadable_is_nothing_braked(self):
        def broken(*a, **k):
            raise OSError("unreachable")
        with mock.patch.object(P, "_req", broken):
            self.assertEqual(L.flags(), {})


class Sent(unittest.TestCase):
    def test_the_form_goes_along_and_is_counted(self):
        item = ("nearby", "story", {"kind": "story", "id": "lon_045", "km": 20, "n": 0}, None, None, {})
        a, b = P.message(item, "en", P.titles(), False, "ask"), P.message(item, "en", P.titles(), False, "plain")
        self.assertEqual((a["form"], b["form"]), ("ask", "plain"))
        self.assertTrue(a["body"].endswith("?") and not b["body"].endswith("?"), (a["body"], b["body"]))
        self.assertIn("form", P.EXTRA)
        self.assertEqual((P.apns_body(a)["form"], P.fcm_body("t", a)["message"]["data"]["form"]), ("ask", "ask"))


if __name__ == "__main__":
    unittest.main()
