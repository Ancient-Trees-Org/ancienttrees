#!/usr/bin/env python3
"""Which drafted mails have gone out, so nobody has to tell us.

Hidde, 2026-10-26: "die ambassadeurs zijn al gemaild - kun je mn mail checken
of bijhouden zodat ik je niet steeds de status hoef te vertellen". The four
ambassador mails and the archive batch had gone on 10-25, both through
outreach_send.py, yet the digest's Waiting for you, the night run ("the archive
batch still waits for Hidde") and a session all still called them waiting: each
read a "For Hidde:" line in LOG.md, and none checked the send log or his mail.

So every draft gets a status from the evidence:

- The recipients and subjects a draft names: `To:` lines and addresses in a
  drafts/*.md file, `Subject:` lines, and the `to`/`subject` of every mail in a
  drafts/batches/*.json file (the batch files and previews sync through the
  private store, so the digest runner sees them too).
- data/outreach-sent.json, where every script-sent mail is logged.
- His Gmail "Sent Mail" folder, HEADERS ONLY (To, Subject, Date), read-only,
  for what he sent by hand. Only a message to an address or with a subject one
  of our drafts names counts; the rest of his sent mail is never kept. A
  hand-sent match is written into outreach-sent.json, so the one-week rest
  (mailer.py) and every later check know it too.

A draft is `sent` when every address it names got a mail on or after the day
it was drafted (or, for a draft with no address, every subject it names was
sent), `partly` when some did, `open` when none did, and `not_mail` when it
names neither (the Reddit previews). The result is data/outreach-drafts.json
(private, gitignored, synced by private_store.py).

Usage:
  python3 scripts/sent_drafts.py            # scan, check, write, print what is open
  python3 scripts/sent_drafts.py --all      # the same, and list every sent draft
  python3 scripts/sent_drafts.py --quiet    # same, print nothing (brief.py, CI)
  python3 scripts/sent_drafts.py --no-mail  # send log only, never the mailbox

Credentials: OUTREACH_SMTP_USER / OUTREACH_SMTP_PASS from the environment, or
~/.ancienttrees-mail.env on the Mac (the same app password as outreach_inbox.py).
"""
import datetime
import email
import email.utils
import glob
import imaplib
import signal
import json
import os
import re
import sys
from email.header import decode_header, make_header

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATUS = os.path.join(ROOT, "data", "outreach-drafts.json")
SENT = os.path.join(ROOT, "data", "outreach-sent.json")
ENV_FILE = os.path.expanduser("~/.ancienttrees-mail.env")
HAND = "sent by hand from Gmail, recorded by sent_drafts.py"
DAYS = 30                     # drafts older than this are left as they stand
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
# Reference documents, not drafts: they name dozens of addresses.
NOT_DRAFTS = {"OUTREACH.md", "HIS_VOICE.md", "PITCH_VOICE.md", "ambassador-prospects.md",
              "ambassador-mails.md", "OUTREACH_STRATEGY.md",
              "lisbon-ten.md",            # the research list behind lisbon-ten-mails.md
              "photo-live-mail.md",       # a template, sent by sightings_publish.py
              "reddit-lisbon.md"}         # a Reddit post, not a mail


def load_env():
    if os.environ.get("OUTREACH_SMTP_USER") or not os.path.exists(ENV_FILE):
        return
    for line in open(ENV_FILE, encoding="utf-8"):
        m = re.match(r"\s*(?:export\s+)?(OUTREACH_[A-Z_]+)=(.*)", line)
        if m:
            os.environ.setdefault(m.group(1), m.group(2).strip().strip('"'))


def ours():
    out = {"info@ancienttrees.app", "hello@ancienttrees.app"}
    for k in ("OUTREACH_SMTP_USER", "OUTREACH_FROM"):
        a = email.utils.parseaddr(os.environ.get(k) or "")[1].lower()
        if a:
            out.add(a)
    return out


def norm_subject(s):
    t = (s or "").strip().lower()
    while True:
        for p in ("re:", "fwd:", "fw:", "aw:", "antw:", "wg:", "r:"):
            if t.startswith(p):
                t = t[len(p):].strip()
                break
        else:
            return re.sub(r"\s+", " ", t)


def made_date(path):
    m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(path))
    if m:
        return m.group(1)
    # Creation time, not mtime: a private_store pull rewrote every synced
    # draft on 2026-10-25, which made August batches look a day old.
    st = os.stat(path)
    return datetime.date.fromtimestamp(getattr(st, "st_birthtime", st.st_mtime)).isoformat()


