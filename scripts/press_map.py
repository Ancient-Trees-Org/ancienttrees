#!/usr/bin/env python3
"""The press map: per country, how good our press round was and what is next.

Hidde, 2026-12-24: "ik mis een visueel overzicht van de wereld, hoeveel mensen
we al benaderd hebben". Green is chance: "de landen waar gewoon nog heel veel
kansen liggen en we gewoon nog niet genoeg hebben gemaild". A country mailed
enough for its size is done (Japan that day), one with too few trees or no
market for us is archived and comes back by itself once it has the trees. His round has four steps, in this order: the big papers, journalists
who write for them, the same people on LinkedIn (his own handwork, told in a
session), regional papers. Beside them the makers: newsletter writers and people
with a large following of their own, whom he writes to one by one. The United States is a market per state plus the
national titles.

Reads what the press machine already keeps (press_markets.py: send log, batch
files on hold, LinkedIn log) and data/press-big-titles.json (the big titles per
market). Writes out/preview/press.html, http://127.0.0.1:8766/press.html: names
of journalists, so local only, never committed or published. show_digest.py
rebuilds it with every digest.

    python3 scripts/press_map.py            build the page
    python3 scripts/press_map.py --list     the same as text, most urgent first
    python3 scripts/press_map.py --offline  build without PostHog (the last phone counts)
    python3 scripts/press_map.py --linkedin [ID]   people to approach on LinkedIn now, with the note
"""
import datetime
import glob
import json
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import press_markets as pm  # noqa: E402

TITLES = os.path.join(ROOT, "data", "press-big-titles.json")
GROUPS = ("top", "natuur", "lokaal", "laatst", "eerder")
GOOD = GROUPS[:3]
OUT = os.path.join(ROOT, "out", "preview", "press.html")
PHONES = os.path.join(ROOT, "out", "press-map-phones.json")

# Claude's first numbers (2026-12-24), for Hidde to correct.
GREY_UNDER = 25          # interest below this: not a market to spend a round on
PEOPLE_GOAL = (8, 4)     # named journalists, for a market over and under 8 million people
REGIONAL_GOAL = (4, 2)
READY_MIN = 5            # fewer mails on hold than this is not a list to send
# A country in Plus's low price tier (DECISIONS 2026-12-08) or like it: people count for a tenth.
LOW = {"TR", "IN", "ID", "PH", "MX", "BR", "ZA", "TH", "MY", "AR", "CN", "CO", "CL", "PE", "VN", "UA"}
ENOUGH = 0.85            # of the mail goal: this round is done
TREES_SHARE = 0.6        # of the tree goal: fewer and the country waits in the archive
OUT_OF_FOCUS = pm.OUT_OF_FOCUS | {"ZA"}   # South Africa: Africa is out of focus


