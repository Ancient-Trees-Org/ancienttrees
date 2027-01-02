#!/usr/bin/env python3
"""A reply that asks us to stop mailing goes on the do-not-contact list by itself.

Hidde, 2026-12-14, "Yes, build 1", after Clare answered the Android launch mail
with "Please could you take me off your mailing list." The inbox read only
printed such mails, so a person had to notice them and add the address by
hand. Now scripts/outreach_inbox.py hands every mail from a person in the last
OPT_OUT_DAYS to `check()`; when their own words (quoted text cut off) ask to
be taken off, the address joins `do_not_contact` in data/outreach-sent.json,
which every sending script reads before it sends. No reply goes out: the usual
way is simply to stop. The digest page shows each one for a week, so a
question that only looked like a no can be undone.

    python3 scripts/opt_out.py --list            # the last 30 days
    python3 scripts/opt_out.py --undo <address>  # off the list again, never re-added from that mail

The ledger, data/outreach-opt-outs.json, holds addresses, so it is private
(private_store.py, data/outreach-*.json) and never committed. It is keyed by
Message-ID, so a mail is judged once and an undo sticks.

Test: python3 scripts/test_opt_out.py
"""
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import send_log  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SENT_LOG = os.path.join(ROOT, "data", "outreach-sent.json")
LEDGER = os.path.join(ROOT, "data", "outreach-opt-outs.json")
OPT_OUT_DAYS = 14      # how far back the inbox read looks for a no
SHOW_DAYS = 7          # how long the digest shows one

# Their words, in our eight languages. A phrase, never a lone word like "stop"
# or "remove", which a reader uses about a tree ("please remove the wrong pin").
PHRASES = [
    # English
    r"take me off", r"take my (e-?mail|address|name) off", r"remove me from",
    r"remove my (e-?mail|address|name)", r"unsubscribe", r"opt me out", r"opt out",
    r"stop (e-?mailing|sending|writing to|contacting) me", r"no more (e-?mails|mails)",
    r"(do not|don'?t) (e-?mail|mail|contact|write to) me",
    r"off (your|the) (mailing|e-?mail|mail) ?list", r"not (to )?(receive|get) (any )?(more|further) (e-?mails|mails)",
    # Dutch
    r"afmelden", r"uitschrijven", r"haal (me|mij) (van|uit)", r"verwijder (me|mij) (van|uit)",
    r"geen (e-?mails?|mails?) meer", r"(mail|e-?mail) (me|mij) niet meer",
    # German
    r"abmelden", r"austragen", r"keine (e-?mails?|mails?|nachrichten) mehr",
    r"(entfernen|streichen) sie mich", r"aus (dem|ihrem) verteiler",
    # French
    r"d[ée]sabonner", r"d[ée]sinscri", r"retirez[- ]moi", r"ne (plus|pas) recevoir",
    r"ne m'?(envoyez|[ée]crivez) plus",
    # Spanish
    r"darme de baja", r"dar(me)? de baja", r"no (quiero|deseo) recibir",
    r"(eliminadme|elim[ií]neme|borradme|b[oó]rreme) de",
    # Italian
    r"disiscriv", r"cancellatemi", r"(rimuovetemi|rimuovermi) da", r"non (voglio|desidero) (pi[uù] )?ricevere",
    # Portuguese
    r"descadastr", r"cancelar a (minha )?subscri", r"(remover-me|removam-me|retirem-me)",
    r"n[ãa]o (quero|desejo) (mais )?receber",
    # Japanese
    r"配信停止", r"登録解除", r"配信を停止", r"メールを停止",
]
PATTERN = re.compile("|".join("(?:%s)" % p for p in PHRASES), re.IGNORECASE)

# Where the quoted mail starts: everything below is ours, not theirs (our own
# footer offers a way to say no, so it must never count as their words).
QUOTE_START = re.compile(
    r"^\s*(on .+wrote:|op .+schreef.*:|am .+schrieb.*:|le .+a [ée]crit\s*:|el .+escribi[óo]:|"
    r"il .+ha scritto:|em .+escreveu:|-{2,}\s*original message|-{2,}\s*oorspronkelijk bericht|"
    r"from:\s|van:\s|von:\s|de:\s|da:\s|sent from my|verzonden vanaf)",
    re.IGNORECASE)


