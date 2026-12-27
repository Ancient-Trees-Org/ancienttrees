#!/usr/bin/env python3
"""The good mail that Google put in spam, for the digest page.

Hidde, 2026-12-23: "Ik kwam er net achter dat er een ... goede mail in mijn
spam zat. Ik heb niet echt het idee dat jij me daarop wijst in de Daily
Digest, terwijl dat toch wel een soort van dagelijkse moment is". The inbox
read (outreach_inbox.py) has looked in spam since 2026-11-19, but it said so
only in a session's own output, never on the page he opens.

What the row shows: mail from a person, addressed to Ancient Trees or from
somebody we wrote to. Machines (DMARC reports, alerts) and mailing-list mail
stay out. A stranger's sales mail is named on one line, not hidden: a wrong
guess here is a good mail nobody sees.

- Somebody we know, or a reply to our mail, stays on the page until it has
  left spam.
- A stranger's mail is shown until he has looked at the page once.

Read-only, on the Mac only, one login at most per hour (google_gate.py; the
answer is kept in out/spam-mail.json, outside git).

    python3 scripts/spam_mail.py          # look now and print what the row would show
    python3 scripts/spam_mail.py --ignore <address>   # Hidde said no: never on the page again
"""
import datetime
import email
import email.utils
import html
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "out", "spam-mail.json")
IGNORED = os.path.join(ROOT, "out", "spam-ignored.json")  # addresses, so outside git
MAX_AGE_S = 3600
DAYS = 30  # Google deletes spam after thirty
SALES = re.compile(r"unsubscribe|reply stop|opt[- ]?out|not a good fit\?", re.I)
QUOTE = re.compile(r"^(>|On .{5,200} wrote:|Op .{5,200} schreef|Am .{5,200} schrieb|-{3,} ?Original)", re.M | re.S)


def own_words(body):
    """The mail without what it quotes: our own footer says unsubscribe too."""
    m = QUOTE.search(body or "")
    return (body or "")[:m.start()] if m else (body or "")


def sort_out(frm, to, subject, bulk, body, addrs, domains, subjects):
    """'known', 'person', 'sales', or None for what has no place on the page."""
    import outreach_inbox as inbox
    if not inbox.is_person(frm) or "dmarc" in frm or frm.split("@")[0].startswith(("noreply", "no-reply", "mailer-daemon", "postmaster")):
        return None
    if frm in addrs or frm.split("@")[-1] in domains or inbox.strip_prefixes(subject) in subjects:
        return "known"
    if not any(a.endswith("@ancienttrees.app") for a in to):
        return None  # his private post
    if bulk:
        return None
    return "sales" if SALES.search(own_words(body)) else "person"


def read():
    """Every mail in spam worth a line, straight from the mailbox."""
    import google_gate
    import outreach_inbox as inbox
    import sent_drafts
    from imap_folders import folder
    sent_drafts.load_env()
    addrs, domains, _ = inbox.allowed_senders()
    subjects = inbox.our_subjects()
    box = google_gate.mailbox()
    if box.select(folder(box, inbox.SPAM), readonly=True)[0] != "OK":
        raise RuntimeError("the spam folder could not be opened")
    since = datetime.date.today() - datetime.timedelta(days=DAYS)
    month = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[since.month - 1]
    ok, data = box.search(None, "(SINCE %d-%s-%d)" % (since.day, month, since.year))
    if ok != "OK":
        raise RuntimeError("the spam folder could not be searched")
    got = []
    for n in data[0].split():
        ok, hdr = box.fetch(n, "(BODY.PEEK[HEADER.FIELDS (FROM TO CC DATE SUBJECT MESSAGE-ID LIST-UNSUBSCRIBE)])")
        if ok != "OK" or not hdr or not hdr[0]:
            continue
        h = email.message_from_bytes(hdr[0][1])
        name, frm = email.utils.parseaddr(inbox.decode(h.get("From")))
        frm = frm.lower()
        to = [a.lower() for _n, a in email.utils.getaddresses([str(h.get("To", "")), str(h.get("Cc", ""))])]
        subject = inbox.decode(h.get("Subject")).replace("\n", " ").strip()
        bulk = bool(h.get("List-Unsubscribe"))
        # The body is opened only for a mail that passed on its headers.
        if not sort_out(frm, to, subject, bulk, "", addrs, domains, subjects):
            continue
        ok, raw = box.fetch(n, "(BODY.PEEK[])")
        body = inbox.body_of(email.message_from_bytes(raw[0][1])) if ok == "OK" and raw and raw[0] else ""
        t = inbox.aware(h.get("Date", ""))
        got.append({"id": " ".join((h.get("Message-ID") or "").split()) or "%s %s" % (frm, h.get("Date")),
                    "from": frm, "name": name, "subject": subject, "date": t.date().isoformat() if t else "",
                    "kind": sort_out(frm, to, subject, bulk, body, addrs, domains, subjects),
                    "body": (body or "").strip()[:3000]})
    return got


