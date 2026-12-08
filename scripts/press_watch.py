#!/usr/bin/env python3
"""Were we published somewhere? A spike line for the digest, a source search on
the Mac when one comes, and Google Alerts read as RSS.

Hidde, 2026-12-07, "ja bouw stap 1 en 2 en 3", after Italy gave 111 new phones
on a Sunday and nobody knew why. A session found it by hand: VD (@vdnews, an
Italian social news page, 645k followers) had posted a carousel about the app at
10:00 that morning, no link, no tag, nothing a search engine had indexed. Same
day Inspiring News (Barcelona) put its interview up as an Instagram post. Press
that matters shows in the numbers; press that does not, he does not need to know.

1. THE SPIKE LINE (--scan, run by daily_digest.py at GitHub): new phones per
   country for the previous UTC day (PostHog, first event ever, our own testing
   cut exactly as the digest cuts it), against the median of the seven days
   before. A country is a spike at SPIKE_MIN phones or more AND SPIKE_TIMES the
   normal day. New website visitors per country (Google Analytics, a sample: only
   those who accepted the cookie bar) ride along as a second column, because an
   article with a link moves the web and a post without one does not. Spikes go
   into data/press-watch.json; the digest prints one block, and nothing on a
   normal day.

2. THE SOURCE SEARCH (the Mac's 02:30 morning package, nacht-ochtendpakket):
   `--status` prints the spikes of the last three days that have no source yet.
   For each, the package searches Instagram and Facebook in Hidde's Chrome, a few
   read-only searches in the country's language, only then (never a daily sweep:
   an account that searches like a script every night is how we lost the Gmail),
   and records what it found with
       python3 scripts/press_watch.py --source 2026-12-06 IT "VD (@vdnews) carousel, 645k followers" https://www.instagram.com/p/...
   or `--source <day> <CC> "not found"`. The comments under the post, with
   names, go only to out/night/<date>/press.md, never the repository.

3. GOOGLE ALERTS AS RSS (--alerts, in the digest run): the feed addresses Hidde
   made at google.com/alerts with "Deliver to: RSS feed" live in
   data/press-alerts.json (`--add-feed <url>`). One GET per feed a day, no login,
   no mailbox: a row in data/google-touch.json says so. New items reach the digest
   once.

    python3 scripts/press_watch.py --scan [--day YYYY-MM-DD]   compute and store spikes
    python3 scripts/press_watch.py --alerts                    read the alert feeds
    python3 scripts/press_watch.py --status                    spikes without a source (last 3 days)
    python3 scripts/press_watch.py --source DAY CC "what" [url]
    python3 scripts/press_watch.py --add-feed URL
    python3 scripts/press_watch.py --print                     the digest block as it stands
    python3 scripts/press_watch.py --selftest
"""
import datetime
import json
import os
import re
import statistics
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
STATE = os.path.join(ROOT, "data", "press-watch.json")
FEEDS = os.path.join(ROOT, "data", "press-alerts.json")

SPIKE_MIN = 15      # phones in a day before a country can be a spike at all
SPIKE_TIMES = 3     # ... and this many times its normal day
BASE_DAYS = 7       # the normal day is the median of this many days before
STATUS_DAYS = 3     # how far back --status looks for spikes without a source
KEEP_DAYS = 120     # spikes and alert items older than this leave the file

COUNTRY = {
    "IT": "Italy", "ES": "Spain", "PT": "Portugal", "FR": "France", "DE": "Germany",
    "NL": "Netherlands", "BE": "Belgium", "LU": "Luxembourg", "AT": "Austria",
    "CH": "Switzerland", "DK": "Denmark", "NO": "Norway", "SE": "Sweden", "FI": "Finland",
    "GB": "United Kingdom", "IE": "Ireland", "US": "United States", "CA": "Canada",
    "AU": "Australia", "NZ": "New Zealand", "JP": "Japan", "PL": "Poland", "CZ": "Czechia",
    "GR": "Greece", "HR": "Croatia", "SI": "Slovenia", "HU": "Hungary", "RO": "Romania",
    "MX": "Mexico", "BR": "Brazil", "AR": "Argentina", "ZA": "South Africa", "IN": "India",
    "SG": "Singapore", "KR": "South Korea", "TW": "Taiwan", "IL": "Israel", "TR": "Turkey",
}
LANGUAGE = {"IT": "Italian", "ES": "Spanish", "PT": "Portuguese", "FR": "French",
            "DE": "German", "AT": "German", "CH": "German or French", "NL": "Dutch",
            "BE": "Dutch or French", "DK": "Danish", "NO": "Norwegian", "SE": "Swedish",
            "JP": "Japanese", "PL": "Polish", "BR": "Portuguese", "MX": "Spanish",
            "AR": "Spanish"}