def own_words(text):
    """The part of a mail its writer typed: above the quote, without > lines."""
    kept = []
    for line in (text or "").splitlines():
        if QUOTE_START.match(line):
            break
        if line.lstrip().startswith(">"):
            continue
        kept.append(line)
    return "\n".join(kept)


def asks_off(subject, body):
    """The phrase with which a mail asks to be taken off, or None."""
    for text in (own_words(body), re.sub(r"^\s*((re|fw|fwd|aw|wg|antw)\s*:\s*)+", "", subject or "", flags=re.I)):
        m = PATTERN.search(text or "")
        if m:
            return m.group(0)
    return None


def _load(path, default):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return default


def _save(path, doc):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def judged(ledger=LEDGER):
    """Message-IDs already looked at as a possible no."""
    return {r.get("message_id") for r in _load(ledger, {"rows": []})["rows"]}


def check(address, subject, body, message_id, date, sent_log=SENT_LOG, ledger=LEDGER):
    """Judge one mail from a person. Returns the phrase when it put the address
    on the list just now, else None. A Message-ID is judged once."""
    address = (address or "").lower().strip()
    if not address or not message_id:
        return None
    led = _load(ledger, {"rows": []})
    if message_id in {r.get("message_id") for r in led["rows"]}:
        return None
    phrase = asks_off(subject, body)
    if not phrase:
        return None
    log = _load(sent_log, None)
    if log is None:
        # No send log means no private pull: refuse rather than write a stub
        # that a push would merge over the real list.
        raise SystemExit("opt_out: data/outreach-sent.json missing; run private_store.py pull first")

    def put_on(doc):
        dnc = doc.setdefault("do_not_contact", [])
        if address not in {a.lower().strip() for a in dnc}:
            dnc.append(address)
    send_log.update(put_on, sent_log)
    led["rows"].append({"message_id": message_id, "address": address, "phrase": phrase,
                        "mail_date": date, "added": datetime.date.today().isoformat()})
    _save(ledger, led)
    return phrase


def recent(days=SHOW_DAYS, ledger=LEDGER, today=None):
    today = today or datetime.date.today()
    cut = (today - datetime.timedelta(days=days)).isoformat()
    return [r for r in _load(ledger, {"rows": []})["rows"] if r.get("added", "") >= cut]


def undo(address, sent_log=SENT_LOG, ledger=LEDGER):
    """Take an address off the list again; its mails stay judged, so the next
    inbox read does not put it back."""
    address = address.lower().strip()
    log = _load(sent_log, None)
    if log is None:
        raise SystemExit("opt_out: data/outreach-sent.json missing; run private_store.py pull first")
    off = []

    def take_off(doc):
        on = doc.get("do_not_contact", [])
        doc["do_not_contact"] = [a for a in on if a.lower().strip() != address]
        off.append(len(on) - len(doc["do_not_contact"]))
    send_log.update(take_off, sent_log)
    led = _load(ledger, {"rows": []})
    for r in led["rows"]:
        if r.get("address") == address:
            r["undone"] = datetime.date.today().isoformat()
    _save(ledger, led)
    return off[0]


def main():
    if "--undo" in sys.argv:
        import private_store
        private_store.sync()  # the newest list first; replace() does not merge
        n = undo(sys.argv[sys.argv.index("--undo") + 1])
        if n:
            private_store.replace([os.path.relpath(p, ROOT) for p in (SENT_LOG, LEDGER) if os.path.exists(p)])
        print("taken off the do-not-contact list, here and in the store" if n else "was not on the list")
        return 0
    rows = recent(30)
    for r in rows:
        print("%s  %s  \"%s\"%s" % (r["added"], r["address"], r["phrase"],
                                     "  (undone %s)" % r["undone"] if r.get("undone") else ""))
    if not rows:
        print("no opt-outs in the last 30 days")
    return 0


if __name__ == "__main__":
    sys.exit(main())
