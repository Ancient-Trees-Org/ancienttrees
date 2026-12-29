"""One door for every mail we send, and one rule for which route it takes:
signed for ancienttrees.app (Resend) where it matters, Gmail for the rest.
The rule since 2026-11-16 is above wants_resend(); what follows is how it grew.

Why (2026-10-12): every mail went out through Hidde's Gmail wearing
info@ancienttrees.app, and Gmail signs such mail for gmail.com, never for our
domain. Yahoo refused it outright ("sender is unauthenticated ... DKIM"), and
other providers are free to file it as spam without saying so. Resend signs
with a DKIM key published under resend._domainkey.ancienttrees.app (set up at
TransIP the same day, with a DMARC record beside it).

So (until 2026-11-16): when RESEND_SMTP_* is set, mail left through Resend;
otherwise through OUTREACH_SMTP_* exactly as before, so a machine without the
new key keeps working. Today the rule picks per mail and either route stands
in for the other. Gmail is still the inbox (Google Workspace since 2026-11-23), and a
mail sent through Resend never lands in Gmail's Sent folder by itself, which
outreach_inbox.py reads to know what was answered. keep_copy() puts it there.

    server = mailer.connect(creds, kind=mailer.EXPECTED)  # or FIRST (default)
    server.send_message(msg)             # sends, then files a copy in Sent
    server.quit()

ONE REST PERIOD ACROSS EVERY ROUTE (Hidde, 2026-10-25: "we hebben die porto
dude nu in totaal 3 keer gemaild kun je in het vervolg altijd checken voor je
mailt of we niet iemand al eerder hebben gemaild"). Five scripts send mail
(outreach batches, ambassador invitation, editor mail and heads-up, reader
replies, photo-live and congratulation mails) and each guarded only its own
history, so one person could hear from three of them in a week. Every one of
them sends through this door, so the check lives here: an address that got any
mail logged in data/outreach-sent.json in the last RECENT_DAYS is refused with
RecentlyMailed. The automatic routes catch it and try again on a later knock.
Let through without the check: a reply in a thread (In-Reply-To set), and a
caller that passes recent_ok, a sentence saying why (an answer to a message
the person just sent us).
"""
import datetime
import imaplib
import json
import os
import smtplib
import time
from email.utils import formatdate, make_msgid, parseaddr

import log_safe

log_safe.install()  # on GitHub no script that mails prints an address

SENT_LOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "outreach-sent.json")
RECENT_DAYS = 7


class RecentlyMailed(Exception):
    pass


class SentByAnotherRun(RecentlyMailed):
    pass


# ONE MAIL, NOT TWO, WHEN TWO RUNS OVERLAP (Hidde, 2026-11-29: "hoe zorgen we
# dat we niet meer dubbel mailen"). Between 2026-11-15 and 11-28 eleven readers
# got the same "Your tree is on Ancient Trees" twice, three got "Fixed, thanks
# to you" twice, and seven ambassador mails went twice: the knock, the reader
# judge and tell-readers.yml each read who was mailed from files in their own
# checkout, which learn of another run's mail only when that run commits.
# So every send also reads, right before it goes, a small list of the last two
# days' mails kept in the private store, and writes its own line there the
# moment it has gone. The same address with the same subject on that list is
# refused; a reply in a thread (In-Reply-To) is not, its subject repeats on
# purpose. The list unreadable: the mail goes, as before, and says so.
RECENT_STORE = "data/outreach-recent-mail.json"
RECENT_HOURS = 36


def _store():
    import sys as _sys
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in _sys.path:
        _sys.path.insert(0, here)
    import private_store
    return private_store


def recent_mail():
    """The last RECENT_HOURS of sends from every run, read fresh; None when unreadable."""
    try:
        got = _store().remote([RECENT_STORE]).get(RECENT_STORE)
        return json.loads(got).get("sent", []) if got else []
    except BaseException as e:  # private_store exits without a key
        print(f"mailer: recent-mail list not read ({type(e).__name__}); sending without it")
        return None


def sent_elsewhere(recent, to, subject, now=None):
    """The entry on `recent` that already carries this address and subject, or None."""
    now = now or time.time()
    to, subject = (to or "").strip().lower(), (subject or "").strip()
    for e in recent or []:
        if (e.get("to") == to and (e.get("subject") or "").strip() == subject
                and now - float(e.get("at") or 0) < RECENT_HOURS * 3600):
            return e
    return None


