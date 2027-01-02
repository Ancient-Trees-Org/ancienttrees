#!/usr/bin/env python3
"""Read the replies to our own outreach out of Hidde's mailbox, and nothing else.

Hidde, 2026-08-22: "ik krijg echt veel reacties het liefst hoef ik ze niet
allemaal door te geven en lees je ze zelf en hou je bij wat werkt en niet."
So this exists to take the forwarding out of his day. It is his personal
mailbox, so the point of this script is not what it can fetch but what it
refuses to look at.

THE FILTER, and it is the whole design:

- Read-only. The mailbox is selected with readonly=True, so nothing is marked
  read, moved or deleted. This script cannot write to his mail account, and it
  never sends: sending stays scripts/outreach_send.py, which needs his word.
- Only senders we wrote to first, or mail to the project's own address
  (info@ancienttrees.app) or naming Ancient Trees in the subject. A message is
  opened only when its From address, or its From domain, appears in
  data/outreach-sent.json, or one of those two holds. Everything
  else is counted and skipped without its subject or body ever being read.
  A stranger's mail, a bank, a friend: never opened.
- Only since the first batch (2026-08-08). Nothing older is fetched at all.
- --list prints senders and subjects only, no bodies, so the filter can be
  checked before anything personal is read. Run that first.

Usage:
  source ~/.ancienttrees-mail.env
  python3 scripts/outreach_inbox.py --list        # who replied, subjects only
  python3 scripts/outreach_inbox.py --read        # bodies of matched threads
  python3 scripts/outreach_inbox.py --read --since 2026-08-20

Credentials: the same ones the sender already uses (OUTREACH_SMTP_USER and
OUTREACH_SMTP_PASS). A Gmail app password works for IMAP unchanged, so this
adds no new secret. IMAP host defaults to imap.gmail.com and can be overridden
with OUTREACH_IMAP_HOST.
"""
import email
import email.utils
import imaplib
import json
import os
import re
import sys
from email.header import decode_header, make_header

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from imap_folders import folder  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIRST_BATCH = "2026-08-08"
SPAM = '"[Gmail]/Spam"'                      # the space needs the quotes
BOXES = ("INBOX", SPAM)


def strip_prefixes(subject):
    """Lower-cased subject without any run of reply and forward prefixes.

    Repeats until none is left, in any order: Harald von der Stein's
    "Fw: Fwd: Welcher Baum in Köln fehlt uns noch?" (2026-10-20, a reply
    forwarded on by Dr. Bauer) kept its "fwd:" under a single pass, so it
    never matched our subject and Hidde had to name it himself."""
    t = subject.strip().lower()
    while True:
        for p in ("re:", "fwd:", "fw:", "aw:", "antw:", "wg:", "r:"):
            if t.startswith(p):
                t = t[len(p):].strip()
                break
        else:
            return t


def our_subjects():
    """The subjects we sent, normalised. A reply keeps them behind "Re:".

    Added 2026-08-23, and it closes the hole that mattered most. Hanna Hirsch,
    chair of Bomenstichting Amsterdam, answered from [address removed], a
    private address at a free-mail host. The sender filter excludes free-mail
    domains on purpose, so that mail was never opened and the most useful
    reply this project has had was invisible to the reader. Hidde spotted it:
    "volgens mij is er een mail vanuit amsterdam waarop niet geantwoord is."

    Matching the SUBJECT is the fix and it is not a widening of what gets
    read: a message only qualifies if its subject is one WE wrote, or carries
    the domain name of the site. A private mail about anything else still
    stays shut."""
    d = json.load(open(os.path.join(ROOT, "data", "outreach-sent.json")))
    out = set()
    for s2 in d["sent"]:
        t = strip_prefixes(s2.get("subject") or "")
        if len(t) > 12:
            out.add(t)
    return out


