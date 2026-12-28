#!/usr/bin/env python3
"""Which tree somebody hears about, when, and in which words ("Tree suggestions").

Hidde, 2026-12-18. Rules, sources and the two hundred real people they were
tried on: drafts/push-notifications-proposal-2026-12.md. push_send.py calls
turn() for each account and title_and_body() for each phone. Pure: no network.

WHEN. Day 3, then weekly three times, then every two weeks twice, then monthly.
If they opened the app in the last two days, or got a message about their own
trees or people that week, the tree is not skipped: it and everything after it
move up a week ("dan zou ik niet overslaan maar de rest een week opschuiven").
Two monthly ones in a row without a visit: quiet until they open the app again.

WHICH, best first. A gift: the first one, up to 100 km. Then just added (two
weeks on the map), at its best now, popular, then (once a month) a tree without
a photograph, then 300 years or older, then a tree with a story, all within 25
and then 50 km; new near a saved tree elsewhere; a day out (50 to 150 km).
Never the same kind twice running when there is another.
WHERE WE HAVE LITTLE (Hidde: "wat als mensen meer in de leegte wonen"; 17 in 100
have fewer than five trees within 50 km): the story of the nearest really good
tree, however far, at most every two weeks, and once the question whether they
know one; with no tree at all within 25 km: "no tree near you on the map yet".
NO LOCATION GIVEN (Hidde, 2026-12-21; one in twenty says no): around a tree they
saved or added, said as that ("near a tree you saved"), else the best stories of
the country their phone's clock stands in, and what is at its best there now.
Never "near you": we do not know. Just added or photographed by a visitor is no
reason on its own when the tree may stand across the country.

ONLY trees with a line in data/push-trees.json (a just added one goes with its
species), a photograph, a confirmed pin and free access, not fragile, and never
within a kilometre of one already told. Distance in tens: we know the place to
about ten kilometres.

    python3 scripts/push_trees.py --check     every line, eight languages
    python3 scripts/push_trees.py --lines nl  read them all
Tests: scripts/test_push_trees.py
"""
import datetime
import functools
import glob
import hashlib
import json
import math
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ("en", "es", "it", "nl", "de", "pt", "fr", "ja", "ko")
DAY = datetime.timedelta(days=1)

FIRST = 3 * DAY
WEEK = 7 * DAY
GAPS = [7, 7, 7, 14, 14, 30]   # after the first, second, ... the last one for good
OPENED = 2 * DAY
NEW_FOR = 14 * DAY
SETTLE = datetime.timedelta(hours=2)  # the server's list knows a tree before the app does
HERE, NEAR, CLOSE, AROUND, GIFT, TRIP = 10, 25, 30, 50, 100, 150  # CLOSE: up to here the words say "near you"
NO_PHOTO_ASK = False                  # "X needs a photo": off (Hidde, 2026-12-21, five templates instead)
PEAK_EVERY = 42 * DAY                 # "Autumn colour" once a season, not twice (seed 20)
AROUND_MIN = 5                        # "37 remarkable trees around Bristol" only from five ("3" oversold, seed 21)
WEEK_MIN, WEEK_EVERY = 10, 56 * DAY   # the week's news: from ten new trees, three in their country, at most every eight weeks
POPULAR, TRIP_POPULAR = 20, 15        # people who opened it in a month
OLD_NEAR = 150                        # close by a younger tree is worth telling (Hidde, 2026-12-22)
APART = 1                             # km between two trees told one after the other
NO_PHOTO_EVERY, FAR_EVERY = 28 * DAY, 28 * DAY  # far: over 50 km from them, one a month (Hidde, 2026-12-22)
TITLE_MAX = {"ja": 19, "ko": 22}  # else 38: what an iPhone 17 Pro shows on one line, seen 2026-12-18
PHOTO = "https://caimvxiyrtifilimlkqw.supabase.co/storage/v1/object/public/photos/%s-500.jpg"

CLOSED = re.compile(r"paid|ticket|interior courtyard|by appointment|entry fee|admission|guided tour|not public|private|"
                    r"school.{0,40}(playground|grounds)|campus hours|advance booking|view only|not open to the", re.I)
# Shut for now, or nobody has confirmed that you may go in: right on its page, wrong as a tip (the Lahaina
# Banyan, in a park closed since the 2023 fire; judge, 2026-12-22).
SHUT = re.compile(r"closed to (?:the public|visitors)|closed (?:for now|until)|usually closed|(?:been|is|are) shut|still fenced|"
                  r"trail was closed|not confirmed|not been confirmed|was not confirmed|found no opening hours", re.I)
NO_AGE = re.compile(r"not recorded|undated|not documented|unknown", re.I)  # a number beside those words is our guess (4th judge)
# A tree that died may keep its page (the Major Oak), but nobody is sent to it as a tip (judge, 2026-12-22).
DEAD = re.compile(r"been dead since|that it had died|(?:^|[.] )\S+ died in ", re.I)
FRAGILE = re.compile(r"not to enter|not to go in|erosion|compaction|trampl|damage (the|its) roots|keep off|stay out|stay off", re.I)


