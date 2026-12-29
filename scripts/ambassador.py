#!/usr/bin/env python3
"""Who looks after a place: grant, name and sync the ambassadors.

Hidde, 2026-10-02: "email each person that adds trees to become the cities
ambassador ... maybe we can even give them special tag if they want - share
some responsibility and amplify them." The convention behind the tag is
komoot's Pioneer (CONVENTIONS.md 2026-10-02): per place, a badge beside the
name, earned by what the person already did. The rule for who is asked lives in
CLAUDE.md ("Ambassadors"); this script only records the answer.

    python3 scripts/ambassador.py --list
    python3 scripts/ambassador.py --grant <user_id> <place_slug> [--send]
    python3 scripts/ambassador.py --welcome-missing [--send] [--skip <slug>,<uid prefix>]
    python3 scripts/ambassador.py --keep-ask-seed [--skip <slug>,...] | --keep-ask [--send] | --keep <account|code> <slug>
    python3 scripts/ambassador.py --public <user_id> <place_slug> yes|no
    python3 scripts/ambassador.py --revoke <user_id> <place_slug>
    python3 scripts/ambassador.py --sync
    python3 scripts/ambassador.py --grant-named "<Name>" <place_slug>
    python3 scripts/ambassador.py --link-address "<Name>" <place_slug> <address>
    python3 scripts/ambassador.py --invite-scan [--send]
    python3 scripts/ambassador.py --declined <account|code> <slug|*> "why"
    python3 scripts/ambassador.py --requests [--send]
    python3 scripts/ambassador.py --asked
    python3 scripts/ambassador.py --heads-up [--send]

--invite-scan is the standard first contact (Hidde, 2026-10-02: "lets make it
a standard thing whenever someone adds something to a city we dont have a
ambassador for we email this - and once they respond with more info we actually
give them the badge"). It finds every reader whose photograph is live on a tree
in a place with no ambassador, or three trees in any place (then with the full
question, Hidde 2026-12-18; tree_approved.seat_kind), who was not asked so before,
and sends them the invitation once, from the Ancient Trees address the other contributor mails use.
The three ambassador mails (invitation, request answer, heads-up) end with
"Hidde" above "Ancient Trees" (Hidde, 2026-10-25: "better to end with my name;
Hidde make it more personal"), the one exception to hard rule 4's signature;
every other automatic mail stays signed Ancient Trees. From 2026-11-02 to
2026-12-01 the badge came with this mail and a reply took it off; since
2026-12-01 (Hidde, "Ja, ombouwen") the mail asks, and the badge waits for their
yes, which the reader judge grants with --grant --send. A request through the
app's button is still the yes by itself. Without --send it prints the mails it
would send.
The invitations live in data/ambassadors.json under "invited".

--requests answers the OPEN SEAT (Hidde, 2026-10-04: every city with nobody
named shows "Tokyo is looking for an ambassador" with a button). The button
writes a submissions row of kind 'ambassador'; this sends each new one the
editor mail once (how they see the list, what to take off or add, photographs),
the same second mail Giulia Torta got, and records it under "requested" so it
never repeats. Since 2026-11-02 the request is the yes: the badge is granted
with the mail, and with a second place the same person asked for.
EVERY request is recorded there, ours and anonymous ones included with a note
saying so (Hidde, 2026-10-06: "How do we keep track of people requesting
this??"); --asked prints the ledger without a key. An anonymous row is proof
the database accepts posts without an account, and the scan says so out loud.

--heads-up tells an ambassador when THEIR list grew (Hidde, 2026-10-06: "once
an ambassador is defined and that city has a new tree approved an automated
message goes to that ambassador just for heads up"). The convention is the
code-owner one: whoever looks after a part gets told when it changes, as
GitHub requests a review from a CODEOWNER whenever a change touches their files
(from memory; docs.github.com was unreachable from the sandbox). One mail per
ambassador per knock, every new tree in it, never one mail per tree, and only
for trees whose page is already LIVE in the feed. The first knock after an
ambassador is granted seeds a baseline of the trees already on the list and
mails nothing; "told" in data/ambassadors.json carries the baseline per place
and, under "owed", what each ambassador has yet to be told. An address
is resolved from the account, or for a mail ambassador from the keyed hash
against the private outreach files the knock pulls; a person with neither is
printed, never silently advanced past.

--grant-named is for somebody who gave us trees by MAIL and has no app account
(Hidde, 2026-10-02, on Hans Erik Lund and Paulo Araujo: "dont email paulo or
hans ive had much contact with them just make them ambassador"). It writes a
json-only entry, named and public on his word, with no user_id; the badge
reaches them in the app the day they make an account and --grant links it. A
sync keeps these entries, because the table knows nothing about them.

--grant writes the row to Supabase (the person said yes to Hidde's mail) with
`public` false. Since 2026-10-28 a public profile is the consent to be NAMED
on the city page (komoot's and Local Guides' convention; Hidde: "alleen als
mensen een account hebben"); --public still names somebody whose profile is
private. A mail ambassador without an account is named only on their yes. --sync rewrites data/ambassadors.json from the table,
with the display name only where public is true, and drops anybody whose
account is gone (the row cascades, so the table is already right; the file has
to follow). The knock runs --sync beside photo_takedown.py, for the same
promise. Everything needs SUPABASE_SERVICE_KEY; without it this prints what it
would do and changes nothing.
"""
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import smtplib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import people  # noqa: E402  account ids as codes in public files (2026-10-19)

import mailer
from email.message import EmailMessage
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
# Through people.service_key(), which reads ~/.ancienttrees-supabase.env when
# the environment holds no key: the same key the account codes are made with,
# so _had_ambassador_mail and the address lookup can never disagree.
KEY = people.service_key()
FILE = os.path.join(ROOT, "data", "ambassadors.json")


def _req(path, method="GET", body=None, prefer=None):
    import supa_page  # a table read pages past Supabase's 1,000 cap (2026-11-30)
    if supa_page.wants_paging(path, method):
        return supa_page.read_all(lambda p: _req(p, method, body, prefer), path)
    headers = {"apikey": KEY, "Authorization": "Bearer " + KEY,
               "Content-Type": "application/json"}
    if prefer:
        headers["Prefer"] = prefer
    req = urllib.request.Request(SUPA + path, method=method, headers=headers,
                                 data=json.dumps(body).encode() if body is not None else None)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    return json.loads(raw) if raw else None


def place_name(slug):
    """The place's name as its own city file spells it, English (CLAUDE.md,
    place names). A slug with no file is refused rather than guessed."""
    path = os.path.join(ROOT, "data", "cities", f"{slug}.json")
    if not os.path.exists(path):
        sys.exit(f"ambassador: no data/cities/{slug}.json; the place has to exist before it has an ambassador")
    with open(path, encoding="utf-8") as fh:
        return json.load(fh).get("city") or slug


def rows():
    return _req("/rest/v1/ambassadors?select=user_id,place_slug,place_name,public,since&order=since.asc") or []


def _grant_row(user_id, slug):
    """The badge row alone, no sync: the scans write their own file first and
    sync once at the end, or the sync's rewrite would be overwritten."""
    name = place_name(slug)
    row = {"user_id": user_id, "place_slug": slug, "place_name": name,
           "public": False, "since": datetime.date.today().isoformat()}
    if not KEY:
        print("ambassador (dry, no SUPABASE_SERVICE_KEY): would grant", row)
        return False
    _req("/rest/v1/ambassadors?on_conflict=user_id,place_slug", "POST", [row],
         prefer="resolution=merge-duplicates,return=minimal")
    print(f"ambassador: {user_id[:8]} is the ambassador of {name} ({slug})")
    return True


def grant(user_id, slug, send=False):
    """The badge, and the standard editor mail when this person never had one.

    Hidde, 2026-11-22, on Joanna in Leamington Spa: a reader who said yes BY
    MAIL got the badge through --grant and no mail at all, because only the
    app's button (--requests) sent the "Looking after" mail. "this one should
    go out to all ambassador that are confirmed": every route that grants a
    badge now sends it, once per person (_had_ambassador_mail)."""
    if _grant_row(user_id, slug):
        if send:
            welcome(user_id, slug, send=True, why="granted by --grant")
        sync()


def set_public(user_id, slug, yes):
    if not KEY:
        print(f"ambassador (dry): would set public={yes} for {user_id[:8]} / {slug}")
        return
    q = urllib.parse.urlencode({"user_id": f"eq.{user_id}", "place_slug": f"eq.{slug}"})
    _req(f"/rest/v1/ambassadors?{q}", "PATCH", {"public": yes}, prefer="return=minimal")
    print(f"ambassador: {user_id[:8]} / {slug}: {'named on the page' if yes else 'badge only, not named'}")
    sync()


