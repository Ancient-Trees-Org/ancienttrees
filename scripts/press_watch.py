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

2. WHERE IT CAME FROM, without Chrome (Hidde, 2026-12-16, "Yes, build 1 to 3";
   the night search in his Chrome had explained none of 8 spikes):
   a. OURSELVES FIRST. A mass mail of ours that day or the day before, or a
      launch (`--launch`), explains a spike when it is big enough for the
      phones that came and, for an Android mail, when the new phones are
      Android (own_cause()). One line for all its countries; its tail gets none.
   b. GOOGLE NEWS, one search feed per country edition a day, no login
      (read_news()): his name or the site's address, outside English also the
      app's name. New articles reach the digest once, and one in a spiking
      country's edition is named beside the spike as the possible source.
   c. Still nothing: one line with ready-made Instagram and Google searches for
      Hidde to tap. No script and no session searches Instagram or Facebook.
   `--source <day> <CC> "<outlet>" <url>` records what he or a session found.

3. GOOGLE ALERTS AS RSS (--alerts, in the digest run): the feed addresses Hidde
   made at google.com/alerts with "Deliver to: RSS feed" live in
   data/press-alerts.json (`--add-feed <url>`). One GET per feed a day, no login,
   no mailbox: a row in data/google-touch.json says so. New items reach the digest
   once.

    python3 scripts/press_watch.py --scan [--day YYYY-MM-DD]   compute and store spikes
    python3 scripts/press_watch.py --alerts                    read the alert feeds
    python3 scripts/press_watch.py --news                      read Google News
    python3 scripts/press_watch.py --launch DAY "what" [android|ios]   a launch of ours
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
OWN_MAILS = 100     # a batch of this many mails in a day can move the numbers
OWN_SHARE = 0.5     # ... but never bring more new phones than this share of it
OWN_PLATFORM = 0.7  # an Android mail explains a country whose new phones are this Android
TAIL_SHOW = 50      # a tail smaller than this gets no line
NEWS_DAYS = 14      # an article older than this is not news when first seen
FRESH_DAYS = 3      # published longer ago than this when we found it: "Found late", not news
SENT = os.path.join(ROOT, "data", "outreach-sent.json")   # private, pulled on the runner

# Google News editions, one request each a day.
EDITIONS = {
    "GB": "en", "US": "en", "CA": "en", "AU": "en", "NZ": "en", "IE": "en",
    "IT": "it", "ES": "es", "PT": "pt", "FR": "fr", "BE": "fr", "DE": "de",
    "AT": "de", "CH": "de", "NL": "nl", "SE": "sv", "NO": "no", "DK": "da",
    "PL": "pl", "JP": "ja",
}
# What a post about us would say, for the search links Hidde taps.
TAP = {"it": "app alberi", "es": "app árboles", "pt": "app árvores", "fr": "app arbres",
       "de": "app alte bäume", "nl": "app bomen", "sv": "app träd", "no": "app trær",
       "da": "app træer", "pl": "aplikacja drzewa", "ja": "巨木 アプリ"}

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
    st.setdefault("news", [])
    st.setdefault("launches", [])
    return st


def save(st, today=None):
    today = today or datetime.date.today()
    cut = (today - datetime.timedelta(days=KEEP_DAYS)).isoformat()
    st["spikes"] = [s for s in st["spikes"] if s.get("day", "") >= cut]
    st["alerts"] = [a for a in st["alerts"] if a.get("found", "") >= cut]
    st["news"] = [a for a in st["news"] if a.get("found", "") >= cut]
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


def android_share(day):
    """{country: share of the day's new phones that are Android}, from PostHog."""
    import daily_digest as dd
    key = os.environ.get("POSTHOG_READ_KEY")
    if not key:
        import posthog
        key = posthog.read_key()
    project, why = dd._ph_project(key)
    if not project:
        raise RuntimeError("PostHog project unreadable: %s" % why)
    ours, _cfg = dd._ph_ours()
    rows = dd._posthog("""
        SELECT c, countIf(os LIKE 'Android%%') a, count() n FROM (
            SELECT distinct_id, min(timestamp) f,
                   argMin(properties.$geoip_country_code, timestamp) c,
                   argMin(toString(properties.os), timestamp) os
            FROM events %s GROUP BY distinct_id)
        WHERE toDate(f) = toDate('%s') AND c IS NOT NULL
        GROUP BY c LIMIT 1000""" % (("WHERE " + ours) if ours else "", day), key, project)
    return {str(c): a / n for c, a, n in rows if n}