def _load():
    try:
        with open(CACHE, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def mails(now=None, fresh=False, reader=read):
    """The list, at most an hour old. `first` is when we first saw each mail:
    that, and not its date, says whether he can have seen it on the page."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    kept = _load()
    if not fresh and kept.get("at") and 0 <= (now - datetime.datetime.fromisoformat(kept["at"])).total_seconds() < MAX_AGE_S:
        return kept["mails"]
    first = {m["id"]: m["first"] for m in kept.get("mails", [])}
    stamp = now.isoformat(timespec="seconds")
    got = [dict(m, first=first.get(m["id"], stamp)) for m in reader()]
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    tmp = "%s.%d" % (CACHE, os.getpid())
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump({"at": stamp, "mails": got}, fh, indent=1, ensure_ascii=False)
    os.replace(tmp, CACHE)
    return got


def ignored():
    try:
        with open(IGNORED, encoding="utf-8") as fh:
            return set(json.load(fh))
    except (OSError, ValueError):
        return set()


def ignore(address):
    """Hidde, 2026-12-24, on one sender: "negeren vanaf nu"."""
    os.makedirs(os.path.dirname(IGNORED), exist_ok=True)
    # Read before opening: "w" empties the file, so each new sender used to
    # wipe the ones before it (2026-12-27).
    keep = sorted(ignored() | {address.strip().lower()})
    with open(IGNORED, "w", encoding="utf-8") as fh:
        json.dump(keep, fh, indent=1)


def to_show(got, last_look):
    """What belongs on the page: a known sender until it leaves spam, a
    stranger until he has looked, never one he said to ignore."""
    no = ignored()
    got = [m for m in got if (m.get("from") or "").lower() not in no]
    return [m for m in got if m["kind"] == "known" or not last_look or m["first"][:19] > last_look[:19]]


def link(m):
    """The mail itself, in Gmail, where 'Not spam' is one click."""
    q = "in:spam rfc822msgid:" + m["id"].strip("<>") if m["id"].startswith("<") else "in:spam from:" + m["from"]
    return "https://mail.google.com/mail/?authuser=hidde@ancienttrees.app#search/" + urllib.parse.quote(q, safe="")


def digest_part(last_look, got=None):
    """(value, inner html, odd) for the row, or None when there is nothing."""
    show = to_show(mails() if got is None else got, last_look)
    if not show:
        return None
    good = [m for m in show if m["kind"] != "sales"]
    sales = [m for m in show if m["kind"] == "sales"]
    parts = []
    for m in sorted(good, key=lambda m: (m["kind"] != "known", m["date"])):
        parts.append('<details style="border-top:1px solid #eee;padding:8px 0"><summary style="cursor:pointer;'
                     'font-weight:600">%s: %s</summary><p style="color:#888">%s, %s%s</p><pre style="white-space:'
                     'pre-wrap;font:inherit;background:#f4f1ea;padding:10px 12px;border-radius:8px">%s</pre>'
                     '<p><a href="%s" target="_blank">Open it in Gmail and press Not spam</a></p></details>'
                     % (html.escape(m["name"] or m["from"]), html.escape(m["subject"] or "(no subject)"),
                        html.escape(m["from"]), m["date"],
                        ", somebody we wrote to" if m["kind"] == "known" else "",
                        html.escape(m["body"] or "(no text)"), html.escape(link(m), quote=True)))
    if sales:
        parts.append('<p style="color:#888">Reads as sales: %s</p>' % ", ".join(
            '<a href="%s" target="_blank">%s</a>' % (html.escape(link(m), quote=True), html.escape(m["name"] or m["from"]))
            for m in sales))
    value = str(len(good)) if good else "only sales, %d" % len(sales)
    return value, "".join(parts), bool(good)


def main():
    if "--ignore" in sys.argv:
        ignore(sys.argv[sys.argv.index("--ignore") + 1])
        import digest_state
        digest_state.changed("spam sender ignored")
        return 0
    got = mails(fresh=True)
    for m in got:
        print("%-7s %s  %s <%s>  %s" % (m["kind"], m["date"], m["name"], m["from"], m["subject"]))
    print("%d in spam worth a line" % len(got))
    return 0


if __name__ == "__main__":
    sys.exit(main())
