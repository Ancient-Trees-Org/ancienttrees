#!/usr/bin/env python3
"""What happens when an ambassador goes quiet: a hello, a question, a reminder.

Hidde, 2026-12-22, on a list of ambassadors who never came back: sixty days was
"best snel", "mensen kunnen even druk zijn", and then his own ladder: "6 maanden
geen teken mail dan 1 maand nog een mail en dan na 1 maand weghalen?", with "na
de 1e 3 maanden ook al een mail?".

    3 months without a sign   a friendly mail with one easy question, no badge talk
    6 months                  would you still like to be our ambassador?
    a month after that        a reminder that names the badge coming off
    a month after that        the badge comes off, no mail

ANY SIGN STARTS THE COUNT AGAIN: signing in, adding, saving, voting, liking,
searching, or a mail back ("I'm busy" included). Each step counts from the mail
before it, so a mail held by the week's rest moves the later steps too and
nobody loses a badge without both mails.

NOTHING IS SENT OR TAKEN OFF ON A GUESS. A table or a mailbox that cannot be
read stops the run: silence we could not measure is not silence. One person is
one mail, however many places they have. Mail ambassadors without an account
are left to Hidde, and so is everybody under "quiet_by_hand" in
data/ambassadors.json (people he writes with himself); those are printed.

    python3 scripts/ambassador_quiet.py            # who is where, sends nothing
    python3 scripts/ambassador_quiet.py --send     # nightly.yml
    python3 scripts/ambassador_quiet.py --texts    # the three mails
    python3 scripts/test_ambassador_quiet.py
"""
import datetime
import email
import email.utils
import json
import os
import sys
from email.message import EmailMessage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ambassador  # noqa: E402
import mailer  # noqa: E402
import people  # noqa: E402

# Hidde reads the three texts first (2026-12-22). Until this is True, --send
# does nothing at all: no mail leaves and no badge comes off.
APPROVED = False

HELLO_DAYS, ASK_DAYS, STEP_DAYS = 91, 182, 30

SUBJECTS = {"hello": "The trees of {place}",
            "ask": "Still our ambassador for {place}?",
            "remind": "Your ambassador badge for {place}"}
SIGN_OFF = "\n\nHidde\nAncient Trees\n"
BODIES = {
    "hello": "Hi,\n\nThanks for being our ambassador for {place}. {question}\n{link}\n\n"
             "Whenever you have time, just reply to this mail." + SIGN_OFF,
    "ask": "Hi,\n\nIt's been a while, and that's fine, everybody gets busy. "
           "Would you still like to be our ambassador for {place}?\n\n"
           "Just reply to this mail and you keep the badge, also if you don't have time right now."
           + SIGN_OFF,
    "remind": "Hi,\n\nLast month I asked if you'd still like to be our ambassador for {place}. "
              "If you do, just reply to this mail and nothing changes.\n\n"
              "If I don't hear from you, I'll take the badge off in a month. "
              "You're welcome back whenever you like." + SIGN_OFF,
}

# (table, the column with the account, the column with the moment)
SIGNS = [("visited", "user_id", "created_at"), ("sightings", "user_id", "updated_at"),
         ("submissions", "user_id", "created_at"), ("tree_reports", "user_id", "created_at"),
         ("tree_notes", "user_id", "created_at"), ("tree_votes", "user_id", "updated_at"),
         ("photo_likes", "user_id", "created_at"), ("saves", "user_id", "created_at"),
         ("wishes", "user_id", "created_at"), ("walks", "user_id", "updated_at"),
         ("recent_searches", "user_id", "searched_at"), ("follows", "follower", "created_at"),
         ("profiles", "user_id", "activity_seen_at")]


def _day(s):
    return datetime.date.fromisoformat(s[:10])


def next_step(state, sign, today):
    """(what to do now or None, the state to keep). `state` holds the day each
    mail went; `sign` is the last day we saw this person."""
    mails = [state[k] for k in ("hello", "ask", "remind") if state.get(k)]
    if mails and sign >= _day(max(mails)):
        state = {}  # they came back after our mail: the count starts again
    quiet = (today - sign).days
    if state.get("remind"):
        return ("remove" if (today - _day(state["remind"])).days >= STEP_DAYS else None), state
    if state.get("ask"):
        return ("remind" if (today - _day(state["ask"])).days >= STEP_DAYS else None), state
    if state.get("hello"):
        ready = quiet >= ASK_DAYS and (today - _day(state["hello"])).days >= STEP_DAYS
        return ("ask" if ready else None), state
    return ("hello" if quiet >= HELLO_DAYS else None), state


