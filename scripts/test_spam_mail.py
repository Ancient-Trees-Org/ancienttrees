#!/usr/bin/env python3
"""The good mail in spam reaches the digest page (2026-12-23). No network.

    python3 scripts/test_spam_mail.py
"""
import datetime
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spam_mail as s  # noqa: E402

US = ["info@ancienttrees.app"]
KNOWN = ({"editor@paper.example"}, {"trust.example"}, {"which tree are we missing?"})


def kind(frm, subject="Hello", body="I love your map.", to=US, bulk=False):
    return s.sort_out(frm, to, subject, bulk, body, *KNOWN)


def test_a_sender_he_said_to_ignore_stays_off():
    """Hidde, 2026-12-24: "negeren vanaf nu"."""
    real = s.IGNORED
    with tempfile.TemporaryDirectory() as d:
        s.IGNORED = os.path.join(d, "ignored.json")
        try:
            got = [{"from": f, "kind": "person", "first": "2026-12-24T08:00:00"} for f in ("a@x.example", "b@x.example")]
            s.ignore("A@x.example")
            assert [m["from"] for m in s.to_show(got, None)] == ["b@x.example"]
        finally:
            s.IGNORED = real


def test_who_gets_a_line():
    assert kind("editor@paper.example", bulk=True) == "known", "a known sender's list header hides nothing"
    assert kind("other@trust.example") == "known"
    assert kind("someone@home.example", "Re: Which tree are we missing?") == "known"
    assert kind("someone@home.example") == "person"
    assert kind("a@shop.example", body="Buy now. Reply STOP to end.") == "sales"
    assert kind("a@shop.example", bulk=True) is None
    assert kind("noreply-dmarc@sicher.web.de", "Report Domain: ancienttrees.app") is None
    assert kind("friend@home.example", to=["private@home.example"]) is None, "his private post stays out"


def test_our_own_footer_in_a_quote_is_no_sales_mail():
    body = "Lovely trees!\n\nOn Mon, 21 Dec 2026, Hidde wrote:\n> Unsubscribe here"
    assert kind("reader@home.example", body=body) == "person"


def mail(mid, k, **kw):
    return dict({"id": mid, "from": "a@b.example", "name": "<b>A</b>", "subject": "S", "date": "2026-12-01",
                 "kind": k, "body": "<script>x</script>"}, **kw)


def test_the_page():
    with tempfile.TemporaryDirectory() as root:
        s.CACHE = os.path.join(root, "out", "spam.json")
        t = datetime.datetime(2026, 12, 23, 9, tzinfo=datetime.timezone.utc)
        reads = []

        def reader(*kinds):
            def go():
                reads.append(1)
                return [mail("<%s@x>" % k, k) for k in kinds]
            return go
        got = s.mails(now=t, reader=reader("known", "person"))
        value, inner, odd = s.digest_part("2026-12-22T08:00:00", got)
        assert value == "2" and odd and "<script>" not in inner and "<b>A" not in inner
        s.mails(now=t + datetime.timedelta(minutes=30), reader=reader("known"))
        assert len(reads) == 1, "one login an hour"
        # He looked at ten: the stranger goes, the known sender stays, a new one shows
        # although its own date is older than his look.
        got = s.mails(now=t + datetime.timedelta(hours=3), reader=reader("known", "person", "sales"))
        assert [m["kind"] for m in s.to_show(got, "2026-12-23T10:00:00")] == ["known", "sales"]
        assert s.digest_part(None, []) is None
        value, _, odd = s.digest_part(None, [mail("<q@x>", "sales", first="2026-12-23T09:00:00")])
        assert value == "only sales, 1" and not odd


def test_a_second_ignored_sender_keeps_the_first():
    was = s.IGNORED
    with tempfile.TemporaryDirectory() as d:
        s.IGNORED = os.path.join(d, "ignored.json")
        try:
            s.ignore("One@x.com")
            s.ignore("two@x.com")
            assert s.ignored() == {"one@x.com", "two@x.com"}
        finally:
            s.IGNORED = was


if __name__ == "__main__":
    test_who_gets_a_line()
    test_our_own_footer_in_a_quote_is_no_sales_mail()
    test_the_page()
    test_a_second_ignored_sender_keeps_the_first()
    print("test_spam_mail: ok")
