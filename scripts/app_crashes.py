#!/usr/bin/env python3
"""Crashes on strangers' phones as the app itself reports them to PostHog, and
whether each one has been looked into.

    python3 scripts/app_crashes.py              every crash of 14 days, with what
                                                that phone did just before it
    python3 scripts/app_crashes.py --days 3
    python3 scripts/app_crashes.py --open       only the ones nobody answered yet

WHY THIS EXISTS (Hidde, 2026-11-20: "we need a system in place where if you
find about crashes you dive into them i shouldnt have to ask you"). Five
crashes on three collectors' Android phones sat in PostHog for a day as
`app_exit_abnormal`, read by nobody: scripts/crashes.py reads only the
iPhone's MetricKit table in Supabase, so health.py never saw them and no run
took them up. This is the reader for the other route, both platforms:

  app_exit_abnormal   ExitWatch (iPhone and Android) at the next launch:
                      reason, on screen, and on Android 4+ `trace`, the
                      one-line crash note (account/ExitWatch.kt)
  app_crash_note      the note when no exit record sat beside it
  $exception          PostHog's own crash handler (CrashReporter), when it
                      delivers (it delivered none of build 3's)

A CRASH here: reason crash, crash_native or init_failure, or an ANR on
screen. A memory kill in the background is the system tidying up, not ours.

ANSWERED: an entry in data/crash-fixes.json with "platform", "signature" (the
signature this script prints) and "builds" (the build numbers it covers) or
"first_fixed_build" (every build below it). A run that dives into a crash
records what it found there in the same change, also when it found no cause
("no trace yet; build 4 carries the crash note"), so the same crash does not
ring twice. health.py rings for every open crash until it is answered
(UNANSWERED_DAYS; it was 48 hours until 2026-11-24): rung 2. An iPhone exit
on screen (no reason: iOS cannot tell a crash from a flat battery) rings once
IOS_EXIT_PHONES phones end the same way, or one phone does it twice.

PRIVACY: installs are printed as the first eight characters of their random
id, as scripts/posthog.py does; no account, no place beyond the tree ids the
events carry. Our own testing is cut the way the digest cuts it.
"""
import argparse
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daily_digest as dd  # noqa: E402
import posthog as ph  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXES = os.path.join(ROOT, "data", "crash-fixes.json")
CRASH_REASONS = ("crash", "crash_native", "init_failure")
IOS_EXIT = "exit_on_screen"
# An iPhone exit on screen cannot tell a crash from a flat battery, so one
# alone is not a signal: it rings when this many phones end the same way, or
# one phone does it twice (2026-11-24).
IOS_EXIT_PHONES = 2
# Every report counts until data/crash-fixes.json answers it, not only the
# last 48 hours (2026-11-24, the leak crashes.py had too); health.py loads
# this many days.
UNANSWERED_DAYS = 14
# PostHog hands back 100 rows when a query names no LIMIT, and says nothing
# about the rest. From build 13 on, Android's background memory kills (dropped
# below anyway) filled all 100, so this file printed "No crashes in 14 days"
# over nine Account crashes on iPhone and iPad (found 2026-12-15). So the kills are
# cut in the query, the LIMIT is named, and reaching it is an error, not a
# clean answer.
ROW_LIMIT = 5000
NOT_A_KILL = """AND (event != 'app_exit_abnormal'
            OR toString(coalesce(properties.reason, '')) IN ('', %s)
            OR (toString(properties.reason) = 'anr' AND toString(properties.on_screen) = 'yes'))"""
# Our own testing, for PostHog's crash handler: its $exception events carry
# the SDK's own anonymous id, so the first-seen and debug-build cuts in
# daily_digest._ph_ours never see them. CrashReporter.swift registers
# Measure's install id beside every crash, and an install that ever sent a
# debug event is ours (2026-11-30, before the first iPhone proof crash, which
# would otherwise ring as a stranger's).
OURS_SDK = """AND NOT (event = '$exception' AND toString(properties.install_id) IN (
            SELECT DISTINCT distinct_id FROM events WHERE properties.build = 'debug'))"""


def _q(sql):
    key = ph.read_key()
    if not key:
        return None
    project, _ = dd._ph_project(key)
    if not project:
        return None
    # Always a fresh answer: a crash must not wait out PostHog's cache.
    return dd._posthog(sql, key, project, fresh=True)


