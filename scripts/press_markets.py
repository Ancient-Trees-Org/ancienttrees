#!/usr/bin/env python3
"""The press machine: which market gets a press list next, and what press gave.

Hidde, 2026-12-11: "we know that we need to send out to the press every day /
week to keep the product living without google ... make country lists - focus
on national press or big regions. prioritise countries where we have accounts
and trees and of course where we havent looked for before. A second attempt for
really relevant names i can do on linkedin - but also from this you should keep
score. we need to make this a habit machine not randomly", then, on the
proposal of three nights a week: "blijf maar zoeken hoor geen limiet wat mij
betreft hoe meer relevante email adressen hoe beter".

A market is a country, or a US state ("states zijn landen", the same day). Its
row in data/press-markets.json holds population and the sourcing history; the
numbers that move (new phones and web visitors in 30 days, tree pages, mails,
replies) are computed by --refresh.

The night task `nacht-pers` (Claude app scheduled task, BRIEF_PRESS.md) runs
`--next`, sources that market by OUTREACH_STRATEGY.md's recipe into a batch
file with status on_hold, and records it with `--done`. Nothing is sent: the
digest page shows each ready batch with one sample mail, and a session sends
on Hidde's yes (outreach_send.py, then the knock in the market's own daytime).

    python3 scripts/press_markets.py --refresh          numbers into the file
    python3 scripts/press_markets.py --next [N]         the next N markets to source
    python3 scripts/press_markets.py --done <id> <batch> [--note "..."]
    python3 scripts/press_markets.py --known <id>       everyone already mailed or on a list there, sent or not
    python3 scripts/press_markets.py --linkedin-missing named people without a profile whose own pages nobody read yet
    python3 scripts/press_markets.py --score            per market and per route
    python3 scripts/press_markets.py --linkedin-add <file> a search round into Hidde's LinkedIn list
    python3 scripts/press_markets.py --linkedin-due     A names mailed 7+ days ago, no answer
    python3 scripts/press_markets.py --linkedin "<name>" sent|accepted|replied|declined
"""
import datetime
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "data", "press-markets.json")
LINKEDIN_LOG = os.path.join(ROOT, "drafts", "linkedin-log.json")   # private (names of journalists)
BATCHES = os.path.join(ROOT, "drafts", "batches")
TAGS = os.path.join(ROOT, "data", "outreach-press-tags.json")      # private (addresses)
_TAGS = None
TREE_COUNTRY = {"Czechia": "Czech Republic"}   # the market's name where data/cities spells it differently

TREES_MIN = 20        # fewer tree pages than this: the market waits for trees first (Canada, 2026-12-11)
RESOURCE_DAYS = 60    # a market sourced before comes back after this many days
DEEPER_DAYS = 14      # ...or after this many, for a deeper round, once nothing else is ready
# Hidde, 2026-12-18: "ik zou graag willen dat 5 januari en mega lijst klaar staat", after two nights that
# found no market ready. Until that day a market comes back after 3 days and 10 tree pages are enough;
# a round marked dry (--note "dry: ...") still waits DEEPER_DAYS. After it the numbers above hold again.
SPRINT_UNTIL = "2027-01-05"
SPRINT_DEEPER_DAYS = 3
SPRINT_TREES_MIN = 10
LINKEDIN_AFTER = 7    # days of silence before a named person gets Hidde's LinkedIn note
OUT_OF_FOCUS = {"IL", "IN", "RU"}   # CLAUDE.md rung 5 (Africa is left out by not being seeded)


def today():
    return datetime.date.today().isoformat()


def load():
    return json.load(open(FILE, encoding="utf-8"))


def save(doc):
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


# ---------------------------------------------------------------- numbers

