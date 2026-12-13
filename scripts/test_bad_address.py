"""One malformed address never stops a batch or closes a mail route
(2026-12-13, Android wave 3 stopped at 174 of 1,872 on "...@gmaj").

    python3 scripts/test_bad_address.py
"""
import os
import smtplib
import sys
from email.message import EmailMessage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mailer  # noqa: E402


class FakeSMTP:
    def __init__(self):
        self.sent = []

    def send_message(self, msg, *a, **k):
        to = msg["To"]
        if "@" not in to or "." not in to.split("@")[-1]:
            raise smtplib.SMTPRecipientsRefused({to: (550, b"Invalid recipient address")})
        self.sent.append(to)
        return {}


def main():
    s = mailer._Server.__new__(mailer._Server)
    fake = FakeSMTP()
    s._dead = set()
    s._open_smtp = {"resend": fake}
    s._resend_left = None
    s._kind = mailer.FIRST
    s._conn = lambda name: fake if name == "resend" and name not in s._dead else None
    s._send = lambda name, msg: fake.send_message(msg)
    mailer.note_sent = lambda *a, **k: None
    s.send_message.__func__  # exists

    def msg(to):
        m = EmailMessage()
        m["From"] = "info@ancienttrees.app"
        m["To"] = to
        m["Subject"] = "test"
        m.set_content("x")
        return m

    try:
        s.send_message(msg("someone@gmaj"), recent_ok="test")
        raise SystemExit("FAIL: a malformed address was not refused")
    except smtplib.SMTPRecipientsRefused:
        pass
    assert "resend" not in s._dead, "FAIL: one bad address closed the Resend route"
    s.send_message(msg("someone@example.org"), recent_ok="test")
    assert fake.sent == ["someone@example.org"], fake.sent
    print("ok: a bad address is refused alone, the route stays open")


if __name__ == "__main__":
    main()
