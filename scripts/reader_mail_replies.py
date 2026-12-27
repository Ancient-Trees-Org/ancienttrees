#!/usr/bin/env python3
"""A reader's mail reply to one of OUR reader mails becomes a row the reader
judge picks up, instead of waiting in the inbox until a session reads it.

Hidde, 2026-11-18, looking at READER_FLOW.md's gaps: "Mail replies first".
The hold mails ask questions ("where does it stand?", "can it be seen from
the street?"), the congratulation asks for age and a story, and their answers
landed in the info@ inbox where nothing picked them up.

What it opens, and nothing else (the outreach_inbox.py discipline, same
mailbox, same credentials):
- read-only (readonly=True): nothing is marked read, moved or deleted;
- only a message whose sender got a reader mail from us (data/outreach-sent.json,
  outlet "contributor" or "reader (app)", pulled with private_store.py), and
  whose subject, without Re:/Fwd:, is one of our reader-mail subjects below;
- only the last DAYS days;
- since 2026-11-30 also replies to the fixed-mails, the ambassador mails and
  the Android test invitations (NEW_SUBJECTS), and Google Play Console's mail
  about tester feedback or a store review (play_alert, page "play-console").

What it writes: one submissions row per reply, kind "feedback", page
"mail-reply:<id of the reader's newest answered row>", their words in `why`
(quoted history cut off), their account in `user_id` when the address belongs
to one. The existing machinery does the rest: the digest shows their words in
full, the reader judge acts on it (BRIEF_READER_JUDGE.md "Mail replies"), and
contributor_reply.py sends nothing for it (THANK_YOU is off). Message-Ids are
remembered as hashes in data/mail-replies-seen.json, so a reply is filed once.

    python3 scripts/reader_mail_replies.py           # dry run: who and which subject
    python3 scripts/reader_mail_replies.py --file    # write the rows
    python3 scripts/reader_mail_replies.py --count   # how many new replies, nothing written
Needs OUTREACH_SMTP_USER/PASS (IMAP), SUPABASE_SERVICE_KEY, and the send log.
"""
import datetime
import email
import email.utils
import hashlib
import imaplib
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from outreach_inbox import strip_prefixes, decode, body_of, BOXES  # noqa: E402
from imap_folders import folder  # noqa: E402
import inbox_health  # noqa: E402
import google_gate  # noqa: E402

SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
SENT = os.path.join(ROOT, "data", "outreach-sent.json")
SEEN = os.path.join(ROOT, "data", "mail-replies-seen.json")
DAYS = 21
READER_OUTLETS = ("contributor", "reader (app)", "reader (resent)", "ambassador editor mail",
                  "ambassador invitation", "ambassador heads-up", "ambassador quiet")
READER_OUTLET_PREFIXES = ("waitlist, Android",)
# Every mail we send a reader, by the start of its subject (lower case).
SUBJECTS = ("about what you sent us", "your tree is on ancient trees",
            "your trees are on ancient trees", "your photo is on the page of",
            "your photos are on the trees' pages")
# Added 2026-11-30 (Hidde, "Yes, add them", after a sweep found replies to
# these landing in the inbox with nothing reading them: a reader answering
# "Fixed, thanks to you" with "it still does not work" was lost). Only mail
# that arrives from NEW_SINCE on, so replies sessions already answered by hand
# are not filed a second time.
NEW_SUBJECTS = ("fixed, thanks to you", "opgelost, dankzij jou", "the fix is in the app now",
                "de oplossing staat nu in de app", "looking after ", "new on the ",
                "help us test the android app", "the android test has moved",
                # A photograph that became a tree of its own (tree_approved.py
                # own_page_mail, 2026-12-25), and the first one, sent by hand.
                "your photo has its own page", "your gum on henry lane")
# The ambassador invitation, "Your Lisbon trees", and since 2026-12-01 the ask
# to the badges it gave unasked, "Your Lisbon badge" (ambassador.py --keep-ask).
# Since 2026-12-22 the three mails to a quiet ambassador (ambassador_quiet.py).
NEW_SUBJECT_RE = re.compile(r"^your .{1,60} (trees|badge)$|^the trees of .{1,120}$"
                            r"|^still our ambassador for .{1,120}\?$|^your ambassador badge for .{1,120}$")