def trees():
    """market id or country name -> [trees, with a photograph], app-only trees included (press brings app users)."""
    import findable
    states = json.load(open(os.path.join(ROOT, "data", "us-states.json"), encoding="utf-8"))["places"]
    out = {}
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        try:
            doc = json.load(open(path, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(doc, dict):
            continue
        rows = doc.get("trees") or []
        keys = [doc.get("country") or ""]
        if keys[0] == "United States":
            st = states.get(os.path.basename(path)[:-5]) or ""
            keys.append("US-" + (st if len(st) == 2 else pm.STATE_CODES.get(st, "?")))
        for k in keys:
            r = out.setdefault(k, [0, 0])
            r[0] += len(rows)
            r[1] += sum(1 for t in rows if findable.has_photo(t))
    return out


def phones(offline):
    """New phones per country and state in 30 days; the last good answer when PostHog does not answer."""
    if not offline:
        try:
            import press_watch as pw
            day = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
            got = {cc: sum(s.values()) for cc, s in (pw.app_series(day, days=30) or {}).items()}
            got.update({"US-" + s: n for s, n in pm.us_state_phones(day).items()})
            if got:
                os.makedirs(os.path.dirname(PHONES), exist_ok=True)
                json.dump({"day": day, "phones": got}, open(PHONES, "w"))
                return got, day
        except Exception as e:  # noqa: BLE001
            print("phones not read (%s), using the last counts" % str(e)[:80])
    try:
        d = json.load(open(PHONES))
        return d["phones"], d["day"]
    except (OSError, ValueError, KeyError):
        doc = pm.load()
        return {m["id"]: m.get("phones_30d", 0) for m in doc["markets"]}, doc.get("refreshed")


def interest(mid, people, n_phones):
    """0 to 100: six parts how many people can buy, four parts how many phones already came."""
    size = people * (0.1 if mid in LOW else 1)
    s = max(0.0, math.log(max(size, 0.5) / 0.5) / math.log(335 / 0.5))
    d = math.log(1 + n_phones) / math.log(1 + 1500)
    return round(100 * min(1.0, 0.6 * min(s, 1) + 0.4 * d))


def potential(people, income, culture):
    """Hidde, 2026-12-24: "puur op potentie ... op inwoners geld en mss of je denkt dat het in de cultuur past".
    0 to 100: people 40, income per person 35, culture 25 (1 to 5). What we did there is colour, never score."""
    size = min(1.0, max(0.0, math.log(max(people, 0.5) / 0.5) / math.log(335 / 0.5)))
    return [round(40 * size), round(35 * min(1.0, income / 60000)), 5 * culture]


def tree_goal(people):
    return int(min(100, max(20, 10 * math.sqrt(people))))


def mail_goal(people):
    """How many mails make a good round: 10 for the smallest country, 41 for the UK, 60 at most."""
    return int(min(60, max(10, 5 * math.sqrt(people))))


def is_title(row, patterns):
    """Is this row the big title itself. A pattern with a dot and no space is a web domain (whole, or a
    subdomain); any other is whole words in the outlet's name, or one part of the domain. A freelancer who
    writes for the title is a journalist, not the title."""
    outlet, domain = row["outlet"].lower(), row["to"].split("@")[-1]
    if "freelance" in outlet:
        return False
    for p in patterns:
        if "." in p and " " not in p and domain:
            if domain == p or domain.endswith("." + p):
                return True
        elif re.search(r"(?<!\w)%s(?!\w)" % re.escape(p), outlet) or p in domain.split("."):
            return True
    return False


def contacts():
    """market id -> list of {to, name, outlet, state, date, regional, url, note}; one row per address."""
    doc, idx, tag = pm.load(), pm.batch_index(), pm.tags()
    names = {m["name"]: m["id"] for m in doc["markets"] if m["kind"] == "country"}
    answered, unread = pm.replies(), pm.unread_replies()
    rows = {}
    for r in pm.press_rows():
        to = (r.get("to") or "").lower()
        m = idx.get(to, (None, None, {}))[2]
        date = (r.get("date") or "")[:10]
        if to in rows:
            rows[to]["date"] = max(rows[to]["date"], date)
            continue
        rows[to] = {"to": to, "market": pm.market_of_row(r, idx, names), "name": m.get("name"),
                    "outlet": m.get("outlet") or r.get("outlet") or to, "state": "gemaild", "date": date,
                    "tier": m.get("tier"), "url": m.get("linkedin_url"), "note": m.get("linkedin_note"),
                    "answer": "antwoord" if to in answered else "antwoord, nog niet gelezen" if to in unread else ""}
    for _path, d in pm.ready_batches():
        for m in d["mails"]:
            to = (m.get("to") or "").lower()
            if not to or to in rows:
                continue
            mid = m.get("market") or d.get("market")
            rows[to] = {"to": to, "market": names.get(mid, mid), "name": m.get("name"), "outlet": m.get("outlet") or to,
                        "state": "klaar", "date": "", "group": group(d, m), "tier": m.get("tier"), "url": m.get("linkedin_url"),
                        "note": m.get("linkedin_note"), "answer": ""}
    for to, r in rows.items():
        r["person"] = bool(r["name"] or (tag.get(to) or {}).get("person"))
        r["outlet"] = r["outlet"].split("; ")[0].split(" (press")[0].replace(" (national press", "")
    try:
        extra = json.load(open(pm.TAGS, encoding="utf-8")).get("extra") or []
    except (OSError, ValueError):
        extra = []
    for x in extra:
        rows["extra " + x["outlet"]] = {"to": "", "market": x["market"], "name": None, "outlet": x["outlet"],
                                        "state": "gemaild", "date": x["date"], "tier": None, "url": None,
                                        "note": None, "answer": "", "person": False}
    out = {}
    for r in rows.values():
        out.setdefault(r["market"], []).append(r)
    return out


def group(batch, mail):
    """Which part of the list a ready mail is in: the reading of 2026-12-25 (batch `order` 0 to 3), one by one
    with Hidde (`together`), or an older list that was not read person by person."""
    if batch.get("together"):
        return "top"
    return {0: "top", 1: "natuur", 2: "lokaal", 3: "laatst"}.get(batch.get("order"), "eerder")


def refused():
    """Addresses and domains that asked not to be written to again (the send log's do_not_contact)."""
    try:
        return {a.lower() for a in json.load(open(os.path.join(
            ROOT, "data", "outreach-sent.json"), encoding="utf-8"))["do_not_contact"]}
    except (OSError, ValueError, KeyError):
        return set()


def quality(titles, writers, goal):
    """How good the list is, by the big fish only (Hidde, 2026-12-24): the big titles where we have
    somebody, by mail or on LinkedIn, and the named writers at those titles. Local papers count for nothing."""
    share = sum(1 for t in titles if t["state"] != "ontbreekt") / len(titles) if titles else 0
    if share >= 0.7 and writers >= goal:
        return "sterk"
    return "redelijk" if share >= 0.5 and writers >= goal / 2 else "zwak"


def linkedin(by_market):
    """market id -> people for LinkedIn, each once. `when`: "nu" (no mail address, or mailed
    LINKEDIN_AFTER days ago without an answer), "mail" (their mail goes first), "gedaan"."""
    log = pm.linkedin_log()["people"]
    row_of = {}
    for mid, rows in by_market.items():
        for r in rows:
            if r["name"]:
                row_of.setdefault(r["name"], (mid, r))
    everyone, no = [(mid, r) for mid, rows in by_market.items() for r in rows], refused()

    def mail_row(name):
        """Their mail row: by name, or an older one that names them only in the outlet."""
        return row_of.get(name) or next(((mid, r) for mid, r in everyone if name in r["outlet"]), (None, {}))
    out, seen = {}, set(pm.linkedin_gone()) - {n for n, p in log.items() if p.get("sent")}
    today = datetime.date.fromisoformat(pm.today())

    def add(mid, name, x):
        if not name or name in seen or (pm.is_radio(x.get("outlet") or mail_row(name)[1].get("outlet"))
                                        and not (log.get(name) or {}).get("sent")):
            return
        seen.add(name)
        p, (rmid, r) = log.get(name) or {}, mail_row(name)
        to = r.get("to") or ""
        if to in no or "@" + to.split("@")[-1] in no:
            return      # they said no: not by another road either
        state = "antwoord" if p.get("replied") else "verbonden" if p.get("accepted") else \
            "afgewezen" if p.get("declined") else "gestuurd" if p.get("sent") else "open"
        mailed = r.get("date") if r.get("state") == "gemaild" else ""
        if state != "open" or r.get("answer"):
            when = "gedaan"
        elif r.get("state") == "klaar" or (
                mailed and (today - datetime.date.fromisoformat(mailed)).days < pm.LINKEDIN_AFTER):
            when = "mail"
        else:
            when = "nu"
        url = x.get("linkedin_url") or r.get("url")
        outlet = x.get("outlet") or r.get("outlet") or ""
        m = re.match(re.escape(name) + r"\s*\((.*)\)\s*$", outlet)
        # a state's own row wins over the national list
        mid = rmid if (rmid or "").startswith("US-") else mid
        out.setdefault(mid, []).append({
            "name": name, "outlet": m.group(1) if m else outlet, "about": x.get("role") or x.get("about") or "",
            "url": url or pm.linkedin_search(name), "profile": bool(url), "doubt": bool(x.get("doubt")),
            "state": state, "date": p.get("sent") or "", "mailed": mailed, "when": when,
            "note": pm.short_note(name, x.get("note") or r.get("note"))})
    for x in pm.linkedin_people():
        add(x.get("country"), x.get("name"), x)
    for name, (mid, _r) in row_of.items():
        add(mid, name, {})
    for name, p in log.items():
        add(p.get("market"), name, p)
    for people in out.values():
        people.sort(key=lambda p: (not p["profile"], p["doubt"], -len(p["about"]), p["name"]))
    return out


def build(offline=False):
    doc = pm.load()
    for m in doc["markets"]:
        if m["id"].startswith("US-"):
            pm.STATE_CODES[m["name"]] = m["id"][3:]
    big = json.load(open(TITLES, encoding="utf-8"))
    n_trees, by, (ph, ph_day) = trees(), contacts(), phones(offline)
    income = json.load(open(os.path.join(ROOT, "data", "press-income.json"), encoding="utf-8"))["income"]
    dry = json.load(open(os.path.join(ROOT, "data", "press-dry.json"), encoding="utf-8"))["dry"]
    culture = json.load(open(os.path.join(ROOT, "data", "press-culture.json"), encoding="utf-8"))["culture"]
    li = linkedin(by)
    try:
        published = json.load(open(pm.TAGS, encoding="utf-8")).get("published") or []
    except (OSError, ValueError):
        published = []
    markets = [dict(m) for m in doc["markets"]]
    markets.append({"id": "US", "name": "United States", "kind": "country", "population_m": 335})
    markets += [dict(o, kind="other") for o in big["other"]]
    out = []
    for m in markets:
        mid, people = m["id"], m.get("population_m") or 0
        t = n_trees.get(mid if mid.startswith("US-") else pm.TREE_COUNTRY.get(m["name"], m["name"]), [0, 0])
        rows, links = by.get(mid, []), li.get(mid, [])
        titles, writers = [], set()
        for x in big["titles"].get(mid, []):
            hit = [r for r in rows if is_title(r, x["match"])]
            for r in hit:
                r["big"] = True
            there = [p for p in links if is_title(
                {"outlet": p["outlet"], "to": ""}, x["match"] + [n.strip().lower() for n in x["name"].split("/")])]
            for p in there:
                p["big"] = True
            writers |= {p["name"] for p in there if not p["doubt"]} | {r["name"] or r["outlet"] for r in hit if r["person"]}
            titles.append({"name": x["name"], "state": "gemaild" if any(r["state"] == "gemaild" for r in hit)
                           else "klaar" if hit else "linkedin" if any(p["profile"] and not p["doubt"] for p in there) else "ontbreekt"})

        def count(rs):
            return [sum(1 for r in rs if r["state"] == "gemaild"), sum(1 for r in rs if r["state"] == "klaar")]
        persons = [r for r in rows if r["person"]]
        desks = [r for r in rows if not r["person"]]
        rest = [r for r in desks if not r.get("big")]
        for r in rows:
            r["layer"] = "journalist" if r["person"] else "groot" if r.get("big") else \
                "blad" if r["tier"] == "N" else "regionaal"
        large = people >= 8
        goal = {"people": PEOPLE_GOAL[0 if large else 1], "regional": REGIONAL_GOAL[0 if large else 1],
                "trees": tree_goal(people), "mails": mail_goal(people)}
        steps = {"big": count(titles), "bigTotal": len(titles), "people": count(persons), "regional": count(rest)}
        links.sort(key=lambda p: (not p["profile"], not p.get("big"), p["doubt"]))
        good = quality(titles, len(writers), 15 if interest(mid, people, ph.get(mid, 0)) >= 60 else goal["people"])
        missing = [t["name"] for t in titles if t["state"] == "ontbreekt"]
        steps["linkedin"] = [sum(1 for p in links if p["state"] != "open"),
                             sum(1 for p in links if p["when"] == "nu" and p["profile"]),
                             sum(1 for p in links if p["when"] == "mail" and p["profile"])]
        mailed, ready = count(rows)
        score = interest(mid, people, ph.get(mid, 0))
        share = min(1.0, mailed / goal["mails"])
        if mid in OUT_OF_FOCUS:
            status, why = "archief", "Buiten onze focus."
        elif m.get("skip"):
            status = "archief" if mid.startswith("US-") else "gedaan"
            why = "Jouw besluit: " + m["skip"].split(": ", 1)[-1] + "."
        elif score < GREY_UNDER and share < ENOUGH:
            status, why = "archief", "Kleine markt voor ons."
        elif t[0] < TREES_SHARE * goal["trees"]:
            status, why = "archief", "Wacht op bomen: %d nu, vanaf %d komt dit land terug." % (
                t[0], math.ceil(TREES_SHARE * goal["trees"]))
        elif share >= ENOUGH and sum(1 for r in rows if r.get("group") in GOOD) >= READY_MIN and good != "zwak":
            # full speed from January (Hidde, 2026-12-24): a new list reopens a market we had mailed enough
            status, why = "versturen", "%d gemaild, %d nieuwe mails klaar." % (mailed, ready)
        elif share >= ENOUGH:
            status, why = "gedaan", "%d gemaild, genoeg voor deze ronde. LinkedIn is de volgende stap." % mailed
        elif ready >= READY_MIN and good != "zwak":
            status, why = "versturen", "%d van ongeveer %d gemaild, %d mails klaar." % (mailed, goal["mails"], ready)
        else:
            status, why = "lijst", "%d van ongeveer %d gemaild, %d mails klaar." % (mailed, goal["mails"], ready)
        parts = potential(people, income.get(mid[:2], 15000), culture.get(mid, culture.get(mid[:2], 3)))
        now = round(score * (1 - share)) if status in ("versturen", "lijst") else 0
        out.append({"id": mid, "name": m["name"], "state": mid.startswith("US-"), "interest": score, "now": now,
                    "score": sum(parts), "parts": parts, "people": people, "waits": why.startswith("Wacht op bomen"),
                    "status": status, "why": why, "trees": t[0], "photos": t[1], "goal": goal, "phones": ph.get(mid, 0),
                    "mailed": mailed, "ready": ready, "steps": steps, "titles": titles,
                    "machine": m["kind"] != "other",
                    "published": [p for p in published if p["market"] == mid],
                    "groups": {g: sum(1 for r in rows if r.get("group") == g) for g in GROUPS},
                    "contacts": sorted(({k: r.get(k) for k in ("name", "outlet", "state", "date", "layer", "answer", "group")}
                                        for r in rows), key=lambda r: (r["state"], r["date"], r["outlet"])),
                    "linkedin": links, "quality": good, "writers": len(writers),
                    "search": "" if good == "sterk" else "uitgezocht" if mid in dry else "nog te vinden",
                    "advice": "Genoeg verzameld, nu benaderen." if good == "sterk" else dry[mid]["note"] if mid in dry else
                    ("Alleen nog zoeken bij " if good == "redelijk" and missing else "Nog een paar schrijvers bij " if good == "redelijk" else "Eerst schrijvers bij ") + (
                        ", ".join(missing[:4]) if missing else "de grote titels") + "."})
    rank = {"versturen": 0, "lijst": 0, "gedaan": 1, "archief": 2}
    out.sort(key=lambda r: (rank[r["status"]] == 2 and not r["waits"], -r["score"], -r["interest"]))
    made = creators()
    for m in out:
        m["makers"] = sum(1 for c in made if c["country"] == m["id"])
    lost = sum(len(v) for k, v in by.items() if k not in {r["id"] for r in out})
    return {"markets": out, "organisations": organisations(), "byhand": byhand(), "creators": made, "first": pm.linkedin_first(), "phonesDay": ph_day, "lost": lost,
            "built": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "quiet": quiet()}


def byhand():
    """Big names on sites that refuse our reading: Hidde opens those himself. One with `done` leaves the page."""
    try:
        with open(os.path.join(ROOT, "data", "outreach-press-byhand.json"), encoding="utf-8") as f:
            return [p for p in json.load(f)["people"] if not p.get("done")]
    except OSError:
        return []


def organisations():
    """The Natuurmonumenten of every country (data/outreach-organisations.json, private), with our own
    mails to them counted from the send log: last date, how many, and whether a person answered."""
    try:
        rows = json.load(open(os.path.join(ROOT, "data", "outreach-organisations.json"), encoding="utf-8"))["organisations"]
        sent = json.load(open(os.path.join(ROOT, "data", "outreach-sent.json"), encoding="utf-8"))["sent"]
    except (OSError, ValueError, KeyError):
        return []
    answered, out = pm.replies(), []

    def at(address, sites):
        domain = (address or "").lower().split("@")[-1]
        return any(domain == s or domain.endswith("." + s) for s in sites)
    for o in rows:
        if not o.get("show"):
            continue
        dates = sorted(r["date"][:10] for r in sent if at(r.get("to"), o["site"]))
        out.append({"country": o["country"], "name": o["name"].split(" (")[0], "members": o["members_n"],
                    "magazine": o["magazine"], "first": bool(o["first"]), "site": o["site"][0],
                    "door": o.get("door_name") or "", "page": o.get("door_page") or "",
                    "address": bool(o.get("address")), "mailed": dates[-1] if dates else "",
                    "times": len(dates), "answered": any(at(a, o["site"]) for a in answered) or any(
                        "(reply" in str(r.get("outlet")).lower() and at(r.get("to"), o["site"]) for r in sent)})
    out.sort(key=lambda o: (not o["first"], -(o["members"] or 0)))
    return out


def reach_number(text):
    """"909K+ free subscribers" is 909000, "79,000+" is 79000; 0 when the text holds no number."""
    m = re.search(r"(\d[\d.,]*)\s*([MK])?", text or "")
    if not m:
        return 0
    n = m.group(1).rstrip(".,")
    return round(float(n) * {"M": 1e6, "K": 1e3}[m.group(2)]) if m.group(2) else int(re.sub(r"[.,]", "", n))


def mailed_elsewhere(row):
    """The date in `already_mailed`, or "" (the searches also leave true, false and null there)."""
    m = re.match(r"\d{4}-\d\d-\d\d", str(row.get("already_mailed") or ""))
    return m.group(0) if m else ""


def creators():
    """Newsletter writers and people with a large following of their own (data/outreach-creators.json, private;
    BRIEF_PRESS.md 3c), best fit first, then reach. Whether we wrote to them comes from the send log and the
    lists on hold: `mailed` a date, `ready` in a press list. A mail that went to another address of theirs is a
    date in the row's `already_mailed`; the log cannot find that one (four of them, 2026-12-27)."""
    try:
        with open(os.path.join(ROOT, "data", "outreach-creators.json"), encoding="utf-8") as f:
            rows = json.load(f)["people"]
    except (OSError, ValueError, KeyError):
        return []
    try:
        with open(os.path.join(ROOT, "data", "outreach-sent.json"), encoding="utf-8") as f:
            sent = {(r.get("to") or "").lower(): r["date"][:10] for r in json.load(f)["sent"] if r.get("date")}
    except (OSError, ValueError, KeyError):
        sent = {}
    ids = {m["name"]: m["id"] for m in pm.load()["markets"] if m["kind"] == "country"}
    ids.update({"UK": "GB", "United States": "US"})
    held, no = {(m.get("to") or "").lower() for _p, d in pm.ready_batches() for m in d["mails"]}, refused()
    out = []
    for r in rows:
        contact = r.get("contact") or ""
        to = contact.lower() if re.fullmatch(r"[^@\s]+@[^@\s]+", contact) else ""
        known = r.get("published") or r.get("sent")     # one he already spoke to stays on the page
        if r.get("status") == "dropped" or not known and to and (to in no or "@" + to.split("@")[-1] in no):
            continue
        link = r.get("url") or r.get("reach_source") or ""
        ex = r.get("example") or {}
        if isinstance(ex, str):     # the night run writes "title (date), url"
            url = re.search(r"https?://\S+", ex)
            ex = {"title": ex.split(", http")[0], "url": url and url.group(0)}
        land = re.split(r"/| \(", r.get("country") or "")[0]
        out.append({"country": ids.get(land, land), "name": r["name"], "who": r.get("who") or "",
                    "kind": r.get("kind") or "", "reach": r.get("reach_n") or reach_number(r.get("reach")), "reachText": r.get("reach") or "", "why": r.get("why") or "",
                    "fit": r.get("fit") or 3, "url": link, "contact": contact, "doubt": r.get("doubt") or "",
                    "example": {"title": ex.get("title") or "", "url": ex.get("url") or ""},
                    "published": r.get("published") or "", "written": r.get("sent") or "",
                    "mailed": sent.get(to, "") if to and to in sent else mailed_elsewhere(r), "ready": bool(to) and to in held})
    out.sort(key=lambda c: (c["fit"], -c["reach"], c["name"]))
    return out


def quiet():
    from outreach_send import PRESS_QUIET_UNTIL
    return PRESS_QUIET_UNTIL if pm.today() < PRESS_QUIET_UNTIL else ""


def write(offline=False):
    data = build(offline)
    page = open(os.path.join(ROOT, "scripts", "press_map.html"), encoding="utf-8").read()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(page.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))
    return data


def main(argv):
    if "--linkedin" in argv:
        i = argv.index("--linkedin")
        want = argv[i + 1] if len(argv) > i + 1 else None
        for mid, people in sorted(linkedin(contacts()).items(), key=lambda kv: str(kv[0])):
            if want and mid != want:
                continue
            for p in people:
                if p["when"] == "nu" and p["profile"]:
                    print("%s | %s | %s | %s\n    %s" % (mid, p["name"], p["outlet"], p["url"], p["note"]))
        return 0
    if "--list" in argv:
        d = build("--offline" in argv)
        for m in d["markets"]:
            s = m["steps"]
            print("%-6s %-15s %-9s nu %3d int %3d bomen %3d/%-3d groot %d+%d/%d pers %d+%d li %d+%d+%d reg %d+%d | %d+%d" % (
                m["id"], m["name"][:15], m["status"], m["now"], m["interest"], m["trees"], m["goal"]["trees"], *s["big"],
                s["bigTotal"], *s["people"], *s["linkedin"], *s["regional"], m["mailed"], m["ready"]))
        print("not on a market:", d["lost"])
        return 0
    d = write("--offline" in argv)
    print("press map: http://127.0.0.1:8766/press.html (%d markets, %d mailed, %d ready)" % (
        len(d["markets"]), sum(m["mailed"] for m in d["markets"]), sum(m["ready"] for m in d["markets"])))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
