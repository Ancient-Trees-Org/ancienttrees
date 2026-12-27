#!/usr/bin/env python3
"""One reader's whole view leads over their own close-up without a blind look;
anything from another send is still compared (Hidde, 2026-12-27, sto_003)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lead_photo as lp  # noqa: E402
import sightings_publish as sp  # noqa: E402

lp._files = lambda *a, **k: {}
sp.blind_answer = lambda key: None
NEW = {"url": "https://x/wide.jpg", "sighting_id": "abc-extra-1"}
BARK = {"url": "https://x/bark.jpg", "sighting_id": "abc"}
OTHER = {"url": "https://x/other.jpg", "sighting_id": "def"}
NONE = {"url": "https://x/mail.jpg"}


def problem(new, others, anchor=("close_up",)):
    return lp.swap_problem("stockholm", "sto_003", new, others, anchor)


assert problem(NEW, [BARK]) is None
assert "blind look" in problem(NEW, [BARK, OTHER])
assert "blind look" in problem(NEW, [OTHER])
assert "blind look" in problem(NONE, [NONE]), "no send known is never the same send"
assert problem(NEW, [BARK], ()), "the swap still says what the old lead shows"
print("test_same_send_lead: 5 checks pass")