def revoke(user_id, slug):
    if not KEY:
        print(f"ambassador (dry): would revoke {user_id[:8]} / {slug}")
        return
    q = urllib.parse.urlencode({"user_id": f"eq.{user_id}", "place_slug": f"eq.{slug}"})
    _req(f"/rest/v1/ambassadors?{q}", "DELETE", prefer="return=minimal")
    print(f"ambassador: {user_id[:8]} / {slug} revoked")
    sync()


def grant_named(name, slug):
    """A named, public ambassador with no account: Hidde's own word stands in
    for the consent flag, because he has the correspondence."""
    pname = place_name(slug)
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    entries = [e for e in doc["ambassadors"] if not (e.get("user_id") is None and e["place_slug"] == slug
                                                    and e.get("display_name") == name)]
    entries.append({"user_id": None, "place_slug": slug, "place_name": pname, "public": True,
                    "since": datetime.date.today().isoformat(), "display_name": name,
                    "source": "mail, granted by Hidde"})
    doc["ambassadors"] = entries
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"ambassador: {name} is named on /{slug} as the ambassador of {pname} (no account yet)")


def _hmac(address):
    """An address, keyed with the service key, so data/ambassadors.json (a
    PUBLIC file) can recognise an ambassador's sign-in without holding the
    address itself. Without the key the value says nothing."""
    import hashlib
    import hmac
    return hmac.new(KEY.encode(), address.strip().lower().encode(), hashlib.sha256).hexdigest()


def link_address(name, slug, address):
    """Remember the address a mail ambassador wrote from, so that the day
    they sign in with it the badge finds them by itself (Hidde, 2026-10-06:
    "is the ambassador login flow done btw?"). Only the keyed hash is stored."""
    if not KEY:
        sys.exit("ambassador --link-address needs SUPABASE_SERVICE_KEY (source ~/.ancienttrees-supabase.env)")
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    for e in doc["ambassadors"]:
        if e.get("user_id") is None and e["place_slug"] == slug and e.get("display_name") == name:
            hs = set(e.get("address_hmac") or [])
            hs.add(_hmac(address))
            e["address_hmac"] = sorted(hs)
            break
    else:
        sys.exit(f"ambassador: no named ambassador '{name}' for {slug}; --grant-named first")
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"ambassador: {name} ({slug}) will be linked the day they sign in with that address")


def _link_signed_in(doc):
    """Named mail ambassadors who now have an account: give the account the
    badge (a table row, public, because they said yes by mail) and remember
    the link. Returns True when something changed."""
    want = {h: e for e in doc.get("ambassadors", []) if e.get("user_id") is None
            for h in e.get("address_hmac") or [] if not e.get("linked_user_id")}
    if not want:
        return False
    changed, page = False, 1
    while True:
        res = _req(f"/auth/v1/admin/users?per_page=1000&page={page}") or {}
        users = res.get("users") if isinstance(res, dict) else res
        if not users:
            break
        for u in users:
            e = want.get(_hmac(u.get("email") or ""))
            if e and not e.get("linked_user_id"):
                _req("/rest/v1/ambassadors?on_conflict=user_id,place_slug", "POST",
                     [{"user_id": u["id"], "place_slug": e["place_slug"], "place_name": e["place_name"],
                       "public": True, "since": e.get("since") or datetime.date.today().isoformat()}],
                     prefer="resolution=merge-duplicates,return=minimal")
                e["linked_user_id"] = people.ref(u["id"])
                changed = True
                print(f"ambassador: {e['display_name']} signed in; their account now carries the {e['place_name']} badge")
        if len(users) < 1000:
            break
        page += 1
    return changed


def sync():
    """data/ambassadors.json from the table. The file carries a display name
    ONLY for a row whose person consented (--public) or whose profile is
    public, and that name is read
    from profiles at sync time rather than stored twice."""
    if not KEY:
        print("ambassador --sync: no SUPABASE_SERVICE_KEY, file left as it is")
        return 0
    with open(FILE, encoding="utf-8") as fh:
        before = json.load(fh)
    try:
        linked = _link_signed_in(before)
    except urllib.error.HTTPError:
        linked = False
    if linked:
        with open(FILE, "w", encoding="utf-8") as fh:
            json.dump(before, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
    try:
        table = rows()
    except urllib.error.HTTPError as e:
        if e.code in (404, 400):
            print("ambassador --sync: the table does not exist yet (paste supabase/PENDING.sql); file left as it is")
            return 0
        raise
    names = {}
    open_profiles = set()
    # A public profile is the consent to be named (Hidde, 2026-10-28: komoot
    # and Local Guides print the badge beside a public profile, and new
    # accounts are public since 2026-10-19); the Settings switch is the way
    # out. A row's own `public` still names somebody whose profile is private.
    public_ids = sorted({r["user_id"] for r in table})
    if public_ids:
        q = ",".join(public_ids)
        # profiles.public (supabase/public-profiles.sql, 2026-10-19) makes the
        # name on the city page a link to the person's profile. Before that
        # column exists the read falls back to the name alone.
        try:
            got = _req(f"/rest/v1/profiles?select=user_id,display_name,public&user_id=in.({q})") or []
        except urllib.error.HTTPError:
            got = _req(f"/rest/v1/profiles?select=user_id,display_name&user_id=in.({q})") or []
        for p in got:
            names[p["user_id"]] = p.get("display_name")
            if p.get("public"):
                open_profiles.add(p["user_id"])
    with open(FILE, encoding="utf-8") as fh:
        doc0 = json.load(fh)
    linked_names = {people.uid(e["linked_user_id"]): e.get("display_name") for e in doc0.get("ambassadors", [])
                    if e.get("linked_user_id")}
    linked_affiliations = {(people.uid(e["linked_user_id"]), e["place_slug"]): (e["affiliation"], e.get("affiliation_consent"))
                           for e in doc0.get("ambassadors", [])
                           if e.get("linked_user_id") and e.get("affiliation")}
    for uid, nm in linked_names.items():
        names.setdefault(uid, nm)
        if not names.get(uid):
            names[uid] = nm
    out = []
    for r in table:
        entry = {"user_id": r["user_id"], "place_slug": r["place_slug"],
                 "place_name": r["place_name"],
                 "public": bool(r.get("public")) or r["user_id"] in open_profiles,
                 "since": r.get("since")}
        if entry["public"] and names.get(r["user_id"]):
            entry["display_name"] = names[r["user_id"]]
            if r["user_id"] in open_profiles:
                entry["profile_public"] = True
            # A mail ambassador who later signed in keeps the organisation they
            # agreed to be named with (Hugo and Quercus Lisboa, 2026-11-04).
            aff = linked_affiliations.get((r["user_id"], r["place_slug"]))
            if aff:
                entry["affiliation"], entry["affiliation_consent"] = aff
        elif entry["public"]:
            # Consented, but never set a name: nothing to print, and the page
            # says nothing rather than inventing one.
            entry["public"] = False
            entry["note"] = "consented but has no display name yet"
        if not entry.get("profile_public"):
            # The website links a public profile by its id; nobody else's
            # account stands in a public file (Hidde, 2026-12-29).
            entry["user_id"] = people.ref(r["user_id"])
        out.append(entry)
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    # Named people without an account live only in this file; keep them.
    # A linked one stays in the file (it holds the name and the link) but is
    # marked so the site prints the account row instead of both.
    kept = [e for e in doc.get("ambassadors", []) if e.get("user_id") is None]
    for e in kept:
        if e.get("linked_user_id"):
            e["public"] = False
            e["linked_user_id"] = people.ref(e["linked_user_id"])
    if out + kept == doc.get("ambassadors", []):
        # Nothing moved, so nothing is written: the knock commits any change
        # to this file as "a reader deleted their account", and on 2026-10-02
        # six such commits were this timestamp alone, which read in the
        # digest as six people leaving.
        print(f"ambassador --sync: {len(out)} row(s), unchanged")
        return 0
    doc["ambassadors"] = out + kept
    doc["synced"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"ambassador --sync: {len(out)} row(s), {sum(1 for e in out if e['public'])} named publicly")
    return 0


INVITE_SUBJECT = "Your {place} trees"
# THE VERB IS COLLECT (Hidde, 2026-11-02: "lets use the verb collect thanks
# fo collecting the xx trees"): the product's own word for standing at a tree,
# counted from what they collected in the place, then the photographs. One
# thanks, at the top; the sign-off is the name alone.
# ASKED, NOT GIVEN (Hidde, 2026-12-01, "Ja, ombouwen", on reading the mail that
# made 19 people ambassador unasked: "Dit is heel raar"): the invitation asks,
# and the badge comes with their yes (a reply, filed by the reader judge, which
# grants with --grant --send and so sends the "Looking after" mail).
INVITE_BODY = (
    "Hi,\n\n"
    "Thanks for collecting {count} in {place}. Your photographs of {what} are on the trees' "
    "pages now, for everybody to see:\n"
    "{links}\n\n"
    "Would you like to be our ambassador for {place}? An ambassador adds photos, checks the facts "
    "and helps sharpen the list, whenever they have time, with a badge beside their name. "
    "If you'd like that, just reply to this mail.\n\n"
    "And what do you think of our {place} list, is it missing any, are some wrong?\n{listlink}\n\n"
    "Hidde\nAncient Trees\n"
)
# THE REAL QUESTION (Hidde, 2026-12-18), for somebody with three trees in one
# place: what they did, then the question, and nothing else asked.
FULL_SUBJECT = "Ambassador for {place}?"
FULL_BODY = ("Hi{name},\n\n{did}:\n{links}\n\n{question}\n\nThanks for all of them,\nHidde\nAncient Trees\n")
FULL_LINKS = 4
# The note on an invitation that asked: it carries no ways to help in full, so
# a yes to it still gets the "Looking after" mail (_had_ambassador_mail).
INVITE_ASKED_NOTE = "asked in the invitation; the badge waits for their yes"
_NUMBER_WORDS = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
                 "ten", "eleven", "twelve"]