def platform(os_name):
    return "android" if str(os_name or "").lower().startswith("android") else "ios"


def signature(row):
    """The trace's types and first line of our own code, or the bare reason."""
    trace = row.get("trace") or ""
    if not trace:
        return "no trace (%s)" % row["reason"]
    head, _, lines = trace.partition(" @ ")
    types = head.split(" (")[0]
    ours = [l for l in lines.split(" | ") if not l.startswith(("ActivityThread", "Handler", "Looper"))]
    return types + (" @ " + ours[0] if ours else "")


def load(days=14, all_installs=False):
    """Every crash of `days` days, newest first; None without a PostHog key."""
    ours = "" if all_installs else dd._ph_ours()[0]
    # PostHog's own crash handler (Kit/CrashReporter.swift) sends $exception
    # through the SDK, which names the build $app_build and the system $os,
    # never our Measure fields; without the coalesce an iPhone crash read as
    # build "?" and no answer in crash-fixes.json could match it (2026-11-30).
    rows = _q("""
        SELECT timestamp, distinct_id, event, properties.reason, properties.on_screen,
               properties.trace, properties.detail,
               coalesce(toString(properties.os), toString(properties.$os),
                        concat(toString(properties.$os_name), ' ', toString(properties.$os_version))),
               coalesce(toString(properties.build_number), toString(properties.$app_build)),
               coalesce(toString(properties.app_version), toString(properties.$app_version)),
               toString(properties.$exception_list),
               properties.ended_build, properties.last,
               toString(properties.$debug_images),
               toString(properties.install_id)
        FROM events
        WHERE event IN ('app_exit_abnormal', 'app_crash_note', '$exception')
              AND NOT startsWith(distinct_id, 'crash-probe')
              AND timestamp >= now() - INTERVAL %d DAY %s %s %s
        ORDER BY timestamp DESC LIMIT %d""" % (
        int(days), ("AND " + ours) if ours else "", "" if all_installs else OURS_SDK,
        NOT_A_KILL % ", ".join("'%s'" % r for r in sorted(CRASH_REASONS)), ROW_LIMIT))
    if rows is None:
        return None
    if len(rows) >= ROW_LIMIT:
        raise RuntimeError("app_crashes: %d rows or more in %d days, older crashes are cut off; "
                           "ask for fewer days" % (ROW_LIMIT, int(days)))
    out = []
    for raw in rows:
        t, inst, ev, reason, on_screen, trace, detail, os_name, build, version, exc, ended, last = raw[:13]
        images = raw[13] if len(raw) > 13 else None
        # The SDK's crash carries its own anonymous id; Measure's id beside it
        # is the phone every other event is filed under, so before() can read
        # what that phone did (2026-12-15).
        inst = (raw[14] if len(raw) > 14 else None) or inst
        if ev == "app_exit_abnormal" and not reason and platform(os_name) == "ios":
            # THE IPHONE'S EXIT REPORT HAS NO REASON (ExitWatch.swift: iOS
            # cannot say whether it was a crash, the memory killer, the
            # watchdog or a flat battery), and every row without one was
            # dropped below, so the iPhone's own reports could never ring
            # (found 2026-11-24). It is an exit while on screen, from the
            # build that ended, signed by the last thing measured before it.
            reason, on_screen = IOS_EXIT, "yes"
            build = ended or build
            detail = detail or ("last: %s" % last if last else "")
        elif ev == "app_exit_abnormal":
            if not (reason in CRASH_REASONS or (reason == "anr" and on_screen == "yes")):
                continue
        elif ev == "app_crash_note":
            reason = "crash"
        else:
            reason = "exception"
            trace = trace or _exception_line(exc, images)
        r = {"at": str(t), "install": str(inst)[:8], "event": ev, "reason": reason,
             "on_screen": on_screen or "?", "trace": trace or "", "detail": detail or "",
             "os": os_name or "?", "platform": platform(os_name), "build": str(build or "?"),
             "version": version or "?"}
        r["signature"] = signature(r)
        if reason == IOS_EXIT:
            r["signature"] = "exit on screen after %s" % (last or "nothing measured")
        out.append(r)
    return out


def _hex(v):
    try:
        return int(str(v), 16)
    except (TypeError, ValueError):
        return None


