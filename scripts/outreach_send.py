#!/usr/bin/env python3
"""Send an approved outreach batch, with the guardrails in code.

The model, approved by Hidde 2026-08-08 ("bovenstaande mail strategie klinkt
ook goed"): the machine writes, addresses, sends and logs; Hidde authorises
per batch after reading the texts. This script is the sending half, and its
guardrails are not etiquette but code:

- DRY RUN by default. --send actually sends, and only works when the batch
  file's status is "approved_by_hidde" (he flips it, or says so in session).
- An address on the do-not-contact list is refused, always, and that beats
  every other rule here including a deliberate second batch. Added 2026-08-16:
  batches 003 and 004 closed with "if you would rather not hear from me again,
  just say so", and nothing in the machine could honour it. The list lives in
  data/outreach-sent.json and takes whole domains as "@example.org".
- An address that was ever mailed before is refused (data/outreach-sent.json),
  so nobody is double-mailed by a re-run or a second session. THIS GUARD IS
  ONLY AS GOOD AS THAT FILE, and on 2026-08-16 it was not good enough: the two
  licence asks Hidde sent by hand on 2026-08-08 lived in drafts/OUTREACH.md's
  markdown table, which no script reads, so a batch built that morning put the
  Woodland Trust back on the list eight days after his first ask. He spotted it,
  the script did not. Anything sent by hand goes in outreach-sent.json too.
- A daily cap, raised 10 -> 40 on 2026-08-09 and 40 -> 50 on 2026-08-16, both
  by Hidde ("we mogen zoveel
  mensen mailen als we zelf bedenken dat goed is"). It stays a number rather
  than becoming unlimited for one reason that is not caution: this sends from
  his own mailbox, and a burst of cold mail that bounces or gets marked as
  spam damages the domain's sending reputation, after which his OWN mail
  (waitlist, replies, anything he writes later) starts landing in spam
  folders. That is slow to undo and invisible until it has happened. Forty a
  day from a young domain is already assertive; the cap's job is to stop a
  bug from blasting the same list fifty times, not to stop him.
- A mail with an empty "to" is skipped with a warning, never guessed.
- Every send is appended to data/outreach-sent.json AND printed for the
  OUTREACH.md log. A repeat send records its `resend_reason` there too, so the
  log answers "why did this address get two mails" without anybody guessing.

Credentials come from the environment, set up once by Hidde (his mailbox,
his app password; the machine never stores them):
  OUTREACH_SMTP_HOST  e.g. smtp.gmail.com
  OUTREACH_SMTP_PORT  e.g. 587
  OUTREACH_SMTP_USER  the account that authenticates
  OUTREACH_SMTP_PASS  an app password, never his real one
  OUTREACH_FROM       e.g. "Hidde, Ancient Trees <info@ancienttrees.app>"
                      info@ is the only address that exists on the domain
                      (Google Workspace since 2026-11-23); press@ and
                      hello@ bounce, so a reply to one of those is lost.
                      Gmail only sends AS an address it has verified under
                      "Send mail as", so this stays the Gmail address until
                      Hidde does that once.

Usage:
  python3 scripts/outreach_send.py drafts/batches/batch-001-nl-regio.json
  python3 scripts/outreach_send.py drafts/batches/batch-001-nl-regio.json --send
"""
import datetime
import json
import os
import re
import smtplib

import mail_brake
import mailer
import send_log
import sys
from email.message import EmailMessage
from email.utils import formataddr, parseaddr
from html import escape


def html_twin(body):
    """The plain body as minimal HTML: escaped, links as anchors, line breaks kept."""
    out = []
    for part in re.split(r"(https?://\S+)", body):
        if re.match(r"https?://", part):
            url = part.rstrip(".,;:!?)")
            tail = part[len(url):]
            out.append(f'<a href="{escape(url)}">{escape(url)}</a>{escape(tail)}')
        else:
            out.append(escape(part))
    return ("<div style=\"font-family:sans-serif;font-size:14px\">"
            + "".join(out).replace("\n", "<br>\n") + "</div>")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SENT_PATH = os.path.join(ROOT, "data", "outreach-sent.json")