def _collected(uid, slug, at_least):
    """How many trees this account collected in the place, read from the
    `visited` table; never fewer than the trees it photographed there."""
    n = at_least
    try:
        with open(os.path.join(ROOT, "data", "cities", f"{slug}.json"), encoding="utf-8") as fh:
            here = {t["id"] for t in json.load(fh).get("trees") or []}
        rows = _req(f"/rest/v1/visited?select=tree_id&user_id=eq.{uid}") or []
        n = max(n, sum(1 for r in rows if r.get("tree_id") in here))
    except Exception:
        pass
    word = _NUMBER_WORDS[n] if n < len(_NUMBER_WORDS) else str(n)
    return f"{word} tree" if n == 1 else f"{word} trees"
BASE_URL = "https://ancienttrees.app"


def _contributions():
    """{(user_id, place_slug): [tree names]} for every reader photograph live
    on a tree page, lead or extra. Today a photograph is how a reader adds
    something to a city; a tree they sent that went live carries no account id
    in the city file, so it is not seen here yet."""
    out = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "data", "cities", "*.json"))):
        slug = os.path.basename(path)[:-5]
        with open(path, encoding="utf-8") as fh:
            city = json.load(fh)
        for t in city.get("trees") or []:
            shots = [t.get("photo") or {}] + [p for p in (t.get("photos") or []) if p]
            for p in shots:
                if p.get("source") == "contributor" and p.get("contributor_user_id") \
                        and p.get("status") == "approved":
                    who = people.uid(p["contributor_user_id"])
                    if not who:
                        continue
                    out.setdefault((who, slug), [])
                    if (t["name"], t["id"]) not in out[(who, slug)]:
                        out[(who, slug)].append((t["name"], t["id"]))
    return out


_FEED_URLS = None


def _tree_urls():
    """id -> page path, from the site's own feed rather than slugged here: the
    site drops a leading "The" and the two Paris links guessed from the name
    came back 404 on 2026-10-02."""
    global _FEED_URLS
    if _FEED_URLS is None:
        _FEED_URLS = {}
        try:
            import live_site
            d = json.loads(live_site.read("/api/trees.json", timeout=30))
            for t in (d.get("trees") if isinstance(d, dict) else d) or []:
                if t.get("id") and t.get("url"):
                    _FEED_URLS[t["id"]] = t["url"]
        except Exception:
            pass
    return _FEED_URLS


def _list_link(slug):
    """The link a mail gives for a place's list. A place whose trees are all
    app-only (APP FIRST, 2026-11-05) has no page, so /<slug> is a 404: the
    Media request of 2026-11-15 would have been sent there. Then the explore
    map at the place, where those trees stand as pins (APP_ONLY_PINS)."""
    url = f"{BASE_URL}/{slug}"
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "AncientTreesBot/1.0"})
        with urllib.request.urlopen(req, timeout=30):
            return url
    except urllib.error.HTTPError as e:
        if e.code != 404:
            return url
    except Exception:
        return url
    try:
        with open(os.path.join(ROOT, "data", "cities", slug + ".json"), encoding="utf-8") as fh:
            pts = [((t.get("location") or {}).get("latitude"), (t.get("location") or {}).get("longitude"))
                   for t in json.load(fh).get("trees") or []]
        pts = [(a, b) for a, b in pts if a is not None and b is not None]
        lat = sum(a for a, _ in pts) / len(pts)
        lng = sum(b for _, b in pts) / len(pts)
    except Exception:
        return url
    # the same form as exploreAt() in site/src/lib/place-page.ts, one zoom out
    return f"{BASE_URL}/explore#map=13/{lat:.5f}/{lng:.5f}"


def _address(user_id):
    try:
        u = _req(f"/auth/v1/admin/users/{people.uid(user_id)}")
    except Exception:
        return None
    return (u or {}).get("email")


def _what(names):
    low = [n[0].lower() + n[1:] if n[:4] == "The " else n for n in names]
    low = [n[4:] if n.startswith("the ") else n for n in low]
    low = ["the " + n for n in low]
    if len(low) == 1:
        return low[0], "It is"
    if len(low) == 2:
        return f"{low[0]} and {low[1]}", "They are"
    return f"{', '.join(low[:-1])} and {low[-1]}", "They are"


def _invited_before(sent_log_path, addr, subject):
    """True when the send log already holds this invitation to this address."""
    try:
        with open(sent_log_path, encoding="utf-8") as fh:
            log = json.load(fh)
    except Exception:
        return False
    addr = (addr or "").strip().lower()
    return any(r.get("outlet") == "ambassador invitation" and r.get("subject") == subject
               and (r.get("to") or "").strip().lower() == addr
               for r in log.get("sent", []))


def declined(who, slug, why):
    """Record a no, so nobody is ever asked for that place again ("*" for any
    place). Until 2026-12-18 a no stood only in the feedback ledger's prose."""
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    ref = people.ref(who)
    today = datetime.date.today().isoformat()
    rows = [i for i in doc.setdefault("invited", []) if i.get("user_id") == ref and i.get("place_slug") == slug]
    if not rows:
        rows = [{"user_id": ref, "place_slug": slug, "place_name": slug if slug == "*" else place_name(slug),
                 "date": today, "trees": [], "note": "never asked by us; they said no"}]
        doc["invited"] += rows
    for r in rows:
        r["closed"] = {"date": today, "why": why}
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"declined: {ref[:10]} / {slug}, never asked for it again")
    return 0