def _frame_line(f, images):
    """One frame as text. An Android frame carries its line; an iPhone frame
    from PostHog's crash handler carries only addresses (no dSYM is uploaded
    to PostHog), so its line is read from our own symbol map of that build
    (crash_symbols.py, data/crash-symbols/<uuid>), found through the binary
    image the frame sits in ($debug_images: debug_id is the uuid, image_addr
    where it was loaded). 2026-11-30: before this an iPhone crash read as
    "None:None" and could name no line."""
    if f.get("lineno") is not None:
        return "%s.%s:%s" % (str(f.get("module", "")).split(".")[-1], f.get("function"), f.get("lineno"))
    # PostHog's server keeps an unsymbolicated Apple frame's addresses in
    # junk_drawer.raw_frame, not on the frame itself (seen on the first iPhone
    # proof crash, 2026-11-30).
    raw = (f.get("junk_drawer") or {}).get("raw_frame") or {}
    f = dict(raw, **{k: v for k, v in f.items() if v is not None})
    addr, base = _hex(f.get("instruction_addr")), _hex(f.get("image_addr"))
    if addr is not None and base is not None:
        img = next((i for i in images if _hex(i.get("image_addr")) == base), None)
        if img and img.get("debug_id"):
            import crash_symbols
            hit = crash_symbols.lookup(str(img["debug_id"]), addr - base)
            if hit:
                return hit.split(" < ")[0]
        return "%s+0x%x" % (f.get("module") or f.get("package") or "?", addr - base)
    return "%s.%s" % (f.get("module") or "?", f.get("function") or "?")


def _exception_line(raw, images_raw=None):
    """PostHog's $exception_list as the same one line the crash note uses."""
    try:
        lst = json.loads(raw or "[]")
    except ValueError:
        return ""
    if not lst:
        return ""
    try:
        images = json.loads(images_raw or "[]") or []
    except ValueError:
        images = []
    types = " < ".join(e.get("type", "?") for e in lst)
    # A Swift trap's message says what went wrong ("Index out of range");
    # the type alone is "Fatal error".
    value = str(lst[0].get("value") or "").split("Fatal error: ")[-1].strip()
    if value and value not in types:
        types += " (%s)" % value[:80]
    frames = (lst[0].get("stacktrace") or {}).get("frames") or []
    ours = [f for f in reversed(frames) if f.get("in_app")][:5]
    lines = " | ".join(_frame_line(f, images) for f in ours)
    return types + (" @ " + lines if lines else "")


def load_fixes():
    try:
        with open(FIXES, encoding="utf-8") as f:
            return json.load(f).get("fixes") or []
    except (OSError, ValueError):
        return []


def answer(row, fixes):
    for f in fixes:
        if f.get("platform") != row["platform"] or f.get("signature") != row["signature"]:
            continue
        if row["build"] in [str(b) for b in f.get("builds") or []]:
            return f
        first = f.get("first_fixed_build")
        if first and row["build"].isdigit() and int(row["build"]) < int(first):
            return f
    return None


def open_crashes(rows, hours=None):
    """Crashes with no answer, optionally only those of the last `hours`."""
    fixes = load_fixes()
    now = datetime.datetime.now(datetime.timezone.utc)
    out = []
    for r in rows:
        if answer(r, fixes):
            continue
        if hours is not None:
            when = datetime.datetime.fromisoformat(r["at"].replace("Z", "+00:00"))
            if when.tzinfo is None:
                when = when.replace(tzinfo=datetime.timezone.utc)
            if now - when > datetime.timedelta(hours=hours):
                continue
        out.append(r)
    return out


def health_line(rows):
    """What health.py says about every open crash in `rows`, or None: an
    unanswered one rings until data/crash-fixes.json answers it."""
    fresh = open_crashes(rows)
    if not fresh:
        return None
    groups = {}
    for r in fresh:
        g = groups.setdefault((r["platform"], r["signature"]),
                              {"n": 0, "phones": set(), "builds": set(), "ios_exit": r["reason"] == IOS_EXIT})
        g["n"] += 1
        g["phones"].add(r["install"])
        g["builds"].add(r["build"])
    groups = {k: g for k, g in groups.items()
              if not g["ios_exit"] or len(g["phones"]) >= IOS_EXIT_PHONES or g["n"] >= 2}
    if not groups:
        return None
    parts = ["%s build %s: %s (%d on %d phone%s)" % (
        p, "/".join(sorted(g["builds"])), sig, g["n"], len(g["phones"]), "" if len(g["phones"]) == 1 else "s")
        for (p, sig), g in sorted(groups.items(), key=lambda kv: -kv[1]["n"])]
    return ("; ".join(parts) + ". Dive in: python3 scripts/app_crashes.py --open, find the line, "
            "fix it with a test, record it in data/crash-fixes.json (CLAUDE.md rung 2)")


