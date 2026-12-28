#!/usr/bin/env python3
"""Continue any outreach batch Hidde has already approved, one day at a time.

Why this exists (2026-09-04): batch-010-app-launch holds 212 addresses and
the daily cap is 50, so finishing it takes five days. The first two mornings
were run by hand in session, and the second re-sent the first morning's 46
because the batch had no memory of itself (fixed in outreach_send.py the
same day). Hidde then said "1 you can do", meaning finish the batch, and the
honest mechanism is not a person remembering to run a command for four
mornings but the night run, which already carries the mail credentials for
contributor replies.

What it does, and the whole of what it does:
- finds every batch file whose status is "approved_by_hidde": nothing that
  awaits his word is ever touched, so a newly drafted batch stays a draft;
- runs scripts/outreach_send.py --send on each, which keeps every guard it
  has (daily cap, do-not-contact, never twice within a batch, never from a
  personal address);
- when a batch reports nothing SENT and nothing HELD, every address has been
  reached, and the status flips to "sent_complete" so the next knock does
  not open it again.

Absent credentials it is a printed dry run and exits 0, like the contributor
step. It never edits mail text and never adds an address.

It only CONTINUES (2026-10-14): a batch nobody has sent from yet is opened
here only when it carries `approved_word`, Hidde's own words and the date.
That morning a session flipped the press batch to approved_by_hidde to get
past a dry run before he had read the texts, rewrote the texts after his
correction, and this script sent the old version at the next knock. The
status alone is something a session can set; his quoted word is the record
that he read it.
"""
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEND = os.path.join(ROOT, "scripts", "outreach_send.py")


def started(name):
    """True when outreach_send.py already sent at least one mail of this batch."""
    try:
        sent = json.load(open(os.path.join(ROOT, "data", "outreach-sent.json")))["sent"]
    except (OSError, ValueError, KeyError):
        return False
    return any(s.get("batch") == name for s in sent)


def tally(stdout):
    """(sent, still waiting) from outreach_send.py's output.

    outreach_send.py indents its result lines ("  SENT  ..."), so they are
    read stripped; the bare startswith counted 0 sent forever. And an address
    still in its week's rest is waiting, not done: without counting it, a
    batch whose rest-week addresses were all that was left flipped to
    sent_complete and never reached them (found 2026-12-01 on the ambassador
    check-in, 23 of 43 in their rest week). scripts/test_outreach_continue.py.
    """
    lines = [l.lstrip() for l in stdout.splitlines()]
    sent = sum(1 for l in lines if l.startswith("SENT"))
    held = sum(1 for l in lines if l.startswith("HOLD")
               or (l.startswith("SKIP") and "A week's rest" in l))
    return sent, held


OFFICE_START, OFFICE_END = 8, 17   # the recipients' own hours, every day (weekend too)


def office_hours(now=None, tz="Europe/Amsterdam"):
    """True between 08:00 and 17:00 in the batch's time zone, any day of the week.

    The zone is the batch's `tz` (an IANA name, e.g. "America/New_York"),
    Amsterdam when it has none: the first version read Amsterdam for every
    batch, which would have sent the US press batches at 02:00 their time.

    Hidde, 2026-12-11, when the Sweden press batch's last two and the Swiss,
    Norwegian and Luxembourg batches were left to the night run: "I dont think
    its a good idea to send them in the middle of the night". A mail from a
    person arrives in working hours; one stamped 03:00 reads as a machine. So
    the knock continues approved batches only in the daytime ("in the weekend
    during the day is ok but not at night", the same day), and a knock
    outside them leaves every batch as it is for the next one inside."""
    from zoneinfo import ZoneInfo
    import datetime
    now = (now or datetime.datetime.now(datetime.timezone.utc)).astimezone(
        ZoneInfo(tz or "Europe/Amsterdam"))
    return OFFICE_START <= now.hour < OFFICE_END


def verdicts(batches, now):
    """[(name, mails, reasons)] for the approved batches at a given moment."""
    from outreach_send import why_held
    out = []
    for batch in batches:
        if batch.get("status") != "approved_by_hidde":
            continue
        tz = batch.get("tz") or "Europe/Amsterdam"
        why = why_held(batch, now)
        if not office_hours(now, tz):
            why.append(f"outside daytime (08:00-17:00 {tz})")
        if not batch.get("approved_word") and not started(batch.get("batch", "")):
            why.append("never started and no approved_word")
        out.append((batch.get("batch"), len(batch.get("mails") or []), why))
    return out


def at(moment):
    """`--at 2026-12-22T09:30+09:00`: what a round at that moment would send.

    Run it before telling Hidde when a list goes out."""
    import datetime
    now = datetime.datetime.fromisoformat(moment)
    if now.tzinfo is None:
        print("--at needs a zone, e.g. 2026-12-22T09:30+09:00")
        return 1
    batches = [json.load(open(p)) for p in
               sorted(glob.glob(os.path.join(ROOT, "drafts", "batches", "*.json")))]
    from outreach_send import dead_links, links_that_fail
    by_name = {b.get("batch"): b for b in batches if b.get("status") == "approved_by_hidde"}
    for name, n, why in verdicts(batches, now):
        # A mail with a link that does not open is held one by one, so the
        # list goes and that mail does not: say so here (2026-12-28).
        gone = {} if why else dead_links(by_name[name])
        held = sum(1 for m in by_name[name]["mails"] if links_that_fail(m, gone)) if gone else 0
        print(f"{'GOES ' if not why else 'WAITS'} {name} ({n} mails)"
              + (": " + "; ".join(why) if why else "")
              + (f": but {held} held for a dead link ({', '.join(sorted(gone))})" if held else ""))
    return 0


def main():
    if "--at" in sys.argv:
        return at(sys.argv[sys.argv.index("--at") + 1])
    really = "--send" in sys.argv
    touched = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "drafts", "batches", "*.json"))):
        try:
            batch = json.load(open(path))
        except Exception as e:
            print(f"skip {os.path.basename(path)}: unreadable ({e})")
            continue
        if batch.get("status") != "approved_by_hidde":
            continue
        tz = batch.get("tz") or "Europe/Amsterdam"
        if really and not office_hours(tz=tz):
            print(f"skip {os.path.basename(path)}: outside daytime (08:00-17:00 {tz}); "
                  f"waits for a knock inside it")
            continue
        if not batch.get("approved_word") and not started(batch.get("batch", "")):
            print(f"skip {os.path.basename(path)}: approved but never started and no "
                  f"approved_word; the first send happens in session, after he read it")
            continue
        touched += 1
        args = [sys.executable, SEND, path] + (["--send"] if really else [])
        print(f"== {os.path.basename(path)} ({len(batch.get('mails', []))} mails)")
        out = subprocess.run(args, capture_output=True, text=True)
        sys.stdout.write(out.stdout)
        if out.returncode != 0:
            print(f"   outreach_send.py exited {out.returncode}; batch left as is")
            sys.stderr.write(out.stderr)
            continue
        sent, held = tally(out.stdout)
        print(f"   sent {sent}, held for tomorrow {held}")
        if really and sent == 0 and held == 0:
            batch["status"] = "sent_complete"
            json.dump(batch, open(path, "w"), indent=1, ensure_ascii=False)
            print(f"   every address reached; status -> sent_complete")
    if touched == 0:
        print("no approved batch waiting")
    return 0


if __name__ == "__main__":
    sys.exit(main())
