"""outreach_continue.tally reads outreach_send.py's real, indented output.

The bug (2026-12-01): SENT lines start with two spaces, so nothing ever
counted as sent, and an address in its week's rest did not count as waiting,
so a batch with only rest-week addresses left was closed as sent_complete.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outreach_continue  # noqa: E402

OUT = """batch x (SEND):
  REPEAT a (Leuven): a@x.org, on purpose: reason
  SENT  a (Leuven): a@x.org
  SKIP  b (Melbourne): b@x.org already had a mail on 2026-11-24 (ambassador-heads-up). A week's rest across every route; add recent_ok (five words or more) only if it cannot wait.
  SKIP  c (Paris): c@x.org was already mailed on 2026-11-30. To write again on purpose, add a resend_reason of at least five words to that mail in the batch file.
  HOLD  d: brake
"""


def test_indented_sent_counts():
    sent, _ = outreach_continue.tally(OUT)
    assert sent == 1


def test_rest_week_is_waiting_not_done():
    _, held = outreach_continue.tally(OUT)
    assert held == 2  # the rest-week skip and the brake hold; the resend refusal is final


def test_only_rest_week_left_keeps_the_batch_open():
    only_rest = "  SKIP  b: b@x.org already had a mail on 2026-11-24 (x). A week's rest across every route.\n"
    sent, held = outreach_continue.tally(only_rest)
    assert (sent, held) == (0, 1)


def test_office_hours_only():
    import datetime
    utc = datetime.timezone.utc
    # Thursday 2026-12-10: 03:00 UTC is 04:00 in Amsterdam, 09:00 UTC is 10:00
    assert not outreach_continue.office_hours(datetime.datetime(2026, 12, 10, 3, 0, tzinfo=utc))
    assert outreach_continue.office_hours(datetime.datetime(2026, 12, 10, 9, 0, tzinfo=utc))
    assert not outreach_continue.office_hours(datetime.datetime(2026, 12, 10, 16, 30, tzinfo=utc))
    # Saturday 2026-12-12: midday sends, night does not
    assert outreach_continue.office_hours(datetime.datetime(2026, 12, 12, 11, 0, tzinfo=utc))
    assert not outreach_continue.office_hours(datetime.datetime(2026, 12, 12, 23, 0, tzinfo=utc))
    # a US batch: 09:00 UTC is 04:00 in New York (night), 17:00 UTC is 12:00 there
    ny = "America/New_York"
    assert not outreach_continue.office_hours(datetime.datetime(2026, 12, 10, 9, 0, tzinfo=utc), tz=ny)
    assert outreach_continue.office_hours(datetime.datetime(2026, 12, 10, 17, 0, tzinfo=utc), tz=ny)


def test_no_first_press_mail_before_5_january():
    from outreach_send import press_is_quiet
    press = {"batch": "press-nl-2026-12-16", "mails": [{"group": "press"}]}
    assert press_is_quiet(press, "2026-12-17")
    assert press_is_quiet(press, "2027-01-04")
    assert not press_is_quiet(press, "2027-01-05")
    # a reply to a journalist and every other group still go
    assert not press_is_quiet({"batch": "reply-sam", "mails": [{"group": "press", "in_reply_to": "x"}]}, "2026-12-20")
    assert not press_is_quiet({"batch": "ambassador-android", "mails": [{"group": "ambassador"}]}, "2026-12-20")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