# THE RATE PER BUILD (Hidde, 2026-11-30: "goed crashes meten"). A phased
# release hands a build to 1%, 2%, 5% ... of phones over seven days and can be
# paused; that only helps if somebody reads, per build, how many of the phones
# that opened it ended on screen. ExitWatch counts every iPhone (a crash, the
# memory killer, the watchdog, or a flat battery), so this is the share of
# phones, never of sessions, and the alarm sits well above the battery noise.
RATE_DAYS = 2
RATE_MIN_PHONES = 50     # below this a percentage is one person
RATE_RED = 0.02          # 2% of the phones that opened a build


PLAY_VITALS = ("https://play.google.com/console/u/0/developers/6289749847935270102"
               "/app/4975394642791101357/vitals/crashes")


def exit_rates(days=RATE_DAYS):
    """[{build, phones, exited, rate}] per iPhone App Store build, newest
    build first, or None without a key. Our own testing is cut."""
    ours = dd._ph_ours()[0]
    rows = _q("""
        SELECT b, uniqIf(distinct_id, event = 'app_open') AS phones,
               uniqIf(distinct_id, event = 'app_exit_abnormal') AS exited
        FROM (
            SELECT distinct_id, event,
                   if(event = 'app_exit_abnormal',
                      coalesce(toString(properties.ended_build), toString(properties.build_number)),
                      toString(properties.build_number)) AS b
            FROM events
            WHERE event IN ('app_open', 'app_exit_abnormal')
                  AND properties.build = 'appstore'
                  AND startsWith(toString(properties.os), 'iOS')
                  AND timestamp >= now() - INTERVAL %d DAY %s)
        GROUP BY b""" % (int(days), ("AND " + ours) if ours else ""))
    if rows is None:
        return None
    out = []
    for b, phones, exited in rows:
        if not b or not str(b).isdigit():
            continue
        phones, exited = int(phones or 0), int(exited or 0)
        out.append({"build": str(b), "phones": phones, "exited": exited,
                    "rate": (exited / phones) if phones else 0.0})
    out.sort(key=lambda r: -int(r["build"]))
    return out


def rate_line(rates):
    """What health.py says about the rates, or None when every build with
    enough phones stays under RATE_RED."""
    bad = [r for r in rates or [] if r["phones"] >= RATE_MIN_PHONES and r["rate"] >= RATE_RED]
    if not bad:
        return None
    return ("; ".join("iPhone build %s: %d of %d phones ended on screen (%.1f%%)" % (
        r["build"], r["exited"], r["phones"], 100 * r["rate"]) for r in bad)
        + ". During a phased release, pause it in App Store Connect first, then read "
          "python3 scripts/app_crashes.py --open and scripts/crashes.py")


def before(install, at, n=8):
    """What that phone did in the ten minutes before the crash."""
    rows = _q("""
        SELECT timestamp, event, properties.tab, properties.tree
        FROM events
        WHERE startsWith(distinct_id, '%s')
              AND timestamp <= toDateTime('%s') AND timestamp >= toDateTime('%s') - INTERVAL 10 MINUTE
              AND event NOT IN ('app_exit_abnormal', 'app_crash_note', '$exception')
        ORDER BY timestamp DESC LIMIT %d""" % (install.replace("'", ""), at[:19].replace("T", " "),
                                                at[:19].replace("T", " "), n)) or []
    return list(reversed(rows))


# FREEZES (2026-12-15), both phones' HangWatch: the main thread gave no sign of
# life for two seconds. `passed` came back by itself, `ended` (iPhone) never did.
# Health rings when this many phones share one, until crash-fixes.json answers
# the signature, as for a crash.
HANG_ENDED_PHONES = 2
HANG_PHONES = 5
IOS_CODE = ("AncientTrees", "AncientTrees.debug.dylib")