def note_sent(to, subject):
    """Add this send to the shared list at once, so a run starting a minute later sees it."""
    try:
        store = _store()
        got = store.remote([RECENT_STORE]).get(RECENT_STORE)
        sent = json.loads(got).get("sent", []) if got else []
        now = time.time()
        sent = [e for e in sent if now - float(e.get("at") or 0) < 48 * 3600]
        sent.append({"to": (to or "").strip().lower(), "subject": (subject or "").strip(),
                     "at": now, "run": os.environ.get("GITHUB_RUN_ID") or "local"})
        body = json.dumps({"_note": "mailer.py: sends of the last two days, every run; see RECENT_STORE",
                           "sent": sent}, ensure_ascii=False, indent=1)
        store.req("/rest/v1/private_files?on_conflict=path", "POST",
                  [{"path": RECENT_STORE, "content": body}],
                  prefer="resolution=merge-duplicates,return=minimal")
    except BaseException as e:
        print(f"mailer: could not note the send on the shared list ({type(e).__name__})")


def plain(addr):
    """One mailbox, one spelling: without a +tag, and without dots at Gmail.
    2026-12-28: somebody we had already written with got a first mail at
    their address with a +tag, because every check compared the address letter by letter."""
    name, at, dom = (addr or "").strip().lower().partition("@")
    name = name.split("+")[0] or name
    if dom in ("gmail.com", "googlemail.com"):
        name = name.replace(".", "")
    return name + at + dom


def last_sent(addr, days=RECENT_DAYS):
    """The latest logged mail to this address within `days`, or None. A missing
    log answers None: the routes that send pull it first (nightly.yml)."""
    addr = plain(addr)
    try:
        sent = json.load(open(SENT_LOG, encoding="utf-8")).get("sent", [])
    except (OSError, ValueError):
        return None
    since = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
    hits = [s for s in sent if plain(s.get("to")) == addr and (s.get("date") or "") >= since]
    return max(hits, key=lambda s: s.get("date") or "") if hits else None


# SIGNED WHERE IT MATTERS, GMAIL FOR THE REST (Hidde, 2026-11-16, "ok how to
# set up this", after the Guardian day: 71 email sign-ups in four hours, and
# Resend's free plan stops at 100 a day and 3,000 a month). One rule for every
# mail we send, here and in the Supabase hook (supabase/functions/send-email):
#   - an address on Yahoo's servers: Resend, whatever the mail, because Yahoo
#     refuses mail not signed for our domain;
#   - a first mail to a stranger (outreach, press: kind FIRST): Resend, because
#     unsigned cold mail goes to spam without a bounce;
#   - mail somebody asked for or expects (sign-in, welcome, a reply to them, a
#     congratulation, an ambassador mail: kind EXPECTED): Gmail, so a press-day
#     peak never eats Resend's allowance.
# Either route full or down: the other one. The Yahoo list is written twice,
# here and in the hook; qa's check_one_mail_route_rule() keeps them equal.
FIRST, EXPECTED = "first", "expected"
YAHOO_FAMILY = ("yahoo", "ymail", "rocketmail", "aol", "aim", "verizon", "att",
                "sbcglobal", "bellsouth", "frontier", "sky")


def on_yahoo(addr):
    """True for an address whose mail Yahoo's servers receive."""
    domain = (addr or "").strip().lower().rpartition("@")[2]
    return domain.split(".")[0] in YAHOO_FAMILY


# APPLE'S RELAY TOO (2026-11-17): a Sign in with Apple address
# (…@privaterelay.appleid.com) forwards only mail signed for a domain registered
# with Apple, so replies through Gmail bounced "Address not found" the day after
# the split. Written twice as well, here and in the hook, kept equal by qa.
# BT the same evening: the welcome mail to a btinternet.com address through
# Gmail was refused "550 User unknown", while Hidde's own Gmail mail to the same
# address an hour later went through. So BT's addresses go signed too.
SIGNED_ONLY_DOMAINS = ("privaterelay.appleid.com", "btinternet.com", "btopenworld.com", "talk21.com")


def on_apple_relay(addr):
    domain = (addr or "").strip().lower().rpartition("@")[2]
    return domain in SIGNED_ONLY_DOMAINS


def wants_resend(addr, kind):
    return kind == FIRST or on_yahoo(addr) or on_apple_relay(addr)


