#!/usr/bin/env python3
"""Do the notifications work? (Hidde, 2026-12-18: "welke worden veel geklikt vs
talen vs welke soort berichten"; "anders gaan we het nooit weten")

THREE QUESTIONS, in the order that counts:
  1. Do they bring people back? One account in ten hears nothing about trees
     nearby (HOLDOUT in push_send.py); the same share opening the app in both
     groups means the messages do nothing, however often they are tapped.
  2. Do they chase people off? Switches turned off, per kind.
  3. Which are opened: per kind, per language, per tree. Sent is our own count
     (push_sent, no account in it), opened is the tap the app reports
     (push-opened, PostHog), ours left out.

A share under FEW sent is shown without a verdict. Telling a message opened 6 in
100 times from one opened 4 in 100 takes about 1,900 sent of each, which is also
what an A/B test would need.

    python3 scripts/push_report.py            # the last 30 days
    python3 scripts/push_report.py --days 90
Needs SUPABASE_SERVICE_KEY and POSTHOG_READ_KEY. Counts only.
"""
import collections
import datetime
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import push_send  # noqa: E402
import push_learn  # noqa: E402

FEW = 100


def table(sent, opened, field, few=FEW):
    """[(name, sent, opened, share)], most sent first. sent/opened: [{field.., n}]."""
    s, o = collections.Counter(), collections.Counter()
    for rows, to in ((sent, s), (opened, o)):
        for r in rows:
            if r.get(field):
                to[r[field]] += r["n"]
    return [(k, n, o[k], "%d%%" % round(100 * o[k] / n) if n >= few else "te weinig") for k, n in s.most_common()]


def back(tokens, now, held, share=100):
    """Of the accounts that may hear about trees at all: (accounts of 30 days and older, of which opened the app in the last 14 days)."""
    first, last = {}, {}
    for r in tokens:
        u, a, b = r["user_id"], push_send.when(r["created_at"]), push_send.when(r["updated_at"])
        first[u], last[u] = min(first.get(u, a), a), max(last.get(u, b), b)
    who = [u for u in first if push_send.held_out(u) is held and push_send.hears_trees(u, share) and now - first[u] >= datetime.timedelta(days=30)]
    return len(who), sum(now - last[u] < datetime.timedelta(days=14) for u in who)


def taps(days):
    import daily_digest as dd
    import posthog
    key = posthog.read_key()
    if not key:
        return None, None
    project, _ = dd._ph_project(key)
    ours = dd._ph_ours()[0]
    tail = "AND timestamp > now() - INTERVAL %d DAY %s" % (days, "AND " + ours if ours else "")
    got = dd._posthog("SELECT properties.kind, properties.what, properties.lang, properties.tree, properties.form, count() FROM events "
                      "WHERE event='push-opened' %s GROUP BY 1, 2, 3, 4, 5 LIMIT 5000" % tail, key, project)
    off = dd._posthog("SELECT properties.kind, count(distinct person_id) FROM events WHERE event='push-switch' "
                      "AND properties.on='no' %s GROUP BY 1 ORDER BY 2 DESC" % tail, key, project)
    return [dict(zip(("kind", "what", "lang", "tree_id", "form"), r), n=int(r[5])) for r in got or []], off or []


def show(title, rows):
    print("\n%s\n%-26s %9s %9s %9s" % (title, "", "verstuurd", "geopend", "deel"))
    for name, n, o, share in rows:
        print("%-26s %9d %9d %9s" % (str(name)[:26], n, o, share))


def main(argv):
    if not os.environ.get("SUPABASE_SERVICE_KEY"):
        print("push_report: no SUPABASE_SERVICE_KEY, nothing read")
        return 0
    days = int(argv[argv.index("--days") + 1]) if "--days" in argv else 30
    now = datetime.datetime.now(push_send.UTC)
    since = (now - datetime.timedelta(days=days)).date().isoformat()
    sent = push_send._req(f"/rest/v1/push_sent?select=kind,what,lang,tree_id,form,n&day=gte.{since}&order=id") or []
    tokens = push_send._req("/rest/v1/push_tokens?select=user_id,created_at,updated_at&order=user_id") or []
    opened, off = taps(days)
    print("Terug in de app (accounts van 30 dagen en ouder, laatste 14 dagen geopend)")
    for name, held in (("met bomen in de buurt", False), ("zonder, 1 op 10", True)):
        n, b = back(tokens, now, held, push_send.trees_share())
        print("  %-24s %d van %d%s" % (name, b, n, " (%d%%)" % round(100 * b / n) if n >= FEW else ", te weinig"))
    if opened is None:
        print("push_report: no POSTHOG_READ_KEY, opened is unknown")
        return 0
    print("\nUitgezet: " + (", ".join("%s %d" % (k, n) for k, n in off) or "niemand"))
    show("Per soort", table(sent, opened, "kind"))
    near = [[r for r in rows if r["kind"] == "nearby"] for rows in (sent, opened)]
    show("Bomen in de buurt, per bericht", table(*near, "what"))
    show("Bomen in de buurt, per taal", table(*near, "lang"))
    # With or without the question, drawn by chance per message; push_learn.py chooses from 2,000 each.
    show("Bomen in de buurt, met of zonder vraag", table(*near, "form", few=push_learn.FORM_MIN))
    show("Bomen in de buurt, per boom", table(*near, "tree_id", few=30)[:25])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