def place_words(names):
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def hello_question(slug, place, trees, urls):
    """One easy thing: a pin that is still rough, else what is missing. Never
    a photograph of one tree, which reads as pushy (Hidde, 2026-12-21)."""
    for t in trees:
        if t.get("location_precision") == "approximate" and urls.get(t["id"]):
            return (f"Could you help me with one thing: is {t['name']} in the right spot on the map?",
                    ambassador.BASE_URL + urls[t["id"]])
    return f"Is there a tree in {place} that we're still missing?", ambassador._list_link(slug)


def mail_text(step, slugs, names):
    place = place_words(names)
    question = link = ""
    if step == "hello":
        question, link = hello_question(slugs[0], names[0], ambassador._trees(slugs[0]), ambassador._tree_urls())
    return SUBJECTS[step].format(place=place), BODIES[step].format(place=place, question=question, link=link)


def last_signs(uids):
    """{account: last day seen}. Raises when a table cannot be read."""
    seen = {}

    def note(uid, moment):
        if uid in uids and moment and moment[:10] > seen.get(uid, ""):
            seen[uid] = moment[:10]
    ids = ",".join(sorted(uids))
    for table, who, col in SIGNS:
        for r in ambassador._req(f"/rest/v1/{table}?select={who},{col}&{who}=in.({ids})") or []:
            note(r[who], r[col])
    addresses, page = {}, 1
    while True:
        got = (ambassador._req(f"/auth/v1/admin/users?per_page=1000&page={page}") or {}).get("users") or []
        for u in got:
            if u["id"] in uids:
                note(u["id"], u.get("last_sign_in_at"))
                addresses[u["id"]] = (u.get("email") or "").strip().lower()
        if len(got) < 1000:
            break
        page += 1
    return seen, addresses


def last_replies(addresses, since):
    """{address: last day they mailed us}, from the mailbox (headers only,
    read-only) and the reply log. Raises when the mailbox cannot be read."""
    out = {}
    with open(os.path.join(ambassador.ROOT, "data", "outreach-replies.json"), encoding="utf-8") as fh:
        for r in json.load(fh).get("replies", []):
            a = (r.get("to_address") or "").strip().lower()
            if a in addresses and r.get("date"):
                out[a] = max(out.get(a, ""), r["date"][:10])
    import google_gate  # the one door to Google, with its ceiling
    from imap_folders import folder
    box = google_gate.mailbox()
    for name in ('"[Gmail]/All Mail"', '"[Gmail]/Spam"'):
        if box.select(folder(box, name), readonly=True)[0] != "OK":
            raise OSError(f"mailbox folder {name} cannot be read")
        for a in addresses:
            ok, data = box.search(None, f'(FROM "{a}" SINCE {since.strftime("%d-%b-%Y")})')
            if ok != "OK":
                raise OSError("mailbox search refused")
            for mid in data[0].split()[-3:]:
                raw = box.fetch(mid, "(BODY.PEEK[HEADER.FIELDS (DATE)])")[1][0][1]
                when = email.utils.parsedate_to_datetime(email.message_from_bytes(raw)["Date"])
                out[a] = max(out.get(a, ""), when.date().isoformat())
    return out


def _load():
    with open(ambassador.FILE, encoding="utf-8") as fh:
        return json.load(fh)