def name(cc):
    return COUNTRY.get(cc, cc)


# ---------------------------------------------------------------- state

def load():
    try:
        with open(STATE, encoding="utf-8") as f:
            st = json.load(f)
    except (OSError, ValueError):
        st = {}
    st.setdefault("spikes", [])
    st.setdefault("alerts", [])
    return st


def save(st, today=None):
    today = today or datetime.date.today()
    cut = (today - datetime.timedelta(days=KEEP_DAYS)).isoformat()
    st["spikes"] = [s for s in st["spikes"] if s.get("day", "") >= cut]
    st["alerts"] = [a for a in st["alerts"] if a.get("found", "") >= cut]
    st["rule"] = ("Spikes of new phones per country and Google Alerts items, written by "
                  "scripts/press_watch.py (Hidde, 2026-12-07). Public facts only: a post's "
                  "outlet and address, never the people in its comments.")
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(st, f, indent=1, ensure_ascii=False)
        f.write("\n")


# ---------------------------------------------------------------- spikes

def find_spikes(series, day):
    """series: {country: {iso_day: count}}. Returns the spikes on `day`, biggest
    first, as dicts {country, n, normal}. Pure, so the selftest can hold it."""
    d = datetime.date.fromisoformat(day)
    before = [(d - datetime.timedelta(days=i)).isoformat() for i in range(1, BASE_DAYS + 1)]
    out = []
    for cc, days in series.items():
        n = int(days.get(day, 0))
        if n < SPIKE_MIN:
            continue
        normal = statistics.median([int(days.get(b, 0)) for b in before])
        if n >= SPIKE_TIMES * max(normal, 1):
            out.append({"country": cc, "n": n, "normal": normal})
    return sorted(out, key=lambda s: -s["n"])


def app_series(day, days=BASE_DAYS + 1):
    """New phones per country per day from PostHog: an install counts on the day
    of its first event, in the country of that event."""
    import daily_digest as dd
    key = os.environ.get("POSTHOG_READ_KEY")
    if not key:
        import posthog
        key = posthog.read_key()
    if not key:
        raise RuntimeError("no PostHog read key")
    project, why = dd._ph_project(key)
    if not project:
        raise RuntimeError("PostHog project unreadable: %s" % why)
    ours, _cfg = dd._ph_ours()
    start = (datetime.date.fromisoformat(day) - datetime.timedelta(days=days - 1)).isoformat()
    rows = dd._posthog("""
        SELECT toString(toDate(f)) d, c, count() n FROM (
            SELECT distinct_id, min(timestamp) f,
                   argMin(properties.$geoip_country_code, timestamp) c
            FROM events %s GROUP BY distinct_id)
        WHERE toDate(f) >= toDate('%s') AND toDate(f) <= toDate('%s') AND c IS NOT NULL
        GROUP BY d, c LIMIT 10000""" % (("WHERE " + ours) if ours else "", start, day), key, project)
    out = {}
    for d, c, n in rows:
        out.setdefault(str(c), {})[str(d)] = int(n)
    return out


def web_series(day, days=BASE_DAYS + 1):
    """New website visitors per country per day from Google Analytics (a sample)."""
    import ga_report
    c = ga_report.creds()
    if not c:
        raise RuntimeError("no GA credentials")
    tok = ga_report._token(c)
    start = (datetime.date.fromisoformat(day) - datetime.timedelta(days=days - 1)).isoformat()
    rows = ga_report._report(tok, {
        "dateRanges": [{"startDate": start, "endDate": day}],
        "dimensions": [{"name": "date"}, {"name": "countryId"}],
        "metrics": [{"name": "newUsers"}], "limit": 5000})
    out = {}
    for d, cc, n in rows:
        iso = "%s-%s-%s" % (d[:4], d[4:6], d[6:])
        out.setdefault(cc, {})[iso] = int(float(n))
    return out


