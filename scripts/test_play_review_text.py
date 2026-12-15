"""The digest's Feedback block writes a Play review out without Google's
wrapping, for a store review and for beta feedback (Hidde, 2026-12-15:
feedback always shown whole, per kind). Run: python3 scripts/test_play_review_text.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from show_digest import _play_review  # noqa: E402

REVIEW = """[image: Google Play Console Logo] <https://play.google.com/console/>
Hello,

We wanted to let you know that a user wrote a new review for your app.
New review on Dec 14, 2026 at 4:09 PM GMT
★★★

Swap your personal data for tree locations. The only option is to sign in,
there's no preview.

Reply
<https://play.google.com/console/x>
Sincerely,"""

BETA = """[image: Google Play Console Logo] <https://play.google.com/console/>
Hello,
We wanted to let you know that a user wrote new beta feedback for your app.
New beta feedback on Dec 9, 2026 at 7:00 AM GMT
First thoughts are very positive. Easy to use and understand.
Great App so far on Android.
Reply
<https://play.google.com/console/y>
Sincerely,"""


class PlayReviewText(unittest.TestCase):
    def test_a_review_gives_its_stars_and_words_only(self):
        stars, text = _play_review(REVIEW)
        self.assertEqual(stars, "★★★")
        self.assertEqual(text, "Swap your personal data for tree locations. The only option is to sign in, "
                               "there's no preview.")

    def test_beta_feedback_gives_its_words_without_the_mail(self):
        stars, text = _play_review(BETA)
        self.assertEqual(stars, "beta feedback")
        self.assertTrue(text.startswith("First thoughts are very positive."))
        self.assertNotIn("Google Play", text)
        self.assertNotIn("Sincerely", text)


if __name__ == "__main__":
    unittest.main()