def mass_mails(day):
    """Our mails to many people on `day` and the day before: [(batch, count)].
    Mails Hidde sent by hand, press and one-person mails are not a wave."""
    try:
        with open(SENT, encoding="utf-8") as f:
            sent = json.load(f).get("sent", [])
    except (OSError, ValueError):
        return []
    d = datetime.date.fromisoformat(day)
    days = {day, (d - datetime.timedelta(days=1)).isoformat()}
    n = {}
    for s in sent:
        b = s.get("batch") or ""
        if s.get("date") in days and not re.match(r"sent by hand|sighting-|contributor-|press-|reply-", b):
            # Waves of one mail are one mail: android-launch-wave2-2026-12-12.
            b = re.sub(r"(-fixup|-wave\d+|-\d{4}-\d\d-\d\d)+$", "", b)
            n[b] = n.get(b, 0) + 1
    return sorted(((b, c) for b, c in n.items() if c >= OWN_MAILS), key=lambda x: -x[1])


def own_cause(day, cc, total, mails, launches, android):
    """What we did ourselves that explains this country's spike, or None. Pure.
    total: new phones that day in all spiking countries together."""
    def fits(what):
        if "android" in what.lower():
            return android.get(cc, 0) >= OWN_PLATFORM
        if re.search(r"ios|iphone", what.lower()):
            return cc in android and android[cc] <= 1 - OWN_PLATFORM
        return True
    for batch, n in mails:
        if total <= n * OWN_SHARE and fits(batch):
            return "our own mail (%s, %s sent)" % (batch.replace("-", " "), format(n, ","))
    d = datetime.date.fromisoformat(day)
    for x in launches:
        gap = (d - datetime.date.fromisoformat(x["day"])).days
        if 0 <= gap <= 1 and fits("%s %s" % (x.get("platform") or "", x["what"])):
            return "our own launch (%s)" % x["what"]
    return None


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
    mails = mass_mails(day)
    if found and (mails or st["launches"]):
        try:
            android = android_share(day)
        except Exception as e:
            android, note = {}, (note + "; " if note else "") + "phone types unavailable (%s)" % str(e)[:80]
        total = sum(s["n"] for s in found)
        for row in st["spikes"]:
            if row["day"] != day or (row.get("source") and not row.get("own")) or row.get("web_only"):
                continue
            own = own_cause(day, row["country"], total, mails, st["launches"], android)
            if own:
                row.update({"source": own, "source_url": None, "own": True})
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
    row.pop("own", None)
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


def only_the_words(title, snippet):
    """True when an alert only says "ancient trees" as ordinary words, never as our
    name (Hidde, 2026-12-19, an Artsy show of paintings with "ancient trees" beside
    Artsy's own "Get the app"). Google shows the words it matched; when they are not
    in the snippet at all we cannot tell, and the item stays."""
    text = " ".join((title + " " + snippet).split())
    if re.search(r"ancienttrees|burgmans", text, re.I) or re.search(r"Ancient Trees|ANCIENT TREES", text):
        return False
    return bool(re.search(r"ancient trees", text, re.I))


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
        if only_the_words(out[-1]["title"], _plain(e.findtext("a:content", default="", namespaces=ns))):
            out[-1]["not_us"] = True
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
            st["alerts"].append(it)     # one that is not about us is kept, so it is never new again
            if not it.get("not_us"):
                new.append(it)
    save(st)
    return new


# ---------------------------------------------------------------- Google News

def news_url(cc):
    lang = EDITIONS[cc]
    q = '"Hidde Burgmans" OR "ancienttrees.app"'
    if lang != "en":    # in English the two words are any old wood
        q += ' OR "Ancient Trees" app'
    return "https://news.google.com/rss/search?" + urllib.parse.urlencode({
        "q": q + " when:%dd" % NEWS_DAYS, "hl": lang if lang != "en" else "en-" + cc,
        "gl": cc, "ceid": "%s:%s" % (cc, lang)})