def scan(day):
    """Compute the spikes on `day` and store them. Returns (spikes, note)."""
    app = app_series(day)
    note = ""
    try:
        web = web_series(day)
    except Exception as e:
        web, note = {}, "web numbers unavailable today (%s)" % str(e)[:80]
    found = find_spikes(app, day)
    # A country whose website jumped while the app did not still counts: an
    # article with a link sends people to the site first.
    for s in find_spikes(web, day):
        if not any(f["country"] == s["country"] for f in found):
            found.append({"country": s["country"], "n": int(app.get(s["country"], {}).get(day, 0)),
                          "normal": None, "web_only": True})
    st = load()
    for s in found:
        cc = s["country"]
        wdays = web.get(cc, {})
        wnormal = statistics.median([int(wdays.get((datetime.date.fromisoformat(day) - datetime.timedelta(days=i)).isoformat(), 0))
                                     for i in range(1, BASE_DAYS + 1)]) if wdays else None
        row = next((r for r in st["spikes"] if r["day"] == day and r["country"] == cc), None)
        if row is None:
            row = {"day": day, "country": cc, "source": None, "source_url": None}
            st["spikes"].append(row)
        row.update({"app": s["n"], "app_normal": s["normal"],
                    "web": int(wdays.get(day, 0)) if wdays else None, "web_normal": wnormal})
        # The day after a spike is usually its tail (TGCom24 on 11-22 gave 62 on
        # 11-23): no new search, unless it is bigger than the spike it follows,
        # which is a new source (Corriere's 436 on 11-24, two days after TGCom24).
        prev = tail_of(st["spikes"], day, cc, s["n"])
        if prev:
            row["follows"] = prev
        else:
            row.pop("follows", None)
        if s.get("web_only"):
            row["web_only"] = True
    save(st)
    return found, note


def tail_of(spikes, day, cc, n):
    """The day of an earlier, at least as big spike in the same country within
    STATUS_DAYS before `day`, or None."""
    d = datetime.date.fromisoformat(day)
    for i in range(1, STATUS_DAYS + 1):
        b = (d - datetime.timedelta(days=i)).isoformat()
        for s in spikes:
            if s["day"] == b and s["country"] == cc and (s.get("app") or 0) >= n:
                return s.get("follows") or b
    return None


def unsourced(today=None):
    today = today or datetime.date.today()
    cut = (today - datetime.timedelta(days=STATUS_DAYS)).isoformat()
    return [s for s in load()["spikes"]
            if s["day"] >= cut and not s.get("source") and not s.get("follows")]


def set_source(day, cc, what, url=None):
    st = load()
    cc = cc.upper()
    row = next((r for r in st["spikes"] if r["day"] == day and r["country"] == cc), None)
    if row is None:
        row = {"day": day, "country": cc}
        st["spikes"].append(row)
    row["source"] = what
    row["source_url"] = url
    row["source_found"] = datetime.date.today().isoformat()
    save(st)
    return row


# ---------------------------------------------------------------- alerts

def feeds():
    try:
        with open(FEEDS, encoding="utf-8") as f:
            return json.load(f).get("feeds", [])
    except (OSError, ValueError):
        return []


def add_feed(url):
    if not re.match(r"^https://www\.google\.com/alerts/feeds/\d+/\d+$", url.strip()):
        raise SystemExit("not a Google Alerts feed address (https://www.google.com/alerts/feeds/<n>/<n>)")
    cur = feeds()
    if url.strip() not in cur:
        cur.append(url.strip())
    with open(FEEDS, "w", encoding="utf-8") as f:
        json.dump({"rule": "Google Alerts RSS feeds made by Hidde at google.com/alerts "
                           "(Deliver to: RSS feed). Read once a day by press_watch.py --alerts, "
                           "no login (data/google-touch.json).", "feeds": cur}, f, indent=1)
        f.write("\n")
    return cur