def invite_scan(send):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ours
    try:
        from contributor_reply import mailcheck_ok
    except Exception:
        mailcheck_ok = None
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    import tree_approved  # who may be asked, and how, is decided there (seat_kind)
    invited = doc.setdefault("invited", [])
    sent_log_path = os.path.join(ROOT, "data", "outreach-sent.json")
    n = 0
    full_asked = set()
    # The place where somebody has the most trees comes first, so that is the
    # one the full question is about.
    for (uid, slug), pairs in sorted(_contributions().items(), key=lambda c: (-len(c[1]), c[0])):
        names = [n for n, _ in pairs]
        if ours.is_ours(uid) or uid in full_asked:
            continue
        kind = tree_approved.seat_kind(uid, slug, doc)
        if not kind:
            continue
        # TWO TREES BEFORE WE ASK (Hidde, 2026-10-21: "maybe we can do that if
        # someone adds more than 1 tree in a city"). One photograph is a visit;
        # two trees in one place is somebody who walks there. A reader who
        # ADDED a tree was already asked in the P.S. of tree_approved.py.
        if len(pairs) < 2:
            continue
        place = place_name(slug)
        what, itis = _what(names)
        urls = _tree_urls()
        if not all(tid in urls for _, tid in pairs):
            print(f"invite {uid[:8]} / {slug}: the feed has no page for one of the trees yet, next knock")
            continue
        links = "\n".join(BASE_URL + urls[tid] for _, tid in pairs)
        count = _collected(uid, slug, len(pairs)) if KEY else f"{len(pairs)} trees"
        body = INVITE_BODY.format(what=what, place=place, itis=itis, links=links, count=count,
                                  listlink=_list_link(slug))
        subject = INVITE_SUBJECT.format(place=place)
        if kind == "ask":
            full_asked.add(uid)
            did, question = tree_approved.ambassador_ask(uid, slug, place)
            first = re.sub(r"\s+\S\.$", "", tree_approved.display_name(uid) or "")
            more = len(pairs) - FULL_LINKS
            body = FULL_BODY.format(
                name=f" {first}" if first else "", did=did, question=question,
                links="\n".join(BASE_URL + urls[tid] for _, tid in pairs[:FULL_LINKS])
                + (f"\nand {more} more" if more > 0 else ""))
            subject = FULL_SUBJECT.format(place=place)
        if mailcheck_ok:
            ok, why = mailcheck_ok(body, app_user=True)
            if not ok:
                print(f"invite {uid[:8]} / {slug}: held by mailcheck\n{why}")
                continue
        addr = _address(uid) if KEY else None
        # The send log is the truth about what went, not our own "invited" list:
        # on 2026-12-08 two invitations went out whose "invited" rows never reached
        # main, and both readers got the same mail again on 2026-12-17.
        if addr and (_invited_before(sent_log_path, addr, subject)
                     or _invited_before(sent_log_path, addr, INVITE_SUBJECT.format(place=place))):
            invited.append({"user_id": people.ref(uid), "place_slug": slug, "place_name": place,
                            "date": datetime.date.today().isoformat(), "trees": names,
                            "note": "invited before; found in the send log, not sent again"})
            print(f"invite {uid[:8]} / {slug}: already in the send log, recorded, not sent")
            continue
        creds = {k: os.environ.get(f"OUTREACH_{k}") for k in ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS", "FROM")}
        if not send or not addr or not all(creds.values()):
            why = "dry run" if not send else ("no address" if not addr else "no mail credentials")
            print(f"invite {uid[:8]} / {slug} ({why}):\n  {subject}\n" + "\n".join("  " + l for l in body.splitlines()))
            continue
        if "burgmans.hidde" in creds["FROM"].lower():
            print("REFUSED: an invitation would go out under a personal address")
            continue
        msg = EmailMessage()
        msg["From"], msg["To"], msg["Subject"] = creds["FROM"], addr, subject
        msg.set_content(body)
        try:
            with mailer.connect(creds, timeout=60, kind=mailer.EXPECTED) as server:
                server.send_message(msg)
        except Exception as e:
            print(f"invite {uid[:8]} / {slug}: transport failed ({e.__class__.__name__})")
            continue
        today = datetime.date.today().isoformat()
        invited.append({"user_id": people.ref(uid), "place_slug": slug, "place_name": place,
                        "date": today, "trees": names, "note": INVITE_ASKED_NOTE})
        try:
            with open(sent_log_path, encoding="utf-8") as fh:
                log = json.load(fh)
            log.setdefault("sent", []).append({"date": today, "to": addr, "outlet": "ambassador invitation",
                                               "subject": subject, "batch": "ambassador-invite"})
            with open(sent_log_path, "w", encoding="utf-8") as fh:
                json.dump(log, fh, indent=2, ensure_ascii=False)
                fh.write("\n")
        except Exception:
            pass
        n += 1
        print(f"invite {uid[:8]} / {slug}: sent ({', '.join(names)[:60]})")
        # No badge here since 2026-12-01 (INVITE_BODY): it waits for their yes.
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"invite-scan: {n} invitation(s) sent")
    return 0


REQUEST_SUBJECT = "Looking after {place}"
# WHAT THE ROLE MEANS, THEN WHERE TO LOOK (Hidde, 2026-12-21: "top, je bent het
# nu, dat betekent dat je verantwoordelijk bent voor deze dingen, zou je hier en
# hier naar kunnen kijken"). The edit line is true since that day
# (BRIEF_READER_JUDGE.md "Suggested edits").
# HIS OWN VERSION SINCE 2026-12-24 (the Perth mail he rewrote: "Zet die
# alsjeblieft als de standaard opzet, want die is beter").
REQUEST_BODY = (
    "Hi,\n\n"
    "Great, thank you! You're now an ambassador for {place}, with the badge beside your name.\n\n"
    "As an ambassador, you're the owner of the {place} list: the trees on it and their stories. "
    "Think of the list this way: if a tourist came to {place}, which trees would you want them "
    "to visit, and which stories would you love to share?\n{listlink}\n\n"
    "- You can edit everything about the trees on the list. Open a tree and choose \"Suggest an "
    "edit\" from the menu at the top right, in the app or on the website. Your changes go on the "
    "page as you write them, usually the same day.\n"
    "- You help decide which trees belong on it. Add them yourself, and mail us if one "
    "should go.\n"
    "- And you can help by taking good photos of the trees.\n\n"
    "{looks}"
    "Whenever you have time. Just reply to this mail.\n\n"
    "Thanks for helping out,\nHidde / Ancient Trees\n\n"
    "P.S. I'm working on Ancient Trees every day, so feature requests and feedback on the app "
    "are very welcome too.\n"
)
DOUBTS = os.path.join(ROOT, "data", "pin-doubts.json")


def first_looks(trees, doubts=None):
    """The one tree whose place we really doubt, or nothing at all.

    Hidde, 2026-12-24, on a question picked from the label `approximate`: "Are
    we actually doubting about this location, or are you just making up
    questions?" and "doe het alleen als we daadwerkelijk twijfelen over een
    locatie. En anders gewoon geen vraag". So the doubt is written down, with
    its reason, in data/pin-doubts.json; a rough pin alone asks nothing."""
    if doubts is None:
        try:
            with open(DOUBTS, encoding="utf-8") as fh:
                doubts = json.load(fh).get("doubts") or {}
        except (OSError, ValueError):
            doubts = {}
    for t in trees:
        if (doubts.get(t.get("id")) or "").strip() and t.get("location_precision") == "approximate":
            return ("One thing we're not sure about on the current list is the location of %s: "
                    "is it in the right spot on the map?\n\n" % re.sub(r"^The ", "the ", t["name"]))
    return ""


def _trees(slug):
    try:
        with open(os.path.join(ROOT, "data", "cities", slug + ".json"), encoding="utf-8") as fh:
            return json.load(fh).get("trees") or []
    except Exception:
        return []


def request_mail(slug):
    """Subject and body of the standard editor mail for one place."""
    place, trees = place_name(slug), _trees(slug)
    return REQUEST_SUBJECT.format(place=place), REQUEST_BODY.format(
        place=place, listlink=_list_link(slug), looks=first_looks(trees))


def _had_ambassador_mail(doc, uid):
    """True when this person ever got an editor mail or an invitation, for any
    place: one person, one mail (Hidde, 2026-10-28, Miguel's five places)."""
    ref = people.ref(uid)
    # The one-line ask under the congratulation mail (tree_approved.py) is
    # recorded as an invitation, but it carries no list and no ways to help:
    # their yes to it still needs the editor mail (Joanna, Teresa, David).
    # Since 2026-12-01 the invitation asks too (INVITE_ASKED_NOTE): same case.
    return any(r.get("user_id") in (ref, uid) and r.get("date")
               and not (r.get("note") or "").startswith(("asked in a P.S.", INVITE_ASKED_NOTE))
               for r in doc.get("requested", []) + doc.get("invited", []))


