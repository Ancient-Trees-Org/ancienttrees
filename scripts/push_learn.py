#!/usr/bin/env python3
"""Measure the tree messages and act on it, with a brake (drafts/push-keuring.md, 2026-12-21).

Weekly, where the sender runs (.github/workflows/push-learn.yml). It reads counts only:
push_sent (no account in it), the taps the apps report (push-opened, PostHog) and the
switches in push_settings. What it decides goes in push_flags, which push_send.py reads.

BY ITSELF
  The brake. When at least BRAKE_MIN accounts got a tree message and more than BRAKE_SHARE
  of them switched "Tree suggestions" off within BRAKE_DAYS of their last one, tree messages
  stop for everybody. Only Hidde turns them on again:  push_learn.py --release
  The better form. Every tree message is drawn by chance as "ask" (ends on a question) or
  "plain". Only from FORM_MIN sent of each, and only when the difference in taps is larger
  than chance (two proportions, 95%), the better one goes to 9 in 10, the other stays at 1
  in 10. Before that: "too early", never a leader.
NEVER BY ITSELF
  A larger share of accounts, the rhythm, new texts, another language. When there is
  something for him to decide it says so in one line.
WHAT COUNTS
  Opening the app again within 14 days, against the one account in ten that hears no
  trees (push_send.HOLDOUT). Taps only choose between forms; they never prove it works.
THE DIGEST
  One line only when it braked, chose, or has something to decide (push_flags "note");
  nothing otherwise. If a count cannot be read, nothing changes.

    python3 scripts/push_learn.py            # decide and write (needs SUPABASE_SERVICE_KEY, POSTHOG_READ_KEY)
    python3 scripts/push_learn.py --dry      # say what it would do
    python3 scripts/push_learn.py --release  # Hidde only: tree messages on again after a brake
Tests with made-up numbers: scripts/test_push_learn.py. Real numbers only once it is live.
"""
import datetime
import json
import math
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import push_send  # noqa: E402

BRAKE_MIN, BRAKE_SHARE, BRAKE_DAYS = 100, 0.03, 7  # the 3 is a proposal (end report 2026-12-21)
FORM_MIN, BETTER, Z95 = 2000, 0.9, 1.96
BACK_MIN = 100
FORMS = ("ask", "plain")


def better(sent, opened):
    """The form that is opened more, beyond chance, or None. sent/opened: {form: n}."""
    a, b = FORMS
    if min(sent.get(a, 0), sent.get(b, 0)) < FORM_MIN:
        return None
    pa, pb = opened.get(a, 0) / sent[a], opened.get(b, 0) / sent[b]
    p = (opened.get(a, 0) + opened.get(b, 0)) / (sent[a] + sent[b])
    se = math.sqrt(p * (1 - p) * (1 / sent[a] + 1 / sent[b])) if 0 < p < 1 else 0
    if not se or abs(pa - pb) / se < Z95:
        return None
    return a if pa > pb else b


def pct(x):
    return "%d%%" % round(100 * x) if x >= 0.01 else "%.1f%%" % (100 * x)


def decide(flags, counts):
    """(changes to push_flags, the digest line or None). counts: {sent, opened: {form: n},
    got, off: accounts, back: (with, of, without, of)}; any of them None when unreadable."""
    change, said = {}, []
    if any(counts.get(k) is None for k in ("sent", "opened", "got", "off")):
        return {}, None  # a count we cannot read changes nothing
    if not flags.get("brake"):
        got, off = counts["got"], counts["off"]
        if got >= BRAKE_MIN and off / got > BRAKE_SHARE:
            change["brake"] = {"got": got, "off": off}
            said.append("Tree messages stopped by themselves: %d of %d people switched them off within %d days (over %d in 100). "
                        "Only you turn them on again." % (off, got, BRAKE_DAYS, round(100 * BRAKE_SHARE)))
    if not flags.get("form"):
        best = better(counts["sent"], counts["opened"])
        if best:
            rate = {f: counts["opened"].get(f, 0) / counts["sent"][f] for f in FORMS}
            change["form"] = {"ask": BETTER if best == "ask" else 1 - BETTER, "chose": best,
                              "rates": {f: round(rate[f], 4) for f in FORMS}}
            said.append("Tree messages %s won (%s against %s opened); it now goes to 9 in 10."
                        % ("with a question" if best == "ask" else "without a question",
                           pct(rate[best]), pct(rate[FORMS[best == FORMS[0]]])))
    back = counts.get("back")
    if back and not flags.get("asked_share") and min(back[1], back[3]) >= BACK_MIN:
        a, b = back[0] / back[1], back[2] / back[3]
        p = (back[0] + back[2]) / (back[1] + back[3])
        se = math.sqrt(p * (1 - p) * (1 / back[1] + 1 / back[3])) if 0 < p < 1 else 0
        if se and (a - b) / se >= Z95:
            change["asked_share"] = {"with": round(a, 4), "without": round(b, 4)}
            said.append("People with tree messages come back more (%s against %s in 14 days): raise push_share? Your call."
                        % (pct(a), pct(b)))
    return change, " ".join(said) or None