NEW_SINCE = datetime.datetime(2026, 11, 30, tzinfo=datetime.timezone.utc)
# The full question, "Ambassador for Boston?" (ambassador.py FULL_SUBJECT, since
# 2026-12-18), was missing here: a yes to it reached nobody until a session read
# the inbox (Boston, 2026-12-25). Counted from the day after that yes, because
# sessions answered every earlier one by hand. scripts/test_reader_mail_replies.py
# checks that every ambassador subject we send is known here.
FULL_ASK_RE = re.compile(r"^ambassador for .{1,120}\?$")
FULL_ASK_SINCE = datetime.datetime(2026, 12, 26, tzinfo=datetime.timezone.utc)
# Google Play Console's mail about a tester's private feedback or a store
# review (alerts on since 2026-11-30). Matched loosely, because no such mail
# had arrived yet to copy the exact subject from: a Google sender with "play"
# in it, and a subject about feedback or a review, in English or Dutch.
PLAY_SUBJECT = re.compile(r"feedback|review|recensie|beoordeling", re.I)
QUOTE_START = re.compile(
    r"^(on .{4,200} wrote:|op .{4,200} schreef.*:|am .{4,200} schrieb.*:|le .{4,200} a écrit\s*:|"
    r"el .{4,200} escribió:|em .{4,200} escreveu:|il .{4,200} ha scritto:|"
    r"-{2,}\s*original message\s*-{2,}|from:\s.*ancient ?trees.*|van:\s.*ancient ?trees.*)\s*$", re.I)


def their_words(text):
    """The reply without the quoted mail below it."""
    out = []
    for line in (text or "").splitlines():
        s = line.strip()
        if s.startswith(">") or QUOTE_START.match(s):
            break
        out.append(line.rstrip())
    words = "\n".join(out).strip()
    return re.sub(r"\n{3,}", "\n\n", words)[:4000]


def h(s):
    return hashlib.sha1(s.encode("utf-8", "replace")).hexdigest()[:20]


def folder_ids(imap, since):
    """Message numbers in INBOX, then in Spam, each folder selected (readonly)
    before its numbers are yielded, so a fetch inside the loop hits it."""
    for box in BOXES:
        if imap.select(folder(imap, box), readonly=True)[0] != "OK":
            continue
        _, ids = imap.search(None, "SINCE", since)
        for mid in (ids[0] or b"").split():
            yield mid


def supa(path, key, method="GET", body=None):
    import supa_page  # a table read pages past Supabase's 1,000 cap (2026-11-30)
    if supa_page.wants_paging(path, method):
        return supa_page.read_all(lambda p: supa(p, key, method, body), path)
    req = urllib.request.Request(SUPA + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"apikey": key, "Authorization": "Bearer " + key,
                                          "Content-Type": "application/json", "Prefer": "return=representation"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    return json.loads(raw) if raw else None


def readers_mailed():
    try:
        log = json.load(open(SENT, encoding="utf-8")).get("sent", [])
    except (OSError, ValueError):
        return None
    return {(e.get("to") or "").strip().lower() for e in log if e.get("to") and (
        e.get("outlet") in READER_OUTLETS or str(e.get("outlet") or "").startswith(READER_OUTLET_PREFIXES))}


def ours(subject, when=None):
    """True for a reply to one of our reader mails. The subjects added on
    2026-11-30 count only for mail that arrived from NEW_SINCE on."""
    s = strip_prefixes(subject or "")
    if s.startswith(SUBJECTS):
        return True
    if when is not None and when < NEW_SINCE:
        return False
    if FULL_ASK_RE.match(s):
        return when is None or when >= FULL_ASK_SINCE
    return s.startswith(NEW_SUBJECTS) or bool(NEW_SUBJECT_RE.match(s))


def play_alert(sender, display, subject, when):
    """A Play Console mail about tester feedback or a review, since alerts went on."""
    if when is not None and when < NEW_SINCE:
        return False
    if not sender.endswith("google.com"):
        return False
    if "play" not in sender and "play" not in (display or "").lower():
        return False
    return bool(PLAY_SUBJECT.search(subject or ""))


def arrived(head):
    try:
        d = email.utils.parsedate_to_datetime(head.get("Date", ""))
        return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)
    except Exception:
        return None


def account_ids(key):
    by_mail, page = {}, 1
    while page <= 10:
        batch = (supa("/auth/v1/admin/users?page=%d&per_page=1000" % page, key) or {}).get("users") or []
        for u in batch:
            if u.get("id") and u.get("email"):
                by_mail[u["email"].strip().lower()] = u["id"]
        if len(batch) < 1000:
            break
        page += 1
    return by_mail


