#!/usr/bin/env python3
"""One mail, not two, when two runs overlap (Hidde, 2026-11-29: "hoe zorgen we
dat we niet meer dubbel mailen").

Between 2026-11-15 and 11-28 the knock, the reader judge and tell-readers.yml
sent the same congratulation, "Fixed, thanks to you" or ambassador mail twice,
minutes apart. mailer.send_message now reads the shared list of the last
36 hours first and refuses the same address with the same subject, unless the
mail is a reply in a thread or a batch marked repeat_ok.

    python3 scripts/test_mail_twice.py
"""
import os
import smtplib
import sys
import time
from email.message import EmailMessage
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mailer  # noqa: E402

NOW = time.time()
RECENT = [{"to": "reader@example.org", "subject": "Your tree is on Ancient Trees: The Fir", "at": NOW - 600, "run": "A"},
          {"to": "old@example.org", "subject": "Fixed, thanks to you", "at": NOW - 40 * 3600, "run": "B"}]


class Fake:
    sent = []

    def __init__(self, *a, **k):
        pass

    def starttls(self, *a, **k):
        pass

    def ehlo(self, *a, **k):
        pass

    def login(self, *a, **k):
        pass

    def send_message(self, m):
        Fake.sent.append(m["To"])

    def quit(self):
        pass


def msg(to, subject, reply=False, repeat=False):
    m = EmailMessage()
    m["To"], m["From"], m["Subject"] = to, "Ancient Trees <info@ancienttrees.app>", subject
    if reply:
        m["In-Reply-To"] = "<x@example.org>"
    if repeat:
        m["X-Repeat-Ok"] = "1"
    m.set_content("x")
    return m


def send(m):
    env = {"RESEND_SMTP_HOST": "smtp.resend.com", "RESEND_SMTP_PORT": "587",
           "RESEND_SMTP_USER": "resend", "RESEND_SMTP_PASS": "x"}
    noted = []
    with mock.patch.object(smtplib, "SMTP", Fake), mock.patch.dict(os.environ, env, clear=False), \
         mock.patch.object(mailer, "keep_copy", lambda m: None), \
         mock.patch.object(mailer, "last_sent", lambda a: None), \
         mock.patch.object(mailer, "recent_mail", lambda: RECENT), \
         mock.patch.object(mailer, "note_sent", lambda to, s: noted.append(to)):
        s = mailer.connect({"SMTP_HOST": "smtp.gmail.com", "SMTP_PORT": "587", "SMTP_USER": "u",
                            "SMTP_PASS": "p", "FROM": "info@ancienttrees.app"},
                           kind=mailer.EXPECTED, google=False)
        try:
            s.send_message(m, recent_ok="test")
            return "sent", noted
        except mailer.SentByAnotherRun:
            return "refused", noted
        finally:
            s.quit()


def main():
    fails = 0

    def expect(name, got, want):
        nonlocal fails
        ok = got == want
        fails += not ok
        print(("ok   " if ok else "FAIL ") + f"{name}: {got}")

    # the 2026-11-28 case: the other run mailed this reader ten minutes ago
    expect("same address and subject, another run", send(msg("Reader@example.org", "Your tree is on Ancient Trees: The Fir"))[0], "refused")
    # another tree for the same reader: its own subject, goes
    expect("same address, other subject", send(msg("reader@example.org", "Your tree is on Ancient Trees: The Oak"))[0], "sent")
    # a reply in a thread repeats its subject on purpose
    expect("reply in a thread", send(msg("reader@example.org", "Your tree is on Ancient Trees: The Fir", reply=True))[0], "sent")
    # a deliberate resend from a batch
    expect("repeat_ok", send(msg("reader@example.org", "Your tree is on Ancient Trees: The Fir", repeat=True))[0], "sent")
    # older than 36 hours: no longer a twin
    expect("older than 36 hours", send(msg("old@example.org", "Fixed, thanks to you"))[0], "sent")
    # a send is noted on the shared list at once
    expect("noted after sending", send(msg("new@example.org", "Hello"))[1], ["new@example.org"])
    GMAIL = "@" + "gmail.com"
    # one mailbox under two spellings is one person (2026-12-28)
    expect("plus tag", mailer.plain("Jane.Doe+site.questions" + GMAIL), "janedoe" + GMAIL)
    expect("dots kept elsewhere", mailer.plain("jane.doe+x@example.org"), "jane.doe@example.org")
    expect("two people stay two", mailer.plain("jane@example.org") == mailer.plain("john@example.org"), False)
    if fails:
        sys.exit(f"test_mail_twice: {fails} failed")
    print("test_mail_twice: ok")


if __name__ == "__main__":
    main()
