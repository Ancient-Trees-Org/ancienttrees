#!/usr/bin/env python3
"""Android launch mails to the waitlist, and the reminders after: who gets one.

Hidde, 2026-12-12 ("kunnen we op n manier bijhouden wie van de mailinglist al
binnen is zodat we die niet nog een herinnering gan sturen?", then "Ja, nu
al"): somebody on the waitlist who has an account is in, so no launch mail and
no reminder goes to them. An account is matched on its email address; a person
who signed in with another address than the one on the waitlist still looks
"not in" and may get one reminder, which we accept.

  python3 scripts/android_waitlist.py --status
      per Android launch batch: sent, account made since, account before, none
  python3 scripts/android_waitlist.py --wave <batch-name> [--size 50]
      a new launch batch ON HOLD: newest waitlist sign-ups first, never in an
      android- batch, no mail in 7 days, no account, not on do-not-contact
  python3 scripts/android_waitlist.py --remind <batch-name> [--size 50]
      a reminder batch ON HOLD: got a launch mail 7+ days ago, still no account,
      never reminded; its text is the draft's "## Reminder" section, which
      Hidde has to have seen (the script refuses without it)

Batches are written to drafts/batches/ (private, gitignored; sync with
private_store.py push) with "status": "on_hold". Nothing is sent here: a
batch goes on his yes, by outreach_send.py or the knock. Prints counts only,
never an address. The account list fails closed: when it cannot be read, or
reads implausibly short, no batch is written.
Tests: scripts/test_android_waitlist.py.
"""
import argparse
import datetime
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

DRAFT = ROOT / "drafts/android-launch-mail-2026-12.md"
SENT_LOG = ROOT / "data/outreach-sent.json"
BATCHES = ROOT / "drafts/batches"
LAUNCH_PREFIX = "android-launch-"
REMIND_PREFIX = "android-remind-"
REST_DAYS = 7
OPT_OUT = "If you would rather not hear from us again, just say so."
OLD_OPT_OUT = "Rather not get mails like this? Reply and we'll take you off the list."
MIN_ACCOUNTS = 100  # fewer than this means the read went wrong


# Plainly mistyped domains on the waitlist, corrected before choosing (Hidde, 2026-12-12: "can
# you just fix the clear mistypes and use those email addresss", "and do this fix for the
# entire list"). Only a typo with one obvious reading; "hotmail.co", "gmaj" and real domains
# that merely look alike (ymail.com, live.it, email.com) are left as they are.
CLEAR_TYPOS = {
    "gmail": "gmail.com", "gmail.con": "gmail.com", "gmail.comm": "gmail.com",
    "gmail.coma": "gmail.com", "gmail.comb": "gmail.com", "gmail.comc": "gmail.com",
    "gmail.comf": "gmail.com", "gmail.comj": "gmail.com",
    "protonmail.con": "protonmail.com", "prptonmail.com": "protonmail.com",
    "libwro.it": "libero.it",
}


def fix_typo(address):
    a = (address or "").strip().lower()
    if "@" not in a:
        return a
    user, dom = a.rsplit("@", 1)
    return f"{user}@{CLEAR_TYPOS.get(dom, dom)}"


def blocked(address, do_not_contact):
    a = address.lower()
    return any(a == d.lower() or (d.startswith("@") and a.endswith(d.lower())) for d in do_not_contact)


def choose_wave(waitlist, accounts, sent, do_not_contact, today, size):
    """waitlist: addresses newest first. sent: send-log rows. Returns the addresses to mail."""
    # Only a LAUNCH mail counts as told: November's test invitations asked people to
    # join a closed test and never said the app was out (Hidde, 2026-12-13: "waarom
    # niet de rest?", 1,413 test-invited addresses without an account had no launch mail).
    android = {s["to"].lower() for s in sent if (s.get("batch") or "").startswith("android-launch")}
    since = (today - datetime.timedelta(days=REST_DAYS)).isoformat()
    recent = {s["to"].lower() for s in sent if s.get("to") and (s.get("date") or "") >= since}
    seen, pick = set(), []
    for e in waitlist:
        e = fix_typo(e)
        if not e or e in seen or e.endswith("@ancienttrees.app"):
            continue
        seen.add(e)
        if e in android or e in recent or e in accounts or blocked(e, do_not_contact):
            continue
        pick.append(e)
        if len(pick) == size:
            break
    return pick


def choose_reminders(accounts, sent, do_not_contact, today, size):
    """Who got a launch mail REST_DAYS+ ago, has no account, was never reminded and got nothing since."""
    launched = {}
    for s in sent:
        if (s.get("batch") or "").startswith(LAUNCH_PREFIX) and s.get("to"):
            launched.setdefault(s["to"].lower(), s.get("date") or "")
    reminded = {s["to"].lower() for s in sent if (s.get("batch") or "").startswith(REMIND_PREFIX) and s.get("to")}
    last = {}
    for s in sent:
        if s.get("to"):
            a = s["to"].lower()
            last[a] = max(last.get(a, ""), s.get("date") or "")
    cut = (today - datetime.timedelta(days=REST_DAYS)).isoformat()
    pick = []
    for e, d in sorted(launched.items(), key=lambda kv: kv[1]):
        if e in reminded or e in accounts or blocked(e, do_not_contact):
            continue
        if not d or d > cut or last.get(e, "") > cut:
            continue
        pick.append(e)
        if len(pick) == size:
            break
    return pick