def parse_news(xml_bytes):
    import email.utils
    out = []
    for e in ET.fromstring(xml_bytes).iter("item"):
        src = (e.findtext("source") or "").strip()
        title = _plain(e.findtext("title"))
        if src and title.endswith(" - " + src):
            title = title[:-len(src) - 3]
        try:
            pub = email.utils.parsedate_to_datetime(e.findtext("pubDate")).date().isoformat()
        except (TypeError, ValueError):
            pub = ""
        out.append({"title": title, "outlet": src, "link": (e.findtext("link") or "").strip(),
                    "published": pub})
    return out


def merge_news(st, cc, items, today):
    """File one edition's articles. Returns the new ones. One article is one row
    whatever the edition; the editions that carry it are listed on it."""
    new = []
    for it in items:
        row = next((a for a in st["news"] if (a["outlet"], a["title"]) == (it["outlet"], it["title"])), None)
        if row is None:
            row = dict(it, found=today, editions=[])
            st["news"].append(row)
            new.append(row)
        if cc not in row["editions"]:
            row["editions"].append(cc)
    return new


def read_news(today=None, pause=2):
    """One GET per edition. Returns (new articles, editions that failed)."""
    import time
    today = (today or datetime.date.today()).isoformat()
    st = load()
    new, failed = [], []
    for cc in EDITIONS:
        try:
            req = urllib.request.Request(news_url(cc), headers={"User-Agent": "press-watch/1.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                new += merge_news(st, cc, parse_news(r.read()), today)
        except Exception as e:  # one edition down never hides the others
            failed.append("%s %s" % (cc, str(e)[:40]))
        time.sleep(pause)
    save(st)
    return new, failed


def news_near(st, day, cc):
    """Articles in this country's edition published from the day before the
    spike to the day after it, newest first. Not two days: TGCom24 of 11-22
    would then be named for Corriere's spike of 11-24."""
    d = datetime.date.fromisoformat(day)
    lo, hi = (d - datetime.timedelta(days=1)).isoformat(), (d + datetime.timedelta(days=1)).isoformat()
    return sorted((a for a in st["news"] if cc in a["editions"] and lo <= a["published"] <= hi),
                  key=lambda a: a["published"], reverse=True)


def tap_links(cc):
    words = TAP.get(EDITIONS.get(cc, "en"), "ancient trees app")
    return "[search Instagram](https://www.instagram.com/explore/search/keyword/?%s) · [search Google](https://www.google.com/search?%s)" % (
        urllib.parse.urlencode({"q": words}),
        urllib.parse.urlencode({"q": '"Ancient Trees" ' + words, "tbs": "qdr:w"}))


# ---------------------------------------------------------------- digest

def in_digest(a, day):
    """Does this article belong in the digest of `day`? Each one stands in one
    digest only: the Cottesloe alert stood in two (12-11 and 12-12), because the
    digest of `day` is written the morning after."""
    if a.get("not_us"):
        return False
    nxt = (datetime.date.fromisoformat(day) + datetime.timedelta(days=1)).isoformat()
    return a["digest"] == day if a.get("digest") else a.get("found") in (day, nxt)


def is_late(a):
    """Published more than FRESH_DAYS before we found it. Without a date it counts as fresh."""
    try:
        gap = datetime.date.fromisoformat(a["found"]) - datetime.date.fromisoformat(a["published"])
    except (KeyError, TypeError, ValueError):
        return False
    return gap.days > FRESH_DAYS


def article_lines(st, day):
    """Fresh articles first, then what we found late, with its date (Hidde,
    2026-12-18, on a VDnews piece of 6 December shown as news: "not that new right")."""
    fresh, late = [], []
    for kind, label in (("news", "In the news"), ("alerts", "Google Alert")):
        for a in st[kind]:
            if not in_digest(a, day):
                continue
            what = "[%s](%s)" % (a["title"] or a["link"], a["link"])
            if a.get("outlet"):
                what += ", " + a["outlet"]
            if is_late(a):
                late.append("- Found late: %s (published %s)" % (what, a["published"]))
            else:
                fresh.append("- %s: %s%s" % (label, what, " (%s)" % a["published"] if a.get("published") else ""))
    return fresh + late


def mark_digested(day):
    """Remember which digest each article stood in, so the next one leaves it out."""
    st = load()
    for a in st["news"] + st["alerts"]:
        if in_digest(a, day):
            a["digest"] = day
    save(st)


def block(day):
    """The digest block for the UTC day `day`: spikes on that day, and alert and
    news items found since. None when there is nothing, so a normal day costs no
    line. A small tail, and any tail of our own mail, is nothing."""
    st = load()
    first = {(s["day"], s["country"]): s for s in st["spikes"]}
    own, lines = {}, []
    for s in sorted((s for s in st["spikes"] if s["day"] == day), key=lambda s: -(s.get("app") or 0)):
        src, url = s.get("source"), s.get("source_url")
        if s.get("follows") and (not src or s.get("own")):
            f = first.get((s["follows"], s["country"]), {})
            if f.get("own") or s.get("own") or (s.get("app") or 0) < TAIL_SHOW:
                continue
            src, url = "the tail of %s's spike (%s)" % (s["follows"], f.get("source") or "source not found"), None
        if s.get("own"):
            own.setdefault(src, []).append("%s %d" % (name(s["country"]), s.get("app") or 0))
            continue
        web = ""
        if s.get("web") is not None:
            web = "; website %d new (normally %s)" % (s["web"], _num(s.get("web_normal")))
        if src and not src.lower().startswith("not found"):
            src = "Source: " + ("[%s](%s)" % (src, url) if url else src)
        else:
            near = news_near(st, day, s["country"])
            src = ("Possible source: " + "; ".join("[%s, %s](%s)" % (a["outlet"], a["title"], a["link"]) for a in near[:2])
                   if near else "No mail of ours and no news article explains it: " + tap_links(s["country"]))
        lines.append("- **%s: %d new phones** (normally %s)%s. %s." % (
            name(s["country"]), s.get("app") or 0, _num(s.get("app_normal")), web, src))
    for src, where in own.items():
        lines.append("- From %s: %s new phones." % (src, ", ".join(where)))
    lines += article_lines(st, day)
    if not lines:
        return None
    return "\n".join(["**Where did they come from?** (a country far above its normal day, and articles about us)", ""] + lines)


def status_line(day):
    """One line for a quiet day, so the watch is visible when it finds nothing
    (Hidde, 2026-12-08: "ook mis ik wat we hadden afgesproken over dat je in
    de gaten zou houden of er iets van een alert is"; block() returns None on a
    normal day, which looked like no watch at all)."""
    st = load()
    week = (datetime.date.fromisoformat(day) - datetime.timedelta(days=6)).isoformat()
    spikes = [s for s in st["spikes"] if s.get("day", "") >= week]
    alerts = [a for a in st["alerts"] + st["news"] if a.get("found", "") >= week and not a.get("not_us")]
    return ("**Press and mentions:** nothing new yesterday. Watched: new phones per country (a spike is "
            "15+ and three times a normal day), Google News in %d countries and %d Google Alerts. "
            "Last 7 days: %d spike%s, %d article%s." % (
                len(EDITIONS), len(feeds()), len(spikes), "" if len(spikes) == 1 else "s",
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
    try:
        _new, failed = read_news(today)
        if failed:
            notes.append("Google News failed for " + ", ".join(failed))
    except Exception as e:
        failed = list(EDITIONS)
        notes.append("Google News failed (%s)" % str(e)[:90])
    b = block(day)
    try:
        mark_digested(day)
    except Exception as e:
        notes.append("articles not marked as shown (%s)" % str(e)[:90])
    if notes:
        print("press_watch: " + "; ".join(notes))
    if len(failed) > len(EDITIONS) // 2:    # silence must not read as "no articles"
        b = (b or status_line(day)) + "\n\n**Google News could not be read** for %d of %d countries." % (
            len(failed), len(EDITIONS))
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
    assert "not_us" not in items[0], items
    artsy = xml.replace(b"</entry>", b"""<content type="html">Get the &lt;b&gt;app&lt;/b&gt;, get the art. Scenes of
      mountains, &lt;b&gt;ancient trees&lt;/b&gt;, and wildlife.</content></entry>""")
    assert parse_feed(artsy)[0].get("not_us"), parse_feed(artsy)         # the words, not our name
    assert "not_us" not in parse_feed(artsy.replace(b"ancient trees", b"Ancient Trees"))[0]
    assert not in_digest({"found": "2026-12-19", "digest": "2026-12-18", "not_us": True}, "2026-12-18")
    assert not only_the_words("Old oaks", "a walk past ancient trees, says Hidde Burgmans")
    assert not only_the_words("Council", "three mature street trees")     # cannot tell: it stays
    # Our own mail explains a spike only when it is big enough and on the right phones.
    wave, invites = [("android-launch", 2273)], [("android-test-invite", 200)]
    assert own_cause("2026-12-13", "GB", 373, wave, [], {"GB": .95}).startswith("our own mail")
    assert own_cause("2026-11-24", "IT", 437, invites, [], {"IT": .9}) is None      # Corriere, not 200 mails
    assert own_cause("2026-11-23", "DK", 19, invites, [], {"DK": 0}) is None        # iPhones, Android mail
    play = [{"day": "2026-12-12", "what": "Play", "platform": "android"}]
    assert own_cause("2026-12-13", "GB", 54, [], play, {"GB": .9}).startswith("our own launch")
    assert own_cause("2026-12-14", "GB", 54, [], play, {"GB": .9}) is None
    rss = b"""<rss><channel><item><title>Trees a detour away - CTV News</title><link>https://n/1</link>
      <pubDate>Sun, 29 Nov 2026 13:00:00 GMT</pubDate><source url="https://ctv">CTV News</source></item></channel></rss>"""
    got = parse_news(rss)
    assert got == [{"title": "Trees a detour away", "outlet": "CTV News", "link": "https://n/1",
                    "published": "2026-11-29"}], got
    st = {"news": []}
    assert len(merge_news(st, "CA", got, "2026-11-30")) == 1
    assert merge_news(st, "GB", got, "2026-12-01") == []             # one article, two editions
    assert news_near(st, "2026-11-29", "CA") and not news_near(st, "2026-12-01", "CA")
    assert "Ancient+Trees" not in news_url("GB") and "Ancient+Trees" in news_url("IT")
    vd = {"title": "L'app", "outlet": "VDnews", "link": "https://n/2", "published": "2026-12-06", "found": "2026-12-18"}
    new = {"title": "Trees", "outlet": "CTV", "link": "https://n/3", "published": "2026-12-15", "found": "2026-12-18"}
    al = {"title": "Council", "link": "https://n/4", "published": "", "found": "2026-12-18"}
    st = {"news": [vd, new], "alerts": [al]}
    assert article_lines(st, "2026-12-17") == [
        "- In the news: [Trees](https://n/3), CTV (2026-12-15)", "- Google Alert: [Council](https://n/4)",
        "- Found late: [L'app](https://n/2), VDnews (published 2026-12-06)"], article_lines(st, "2026-12-17")
    for a in (vd, new, al):
        a["digest"] = "2026-12-17"
    assert len(article_lines(st, "2026-12-17")) == 3 and article_lines(st, "2026-12-18") == []   # one digest each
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
            print("%s %s %s: %s new phones (normally %s), website %s."
                  % (s["day"], s["country"], name(s["country"]), s.get("app"), _num(s.get("app_normal")), s.get("web")))
        return 0
    if "--news" in argv:
        new, failed = read_news()
        for a in new:
            print("%s  %s  %s  %s" % (a["published"], a["outlet"], a["title"], ",".join(a["editions"])))
        print("%d new article(s); %d edition(s) failed %s" % (len(new), len(failed), failed or ""))
        return 0
    if "--launch" in argv:
        i = argv.index("--launch")
        st = load()
        st["launches"].append({"day": argv[i + 1], "what": argv[i + 2],
                               "platform": argv[i + 3] if len(argv) > i + 3 else None})
        save(st)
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