def allowed_senders():
    """Addresses we mailed, and their domains. Nothing else is ever opened."""
    d = json.load(open(os.path.join(ROOT, "data", "outreach-sent.json")))
    addrs = {s["to"].lower().strip() for s in d["sent"]}
    domains = {a.split("@")[-1] for a in addrs}
    # Personal replies often come from a colleague at the same organisation, so
    # the organisation's domain is allowed as well as the exact address. FREE
    # MAIL IS NOT, and this is the correction that matters: we have written to
    # a handful of gmail addresses, so the first version of this rule made
    # gmail.com an allowed domain and put every private message in his inbox
    # inside the filter. A free-mail sender must match the exact address we
    # wrote to, never the domain.
    FREEMAIL = {"gmail.com", "googlemail.com", "hotmail.com", "hotmail.nl",
                "outlook.com", "live.nl", "live.com", "yahoo.com", "yahoo.fr",
                "icloud.com", "me.com", "gmx.de", "gmx.net", "web.de",
                "protonmail.com", "proton.me", "seznam.cz", "xs4all.nl",
                "ziggo.nl", "kpnmail.nl", "planet.nl", "telenet.be", "sapo.pt",
                "libero.it", "alice.it", "wanadoo.fr", "orange.fr", "free.fr"}
    domains -= FREEMAIL
    return addrs, domains, FREEMAIL


def aware(date):
    """A mail Date header as a timezone-aware datetime, or None.

    Some spam carries a Date with no zone ("-0000" parses naive), and one
    naive time among aware ones crashed the answered/owed comparison
    (2026-11-19, the first run that read Spam). Naive is taken as UTC."""
    import datetime
    try:
        t = email.utils.parsedate_to_datetime(date) if date else None
    except (TypeError, ValueError):
        return None
    if t and t.tzinfo is None:
        t = t.replace(tzinfo=datetime.timezone.utc)
    return t


def decode(s):
    try:
        return str(make_header(decode_header(s or "")))
    except Exception:
        return s or ""


def attachment_names(msg):
    """The file names hanging off a message.

    Added 2026-09-03, because a reply arrived whose entire body was "Se
    vedlegg". Oslo kommune answers by formal letter: the mail carries two
    words and a PDF, and the PDF held the answer plus three photographs of
    Birkelunden we had asked for. Printing the body alone said nothing at
    all, and a public agency writing that way is normal rather than rare."""
    out = []
    if not msg.is_multipart():
        return out
    for n, part in enumerate(msg.walk()):
        fn = part_name(part, n)
        if fn:
            out.append(fn)
    return out


def part_name(part, n):
    """A part's file name, or one made up for an inline image that has none.

    Added 2026-11-04: Catriona Bruce (Cramond) sent three photographs from an
    iPhone, one per mail, each an image with no file name in a mail with no
    plain text. The reader saw an empty mail and kept nothing."""
    fn = part.get_filename()
    if fn:
        return decode(fn)
    ctype = part.get_content_type()
    if ctype.startswith("image/"):
        return f"inline-{n}.{ctype.split('/')[1].replace('jpeg', 'jpg')}"
    return None


SERVICE_LOCAL = ("noreply", "no-reply", "no_reply", "donotreply", "do-not-reply", "do_not_reply",
                 "notifications", "notify", "invoice", "security", "support", "welcome", "sales",
                 "stories-recap", "aanmeldservice", "developer", "appleid", "leserservice", "service",
                 "mailer-daemon", "postmaster")
SERVICE_DOMAINS = ("apple.com", "anthropic.com", "stripe.com", "transip.nl", "supabase.com",
                   "resend.com", "posthog.com", "linkedin.com", "lastpass.com", "instagram.com",
                   "vandebron.nl", "gaslicht.com", "odido.nl", "github.com", "google.com",
                   "cloudflare.com", "ahrefs.com")


def text_of(part):
    """A part's text in its own charset, or utf-8 then latin-1 when Python does
    not know that charset (the East Hampton Star wrote in ansi_x3.110-1983 and
    the mail was printed as unreadable for two weeks; scripts/test_answers_newest.py)."""
    raw = part.get_payload(decode=True) or b""
    for cs in (part.get_content_charset(), "utf-8", "latin-1"):
        if not cs:
            continue
        try:
            return raw.decode(cs, "strict" if cs == "utf-8" else "replace")
        except (LookupError, UnicodeDecodeError):
            continue
    return raw.decode("latin-1", "replace")


