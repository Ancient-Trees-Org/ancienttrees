"""A reply of ours counts as answering somebody only when it replies to their
newest mail (Hidde, 2026-12-11: "de waste mail is mij ook nooit ter ogen
gekomen"; our scheduled reminder answered their older mail minutes after they
wrote that the article was out, and their news counted as answered)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outreach_inbox import answers_newest  # noqa: E402

OLD = "<030e01dd7c28$833927c0$89ab7740$@wastemagazine.es>"
NEW = "<0a1b01dd8f00$11112222$33334444$@wastemagazine.es>"


class AnswersNewest(unittest.TestCase):
    def test_a_reply_to_their_older_mail_does_not_answer_the_newer(self):
        self.assertFalse(answers_newest(NEW, OLD))

    def test_a_reply_to_their_newest_mail_answers_it(self):
        self.assertTrue(answers_newest(NEW, NEW))

    def test_references_naming_the_newest_count(self):
        self.assertTrue(answers_newest(NEW, "<ours@ancienttrees.app>", OLD + " " + NEW))

    def test_a_reply_naming_nothing_keeps_the_subject_rule(self):
        self.assertTrue(answers_newest(NEW, ""))

    def test_their_mail_without_an_id_keeps_the_subject_rule(self):
        self.assertTrue(answers_newest("", OLD))


class UnknownCharset(unittest.TestCase):
    def test_a_charset_python_does_not_know_is_still_read(self):
        import email
        from outreach_inbox import text_of
        msg = email.message_from_bytes(
            b"Content-Type: text/html; charset=ansi_x3.110-1983\r\n"
            b"Content-Transfer-Encoding: quoted-printable\r\n\r\n<p>Thank you for your submission</p>")
        self.assertIn("Thank you for your submission", text_of(msg))


if __name__ == "__main__":
    unittest.main()