def hangs(days=14, all_installs=False):
    """Freezes and taps no card answered, per build and place (Android build 16 on,
    iPhone build 52 on: HangWatch.kt and HangWatch.swift); None without a PostHog key."""
    ours = "" if all_installs else dd._ph_ours()[0]
    rows = _q("""
        SELECT event, toString(properties.os), toString(coalesce(properties.ended_build, properties.build_number)),
               toString(properties.trace), toString(properties.how), toString(properties.uuid),
               count(), groupUniqArray(distinct_id), max(toFloat(properties.secs)),
               any(toString(properties.stack)), any(toString(properties.os_build))
        FROM events
        WHERE event IN ('app_hang', 'tap_unanswered') AND timestamp >= now() - INTERVAL %d DAY %s
        GROUP BY 1, 2, 3, 4, 5, 6
        LIMIT %d""" % (int(days), ("AND " + ours) if ours else "", ROW_LIMIT))
    if rows is None:
        return None
    groups = {}
    for ev, os_name, build, trace, how, uuid, n, phones, secs, stack, os_build in rows:
        where = hang_place(stack, uuid) if stack else (trace or how or "?")
        g = groups.setdefault((ev, platform(os_name), str(build or "?"), where), {
            "event": ev, "platform": platform(os_name), "build": str(build or "?"), "signature": where,
            "n": 0, "ended": 0, "phones": set(), "ended_phones": set(), "secs": 0,
            "stack": stack, "uuid": uuid, "os_build": os_build})
        g["n"] += n
        g["phones"] |= set(phones)
        g["secs"] = max(g["secs"], secs or 0)
        if how == "ended":
            g["ended"] += n
            g["ended_phones"] |= set(phones)
    return sorted(groups.values(), key=lambda g: (-len(g["phones"]), -g["n"]))


def _ours_line(frame, uuid):
    image, _, off = frame.partition("+")
    if image not in IOS_CODE or _hex(off) is None:
        return None
    import crash_symbols
    hit = crash_symbols.lookup(uuid, _hex(off))
    return hit.split(" < ")[0] if hit else None


def hang_place(stack, uuid):
    """What one iPhone freeze is called: the line of ours nearest the top, or, when
    only the system's code was running (SwiftUI laying a screen out for ever),
    whose. `main` is under every stack and names nothing."""
    frames = (stack or "").split(";")
    ours = [f for f in frames if f.partition("+")[0] in IOS_CODE]
    for f in ours:
        line = _ours_line(f, uuid) or f
        if not line.startswith(("main ", "static AncientTreesApp.$main", "__debug_main")):
            return "hang @ " + line
    top = [f.partition("+")[0] for f in frames if not f.startswith("libsystem")]
    return "hang in " + (top[0] if top else "?") + ", no line of ours"


def hang_stack(g):
    """The whole stack in words: our lines from the symbol map, Apple's from this
    Mac's copy of that iOS version's symbols (Xcode keeps one per phone it met)."""
    import glob
    import subprocess
    roots = glob.glob(os.path.expanduser(
        "~/Library/Developer/Xcode/iOS DeviceSupport/*(%s)*/Symbols" % (g["os_build"] or "-")))
    out = []
    for f in (g["stack"] or "").split(";"):
        image, _, off = f.partition("+")
        said = _ours_line(f, g["uuid"])
        if not said and roots:
            for sub in ("System/Library/Frameworks/%s.framework/%s", "System/Library/PrivateFrameworks/%s.framework/%s"):
                path = os.path.join(roots[0], sub % (image, image))
                if os.path.exists(path):
                    for arch in ("arm64e", "arm64"):
                        got = subprocess.run(["xcrun", "atos", "-arch", arch, "-o", path, "-offset", off],
                                             capture_output=True, text=True).stdout.strip()
                        if got and not got.startswith("0x"):
                            said = got
                            break
        out.append("%s  %s" % (image, said or off))
    return out