def _resend_route():
    host = os.environ.get("RESEND_SMTP_HOST")
    if host and os.environ.get("RESEND_SMTP_PASS"):
        return (host, int(os.environ.get("RESEND_SMTP_PORT") or 587),
                os.environ.get("RESEND_SMTP_USER") or "resend", os.environ["RESEND_SMTP_PASS"])
    return None


# NO COPY IN SENT (Hidde, 2026-11-29, "Ja, bouw stap 1"): in the week after
# the ban this copy was about 20 of the ~30 Google logins a day, each from a
# GitHub server in the US with an app password, the pattern most like a bot,
# and it bought only a thread view. What a script sent is in the send log
# (data/outreach-sent.json), which outreach_inbox.py and sent_drafts.py read
# for "answered"; the Sent folder holds what Hidde types himself. True brings
# the copy back.
KEEP_COPY = False


def keep_copy(msg):
    """File a sent mail in Gmail's Sent folder, read with the same app password
    the inbox reader uses. Never raises: a missing copy costs a thread view,
    not the send. Off while KEEP_COPY is False.

    Through google_gate.mailbox() (2026-11-24): it logged in once for every
    mail, 367 times on 2026-11-20 from GitHub's servers, the pattern that came
    before Google disabled the Gmail. Now one connection serves the whole run,
    a refused login is never tried again, and a dropped one at most once."""
    if not KEEP_COPY:
        return
    user = os.environ.get("OUTREACH_SMTP_USER") or ""
    pw = os.environ.get("OUTREACH_SMTP_PASS")
    # The mailbox moved from Gmail to Workspace on 2026-11-23; both are Google IMAP.
    if not (user.endswith(("@gmail.com", "@ancienttrees.app")) and pw):
        return
    import google_gate
    from imap_folders import folder
    for attempt in (1, 2):
        try:
            box = google_gate.mailbox()
            box.append(folder(box, '"[Gmail]/Sent Mail"'), "\\Seen",
                       imaplib.Time2Internaldate(time.time()), msg.as_bytes())
            return
        except imaplib.IMAP4.error as e:
            # Refused, or the gate's ceiling: another try would only repeat it.
            print(f"mailer: sent, but no copy in Gmail's Sent folder ({type(e).__name__})")
            return
        except Exception as e:  # noqa: BLE001 (a dropped connection: one fresh try)
            google_gate._close()
            if attempt == 2:
                print(f"mailer: sent, but no copy in Gmail's Sent folder ({type(e).__name__})")


# A COPY OF EVERY REPLY IN HIS INBOX THREAD (Hidde, 2026-12-06: "ik niet in mn
# gmail kan zien of emails beantwoord zijn", "het staat niet onder de mail dus
# moet ik ze bij elkaar gaan zoeken"; "ja"): a reply in a thread that goes
# through Resend carries a Bcc to this address. To Google it is incoming mail,
# no login and nothing sent through Google, and its In-Reply-To and References
# put it under the mail it answers. His Gmail filter on this address skips the
# inbox and labels it. Replies only; "" turns it off.
THREAD_COPY = "info+verstuurd@ancienttrees.app"


def add_thread_copy(msg):
    """Bcc THREAD_COPY on a reply (In-Reply-To set). smtplib takes Bcc into the
    envelope and leaves the header out of what goes over the wire."""
    if not THREAD_COPY or not msg["In-Reply-To"] or msg["Bcc"]:
        return
    if parseaddr(msg["To"] or "")[1].lower().endswith("@ancienttrees.app"):
        return
    msg["Bcc"] = THREAD_COPY


def _gmail_route(creds):
    """The old route (OUTREACH_SMTP_*), or None when this machine has none."""
    if not creds or not creds.get("SMTP_HOST") or not creds.get("SMTP_PASS"):
        return None
    return (creds["SMTP_HOST"], int(creds.get("SMTP_PORT") or 587), creds["SMTP_USER"], creds["SMTP_PASS"])


def _open(host, port, user, pw, timeout):
    smtp = smtplib.SMTP(host, port, timeout=timeout)
    smtp.starttls()
    smtp.login(user, pw)
    return smtp


# What a server says when it will not take a mail (Resend's free plan stops at
# 100 a day; Gmail stops at about 500): an SMTP refusal. A dropped connection
# is not on the list, because the mail may have left and the other route would
# send it twice.
_REFUSED = (smtplib.SMTPResponseException, smtplib.SMTPRecipientsRefused)


