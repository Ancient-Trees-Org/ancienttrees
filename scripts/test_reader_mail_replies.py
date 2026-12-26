"""reader_mail_replies.py: a reply to any ambassador mail we send is picked up.
"Ambassador for Boston?" was not, and a yes waited unseen (2026-12-25).

No network, no files written. python3 scripts/test_reader_mail_replies.py"""
import datetime
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ambassador
import reader_mail_replies as r

UTC = datetime.timezone.utc
NOW = datetime.datetime(2026, 12, 27, tzinfo=UTC)


def test_every_ambassador_subject_is_known():
    names = [n for n in dir(ambassador) if n.endswith("_SUBJECT") and isinstance(getattr(ambassador, n), str)]
    assert "FULL_SUBJECT" in names and len(names) >= 4, names
    for n in names:
        for place in ("Boston", "Castell\u00f3n de la Plana"):
            subject = "Re: " + getattr(ambassador, n).format(place=place)
            assert r.ours(subject, NOW), f"{n}: a reply to {subject!r} would reach nobody"


def test_answered_by_hand_is_not_filed_again():
    assert not r.ours("Re: Ambassador for Perth?", datetime.datetime(2026, 12, 24, tzinfo=UTC))


def test_other_mail_stays_unread():
    for s in ("Ambassador for a day", "Re: Lunch on Friday?", "Your invoice"):
        assert not r.ours(s, NOW), s


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