def tree_pages():
    """Tree pages per market (country name or 'US-XX'): trees with a web page."""
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import findable
    states = json.load(open(os.path.join(ROOT, "data", "us-states.json"), encoding="utf-8"))["places"]
    out = {}
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        slug = os.path.basename(path)[:-5]
        try:
            doc = json.load(open(path, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        n = sum(1 for t in doc.get("trees") or [] if not findable.app_only(t))
        if not n:
            continue
        country = doc.get("country") or ""
        key = country
        if country == "United States":
            st = states.get(slug)
            key = "US-" + st if st and len(st) == 2 else "US-" + (STATE_CODES.get(st or "", "") or "?")
        out[key] = out.get(key, 0) + n
    return out


def phones_and_web(markets):
    """New phones (PostHog) and new web visitors (GA) in 30 days, per market id."""
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import press_watch as pw
    day = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
    phones, web = {}, {}
    try:
        for cc, s in (pw.app_series(day, days=30) or {}).items():
            phones[cc] = sum(s.values())
    except Exception as e:  # noqa: BLE001
        print("phones unreadable:", e)
    try:
        for cc, s in (pw.web_series(day, days=30) or {}).items():
            web[cc] = sum(s.values())
    except Exception as e:  # noqa: BLE001
        print("web unreadable:", e)
    try:
        for st, n in us_state_phones(day).items():
            phones["US-" + st] = n
    except Exception as e:  # noqa: BLE001
        print("US states unreadable:", e)
    return phones, web


def us_state_phones(day):
    """New phones per US state in 30 days (PostHog's geoip subdivision code)."""
    import daily_digest as dd
    import posthog
    key = os.environ.get("POSTHOG_READ_KEY") or posthog.read_key()
    project, _why = dd._ph_project(key)
    ours, _cfg = dd._ph_ours()
    start = (datetime.date.fromisoformat(day) - datetime.timedelta(days=29)).isoformat()
    rows = dd._posthog("""
        SELECT s, count() n FROM (
            SELECT distinct_id, min(timestamp) f,
                   argMin(properties.$geoip_country_code, timestamp) c,
                   argMin(properties.$geoip_subdivision_1_code, timestamp) s
            FROM events %s GROUP BY distinct_id)
        WHERE c = 'US' AND s IS NOT NULL AND toDate(f) >= toDate('%s') AND toDate(f) <= toDate('%s')
        GROUP BY s LIMIT 100""" % (("WHERE " + ours) if ours else "", start, day), key, project)
    return {str(s): int(n) for s, n in rows}


def press_rows():
    """Send-log rows that were press (batch name carries 'press')."""
    try:
        sent = json.load(open(os.path.join(ROOT, "data", "outreach-sent.json"), encoding="utf-8"))["sent"]
    except (OSError, ValueError, KeyError):
        return []
    return [r for r in sent if isinstance(r, dict) and "press" in (r.get("batch") or "")]


def batch_index():
    """address -> (market id, batch name, mail row) from every press batch file."""
    idx = {}
    for path in glob.glob(os.path.join(BATCHES, "*press*.json")):
        try:
            doc = json.load(open(path, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        name = doc.get("batch") or os.path.basename(path)[:-5]
        market = doc.get("market") or market_of_batch(name)
        for m in doc.get("mails") or []:
            to = (m.get("to") or "").lower()
            if to:
                idx[to] = (m.get("market") or market, name, m)
    return idx


def market_of_batch(name):
    """Best guess of a batch's market from its name (older batches carry no `market`)."""
    m = re.match(r"press-us-([a-z]{2})-\d", name)
    if m:
        return "US-" + m.group(1).upper()
    for key, mid in (("canada", "CA"), ("-it-", "IT"), ("-de-", "DE"), ("-se-", "SE"), ("-no-", "NO"),
                     ("-ch-", "CH"), ("-lu-", "LU"), ("-fr-", "FR"), ("-es-", "ES"), ("-nl-", "NL"),
                     ("-pt-", "PT"), ("-au-", "AU"), ("-ie-", "IE"), ("-be-", "BE"), ("-at-", "AT"),
                     ("-dk-", "DK"), ("-jp-", "JP"), ("-uk-", "GB"), ("-gb-", "GB")):
        if key in name + "-":
            return mid
    return None


TLD = {"nl": "NL", "uk": "GB", "de": "DE", "fr": "FR", "es": "ES", "pt": "PT", "it": "IT", "be": "BE",
       "ie": "IE", "au": "AU", "ca": "CA", "ch": "CH", "at": "AT", "dk": "DK", "se": "SE", "no": "NO",
       "lu": "LU", "jp": "JP", "nz": "NZ", "pl": "PL", "fi": "FI", "cz": "CZ", "gr": "GR", "si": "SI"}


def tags():
    """address -> {market, person}: lists made before batches carried a market (2026-12-24: 140 of
    568 press mails, the Washington Post and CNN among them, counted for no market at all)."""
    try:
        return json.load(open(TAGS, encoding="utf-8"))["tags"]
    except (OSError, ValueError, KeyError):
        return {}


def market_of_row(r, idx, names):
    """A press send-log row's market: its tag, else its batch file's, else the row's country, else the
    address's domain."""
    global _TAGS
    if _TAGS is None:
        _TAGS = tags()
    to = (r.get("to") or "").lower()
    if (_TAGS.get(to) or {}).get("market"):
        return _TAGS[to]["market"]
    if to in idx and idx[to][0]:
        return idx[to][0]
    if r.get("country") in names:
        return names[r["country"]]
    return TLD.get(to.rsplit(".", 1)[-1]) if "@" in to else None


def replies():
    """Addresses that answered with a human reply."""
    try:
        reps = json.load(open(os.path.join(ROOT, "data", "outreach-replies.json"), encoding="utf-8"))["replies"]
    except (OSError, ValueError, KeyError):
        return set()
    # "inbox" is a reply nobody has read yet, often a desk's acknowledgement
    # (2026-12-15 audit: 6 of "7 answered" were unread); counted apart.
    return {(r.get("to_address") or "").lower() for r in reps
            if r.get("to_address") and r.get("kind") not in ("auto", "inbox")}


def unread_replies():
    """Press addresses whose reply sits unread in the mailbox (kind "inbox")."""
    try:
        reps = json.load(open(os.path.join(ROOT, "data", "outreach-replies.json"), encoding="utf-8"))["replies"]
    except (OSError, ValueError, KeyError):
        return set()
    idx = batch_index()
    return {(r.get("to_address") or "").lower() for r in reps
            if r.get("kind") == "inbox" and (r.get("to_address") or "").lower() in idx}


def refresh(doc):
    pages = tree_pages()
    phones, web = phones_and_web(doc["markets"])
    idx = batch_index()
    answered = replies()
    sent = press_rows()
    names = {mk["name"]: mk["id"] for mk in doc["markets"] if mk["kind"] == "country"}
    for mk in doc["markets"]:
        mid = mk["id"]
        mk["tree_pages"] = pages.get(TREE_COUNTRY.get(mk["name"], mk["name"]) if "-" not in mid else mid, 0) if mid != "US" else 0
        mk["phones_30d"] = phones.get(mid, 0)
        mk["web_30d"] = web.get(mid, 0)
        mine = [r for r in sent if market_of_row(r, idx, names) == mid]
        # press mailed before this file existed counts as sourced, on its newest date
        for r in mine:
            d = (r.get("date") or r.get("sent_at") or "")[:10]
            if d > (mk.get("last_sourced") or ""):
                mk["last_sourced"] = d
        mk["press_mails"] = len(mine)
        mk["press_replies"] = sum(1 for r in mine if (r.get("to") or "").lower() in answered)
        # the newest press batch file for this market counts as sourced
        for to, (m, name, _row) in idx.items():
            if m == mid:
                d = re.search(r"(\d{4}-\d{2}-\d{2})", name)
                if d and d.group(1) > (mk.get("last_sourced") or ""):
                    mk["last_sourced"] = d.group(1)
    doc["refreshed"] = today()
    return doc


# ---------------------------------------------------------------- choosing

def ranked(doc, day=None):
    """Markets in the order the night task should source them, with the reason each waits."""
    day = day or today()
    sprint = day < SPRINT_UNTIL
    trees_min = SPRINT_TREES_MIN if sprint else TREES_MIN
    ready, waiting = [], []
    for mk in doc["markets"]:
        if mk["id"] in OUT_OF_FOCUS or mk.get("skip"):
            waiting.append((mk, mk.get("skip") or "out of focus"))
            continue
        if mk.get("tree_pages", 0) < trees_min:
            waiting.append((mk, "trees first (%d tree pages, needs %d)" % (mk.get("tree_pages", 0), trees_min)))
            continue
        last = mk.get("last_sourced")
        if last and (datetime.date.fromisoformat(day) - datetime.date.fromisoformat(last)).days < RESOURCE_DAYS:
            waiting.append((mk, "sourced %s" % last))
            continue
        ready.append(mk)
    # never sourced first; then where people already are (phones plus web), then size
    ready.sort(key=lambda m: (bool(m.get("last_sourced")), -(m.get("phones_30d", 0) + m.get("web_30d", 0)),
                              -m.get("population_m", 0)))
    # "geen limiet ... hoe meer relevante email adressen hoe beter": when every market with trees was
    # sourced inside RESOURCE_DAYS, go deeper where the most people are, at most once per DEEPER_DAYS,
    # for names and desks not mailed before (the send log refuses repeats anyway).
    deeper = []
    for mk, why in waiting:
        last = mk.get("last_sourced")
        if not why.startswith("sourced") or not last:
            continue
        dry = ((mk.get("history") or [{}])[-1].get("note") or "").lower().startswith("dry")
        wait = SPRINT_DEEPER_DAYS if sprint and not dry else DEEPER_DAYS
        if (datetime.date.fromisoformat(day) - datetime.date.fromisoformat(last)).days >= wait:
            deeper.append(dict(mk, deeper=True))
    deeper.sort(key=lambda m: -(m.get("phones_30d", 0) + m.get("web_30d", 0)))
    return ready + deeper, waiting


def done(doc, mid, batch, note=None):
    for mk in doc["markets"]:
        if mk["id"] == mid:
            mk["last_sourced"] = today()
            mk.setdefault("history", []).append({"date": today(), "batch": batch, **({"note": note} if note else {})})
            return doc
    raise SystemExit("no market %s" % mid)


# ---------------------------------------------------------------- LinkedIn and score

def linkedin_log():
    try:
        return json.load(open(LINKEDIN_LOG, encoding="utf-8"))
    except (OSError, ValueError):
        return {"note": "Hidde's LinkedIn messages to journalists, as he reports them in a session "
                        "(press_markets.py --linkedin). Private: synced by private_store.py.", "people": {}}


def linkedin_people():
    """The people found for LinkedIn only (data/outreach-linkedin-press.json, private)."""
    try:
        return json.load(open(os.path.join(ROOT, "data", "outreach-linkedin-press.json"), encoding="utf-8"))["people"]
    except (OSError, ValueError, KeyError):
        return []


def linkedin_first():
    """Whom to write first, chosen by reading: [{"when", "people": [{"name", "why"}]}], best on top."""
    try:
        return json.load(open(os.path.join(ROOT, "data", "outreach-linkedin-press.json"), encoding="utf-8")).get("first") or []
    except (OSError, ValueError):
        return []


def linkedin_gone():
    """Names a check found to have left or to write about something else."""
    return {p["name"] for p in linkedin_people() if p.get("check") in ("left", "wrong_beat")}


# Hidde, 2026-12-24: "ik heb niet zoveel zin in radio ... doe maar niet radio". US public radio by call sign.
RADIO = re.compile(
    r"\bradio(?!-canada)\b|\brádio\b|rozhlas|newsradio|\bNPR\b|\bNHPR\b|\bTSF\b|antena 1|france inter|\bRTN\b|"
    r"public media|public broadcasting|connecticut public|vermont public|"
    r"\b(?:WBEZ|WGLT|KUER|KBSX|WWNO|WPR|KUNC|WVXU|WGCU|WUWM|KCBX|KVPR|KALW|KDRT|KLCC|WAMC|WBUR|KPBX|KPTZ|KUOW|KNKX|"
    r"WTOP|WUSF|WJCT|WUWF|WQCS|KUNR|KNPR|WSHU|WHRO|WABE|WLRN|WESA|WHYY|WAMU|KAMU|KQED)\b", re.I)


def is_radio(outlet):
    """A radio station or programme. A magazine or paper that only mentions one is not."""
    return bool(RADIO.search(outlet or "")) and not re.search(r"magazine|gothamist|writer and radio|podcasts?\)", outlet or "", re.I)


GUARDIAN = ("The Guardian wrote about it: https://www.theguardian.com/environment/2026/nov/15/"
            "ancient-tree-worth-a-detour-digital-app- Would it be interesting to talk? Hidde")


def short_note(name, note=None):
    """The note if LinkedIn takes it (300 characters), else his second opener."""
    if note and len(note) <= 300:
        return note
    return ("Hi %s, I'm making Ancient Trees, a map of old trees worth a detour, which felt like your territory. %s"
            % (name.split()[0], GUARDIAN))


NATURE = re.compile(r"\b(trees?|oaks?|forests?|woods|woodlands?|pines?|chestnuts?|sequoias?|redwoods?|elms?|mangroves?|"
                    r"wild\w*|nature|natural|national parks?|species|birds?|hik\w+|trails?|walk\w*|gardens?|"
                    r"landscapes?|mountains?|meadows?|swamps?|mushrooms?|botan\w+)\b", re.I)


def own_note(p):
    """His first opener, when there is a real article to name and it is about nature: "I found you
    through the article about Colorado water law" would not be believed from a tree map."""
    if not (p.get("about") and p.get("article")) or not NATURE.search(p["about"]):
        return None
    return ("Hi %s, I found you through the article about %s. I'm building Ancient Trees, a map of old trees "
            "worth a detour. %s" % (p["name"].split()[0], p["about"].rstrip("."), GUARDIAN))


def linkedin_add(path):
    """A search round's file into the LinkedIn list: {"new": [...], "found": [...]} (BRIEF_PRESS.md, step 4)."""
    where = os.path.join(ROOT, "data", "outreach-linkedin-press.json")
    doc, got = json.load(open(where, encoding="utf-8")), json.load(open(path, encoding="utf-8"))
    have = {p["name"] for p in doc["people"]}
    urls = {p["linkedin_url"].rstrip("/") for p in doc["people"] if p.get("linkedin_url")}
    added = found = checked = gone = 0
    for c in got.get("checked") or []:
        p = next((x for x in doc["people"] if x["name"] == c["name"]), None)
        if not p and c["status"] in ("left", "wrong_beat"):
            p = {"name": c["name"], "outlet": c.get("outlet")}      # only in a mail batch: remembered, never shown
            doc["people"].append(p)
        if not p:
            continue
        p.update(checked=today(), check=c["status"], check_evidence=c.get("evidence"))
        checked += 1
        if c["status"] in ("left", "wrong_beat"):
            gone += 1       # kept in the file, off his list (linkedin_people)
            continue
        p["doubt"] = c["status"] != "ok"
        if c["status"] == "ok":
            p.update({k: c[k] for k in ("outlet", "role") if c.get(k)})
            if c.get("about") and c.get("article") and not p.get("article"):
                p.update(about=c["about"], article=c["article"], article_date=c.get("article_date"))
                p["note"] = short_note(p["name"], own_note(p))
    for p in got.get("new") or []:
        url = (p.get("linkedin_url") or "").split("?")[0]
        if "linkedin.com/in/" not in url or p["name"] in have or url.rstrip("/") in urls or is_radio(p["outlet"]):
            continue
        own = own_note(p)
        doc["people"].append({k: p.get(k) for k in ("country", "name", "outlet", "role", "about", "article",
                                                    "article_date", "doubt", "evidence")})
        doc["people"][-1].update(linkedin_url=url, note=short_note(p["name"], own), has_mail=False, new=True, added=today())
        have.add(p["name"])
        urls.add(url.rstrip("/"))
        added += 1
    for p in got.get("found") or []:
        row = next((x for x in doc["people"] if x["name"] == p["name"]), None)
        if row and not row.get("linkedin_url"):
            row.update(linkedin_url=p["linkedin_url"], doubt=bool(p.get("doubt")))
            found += 1
        elif not row:
            doc["people"].append({"country": p["country"], "name": p["name"], "outlet": p.get("outlet") or "",
                                  "linkedin_url": p["linkedin_url"], "doubt": bool(p.get("doubt")), "note": None,
                                  "has_mail": True, "new": False, "added": today()})
            found += 1
    json.dump(doc, open(where, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return "%d added, %d profiles found for known people, %d checked of whom %d off the list" % (
        added, found, checked, gone)


def linkedin_set(name, state):
    log = linkedin_log()
    p = log["people"].setdefault(name, {})
    p[state] = today()
    if not p.get("market"):
        for _to, (mid, _b, m) in batch_index().items():
            if m.get("name") == name:
                p.update(market=mid, outlet=m.get("outlet"))
                break
        else:
            for x in linkedin_people():
                if x.get("name") == name:
                    p.update(market=x.get("country"), outlet=x.get("outlet"))
                    break
    os.makedirs(os.path.dirname(LINKEDIN_LOG), exist_ok=True)
    json.dump(log, open(LINKEDIN_LOG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return p


def sent_dates():
    out = {}
    for r in press_rows():
        to = (r.get("to") or "").lower()
        d = (r.get("date") or r.get("sent_at") or "")[:10]
        if to and d and (to not in out or d < out[to]):
            out[to] = d
    return out


def linkedin_search(name):
    """LinkedIn's people search for a name: one tap for Hidde where web search found no profile
    (2026-12-12: web search found 1 profile in 89 named journalists)."""
    import urllib.parse
    name = re.sub(r"\s*\(.*?\)", "", name).strip()
    return "https://www.linkedin.com/search/results/people/?keywords=" + urllib.parse.quote(name)


def known(mid):
    """Addresses of a market already mailed or standing in any batch, so a deeper round never repeats one."""
    doc = load()
    names = {mk["name"]: mk["id"] for mk in doc["markets"] if mk["kind"] == "country"}
    idx = batch_index()
    out = {to: (m.get("name") or "", m.get("outlet") or "", "list") for to, (k, _b, m) in idx.items() if k == mid}
    for r in press_rows():
        if market_of_row(r, idx, names) == mid:
            to = (r.get("to") or "").lower()
            out[to] = (out.get(to, ("", ""))[0], r.get("outlet") or "", "mailed")
    return out


def linkedin_missing():
    """Named people without a profile link whose author page or own site was not read for one yet."""
    log = linkedin_log()["people"]
    return sorted((mid or "", m["name"], m.get("outlet") or "", m.get("address_source") or "", batch)
                  for _to, (mid, batch, m) in batch_index().items()
                  if m.get("name") and not m.get("linkedin_url") and not m.get("linkedin_pages_read")
                  and m["name"] not in log)


def linkedin_due(day=None):
    """Named people mailed LINKEDIN_AFTER+ days ago, no answer, no LinkedIn message yet."""
    day = datetime.date.fromisoformat(day or today())
    dates, answered, log = sent_dates(), replies(), linkedin_log()["people"]
    due = []
    for to, (mid, batch, m) in batch_index().items():
        name = m.get("name")
        if not name or to in answered or name in log:
            continue
        d = dates.get(to)
        if not d or (day - datetime.date.fromisoformat(d)).days < LINKEDIN_AFTER:
            continue
        due.append({"name": name, "market": mid, "outlet": m.get("outlet"), "mailed": d,
                    "linkedin_url": m.get("linkedin_url"), "note": m.get("linkedin_note")})
    return sorted(due, key=lambda x: x["mailed"])


def score():
    """Per market and per route: mails, human replies; LinkedIn sent and answered."""
    idx, answered = batch_index(), replies()
    table, tag = {}, tags()
    markets = {mk["name"]: mk["id"] for mk in load()["markets"] if mk["kind"] == "country"}
    for r in press_rows():
        to = (r.get("to") or "").lower()
        m = idx.get(to, (None, None, {}))[2]
        mid = market_of_row(r, idx, markets)
        route = "named mail" if m.get("name") or (tag.get(to) or {}).get("person") else "desk"
        row = table.setdefault(mid or "?", {"desk": [0, 0], "named mail": [0, 0], "linkedin": [0, 0]})
        row[route][0] += 1
        row[route][1] += to in answered
    names = {m.get("name"): mid for _to, (mid, _b, m) in idx.items() if m.get("name")}
    for name, p in linkedin_log()["people"].items():
        row = table.setdefault(p.get("market") or names.get(name) or "?", {"desk": [0, 0], "named mail": [0, 0], "linkedin": [0, 0]})
        if p.get("sent"):
            row["linkedin"][0] += 1
        if p.get("replied") or p.get("accepted"):
            row["linkedin"][1] += 1
    return table


# ---------------------------------------------------------------- the digest page

def ready_batches():
    """Press batch files waiting for Hidde's yes (status on_hold), newest first."""
    got = []
    for path in glob.glob(os.path.join(BATCHES, "*press*.json")):
        try:
            doc = json.load(open(path, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if doc.get("status") == "on_hold" and doc.get("mails"):
            got.append((os.path.relpath(path, ROOT), doc))
    return sorted(got, key=lambda x: x[0], reverse=True)


def rebuild_map():
    """The press map (press_map.py) follows every record made here. Never raises."""
    try:
        import press_map
        press_map.write(offline=True)
    except Exception as e:  # noqa: BLE001
        print("press map not rebuilt (%s)" % str(e)[:80])


def digest_parts():
    """(label, value, html) rows for show_digest.py's Press block."""
    import html as h
    rows = []
    ready = ready_batches()
    # Over Christmas the lists wait and nothing is asked of him (Hidde,
    # 2026-12-17); outreach_send.py refuses them until the same day.
    from outreach_send import PRESS_QUIET_UNTIL
    quiet = today() < PRESS_QUIET_UNTIL
    label = ("Press lists waiting until %s" % PRESS_QUIET_UNTIL if quiet
             else "Press lists ready for your yes")
    ask = "Nothing to do: no new press mail before that day." if quiet else 'Say "ja" in a session to send.'
    rows.append(("Press map", "per country", '<p><a href="http://127.0.0.1:8766/press.html" target="_blank">'
                 "Open the press map</a>: who was mailed, what is ready and what each country still needs.</p>", False))
    # One table, the mail once (Hidde, 2026-12-15: "critically look at the dd":
    # sixteen samples of one text were ~190 lines). Every list sends the same
    # mail; only the greeting and the P.S. tree differ, so the table names the
    # P.S. and the sample opens below it.
    pre = ('<pre style="white-space:pre-wrap;font:inherit;background:#f4f1ea;padding:10px 12px;'
           'border-radius:8px">%s</pre>')
    inner = ""
    if ready:
        trs = []
        for path, doc in ready:
            m = next((x for x in doc["mails"] if x.get("name")), doc["mails"][0])
            ps = (m.get("body") or "").split("P.S.", 1)
            ps = re.sub(r"\s*https?://\S+\s*$", "", ps[1]).strip() if len(ps) > 1 else ""
            ps = re.sub(r"^One of the trees on the map is ", "", ps)
            trs.append("<tr><td>%s</td><td>%d</td><td>%d</td><td>%s</td></tr>" % (
                h.escape(re.sub(r"^press-|-\d{4}-\d{2}-\d{2}$", "", doc.get("batch") or os.path.basename(path))),
                len(doc["mails"]), sum(1 for x in doc["mails"] if x.get("name")), h.escape(ps[:110])))
        _p, first = ready[0]
        m = next((x for x in first["mails"] if x.get("name")), first["mails"][0])
        inner = ("<table><tr><th>list</th><th>mails</th><th>named</th><th>P.S. tree</th></tr>%s</table>"
                 '<details><summary style="cursor:pointer">The mail (the same for every list; name and P.S. differ), '
                 "to %s</summary>%s</details><p>%s</p>"
                 % ("".join(trs), h.escape(m.get("outlet") or m.get("to") or ""), pre % h.escape(m.get("body", "")),
                    ask))
    rows.append((label, "%d lists, %d mails" % (
        len(ready), sum(len(d["mails"]) for _p, d in ready)) if ready else 0, inner or None, bool(ready) and not quiet))

    yday = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
    sent = [r for r in press_rows() if (r.get("date") or r.get("sent_at") or "")[:10] >= yday]
    # Per list, not per address (67 lines on 12-14); the outlets open per list.
    by = {}
    for r in sent:
        by.setdefault(re.sub(r"^press-|-\d{4}-\d{2}-\d{2}$", "", str(r.get("batch") or "?")), []).append(r)
    rows.append(("Press mails sent since yesterday", len(sent), "".join(
        '<details><summary style="cursor:pointer">%s: %d</summary><ul>%s</ul></details>' % (
            h.escape(b), len(rs), "".join("<li>%s</li>" % h.escape(r.get("outlet") or r.get("to") or "")
                                          for r in rs))
        for b, rs in sorted(by.items(), key=lambda kv: -len(kv[1]))) or None, False))

    due = linkedin_due()
    rows.append(("LinkedIn to send (mailed 7+ days, no answer)", len(due), "".join(
        '<div style="border-top:1px solid #eee;padding:8px 0"><b>%s</b>, %s (%s, mailed %s)<br>%s'
        '<pre style="white-space:pre-wrap;font:inherit;background:#f4f1ea;padding:8px 10px;border-radius:8px">%s</pre>'
        '</div>' % (h.escape(d["name"]), h.escape(d.get("outlet") or ""), h.escape(d["market"] or "?"),
                    d["mailed"], ('<a href="%s" target="_blank">profile</a>' % h.escape(d["linkedin_url"]))
                    if d.get("linkedin_url") else
                    ('<a href="%s" target="_blank">find on LinkedIn</a>' % h.escape(linkedin_search(d["name"]))),
                    h.escape(d.get("note") or "(no note on file)")) for d in due) or None, bool(due)))

    sc = score()
    total = sum(v[1] for r in sc.values() for v in r.values())
    mailed = sum(v[0] for r in sc.values() for k, v in r.items() if k != "linkedin")
    talks = interviews()
    # Only markets that answered on the face; the full table folds away.
    unread = len(unread_replies() - replies())
    lines = ["<p>%d mailed, %d answered, %d reply%s not read yet, %d interview%s%s.</p>" % (
        mailed, total, unread, "" if unread == 1 else "s (often an automatic receipt)",
        len(talks), "" if len(talks) == 1 else "s",
        (": " + ", ".join(h.escape(t) for t in talks)) if talks else "")]
    full = ["<table><tr><th>market</th><th>desk</th><th>named</th><th>LinkedIn</th></tr>"]
    for mid, r in sorted(sc.items(), key=lambda kv: -sum(v[0] for v in kv[1].values())):
        full.append("<tr><td>%s</td>%s</tr>" % (h.escape(str(mid) if mid != "?" else "older lists"), "".join(
            "<td>%d sent, %d answered</td>" % tuple(r[k]) for k in ("desk", "named mail", "linkedin"))))
    full.append("</table>")
    lines.append('<details><summary style="cursor:pointer">Per market</summary>%s</details>' % "".join(full))
    rows.append(("Press score", "%d answered, %d interview%s" % (total, len(talks), "" if len(talks) == 1 else "s"),
                 "".join(lines), False))
    return rows


def interviews():
    """Outlets that gave Hidde an interview, from data/outreach-replies.json
    (a reply row whose `gave` starts with "Interview")."""
    try:
        reps = json.load(open(os.path.join(ROOT, "data", "outreach-replies.json"), encoding="utf-8"))["replies"]
    except (OSError, ValueError, KeyError):
        return []
    idx = batch_index()
    out = []
    for r in reps:
        if (r.get("gave") or "").startswith("Interview"):
            to = (r.get("to_address") or "").lower()
            m = idx.get(to, (None, None, {}))[2]
            out.append(m.get("outlet") or r.get("org") or to.split("@")[-1])
    return out


# ---------------------------------------------------------------- main

STATE_CODES = {}   # filled from the seed's US rows (name -> code) in main()


def main(argv):
    doc = load()
    for mk in doc["markets"]:
        if mk["id"].startswith("US-"):
            STATE_CODES[mk["name"]] = mk["id"][3:]
    if "--refresh" in argv:
        save(refresh(doc))
        print("refreshed", len(doc["markets"]), "markets")
        argv = argv + ["--next", "5"]
    if "--next" in argv:
        i = argv.index("--next")
        n = int(argv[i + 1]) if len(argv) > i + 1 and argv[i + 1].isdigit() else 1
        ready, waiting = ranked(doc)
        for mk in ready[:n]:
            print("%-6s %-16s phones %4d  web %4d  tree pages %4d  %s" % (
                mk["id"], mk["name"], mk.get("phones_30d", 0), mk.get("web_30d", 0), mk.get("tree_pages", 0),
                "sourced " + mk["last_sourced"] if mk.get("last_sourced") else "never sourced"))
        if not ready:
            print("no market ready; waiting:", "; ".join("%s (%s)" % (m["id"], why) for m, why in waiting[:8]))
        return 0
    if "--waiting" in argv:
        for mk, why in ranked(doc)[1]:
            print("%-6s %-16s %s" % (mk["id"], mk["name"], why))
        return 0
    if "--done" in argv:
        i = argv.index("--done")
        note = argv[argv.index("--note") + 1] if "--note" in argv else None
        save(done(doc, argv[i + 1], argv[i + 2], note))
        print("recorded", argv[i + 1], argv[i + 2])
        rebuild_map()
        return 0
    if "--linkedin" in argv:
        i = argv.index("--linkedin")
        state = argv[i + 2]
        if state not in ("sent", "accepted", "replied", "declined"):
            raise SystemExit("state is sent|accepted|replied|declined")
        print(argv[i + 1], linkedin_set(argv[i + 1], state))
        rebuild_map()
        return 0
    if "--known" in argv:
        for to, (name, outlet, state) in sorted(known(argv[argv.index("--known") + 1]).items()):
            print("%-7s %s | %s | %s" % (state, to, name or "-", outlet))
        return 0
    if "--linkedin-add" in argv:
        print(linkedin_add(argv[argv.index("--linkedin-add") + 1]))
        rebuild_map()
        return
    if "--linkedin-missing" in argv:
        rows = linkedin_missing()
        for mid, name, outlet, source, batch in rows:
            print("%-6s %s | %s | %s | %s" % (mid, name, outlet, source, batch))
        print(len(rows), "to read")
        return 0
    if "--linkedin-due" in argv:
        for d in linkedin_due():
            print("%s, %s (%s), mailed %s, %s" % (d["name"], d.get("outlet"), d["market"], d["mailed"],
                                                  d.get("linkedin_url") or linkedin_search(d["name"])))
        return 0
    if "--score" in argv:
        for mid, r in sorted(score().items(), key=lambda kv: str(kv[0])):
            print("%-6s " % mid + "  ".join("%s %d/%d" % (k, *r[k]) for k in ("desk", "named mail", "linkedin")))
        return 0
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