def from_md(path, skip):
    text = open(path, encoding="utf-8", errors="replace").read()
    to = {a.lower().rstrip(".") for a in EMAIL.findall(text)} - skip
    subjects = set()
    for m in re.finditer(r"^[\s>*-]*\**subject\**\s*:\s*(.+)$", text, flags=re.I | re.M):
        s = re.sub(r"\s*\([^)]*\)\s*$", "", m.group(1)).strip().strip("*` ")
        if s:
            subjects.add(norm_subject(s))
    return to, subjects


def from_json(path, skip):
    try:
        doc = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        return set(), set()
    mails = doc.get("mails") if isinstance(doc, dict) else doc
    to, subjects = set(), set()
    for m in mails or []:
        if isinstance(m, dict):
            a = (m.get("to") or "").lower().strip()
            if a and a not in skip:
                to.add(a)
            if m.get("subject"):
                subjects.add(norm_subject(m["subject"]))
    return to, subjects


def batch_tags(path):
    """The names the send log files this draft's mails under: the file name and
    the batch file's own `batch` field (outreach_send.py writes either). A row
    tagged with one of them was sent from this draft whatever its date says:
    on 2026-10-30 batch-009 (sent 08-26) showed "0 of 40" because a pull had
    given it a made date of 10-27, and press-2026-10-30 was sent on 10-29."""
    stem = os.path.basename(path).rsplit(".", 1)[0]
    if stem.endswith("-preview"):
        stem = stem[:-len("-preview")]
    tags = {stem}
    # batch-press-2026-10-30-preview.md logs as press-2026-10-30. Every group
    # does: batch-nature-guide-2026-11-05-preview.md and batch-source-... read
    # "0 of 12" on 11-05 though all had gone on 11-04, when only press stripped.
    if stem.startswith("batch-"):
        tags.add(stem[len("batch-"):])
    for name in sorted(tags):
        twin = os.path.join(ROOT, "drafts", "batches", name + ".json")
        try:
            doc = json.load(open(twin, encoding="utf-8"))
            if isinstance(doc, dict) and doc.get("batch"):
                tags.add(str(doc["batch"]))
        except (OSError, ValueError):
            pass
    return tags


def scan(drafts, skip):
    """Add or refresh every recent draft present on this machine; drafts that
    are not here (the digest runner has no session drafts) keep their row."""
    cutoff = (datetime.date.today() - datetime.timedelta(days=DAYS)).isoformat()
    paths = glob.glob(os.path.join(ROOT, "drafts", "*.md")) + \
        glob.glob(os.path.join(ROOT, "drafts", "batches", "*.json"))
    for p in paths:
        if os.path.basename(p) in NOT_DRAFTS:
            continue
        made = made_date(p)
        if made < cutoff:
            continue
        rel = os.path.relpath(p, ROOT)
        to, subjects = (from_json if p.endswith(".json") else from_md)(p, skip)
        twin = os.path.join(ROOT, "drafts", "batches",
                            os.path.basename(p)[:-3] + ".json")
        if not (to or subjects) and p.endswith(".md") and os.path.exists(twin):
            # reply-katherine-2026-10-22.md names no address; the batch file
            # it was sent from, under the same name, does.
            to, subjects = from_json(twin, skip)
        row = drafts.setdefault(rel, {})
        made = min(made, row.get("made") or made)   # a Linux runner has no birthtime
        row.update({"made": made, "to": sorted(to), "subjects": sorted(subjects),
                    "tags": sorted(batch_tags(p))})
        row.setdefault("sent", {})


def closed(path):
    """A draft that will never go, marked by a line 'CLOSED: <why>' in its
    first ten lines (a .md draft), so it stops counting as waiting. A batch
    file is closed by `"status": "closed"` (Hidde, 2026-12-10, "kun je de
    verzendlijst opschonen": half-sent Android invitation waves of the old
    app had no way off the list); outreach_send never sends a closed batch."""
    if path.endswith(".json"):
        try:
            return json.load(open(path, encoding="utf-8")).get("status") == "closed"
        except (OSError, ValueError, AttributeError):
            return False
    try:
        with open(path, encoding="utf-8") as fh:
            head = [next(fh, "") for _ in range(10)]
    except OSError:
        return False
    return any(l.startswith("CLOSED:") for l in head)


def marked_sent(path):
    """The day on a 'SENT <YYYY-MM-DD> ...' line a session wrote at the top
    of a draft once it went (reply-reader-1362: sent in his own thread), or
    None."""
    try:
        with open(path, encoding="utf-8") as fh:
            head = [next(fh, "") for _ in range(10)]
    except OSError:
        return None
    for l in head:
        m = re.match(r"SENT:? (\d{4}-\d{2}-\d{2})", l)
        if m:
            return m.group(1)
    return None


