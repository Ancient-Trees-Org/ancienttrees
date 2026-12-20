#!/usr/bin/env python3
"""Google's own crash and freeze numbers per Android build (Hidde, 2026-12-20:
"Ja, zet maar op"). Read-only: the Play Developer Reporting API cannot change
the app or the store.

    python3 scripts/play_vitals.py        # or app_crashes.py --rate, which prints this too

Sessions on the Mac only; the token is in ~/.ancienttrees-play.env, made by
ga_auth.py --play. Google gives a build's rate only for days with enough phones
that share data, so a build without a row is "no numbers yet", never zero. The
list of problems stands apart from the rates. Frozen frames are not in this API:
Play Console, Android vitals.
"""
import datetime
import json
import os
import sys
import urllib.parse
import urllib.request

ENV = os.path.expanduser("~/.ancienttrees-play.env")
BASE = "https://playdeveloperreporting.googleapis.com/v1beta1/apps/app.ancienttrees.map/"


def _token():
    if not os.path.isfile(ENV):
        raise RuntimeError("no %s; run scripts/ga_auth.py --play" % ENV)
    with open(ENV) as f:
        kv = dict(l.strip().split("=", 1) for l in f if "=" in l)
    body = urllib.parse.urlencode({
        "client_id": kv["PLAY_CLIENT_ID"], "client_secret": kv["PLAY_CLIENT_SECRET"],
        "refresh_token": kv["PLAY_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    with urllib.request.urlopen("https://oauth2.googleapis.com/token", body, timeout=20) as r:
        return json.load(r)["access_token"]


def _call(token, path, body=None):
    req = urllib.request.Request(
        BASE + path, data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def flat(rows, metric):
    """[(day, build, share, phones)] from the API's rows."""
    out = []
    for r in rows:
        s = r["startTime"]
        m = {x["metric"]: x.get("decimalValue", {}).get("value") for x in r["metrics"]}
        if m.get(metric) is None:
            continue
        out.append(("%04d-%02d-%02d" % (s["year"], s["month"], s["day"]),
                    int(r["dimensions"][0].get("stringValue") or r["dimensions"][0].get("int64Value")),
                    float(m[metric]), int(float(m.get("distinctUsers") or 0))))
    return out


def rates(token, metric_set, metric, days=14):
    info = _call(token, metric_set)["freshnessInfo"]["freshnesses"]
    end = [f for f in info if f["aggregationPeriod"] == "DAILY"][0]["latestEndTime"]
    first = datetime.date(end["year"], end["month"], end["day"]) - datetime.timedelta(days=days)
    start = {"year": first.year, "month": first.month, "day": first.day, "timeZone": end["timeZone"]}
    body = {"timelineSpec": {"aggregationPeriod": "DAILY", "startTime": start, "endTime": end},
            "dimensions": ["versionCode"], "metrics": [metric, "distinctUsers"], "pageSize": 1000}
    rows = []
    while True:
        page = _call(token, metric_set + ":query", body)
        rows += page.get("rows", [])
        if not page.get("nextPageToken"):
            return flat(rows, metric)
        body["pageToken"] = page["nextPageToken"]


def issues(token, days=14):
    """Every crash or freeze Google grouped, any number of phones. The interval
    is always sent, never left to the API's own default window."""
    now = datetime.datetime.now(datetime.timezone.utc).replace(minute=0, second=0, microsecond=0)
    q = {"pageSize": 50}
    for name, t in (("startTime", now - datetime.timedelta(days=days)), ("endTime", now)):
        for part, v in (("year", t.year), ("month", t.month), ("day", t.day), ("hours", t.hour)):
            q["interval.%s.%s" % (name, part)] = v
        q["interval.%s.timeZone.id" % name] = "UTC"
    return _call(token, "errorIssues:search?" + urllib.parse.urlencode(q)).get("errorIssues", [])


def lines(crash, anr, found, days=14):
    out = ["Google's own count, last %d days (phones that share data; days with too few are left out):" % days]
    frozen = {(d, b): s for d, b, s, _n in anr}
    for day, build, share, phones in sorted(crash, reverse=True)[:8]:
        f = frozen.get((day, build))
        out.append("  %s  build %d  crashed %.2f%%  froze %s  of about %d phones" % (
            day, build, 100 * share, "?" if f is None else "%.2f%%" % (100 * f), phones))
    builds = sorted({b for _d, b, _s, _n in crash})
    out.append("  Builds with numbers: %s. Any other build has none yet, which is not zero."
               % (", ".join(map(str, builds)) or "none"))
    if not found:
        out.append("  Problems Google lists: none, on any build")
    for i in found:
        out.append("  PROBLEM %s  builds %s to %s  %s reports  %s  %s" % (
            i.get("type"), i.get("firstAppVersion", {}).get("versionCode", "?"),
            i.get("lastAppVersion", {}).get("versionCode", "?"), i.get("errorReportCount", "?"),
            i.get("cause", ""), i.get("location", "")))
    return out


def report(days=14):
    t = _token()
    return lines(rates(t, "crashRateMetricSet", "userPerceivedCrashRate", days),
                 rates(t, "anrRateMetricSet", "userPerceivedAnrRate", days), issues(t, days), days)


if __name__ == "__main__":
    print("\n".join(report()))
    sys.exit(0)