def km(a, b):
    la, lb = math.radians(a[0]), math.radians(b[0])
    h = math.sin((lb - la) / 2) ** 2 + math.cos(la) * math.cos(lb) * math.sin(math.radians(b[1] - a[1]) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def _json(*path):
    try:
        with open(os.path.join(ROOT, *path), encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


stale = set()  # filled by trees()


def mark(story):
    """The story a line was written from. Changed since: the line is not told any more."""
    return hashlib.sha1(" ".join((story or "").split()).encode()).hexdigest()[:8]


@functools.lru_cache(maxsize=1)
def lines():
    return _json("data", "push-trees.json").get("trees") or {}


@functools.lru_cache(maxsize=1)
def trees():
    """{tree_id: what the choice and the words need} from the city files."""
    out, hosted, said = {}, _json("data", "photo-manifest.json").get("photos") or {}, lines()
    fragile = set(_json("data", "push-trees.json").get("never") or [])
    beside = set(_json("data", "push-trees.json").get("near") or [])
    unsure = set(_json("data", "push-trees.json").get("no_age") or [])  # the story itself doubts the number
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        with open(path, encoding="utf-8") as fh:
            city = json.load(fh)
        for t in city.get("trees") or []:
            loc, photo, access = t.get("location") or {}, t.get("photo") or {}, t.get("access") or ""
            if not isinstance(loc.get("latitude"), (int, float)) or not isinstance(loc.get("longitude"), (int, float)):
                continue
            story, line = t.get("story") or "", said.get(t["id"]) or {}
            if line and line.get("story") != mark(story):
                for lang in LANGS:  # the words go, the short name may stay
                    line[lang] = {k: v for k, v in (line.get(lang) or {}).items() if k in ("short", "pl")}
                stale.add(t["id"])
                line = {}
            shot = photo.get("status") == "approved"
            own = hosted.get(photo.get("url") or "") or {}
            genus = re.search(r"\((\w+)", t.get("species") or "")
            out[t["id"]] = {
                "id": t["id"], "name": t["name"], "at": (loc["latitude"], loc["longitude"]),
                "place": city.get("city") or "", "country": city.get("country") or "",
                "region": region_of(loc.get("address") or "", city.get("city") or "", city.get("country") or ""), "link": "/%s#tree=%s" % (os.path.basename(path)[:-5], t["id"]),
                "age": 0 if t["id"] in unsure or NO_AGE.search(t.get("age_estimate") or "") else t.get("age_min") or 0,
                "beside": t["id"] in beside, "unnamed": plain((city.get("city") or "").split(",")[0]) not in plain(" ".join([re.sub(r"(?i)\b(?:near|from|above|outside) [^,]*", "", loc.get("address") or ""), t["name"]])), "best": t.get("best_time") or {}, "species": t.get("species") or "",
                "genus": genus.group(1) if genus else "", "photo": shot, "visitor": photo.get("source") == "contributor",
                "image": PHOTO % own["base"] if shot and 500 in (own.get("widths") or []) else None,
                "line": bool(line), "hook": bool((line.get("en") or {}).get("hook")), "top": bool(line.get("top")), "dull": bool(line.get("dull")),
                "leaf": bool(line.get("autumn")), "titled": bool(headline(t["id"])) if line else False,
                "open": t.get("location_precision") == "confirmed" and "Our pin marks" not in story
                        and not CLOSED.search(access[:160]) and not CLOSED.search(access)
                        and t["id"] not in fragile and not SHUT.search(access) and not DEAD.search(story) and not FRAGILE.search(access + " " + story)}
    return out


@functools.lru_cache(maxsize=1)
def zones():
    return _json("data", "timezones.json").get("zones") or {}


def popular():
    return _json("data", "tree-popular.json").get("trees") or {}


# --- when -------------------------------------------------------------------

def gap(n):
    """How long after the nth."""
    return GAPS[min(max(n, 1), len(GAPS)) - 1] * DAY


def due(s, when):
    if s.get("nearby_next"):
        return when(s["nearby_next"])
    return when(s["nearby_at"]) + (gap(s["nearby_n"]) if s.get("nearby_n") else FIRST)


def later(at, now):
    """A week on, and on again when this ran late."""
    while at <= now:
        at += WEEK
    return at


def turn(s, now, seen, person, world, when, say=None):
    """(pick or None, what to write on the account or None).
    person: {place, saved, own, been, tz}; world: {trees, new, opens}. when reads a stamp."""
    at = due(s, when)
    if not s.get("nearby", True) or now < at:
        return None, None
    told = s.get("nearby_told") or []
    if s.get("nearby_n", 0) > len(GAPS) and len(told) >= 2 and str(seen)[:10] < str(told[-2][2])[:10]:
        return None, None
    mine = when(s["nearby_at"])
    personal = any(now - when(x) < WEEK and when(x) != mine for x in s.get("sent_at") or [])
    if now - when(seen) < OPENED or personal:
        return None, {"nearby_next": later(at, now).isoformat()}
    got, mute = None, set()
    for _ in range(40):  # say(got): can this be put into words? If not the next one, never an empty turn
        got = pick(person | {"mute": mute}, told, now, world)
        if not got or not say or say(got):
            break
        mute.add(got["id"] or got["kind"])
        got = None
    if not got:
        return None, {"nearby_next": later(at, now).isoformat()}
    n = (s.get("nearby_n") or 0) + 1
    return got, {"nearby_at": now.isoformat(), "nearby_next": (now + gap(n)).isoformat(), "nearby_n": n,
                 "nearby_told": (told + [[got["kind"], got["id"], now.date().isoformat()]])[-120:]}


# --- which ------------------------------------------------------------------

MONTHS = "january february march april may june july august september october november december".split()


def at_its_best(t, now):
    """Only blossom and autumn colour, only in the weeks its label names."""
    b = t["best"]
    if now.month not in (b.get("months") or []) or b.get("kind") not in ("flowers", "autumn colour", "autumn", "colour", "blossom"):
        return False
    label, month = (b.get("label") or "").split(",")[0].lower(), MONTHS[now.month - 1]
    if "late " + month in label and now.day < 18 or "early " + month in label and now.day > 12:
        return False
    named = re.findall("|".join(MONTHS), label)
    return not named or month in named and not (len(named) > 1 and named[-1] == month and now.day > 12)


def pick(person, told, now, world):
    """{kind, id, km, near} or None. Kinds: gift, new, peak, popular, no_photo,
    old, story, near_saved, trip, land, far, ask, first."""
    cat, opens = world["trees"], world["opens"]
    new = {i for i, at in world["new"].items() if now - NEW_FOR <= at <= now - SETTLE}
    kinds = [k for k, _, _ in told]
    last, ids = kinds[-1] if kinds else None, {i for _, i, _ in told if i}
    # Only the tree before this one: against every tree ever told, one tree in a village park silenced the
    # eight beside it and somebody in Baarn heard of Nijmegen instead (Hidde, 2026-12-22: "pretty far").
    heard = [cat[told[-1][1]]["at"]] if told and told[-1][1] in cat else []
    mute = set(person.get("mute") or ())  # what turn() found no words for just now
    skip = ids | set(person.get("saved") or ()) | set(person.get("own") or ()) | set(person.get("been") or ()) | mute
    last_genus = next((cat[i]["genus"] for _, i, _ in reversed(told) if i in cat), None)
    anchors = [cat[i] for i in list(person.get("saved") or ()) + list(person.get("own") or ()) if i in cat]
    known = person.get("place")
    place = known or (anchors[0]["at"] if anchors else None)
    clock = None if place else zones().get(person.get("tz") or "")  # [country, lat, lon]

    def since(kind):
        days = [d for k, _, d in told if k == kind]
        return now - datetime.datetime.fromisoformat(days[-1]).replace(tzinfo=now.tzinfo) if days else 1000 * DAY

    # One faraway tree a month, whatever kind it was told as (Hidde, 2026-12-22: "Set the limit"): over 50 km
    # from them. What stands by a tree they saved, a count and the week's news are not that.
    away = [("far", i, d) for k, i, d in told if place and i in cat and k not in ("around", "week", "near_saved")
            and km(place, cat[i]["at"]) > AROUND or k == "far"]
    far_ok = not away or now - datetime.datetime.fromisoformat(away[-1][2]).replace(tzinfo=now.tzinfo) >= FAR_EVERY

    def fresh(t):
        return t["id"] not in skip and all(km(t["at"], h) > APART for h in heard)

    def good(t):
        # A template says it of any tree (Hidde, 2026-12-21: "we kunnen nooit 5000 berichten gaan schrijven");
        # only a story needs a title written for it (`titled`, below).
        return t["open"] and t["photo"] and fresh(t) and not (t["leaf"] and now.month not in (10, 11))

    def found(kind, x=None, **more):
        # Around a saved tree is not around the person: no distance, and it says which tree.
        if x and x[0] is not None and not known:
            x, more = (None, x[1]), {"near": anchors[0]["id"]} | more
        return {"kind": kind, "id": x[1]["id"] if x else None, "km": x[0] if x else None, "n": sum(k in ("country", "close") for k in kinds) if kind in ("country", "close") else kinds.count(kind),
                "told": len(kinds)} | more

    def rank(x):
        t = x[1]
        return (x[0] / 10 - math.log(1 + opens.get(t["id"], 0)) * 1.5 + 3 * (t["genus"] == last_genus)
                + 4 * sum(cat[i]["place"] == t["place"] for i in ids if i in cat)  # not London four times (seed 20)
                - 2 * t["visitor"] + 3 * t["dull"], t["id"])

    here = [(km(place, t["at"]), t) for t in cat.values() if abs(t["at"][0] - place[0]) < 2] if place else []
    z = [x for x in here if x[0] <= TRIP and good(x[1])]
    # DISTANCE FIRST, THEN THE KIND OF MESSAGE. While one within 25 km is untold, with or without a photograph,
    # no message is about a tree further off (Hidde, 2026-12-22, three times: Nijmegen, Tennessee, Livorno: "why does
    # this keep on happening"). It used to be a rule per kind, so each kind had its own way past it.
    near_ = [x for x in here if known and x[0] <= NEAR and x[1]["open"] and x[1]["id"] not in skip
             and not (x[1]["leaf"] and now.month not in (10, 11))]
    bare_ = [x for x in near_ if fresh(x[1])] or near_  # beside the last one only when nothing else is left
    if bare_:
        z = [x for x in z if x[0] <= NEAR]
    with_line = [x for x in z if x[1]["titled"]]  # a story to tell: a short title written for it
    area = (hometown(place) if known else nearest_known(place)) if place else None

    # The first: how many there are around them, opening the map there (Hidde, 2026-12-21).
    if not kinds and place and area and z:
        # Counted from the city it names, and only for who lives by it: "22 around Osaka" were Nara's (4th judge).
        mid_ = spots()[area][:2] if area in spots() else place
        # Within ten kilometres when there are enough: "70 around Baarn" was mostly Utrecht and Amersfoort (Hidde, 2026-12-22).
        n = next((n for r in (HERE, NEAR) if (n := sum(km(mid_, t["at"]) <= r for t in cat.values())) >= AROUND_MIN), 0)
        if n >= AROUND_MIN and km(place, mid_) <= NEAR:
            return found("around", min([x for x in z if x[0] <= NEAR] or z, key=rank), count=n, area=area)
    if not kinds and clock:
        here_ = [t for t in cat.values() if t["country"] == clock[0]]
        z_ = [t for t in here_ if good(t)]
        if len(here_) >= AROUND_MIN and z_:
            return found("around", (None, min(z_, key=lambda t: (-opens.get(t["id"], 0), t["id"]))), count=len(here_),
                         area=REGION.get(clock[0], clock[0]))

    if not {"gift", "around", "first", "country", "close"} & set(kinds):  # after "none in your area", a new tree is the news
        for r, age in ((10, 300), (25, 300), (10, 150), (25, 150), (50, 300), (50, 0)) + (() if bare_ else ((GIFT, 300), (GIFT, 0))):
            f = [x for x in with_line if x[0] <= r and x[1]["age"] >= age and (not x[1]["dull"] or r >= 50)]
            if f:
                return found("gift", min(f, key=rank))
    no_photo = [x for x in here if known and x[0] <= NEAR and x[1]["open"] and not x[1]["photo"] and fresh(x[1])]
    # The week's news, at most every eight weeks: how many trees came on the map, and how many in their country.
    week = [i for i, at in world["new"].items() if now - WEEK <= at <= now and i in cat]
    # The country the phone's clock stands in: Medicine Hat's nearest tree is in Idaho (2026-12-22).
    set_to = zones().get(person.get("tz") or "")
    home_ = set_to[0] if set_to else None if person.get("tz") and "/" in person["tz"] and known else min(cat.values(), key=lambda t: km(place, t["at"]))["country"] if place and cat else None
    mine_ = [cat[i] for i in week if cat[i]["country"] == home_ and good(cat[i])]
    if len(kinds) >= (3 if z else 2) and len(week) >= WEEK_MIN and mine_ and sum(cat[i]["country"] == home_ for i in week) >= 3 and since("week") >= WEEK_EVERY and kinds[-2:] != ["week", "week"]:
        return found("week", (None, min(mine_, key=lambda t: (km(place, t["at"]) if place else 0, -opens.get(t["id"], 0), t["id"]))), count=len(week),
                     home=sum(cat[i]["country"] == home_ for i in week), area=REGION.get(home_, home_))
    for r in (NEAR, AROUND):
        c = {"new": [x for x in z if x[0] <= r and x[1]["id"] in new]}
        c["peak"] = [x for x in z if x[0] <= r and at_its_best(x[1], now)] if since("peak") >= PEAK_EVERY else []
        c["popular"] = [x for x in with_line if x[0] <= r and opens.get(x[1]["id"], 0) >= POPULAR]
        # Never one tree that needs a photo pointed at a person: pushy (2026-12-21, and memory "ask knowledge").
        c["no_photo"] = no_photo if NO_PHOTO_ASK and kinds and last != "no_photo" and since("no_photo") >= NO_PHOTO_EVERY else []
        c["old"] = [x for x in z if x[0] <= r and x[1]["age"] >= (OLD_NEAR if r == NEAR else 300)]
        c["story"] = [x for x in with_line if x[0] <= r]
        have = [k for k in c if c[k]]
        have = [k for k in have if k != last] or have
        if have and have[0] == "no_photo":
            return found("no_photo", min(no_photo, key=lambda x: (x[0] - 20 * (x[1]["age"] >= 200), x[1]["id"])))
        if have:
            k = have[0]
            return found(k, min(c[k], key=rank), count=len(c[k]), area=area)
    for a in anchors if last != "near_saved" else ():
        f = [(km(a["at"], cat[i]["at"]), cat[i]) for i in sorted(new) if i in cat and good(cat[i]) and km(a["at"], cat[i]["at"]) <= NEAR]
        if f:
            return found("near_saved", (None, min(f, key=rank)[1]), near=a["id"])
    if bare_:
        return found("close", min(bare_, key=lambda x: (not x[1]["photo"], rank(x))))
    # A tree without a written title is not told as a story: its name alone says nothing (2026-12-21).
    f = [x for x in with_line if x[0] > AROUND and not x[1]["dull"]
         and (x[1]["age"] >= 300 or opens.get(x[1]["id"], 0) >= TRIP_POPULAR)]
    f = f or [x for x in with_line if x[0] > AROUND and not x[1]["dull"]]
    if f and far_ok:
        return found("trip", min(f, key=rank))
    # No story within a day's drive: the closest tree there, by name, before one 400 miles off (Hidde,
    # 2026-12-22, a town in Tennessee: Savannah came before the Birthing Tree at 37 miles).
    # Any tree with a photograph there comes before a written story 500 km off (judge: Kurashiki got Tokyo with
    # Kotohira at 44 km, Caen got Lyon with a hollow yew at 50). Their own country only, a city twice at most.
    f = [x for x in z if x[0] > NEAR and (not x[1]["titled"] or x[1]["dull"]) and x[1]["country"] == home_ and not (x[1]["place"] == "Hong Kong" and person.get("tz") != "Asia/Hong_Kong")
         ] if known else []
    # A city twice at most, unless the only other thing is a tree across the country (4th judge: Vancouver Island for Ottawa).
    f = [x for x in f if sum(cat[i]["place"] == x[1]["place"] for i in ids if i in cat) < 2] or (f if far_ok else [])
    if not far_ok:  # up to 50 km is not a faraway tree, but never two of these in a row
        f = [x for x in f if x[0] <= AROUND and last != "country"]
    if f:
        t = min(f, key=lambda x: (x[0] + 40 * sum(cat[i]["place"] == x[1]["place"] for i in ids if i in cat), x[1]["id"]))
        return found("country", t, area=region(t[1]) or REGION.get(t[1]["country"], t[1]["country"]))

    if clock:
        def draw(x):  # what people open and our best stories, a coast away counts against it
            return (x[0] / 400 - math.log(1 + opens.get(x[1]["id"], 0)) * 1.5 - 2 * x[1]["top"] + 3 * (x[1]["genus"] == last_genus)
                    + 3 * sum(cat[i]["place"] == x[1]["place"] for i in ids if i in cat), x[1]["id"])
        z = [(km(clock[1:], t["at"]), t) for t in cat.values() if t["country"] == clock[0] and good(t)]
        peak = [x for x in z if at_its_best(x[1], now)] if since("peak") >= PEAK_EVERY else []
        told_here = [x for x in z if x[1]["titled"]]
        if kinds and peak:
            return found("peak", (None, min(peak, key=draw)[1]), count=len(peak), area=REGION.get(clock[0], clock[0]))
        if told_here:
            return found("land", (None, min(told_here, key=draw)[1]))
        place = clock[1:]  # nothing in their country: the nearest good one

    # Only from their own country, else silence (2026-12-21, seed 3: 520 of 875 messages were a tree
    # from far away, often another country). Who hears nothing is better off than who switches us off.
    home = home_
    # The closest story, not the most famous (Hidde, 2026-12-22: "i still pick the closest tree in the country").
    best = [t for t in cat.values() if (place or t["top"]) and t["titled"] and good(t) and t.get("country") == home]
    story, bare = None, known and not any(x[0] <= TRIP and x[1]["open"] and x[1]["photo"] and x[1]["id"] not in mute for x in here)
    if best and far_ok and not bare:
        story = found("far", (None, min(best, key=lambda t: (km(place, t["at"]) if place else -opens.get(t["id"], 0), t["id"]))))
    # NOTHING CLOSE (Kuala Lumpur, Nairobi, Jackson in Tennessee: no tree to visit within 150 km): one question,
    # the closest tree in their own country, then only the week's news where their country has any, until
    # a tree near them comes on the map (Hidde, 2026-12-22: "1 message with another tree in the country is ok").
    if not story and (bare or not known):
        if known and not {"ask", "first"} & (set(kinds) | mute):
            return found("ask" if any(x[0] <= AROUND for x in here) else "first", bare=True)
        own_ = [t for t in cat.values() if t["country"] == home and t["open"] and t["id"] not in skip
                and not (t["place"] == "Hong Kong" and person.get("tz") != "Asia/Hong_Kong")]
        if own_ and not {"country", "far", "land", "trip", "gift", "around"} & set(kinds):  # only where there is nothing else
            # One without a photograph only when it is a good deal closer.
            t = min(own_, key=lambda t: ((km(place, t["at"]) if place else 0) + 150 * (not t["photo"]), t["id"]))
            if t["titled"]:
                return found("far", (None, t))
            close_ = place and km(place, t["at"]) <= AROUND  # Lecce's own, not "in Italy"
            return found("country", (None, t), area=t["place"].split(",")[0] if close_ else region(t) or REGION.get(home, home))
        if known:
            return None
    around = sum(x[0] <= NEAR for x in here)
    if (kinds or known and not story) and not {"ask", "first"} & (set(kinds) | mute) and around < 5:
        # "No tree near you" only where that is so: not after one at 40 km was "near you".
        return found("first" if known and not any(x[0] <= AROUND for x in here) else "ask", bare=bool(known))
    return story


# --- the words --------------------------------------------------------------
# The tree's name and what there is to say is the title, one fact under it
# (Hidde, 2026-12-18: "titels moeten meer over de bomen gaan"; Netflix, Spotify
# and Booking name the thing itself). {n} the name, {m} the name mid-sentence.
# "in" is the bare place outside English: our place names stay English, and
# "In The Hague" is wrong in every other language.
# A pair is one tree and several trees. Too long for one line: the name alone,
# and the *_s words open the line under it. Each language is its own sentence.
TEXT = {
    "en": {"near": "Near you: {m}", "gift": "Meet {m}",
           "new": ("{n} was just added", "{n} were just added"),
           "peak": ("{n} is at its best now", "{n} are at their best now"),
           "popular": "Popular now: {m}",
           "old": ("{n} is about {age} years old", "{n} are about {age} years old"), "old_s": "About {age} years old.",
           "trip": ("{n} is worth a day out", "{n} are worth a day out"),
           "story": "The story of {m}", "no_photo": ("{n} needs a photo", "{n} need a photo"),
           "no_photo_s": ("This tree still needs a photo", "These trees still need a photo"), "no_photo_b": "Will you stop by one day?",
           "ask": "Do you know a special tree nearby?", "ask_b": "Add it, and others will find it too.",
           "first": "No tree near you on the map yet", "first_b": "Know one? Add it and yours is the first.",
           "here": "Near you.", "away": "About {far} from you.", "in": ("You will find it in {place}.", "You will find them in {place}."), "shot": "Photographed by a visitor.", "saved": "Near a tree you saved: {m}."},
    "nl": {"near": "Bij jou in de buurt: {m}", "gift": "Maak kennis met {m}",
           "new": ("{n} is net toegevoegd", "{n} zijn net toegevoegd"),
           "peak": ("{n} is nu op zijn mooist", "{n} zijn nu op hun mooist"),
           "popular": "Nu populair: {m}",
           "old": ("{n} is zo'n {age} jaar oud", "{n} zijn zo'n {age} jaar oud"), "old_s": "Zo'n {age} jaar oud.",
           "trip": ("{n} is een uitstapje waard", "{n} zijn een uitstapje waard"),
           "story": "Het verhaal van {m}", "no_photo": ("{n} mist een foto", "{n} missen een foto"),
           "no_photo_s": ("Deze boom mist nog een foto", "Deze bomen missen nog een foto"), "no_photo_b": "Kom je er eens langs?",
           "ask": "Weet jij een bijzondere boom?", "ask_b": "Voeg hem toe, dan vinden anderen hem ook.",
           "first": "Nog geen boom bij jou op de kaart", "first_b": "Weet jij er een? Dan zet jij de eerste erop.",
           "here": "Bij jou in de buurt.", "away": "Zo'n {far} bij je vandaan.", "in": "{place}.",
           "shot": "Gefotografeerd door een bezoeker.", "saved": "Bij een boom die je bewaarde: {m}."},
    "de": {"near": "In deiner Nähe: {m}", "gift": "Für dich: {m}",
           "new": ("{n} ist neu auf der Karte", "{n} sind neu auf der Karte"),
           "peak": ("{n} ist jetzt am schönsten", "{n} sind jetzt am schönsten"),
           "popular": ("{n} ist gerade beliebt", "{n} sind gerade beliebt"),
           "old": ("{n} ist rund {age} Jahre alt", "{n} sind rund {age} Jahre alt"), "old_s": "Rund {age} Jahre alt.",
           "trip": ("{n} ist einen Ausflug wert", "{n} sind einen Ausflug wert"),
           "story": "{n}: die Geschichte dahinter", "no_photo": ("{n} hat noch kein Foto", "{n} haben noch kein Foto"),
           "no_photo_s": ("Dieser Baum hat noch kein Foto", "Diese Bäume haben noch kein Foto"), "no_photo_b": "Kommst du dort mal vorbei?",
           "ask": "Kennst du einen besonderen Baum?", "ask_b": "Trag ihn ein, dann finden ihn auch andere.",
           "first": "Hier ist noch kein Baum auf der Karte", "first_b": "Kennst du einen? Dann ist deiner der erste.",
           "here": "In deiner Nähe.", "away": "Rund {far} von dir.", "in": "{place}.",
           "shot": "Fotografiert von einem Besucher.", "saved": "Bei einem Baum, den du gespeichert hast: {m}."},
    "fr": {"near": "Près de vous : {m}", "gift": "À découvrir : {m}",
           "new": ("{n} vient d'arriver sur la carte", "{n} viennent d'arriver sur la carte"),
           "peak": ("{n} est magnifique en ce moment", "{n} sont magnifiques en ce moment"),
           "popular": ("{n} a beaucoup de succès ce mois-ci", "{n} ont beaucoup de succès ce mois-ci"),
           "old": ("{n} a environ {age} ans", "{n} ont environ {age} ans"), "old_s": "Environ {age} ans.",
           "trip": ("{n} vaut le détour", "{n} valent le détour"),
           "story": ("{n} et son histoire", "{n} et leur histoire"),
           "no_photo": ("{n} n'a pas encore de photo", "{n} n'ont pas encore de photo"),
           "no_photo_s": ("Cet arbre n'a pas encore de photo", "Ces arbres n'ont pas encore de photo"), "no_photo_b": "Vous y passerez un jour ?",
           "ask": "Un bel arbre près de chez vous ?", "ask_b": "Ajoutez-le à la carte, d'autres le trouveront aussi.",
           "first": "Pas encore d'arbre ici sur la carte", "first_b": "Vous en connaissez un ? Le vôtre sera le premier.",
           "here": "Près de vous.", "away": "À environ {far} de vous.", "in": "{place}.",
           "shot": "Photo d'un visiteur.", "saved": "Près d'un arbre que vous avez enregistré : {m}."},
    "es": {"near": "Cerca de ti: {m}", "gift": "Para ti: {m}",
           "new": ("{n} acaba de llegar al mapa", "{n} acaban de llegar al mapa"),
           "peak": ("{n} está en su mejor momento", "{n} están en su mejor momento"),
           "popular": ("{n} está entre los más vistos", "{n} están entre los más vistos"),
           "old": ("{n} tiene unos {age} años", "{n} tienen unos {age} años"), "old_s": "Unos {age} años.",
           "trip": ("{n} merece una excursión", "{n} merecen una excursión"),
           "story": "{n} y su historia", "no_photo": ("{n} aún no tiene foto", "{n} aún no tienen foto"),
           "no_photo_s": ("Este árbol aún no tiene foto", "Estos árboles aún no tienen foto"), "no_photo_b": "¿Te pasas algún día?",
           "ask": "¿Conoces un árbol especial cerca?", "ask_b": "Añádelo y otros también lo encontrarán.",
           "first": "Aún no hay árboles aquí en el mapa", "first_b": "¿Conoces alguno? El tuyo será el primero.",
           "here": "Cerca de ti.", "away": "A unos {far} de ti.", "in": "{place}.",
           "shot": "Foto de un visitante.", "saved": "Cerca de un árbol que guardaste: {m}."},
    "it": {"near": "Vicino a te: {m}", "gift": "Da scoprire: {m}",
           "new": ("{n} è ora sulla mappa", "{n} sono ora sulla mappa"),
           "peak": ("{n} è nel suo momento più bello", "{n} sono nel loro momento più bello"),
           "popular": ("{n} è tra i più visti", "{n} sono tra i più visti"),
           "old": ("{n} ha circa {age} anni", "{n} hanno circa {age} anni"), "old_s": "Circa {age} anni.",
           "trip": ("{n} merita una gita", "{n} meritano una gita"),
           "story": ("{n} e la sua storia", "{n} e la loro storia"), "no_photo": ("{n} non ha ancora una foto", "{n} non hanno ancora una foto"),
           "no_photo_s": ("Questo albero non ha ancora una foto", "Questi alberi sono ancora senza foto"), "no_photo_b": "Ci passi un giorno di questi?",
           "ask": "Conosci un albero speciale qui vicino?", "ask_b": "Aggiungilo, così lo trovano anche altri.",
           "first": "Nessun albero qui sulla mappa", "first_b": "Ne conosci uno? Il tuo sarà il primo.",
           "here": "Vicino a te.", "away": "A circa {far} da te.", "in": "{place}.",
           "shot": "Foto di un visitatore.", "saved": "Vicino a un albero che hai salvato: {m}."},
    "pt": {"near": "Perto de ti: {m}", "gift": "Para descobrir: {m}",
           "new": ("{n} acabou de chegar ao mapa", "{n} acabaram de chegar ao mapa"),
           "peak": ("{n} está agora no seu melhor", "{n} estão agora no seu melhor"),
           "popular": ("{n} está entre as árvores mais vistas", "{n} estão entre as árvores mais vistas"),
           "old": ("{n} tem cerca de {age} anos", "{n} têm cerca de {age} anos"), "old_s": "Cerca de {age} anos.",
           "trip": "Vale o passeio: {m}",
           "story": "{n} e a sua história", "no_photo": ("{n} ainda não tem foto", "{n} ainda não têm foto"),
           "no_photo_s": ("Esta árvore ainda não tem foto", "Estas árvores ainda não têm foto"), "no_photo_b": "Passas por lá um dia destes?",
           "ask": "Conheces uma árvore especial por aqui?", "ask_b": "Adiciona-a para que outros também a encontrem.",
           "first": "Ainda sem árvores aqui no mapa", "first_b": "Conheces uma? A tua será a primeira.",
           "here": "Perto de ti.", "away": "A cerca de {far} de ti.", "in": "{place}.",
           "shot": "Foto de um visitante.", "saved": "Perto de uma árvore que guardaste: {m}."},
    "ja": {"near": "近くの木：{n}", "gift": "おすすめの木：{n}",
           "new": "{n}が追加されました",
           "peak": "{n}が見頃です", "popular": "{n}が人気です",
           "old": "{n}は樹齢約{age}年", "old_s": "樹齢約{age}年。",
           "trip": "{n}まで出かけてみませんか",
           "story": "{n}の物語", "no_photo": "{n}の写真がまだありません",
           "no_photo_s": "この木の写真がまだありません", "no_photo_b": "いつか立ち寄ってみませんか。",
           "ask": "近くに特別な木はありますか", "ask_b": "追加すると、ほかの人も見つけられます。",
           "first": "近くにはまだ地図に載った木がありません", "first_b": "ご存じの木を追加すると、最初の一本になります。",
           "here": "近くにあります。", "away": "約{far}先です。", "in": "（{place}）", "shot": "訪れた人が撮影しました。", "saved": "保存した{n}の近くです。"},
    # Korean: no particle straight after a name, which would have to follow its last sound.
    "ko": {"near": "근처의 나무: {n}", "gift": "추천하는 나무: {n}",
           "new": "새로 추가된 나무: {n}",
           "peak": "지금이 절정: {n}", "popular": "인기 있는 나무: {n}",
           "old": "{n}, 약 {age}살", "old_s": "약 {age}살이에요.",
           "trip": "떠나 볼 만한 나무: {n}",
           "story": "{n} 이야기", "no_photo": "사진이 없는 나무: {n}",
           "no_photo_s": "아직 사진이 없는 나무예요", "no_photo_b": "언젠가 지나는 길에 들러 보세요.",
           "ask": "근처에 특별한 나무가 있나요?", "ask_b": "추가하면 다른 사람들도 찾아갈 수 있어요.",
           "first": "근처에는 아직 지도에 나무가 없어요", "first_b": "아는 나무를 추가하면 첫 번째 나무가 돼요.",
           "here": "근처에 있어요.", "away": "약 {far} 떨어져 있어요.", "in": "{place}에 있어요.", "shot": "방문자가 사진을 찍었어요.", "saved": "저장한 나무 근처예요: {n}."},
}
# WHEN THE NAME IS TOO LONG FOR THE LINE, THE NEWS IS THE TITLE and the name opens the
# words under it (Hidde, 2026-12-18, on "De tamme kastanje van Lytham" alone in a title:
# "hier mist ook het belangrijk; bij jou in de buurt 400 jaar oude x, het verhaal gaat dat").
NEWS = {
    "en": {"new_any": "Just added to the map", "peak_any": "At its best right now", "popular_any": "Popular this month", "legend": "A legend near you", "aged": "About {age} years old, near you", "special": "A special tree near you", "specials": "Special trees near you", "special2": "This tree is near you", "by": "Near {m}.", "new": "Just added near you", "peak": "At its best now, near you", "popular": "Popular near you", "trip": "Worth a day out", "far2": "A tree with a story", "far": "A tree story from {place}", "saved": "New near a tree you saved"},
    "nl": {"new_any": "Net toegevoegd aan de kaart", "peak_any": "Nu op zijn mooist", "popular_any": "Populair deze maand", "legend": "Een legende bij jou in de buurt", "aged": "Zo'n {age} jaar oud, bij jou in de buurt", "special": "Een bijzondere boom in de buurt", "specials": "Bijzondere bomen bij jou in de buurt", "special2": "Deze boom staat bij jou in de buurt", "by": "In de buurt van {m}.", "new": "Net toegevoegd bij jou in de buurt", "peak": "Nu op zijn mooist bij jou in de buurt", "popular": "Populair bij jou in de buurt", "trip": "Een uitstapje waard", "far2": "Het verhaal van een bijzondere boom", "far": "Een boomverhaal uit {place}", "saved": "Nieuw bij een boom die je bewaarde"},
    "de": {"new_any": "Neu auf der Karte", "peak_any": "Gerade jetzt am schönsten", "popular_any": "Diesen Monat beliebt", "legend": "Eine Legende in deiner Nähe", "aged": "Rund {age} Jahre alt, in deiner Nähe", "special": "Ein besonderer Baum in deiner Nähe", "specials": "Besondere Bäume in deiner Nähe", "special2": "Dieser Baum steht in deiner Nähe", "by": "In der Nähe: {m}.", "new": "Neu auf der Karte in deiner Nähe", "peak": "Jetzt am schönsten, in deiner Nähe", "popular": "Gerade beliebt in deiner Nähe", "trip": "Einen Ausflug wert", "far2": "Die Geschichte eines besonderen Baums", "far": "Eine Baumgeschichte aus {place}", "saved": "Neu bei einem gespeicherten Baum"},
    "fr": {"new_any": "Nouveau sur la carte", "peak_any": "À voir en ce moment", "popular_any": "Populaire ce mois-ci", "legend": "Une légende près de vous", "aged": "Environ {age} ans, près de vous", "special": "Un arbre remarquable près de vous", "specials": "Des arbres remarquables près de vous", "special2": "Cet arbre se trouve près de vous", "by": "Tout près : {m}.", "new": "Nouveau sur la carte près de vous", "peak": "À voir en ce moment, près de vous", "popular": "Populaire près de vous", "trip": "Une belle idée de sortie", "far2": "L'histoire d'un arbre remarquable", "far": ("Un arbre et son histoire : {place}", "Des arbres et leur histoire : {place}"), "saved": "Près d'un arbre de votre liste"},
    "es": {"new_any": "Nuevo en el mapa", "peak_any": "Ahora en su mejor momento", "popular_any": "Entre los más vistos este mes", "legend": "Una leyenda cerca de ti", "aged": ("Un árbol de unos {age} años cerca de ti", "Árboles de unos {age} años cerca de ti"), "special": "Un árbol especial cerca de ti", "specials": "Árboles especiales cerca de ti", "special2": "Este árbol está cerca de ti", "by": "Muy cerca: {m}.", "new": "Nuevo en el mapa, cerca de ti", "peak": "En su mejor momento, cerca de ti", "popular": "Entre los más vistos cerca de ti", "trip": "Una idea de excursión", "far2": "La historia de un árbol especial", "far": ("Un árbol con historia: {place}", "Árboles con historia: {place}"), "saved": "Nuevo cerca de un árbol guardado"},
    "it": {"new_any": "Novità sulla mappa", "peak_any": "Ora al suo meglio", "popular_any": "Tra i più visti di questo mese", "legend": "Una leggenda vicino a te", "aged": ("Un albero di circa {age} anni", "Alberi di circa {age} anni vicino a te"), "special": "Un albero speciale vicino a te", "specials": "Alberi speciali vicino a te", "special2": "Questo albero è vicino a te", "by": "Lì vicino: {m}.", "new": "Novità sulla mappa, vicino a te", "peak": "Ora al suo meglio, vicino a te", "popular": "Tra i più visti vicino a te", "trip": "Un'idea per una gita", "far2": "La storia di un albero speciale", "far": ("Un albero con una storia: {place}", "Alberi con una storia: {place}"), "saved": "Novità vicino a un albero salvato"},
    "pt": {"new_any": "Novidade no mapa", "peak_any": "Agora no seu melhor", "popular_any": "Entre as mais vistas este mês", "legend": "Uma lenda perto de ti", "aged": ("Uma árvore com cerca de {age} anos", "Árvores com cerca de {age} anos"), "special": "Uma árvore especial perto de ti", "specials": "Árvores especiais perto de ti", "special2": "Esta árvore fica perto de ti", "by": "Mesmo ao lado: {m}.", "new": "Novidade no mapa, perto de ti", "peak": "Agora no seu melhor, perto de ti", "popular": "Entre as mais vistas perto de ti", "trip": "Vale o passeio", "far2": "A história de uma árvore especial", "far": ("Uma árvore com história: {place}", "Árvores com história: {place}"), "saved": "Nova árvore perto de uma que guardaste"},
    "ja": {"new_any": "地図に加わった木", "peak_any": "今が見頃の木", "popular_any": "今月人気の木", "legend": "近くの木に伝わる物語", "aged": "近くにある樹齢約{age}年の木", "special": "近くにある特別な木", "specials": "近くにある特別な木々", "special2": "この木は近くにあります", "by": "{n}の近くです。", "new": "近くに木が追加されました", "peak": "近くの木が今見頃です", "popular": "近くで人気の木", "trip": "足をのばす価値のある木", "far2": "ある特別な木の物語", "far": "{place}の木の物語", "saved": "保存した木の近くに追加されました"},
    "ko": {"new_any": "지도에 새로 추가된 나무", "peak_any": "지금이 절정인 나무", "popular_any": "이달에 인기 있는 나무", "legend": "근처 나무에 전해지는 전설", "aged": "근처에 있는 약 {age}살 나무", "special": "근처에 있는 특별한 나무", "specials": "근처에 있는 특별한 나무들", "special2": "이 나무가 근처에 있어요", "by": "저장한 나무: {n}.", "new": "근처에 나무가 추가됐어요", "peak": "근처 나무가 지금 절정이에요", "popular": "근처에서 인기 있는 나무", "trip": "찾아가 볼 만한 나무", "far2": "특별한 나무 이야기", "far": "{place}의 나무 이야기", "saved": "저장한 나무 근처에 추가됐어요"},
}
# A tree whose name does not say what it is ("Old Baldy").
IS = {"en": "It is {a}.", "nl": "Het is {a}.", "de": "Es ist {a}.", "fr": "C'est {a}.", "es": "Es {a}.", "it": "È {a}.", "pt": "É {a}.", "ja": "{a}です。", "ko": "나무 종류: {a}."}
# The same news with the tree's kind in it, always with "near you". Two blind readings of 2026-12-20: what
# happened or a striking kind ("Near you: a giant sequoia") beats a vague title, an ordinary kind ("New on the
# map: an elm") does worse than the plain sentence (85 of 120). So only for STRIKING kinds, or with a story.
STRIKING = {"Sequoiadendron", "Sequoia", "Adansonia", "Ficus", "Araucaria", "Dracaena", "Phytolacca", "Ceiba",
            "Arbutus", "Samanea", "Agathis", "Metrosideros", "Wisteria", "Olea"}
KIND = {
    "en": {"legend": "{A} with a legend, near you", "special": "{A} with a story, near you", "near": "Near you: {a}", "popular": "Popular near you: {a}", "no_photo": "{A} near you needs a photo", "new": "New near you: {a}"},
    "nl": {"legend": "{A} met een legende in de buurt", "special": "In de buurt: {a} met een verhaal", "near": "Bij jou in de buurt: {a}", "popular": "Populair in de buurt: {a}", "new": "Nieuw in de buurt: {a}"},
    "de": {"legend": "In der Nähe: {a} mit Legende", "special": "In der Nähe: {a} mit Geschichte", "near": "In deiner Nähe: {a}", "new": "Neu in deiner Nähe: {a}"},
    "fr": {"legend": "{A} et sa légende, près de vous", "special": "{A} et son histoire, près de vous", "near": "Près de vous : {a}", "new": "Nouveau près de vous : {a}"},
    "es": {"legend": "{A} con leyenda, cerca de ti", "special": "{A} con historia, cerca de ti", "near": "Cerca de ti: {a}", "new": "Nuevo cerca de ti: {a}"},
    "it": {"legend": "Vicino a te, {a} con una leggenda", "special": "Vicino a te, {a} con una storia", "near": "Vicino a te: {a}", "new": "Novità vicino a te: {a}", "popular": "Popolare vicino a te: {a}"},
    "pt": {"legend": "{A} com lenda, perto de ti", "special": "{A} com história, perto de ti", "near": "Perto de ti: {a}", "new": "Novidade perto de ti: {a}", "popular": "Popular perto de ti: {a}"},
    "ja": {"legend": "伝説の残る{a}が近くに", "special": "近くの{a}の物語", "near": "近くにある{a}", "new": "近くの新着：{a}", "popular": "近くで人気：{a}"},
    "ko": {"legend": "전설이 깃든 근처의 {a}", "special": "근처의 {a} 이야기", "near": "근처에 있는 {a}", "new": "근처에 새로 추가된 {a}", "popular": "근처에서 인기 있는 {a}"},
}
ARTICLES = {"en": "The", "nl": "De|Het", "de": "Der|Die|Das", "fr": "Le|La|Les|L'|L’|Un|Une", "es": "El|La|Los|Las",
            "it": "Il|Lo|La|I|Gli|Le|L'|L’", "pt": "O|A|Os|As", "ja": "$^", "ko": "$^"}


TREE_WORD = r"(?i)\b(?:tree|oak|yew|lime|elm|ash|beech|kauri|poplar|cedar|pine|plane|chestnut|mahogany|cypress|maple|lind[ae]n?|sycamore)$"


def mid(name, lang):
    """The name inside a sentence: its article small."""
    return re.sub(r"^(?:%s)(?=\s|(?<=['’]))" % ARTICLES[lang], lambda m: m.group(0).lower(), name)


def several(name):
    """"The Oaks of Ris Church" is more than one tree: the word before the place ends in s."""
    head = re.split(r" (?:of|at|in|by|on|near|that|with|beside) ", name)[0].split()[-1]
    # A tree's own name ("King Regnans") carries no "The"; Kempas is one species.
    return name.startswith("The ") and head != "Kempas" and bool(re.search(r"(?<![s'’u])s$", head))


# "With a story" only where the line tells one: something that happened, not a size.
HISTORY = re.compile(r"\b1[0-9]{3}\b|20[0-2][0-9]|legend|story goes|said|\bwar\b|king|queen|planted|named after|saved|raised|prison|poet|wrote|painter|grown from|voted", re.I)


@functools.lru_cache(1)
def nouns():
    """{"Quercus ilex" or "Quercus": {lang: "a holm oak"}}, the everyday word with its article."""
    return _json("data", "push-nouns.json")


def with_kind(told, t, lang, many, fact):
    """The title that names the kind of tree, or None."""
    latin = re.search(r"\((\w+)(?: (?:x )?([\w-]+))?", t["species"])
    a = latin and (nouns().get(" ".join(filter(None, latin.groups()))) or nouns().get(latin.group(1)))
    if a and "banyan" in t["name"].lower():
        a = nouns()["Banyan"]
    if not a or many:
        return None
    a = a[lang]
    past = ["special"] * bool(fact and HISTORY.search(((lines().get(t["id"]) or {}).get("en") or {}).get("fact") or ""))
    striking = latin.group(1) in STRIKING
    tiers = {"special": past + ["near"] * striking, "special2": past + ["near"] * striking,
             "legend": ["legend"]}.get(told, [told] * striking)
    for k in tiers:
        form = KIND[lang].get(k)
        title = form and form.format(a=a, A=a[:1].upper() + a[1:])
        if title and len(title) <= TITLE_MAX.get(lang, 38):
            return title
    return None


def group(name):
    """More trees than one, though the name may be singular: a grove takes no "an oak"."""
    head = re.split(r" (?:of|at|in|by|on|near|that|with|beside) |, ", name)[0].split()[-1]
    return head.lower() in ("grove", "avenue", "cathedral", "twins", "allee")


def short(lang):
    lang = (lang or "en").replace("_", "-").split("-")[0].lower()
    return lang if lang in TEXT else "en"


def distance(away, miles):
    """Never sharper than what we know: tens of kilometres."""
    if miles:
        return "%d miles" % max(10, round(away / 1.609 / 5) * 5)
    return "%d km" % max(10, round(away / 10) * 10)


@functools.lru_cache(maxsize=1)
def species():
    """{"Latin name": {lang: name}}, the same names the app shows."""
    rows = _json("data", "species-names.json").get("species") or []
    return {r["latin"]: {"en": r["common"]} | (r.get("shown") or {}) for r in rows}


# Our place names stay English. Where the words already name the city their own way
# ("Brussel legde dit park aan"), "Brussels" beside it is one too many.
SAID = {"London": "Lond|ロンドン", "Brussels": "Bru[sx]|Brüs|ブリュッセル", "Florence": "Fir?en|Flor[ae]n|フィレンツェ", "Rome": "Rom|ローマ",
        "Milan": "Mil[aã]|Mailand|ミラノ", "Turin": "T[ou]rin|トリノ", "Antwerp": "Antwerp|Anvers|Amberes|アントワープ",
        "Ghent": "Gent|Gand|Gante", "Vienna": "Wien|Wenen|Vien|ウィーン", "Munich": "München|Mun|Monaco|ミュンヘン", "Lisbon": "Lis[sb]|リスボン",
        "Prague": "Pra[ghk]|プラハ", "Copenhagen": "Kopen|Cop[ae]n|コペンハーゲン", "The Hague": "Haag|Haye|Haya|Haia|L'Aia|ハーグ",
        "Venice": "Vene|Vened|ヴェネツィア", "Athens": "Aten|Ath|アテネ", "Tokyo": "Tok[iy]o|東京", "Berlin": "Berlín|Berlijn|Berlim|ベルリン",
        "Hamburg": "Hambur|Amburgo|ハンブルク", "Lyon": "Lione|Lião|リヨン", "New York": "Nueva York|Nova Iorque|ニューヨーク"}
# --- English, the short form (Hidde, 2026-12-21) ---------------------------------
# "De eik van Valkenstijn mist een foto / In Assen. Kom je er eens langs?" What is special
# is the title, one line; under it where the tree stands and one short question. Never
# "near you" ("klinkt creepy"): the place says where the tree is, not where they are.
# The second sentence of the story stays in the app. drafts/push-keuring.md.
EN_TITLE, EN_BODY = 34, 80   # what an iPhone shows: one title line, two body lines
# Also without a photograph beside it: "The Oak of the Great Hall needs a…" (38) was cut, "now" takes the room
# (iPhone 17 Pro lock screen, 2026-12-21). So Hidde's "The Oak of Valkenstijn needs a photo" (36) would be too.
EN_BARE = EN_TITLE
# Places an English reader knows without help. Any other place says where it lies.
KNOWN = set("""London Edinburgh Glasgow Cardiff Belfast Dublin Manchester Liverpool Leeds Birmingham Bristol Oxford
Cambridge Bath York Brighton Sheffield Nottingham Amsterdam Rotterdam Utrecht Brussels Antwerp Bruges Paris Lyon Bordeaux
Toulouse Strasbourg Berlin Munich Hamburg Frankfurt Cologne Stuttgart Dresden Vienna Salzburg Zurich Geneva Rome Milan
Florence Venice Naples Turin Bologna Verona Madrid Barcelona Seville Valencia Granada Lisbon Porto Copenhagen Stockholm
Oslo Helsinki Prague Warsaw Krakow Budapest Athens Istanbul Tokyo Kyoto Osaka Seoul Shanghai Singapore Delhi Mumbai Boston
Chicago Philadelphia Atlanta Houston Dallas Austin Miami Seattle Portland Denver Toronto Vancouver Ottawa Sydney Melbourne
Brisbane Perth Adelaide Hobart Canberra Auckland Wellington Christchurch Mallorca Tenerife Madeira Crete Corfu Maui Oahu
Bali Sardinia Malta Cyprus Reykjavik Riga Ghent Leiden Delft Haarlem Groningen Maastricht Nijmegen Arnhem Eindhoven
Heidelberg Nuremberg Leipzig Bremen Padua Pisa Lucca Siena Assisi Genoa Palermo Bergamo Como Trieste Sintra Coimbra Cascais
Bilbao Cordoba Malaga Bern Lausanne Basel Innsbruck Graz Gdansk Wroclaw Savannah Charleston Nashville Pittsburgh Baltimore
Minneapolis Sacramento Tampa Orlando Cork Galway Exeter Norwich Canterbury Windsor Winchester Durham Inverness Aberdeen Lima Trento Kassel Peterborough Swindon Bamberg Tallinn Vilnius Ljubljana Belgrade Sofia Bratislava Cairo""".split()) | {
    "The Hague", "New York", "Washington DC", "Los Angeles", "San Francisco", "San Diego", "New Orleans", "Mexico City",
    "Hong Kong", "Milton Keynes", "Buenos Aires", "Sao Paulo", "Quebec City", "Salt Lake City", "Luxembourg City", "Palma de Mallorca", "Las Vegas",
    "New Forest", "Yellowstone National Park", "Olympic National Park"}
REGION = {"United States": "the US", "United Kingdom": "the UK", "Czech Republic": "Czechia", "Dominican Republic": "the Dominican Republic", "Netherlands": "the Netherlands",
          "Democratic Republic of the Congo": "Congo", "Philippines": "the Philippines"}
# One short question, chosen by what there is to do with the tree. Turned by the
# count of earlier messages of the same kind, so two of a kind in a row never end the same.
ASK_EVERY = 4  # a question in one tree message of four at most, per person
ASK = {
    # "Will you stop by one day?" (Hidde passed it once) was rejected 14 of 14 times in seed 12 as a chore;
    # the first photo is the reason, and passed every time.
    "no_photo": ["Could yours be its first photo?"],
    "peak_flowers": ["Have you seen it in flower?"],    # "while it lasts" sounded ominous (seed 13)
    "peak_autumn": ["Have you seen its autumn colour?"],
    "far": ["One for the list, someday?"],  # "Would you go and see it?": pushy said every time (Hidde, 2026-12-21)
    "near": ["Have you seen it?", "Ever walked past it?", "Worth a look one day?", "Have you been?"],
}


@functools.lru_cache(maxsize=1)
def spots():
    """{place: (lat, lon, country)}, the middle of our trees there."""
    at = {}
    for t in trees().values():
        at.setdefault(t["place"], []).append(t["at"] + (t["country"],))
    return {p: (sum(x[0] for x in v) / len(v), sum(x[1] for x in v) / len(v), v[0][2]) for p, v in at.items()}


STREETISH = re.compile(r"(?i)\b(?:road|street|st|lane|park|square|gardens?|garden|churchyard|church|avenue|trail|hill|rue|via|"
                       r"stra(?:ss|ß)e|platz|weg|path|way|drive|close|green|common|estate|hall|house|castle|abbey|cemetery|"
                       r"reserve|wood|forest|river|lake|near|between|beside|corner|campus|university|college|school|plaza|calle|largo)\b")
US_STATES = set(['Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado', 'Connecticut', 'Delaware', 'Florida', 'Georgia', 'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Louisiana', 'Maine', 'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi', 'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey', 'New Mexico', 'New York', 'North Carolina', 'North Dakota', 'Ohio', 'Oklahoma', 'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina', 'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming'])
NATIONS = {"England", "Scotland", "Wales", "Northern Ireland", "UK", "USA", "US", "United States", "United Kingdom"}


def region_of(address, place, country):
    """"Derbyshire", "Hesse", "Georgia": the county, state or province an address ends on, or None.
    Seed 22: "25 miles from Nottingham" and "near Oxford" for Highworth placed trees by a city they are not near."""
    out, parts = None, address.split(",")[1:]
    at = [k for k, x in enumerate(parts) if plain(place) and plain(place) in plain(x)]
    if at:  # only what comes after the place: "Orton Longueville, Peterborough" is a part of it
        parts = parts[at[-1] + 1:]
    for part in parts:
        part = re.sub(r"\(.*?\)", "", part)
        part = " ".join(w for w in part.split() if not re.search(r"\d", w) and not re.fullmatch(r"[A-Z]{2}", w)).strip()
        if (not part or part in NATIONS or part == country or plain(part) == plain(place) or len(part) > 28
                or not part[:1].isupper() or STREETISH.search(part)):
            continue
        out = part
    if out and country == "United States" and out not in US_STATES:  # "Fort Lauderdale, Plantation" (seed 23)
        return None
    if out and re.search(r"(?i)kreis|highway|district|bezirk|gemeinde|provincia|comune|municipal|borough", out):
        return None  # "Rheingau-Taunus-Kreis" places nothing for an English reader (seed 23)
    return out


@functools.lru_cache(1)
def regions():
    """The regions at least two of our places lie in: "Etten-Leur" and "San Isidro" are villages and districts."""
    at = {}
    for t in trees().values():
        if t["region"]:
            at.setdefault((t["country"], t["region"]), set()).add(t["place"])
    return {k for k, v in at.items() if len(v) >= 2 or k[1].endswith("shire") or k[1] in US_STATES}


def nearest_known(at, within=40):
    """The place they would know closest to a point, or None ("around Bristol")."""
    near = [(km(at, v[:2]), p) for p, v in spots().items() if p in KNOWN and p not in ISLANDS]
    d, p = min(near) if near else (1e9, None)
    return p if d <= within else None


def region(t):
    if re.search(r"(?i)begraafplaats|cemetery|friedhof|\bpark\b", t.get("region") or ""):  # a line of an address, no region
        return None
    return t.get("region") if t.get("region") and (t["country"], t["region"]) in regions() else None


def hometown(at):
    """What somebody living there calls it: "around Baarn", not "around Utrecht" (Hidde, 2026-12-22). Inside
    a city everyone knows, that city; else the nearest place of ours; else the nearest one they would know."""
    near = sorted((km(at, v[:2]), p) for p, v in spots().items() if p not in ISLANDS)
    for d, p in near:
        if p in KNOWN and d <= (25 if p in BIG else 12):
            return p
    return near[0][1] if near and near[0][0] <= 10 else nearest_known(at)


def outside(t):
    """Filed under a city whose name its address does not carry, and a way off: Gdynia is not in Gdansk,
    Offenbach not in Frankfurt (judge, 2026-12-22). In a very big city a suburb is still that city."""
    if t.get("beside"):
        return True
    if t["place"] in ISLANDS or t["place"] in PLACE_EN:  # an island or a region: the tree is in it
        return False
    mid = spots().get(t["place"])
    if t["place"] in ("New York", "London"):  # their addresses name the borough: Queens is New York City
        return False
    return bool(t.get("unnamed") and mid and km(mid[:2], t["at"]) >= (12 if t["place"] in BIG else 4))


def prep(t, place):
    return "on" if place in ISLANDS and place != "Cyprus" and place != "Malta" else "near" if outside(t) else "in"


def where(t, miles=False, close=False):
    """"In Aberford, near Leeds": a known place on its own, any other with where it lies."""
    place, country = t["place"], t["country"]
    if country not in ("United States", "Canada", "Australia"):  # "in Lima, San Isidro": a state helps, a district does not
        place = place if place in PLACE_EN else place.split(",")[0]
    if outside(t):
        return "Near " + place
    if place in PLACE_EN:
        return "In " + PLACE_EN[place]
    if place in KNOWN or "," in place:
        mid = spots().get(place)  # a city file reaches into the country around (Travilah is not in Washington DC)
        if place in ISLANDS:  # "A pine near Tenerife": it is on it (seed 23)
            return "On " + place
        if mid and place in KNOWN and km(mid[:2], t["at"]) > (25 if place in BIG else 12):  # Staten Island is New York (seed 21)  # Cadzow is Hamilton, not Glasgow (seed 13)
            return "Near " + place
        out = place
    elif close:  # they live around there: no "near Utrecht" after Hilversum (Hidde, 2026-12-22)
        out = place
    elif t.get("region") and (country, t["region"]) in regions() and plain(place) not in plain(t["region"]):  # "Highworth, Wiltshire" over "Highworth, near Oxford" (seed 22)
        out = "%s, %s" % (place, t["region"])
    else:
        here = spots().get(place) or (t["at"][0], t["at"][1], country)
        near = [(km(here[:2], v[:2]), p) for p, v in spots().items()
                if p in KNOWN and p not in ISLANDS and v[2] == country and p != place]  # not "120 km from Sardinia"
        d, big = min(near) if near else (1e9, None)
        if d <= 40:
            out = "%s, near %s" % (place, big)
        elif d <= 150:
            out = "%s, %s from %s" % (place, distance(d, miles), big)
        else:  # far from any place they would know: the country, though not inside the US
            out = place if country == "United States" else "%s, %s" % (place, REGION.get(country, country))
    return "In " + out


def headline(i):
    """The English title of the new form: written for it, or the story title when it fits."""
    en = (lines().get(i) or {}).get("en") or {}
    title = en.get("title") or en.get("hook") or ""
    return title if len(title) <= EN_TITLE and not en.get("no_title") else None


PLACE_EN = {"Horn-Lehe": "Horn-Lehe, Bremen", "Azores": "the Azores, Portugal", "Münsterland": "the Münsterland, Germany",
            "New Forest": "the New Forest", "Algarve": "the Algarve", "Samoëns": "Samoëns, in the French Alps",
            "Chirk": "Chirk, Wales", "Hel": "Hel, Poland", "Manaccan": "Manaccan, Cornwall", "Cagliari": "Cagliari, Sardinia"}
BIG = {"London", "New York", "Los Angeles", "Tokyo", "Paris", "Berlin", "Sydney", "Melbourne", "Chicago", "Madrid", "Rome", "Mexico City"}
ISLANDS = {"Sardinia", "Mallorca", "Tenerife", "Madeira", "Crete", "Corfu", "Maui", "Oahu", "Bali", "Malta", "Cyprus"}  # where the plain name misleads (seed 10)
ENGLISH_TREE = re.compile(r"(?i)\b(?:tree|oak|yew|lime|elm|ash|beech|kauri|poplar|cedar|pine|plane|chestnut|mahogany|cypress|maple|"
                          r"linden|sycamore|fig|redwood|sequoia|wellingtonia|olive|gum|ginkgo|walnut|willow|tōtara|totara|banyan|"
                          r"palm|thorn|mulberry|pear|cherry|magnolia|larch|spruce|fir|hornbeam|birch|alder|holly|sweet gum|pagoda)s?\b")
PLURAL = re.compile(r"(?:trees|oaks|limes|lindens|yews|planes|redwoods|sequoias|figs|olives|gums|kauris|elms|beeches|cedars|pines|"
                    r"chestnuts|ginkgos|cypresses|poplars|giants|twins|brothers)$", re.I)


# Fine on its page, never a cheerful line on somebody's phone: "A remarkable tree in New Orleans: The Suicide Oak".
TACT = re.compile(r"(?i)suicid|hang(?:ing|man)|cart war|hypocent|gallows|lynch|massacre|bombed|\bgrave\b|plague|devil's tree|dachau|\bwar\b(?! memorial)")


def english(got, names, cat, miles=False, form="ask"):
    """The words, with the city of New York called that: Oneida lies in New York too (judge, 2026-12-22)."""
    said, t = in_english(got, names, cat, miles, form), cat.get(got.get("id") or "")
    if said and t and (t["place"] == "New York" or got["kind"] == "around" and got.get("area") == "New York"):
        full = tuple(re.sub(r"\b(in|near|around|from) New York\b(?! City)", r"\1 New York City", x) for x in said)
        said = tuple(f if len(f) <= most else x for f, x, most in zip(full, said, (EN_TITLE, EN_BODY)))
    return said


def in_english(got, names, cat, miles=False, form="ask"):
    """(title, body), or None when this tree cannot be said in the short form. form "ask" ends on a
    question, "plain" does not: the two that are measured. Seed 10's judge: the tree's name always goes
    along, a big city alone is too vague to find; nothing about the app ("just added", "add a tree")."""
    kind = got["kind"]
    if kind in ("ask", "first"):  # about the app, not a tree: rejected 9 of 9 (seed 10) ...
        if not got.get("bare"):
            return None
        town = got.get("town")  # the largest town around them, from the search's own list (push_send.town())
        if town and "/" not in town:
            title = ("Add the first tree in %s" if kind == "first" else "Know a special tree in %s?") % town
            if len(title) <= EN_TITLE:
                return title, "Know a special one? We have none there yet." if kind == "first" else "Add it to the map, so others can find it too."
        return "Know a special tree near home?", (  # ... but the one question where we have nothing to tell (Hidde, 2026-12-22)
            "We have none in your area yet. Yours could be the first on the map." if kind == "first" else
            "Add it to the map, so others can find it too.")
    t = cat[got["id"]]
    n = ((lines().get(t["id"]) or {}).get("en") or {}).get("short") or (names.get(t["id"]) or {}).get("en") or t["name"]
    n = re.sub(r"\s*\(.*?\)", "", n).split(",")[0]  # "Port Jackson Fig, The Cloisters", "(Luisenlinde)"
    if re.search(TREE_WORD, n) and not re.match(r"(?:The|A|An)\b|.*\S['’]s?\s|.* the ", n) and n[:1].isupper():
        n = "The " + n  # "Endicott Pear Tree", "Handsworth Park black poplar"
    if TACT.search(t["name"]) and kind != "around":
        return None
    if re.match(r"[A-Z][\w-]+ of ", n):  # "Ginkgo of Inui Gate", "Ombu of Viale Marconi"
        n = "The " + n
    head = re.split(r" (?:of|at|in|by|on|near|beside) ", n)[0].split()[-1]
    many = bool(((lines().get(t["id"]) or {}).get("en") or {}).get("pl")) or bool(PLURAL.search(head)) or group(n)
    if kind in TEMPLATED:
        return templated(got, t, n, many, miles)
    if kind == "no_photo":
        # Only a tree with a name of its own ("The Oak of Valkenstijn"): "An oak needs a photo" was
        # rejected 14 of 14 (seed 13), and a famous tree without a photo is not believed (Newton's).
        title = "%s %s a photo" % (n, "need" if many else "needs")
        if len(title) > EN_TITLE or not re.search(TREE_WORD, head) or not re.match(r"The \S+.* (?:of|at|in) ", n) or t["top"]:
            return None
        pool = ASK["no_photo"]
    else:
        title = headline(t["id"])
        if not title:
            return None
        b = t["best"].get("kind") or ""
        pool = ASK["peak_flowers" if "flower" in b or "blossom" in b else "peak_autumn"] if kind == "peak" else \
            ASK["far"] if kind in ("far", "land", "trip") else ASK["near"]
    if many:
        pool = [q.replace(" it?", " them?").replace("its ", "their ") for q in pool]
    # A question at most once in ASK_EVERY tree messages to one person, the first one included, and the
    # next time another (Hidde, 2026-12-21: "als je me op 6 verschillende precies dezelfde manieren vertelt
    # dat ik moet gaan ... vrij pushy"). The rest simply say where it stands.
    told = got.get("told") or 0
    turn_ = told // ASK_EVERY  # each question once per person, then no more (seed 20: "One for the list" twice)
    ask = pool[turn_] if form == "ask" and told % ASK_EVERY == 0 and turn_ < len(pool) else ""
    asks = [ask, ""] if ask else [""]  # too long with its question: no question, never the same short one again
    city, there = t["place"].split(",")[0], local(where(t, miles, got.get("km") is not None and got["km"] <= NEAR), got)
    lies = there[len("In " + t["place"]):].lstrip(", ")
    # Too long with both: where it lies says more than a village nobody knows ("The Big Belly Oak, 30 miles from Bath").
    places = [there] + ([lies] if lies.startswith("near") or lies[:1].isdigit() else []) + ["In " + PLACE_EN.get(t["place"], t["place"])]
    # "Big Lonely Doug" is English without a tree word.
    foreign = not ENGLISH_TREE.search(n) and t["country"] not in ("United States", "United Kingdom", "Canada", "Australia", "Ireland") or re.search(r"[^\x00-\x7F]| (?:de|der|des|di|del|van|in) [A-Z]|^\d", n) and not re.match(r"The ", n)
    if says(n, city) and not foreign:  # the name says where; a place they may not know still says where it lies
        rest = there[len("In " + city):].lstrip(", ") if there.startswith("In " + city) else ""
        places = [rest if rest.startswith(("near", "Near", "in ")) or rest[:1].isdigit() else "in " + rest if rest else ""]
        if places == [""] and city not in KNOWN and not (got.get("km") is not None and got["km"] <= NEAR):
            places = []
    if plain(city) in plain(title):  # "The tree Madrid calls grandfather / ... in Madrid" (seed 23)
        places = [p for p in places if plain(city) not in plain(p)] or [""]
    names_ = [n, re.split(r" (?:of|at|in|on|by|beside) (?:the )?", n)[0]] if t["place"] not in KNOWN else [n]
    names_ = [x for x in dict.fromkeys(names_) if x == n or len(x.split()) >= 3 and re.search(TREE_WORD, x)]  # not "The Oak"
    if plain(n) in plain(title):  # the name is the title: the body says where, as a sentence (seed 11)
        names_ = ["They stand" if many else "It stands"]
    elif foreign:  # not English ("1000-jährige Linde in Reinborn", seed 12): its kind says which tree (seed 13)
        latin = re.search(r"\((\w+)(?: (?:x )?([\w-]+))?", t["species"])
        a = latin and (nouns().get(" ".join(filter(None, latin.groups()))) or nouns().get(latin.group(1)))
        if not a or many or city in KNOWN and city not in ISLANDS:  # nameless in a city full of them says nothing (seed 23)
            return None
        names_ = [a["en"][:1].upper() + a["en"][1:] + " |"]
    for p in places:  # where it lies before which question (seed 11: Akaroa, Savernake Forest unexplained)
        for nm in names_:
            for q in dict.fromkeys(asks):
                if nm.startswith(("It stands", "They stand")) or nm.endswith(" |"):
                    lead = nm.rstrip(" |") + " " + (p[:1].lower() + p[1:] if p else "")
                else:
                    lead = nm + (", " + (p[:1].lower() + p[1:]) if p else "")
                body = (lead.rstrip() + ".").replace("..", ".") + (" " + q if q else "")
                if len(body) <= EN_BODY:
                    return title, body
    if places and not foreign and n in names_:
        cut = dots(n + (", " + (places[0][:1].lower() + places[0][1:]) if places[0] else "") + ".", n)
        if cut:
            return title, cut
    return None


TEMPLATED = ("around", "week", "new", "near_saved", "peak", "old", "country", "close")


def foreign_name(n):
    """Not an English name ("Tanzlinde", "Gerichtslinde of Zehdenick"): its kind says which tree."""
    if re.match(r"The (?:[A-Z][\w'-]+ )*[A-Z]?[a-z-]*", n) and ENGLISH_TREE.search(re.split(r" (?:of|at|in|by|on|near|beside) ", n)[0]):
        return False  # "The Plane of Mont\u00e9e Saint-S\u00e9bastien" (250 towns, 2026-12-22)
    # "Queens Giant" and "Old Baldy" are English without a tree word; "Tanzlinde" is not (seed 21).
    return bool(re.search(r"[^\x00-\x7F]|\b(?:de|der|des|di|del|van|von|an der)\b [A-Z]|^\d| no [A-Z]\w+$|"
                          r"(?i:linde|eiche|baum|boom|eik|lipa|dub|tilleul|ch[eê]ne|arbre|albero|quercia|olivo|[aá]rbol|roble|castagno)\b", n))


def says(n, city):
    """The name carries the place, as a word: "Hel" is not in "Helena the Poplar"."""
    return bool(re.search(r"\b%s\b" % re.escape(plain(city)), plain(n)))


def local(there, got):
    """No "100 km from Kyoto" to somebody within a day's drive of the tree (judge, 2026-12-22)."""
    return re.sub(r", \d[\d,]* (?:km|miles?|mi) from .+$", "", there) if got.get("km") is not None and got["km"] <= TRIP else there


def templated(got, t, n, many, miles=False):
    """The five standard messages (Hidde, 2026-12-21: "berichten die voor iedereen semi-relevant zijn"):
    filled from counts and names we have, so no tree needs words written for it. Funda and Songkick tell
    what is new in an area you follow; Pocket Casts "Trending this week" (CONVENTIONS.md, notifications)."""
    kind, count, area = got["kind"], got.get("count") or 0, got.get("area") or ""
    country = area in {REGION.get(c, c) for c in {x[2] for x in spots().values()}}
    close = got.get("km") is not None and got["km"] <= NEAR  # they live around there
    area = PLACE_EN.get(area, area).split(",")[0]  # "around the New Forest", not "around New Forest"
    if kind == "around":
        n = "A tree"  # its lead's name is not in it
    there = local(where(t, miles, close), got)
    city = t["place"].split(",")[0]
    at = there[:1].lower() + there[1:]  # "in Kirkstall, near Leeds"
    if says(n, city):  # "The Gerichtslinde of Zehdenick, in Zehdenick" (seed 20): the place once
        rest = there[len("In " + city):].lstrip(", ") if there.startswith("In " + city) else ""
        at = rest if not rest or rest.startswith(("near", "Near", "in ")) or rest[:1].isdigit() else "in " + rest  # "of Goll Woods, in Ohio"
    if foreign_name(n):  # "Tanzlinde, in Himmelsberg" says nothing to an English reader (seed 21): its kind
        latin = re.search(r"\((\w+)(?: (?:x )?([\w-]+))?", t["species"])
        a = latin and (nouns().get(" ".join(filter(None, latin.groups()))) or nouns().get(latin.group(1)))
        # "A lime tree in Munich": which one, in a city full of them (seed 23)
        if not a or many or city in KNOWN and city not in ISLANDS:
            if not close:
                return None
            # Around the corner its own name is what it is called there: "The Eschersheimer Linde", before one 30 km
            # off with an English name (2026-12-22).
        else:
            n = a["en"][:1].upper() + a["en"][1:]  # "a lime tree" carries its article
            at = there[:1].lower() + there[1:]
    nameless = not re.match(r"The |[A-Z][a-z]+'s ", n) and bool(re.match(r"An? ", n))
    named = n + ((" " if nameless else ", ") + at if at else "") + "."  # "An oak in Leipzig", never "An oak, in" (seed 22)
    lower = n[:1].lower() + n[1:] if re.match(r"(?:The|A|An) ", n) else n  # "among them the Katsura" (seed 20)
    own = nearest_known(t["at"]) or city  # the tree's own place: a title near Amsterdam over a body near Utrecht contradicts
    known_own = nearest_known(t["at"], 60)
    if close:  # the tree's own town, the one they know it by
        own = known_own = hometown(t["at"]) or city
    # THE TREE ITSELF IS THE TITLE, every other time: the only words that are never the same twice (Hidde, 2026-12-22:
    # "kunnen we nog voor meer afwisseling zorgen"; three fixed titles came round again in one city).
    k_, leads = got.get("n") or 0, (("Remarkable trees", "Trees to visit", "Trees worth seeing") if many else ("A remarkable tree", "A tree to visit", "One to see"))
    own_title = not nameless and len(n) <= EN_TITLE and (k_ % 2 if kind in ("country", "close") else k_ > 0 and kind in ("old", "new"))
    years_ = t["age"] // 100 * 100 if t["age"] >= 300 else t["age"] // 50 * 50
    if own_title and kind != "new":
        aged = years_ >= OLD_NEAR and not re.search(r"\b1\d{3}\b", n) if kind != "old" else years_ >= (OLD_NEAR if close else 300)
        spot_ = at or ("" if says(n, city) and (close or city in KNOWN) else there[:1].lower() + there[1:])
        says_ = (["Thought to be {:,} years or more{}.".format(years_, ", " + spot_ if spot_ else "")] if aged else []) + (
            ["%s %s." % (leads[k_ // 2 % 3], spot_)] if spot_ and kind != "old" else [])
        for body in says_:
            if len(body) <= EN_BODY:
                return n, body
    short_at = re.sub(r",? ?(?:near|Near) [^,]+$", "", at) if own and own in at else at  # the title already says near X
    if kind == "around":
        titles = ["%d remarkable trees %s %s" % (count, "in" if country else "around", area), "%d remarkable trees" % count]
        bodies = {0: ["See which ones are worth the walk."],
                  1: ["All %s %s. See which ones are worth the walk." % ("in" if country else "around", area)]}
    elif kind == "week":
        home = got.get("home") or 0
        # Their own country is the title, a tree by name under it (4th judge: "always the same title", Denver without a tree).
        titles = ["%d new trees in %s" % (home, area) if home > 1 else "A new tree in %s" % area]
        at = re.sub("(?:, |^in )(?:the )?%s$" % re.escape(t["country"]), "", at)  # not "in Nagasaki, Japan" under "in Japan"
        tail = (" " if nameless else ", ") + at if at else ""  # "of Goll Woods, ." (2026-12-22)
        said_ = n if home == 1 else "Among them " + lower
        bodies = {0: [said_ + tail + ".", said_ + "."]}
    elif kind in ("new", "near_saved"):
        same = plain(own) == plain(city)
        titles = ["New on the map %s %s" % (prep(t, own) if same else "near", own), "New on the map"]
        if own_title and len(titles[0]) < EN_BODY:
            return n, titles[0] + "."
        bodies = {0: [n + "." if same else n + (", " + short_at if short_at else "") + ".", n + "."], 1: [named, n + "."]}
    elif kind in ("country", "close"):
        # The place once: in the title when it is one they know or live by, else under the tree's name.
        spot = own if kind == "close" else city if (city in KNOWN or area == city) and "," not in t["place"] else ""  # Athens, Georgia is not Athens
        other = kind == "close" and spot and plain(spot) != plain(city) and city not in ISLANDS and city not in BIG  # "in Eindhoven / ... in Helmond"
        ins = ["%s %s" % ("near" if other else prep(t, spot), spot)] if spot else ["near %s" % known_own] if country and got.get("km") is not None and known_own else []
        ins += ["%s %s" % ("near" if plain(x) == plain(city) and outside(t) else "in", x) for x in (area, REGION.get(t["country"], t["country"])) if x]
        if (got.get("n") or 0) % 2 and t["age"] >= OLD_NEAR:  # every other one says its age, not the same words again
            years = t["age"] // 100 * 100 if t["age"] >= 300 else t["age"] // 50 * 50
            titles = ["Thought to be {:,} years or more".format(years)]
            bodies = {0: [named]}
        else:
            titles = ["%s %s" % (leads[(k_ // 2 if k_ % 2 == 0 else (k_ + 1) // 2 + 1) % 3], x) for x in ins]
            short_ = REGION.get(t["country"], t["country"])
            titles += ["%s in %s" % (x, short_) for x in leads[1:]]  # too long: fewer words, never no message
            town = "" if says(n, city) else ("" if nameless else ",") + " %s " % prep(t, city) + city
            bodies = {0: [n + ("" if spot and plain(spot) == plain(city) else town) + "."]} | {k: [n + town + "."] for k in range(1, len(titles))}
    elif kind == "peak":
        b = (t["best"].get("kind") or "")
        us = t["country"] == "United States"
        what = "In flower" if "flower" in b or "blossom" in b else "Fall color" if us else "Autumn colour"
        titles = ["%s %s %s" % (what, prep(t, city) if known_own == city else "near", known_own), what] if known_own else [what]  # a place they know (seed 21: Mrákotín)
        best = "%s %s at %s best now." % (n, "are" if many else "is", "their" if many else "its")
        bodies = {0: ["%d trees are at their best, among them %s." % (count, lower), "%d trees there are at their best." % count]
                  if count > 1 else [best, named], 1: [named.rstrip(".") + ", at its best now.", best]}
    else:  # old: what the source gives as its least, in hundreds, never sharpened
        years = t["age"] // 100 * 100 if t["age"] >= 300 else t["age"] // 50 * 50
        if years < (OLD_NEAR if close else 300):
            return None
        titles = ["Thought to be {:,} years or more".format(years)]  # an estimate stays one (seed 21: Big Belly Oak)
        bodies = {0: [named]}
    for i, title in enumerate(titles):
        if len(title) > EN_TITLE:
            continue
        for body in bodies.get(i) or bodies[0]:
            if len(body) <= EN_BODY:
                return title, body
    for i, title in enumerate(titles):  # the name cut with dots before the tree is dropped (Hidde, 2026-12-22)
        body = len(title) <= EN_TITLE and dots((bodies.get(i) or bodies[0])[0], n)
        if body:
            return title, body
    return None


def dots(body, n):
    """A body too long for its line with the tree's name cut at a word: "The Weeping Beech of the…, in Helmond."."""
    room = EN_BODY - (len(body) - len(n)) - 1
    cut = re.sub(r"(?: (?:of|at|in|by|on|near|beside|the|and|de|la))+$", "", n[:room + 1].rsplit(" ", 1)[0].rstrip(" ,'")) if room >= 12 else ""
    return body.replace(n, cut + "\u2026", 1) if n in body and len(cut) >= 8 else None


HOOKED = ("gift", "popular", "old", "story", "trip", "land", "far")  # new, at its best and without a photograph are news of their own


def title_and_body(got, lang, names, cat=None, miles=False, form="ask"):
    """(title, body) for what pick() chose. names: data/tree-titles.json.
    English has the short form of 2026-12-21 (None when a tree has no title for it)."""
    lang, cat = short(lang), cat or trees()
    if lang == "en":
        return english(got, names, cat, miles, form)
    w, kind = TEXT[lang], got["kind"]
    if kind in ("around", "week", "country", "close"):  # the counts of 2026-12-21 are English only until translated
        return None
    if kind in ("ask", "first"):
        return w[kind], w[kind + "_b"]
    said = (lines().get(got["id"]) or {}).get(lang) or {}
    t, many = cat[got["id"]], bool(said.get("pl"))

    crowd = many or not said and several(t["name"]) or group(t["name"])

    def name(i):
        own = ((lines().get(i) or {}).get(lang) or {}).get("short")
        told = own or (names.get(i) or {}).get(lang) or cat[i]["name"]
        # "Linford Lime" in a sentence wants its article; a name of its own ("Big Lonely Doug") does not.
        if lang == "en" and not own and " the " not in told and "," not in told and re.search(TREE_WORD, told) and not re.match(r"(?:The|A|An|Old|Big)\b|.*\S['’]s?\s", told):
            told = "The " + told
        return told

    def say(key, **kw):
        text = w[key][many] if isinstance(w[key], tuple) else w[key]
        return text.format(n=kw.pop("n", n), m=kw.pop("m", mid(n, lang)), age=round(t["age"] / 50) * 50, **kw)

    n, close = name(got["id"]), got["km"] is not None and got["km"] <= HERE
    hook = said.get("hook") if kind in HOOKED else None
    if hook:  # what happened is the title, the tree and where it stands open the words under it
        inside = lambda text: text[:1].lower() + text[1:].rstrip(".。")
        stop, comma, gap = ("。", "、", "") if lang == "ja" else (".", ", ", " ")
        if got["km"] is not None:
            at = inside(w["here"] if got["km"] <= CLOSE else say("away", far=distance(got["km"], miles and lang == "en")))
        else:
            at = t["place"].split(",")[0]
            words = " ".join((hook, said.get("more") or "", n))
            if got.get("near") or plain(at) in plain(words) or lang != "en" and at in SAID and re.search(SAID[at], words):
                at = ""
        more = said.get("more")
        age = say("old_s") if t["age"] >= 200 and kind in ("gift", "old") and not re.search(r"\d{2}", hook + (more or "") + n) else None
        kept = say("saved", n=name(got["near"]), m=mid(name(got["near"]), lang)) if got.get("near") else None
        opened = n + (comma + at if at else "")
        opened += "" if opened.endswith(stop) else stop
        body = gap.join(x for x in (opened, more, age, kept) if x)
        return hook, body if len(body) <= 180 else gap.join(x for x in (opened, age, kept) if x)
    where = None if got["km"] is None else w["here"] if close else say("away", far=distance(got["km"], miles and lang == "en"))
    if kind == "no_photo":  # what is missing is the title (Hidde, 2026-12-18: "ik zou mist een foto in de titel zetten")
        gap = "" if lang == "ja" else " "
        many = several(t["name"])
        if len(say("no_photo")) <= TITLE_MAX.get(lang, 38):
            return say("no_photo"), w["here"] + gap + w["no_photo_b"]
        kinded = with_kind("no_photo", t, lang, crowd, None)
        near = [] if kinded else [w["here"]]
        return kinded or say("no_photo_s"), gap.join([n + ("。" if lang == "ja" else "."), *near, w["no_photo_b"]])
    key = {"far": "story", "land": "story", "near_saved": "new"}.get(kind, kind)
    nearby = got["km"] is not None and got["km"] <= CLOSE
    if nearby and kind in ("gift", "story"):
        key, where = "near", None if close else where
    if got["km"] is None:
        where = None if t["place"].split(",")[0] in n else say("in", place=t["place"])
    if got["km"] is None and key in ("gift", "trip"):
        key = "story"
    if got.get("near"):
        where = say("saved", n=name(got["near"]), m=mid(name(got["near"]), lang))
    fact, a = said.get("fact"), None
    if not fact:  # just added, and nobody wrote its line yet
        latin = re.search(r"\((\w+)(?: (?:x )?([\w-]+))?", t["species"])
        a = latin and (nouns().get(" ".join(filter(None, latin.groups()))) or nouns().get(latin.group(1)))
        kind_of = a[lang] if a else ""
        bare = kind_of if lang in ("ja", "ko") else re.sub(r"^\w+[\s'’]", "", kind_of)
        fact = IS[lang].format(a=kind_of) if a else None
        if t["visitor"]:  # the news that tempts most (Hidde, 2026-12-17)
            fact = w["shot"]
            if kind == "story" and t["age"] >= 100:
                fact = say("old_s") + ("" if lang == "ja" else " ") + fact
        elif not a or plain(bare) in plain(n):  # "The elm of ..." / "Elm." says nothing
            fact = say("old_s") if t["age"] >= 100 else None
    title, gap = say(key), "" if lang == "ja" else " "
    # No line yet: nobody said whether it is one tree or several, so no verb.
    if len(title) > TITLE_MAX.get(lang, 38) or not said and key == "new" or not (fact or where):
        told = news("far" if got["km"] is None and kind in ("gift", "old", "story", "trip", "land") else kind, t, nearby)
        if told.startswith("special") and (crowd):
            told = "specials"
        title = w["old_s"].rstrip(".。") if told == "age" else NEWS[lang][told]  # further off: no "near you"
        title = (title[crowd] if isinstance(title, tuple) else title).format(age=round(t["age"] / 50) * 50, place=t["place"])
        kinded = with_kind(told, t, lang, crowd, said.get("fact")) if nearby else None
        if kinded:
            title = kinded
            if a and fact == IS[lang].format(a=a[lang]):  # the kind is the title already
                fact = None
        if told in ("aged", "age") and fact and not said.get("fact"):  # the age is the title already
            fact = fact.replace(say("old_s"), "").strip() or None
        if kind == "near_saved":  # its title says the rest
            where = NEWS[lang]["by"].format(n=name(got["near"]), m=mid(name(got["near"]), lang))
        if told == "far" and len(title) > TITLE_MAX.get(lang, 38):
            title = NEWS[lang]["far2"]
        elif told == "far" and not got.get("near"):
            where = None
        fact = n + ("。" if lang == "ja" else "" if n.endswith(".") else ".") + (gap + fact if fact else "")
        where = None if close else where
    return title, gap.join(x for x in (fact, where) if x)


def plain(word):
    """Lower case without accents: the Pōhutukawa of Emily Place is a "Pohutukawa"."""
    return "".join(c for c in unicodedata.normalize("NFD", word.lower()) if not unicodedata.combining(c))


def news(kind, t, nearby):
    """What the title says when the name does not fit: a legend before an age, an age
    before nothing. An age only where the line under it does not name another."""
    if kind in ("new", "peak", "popular") and not nearby:
        return kind + "_any"
    if kind in ("far", "new", "peak", "popular"):
        return kind
    if kind == "near_saved":
        return "saved"
    line = ((lines().get(t["id"]) or {}).get("en") or {}).get("fact") or ""
    if nearby and re.search(r"^Legend says|^The story goes", line, re.I):
        return "legend"
    if t["age"] >= 200 and not re.search(r"\d{3,}.{0,12}year|year.{0,12}\d{3,}|already old", line) and not re.search(r"\d{3}", t["name"]):
        return "aged" if nearby else "age"
    if not nearby:
        return "trip"
    return "special" if sum(map(ord, t["id"])) % 2 else "special2"


# --- the file ---------------------------------------------------------------

def _years(text):
    """Exact years; round ones may be said as a decade or a century."""
    text = re.sub(r"\b(1[0-9])(\d\d)(/|年から)(\d\d)(?!\d)", r"\1\2 \1\4", text)
    return set(re.findall(r"(?<![\d.,])(?:1[0-9]|20)\d[1-9](?![\d])", text))


def faults():
    """What is wrong with data/push-trees.json, one line each, the tree first."""
    out, cat = [], trees()
    for i, row in sorted(lines().items()):
        if i not in cat:
            out.append("%s: is no longer on the map, its notification line should go" % i)
            continue
        if i in stale:
            continue
        for lang in LANGS:
            fact = (row.get(lang) or {}).get("fact") or ""
            if not fact:
                out.append("%s: no %s notification line" % (i, lang))
            elif len(fact) > (60 if lang == "ja" else 115):
                out.append("%s: the %s notification line is %d characters" % (i, lang, len(fact)))
            if re.search("[—–!！]", fact):
                out.append("%s: a dash or an exclamation mark in the %s notification line" % (i, lang))
            hook, more = (row.get(lang) or {}).get("hook") or "", (row.get(lang) or {}).get("more") or ""
            if bool(hook) != bool((row.get("en") or {}).get("hook")):
                out.append("%s: a story title in %s or in English, not in both" % (i, lang))
            if len(hook) > TITLE_MAX.get(lang, 38) or len(more) > (55 if lang == "ja" else 110):
                out.append("%s: the %s story title or its second sentence is too long" % (i, lang))
            if hook and lang != "en":  # one fact dropped or changed shows in the years first (Hidde, 2026-12-21)
                en = row.get("en") or {}
                for y in _years(hook + " " + more) ^ _years("%s %s" % (en.get("hook"), en.get("more"))):
                    out.append("%s: the year %s is in the %s notification or in the English, not in both" % (i, y, lang))
            if re.search("[—–!！]", hook + more) or hook.endswith((".", "。")):
                out.append("%s: a dash, exclamation mark or full stop in the %s story title" % (i, lang))
    return out


def main(argv):
    if "--lines" in argv:
        lang = short(argv[-1])
        for i, row in sorted(lines().items()):
            print(i, "|", (row.get(lang) or {}).get("short") or "", "|", (row.get(lang) or {}).get("fact"))
        return 0
    if "--read" in argv:  # its lines still fit the story as it is now
        path = os.path.join(ROOT, "data", "push-trees.json")
        doc, story = _json("data", "push-trees.json"), {}
        for f in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
            with open(f, encoding="utf-8") as fh:
                story |= {t["id"]: t.get("story") for t in json.load(fh).get("trees") or []}
        for i in argv[argv.index("--read") + 1:]:
            doc["trees"][i]["story"] = mark(story[i])
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
        return 0
    bad = faults()
    if stale:
        print("%d line(s) wait, not told: the tree's story changed since. Read them against it, then push_trees.py --read <id>...: %s"
              % (len(stale), " ".join(sorted(stale))))
    print("\n".join(bad) or "push_trees: %d trees, every line in eight languages" % len(lines()))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