def sent_log():
    try:
        doc = json.load(open(SENT, encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return doc


def mailbox(since, wanted_to, wanted_subj):
    """(to, subject, date) of every message in his Sent folder since `since`
    that goes to a wanted address or carries a wanted subject. Headers only."""
    user, pw = os.environ.get("OUTREACH_SMTP_USER"), os.environ.get("OUTREACH_SMTP_PASS")
    if not (user and pw):
        return None
    import google_gate  # the one door to Google, with its ceiling
    d = google_gate.mailbox()
    from imap_folders import folder
    d.select(folder(d, '"[Gmail]/Sent Mail"'), readonly=True)
    day = datetime.date.fromisoformat(since)
    ok, data = d.search(None, "(SINCE %s)" % day.strftime("%d-%b-%Y"))
    hits = []
    ids = data[0].split() if ok == "OK" else []
    # One FETCH for all headers, not one round trip per message: per message it
    # took 2m13s for a month of Sent mail, and every session start ran it, so on
    # 2026-11-16 thirteen overlapping runs held Gmail's connection slots and
    # IMAP refused the reply to Joey ("too many simultaneous connections").
    parts = []
    if ids:
        ok, resp = d.fetch(b",".join(ids), "(BODY.PEEK[HEADER.FIELDS (TO CC BCC DATE SUBJECT)])")
        if ok == "OK":
            parts = [p for p in resp if isinstance(p, tuple) and len(p) > 1]
    for part in parts:
        h = email.message_from_bytes(part[1])
        try:
            subj = str(make_header(decode_header(h.get("Subject") or "")))
            when = email.utils.parsedate_to_datetime(h.get("Date")).date().isoformat()
        except Exception:
            continue
        s = norm_subject(subj)
        tos = [a.lower() for _, a in email.utils.getaddresses(
            h.get_all("To", []) + h.get_all("Cc", []) + h.get_all("Bcc", []))]
        for a in tos:
            if a in wanted_to or s in wanted_subj:
                hits.append((a, subj, when))
    d.logout()
    return hits


READER_DRAFT = re.compile(r"reply-reader-(?:android-)?(\d+)-")


def reader_replied(ids):
    """{submission id: replied_at day} for reader replies that went out.

    A reader's reply travels as the submission's reply_text, sent by
    contributor_reply.py, which stamps replied_at; the draft names no address,
    so it read "no address to check" forever and a session brought Hidde a
    reply to send that had gone the day before (reader 1433, 2026-11-25:
    "kun je dingen nalopen"). None when the database cannot be read."""
    if not ids:
        return {}
    try:
        from inbox import SUPA, load_key
        import urllib.request
        key = load_key()
        if not key:
            return None
        out = {}
        # Reports on a tree live in tree_reports since 2026-11-16, numbered
        # from 1000000 (tree_reports.py); the rest are submissions.
        for table in ("submissions", "tree_reports"):
            q = "/rest/v1/%s?select=id,replied_at&replied_at=not.is.null&id=in.(%s)" % (
                table, ",".join(str(i) for i in sorted(ids)))
            req = urllib.request.Request(SUPA + q, headers={"apikey": key, "Authorization": "Bearer " + key})
            with urllib.request.urlopen(req, timeout=30) as r:
                out.update({int(x["id"]): x["replied_at"][:10] for x in json.load(r)})
        return out
    except Exception:
        return None


def reader_addresses(ids):
    """{submission id: the reader's address}, for the reader drafts that name none.

    reply-reader-1813 (2026-11-30): the reply went in her own mail thread
    through outreach_send.py under another batch name, so replied_at stayed
    empty, the brief said "no address to check", and a session offered Hidde
    the stale draft to send a day after she had her answer ("hoe voorkom je
    dat je dubbele mails voorstelt"). With the address, the send log settles
    it. The address is used in memory only, never written."""
    if not ids:
        return {}
    try:
        from inbox import SUPA, load_key
        from sightings_publish import address_of
        import urllib.request
        key = load_key()
        if not key:
            return None
        os.environ.setdefault("SUPABASE_SERVICE_KEY", key)  # address_of reads it there
        out = {}
        for table in ("submissions", "tree_reports"):
            cols = "id,email,user_id" if table == "submissions" else "id,user_id"
            q = "/rest/v1/%s?select=%s&id=in.(%s)" % (table, cols, ",".join(str(i) for i in sorted(ids)))
            req = urllib.request.Request(SUPA + q, headers={"apikey": key, "Authorization": "Bearer " + key})
            with urllib.request.urlopen(req, timeout=30) as r:
                for x in json.load(r):
                    addr = (x.get("email") or "").strip()
                    if not addr and x.get("user_id"):
                        addr = (address_of(x["user_id"]) or "").strip()
                    if addr:
                        out[int(x["id"])] = addr.lower()
        return out
    except Exception:
        return None


def is_reply(r):
    """Did this send answer something they wrote? In their thread
    (in_reply_to, a "(reply)" outlet, a "Re:" subject), or a mail Hidde typed
    himself. An automatic mail (an invitation, a
    congratulation, a fixed-mail) is not an answer."""
    subj = (r.get("subject") or "").strip().lower()
    return bool(r.get("in_reply_to") or "(reply)" in (r.get("outlet") or "")
                or subj.startswith("re:") or r.get("batch") == HAND)


def went(rows, to, subjects, made, tags, reply):
    """{address or "subject:...": day} for what a draft names and the log holds.

    A REPLY draft counts only an answer (is_reply) or its own batch: on
    2026-12-21 six replies drafted the day the automatic "Ambassador for
    London?" went to the same people read as sent, and nobody had answered."""
    out = {}
    for r in rows:
        if not isinstance(r, dict):
            continue
        day, tagged = (r.get("date") or "")[:10], str(r.get("batch") or "") in tags
        if not tagged and (day < made or (reply and not is_reply(r))):
            continue
        a, s = (r.get("to") or "").lower(), norm_subject(r.get("subject"))
        if a in to:
            out.setdefault(a, day)
        if s in subjects:
            out.setdefault("subject:" + s, day)
    return out


def is_copy(rows, address, subject, when):
    """Is this message in his Sent folder one the log already holds? Same
    address, within a day (Gmail dates in UTC, the log in local time), and the
    same subject AS WRITTEN: his own "Re: X" on the day a script sent "X" is
    his answer, not a copy of it (2026-12-21). A logged row without a subject
    still counts as the same mail."""
    def flat(x):
        return " ".join((x or "").lower().split())
    day = datetime.date.fromisoformat(when)
    near = {(day + datetime.timedelta(days=k)).isoformat() for k in (-1, 0, 1)}
    return any(isinstance(r, dict) and (r.get("to") or "").lower() == address
               and (r.get("date") or "")[:10] in near
               and flat(r.get("subject")) in ("", flat(subject)) for r in rows)


def reply_in_log(rows, address, made):
    """The day of a reply to `address` in the send log on or after `made`:
    see is_reply()."""
    days = []
    for r in rows:
        if not isinstance(r, dict) or (r.get("to") or "").lower() != address:
            continue
        d = (r.get("date") or "")[:10]
        if d < made:
            continue
        # A contributor reply answers the submission itself, which is what a
        # reader draft is about; to somebody's mail it is no answer (went()).
        if is_reply(r) or r.get("batch") == "contributor-reply":
            days.append(d)
    return min(days) if days else None


def main():
    quiet = "--quiet" in sys.argv
    load_env()
    skip = ours()
    try:
        doc = json.load(open(STATUS, encoding="utf-8"))
    except (OSError, ValueError):
        doc = {"drafts": {}}
    drafts = doc.setdefault("drafts", {})
    scan(drafts, skip)
    log = sent_log()
    if log is None:
        print("REFUSED: data/outreach-sent.json unreadable (private_store.py pull first).")
        return 1
    rows = log.setdefault("sent", [])
    open_ = {k: v for k, v in drafts.items() if v.get("to") or v.get("subjects")}
    since = min([v["made"] for v in open_.values()] or [datetime.date.today().isoformat()])

    added, box = 0, None
    if "--no-mail" not in sys.argv:
        want_to = {a for v in open_.values() for a in v.get("to", [])}
        want_subj = {s for v in open_.values() for s in v.get("subjects", [])}
        # A hard ceiling on the whole Sent-folder read: the socket timeout only
        # covers one stalled step, never a slow run as a whole.
        def _too_long(*_):
            raise TimeoutError("Sent folder read took over 90 seconds")
        signal.signal(signal.SIGALRM, _too_long)
        signal.alarm(90)
        try:
            box = mailbox(since, want_to, want_subj)
        except Exception as e:
            if not quiet:
                print("(Sent folder not read: %s)" % e)
        finally:
            signal.alarm(0)
        for a, subj, when in box or []:
            if not is_copy(rows, a, subj, when):
                rows.append({"date": when, "to": a, "outlet": "sent by hand", "subject": subj,
                             "batch": HAND})
                added += 1
        if added:
            with open(SENT, "w", encoding="utf-8") as fh:
                json.dump(log, fh, ensure_ascii=False, indent=1)

    for rel in [k for k in drafts if os.path.basename(k) in NOT_DRAFTS]:
        del drafts[rel]
    # A draft whose file is gone is no longer waiting (Hidde, 2026-12-10,
    # after a cleaned list came back: the private store's older copy of this
    # status file brought 47 rows for drafts that no longer exist).
    for rel in [k for k in drafts if not os.path.exists(os.path.join(ROOT, k))]:
        del drafts[rel]
    reader_ids = {int(m.group(1)) for m in (READER_DRAFT.match(os.path.basename(k)) for k in drafts) if m}
    replied = reader_replied(reader_ids)
    addresses = reader_addresses(reader_ids) or {}
    for rel, v in drafts.items():
        to, subjects, made = v.get("to", []), v.get("subjects", []), v.get("made", "")
        sent = v.setdefault("sent", {})
        if closed(os.path.join(ROOT, rel)):
            # woodland-trust-permission.md kept showing as unsent after the
            # Trust answered on 2026-10-09; a session then advised sending it.
            v["status"] = "closed"
            continue
        day = marked_sent(os.path.join(ROOT, rel))
        if day:
            v["status"], v["sent_on"] = "sent", day
            v.setdefault("count", "marked sent")
            continue
        # scan() skips drafts past DAYS, whose rows then carry no tags.
        tags = set(v.get("tags") or batch_tags(os.path.join(ROOT, rel)))
        reply = os.path.basename(rel).startswith("reply-")
        found = went(rows, to, subjects, made, tags, reply)
        if reply:
            sent.clear()  # read from the log every time, so a wrong yes does not stay
        for k, d in found.items():
            sent.setdefault(k, d)
        if to:
            n = sum(1 for a in to if a in sent)
            total = len(to)
        elif subjects:
            n = sum(1 for s in subjects if ("subject:" + s) in sent)
            total = len(subjects)
        else:
            m = READER_DRAFT.match(os.path.basename(rel))
            if m and replied is not None:
                day = replied.get(int(m.group(1)))
                # A reply that went before this draft was made answered an
                # earlier message of theirs, not this one.
                if day and day >= made:
                    v["status"], v["sent_on"], v["count"] = "sent", day, "1 of 1"
                    continue
            if m and int(m.group(1)) in addresses:
                day = reply_in_log(rows, addresses[int(m.group(1))], made)
                if day:
                    v["status"], v["sent_on"], v["count"] = "sent", day, "replied in their thread"
                    continue
                v["status"], v["count"] = "open", "0 of 1"
                continue
            # A mail draft that names no address and no subject (reply-peter-
            # wifi-crash.md: "To: Peter Kálnai") cannot be checked: say so.
            mailish = re.match(r"(reply|mail|ambassador)-", os.path.basename(rel))
            v["status"] = "unknown" if mailish else "not_mail"
            continue
        v["status"] = "sent" if n == total else ("partly" if n else "open")
        v["count"] = "%d of %d" % (n, total)
        if n == total:
            v["sent_on"] = max(sent.values())

    doc["updated"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes")
    doc["mailbox_read"] = box is not None
    with open(STATUS, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1, sort_keys=True)
    if quiet:
        return 0
    print("Sent folder %s; %d hand-sent mail(s) added to the send log." % (
        "read" if box is not None else "NOT read", added))
    for status in ("open", "partly", "unknown", "sent"):
        names = sorted(k for k, v in drafts.items() if v.get("status") == status)
        if status == "sent" and "--all" not in sys.argv:
            print("\nSENT: %d (--all lists them)" % len(names))
            continue
        if names:
            print("\n%s (%d):" % (status.upper(), len(names)))
            for k in names:
                v = drafts[k]
                print("  %s  %s%s" % (k, v.get("count", ""),
                                      ("  sent %s" % v["sent_on"]) if v.get("sent_on") else ""))
    return 0


def status_of(rel_path):
    """The status of one draft path ('drafts/x.md'), or None. For the digest."""
    try:
        doc = json.load(open(STATUS, encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return (doc.get("drafts", {}).get(rel_path) or {}).get("status")


def open_drafts(days=14):
    """Drafts of the last `days` still waiting to go out, for brief.py."""
    try:
        doc = json.load(open(STATUS, encoding="utf-8"))
    except (OSError, ValueError):
        return []
    cutoff = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
    return sorted((k, v.get("count") or "no address to check")
                  for k, v in doc.get("drafts", {}).items()
                  if v.get("status") in ("open", "partly", "unknown")
                  and v.get("made", "") >= cutoff)


if __name__ == "__main__":
    sys.exit(main())