class ReserveKept(smtplib.SMTPException):
    """Nothing sent: the only route left is Resend's sign-in reserve. A batch
    stops here and sends the rest another day."""


class _Server:
    """Both routes, opened when first needed, each mail on the route the rule
    gives it (wants_resend), the other route when that one refuses or cannot be
    reached. GMAIL WHEN RESEND IS FULL (Hidde, 2026-11-16, "Yes, add fallback",
    after the Guardian wave took Resend to 80% of its 100 a day): once a route
    has refused, the rest of this connection skips it. Mail through Gmail is
    unsigned for our domain, so on a full day Yahoo bounces it; everyone else
    hears from us the same day."""

    def __init__(self, creds=None, timeout=30, kind=FIRST, resend_left=None, google=True):
        self._creds, self._timeout, self._kind = creds, timeout, kind
        # NO BATCH THROUGH A GOOGLE MAILBOX (Hidde, 2026-11-23 "eens", after
        # Google blocked his Gmail; 2026-11-24 "lijkt me een slecht idee", after
        # the night run still sent 100 Android invitations through Workspace).
        # google=False closes the Gmail/Workspace route for this connection:
        # what Resend cannot take waits for a later knock.
        self._google = google
        # RESEND'S RESERVE (Hidde, 2026-11-19, "ja graag", after a batch filled
        # Resend's 100 a day and Yahoo's sign-in mail had nowhere to go): a mail
        # that wants Resend only because it is a first mail to a stranger may
        # use `resend_left` more of today's allowance, then goes through Gmail.
        # Addresses that need a signed mail (Yahoo, Apple relay, BT) always get
        # Resend; that is what the reserve is kept for. None = no limit.
        self._resend_left = resend_left
        self._open_smtp = {}      # "resend" | "gmail" -> smtplib.SMTP
        self._dead = set()        # routes that refused or could not be reached

    def _route(self, name):
        if name != "resend" and not self._google:
            return None
        return _resend_route() if name == "resend" else _gmail_route(self._creds)

    def _conn(self, name):
        if name in self._dead or not self._route(name):
            return None
        if name not in self._open_smtp:
            try:
                self._open_smtp[name] = _open(*self._route(name), self._timeout)
            except (smtplib.SMTPException, OSError) as e:
                print(f"mailer: {name} unreachable ({type(e).__name__}); trying the other route")
                self._dead.add(name)
                return None
        return self._open_smtp[name]

    def _send(self, name, msg):
        if name == "resend":
            add_thread_copy(msg)
        self._conn(name).send_message(msg)
        if name == "resend":
            keep_copy(msg)  # Gmail files its own mail in Sent

    def send_message(self, msg, recent_ok=None):
        to = parseaddr(msg["To"] or "")[1]
        if not recent_ok and not msg["In-Reply-To"]:
            prior = last_sent(to)
            if prior:
                raise RecentlyMailed(
                    f"{to} already had a mail on {prior.get('date')} "
                    f"({prior.get('batch') or prior.get('outlet') or '?'}: {(prior.get('subject') or '')[:60]}); "
                    f"{RECENT_DAYS}-day rest across every route")
        repeat_ok = bool(msg["X-Repeat-Ok"])  # a batch's "repeat_ok": a deliberate resend
        if repeat_ok:
            del msg["X-Repeat-Ok"]
        if not msg["In-Reply-To"] and not repeat_ok:
            twin = sent_elsewhere(recent_mail(), to, msg["Subject"])
            if twin:
                raise SentByAnotherRun(
                    f"{to} already got '{msg['Subject']}' from run {twin.get('run')}; not sent twice")
        if not msg["Date"]:
            msg["Date"] = formatdate(localtime=True)
        if not msg["Message-ID"]:
            msg["Message-ID"] = make_msgid(domain="ancienttrees.app")
        order = ["resend", "gmail"] if wants_resend(to, self._kind) else ["gmail", "resend"]
        needs_signed = on_yahoo(to) or on_apple_relay(to)
        last_refusal = None
        kept_reserve = False
        for name in order:
            # THE RESERVE HOLDS FOR A SPILL TOO (2026-11-20, wave 3 of the
            # Android invitation): an "expected" batch went through Gmail until
            # Gmail's daily limit, then the other 97 of it fell to Resend and
            # used up the 100 that sign-in mail needs. Any mail that does not
            # need a signature uses Resend only within `resend_left`, whether it
            # wanted Resend by kind or lands there because Gmail refused.
            unsigned_resend = name == "resend" and not needs_signed
            if unsigned_resend and self._resend_left is not None and self._resend_left <= 0:
                kept_reserve = True
                continue  # the rest of Resend's day is the sign-in reserve
            if self._conn(name) is None:
                continue
            try:
                self._send(name, msg)
                note_sent(to, msg["Subject"])
                if unsigned_resend and self._resend_left is not None:
                    self._resend_left -= 1
                return name
            except _REFUSED as e:
                # ONE BAD ADDRESS IS NOT A FULL ROUTE (2026-12-13, Android
                # wave 3: "donaldofirth@gmaj" stopped the batch after 174 of
                # 1,872 and took Resend down for the rest of the run). A
                # refusal of the recipient alone is about this address: the
                # route stays open and the caller skips it.
                if isinstance(e, smtplib.SMTPRecipientsRefused):
                    print(f"mailer: {name} refused the address {to} ({str(e)[:120]}); route stays open")
                    raise
                print(f"mailer: {name} refused ({type(e).__name__} {str(e)[:120]}); trying the other route")
                self._dead.add(name)
                last_refusal = e
        if kept_reserve:
            raise ReserveKept(f"{to}: the other route refused today and Resend's rest is kept for sign-in mail")
        if last_refusal is not None:
            raise last_refusal
        raise smtplib.SMTPServerDisconnected("no mail route reachable on this machine")

    def check(self):
        """Log in on the route this kind of mail takes first (the other when
        that one is down) and say which, or raise: a transport probe that
        sends nothing."""
        order = ["resend", "gmail"] if self._kind == FIRST else ["gmail", "resend"]
        for name in order:
            if self._conn(name) is not None:
                return name
        raise smtplib.SMTPServerDisconnected("no mail route reachable on this machine")

    def quit(self):
        for smtp in self._open_smtp.values():
            try:
                smtp.quit()
            except Exception:  # noqa: BLE001
                pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.quit()