def answers_newest(newest_mid, irt, refs=""):
    """A reply of ours that names the message it answers counts only when that
    is their newest mail; one that names nothing keeps the subject rule
    (Waste Magazine, 2026-11-29; scripts/test_answers_newest.py)."""
    named = " ".join(x for x in (irt, refs) if x)
    if not named.strip() or not newest_mid:
        return True
    return newest_mid in named


def is_person(frm):
    """A mail from a person, whose attachments we keep (2026-12-11), not a service's."""
    local, _, domain = (frm or "").lower().partition("@")
    if not domain:
        return False
    if any(local.startswith(s) or local.split("+")[0] == s for s in SERVICE_LOCAL):
        return False
    return not any(domain == d or domain.endswith("." + d) for d in SERVICE_DOMAINS)


def photo_links(text):
    """Share links to photographs in a mail's text (Drive, iCloud, Dropbox, ...).

    Added 2026-12-11: the Union Ridge trustee sent his photos as Google Drive
    links, three of them behind a sign-in, and no list anywhere said they were
    still owed."""
    from mail_photos import LINK_HOSTS
    found = []
    for u in re.findall(r"https?://[^\s<>\"')\]]+", text or ""):
        u = u.rstrip(".,;")
        if any(h in u for h in LINK_HOSTS) and u not in found:
            found.append(u)
    return found


def record_links(links, frm, date, subj):
    """Append new photo links to out/mail-photos/_links.jsonl (out/ is never committed)."""
    import datetime as _dt
    from mail_photos import LINKS
    os.makedirs(LINKS.parent, exist_ok=True)
    have = set()
    if LINKS.exists():
        for line in LINKS.read_text(encoding="utf-8").splitlines():
            if line.strip():
                have.add(json.loads(line)["url"])
    with open(LINKS, "a", encoding="utf-8") as f:
        for u in links:
            if u in have:
                continue
            try:
                seen = email.utils.parsedate_to_datetime(date).replace(tzinfo=None).isoformat()
            except Exception:
                seen = _dt.datetime.now().isoformat()
            f.write(json.dumps({"url": u, "folder": frm.split("@")[0], "seen": seen,
                                "subject": subj[:80]}) + "\n")


def save_attachments(msg, folder, date):
    """Write a matched sender's attachments to out/mail-photos/<sender>/.

    Added 2026-10-24: James Kearney (UNLV grounds) sent three photographs of
    campus trees, and this reader could only print their names. Only for the
    one address named with --save-from, which must already pass the sender
    filter; out/ is not committed, so nobody's files reach the public repo."""
    os.makedirs(folder, exist_ok=True)
    # To the second, and never over an earlier file: a phone names every
    # photograph image0.jpeg, so two mails a minute apart wrote one file
    # (Catriona Bruce, 2026-11-04).
    stamp = (email.utils.parsedate_to_datetime(date).strftime("%Y%m%d-%H%M%S") if date else "undated")
    out = []
    for n, part in enumerate(msg.walk()):
        fn = part_name(part, n)
        data = part.get_payload(decode=True) if fn else None
        if not data:
            continue
        safe = "".join(c if c.isalnum() or c in ".-_" else "_" for c in fn)
        path = os.path.join(folder, f"{stamp}-{safe}")
        # The same mail read again writes nothing new (since 2026-12-11 every
        # read saves, so a second read must not make a "-2" copy).
        if os.path.exists(path) and open(path, "rb").read() == data:
            out.append(path)
            continue
        k = 2
        while os.path.exists(path):
            stem, ext = os.path.splitext(os.path.join(folder, f"{stamp}-{safe}"))
            path = f"{stem}-{k}{ext}"
            k += 1
        with open(path, "wb") as f:
            f.write(data)
        out.append(path)
    return out