def _save(doc):
    with open(ambassador.FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


def _keep(ref, state):
    """Write one person's state at once, on the file as it stands now."""
    doc = _load()
    quiet = doc.setdefault("quiet", {})
    if state:
        quiet[ref] = state
    else:
        quiet.pop(ref, None)
    _save(doc)


def _log(what, names):
    """A line for the daily digest: whose badge came off, and whom Hidde
    writes to himself. Place names only, the file is public."""
    doc = _load()
    doc.setdefault("quiet_log", []).append(
        {"date": datetime.date.today().isoformat(), "place": place_words(names), "what": what})
    _save(doc)


def send_mail(addr, subject, body, ref, creds):
    """True when it went. Asks the send log first, writes it right after."""
    import sent_once
    from contributor_reply import mailcheck_ok
    ok, why = mailcheck_ok(body, app_user=True)
    if not ok:
        print(f"  held by mailcheck\n{why}")
        return False
    seen = sent_once.check(addr, subject, ref)
    if seen != "send":
        # "sent": it went and only our ledger missed it, so the step stands.
        print("  send log unreadable, nothing sent" if seen == "blind" else "  this mail went already (send log)")
        return seen == "sent"
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = creds["FROM"], addr, subject
    msg.set_content(body)
    try:
        with mailer.connect(creds, timeout=60, kind=mailer.EXPECTED) as server:
            server.send_message(msg)
    except Exception as ex:
        print(f"  not now ({ex.__class__.__name__})")  # the week's rest: a later knock
        return False
    sent_once.record({"date": datetime.date.today().isoformat(), "to": addr, "outlet": "ambassador quiet",
                      "subject": subject, "batch": "ambassador-quiet", "sighting_id": ref})
    return True


def run(send, today=None):
    import ours
    today = today or datetime.date.today()
    # A stale key makes every people code new, so nobody's ledger would match.
    if people.accounts() is None:
        print("ambassador_quiet: the service key cannot read the accounts; nothing done")
        return 1
    if send and not APPROVED:
        print("ambassador_quiet: the texts are not approved yet; nothing read, nothing sent")
        return 0
    doc = _load()
    if send and doc.get("quiet_checked") == today.isoformat():
        print("ambassador_quiet: the mailbox was already asked today")
        return 0
    who = {}
    for e in doc.get("ambassadors", []):
        if e.get("user_id") and not ours.is_ours(e["user_id"]):
            who.setdefault(e["user_id"], []).append(e)
    if not who:
        print("ambassador_quiet: no ambassadors with an account")
        return 0
    try:
        seen, addresses = last_signs(set(who))
        for uid, places in who.items():
            seen[uid] = max([seen.get(uid, "")] + [p["since"] for p in places])
        # The mailbox is asked only about people a step is due for, and at most
        # once a day: every login counts (data/google-touch.json).
        due = {addresses[u] for u in who if addresses.get(u)
               and next_step(doc.get("quiet", {}).get(people.ref(u), {}), _day(seen[u]), today)[0]}
        replies = last_replies(due, today - datetime.timedelta(days=400)) if due else {}
    except Exception as ex:
        print(f"ambassador_quiet: could not read every sign ({ex.__class__.__name__}: {ex}); nothing done")
        return 1
    creds = {k: os.environ.get(f"OUTREACH_{k}") for k in ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS", "FROM")}
    live = send and all(creds.values())
    if live and "burgmans.hidde" in creds["FROM"].lower():
        print("REFUSED: a mail would go out under a personal address")
        return 1
    if live and due:
        doc["quiet_checked"] = today.isoformat()
        _save(doc)
    by_hand = set(doc.get("quiet_by_hand", []))
    mailed = removed = 0
    for uid, places in sorted(who.items(), key=lambda kv: seen[kv[0]]):
        ref, addr = people.ref(uid), addresses.get(uid)
        sign = _day(max(seen[uid], replies.get(addr, "")))
        before = doc.get("quiet", {}).get(ref, {})
        step, state = next_step(before, sign, today)
        if state != before and live:
            _keep(ref, state)
        if not step:
            continue
        slugs, names = [p["place_slug"] for p in places], [p["place_name"] for p in places]
        print(f"quiet {ref[:8]} / {place_words(names)}: last sign {sign}, next: {step}")
        if ref in by_hand:
            print("  Hidde writes with this person himself; left to him")
            if live and not state.get(step):
                _log("by hand: " + step, names)
                _keep(ref, {**state, step: today.isoformat()})
            continue
        if not live:
            continue
        if step == "remove":
            for slug in slugs:
                ambassador.revoke(uid, slug)
            _keep(ref, None)
            _log("badge off", names)
            removed += 1
            continue
        if not addr:
            print("  no address")
            continue
        subject, body = mail_text(step, slugs, names)
        if send_mail(addr, subject, body, f"quiet-{step}-{sign}", creds):
            _keep(ref, {**state, step: today.isoformat()})
            mailed += 1
    print(f"ambassador_quiet: {len(who)} ambassador(s) read, {mailed} mail(s) sent, {removed} person(s) lost the badge")
    return 0


if __name__ == "__main__":
    if "--texts" in sys.argv:
        for s in ("hello", "ask", "remind"):
            print("Subject: %s\n\n%s\n=====" % mail_text(s, ["leuven"], ["Leuven"]))
        sys.exit(0)
    sys.exit(run("--send" in sys.argv))