def hang_line(groups):
    """What health.py says about the freezes nobody has looked into, or None."""
    fixes = load_fixes()
    fresh = [g for g in groups or [] if g["event"] == "app_hang" and not answer(g, fixes)
             and (len(g["ended_phones"]) >= HANG_ENDED_PHONES or len(g["phones"]) >= HANG_PHONES)]
    if not fresh:
        return None
    return ("; ".join("%s build %s: %s (%d phones, %d never came back, longest %ds)" % (
        g["platform"], g["build"], g["signature"], len(g["phones"]), len(g["ended_phones"]), g["secs"]) for g in fresh)
        + ". Dive in: python3 scripts/app_crashes.py --hangs, find the cause, fix it with a test, "
          "record the signature in data/crash-fixes.json (CLAUDE.md rung 2)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--open", action="store_true", help="only crashes nobody answered")
    ap.add_argument("--all", action="store_true", help="keep our own testing in")
    ap.add_argument("--hangs", action="store_true", help="freezes on both phones, with the stack, and taps without an answer")
    ap.add_argument("--rate", action="store_true",
                    help="per iPhone App Store build: phones that ended on screen, last %d days" % RATE_DAYS)
    a = ap.parse_args()
    if a.rate:
        rates = exit_rates(a.days if a.days != 14 else RATE_DAYS)
        if rates is None:
            print("No PostHog key (see scripts/posthog.py).")
            return 1
        print("| Build | Phones that opened it | Ended on screen | Share |")
        print("|---|---:|---:|---:|")
        for r in rates:
            print("| %s | %d | %d | %.1f%% |" % (r["build"], r["phones"], r["exited"], 100 * r["rate"]))
        print("\nRed at %.0f%% with %d+ phones. Build 41 and older have no exit count (ExitWatch came with 42)."
              % (100 * RATE_RED, RATE_MIN_PHONES))
        # OURS ONLY COUNTS A PHONE THAT OPENS THE APP AGAIN, so the stores' own
        # numbers stand beside it, always (Hidde, 2026-12-20).
        try:
            import asc_downloads
            theirs = asc_downloads.store_crashes()
            print("\nApple's own count, newest first (phones that share analytics; small days are left out):")
            for day, version, n, devices in theirs[:8]:
                print("  %s  %s  %d crashes on %d device(s)" % (day, version, n, devices))
            if not theirs:
                print("  Apple shows none")
        except (Exception, SystemExit) as e:  # a missing key or a slow Apple never hides our own table
            print("\nApple's own count: NOT READ (%s)" % str(e)[:120])
        try:
            import play_vitals
            print("\n" + "\n".join(play_vitals.report()))
        except Exception as e:
            print("\nGoogle's own count: NOT READ (%s). Look in Hidde's Chrome: %s" % (str(e)[:120], PLAY_VITALS))
        return 0
    if a.hangs:
        rows = hangs(a.days, a.all)
        if rows is None:
            print("No PostHog key (see scripts/posthog.py).")
            return 1
        if not rows:
            print("No freezes and no unanswered taps in %d days (Android reports them from build 16, "
                  "the iPhone from build 52)." % a.days)
        for g in rows:
            print("%s  %s build %s  %d times on %d phone(s), %d never came back, longest %ds" % (
                g["event"], g["platform"], g["build"], g["n"], len(g["phones"]), g["ended"], g["secs"]))
            print("    signature: %s" % g["signature"])
            for line in hang_stack(g) if g["stack"] else []:
                print("      " + line)
        return 0
    rows = load(a.days, a.all)
    if rows is None:
        print("No PostHog key (see scripts/posthog.py).")
        return 1
    fixes = load_fixes()
    if a.open:
        rows = open_crashes(rows)
    if not rows:
        print("No crashes in %d days." % a.days)
        return 0
    for r in rows:
        f = answer(r, fixes)
        print("%s  %s  %s build %s  %s  %s  on screen %s" % (
            r["at"][:16].replace("T", " "), r["install"], r["os"], r["build"], r["event"], r["reason"], r["on_screen"]))
        print("    signature: %s" % r["signature"])
        if r["trace"]:
            print("    trace: %s" % r["trace"])
        if r["detail"]:
            print("    detail: %s" % r["detail"])
        print("    answered: %s" % ((f.get("what") or "yes") if f else "NO"))
        for t, ev, tab, tree in before(r["install"], r["at"]):
            print("      %s  %s%s%s" % (str(t)[11:19], ev, "  tab " + tab if tab else "", "  tree " + tree if tree else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