def form_share(flags):
    """How many in a hundred tree messages end on a question."""
    return float((flags.get("form") or {}).get("ask", 0.5))


# --- reading and writing ----------------------------------------------------------

def flags():
    """{key: value} from push_flags; {} when the table is not there yet."""
    try:
        rows = push_send._req("/rest/v1/push_flags?select=key,value") or []
    except Exception:  # not pasted yet, or unreachable: the defaults, nothing braked
        return {}
    return {r["key"]: r["value"] for r in rows}


def counts(now):
    """What decide() needs, each None when its source cannot be read."""
    out = {}
    try:
        sent = push_send._req("/rest/v1/push_sent?select=form,n&kind=eq.nearby&form=neq.") or []
        out["sent"] = {}
        for r in sent:
            out["sent"][r["form"]] = out["sent"].get(r["form"], 0) + r["n"]
        rows = push_send._req("/rest/v1/push_settings?select=user_id,nearby,nearby_n,nearby_at,nearby_off_at&nearby_n=gt.0") or []
        rows = [r for r in rows if not push_send.held_out(r["user_id"])]
        out["got"] = len(rows)
        out["off"] = sum(1 for r in rows if not r["nearby"] and r.get("nearby_off_at")
                         and push_send.when(r["nearby_off_at"]) - push_send.when(r["nearby_at"]) <= datetime.timedelta(days=BRAKE_DAYS))
    except Exception:
        out.update(sent=None, got=None, off=None)
    try:
        out["opened"] = opened_by_form()
    except Exception:
        out["opened"] = None
    try:
        import push_report
        tokens = push_send._req("/rest/v1/push_tokens?select=user_id,created_at,updated_at&order=user_id") or []
        out["back"] = push_report.back(tokens, now, False) + push_report.back(tokens, now, True)
    except Exception:
        out["back"] = None
    return out


def opened_by_form():
    import daily_digest as dd
    import posthog
    key = posthog.read_key()
    if not key:
        return None
    project, _ = dd._ph_project(key)
    ours = dd._ph_ours()[0]
    got = dd._posthog("SELECT properties.form, count() FROM events WHERE event='push-opened' AND properties.kind='nearby' "
                      "%s GROUP BY 1" % ("AND " + ours if ours else ""), key, project)
    if got is None:
        return None
    return {r[0]: int(r[1]) for r in got if r[0] in FORMS}


def write(change, note, now):
    for k, v in change.items():
        push_send._req("/rest/v1/push_flags?on_conflict=key", "POST", [{"key": k, "value": v, "at": now.isoformat()}],
                       "resolution=merge-duplicates,return=minimal")
    if note:
        push_send._req("/rest/v1/push_flags?on_conflict=key", "POST", [{"key": "note", "value": {"text": note}, "at": now.isoformat()}],
                       "resolution=merge-duplicates,return=minimal")


def digest_line(rows, now, days=2):
    """The learner's line for the digest, only in the days after it said something."""
    for r in rows or []:
        if r.get("key") == "note" and now - push_send.when(r["at"]) <= datetime.timedelta(days=days):
            return "**Tree notifications**: " + (r.get("value") or {}).get("text", "")
    return None


def main(argv):
    if not os.environ.get("SUPABASE_SERVICE_KEY"):
        print("push_learn: no SUPABASE_SERVICE_KEY, nothing read")
        return 0
    now = datetime.datetime.now(push_send.UTC)
    if "--release" in argv:
        push_send._req("/rest/v1/push_flags?key=eq.brake", "DELETE")
        print("push_learn: the brake is off, tree messages go again from the next run")
        return 0
    have = flags()
    change, note = decide(have, counts(now))
    print("push_learn: %s" % (note or "nothing to say"))
    if change and "--dry" not in argv:
        write(change, note, now)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