def welcome(uid, slug, send, why):
    """Send the standard editor mail to one badge holder who never had one,
    record it under "requested" and in the send log. Returns True when sent."""
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    if _had_ambassador_mail(doc, uid):
        print(f"welcome {uid[:8]} / {slug}: already had an ambassador mail, nothing sent")
        return False
    subject, body = request_mail(slug)
    try:
        from contributor_reply import mailcheck_ok
    except Exception:
        mailcheck_ok = None
    if mailcheck_ok:
        ok, problems = mailcheck_ok(body, app_user=True)
        if not ok:
            print(f"welcome {uid[:8]} / {slug}: held by mailcheck\n{problems}")
            return False
    addr = _address(uid)
    creds = {k: os.environ.get(f"OUTREACH_{k}") for k in ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS", "FROM")}
    if not send or not addr or not all(creds.values()):
        reason = "dry run" if not send else ("no address" if not addr else "no mail credentials")
        print(f"welcome {uid[:8]} / {slug} ({reason}):\n  {subject}\n" + "\n".join("  " + l for l in body.splitlines()))
        return False
    if "burgmans.hidde" in creds["FROM"].lower():
        print("REFUSED: a mail would go out under a personal address")
        return False
    # ONE MAIL, ONCE (2026-12-06): the Horn-Lehe welcome went twice on
    # 2026-11-28, a run and a session each reading an old send log.
    import sent_once
    seen = sent_once.check(addr, subject)
    if seen != "send":
        print(f"welcome {uid[:8]} / {slug}: " + ("send log unreadable, nothing sent" if seen == "blind"
                                                else "this mail went already (send log), not again"))
        return False
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = creds["FROM"], addr, subject
    msg.set_content(body)
    try:
        with mailer.connect(creds, timeout=60, kind=mailer.EXPECTED) as server:
            server.send_message(msg, recent_ok="the ambassador mail for a badge they said yes to")
    except Exception as e:
        print(f"welcome {uid[:8]} / {slug}: transport failed ({e.__class__.__name__}: {e})")
        return False
    today = datetime.date.today().isoformat()
    doc.setdefault("requested", []).append({"row": None, "user_id": people.ref(uid), "place_slug": slug,
                                            "place_name": place_name(slug), "date": today, "note": why})
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    sent_once.record({"date": today, "to": addr, "outlet": "ambassador editor mail",
                      "subject": subject, "batch": "ambassador-welcome"})
    print(f"welcome {uid[:8]} / {slug}: editor mail sent")
    return True


def welcome_missing(send, skip=()):
    """Every badge holder with an account who never had an ambassador mail
    (Hidde, 2026-11-22: "also send it out to the other ambassadors who never
    got it"). Our own accounts and anyone in `skip` (a slug or a user id
    prefix) are left out; a mail ambassador without an account is printed."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ours
    # The already-mailed check matches people codes made from the service key.
    # A stale key (the mail env carried one, 2026-11-28) makes every code new,
    # so every badge holder looks unmailed: refuse unless the key reads accounts.
    if people.accounts() is None:
        print("ambassador --welcome-missing: the service key cannot read the accounts, "
              "so people codes would not match; nothing sent")
        return 1
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    n = 0
    done = set()
    for a in doc.get("ambassadors", []):
        uid, slug = people.uid(a.get("user_id")), a["place_slug"]
        if not uid:
            print(f"welcome-missing {a.get('place_name')}: a mail ambassador with no account, by hand")
            continue
        if ours.is_ours(uid) or uid in done or any(s == slug or uid.startswith(s) for s in skip):
            continue
        if _had_ambassador_mail(doc, uid):
            continue
        done.add(uid)
        if welcome(uid, slug, send, why="catch-up 2026-11-22: badge given without the mail"):
            n += 1
            with open(FILE, encoding="utf-8") as fh:
                doc = json.load(fh)
    print(f"ambassador --welcome-missing: {n} mail(s) sent")
    return 0


# ASKED AFTER ALL (Hidde, 2026-12-01, "Ja, verstuur"): the badges the
# invitation gave unasked between 2026-11-02 and 2026-12-01 are asked about
# once, in his words; a yes keeps it (--keep, by the reader judge), silence
# takes it off after KEEP_ASK_DAYS. The list is doc["keep_ask"], seeded once
# with --keep-ask-seed; Paris answered the invitation with a tip and counts as yes.
KEEP_ASK_SUBJECT = "Your {place} badge"
KEEP_ASK_BODY = (
    "Hi,\n\n"
    "Ancient Trees is growing fast and we make some mistakes in these early days. Recently we "
    "gave you the ambassador badge for {place} without asking you first. Would you like to be "
    "our ambassador there? An ambassador adds photos, checks the facts and helps sharpen the "
    "list, whenever they have time.\n\n"
    "If you'd like to keep the badge, just reply to this mail. If I don't hear from you, I'll "
    "take it off in two weeks.\n\n"
    "Hidde\nAncient Trees\n"
)
KEEP_ASK_DAYS = 14
KEEP_ASK_RECENT_OK = "one-off badge ask for our own mistake, Hidde 2026-12-06"


def keep_ask_seed(skip=()):
    """Badges whose only route was an invitation of the 2026-11-02 kind (no
    note) and no request: the people the invitation made ambassador unasked."""
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    have = {(e["user_id"], e["place_slug"]) for e in doc.get("keep_ask", [])}
    out = doc.setdefault("keep_ask", [])
    for a in doc.get("ambassadors", []):
        uid = a.get("user_id")
        if not uid:
            continue
        ref, slug = people.ref(uid), a["place_slug"]
        if slug in skip or (ref, slug) in have:
            continue
        if any(r.get("user_id") in (uid, ref) for r in doc.get("requested", [])):
            continue
        if not any(r.get("user_id") in (uid, ref) and r.get("place_slug") == slug and not r.get("note")
                   and r.get("date", "9") <= "2026-12-01" for r in doc.get("invited", [])):
            continue
        out.append({"user_id": ref, "place_slug": slug, "place_name": a.get("place_name"),
                    "asked": None, "kept": None, "removed": None})
        print(f"keep-ask: {ref} / {slug} added")
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    return 0


def _uid_of(ref, doc):
    for a in doc.get("ambassadors", []):
        if a.get("user_id") and people.ref(a["user_id"]) == ref:
            return people.uid(a["user_id"])
    return None


def keep_ask(send):
    """Send the ask to whoever has not had it (an address mailed in the last
    week waits for a later knock: mailer.py refuses it), then take the badge
    off where the ask is KEEP_ASK_DAYS old with no yes."""
    # People codes are made with the service key; a stale one (the mail env
    # carried one, 2026-11-28 and again 2026-12-01) matches nobody.
    if people.accounts() is None:
        print("ambassador --keep-ask: the service key cannot read the accounts; nothing done")
        return 1
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    today = datetime.date.today()
    creds = {k: os.environ.get(f"OUTREACH_{k}") for k in ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS", "FROM")}
    sent = removed = 0
    for e in doc.get("keep_ask", []):
        if e.get("kept") or e.get("removed"):
            continue
        uid = _uid_of(e["user_id"], doc)
        if not uid:
            print(f"keep-ask {e['user_id']} / {e['place_slug']}: no badge row found, left alone")
            continue
        if e.get("asked"):
            if (today - datetime.date.fromisoformat(e["asked"])).days >= KEEP_ASK_DAYS:
                if send and KEY:
                    revoke(uid, e["place_slug"])
                    with open(FILE, encoding="utf-8") as fh:
                        fresh = json.load(fh)
                    doc["ambassadors"] = fresh.get("ambassadors", doc["ambassadors"])
                    e["removed"] = today.isoformat()
                    removed += 1
                else:
                    print(f"keep-ask {e['user_id']} / {e['place_slug']}: would take the badge off (dry)")
            continue
        place = place_name(e["place_slug"])
        subject = KEEP_ASK_SUBJECT.format(place=place)
        body = KEEP_ASK_BODY.format(place=place)
        addr = _address(uid)
        if not send or not addr or not all(creds.values()):
            why = "dry run" if not send else ("no address" if not addr else "no mail credentials")
            print(f"keep-ask {e['user_id']} / {e['place_slug']} ({why}): {subject}")
            continue
        if "burgmans.hidde" in creds["FROM"].lower():
            print("REFUSED: a mail would go out under a personal address")
            return 1
        msg = EmailMessage()
        msg["From"], msg["To"], msg["Subject"] = creds["FROM"], addr, subject
        msg.set_content(body)
        try:
            # Not held by the week's rest (Hidde, 2026-12-06: "Je hebt geblokkeerd.
            # Stuur ze gewoon een mail."): the most active ambassadors get a
            # photo-live mail every week, so the rest kept this one ask waiting.
            with mailer.connect(creds, timeout=60, kind=mailer.EXPECTED) as server:
                server.send_message(msg, recent_ok=KEEP_ASK_RECENT_OK)
        except Exception as ex:
            print(f"keep-ask {e['user_id']} / {e['place_slug']}: not now ({ex.__class__.__name__})")
            continue
        e["asked"] = today.isoformat()
        sent += 1
        try:
            log_path = os.path.join(ROOT, "data", "outreach-sent.json")
            with open(log_path, encoding="utf-8") as fh:
                log = json.load(fh)
            log.setdefault("sent", []).append({"date": today.isoformat(), "to": addr,
                                               "outlet": "ambassador keep-ask", "subject": subject,
                                               "batch": "ambassador-keep-ask"})
            with open(log_path, "w", encoding="utf-8") as fh:
                json.dump(log, fh, indent=2, ensure_ascii=False)
                fh.write("\n")
        except Exception:
            pass
        print(f"keep-ask {e['user_id']} / {e['place_slug']}: sent")
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"ambassador --keep-ask: {sent} sent, {removed} badge(s) taken off")
    return 0


def keep(who, slug):
    """Their yes to the keep-ask: the badge stays. `who` is the account id or its code."""
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    ref = who if who.startswith("p_") else people.ref(who)
    for e in doc.get("keep_ask", []):
        if e["user_id"] == ref and e["place_slug"] == slug:
            e["kept"] = datetime.date.today().isoformat()
            with open(FILE, "w", encoding="utf-8") as fh:
                json.dump(doc, fh, indent=2, ensure_ascii=False)
                fh.write("\n")
            print(f"keep: {ref} / {slug} keeps the badge")
            return 0
    print(f"keep: {ref} / {slug} is not on the keep-ask list")
    return 1


def _slug_for(city):
    """The page slug for the English city name the request row carries."""
    want = (city or "").strip().lower()
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        with open(path, encoding="utf-8") as fh:
            if (json.load(fh).get("city") or "").strip().lower() == want:
                return os.path.basename(path)[:-5]
    return None


def requests_open():
    """Exit 0 when a request row is not in ambassadors.json yet, else 1.
    Reads one id list and no private file, so the ten-minute reader judge
    pulls the private store only when there is a request to answer
    (2026-12-14, Supabase's Disk IO warning: every run pulled all 17 MB)."""
    if not KEY:
        return 1
    with open(FILE, encoding="utf-8") as fh:
        seen = {r.get("row") for r in json.load(fh).get("requested", [])}
    rows_ = _req("/rest/v1/submissions?select=id&kind=eq.ambassador") or []
    new = [r["id"] for r in rows_ if r.get("id") not in seen]
    print(f"ambassador --open: {len(new)} request(s) not answered yet")
    return 0 if new else 1


def requests_scan(send):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ours
    try:
        from contributor_reply import mailcheck_ok
    except Exception:
        mailcheck_ok = None
    if not KEY:
        print("ambassador --requests: no SUPABASE_SERVICE_KEY, nothing read")
        return 0
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    requested = doc.setdefault("requested", [])
    seen_rows = {r.get("row") for r in requested}
    asked = {(people.ref(r["user_id"]), r["place_slug"]) for r in requested if r.get("user_id")}
    badged = {(e.get("user_id") and people.ref(e["user_id"]), e["place_slug"]) for e in doc.get("ambassadors", [])}
    rows_ = _req("/rest/v1/submissions?select=id,user_id,city,created_at"
                 "&kind=eq.ambassador&order=created_at.asc") or []
    n = 0
    anonymous = 0
    granted = 0
    for row in rows_:
        uid, rid = row.get("user_id"), row.get("id")
        if rid in seen_rows:
            continue
        # EVERY request is written down, not only the ones that get a mail
        # (Hidde, 2026-10-06: "How do we keep track of people requesting
        # this??"). A row with no account can only exist while the database
        # accepts anonymous posts, which is the door
        # supabase/postbox-needs-an-account.sql shuts; it is recorded as the
        # evidence it is and said out loud, never skipped in silence.
        if not uid:
            anonymous += 1
            print(f"request {rid} / {row.get('city')!r}: NO ACCOUNT. The postbox is open: "
                  "a stranger posted this with the publishable key alone. "
                  "Paste supabase/postbox-needs-an-account.sql.")
            requested.append({"row": rid, "user_id": None, "place_slug": _slug_for(row.get("city")),
                              "place_name": row.get("city"), "date": None, "note": "anonymous"})
            continue
        if ours.is_ours(uid):
            requested.append({"row": rid, "user_id": people.ref(uid), "place_slug": _slug_for(row.get("city")),
                              "place_name": row.get("city"), "date": None, "note": "ours"})
            continue
        slug = _slug_for(row.get("city"))
        if not slug:
            print(f"request {rid}: no published place called {row.get('city')!r}")
            continue
        if (people.ref(uid), slug) in asked or (people.ref(uid), slug) in badged:
            requested.append({"row": rid, "user_id": people.ref(uid), "place_slug": slug, "date": None, "note": "repeat"})
            continue
        # One person, one mail (Hidde, 2026-10-28, Miguel asked for five
        # places in seven minutes: "vales is from same as we already emaild").
        # A person we already sent the questions to is in that thread; a
        # second place is answered there, by hand, never by a second template
        # that the one-week rest would only delay.
        first = next((r for r in requested if r.get("user_id") == people.ref(uid) and r.get("date")), None)
        if first:
            requested.append({"row": rid, "user_id": people.ref(uid), "place_slug": slug,
                              "place_name": row.get("city"), "date": None,
                              "note": "same person as row %s; answered in that thread" % first["row"]})
            print(f"request {rid} / {slug}: same person as row {first['row']}, no second mail")
            if _grant_row(uid, slug):
                granted += 1
            continue
        place = place_name(slug)
        subject, body = request_mail(slug)
        if mailcheck_ok:
            ok, why = mailcheck_ok(body, app_user=True)
            if not ok:
                print(f"request {rid} / {slug}: held by mailcheck\n{why}")
                continue
        addr = _address(uid)
        creds = {k: os.environ.get(f"OUTREACH_{k}") for k in ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS", "FROM")}
        if not send or not addr or not all(creds.values()):
            why = "dry run" if not send else ("no address" if not addr else "no mail credentials")
            print(f"request {rid} {uid[:8]} / {slug} ({why}):\n  {subject}\n" + "\n".join("  " + l for l in body.splitlines()))
            continue
        if "burgmans.hidde" in creds["FROM"].lower():
            print("REFUSED: a reply would go out under a personal address")
            continue
        # ONE MAIL, ONCE (2026-12-06): seven request answers were doubled in
        # the send log, two routes reading an old copy of it.
        import sent_once
        seen = sent_once.check(addr, subject)
        if seen == "blind":
            print(f"request {rid} / {slug}: send log unreadable, nothing sent")
            continue
        if seen == "sent":
            print(f"request {rid} / {slug}: this mail went already (send log), recorded, not again")
            requested.append({"row": rid, "user_id": people.ref(uid), "place_slug": slug, "place_name": place,
                              "date": datetime.date.today().isoformat(), "note": "found in the send log"})
            asked.add((people.ref(uid), slug))
            # the run that sent it granted the badge; a lost push loses that too
            if _grant_row(uid, slug):
                granted += 1
            continue
        msg = EmailMessage()
        msg["From"], msg["To"], msg["Subject"] = creds["FROM"], addr, subject
        msg.set_content(body)
        try:
            # THE SAME DAY (Hidde, 2026-11-02, on New Orleans: "clicked and
            # applied so we need to send somethign automatically the same
            # day"). An answer to a request they just made is the exception
            # the one-week rest names (mailer.py), so a mail of ours in the
            # days before never holds it back.
            with mailer.connect(creds, timeout=60, kind=mailer.EXPECTED) as server:
                server.send_message(msg, recent_ok="answer to their own ambassador request")
        except Exception as e:
            print(f"request {rid} / {slug}: transport failed ({e.__class__.__name__})")
            continue
        requested.append({"row": rid, "user_id": people.ref(uid), "place_slug": slug, "place_name": place,
                          "date": datetime.date.today().isoformat()})
        # Into the one send log too, so every other route sees this mail and
        # waits its week (mailer.py, Hidde 2026-10-25). Until then the editor
        # mail was the one send no other script could see.
        sent_once.record({"date": datetime.date.today().isoformat(), "to": addr,
                          "outlet": "ambassador editor mail", "subject": subject,
                          "batch": "ambassador-request"})
        asked.add((people.ref(uid), slug))
        n += 1
        print(f"request {rid} / {slug}: editor mail sent")
        # THE ASK IS THE YES (Hidde, 2026-11-02, "Yes, both"): somebody who
        # pressed "become ambassador" gets the badge with our mail, as Local
        # Guides and komoot hand theirs out without waiting for a reply.
        if _grant_row(uid, slug):
            granted += 1
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    if granted:
        sync()
    print(f"ambassador --requests: {n} mail(s) sent")
    if anonymous:
        print(f"ambassador --requests: {anonymous} request(s) with NO ACCOUNT reached the "
              "table. The database is not refusing anonymous posts.")
    return 0


HEADS_UP_SUBJECT = "New on the {place} list"
# His own words (Hidde, 2026-12-20): one question about the new trees in place of
# the three chores that stood here (check the list, add or remove, photographs).
HEADS_UP_BODY = (
    "Hi,\n\n"
    "A heads-up, since you're {place} ambassador: {what} joined the {place} list since we last wrote.\n"
    "{links}\n\n"
    "{question}\n\n"
    "Just reply to this mail. The full list is here:\n{listlink}\n"
    "{appline}\n"
    "Thanks again for your support,\nHidde\nAncient Trees\n"
)


def heads_up_body(place, names, links, listlink, appline=""):
    """The whole mail, for one new tree or several (scripts/test_heads_up_mail.py)."""
    one = len(names) == 1
    return HEADS_UP_BODY.format(
        place=place, links=links, listlink=listlink, appline=appline,
        what=f"one new tree, {names[0]}, has" if one else f"{len(names)} new trees have",
        question=("What do you think of the new tree, is it worth the detour?" if one
                  else "What do you think of the new trees, are they worth the detour?"))


def _private_addresses():
    """Every address in the private outreach files the knock pulls
    (scripts/private_store.py), as {hmac: address}. Nothing here is written
    anywhere: it is read to find whom a hash on data/ambassadors.json means."""
    import glob as _g
    import re as _re
    found = {}
    if not KEY:
        return found
    pat = _re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", _re.I)

    def walk(v):
        if isinstance(v, str):
            if pat.match(v.strip()):
                found.setdefault(_hmac(v), v.strip())
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
    paths = _g.glob(os.path.join(ROOT, "data", "outreach-*.json")) + \
        [os.path.join(ROOT, "data", "research", "outreach-contacts.json")]
    for path in paths:
        try:
            with open(path, encoding="utf-8") as fh:
                walk(json.load(fh))
        except Exception:
            continue
    return found


def _person(e):
    """One key per person, never their id (the file is public). A mail
    ambassador who signed in has two rows; both give the same key."""
    uid = e.get("user_id") or e.get("linked_user_id")
    return people.ref(uid) if uid else "mail:" + str(e.get("display_name"))


def theirs(tree, person):
    """A tree with this person's own photograph is no news to them: they added
    it or stood there, and the congratulation or photo mail told them already
    (2026-12-28, 3 of 17 of these mails named the receiver's own tree)."""
    return person in {p.get("contributor_user_id") for p in [tree.get("photo") or {}, *(tree.get("photos") or [])]}


def note_new_trees(rec, live, ambassadors):
    """Write each new live tree down as owed to EVERY ambassador of the place.
    Until 2026-12-21 the place alone remembered what was told, so the first
    ambassador's mail used up the news for the second (Toronto). `trees` stays
    the place's baseline; `owed` is {person: [tree ids]} until their mail went.
    Somebody who joins later starts from the baseline."""
    fresh = [t for t in live if t not in set(rec.get("trees") or [])]
    owed = rec.setdefault("owed", {})
    here = {_person(e) for e in ambassadors}
    for who in list(owed):
        if who not in here:
            del owed[who]
    for who in sorted(here) if fresh else ():
        owed[who] = owed.get(who, []) + [t for t in fresh if t not in owed.get(who, [])]
    rec["trees"] = sorted(set(rec.get("trees") or []) | set(fresh))


def heads_up(send):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        from contributor_reply import mailcheck_ok
    except Exception:
        mailcheck_ok = None
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    told = doc.setdefault("told", {})
    private = None
    creds = {k: os.environ.get(f"OUTREACH_{k}") for k in ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS", "FROM")}
    sent_log_path = os.path.join(ROOT, "data", "outreach-sent.json")
    today = datetime.date.today().isoformat()
    n = 0
    done = set()
    for e in doc.get("ambassadors", []):
        slug, person = e["place_slug"], _person(e)
        if (slug, person) in done:
            continue
        done.add((slug, person))
        path = os.path.join(ROOT, "data", "cities", f"{slug}.json")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            city = json.load(fh)
        trees = {t["id"]: t.get("name") or t["id"] for t in city.get("trees") or [] if t.get("id")}
        place = city.get("city") or e.get("place_name") or slug
        rec = told.get(slug)
        if rec is None:
            # The baseline: what was on the list the day the heads-up began.
            # Nothing is mailed for it, these trees were there when they said yes.
            told[slug] = {"trees": sorted(trees), "since": today, "mailed": []}
            print(f"heads-up {slug}: baseline of {len(trees)} tree(s) recorded, nothing mailed")
            continue
        new = [tid for tid in trees if tid not in set(rec.get("trees") or [])]
        if not new and not (rec.get("owed") or {}).get(person):
            continue
        urls = _tree_urls()
        if any(tid not in urls for tid in new):
            print(f"heads-up {slug}: {sum(t not in urls for t in new)} new tree(s) not on the site yet, next knock")
        note_new_trees(rec, [tid for tid in new if tid in urls],
                       [x for x in doc["ambassadors"] if x["place_slug"] == slug])
        own = {t["id"] for t in city.get("trees") or [] if t.get("id") and theirs(t, person)}
        if own & set(rec["owed"].get(person, [])):
            rec["owed"][person] = [tid for tid in rec["owed"][person] if tid not in own]
            if not rec["owed"][person]:
                del rec["owed"][person]
        live = [tid for tid in rec["owed"].get(person, []) if tid in trees and tid in urls]
        if not live:
            continue
        who = e.get("display_name") or (e.get("user_id") or "?")[:8]
        names = [trees[t] for t in live]
        links = "\n".join(f"{trees[t]}: {BASE_URL}{urls[t]}" for t in live[:12])
        if len(live) > 12:
            links += f"\nand {len(live) - 12} more on the list"
        # Whom to write to: the account, or the hash against the private files.
        addr, has_app = None, bool(e.get("user_id") or e.get("linked_user_id"))
        if KEY:
            if has_app:
                addr = _address(e.get("user_id") or e.get("linked_user_id"))
            if not addr and e.get("address_hmac"):
                if private is None:
                    private = _private_addresses()
                for h in e["address_hmac"]:
                    if h in private:
                        addr = private[h]
                        break
        # No App Store line in any mail to a reader (Hidde, 2026-10-19).
        no_link, appline = True, ""
        body = heads_up_body(place, names, links, _list_link(slug), appline)
        subject = HEADS_UP_SUBJECT.format(place=place)
        if mailcheck_ok:
            # Somebody on mailcheck's own no-app list is judged as the person
            # already holding the app: the link is the one line they must not get.
            ok, why = mailcheck_ok(body, app_user=no_link)
            if not ok:
                print(f"heads-up {slug} / {who}: held by mailcheck\n{why}")
                continue
        if not send or not addr or not all(creds.values()):
            why = "dry run" if not send else ("no address resolves for this ambassador" if not addr else "no mail credentials")
            print(f"heads-up {slug} / {who} ({why}): {len(live)} new tree(s)\n  {subject}\n"
                  + "\n".join("  " + l for l in body.splitlines()))
            continue
        if "burgmans.hidde" in creds["FROM"].lower():
            print("REFUSED: a heads-up would go out under a personal address")
            continue
        msg = EmailMessage()
        msg["From"], msg["To"], msg["Subject"] = creds["FROM"], addr, subject
        msg.set_content(body)
        try:
            with mailer.connect(creds, timeout=60, kind=mailer.EXPECTED) as server:
                server.send_message(msg)
        except Exception as ex:
            print(f"heads-up {slug} / {who}: transport failed ({ex.__class__.__name__})")
            continue
        rec["owed"].pop(person, None)
        rec.setdefault("mailed", []).append({"date": today, "trees": live, "to": person})
        try:
            with open(sent_log_path, encoding="utf-8") as fh:
                log = json.load(fh)
            log.setdefault("sent", []).append({"date": today, "to": addr, "outlet": "ambassador heads-up",
                                               "subject": subject, "batch": "ambassador-heads-up"})
            with open(sent_log_path, "w", encoding="utf-8") as fh:
                json.dump(log, fh, indent=2, ensure_ascii=False)
                fh.write("\n")
        except Exception:
            pass
        n += 1
        print(f"heads-up {slug} / {who}: sent ({', '.join(names)[:70]})")
    with open(FILE, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"heads-up: {n} mail(s) sent")
    return 0


def asked_ledger():
    """Who asked to be an ambassador, from the file alone (no key needed).

    One line per request, in the order they came: the place, the account
    (ours and anonymous flagged), when the editor mail went, and whether the
    badge followed. Hidde, 2026-10-06: "How do we keep track of people
    requesting this??" The answer is this list; the digest counts the same
    rows in its own column.
    """
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ours
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    reqs = {r.get("row"): r for r in doc.get("requested", [])}
    badged = {(e.get("user_id") and people.ref(e["user_id"]), e["place_slug"]) for e in doc.get("ambassadors", [])}
    # With the key, the table itself: every row of kind 'ambassador', whether
    # or not a knock has recorded it yet, newest last, with where it was
    # pressed (the page path, or "app").
    live = []
    if KEY:
        live = _req("/rest/v1/submissions?select=id,created_at,city,user_id,page"
                    "&kind=eq.ambassador&order=created_at.asc") or []
        print(f"{len(live)} ambassador request(s) in the table")
    rows = {r["id"]: r for r in live}
    for rid in list(reqs):
        rows.setdefault(rid, {"id": rid})
    if not rows:
        print("no ambassador requests yet, in the table or on file")
        return 0
    for rid in sorted(rows, key=lambda k: str(rows[k].get("created_at") or "")):
        row, rec = rows[rid], reqs.get(rid, {})
        uid = row.get("user_id") if row.get("user_id") is not None else rec.get("user_id")
        place = row.get("city") or rec.get("place_name") or rec.get("place_slug") or "?"
        when = str(row.get("created_at") or "")[:16].replace("T", " ") or "(not in table)"
        where = row.get("page") or "?"
        if not uid:
            who = "NO ACCOUNT (postbox open)"
        elif ours.is_ours(uid):
            who = f"ours {uid[:8]}"
        else:
            who = uid[:8]
        slug = rec.get("place_slug") or _slug_for(place)
        state = ("badge granted" if (uid and people.ref(uid), slug) in badged
                 else f"editor mail sent {rec['date']}" if rec.get("date")
                 else rec.get("note") or ("recorded, not mailed" if rec else "not yet seen by a knock"))
        print(f"{when:<17} {place:<22} {where:<28} {who:<26} {state}")
    return 0


def listing():
    with open(FILE, encoding="utf-8") as fh:
        doc = json.load(fh)
    if not doc["ambassadors"]:
        print("no ambassadors yet (file synced", doc.get("synced"), ")")
    for e in doc["ambassadors"]:
        who = (e.get("user_id") or "no account")[:10]
        print(f"{who:<10}  {e['place_name']:<24} since {e['since']}  "
              f"{'named: ' + e['display_name'] if e.get('display_name') else 'badge only'}")


def dropped(since="2026-10-04"):
    """Seat taps that opened sign-in and were lost, before the intent travelled.

    Hidde, 2026-10-07: "do we have an idea of knowing if people requested
    it before this fix". Until 2026-10-07 a signed-out tap on the open seat
    opened the sign-in dialog and then FORGOT the request, so no row was
    ever written for it. What survives is the page beacon: `signin-open`
    with reason `feedback` on a CITY page path can only be the seat (the
    vote, the report and the pin pass the same reason on TREE pages; hearts
    pass `save`), and `signin-done` says whether anybody finished signing
    in afterwards. The beacon is cookieless and has no account, so this
    counts taps, never people, and a tap on the app's seat left nothing at
    all. Needs the key; the seat went live on 2026-10-04.
    """
    if not KEY:
        print("ambassador --dropped: no SUPABASE_SERVICE_KEY, nothing read")
        return 0
    cities = {f[:-5] for f in os.listdir(os.path.join(ROOT, "data", "cities")) if f.endswith(".json")}
    rows = _req("/rest/v1/events?select=created_at,name,detail,path"
                f"&name=in.(signin-open,signin-done)&created_at=gte.{since}T00:00:00Z"
                "&order=created_at.asc,id.asc") or []

    def city_of(path):
        parts = [p for p in (path or "").split("/") if p]
        if parts and len(parts[0]) == 2 and parts[0] != "ar":
            parts = parts[1:]
        return parts[0] if len(parts) == 1 and parts[0] in cities else None

    seat = [(r["created_at"][:10], city_of(r.get("path")), r.get("path"), r["created_at"][:19])
            for r in rows if r["name"] == "signin-open" and r.get("detail") == "feedback"
            and city_of(r.get("path"))]
    done = [(r["created_at"][:16], r.get("detail") or "direct") for r in rows if r["name"] == "signin-done"]
    opens = sum(1 for r in rows if r["name"] == "signin-open")
    print(f"since {since}: {opens} sign-in dialogs opened on the site, {len(done)} sign-ins finished")
    if not seat:
        print("no signed-out tap on an open seat is in the beacon (signin-open, feedback, on a city page)")
    else:
        print(f"{len(seat)} signed-out tap(s) on an open seat, each one dropped before 2026-10-07:")
        by = {}
        for day, city, path, _when in seat:
            by.setdefault((day, path), 0)
            by[(day, path)] += 1
        for (day, path), n in sorted(by.items()):
            print(f"  {day}  {path:<32} {n}")
        # Each tap by the minute, with whatever else the same page sent in the
        # ten minutes around it, so a tap can be told from a test: a reader
        # arrives, reads, taps the seat and maybe a heart; a test taps the
        # seat and leaves. Nothing here names a person, the beacon has none.
        print("each tap, with what else that page sent within ten minutes:")
        everything = _req(f"/rest/v1/events?select=created_at,name,detail,path&created_at=gte.{since}T00:00:00Z"
                          "&order=created_at.asc,id.asc") or []
        import datetime as _dt
        def _t(x):
            return _dt.datetime.fromisoformat(x[:19])
        for day, city, path, when in seat:
            t0 = _t(when)
            near = [e for e in everything if e.get("path") == path
                    and abs((_t(e["created_at"]) - t0).total_seconds()) <= 600
                    and not (e["name"] == "signin-open" and e["created_at"][:19] == when)]
            around = ", ".join(f"{e['name']}{'=' + e['detail'] if e.get('detail') else ''}@{e['created_at'][11:16]}" for e in near) or "nothing else"
            print(f"  {when.replace('T', ' ')}  {path:<20} {around}")
    if done:
        print("sign-ins finished in the window (reason):")
        for when, kind in done:
            print(f"  {when.replace('T', ' ')}  {kind}")
    print("A tap is not a person: the beacon is cookieless, and the app's seat left no trace at all.")
    return 0


def main(argv):
    if "--list" in argv or len(argv) == 1:
        return listing()
    if "--sync" in argv:
        return sync()
    if "--asked" in argv:
        return asked_ledger()
    if "--dropped" in argv:
        i = argv.index("--dropped")
        return dropped(argv[i + 1]) if len(argv) > i + 1 and argv[i + 1][:1] != "-" else dropped()
    if "--heads-up" in argv:
        return heads_up("--send" in argv)
    if "--open" in argv:
        return requests_open()
    if "--requests" in argv:
        return requests_scan("--send" in argv)
    if "--declined" in argv:
        i = argv.index("--declined")
        return declined(argv[i + 1], argv[i + 2], argv[i + 3])
    if "--invite-scan" in argv:
        return invite_scan("--send" in argv)
    if "--link-address" in argv:
        i = argv.index("--link-address")
        return link_address(argv[i + 1], argv[i + 2], argv[i + 3])
    if "--grant-named" in argv:
        i = argv.index("--grant-named")
        return grant_named(argv[i + 1], argv[i + 2])
    if "--welcome-missing" in argv:
        skip = argv[argv.index("--skip") + 1].split(",") if "--skip" in argv else ()
        return welcome_missing("--send" in argv, skip)
    if "--keep-ask-seed" in argv:
        skip = argv[argv.index("--skip") + 1].split(",") if "--skip" in argv else ()
        return keep_ask_seed(skip)
    if "--keep-ask" in argv:
        return keep_ask("--send" in argv)
    if "--keep" in argv:
        i = argv.index("--keep")
        return keep(argv[i + 1], argv[i + 2])
    if "--grant" in argv:
        i = argv.index("--grant")
        return grant(argv[i + 1], argv[i + 2], send="--send" in argv)
    if "--public" in argv:
        i = argv.index("--public")
        return set_public(argv[i + 1], argv[i + 2], argv[i + 3].lower() in ("yes", "true", "1"))
    if "--revoke" in argv:
        i = argv.index("--revoke")
        return revoke(argv[i + 1], argv[i + 2])
    print(__doc__)
    return 1


if __name__ == "__main__":
    code = main(sys.argv) or 0
    if any(a in sys.argv for a in ("--grant", "--declined", "--send")):
        import digest_state
        digest_state.changed("ambassadors")
    sys.exit(code)