# 50 -> 100 on 2026-11-18 (Hidde: "verhoog maximum", the day the Guardian press
# round and its Gmail retries filled 50 by lunch). 100 -> 500 on 2026-12-12
# (Hidde: "Ja, naar 500", the Android launch wave of 400 held at 49; Resend
# Pro has no daily cap and the mail brake reads bounces and complaints).
DAILY_CAP = int(os.environ.get("OUTREACH_DAILY_CAP", "500"))


def load_sent():
    try:
        return json.load(open(SENT_PATH))
    except Exception:
        return {"note": "Every outreach mail ever sent by the machine, so no "
                        "address is ever mailed twice without a human deciding "
                        "to. Appended by scripts/outreach_send.py.",
                "sent": []}


# NO NEW PRESS MAIL OVER CHRISTMAS (Hidde, 2026-12-17: "ja hou de persmails stil
# tot 5 januari"): desks are closing the year, and a first mail to a journalist
# goes out once. Holds every first press mail, approved or not; a reply in a
# thread still goes. The date passes by itself; moving it is Hidde's.
PRESS_QUIET_UNTIL = "2027-01-05"


def press_is_quiet(batch, today):
    """True when this is a press batch and the quiet weeks are not over."""
    if today >= PRESS_QUIET_UNTIL:
        return False
    # One list he lets out by name, with his words in it (Hidde, 2026-12-18,
    # the Japanese desks on 22 December: "Ja, dinsdag"). The pause stays for
    # every other press list.
    if (batch.get("press_quiet_ok") or "").strip():
        return False
    mails = batch.get("mails") or []
    return (str(batch.get("batch") or "").startswith("press")
            or any(m.get("group") == "press" and not m.get("in_reply_to") for m in mails))


def why_held(batch, now=None):
    """Every reason this batch would not go out at `now`, [] when it would.

    ONE LIST OF GATES, read by the send, its dry run and outreach_continue.py
    --at (2026-12-18). 71 approved Japanese mails were promised for the night
    and refused by the press pause: the dry run skipped that gate, so it read
    as fine. A gate that can refuse a whole batch is added here, never only in
    main()."""
    from zoneinfo import ZoneInfo
    now = now or datetime.datetime.now(datetime.timezone.utc)
    local = now.astimezone(ZoneInfo(batch.get("tz") or "Europe/Amsterdam"))
    day = local.date().isoformat()
    why = []
    if press_is_quiet(batch, day):
        why.append(f"no new press mail before {PRESS_QUIET_UNTIL} (Hidde, 2026-12-17)")
    # The biggest names never go out as a list: Hidde and a session do them one
    # by one, each in a batch of its own (Hidde, 2026-12-24: "laten we de grote
    # grote vissen niet in een batch versturen maar tegen de tijd samen benaderen").
    if batch.get("together"):
        why.append("the biggest names go one by one, together with Hidde (2026-12-24)")
    # A list may carry its own reason to wait, which an approval does not lift:
    # first used for Korean papers whose site says no addresses may be collected
    # by a program (2026-12-24). Take the field out only once that is settled.
    if batch.get("held_because"):
        why.append(batch["held_because"])
    start = batch.get("send_from")
    if start and day < start:
        why.append(f"this list goes out from {start}, its own time zone")
    if batch.get("status") != "approved_by_hidde":
        why.append(f"batch status is {batch.get('status')!r}, sending needs "
                   f"'approved_by_hidde': Hidde reads the texts, then the status flips")
    return why


def dead_links(batch):
    """{link: why} for the links to our own site in this batch's mails that do
    not open (scripts/press_links.py). Asked at the moment of sending: a page
    that existed when a list was written can be gone when it goes out (715
    January press mails, 2026-12-28)."""
    import press_links
    return press_links.dead([m.get("body") or "" for m in batch.get("mails") or []])