def main(argv):
    write, count = "--file" in argv, "--count" in argv
    user, pw = os.environ.get("OUTREACH_SMTP_USER"), os.environ.get("OUTREACH_SMTP_PASS")
    key = os.environ.get("SUPABASE_SERVICE_KEY")
    if not (user and pw and key):
        print("reader_mail_replies: mailbox or Supabase key absent, nothing read")
        print(0) if count else None
        return 0
    mailed = readers_mailed()
    if not mailed:
        print("reader_mail_replies: no send log (run private_store.py pull first), nothing read")
        print(0) if count else None
        return 0
    try:
        seen = set(json.load(open(SEEN, encoding="utf-8")).get("seen", []))
    except (OSError, ValueError):
        seen = set()
    # The same login tells whether mail still reaches us (inbox_health.py,
    # Hidde 2026-11-24): no second login, a failure recorded before it raises.
    try:
        imap = google_gate.mailbox()
    except Exception as e:
        inbox_health.record_failure(e)
        raise
    try:
        inbox_health.record(imap)
    except Exception as e:
        print("reader_mail_replies: inbox check skipped (%s)" % e.__class__.__name__)
    since = (datetime.date.today() - datetime.timedelta(days=DAYS)).strftime("%d-%b-%Y")
    found = []
    # Spam too (2026-11-19): readers' replies then reached Gmail through ImprovMX's
    # forwarding and some landed in Spam (Old Knobbley, a "Your tree is on
    # Ancient Trees" reply), where this reader never looked.
    for mid in folder_ids(imap, since):
        _, hdr = imap.fetch(mid, "(BODY.PEEK[HEADER.FIELDS (FROM SUBJECT MESSAGE-ID DATE)])")
        head = email.message_from_bytes(hdr[0][1])
        display, sender = email.utils.parseaddr(decode(head.get("From", "")))
        sender = (sender or "").lower()
        subject = decode(head.get("Subject", ""))
        when = arrived(head)
        play = play_alert(sender, display, subject, when)
        if not play:
            if sender not in mailed:
                continue                  # never opened: not a reader we mailed
            if not ours(subject, when):
                continue                  # their other mail stays Hidde's
        msgid = (head.get("Message-ID") or "").strip() or (sender + subject)
        if h(msgid) in seen:
            continue
        _, raw = imap.fetch(mid, "(BODY.PEEK[])")
        msg = email.message_from_bytes(raw[0][1])
        # Google's mail carries the tester's words inside its own text, so it
        # is kept whole (cut at 4000), never trimmed at a quote line.
        words = body_of(msg, limit=8000)[:4000].strip() if play else their_words(body_of(msg, limit=8000))
        found.append((h(msgid), "play" if play else sender, subject, words))
    imap.logout()
    if count:
        print(len(found))
        return 0
    if not found:
        print("reader_mail_replies: no new reply to a reader mail")
        return 0
    by_mail = account_ids(key) if write else {}
    for hid, sender, subject, words in found:
        print("REPLY  %s  %r  (%d chars)" % (hid, subject[:70], len(words)))
        if not write:
            continue
        if sender == "play":
            # No reply channel: the tester or reviewer is answered in Play
            # Console, which is Hidde's (BRIEF_READER_JUDGE.md "Mail replies").
            supa("/rest/v1/submissions", key, "POST",
                 {"kind": "feedback", "why": words or "(an empty alert)", "page": "play-console",
                  "tree": "", "city": ""})
            seen.add(hid)
            continue
        uid = by_mail.get(sender)
        orig = None
        if uid:
            rows = supa("/rest/v1/submissions?user_id=eq.%s&kind=neq.feedback&select=id,tree,city"
                        "&order=created_at.desc&limit=1" % uid, key) or []
            orig = rows[0] if rows else None
        row = {"kind": "feedback", "why": words or "(an empty reply)",
               "page": "mail-reply:%s" % (orig["id"] if orig else "unknown"),
               "tree": (orig or {}).get("tree") or "", "city": (orig or {}).get("city") or ""}
        if uid:
            row["user_id"] = uid
        else:
            row["email"] = sender         # an address with no account: the legacy reply column
        supa("/rest/v1/submissions", key, "POST", row)
        seen.add(hid)
    if write:
        json.dump({"_note": "Hashes of reader mail replies already filed (scripts/reader_mail_replies.py).",
                   "seen": sorted(seen)}, open(SEEN, "w", encoding="utf-8"), indent=1)
        open(SEEN, "a").write("\n")
        print("reader_mail_replies: %d repl%s filed as feedback rows" % (len(found), "y" if len(found) == 1 else "ies"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