def _real_link(href):
    """Alerts wrap every link in google.com/url?...&url=<the page>."""
    q = urllib.parse.parse_qs(urllib.parse.urlparse(href).query)
    return (q.get("url") or [href])[0]


def _plain(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).replace("&amp;", "&") \
        .replace("&#39;", "'").replace("&quot;", '"').strip()


def parse_feed(xml_bytes):
    ns = {"a": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(xml_bytes)
    out = []
    for e in root.findall("a:entry", ns):
        link = e.find("a:link", ns)
        out.append({
            "id": (e.findtext("a:id", default="", namespaces=ns) or "").strip(),
            "title": _plain(e.findtext("a:title", default="", namespaces=ns)),
            "link": _real_link(link.get("href", "")) if link is not None else "",
            "published": (e.findtext("a:published", default="", namespaces=ns) or "")[:10],
        })
    return out


def read_alerts(today=None):
    """One GET per feed. Returns the new items, stored with today's date."""
    today = (today or datetime.date.today()).isoformat()
    st = load()
    seen = {a["id"] for a in st["alerts"]} | {a["link"] for a in st["alerts"]}
    new = []
    for url in feeds():
        req = urllib.request.Request(url, headers={"User-Agent": "press-watch/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            items = parse_feed(r.read())
        for it in items:
            if it["id"] in seen or it["link"] in seen:
                continue
            seen.update((it["id"], it["link"]))
            it["found"] = today
            st["alerts"].append(it)
            new.append(it)
    save(st)
    return new


# ---------------------------------------------------------------- digest

def block(day):
    """The digest block for the UTC day `day`: spikes on that day and alert items
    found since. None when there is nothing, so a normal day costs no line."""
    st = load()
    spikes = [s for s in st["spikes"] if s["day"] == day]
    nxt = (datetime.date.fromisoformat(day) + datetime.timedelta(days=1)).isoformat()
    items = [a for a in st["alerts"] if a.get("found") in (day, nxt)]
    if not spikes and not items:
        return None
    out = ["**Where did they come from?** (a country far above its normal day, and Google Alerts)", ""]
    for s in sorted(spikes, key=lambda s: -(s.get("app") or 0)):
        normal = s.get("app_normal")
        web = ""
        if s.get("web") is not None:
            web = "; website %d new (normally %s)" % (s["web"], _num(s.get("web_normal")))
        src = s.get("source")
        if src and s.get("source_url"):
            src = "[%s](%s)" % (src, s["source_url"])
        if not src and s.get("follows"):
            first = next((p for p in st["spikes"] if p["day"] == s["follows"]
                          and p["country"] == s["country"]), {})
            src = "the tail of %s's spike (%s)" % (s["follows"], first.get("source") or "source not found")
        out.append("- **%s: %d new phones** (normally %s)%s. Source: %s." % (
            name(s["country"]), s.get("app") or 0, _num(normal), web,
            src or "not found yet; the morning package searches Instagram and Facebook"))
    for a in items:
        out.append("- Google Alert: [%s](%s)%s" % (a["title"] or a["link"], a["link"],
                                                   " (%s)" % a["published"] if a.get("published") else ""))
    return "\n".join(out)


def status_line(day):
    """One line for a quiet day, so the watch is visible when it finds nothing
    (Hidde, 2026-12-08: "ook mis ik wat we hadden afgesproken over dat je in
    de gaten zou houden of er iets van een alert is"; block() returns None on a
    normal day, which looked like no watch at all)."""
    st = load()
    week = (datetime.date.fromisoformat(day) - datetime.timedelta(days=6)).isoformat()
    spikes = [s for s in st["spikes"] if s.get("day", "") >= week]
    alerts = [a for a in st["alerts"] if a.get("found", "") >= week]
    n = len(feeds())
    return ("**Press and mentions:** nothing new yesterday. Watched: new phones per country (a spike is "
            "15+ and three times a normal day) and %d Google Alert%s (\"Ancient Trees\" app, \"Hidde "
            "Burgmans\"). Last 7 days: %d spike%s, %d alert item%s." % (
                n, "" if n == 1 else "s", len(spikes), "" if len(spikes) == 1 else "s",
                len(alerts), "" if len(alerts) == 1 else "s"))


def _num(v):
    if v is None:
        return "?"
    return ("%.1f" % v).rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


def digest_section(today):
    """daily_digest.py calls this: scan the previous UTC day, read the alerts,
    return the block (or None). Each half fails on its own."""
    day = (today - datetime.timedelta(days=1)).isoformat()
    notes = []
    try:
        _found, note = scan(day)
        if note:
            notes.append(note)
    except Exception as e:
        notes.append("spike scan failed (%s)" % str(e)[:90])
    if feeds():
        try:
            read_alerts(today)
        except Exception as e:
            notes.append("alert feeds failed (%s)" % str(e)[:90])
    b = block(day)
    if notes:
        print("press_watch: " + "; ".join(notes))
    return b


# ---------------------------------------------------------------- selftest

def selftest():
    day = "2026-12-06"
    d = datetime.date.fromisoformat(day)
    def week(vals):
        return {(d - datetime.timedelta(days=i + 1)).isoformat(): v for i, v in enumerate(vals)}
    it = week([7, 18, 13, 19, 35, 21, 6]); it[day] = 111          # Italy, 6 Dec 2026
    gb = week([7, 10, 7, 11, 8, 8, 6]); gb[day] = 7                # a normal day
    ca = week([0, 0, 0, 0, 0, 1, 0]); ca[day] = 14                 # under the floor
    us = week([9, 13, 40, 11, 13, 9, 9]); us[day] = 30             # high, but not 3x
    got = find_spikes({"IT": it, "GB": gb, "CA": ca, "US": us}, day)
    assert [s["country"] for s in got] == ["IT"], got
    assert got[0]["normal"] == 18, got
    hist = [{"day": "2026-11-22", "country": "IT", "app": 164}]
    assert tail_of(hist, "2026-11-23", "IT", 62) == "2026-11-22"     # the tail
    assert tail_of(hist, "2026-11-24", "IT", 436) is None            # bigger: a new source
    assert tail_of(hist, "2026-11-23", "DK", 19) is None             # another country
    xml = b"""<?xml version="1.0" encoding="utf-8"?><feed xmlns="http://www.w3.org/2005/Atom">
      <entry><id>tag:google.com,2013:googlealerts/feed:1</id>
      <title type="html">Un&#39;app per gli &lt;b&gt;alberi&lt;/b&gt;</title>
      <link href="https://www.google.com/url?rct=j&amp;sa=t&amp;url=https://example.it/a&amp;ct=ga"/>
      <published>2026-12-06T10:00:00Z</published></entry></feed>"""
    items = parse_feed(xml)
    assert items[0]["link"] == "https://example.it/a", items
    assert items[0]["title"] == "Un'app per gli alberi", items
    print("press_watch selftest ok")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    if "--add-feed" in argv:
        print("\n".join(add_feed(argv[argv.index("--add-feed") + 1])))
        return 0
    if "--source" in argv:
        i = argv.index("--source")
        day, cc, what = argv[i + 1], argv[i + 2], argv[i + 3]
        url = argv[i + 4] if len(argv) > i + 4 and not argv[i + 4].startswith("--") else None
        print(json.dumps(set_source(day, cc, what, url), ensure_ascii=False))
        return 0
    if "--status" in argv:
        rows = unsourced()
        if not rows:
            print("no spike without a source in the last %d days" % STATUS_DAYS)
        for s in rows:
            print("%s %s %s: %s new phones (normally %s), website %s. Search Instagram and Facebook in %s."
                  % (s["day"], s["country"], name(s["country"]), s.get("app"), _num(s.get("app_normal")),
                     s.get("web"), LANGUAGE.get(s["country"], "the country's language and English")))
        return 0
    if "--alerts" in argv:
        for a in read_alerts():
            print("%s  %s  %s" % (a.get("published"), a["title"], a["link"]))
        return 0
    day = argv[argv.index("--day") + 1] if "--day" in argv else \
        (datetime.datetime.now(datetime.timezone.utc).date() - datetime.timedelta(days=1)).isoformat()
    if "--scan" in argv:
        found, note = scan(day)
        if note:
            print(note)
    print(block(day) or "nothing on %s" % day)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