def html_to_text(src):
    """Readable text from an HTML mail part (2026-11-27: a reader's reply on
    the Madrid eucalyptus came as HTML only and reached the digest as
    "(no plain-text part)")."""
    import html as _html
    s = re.sub(r"(?is)<(script|style|head)[^>]*>.*?</\1>", " ", src)
    s = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h\d|blockquote)>", "\n", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = _html.unescape(s).replace("\xa0", " ")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n\s*\n+", "\n\n", s)
    return "\n".join(line.strip() for line in s.splitlines()).strip()


def body_of(msg, limit=4000):
    if msg.is_multipart():
        html_part = None
        for part in msg.walk():
            kind = part.get_content_type()
            if kind == "text/plain":
                try:
                    return text_of(part)[:limit]
                except Exception:
                    continue
            if kind == "text/html" and html_part is None:
                html_part = part
        if html_part is not None:
            try:
                return html_to_text(text_of(html_part))[:limit]
            except Exception:
                pass
        return "(no plain-text part)"
    try:
        text = text_of(msg)
        if msg.get_content_type() == "text/html":
            text = html_to_text(text)
        return text[:limit]
    except Exception:
        return "(unreadable)"


def sync_sent(answered):
    """Write the mails Hidde sent BY HAND into data/outreach-sent.json.

    Hidde, 2026-09-24: "weet je zeker dat we hem nooit geantwoord hebben." We
    had. A draft file had carried "not sent yet" for two weeks because it
    checked outreach-sent.json, which only records what scripts/outreach_send.py
    sends. He answers plenty of people himself, straight from Gmail, and none of
    that ever reached the log. So every later draft, and mailcheck's own ASKING
    TWICE check, were reasoning from a file that knew half the story.

    The fix is the data rather than another instruction: this writes what the
    mailbox already proves. It reads HEADERS only, never a body, which is the
    same boundary the rest of this script keeps.

    Run it with --list --sync. It is additive and never rewrites a row.
    """
    log_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            "data", "outreach-sent.json")
    try:
        with open(log_path, encoding="utf-8") as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        print("(outreach-sent.json unreadable, nothing synced)")
        return
    rows = doc.setdefault("sent", [])
    seen = {((r.get("to") or "").lower(), (r.get("date") or "")[:10])
            for r in rows if isinstance(r, dict)}
    new = []
    for to, (when, subj) in sorted(answered.items(), key=lambda kv: kv[1][0]):
        key = (to, when.strftime("%Y-%m-%d"))
        if key in seen:
            continue
        new.append({"date": when.strftime("%Y-%m-%d"), "to": to,
                    "outlet": "reply", "subject": subj,
                    "batch": "sent by hand from Gmail, recorded by outreach_inbox --sync"})
        seen.add(key)
    added = len(new)
    if new:
        import send_log
        rows = send_log.update(lambda d: d.setdefault("sent", []).extend(new), log_path)["sent"]
    print(f"--sync: {added} hand-sent repl{'y' if added == 1 else 'ies'} written "
          f"into data/outreach-sent.json ({len(rows)} rows now)")