# RESEND PRO SINCE 2026-11-20 (Hidde, "Yes, Pro", after wave 3 filled his
# Gmail's daily limit and Resend's free 100 the same afternoon and no sign-in
# mail could go out): 50,000 a month, no daily cap. RESEND_DAY is that month
# spread over its days; strangers still get only part of it, so a wave can
# never take the room sign-in mail needs.
RESEND_DAY = 1600           # 50,000 a month / 31
# 3,000, was 1,000 (Hidde, 2026-12-13: "we dont have an actual limit right",
# when the Android wave 3 stopped at 998 of 1,871; December had used about
# 1,750 of the 50,000). Only a guard against a runaway run now.
RESEND_FOR_STRANGERS = 3000


def resend_left_for_strangers(sent_log, today):
    """How many first mails to strangers may still go through Resend today,
    read from the routes logged in data/outreach-sent.json (`route`)."""
    used = sum(1 for s in sent_log.get("sent", [])
               if s.get("date") == today and s.get("route") == "resend")
    return max(0, RESEND_FOR_STRANGERS - used)


# ALL AUTOMATIC MAIL THROUGH RESEND (Hidde, 2026-11-24, "Ja, doe het"):
# Google blocked his Gmail on 2026-11-23 after a week of 250 to 400 machine
# mails a day through it, and the night run then sent 100 more through the
# Workspace mailbox. With Resend Pro (50,000 a month) there is room, so no
# script sends through a Google mailbox; Google sees only the mail Hidde
# types himself. True brings the Gmail/Workspace route back as it was.
GOOGLE_ROUTE = False


def connect(creds, timeout=30, kind=FIRST, resend_left=None, google=None):
    """A sender for one batch. `kind` is FIRST for a first mail to a stranger
    (the default, signed) and EXPECTED for mail a person asked for or expects.
    Connections open on the first mail that needs them, so a machine without
    one of the two routes still sends through the other."""
    if google is None:
        google = GOOGLE_ROUTE
    if not _resend_route() and not (google and _gmail_route(creds)):
        raise smtplib.SMTPServerDisconnected("no mail route configured on this machine")
    return _Server(creds, timeout, kind, resend_left, google)