def status_rows(accounts_since, sent):
    """accounts_since: {address: created day}. One row per Android launch or reminder batch."""
    out = {}
    for s in sent:
        b = s.get("batch") or ""
        if not (b.startswith(LAUNCH_PREFIX) or b.startswith(REMIND_PREFIX)) or not s.get("to"):
            continue
        r = out.setdefault(b, {"sent": 0, "account_since": 0, "account_before": 0, "none": 0})
        r["sent"] += 1
        made = accounts_since.get(s["to"].lower())
        if made is None:
            r["none"] += 1
        elif made >= (s.get("date") or ""):
            r["account_since"] += 1
        else:
            r["account_before"] += 1
    return out


def section(name):
    text = DRAFT.read_text()
    head = f"## {name}"
    if head not in text:
        return None
    part = text.split(head, 1)[1]
    part = part.split("\n## ", 1)[0]
    subject = part.split("Subject:", 1)[1].split("\n", 1)[0].strip()
    body = part.split("Subject:", 1)[1].split("\n", 1)[1].strip() + "\n"
    body = body.replace(OLD_OPT_OUT, OPT_OUT)
    if OPT_OUT not in body:
        body = body.rstrip("\n") + "\n\n" + OPT_OUT + "\n"
    return subject, body


def load_accounts():
    import people
    key = people.service_key()
    found, page = {}, 1
    while True:
        req = urllib.request.Request(f"{people.BASE}/auth/v1/admin/users?page={page}&per_page=1000",
                                     headers={"apikey": key, "Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(req, timeout=30) as r:
            users = json.load(r).get("users") or []
        for u in users:
            if u.get("email"):
                found[u["email"].lower()] = (u.get("created_at") or "")[:10]
        if len(users) < 1000:
            break
        page += 1
    if len(found) < MIN_ACCOUNTS:
        sys.exit(f"REFUSED: only {len(found)} accounts read; not choosing blind")
    return found


def load_waitlist():
    import inbox
    import supa_page
    key = inbox.load_key()
    h = {"apikey": key, "Authorization": "Bearer " + key}

    def fetch(path):
        if supa_page.wants_paging(path):
            return supa_page.read_all(fetch, path)
        req = urllib.request.Request(inbox.SUPA + path, headers=h)
        return json.load(urllib.request.urlopen(req, timeout=30))

    rows = fetch("/rest/v1/waitlist?select=email,source,created_at&order=created_at.desc")
    return [r.get("email") for r in rows if r.get("source") != "chain-test"]


def write_batch(name, outlet, subject, body, pick, note):
    out = BATCHES / f"{name}.json"
    if out.exists():
        sys.exit(f"REFUSED: {out} exists already")
    batch = {"batch": name, "kind": "expected", "status": "on_hold", "note": note,
             "mails": [{"to": e, "outlet": outlet, "subject": subject, "body": body} for e in pick]}
    out.write_text(json.dumps(batch, indent=1, ensure_ascii=False) + "\n")
    print(f"{len(pick)} mail(s) on hold in {out.relative_to(ROOT)}; push with private_store.py push")


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--status", action="store_true")
    g.add_argument("--wave")
    g.add_argument("--remind")
    ap.add_argument("--size", type=int, default=50)
    a = ap.parse_args()

    log = json.loads(SENT_LOG.read_text())
    sent, dnc = log["sent"], log.get("do_not_contact", [])
    today = datetime.date.today()
    accounts = load_accounts()

    if a.status:
        for b, r in sorted(status_rows(accounts, sent).items()):
            print(f"{b}: sent {r['sent']}, account since {r['account_since']}, "
                  f"account before {r['account_before']}, no account {r['none']}")
        return
    if a.wave:
        if not a.wave.startswith(LAUNCH_PREFIX):
            sys.exit(f"REFUSED: a wave's name starts with {LAUNCH_PREFIX}")
        subject, body = section("Version A: waitlist")
        pick = choose_wave(load_waitlist(), accounts, sent, dnc, today, a.size)
        write_batch(a.wave, "waitlist, Android launch", subject, body, pick,
                    "Newest waitlist sign-ups without an account, never had an Android mail, no mail in 7 days.")
        return
    if not a.remind.startswith(REMIND_PREFIX):
        sys.exit(f"REFUSED: a reminder's name starts with {REMIND_PREFIX}")
    text = section("Reminder")
    if not text:
        sys.exit("REFUSED: no '## Reminder' section in drafts/android-launch-mail-2026-12.md; Hidde sees the text first")
    pick = choose_reminders(accounts, sent, dnc, today, a.size)
    write_batch(a.remind, "waitlist, Android reminder", text[0], text[1], pick,
                "Got the Android launch mail 7+ days ago, still no account, never reminded.")


if __name__ == "__main__":
    main()