def main():
    read_bodies = "--read" in sys.argv
    save_from, save_dir = None, None
    if "--save-from" in sys.argv:
        save_from = sys.argv[sys.argv.index("--save-from") + 1].lower()
        save_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                "out", "mail-photos", save_from.split("@")[0])
    # --from <address>: only that sender's mails, with their Message-ID, so a
    # reply can go in their thread (in_reply_to) without reading everyone's.
    only_from = None
    if "--from" in sys.argv:
        only_from = sys.argv[sys.argv.index("--from") + 1].lower()
    since = FIRST_BATCH
    if "--since" in sys.argv:
        since = sys.argv[sys.argv.index("--since") + 1]
    user = os.environ.get("OUTREACH_SMTP_USER")
    pw = os.environ.get("OUTREACH_SMTP_PASS")
    host = os.environ.get("OUTREACH_IMAP_HOST", "imap.gmail.com")
    if not (user and pw):
        print("REFUSED: source ~/.ancienttrees-mail.env first "
              "(OUTREACH_SMTP_USER / OUTREACH_SMTP_PASS).")
        return 1

    addrs, domains, FREEMAIL_SEEN = allowed_senders()
    SUBJECTS = our_subjects()
    import google_gate  # the one door to Google, with its ceiling
    d = google_gate.mailbox()
    y, m, dd = since.split("-")
    month = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
             "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(m) - 1]
    # INBOX AND SPAM. Added 2026-11-19: Boomzorg's editor asked for an
    # interview on 11-02 and again on 11-12, and both mails sat in Gmail's
    # Spam, as did 30 other replies from people we wrote to (Londonist, the
    # Irish Wildlife Trust, Biorama...). Mail to info@ then reached Gmail through
    # ImprovMX's forwarding, which Gmail trusts less (Workspace since 2026-11-23). This reader looked at
    # INBOX only, so nobody saw them, and Gmail deletes spam after 30 days.
    # The same sender filter applies in both folders; still readonly.
    ids = []
    for box in BOXES:
        if d.select(folder(d, box), readonly=True)[0] != "OK":   # readonly: cannot change his mail
            print(f"({box} not readable)")
            continue
        ok, data = d.search(None, f'(SINCE {int(dd)}-{month}-{y})')
        ids += [(box, n) for n in data[0].split()]
    matched, skipped, bounces = [], 0, []
    current = None
    for i in ids:
        if i[0] != current:
            d.select(folder(d, i[0]), readonly=True)
            current = i[0]
        ok, hdr = d.fetch(i[1], "(BODY.PEEK[HEADER.FIELDS (FROM TO CC DATE SUBJECT MESSAGE-ID)])")
        if ok != "OK" or not hdr or not hdr[0]:
            continue
        h = email.message_from_bytes(hdr[0][1])
        frm = email.utils.parseaddr(h.get("From", ""))[1].lower()
        subj_peek = decode(h.get("Subject"))
        subj_norm = strip_prefixes(subj_peek)
        # BOUNCES. A dead address answers from mailer-daemon, never from the
        # address we wrote to, so the sender filter above hid every one of
        # them: 146 mails out and this reader could not have told us that one
        # never arrived. Added 2026-08-23. The match is on the postmaster
        # sender AND the standard delivery-report subjects, so an ordinary
        # mail from a person is still never opened on a subject alone.
        bouncer = frm.split("@")[0] in ("mailer-daemon", "postmaster")
        if bouncer and any(k in subj_peek.lower() for k in
                           ("delivery status", "undelivered", "returned",
                            "delivery has failed", "failure notice")):
            bounces.append((subj_peek, h.get("Date", "")))
            continue
        # Never his own outgoing copy. Gmail delivers a copy of anything sent
        # through its SMTP back to the account, so subject matching alone
        # pulled in all 146 of our own mails: 172 "replies" out of 277
        # messages, which is how a filter tells you it is broken.
        # Never his own outgoing copy, and never a robot. Gmail delivers a
        # copy of anything sent through its SMTP back to the account, and
        # subject matching then pulls in all 146 of our own mails. The second
        # half keeps out Ahrefs, Cloudflare, Search Console and GitHub, which
        # all put the domain name in their subject lines and are not people.
        selves = {(os.environ.get("OUTREACH_SMTP_USER") or "").lower().strip()}
        selves |= {email.utils.parseaddr(os.environ.get("OUTREACH_FROM") or "")[1].lower()}
        robot = frm.split("@")[0] in ("noreply", "no-reply", "notifications",
                                      "sc-noreply", "notify", "donotreply")
        robot = robot or frm.split("@")[-1] in ("notify.cloudflare.com",
                                                "notifications.github.com",
                                                "github.com", "ahrefs.com",
                                                "google.com", "feverup.com")
        if frm in selves or robot:
            skipped += 1
            continue
        # A stranger who writes to the PROJECT's address, or names us in the
        # subject with a space, is writing to Ancient Trees, not to Hidde in
        # private. Added 2026-11-03: Tatiana Vlas answered two of our mails at
        # once from her personal address ("Ancient Trees - Interno Verde;
        # Giardini Aperti Verona", to info@ancienttrees.app), matched neither
        # the sent log nor "ancienttrees", and was nearly missed. His personal
        # address stays out: only the project address opens a stranger's mail.
        by_subject = ("ancienttrees" in subj_norm or "ancient trees" in subj_norm
                      or subj_norm in SUBJECTS)
        project = {email.utils.parseaddr(os.environ.get("OUTREACH_FROM") or "")[1].lower(),
                   "info@ancienttrees.app"} - {""}
        rcpts = {a.lower() for _n, a in email.utils.getaddresses(
            [h.get("To", ""), h.get("Cc", "")])}
        # Since 2026-11-23 the mailbox is Workspace on our own domain
        # (hidde@, with info@, hello@ and press@ as aliases), not his private
        # Gmail: mail to any address there is mail to Ancient Trees. Found
        # 2026-11-24, when mail to hidde@ was counted and never opened.
        to_project = bool(project & rcpts) or any(
            a.endswith("@ancienttrees.app") for a in rcpts)
        if not frm or (frm not in addrs and frm.split("@")[-1] not in domains
                       and not by_subject and not to_project):
            skipped += 1                       # never opened, never printed
            continue
        matched.append((i, frm, decode(h.get("Subject")), h.get("Date", ""),
                        " ".join((h.get("Message-ID") or "").split())))

    # OPT-OUTS (Hidde, 2026-12-14, "Yes, build 1", after Clare's "take me off
    # your mailing list"): every person's mail of the last OPT_OUT_DAYS not yet
    # judged is read for a no, and a no goes on do_not_contact by itself
    # (scripts/opt_out.py). Same login, readonly, bodies of matched mails only.
    import datetime
    import opt_out
    cut = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=opt_out.OPT_OUT_DAYS)
    seen_ids = opt_out.judged()
    offs = []
    for i, frm, subj, date, mid in matched:
        t = aware(date)
        if not mid or mid in seen_ids or not t or t < cut or not is_person(frm):
            continue
        if i[0] != current:
            d.select(folder(d, i[0]), readonly=True)
            current = i[0]
        ok, raw = d.fetch(i[1], "(BODY.PEEK[])")
        if ok != "OK" or not raw or not raw[0]:
            continue
        phrase = opt_out.check(frm, subj, body_of(email.message_from_bytes(raw[0][1])), mid, date)
        if phrase:
            offs.append((frm, phrase))
    if offs:
        print(f"OPT-OUTS ({len(offs)}), put on do_not_contact, no reply sent "
              f"(undo: python3 scripts/opt_out.py --undo <address>):")
        for frm, phrase in offs:
            print(f"  {frm}  \"{phrase}\"")
        print()
        import subprocess
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                     "private_store.py"), "push"], check=False)

    print(f"inbox since {since}: {len(ids)} messages, {len(matched)} from "
          f"addresses we wrote to, {skipped} never opened.\n")
    if bounces:
        print(f"BOUNCES ({len(bounces)}), an address that never received us:")
        for subj, date in bounces:
            print(f"  {date}  {subj[:70]}")
        print()
    for i, frm, subj, date, _mid in matched:
        if only_from and frm not in only_from.split(","):
            continue
        where = "  (IN SPAM: mark it Not spam)" if i[0] == SPAM else ""
        print(f"--- {date}{where}\n    from: {frm}\n    subj: {subj}")
        if only_from:
            if i[0] != current:
                d.select(folder(d, i[0]), readonly=True)
                current = i[0]
            ok, hd = d.fetch(i[1], "(BODY.PEEK[HEADER.FIELDS (MESSAGE-ID REFERENCES)])")
            if ok == "OK" and hd and hd[0]:
                hm = email.message_from_bytes(hd[0][1])
                print(f"    message-id: {' '.join((hm.get('Message-ID') or '').split())}")
                print(f"    references: {' '.join((hm.get('References') or '').split())}")
        if read_bodies:
            if i[0] != current:
                d.select(folder(d, i[0]), readonly=True)
                current = i[0]
            ok, raw = d.fetch(i[1], "(BODY.PEEK[])")
            if ok == "OK" and raw and raw[0]:
                msg = email.message_from_bytes(raw[0][1])
                print("    ---")
                for line in body_of(msg).splitlines():
                    print("    " + line)
                names = attachment_names(msg)
                # Since 2026-12-11 every person's attachments are saved, not
                # only those of an address named with --save-from (Hidde: "je
                # foto's vergeet"; the Union Ridge trustee's IMG_1287 and six
                # others from three senders sat unplaced). Each saved file and
                # each photo link then needs an outcome in
                # data/mail-photos.json (scripts/mail_photos.py), and
                # health.py rings for one without after a day.
                links = photo_links(body_of(msg, limit=100000))
                if links:
                    record_links(links, frm, date, subj)
                    print(f"    PHOTO LINKS ({len(links)}), recorded for scripts/mail_photos.py:")
                    for u in links:
                        print(f"      {u}")
                auto_dir = (os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                         "out", "mail-photos", frm.split("@")[0])
                            if not save_from and is_person(frm) else None)
                if names and (save_from and frm == save_from or auto_dir):
                    target = save_dir if (save_from and frm == save_from) else auto_dir
                    print(f"    ATTACHMENTS ({len(names)}), saved to {target}; give each an "
                          "outcome with scripts/mail_photos.py --set:")
                    for p in save_attachments(msg, target, date):
                        print(f"      {p}")
                elif names:
                    print(f"    ATTACHMENTS ({len(names)}), not read here:")
                    for n in names:
                        print(f"      {n}")
        print()
    # WHAT HE ALREADY ANSWERED HIMSELF. Added 2026-08-23 because the first
    # version read INBOX only, so every thread Hidde had replied to by hand
    # still looked unanswered and the owed-a-reply list was wrong. His words:
    # "volgens mij lees je over mn reply mails heen."
    #
    # The comparison is by TIMESTAMP, not by presence. Every outreach mail we
    # send leaves a copy in his Sent folder, so "there is a sent message to
    # this address" is true of all 146 of them and means nothing. What counts
    # is a message to that address dated AFTER their reply arrived.
    #
    # And by THREAD, not by address (2026-11-25, Hidde: "hoe kan je dat
    # missen"). Joey's "White Oak on Grubb Road" (11-23) counted as answered
    # because an automatic mail about another of his trees ("About what you
    # sent us: The Laurel Hill ...") went to him later that night, and the
    # reply drafted for him never went out. A sent mail answers somebody only
    # when it is a reply (Re:/Aw:/Antw: or an In-Reply-To) on the same subject.
    import email.utils as eu
    #
    # And to their NEWEST mail (2026-12-11, Hidde: "de waste mail is mij ook
    # nooit ter ogen gekomen"). Waste Magazine wrote on 11-29 that the article
    # was out; minutes later our scheduled reminder, a reply to their 11-24
    # mail, went into the same thread and their news counted as answered. A
    # reply that names the message it answers (In-Reply-To, References) counts
    # only when that is their newest mail; replies without those headers keep
    # the subject rule.
    incoming, in_subj, in_mid = {}, {}, {}
    for i, frm, subj, date, mid in matched:
        t = aware(date)
        if t and (frm not in incoming or t > incoming[frm]):
            incoming[frm] = t
            in_subj[frm] = strip_prefixes(subj or "")
            in_mid[frm] = mid

    answered = {}
    try:
        d.select(folder(d, '"[Gmail]/Sent Mail"'), readonly=True)   # the space needs the quotes
        ok, sdata = d.search(None, f'(SINCE {int(dd)}-{month}-{y})')
        for i in sdata[0].split():
            ok, hdr = d.fetch(i, "(BODY.PEEK[HEADER.FIELDS (TO DATE SUBJECT IN-REPLY-TO REFERENCES)])")
            if ok != "OK" or not hdr or not hdr[0]:
                continue
            h = email.message_from_bytes(hdr[0][1])
            when = h.get("Date")
            t = aware(when)
            if not t:
                continue
            sent_subj = decode(h.get("Subject")) or ""
            is_reply = bool(h.get("In-Reply-To")) or bool(
                re.match(r"\s*(re|aw|antw|sv|r)\s*:", sent_subj, re.I))
            for _, to in eu.getaddresses([h.get("To", "")]):
                to = to.lower()
                same_thread = is_reply and strip_prefixes(sent_subj) == in_subj.get(to)
                if (to in incoming and t > incoming[to] and same_thread
                        and answers_newest(in_mid.get(to), h.get("In-Reply-To") or "", h.get("References") or "")):
                    if to not in answered or t < answered[to][0]:
                        answered[to] = (t, decode(h.get("Subject")))
    except Exception as e:
        print(f"(sent folder not read: {e})")
    # REPLIES A SCRIPT SENT ARE IN THE SEND LOG, NOT IN SENT (2026-11-29: the
    # copy in Sent is off, mailer.KEEP_COPY, to save ~20 Google logins a day).
    # A logged reply in the same thread, dated on or after their mail, counts.
    # The log has days only, so a reply the same day as their mail counts too.
    try:
        log = json.load(open(os.path.join(ROOT, "data", "outreach-sent.json"), encoding="utf-8"))
        for r in log.get("sent", []):
            to = (r.get("to") or "").lower()
            if to not in incoming or to in answered:
                continue
            subj = r.get("subject") or ""
            is_reply = bool(r.get("in_reply_to")) or bool(
                re.match(r"\s*(re|aw|antw|sv|r)\s*:", subj, re.I))
            if (is_reply and strip_prefixes(subj) == in_subj.get(to)
                    and (r.get("date") or "") >= f"{incoming[to]:%Y-%m-%d}"
                    and answers_newest(in_mid.get(to), r.get("in_reply_to") or "")):
                answered[to] = (incoming[to], subj + " (send log)")
    except (OSError, ValueError) as e:
        print(f"(send log not read: {e})")
    print(f"Of {len(incoming)} people who wrote to us, {len(answered)} already have "
          f"a reply from him, {len(incoming) - len(answered)} do not.\n")
    if answered:
        print("ALREADY ANSWERED:")
        for to, (t, subj) in sorted(answered.items(), key=lambda kv: kv[1][0]):
            print(f"  {to:44} {t:%Y-%m-%d %H:%M}  {subj[:44]}")
        print()
    if "--sync" in sys.argv:
        sync_sent(answered)

    # THREADS HE CLOSED WITHOUT A REPLY (Hidde, 2026-11-02: "de andere
    # onbeantwoorde mails ... mag je negeren en vanaf nu als afgehandelt
    # beschouwen"). data/outreach-closed.json is private; an address stays off
    # the owed list until it writes again after the closing date.
    closed = {}
    try:
        cpath = os.path.join(ROOT, "data", "outreach-closed.json")
        for c in json.load(open(cpath, encoding="utf-8")).get("closed", []):
            closed[c["address"].lower()] = c["closed"]
    except FileNotFoundError:
        pass
    shut = {a for a in incoming if a in closed and f"{incoming[a]:%Y-%m-%d}" <= closed[a]}
    if shut:
        print(f"CLOSED BY HIM, no reply needed: {len(shut)}\n")
    owed = sorted(set(incoming) - set(answered) - shut, key=lambda a: incoming[a])
    if owed:
        print("NO REPLY FROM HIM YET:")
        for a in owed:
            print(f"  {a:44} wrote {incoming[a]:%Y-%m-%d}")
        print()
    d.logout()
    if not read_bodies:
        print("Bodies not read. Re-run with --read once this list looks right.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