def links_that_fail(mail, gone):
    """The links of one mail that `gone` (dead_links) names, as one line, or ''."""
    import press_links
    return "; ".join("%s %s" % (l, gone[l])
                     for l in sorted(set(press_links.links(mail.get("body")))) if l in gone)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    batch_path = sys.argv[1]
    really = "--send" in sys.argv
    # The log lives in Supabase since 2026-10-06 (scripts/private_store.py).
    # A session on the Mac merges and fetches it first, so a send made by a
    # night run an hour ago is in the never-mail-twice check; a run in CI has
    # already pulled. If that fails, nothing is sent.
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import private_store
    if really and not os.environ.get("CI") and private_store.migrated():
        private_store.sync()
    batch = json.load(open(batch_path))
    sent_log = load_sent()
    today = datetime.date.today().isoformat()
    # THE CAP IS FOR OUTREACH ONLY (Hidde, 2026-11-15: "de limiet moet niet
    # staan voor interne mails alleen voor outreach"). The log also holds
    # replies to readers, congratulations, ambassador answers and what Hidde
    # sent by hand; on the Guardian day those filled the 50 by themselves and
    # held fourteen reader replies. Counted: first-contact mails this script
    # sent today (`via`, from 2026-11-15), never a reply in a thread.
    sent_today = sum(1 for s in sent_log["sent"]
                     if s["date"] == today and s.get("via") == "outreach_send"
                     and not s.get("in_reply_to"))
    # A batch may carry its own day cap, only with Hidde's words beside it
    # (`daily_cap_ok`), as the brake's week-complaint lift does (Hidde,
    # 2026-12-13, the Android wave 3 of 1,872: "gewoon gaan?").
    day_cap = DAILY_CAP
    if batch.get("daily_cap") and batch.get("daily_cap_ok"):
        day_cap = int(batch["daily_cap"])
    already = {mailer.plain(s["to"]) for s in sent_log["sent"]}
    dnc = {a.lower().strip() for a in sent_log.get("do_not_contact", [])}
    dnc |= {mailer.plain(a) for a in dnc if not a.startswith("@")}


    held = why_held(batch)
    for reason in held:
        print(f"{'REFUSED' if really else 'WOULD NOT GO NOW'}: {reason}. "
              f"The batch stays as it is.")
    if really and held:
        return 1

    creds = {k: os.environ.get(f"OUTREACH_{k}") for k in
             ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS", "FROM")}
    if really and not all(creds.values()):
        missing = [k for k, v in creds.items() if not v]
        print(f"REFUSED: missing environment: {', '.join('OUTREACH_' + m for m in missing)}")
        return 1

    # NOTHING GOES OUT UNDER HIS PERSONAL ADDRESS (Hidde, 2026-09-03: "ik wil
    # nooit meer burgmans.hidde ergens zien"). PRINCIPLES.md #10 has said since
    # July that contact runs through a brand address, and until today the
    # domain had no mailbox, so every outreach mail carried his private Gmail
    # into a stranger's address book. info@ancienttrees.app receives as of
    # 2026-09-03, so the excuse is gone and this is a refusal rather than a
    # note. Deliberately checked against the DOMAIN and not one address, so a
    # second alias needs no edit here.
    #
    # What this cannot see: Gmail silently rewrites From to the account it
    # authenticated as, unless that alias is verified under "Send mail as".
    # So a green run here is not proof; the proof is one delivered mail read
    # back, which is why the first batch after a From change gets looked at.
    if really:
        # Read the RAW string rather than trusting parseaddr, because the
        # value that was live when this was written, a display name reading
        # "Hidde, Ancient Trees" followed by a bare Gmail address, has an
        # unquoted comma in that display name and parseaddr returns nothing
        # at all for it. (The address itself is not written out here: the
        # qa check further down refuses any file that carries it.) It still fails
        # shut, which is the right direction, but it printed an empty address
        # back and made the refusal unreadable. Every address in the string
        # has to be on the domain, so a stray second one cannot slip past.
        found = re.findall(r"[\w.+-]+@[\w.-]+", creds["FROM"] or "")
        addr = ", ".join(found) or (creds["FROM"] or "").strip()
        if not found or not all(a.lower().endswith("@ancienttrees.app")
                                for a in found):
            print(f"REFUSED: OUTREACH_FROM is {addr!r}. Outreach goes out from "
                  f"the domain, never a personal address. Fix the FROM line in "
                  f"~/.ancienttrees-mail.env, and check that Gmail has that "
                  f"alias verified under Settings, Accounts, 'Send mail as', "
                  f"or it will rewrite the From back without telling anyone.")
            return 1

    server = None
    results = []
    # A batch may carry `brake_week_complaints_ok` (Hidde's words): the
    # seven-day complaint share no longer holds it, every other stop does
    # (a complaint or 3 bounces on this run's own mail, the week's bounces).
    brake = mail_brake.Brake(week_complaints_ok=bool(batch.get("brake_week_complaints_ok")))
    gone = dead_links(batch)
    routes_full = None  # set when a send found no route left: the rest waits
    for m in batch["mails"]:
        to = (m.get("to") or "").strip()
        label = m.get("outlet", to or "?")
        if not to or "@" not in parseaddr(to)[1]:
            results.append(f"SKIP  {label}: no verified address, never guessed")
            continue
        # A BATCH NEVER SENDS TO THE SAME ADDRESS TWICE, EVEN WITH A
        # resend_reason (found 2026-09-04: re-running batch-010-app-launch
        # on a second day re-sent its own first 46 addresses, because
        # resend_reason justifies writing again from a DIFFERENT batch and
        # was never meant to permit a batch re-sending itself to whoever it
        # already reached in an earlier invocation of the same file). This
        # check is unconditional and comes before the resend_reason logic
        # below on purpose.
        this_batch = batch.get("batch")
        if this_batch and any((s2.get("to") or "").lower() == to.lower()
                               and s2.get("batch") == this_batch
                               for s2 in sent_log["sent"]):
            results.append(f"SKIP  {label}: {to} was already sent THIS batch "
                            f"({this_batch}); re-running a multi-day batch "
                            f"never repeats within itself")
            continue
        # ONE ANSWER PER MESSAGE (2026-10-09). A reply carries the
        # Message-ID it answers; if that message was already answered from any
        # batch, this is a duplicate, whatever its resend_reason says. Found
        # when a thank-you to BUND Leipzig, moved into its own batch and sent,
        # came back into the original batch through a merge and went a second
        # time: the resend_reason that let the first through let the copy
        # through too.
        # A deliberate second answer to the same message carries
        # `second_reply` (a sentence why), and still goes only once per batch.
        # Added 2026-11-24: Waste Magazine's article request of 11-20 sits in
        # the blocked Gmail, so the article could only answer their 10-27
        # message, which our 11-19 reply had already answered.
        irt = " ".join((m.get("in_reply_to") or "").split())
        same_batch = any((s2.get("to") or "").lower() == to.lower()
                         and s2.get("batch") == batch.get("batch")
                         for s2 in sent_log["sent"])
        second_ok = len((m.get("second_reply") or "").split()) >= 5 and not same_batch
        if irt and not second_ok and any((s2.get("to") or "").lower() == to.lower()
                       and s2.get("in_reply_to") == irt
                       for s2 in sent_log["sent"]):
            results.append(f"SKIP  {label}: {to}, that message was already "
                           f"answered; one reply per message")
            continue
        # NEVER THE SAME ADDRESS TWICE UNLESS SOMEBODY MEANT IT (Hidde,
        # 2026-08-16). The refusal is the default and always was; what was
        # missing is the door, so a deliberate follow-up used to be silently
        # skipped like an accident. A mail may carry `resend_reason`, a
        # sentence saying why this address is being written to again. It has
        # to be a real sentence: a bare "yes" or "follow-up" is refused,
        # because the point is that somebody thought about it rather than
        # typed past a guard. The reason is stored with the send, so the log
        # says why every repeat happened.
        if mailer.plain(to) in already:
            why = (m.get("resend_reason") or "").strip()
            if len(why.split()) < 5:
                prior = next((s2.get("date") for s2 in reversed(sent_log["sent"])
                              if mailer.plain(s2.get("to")) == mailer.plain(to)), "?")
                results.append(
                    f"SKIP  {label}: {to} was already mailed on {prior}. To write "
                    f"again on purpose, add a resend_reason of at least five "
                    f"words to that mail in the batch file.")
                continue
            results.append(f"REPEAT {label}: {to}, on purpose: {why}")
        # A WEEK'S REST, WHATEVER ROUTE MAILED THEM (Hidde, 2026-10-25, three
        # mails to one Porto contributor from three scripts). resend_reason
        # says why we write again at all; this asks whether ANY route already
        # wrote this week. A reply in their thread passes; anything else needs
        # `recent_ok`, a sentence of five words or more saying why it cannot wait.
        recent_ok = (m.get("recent_ok") or "").strip()
        prior = mailer.last_sent(to)
        if prior and not m.get("in_reply_to") and len(recent_ok.split()) < 5:
            results.append(
                f"SKIP  {label}: {to} already had a mail on {prior.get('date')} "
                f"({prior.get('batch') or prior.get('outlet')}). A week's rest across every "
                f"route; add recent_ok (five words or more) only if it cannot wait.")
            continue
        # The promise we made in writing, now enforced. Batches 003 and 004
        # closed with "if you would rather not hear from me again, just say
        # so", and until 2026-08-16 nothing in the machine could honour that:
        # an address that asked to be left alone was protected only by the
        # once-only rule, which expires the moment somebody writes a second
        # batch on purpose. An entry here is permanent and beats every other
        # rule in this file, including a deliberate re-send. Domains are
        # allowed ("@example.org") for an organisation that asks as a whole.
        if to.lower() in dnc or mailer.plain(to) in dnc or ("@" + to.lower().split("@")[-1]) in dnc:
            results.append(f"SKIP  {label}: {to} is on the do-not-contact list, "
                           f"which is never overridden")
            continue
        # A LINK THAT DOES NOT OPEN HOLDS THE MAIL, it never goes out with it
        # (2026-12-28). HOLD, not SKIP: repaired with press_links.py --fix, the
        # same batch sends it at the next round.
        broken = links_that_fail(m, gone)
        if broken:
            results.append(f"HOLD  {label}: dead link, {broken}. Repair with "
                           f"python3 scripts/press_links.py --fix {os.path.relpath(batch_path, ROOT)}")
            continue
        if sent_today >= day_cap and not m.get("in_reply_to"):
            results.append(f"HOLD  {label}: daily cap of {day_cap} reached, "
                           f"re-run tomorrow")
            continue
        if routes_full:
            results.append(f"HOLD  {label}: no mail route left today ({routes_full}), re-run tomorrow")
            continue
        # THE BRAKE (Hidde, 2026-11-24, "ok bouw rem"; scripts/mail_brake.py):
        # first mails go in steps, and too many bounces or any spam complaint
        # holds the rest, so Resend never suspends the account that also
        # carries the sign-in mail. A reply in a thread is never braked.
        if really and not m.get("in_reply_to"):
            braked = brake.check()
            if braked:
                results.append(f"HOLD  {label}: the mail brake stopped this batch ({braked})")
                continue
        if not really:
            _cc = (m.get("cc") or "").strip()
            results.append(f"DRY   {label}: would send {m['subject']!r} to {to}"
                           + (f" (cc {_cc})" if _cc else ""))
            continue
        # Long header lines allowed (RFC 5322's 998): an Outlook Message-ID runs
        # past 78 characters with no place to fold, and the default policy then
        # RFC2047-encoded In-Reply-To, which breaks threading (urban.brussels,
        # 2026-11-19).
        import email.policy
        msg = EmailMessage(policy=email.policy.default.clone(max_line_length=998))
        msg["From"] = creds["FROM"]
        msg["To"] = to
        # A reply often has to go to the people already in the thread. Added
        # 2026-09-24 for the answer to Hans Erik Lund, whose thread Peter
        # Hoffmann started by forwarding our question to him: sending only to
        # Lund would silently drop the man who made the introduction. A cc is
        # NOT a second recipient in the sense the guards care about, so it is
        # not logged as a send and not counted against the daily cap; it is a
        # copy of one mail. The do-not-contact list still applies to it, which
        # is the one way a cc could do harm.
        cc = [a.strip() for a in (m.get("cc") or "").split(",") if a.strip()]
        cc = [a for a in cc
              if a.lower() not in dnc
              and ("@" + a.lower().split("@")[-1]) not in dnc]
        if cc:
            msg["Cc"] = ", ".join(cc)
        msg["Subject"] = " ".join(m["subject"].split())  # a folded header copied from a reply carries newlines
        # A reply lands in the recipient's existing thread when it carries the
        # Message-ID it answers (2026-10-01, Hidde: "neem onze vorige berichten
        # even mee in je bericht we hebben veel gemaild").
        if m.get("in_reply_to"):
            msg["In-Reply-To"] = " ".join(m["in_reply_to"].split())
            msg["References"] = " ".join((m.get("references") or m["in_reply_to"]).split())
        msg.set_content(m["body"])
        # And an HTML twin with every link as a real anchor (2026-10-22: Katherine
        # Masiulanis could not open the Melbourne link from a plain-text mail
        # behind her work's Barracuda filter; Hidde: "past links differently so
        # we dont have the same problem again"). A plain-text link is only a
        # link if her mail program guesses it is one.
        msg.add_alternative(html_twin(m["body"]), subtype="html")
        # Files a mail promises ("attachments": [paths inside the repo]). Added
        # 2026-11-19: urban.brussels asked for our 35 Brussels trees as an xls.
        # A missing file stops the send rather than mailing "attached" with nothing.
        for path in m.get("attachments") or []:
            full = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), path)
            if not os.path.isfile(full):
                print(f"  REFUSED {to}: attachment {path} not found, nothing sent")
                raise SystemExit(1)
            import mimetypes
            ctype = mimetypes.guess_type(full)[0] or "application/octet-stream"
            main, sub = ctype.split("/", 1)
            with open(full, "rb") as fh:
                msg.add_attachment(fh.read(), maintype=main, subtype=sub,
                                   filename=os.path.basename(full))
        if server is None:
            # A batch to people who asked to hear from us (the waitlist, testers)
            # says "kind": "expected" and goes through Gmail, so it never eats
            # Resend's 100 a day (2026-11-19: the Android invitation to 100
            # waitlist addresses went as FIRST and filled Resend by 09:36;
            # Hidde: "dit wilde we dus niet"). Default stays FIRST: signed.
            kind = mailer.EXPECTED if batch.get("kind") == mailer.EXPECTED else mailer.FIRST
            # Every batch goes through Resend only, never a Google mailbox
            # (CLAUDE.md mail route rule; mailer google=False).
            server = mailer.connect(creds, timeout=30, kind=kind,
                                    resend_left=mailer.resend_left_for_strangers(sent_log, today),
                                    google=False)
        # A ROUTE THAT IS FULL STOPS THE BATCH (2026-11-20): Gmail's daily
        # limit mid-batch used to crash the run, or spill the rest onto Resend's
        # sign-in reserve. Now this mail and the rest wait for another day.
        if m.get("repeat_ok"):
            msg["X-Repeat-Ok"] = "1"
        try:
            route = server.send_message(msg, recent_ok=recent_ok or None)
        except mailer.SentByAnotherRun as e:
            print(f"  SKIP  {to}: {e}")
            continue
        except smtplib.SMTPRecipientsRefused as e:
            # A malformed or unknown address (2026-12-13, "...@gmaj"): skip it,
            # the rest of the batch goes on.
            results.append(f"SKIP  {label}: {to} refused as an address ({str(e)[:100]})")
            continue
        except (mailer.ReserveKept, smtplib.SMTPResponseException,
                smtplib.SMTPServerDisconnected) as e:
            routes_full = f"{type(e).__name__}: {str(e)[:100]}"
            results.append(f"HOLD  {label}: no mail route left today ({routes_full}), re-run tomorrow")
            continue
        if not m.get("in_reply_to"):
            sent_today += 1
            brake.sent(to)
        record = {"date": today, "to": to, "outlet": label,
                  "subject": m["subject"], "batch": batch.get("batch"),
                  "via": "outreach_send", "route": route}
        if (m.get("resend_reason") or "").strip():
            record["resend_reason"] = m["resend_reason"].strip()
        if m.get("in_reply_to"):
            record["in_reply_to"] = " ".join(m["in_reply_to"].split())
        # On the log as it is NOW, never the copy read at the start (2027-01-02:
        # a second session's send took this row out); the copy is renewed too.
        sent_log = send_log.add(record, SENT_PATH)
        results.append(f"SENT  {label}: {to}")
    if server:
        server.quit()
    print(f"batch {batch.get('batch')} ({'SEND' if really else 'dry run'}):")
    for r in results:
        print(" ", r)
    if really:
        after = brake.last_look()
        if after:
            print(f"\nMAIL BRAKE: {after}. Send no more batches until it is looked at "
                  f"(python3 scripts/mail_brake.py).")
        elif not brake.key:
            print(f"\nmail brake: blind (no RESEND_READ_KEY), at most "
                  f"{mail_brake.BLIND_CAP} first mails per run.")
    if really and any(r.startswith("SENT") for r in results):
        print("\nAdd the sends to OUTREACH.md's log table, and commit "
              "data/outreach-sent.json in the same commit.")
    return 0


if __name__ == "__main__":
    code = main()
    if "--send" in sys.argv and not os.environ.get("CI"):
        import private_store
        if private_store.migrated():
            private_store.push()
        import digest_state  # a sent mail leaves "ready for you" at once (2026-12-22)
        digest_state.changed("mail sent")
    sys.exit(code)
