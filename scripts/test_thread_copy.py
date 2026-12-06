"""A reply through Resend carries a Bcc to Hidde's thread-copy address; a first
mail, a mail to ourselves and a message that already has a Bcc do not.
Run: python3 scripts/test_thread_copy.py"""
import os
import sys
from email.message import EmailMessage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mailer  # noqa: E402


def msg(to, reply=True, bcc=None):
    m = EmailMessage()
    m["From"] = "Ancient Trees <info@ancienttrees.app>"
    m["To"] = to
    m["Subject"] = "Re: the oak"
    if reply:
        m["In-Reply-To"] = "<abc@example.org>"
    if bcc:
        m["Bcc"] = bcc
    m.set_content("hello")
    return m


def main():
    m = msg("someone@example.org")
    mailer.add_thread_copy(m)
    assert m["Bcc"] == mailer.THREAD_COPY, m["Bcc"]

    m = msg("someone@example.org", reply=False)
    mailer.add_thread_copy(m)
    assert m["Bcc"] is None, "a first mail gets no copy"

    m = msg("hidde@ancienttrees.app")
    mailer.add_thread_copy(m)
    assert m["Bcc"] is None, "no copy of a mail to ourselves"

    m = msg("someone@example.org", bcc="x@example.org")
    mailer.add_thread_copy(m)
    assert m.get_all("Bcc") == ["x@example.org"], "an existing Bcc is left alone"

    m = msg("someone@example.org")
    mailer.add_thread_copy(m)
    mailer.add_thread_copy(m)
    assert len(m.get_all("Bcc")) == 1, "never added twice"
    print("ok: thread copy")


if __name__ == "__main__":
    main()
