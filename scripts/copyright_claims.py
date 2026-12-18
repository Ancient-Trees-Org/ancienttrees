#!/usr/bin/env python3
"""Copyright notices: take the photograph down within a day, decide, and keep
the ledger that ends a repeat infringer's photographs.

Hidde, 2026-12-06, after a warning from a former story-platform founder about
photo-claim agencies ("timmer dit traject echt helemaal goed dicht"; "maar ga
dit allemaal doen!"). Every reference product has a notice route (AllTrails,
Tripadvisor, Google, iNaturalist; CONVENTIONS.md "A photograph somebody says is
theirs"), and EU hosting protection (DSA art. 6) holds only while a host acts
fast once it knows. So a notice is acted on before it is judged: the photograph
goes first, the decision follows.

A notice arrives through /contribute?kind=copyright (or the footer link on
every page) as a privacy-kind submission whose text starts "Copyright notice",
the kind the database takes without an account. A mailed notice is entered by
the session that reads it with --take-down and the word "mail".

    python3 scripts/copyright_claims.py --open
        notices with no claim yet (the reader judge's first step)
    python3 scripts/copyright_claims.py --take-down <submission id|mail> <photo url>
        every tree that shows the photograph loses it: the strip entry goes, a
        lead becomes `missing`; our copies are deleted, and for a reader's
        photograph the public shared-sightings copy and the feed's copies go too.
        Records the claim in data/copyright-claims.json.
    python3 scripts/copyright_claims.py --decide <claim id> upheld|rejected "why"
        upheld twice for one account: its code joins data/photos-withheld.json,
        so none of its photographs go on the site again (sightings_publish.py
        withheld(); preflight refuses one in a city file).
    python3 scripts/copyright_claims.py --restore <claim id>
        a rejected claim: the photograph goes back where it was.
    python3 scripts/copyright_claims.py --late
        lines for reader_backlog.py: a notice older than 24 hours with no
        claim, a claim undecided after 14 days.

The ledger is public (this repository is): it holds the photograph, the trees,
the account CODE (people.ref) and our own words, never the claimant's name,
address or words; those stay in Supabase.
"""
import datetime
import json
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "data", "copyright-claims.json")
WITHHELD = os.path.join(ROOT, "data", "photos-withheld.json")
CITIES = os.path.join(ROOT, "data", "cities")
SUPA = "https://caimvxiyrtifilimlkqw.supabase.co"
MARK = "Copyright notice"
TAKE_DOWN_HOURS = 24
DECIDE_DAYS = 14
REPEAT = 2  # upheld claims on one account before its photographs stop


def load(path, default):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return default


def save(path, doc):
    """Written in the file's own indentation, so a one-field change is a
    one-line diff (data/leads/_sightings.json uses 1, city files 2)."""
    indent = 2
    try:
        with open(path, encoding="utf-8") as fh:
            fh.readline()
            second = fh.readline()
        if second.strip():
            indent = len(second) - len(second.lstrip(" ")) or 2
    except OSError:
        pass
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=indent)
        fh.write("\n")


def ledger():
    return load(LEDGER, {"_note": "Copyright notices and what we did (scripts/copyright_claims.py). "
                                  "No claimant's name, address or words: those stay in Supabase.",
                         "claims": []})


def key():
    import inbox
    return inbox.load_key()


def call(path, k, method="GET", body=None):
    import supa_page  # a table read pages past Supabase's 1,000 cap
    if supa_page.wants_paging(path, method) and body is None:
        return supa_page.read_all(lambda p: call(p, k, method, body), path)
    h = {"apikey": k, "Authorization": "Bearer " + k, "Content-Type": "application/json"}
    req = urllib.request.Request(SUPA + path, method=method, headers=h,
                                 data=json.dumps(body).encode() if body is not None else None)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    return json.loads(raw) if raw else None


def notices(k):
    """Every privacy-kind row that is a copyright notice, oldest first."""
    rows = call("/rest/v1/submissions?select=id,created_at,why,location_hint,outcome"
                "&kind=eq.privacy&order=created_at.asc", k) or []
    return [r for r in rows if (r.get("why") or "").lstrip().startswith(MARK)]


def claimed_submissions(doc):
    return {str(c.get("submission")) for c in doc["claims"]}


def is_notice_text(why):
    return (why or "").lstrip().startswith(MARK)


def shots(t):
    """(where, index, block) for the lead and every strip photograph."""
    out = []
    if (t.get("photo") or {}).get("url"):
        out.append(("lead", None, t["photo"]))
    for i, x in enumerate(t.get("photos") or []):
        if (x or {}).get("url"):
            out.append(("strip", i, x))
    return out


def same(u1, u2):
    a = (u1 or "").split("?")[0].rstrip("/")
    b = (u2 or "").split("?")[0].rstrip("/")
    return bool(a) and (a == b or ("/photos/" in b and a.endswith("/" + b.rsplit("/", 1)[-1])))


def original(url, manifest=None):
    """The url a city file holds for what the claimant saw. A Commons photo
    is served from our own copy (/photos/<base>-<width>.jpg, data/photo-
    manifest.json), so a notice names our address, not the Commons one."""
    if "/photos/" not in (url or ""):
        return url
    name = url.split("?")[0].rsplit("/", 1)[-1]
    if manifest is None:
        manifest = load(os.path.join(ROOT, "data", "photo-manifest.json"), {"photos": {}})
    for orig, rec in (manifest.get("photos") or {}).items():
        if any(name == "%s-%s.jpg" % (rec.get("base"), w) for w in rec.get("widths") or []):
            return orig
    return url


def take_down(submission, url, today=None, k=None, cities=None, dry=False):
    """Remove the photograph from every tree that shows it. Returns the claim."""
    import glob
    cities = cities or CITIES
    today = today or datetime.date.today().isoformat()
    url = original(url)
    doc = ledger()
    removed, sightings, accounts = [], set(), set()
    for path in sorted(glob.glob(os.path.join(cities, "*.json"))):
        city = load(path, None)
        if not city:
            continue
        changed = False
        for t in city.get("trees") or []:
            for where, i, block in shots(t):
                if not same(block.get("url"), url):
                    continue
                removed.append({"city": os.path.basename(path)[:-5], "tree": t.get("id"),
                                "where": where, "block": block})
                if block.get("sighting_id"):
                    sightings.add(str(block["sighting_id"]))
                # Already a code in every city file (people.ref, qa's
                # check_no_reader_traces_in_the_repo), never the account id.
                if block.get("contributor_user_id"):
                    accounts.add(str(block["contributor_user_id"]))
                changed = True
            if changed:
                if t.get("photos"):
                    t["photos"] = [x for x in t["photos"] if not same((x or {}).get("url"), url)]
                    if not t["photos"]:
                        del t["photos"]
                if same((t.get("photo") or {}).get("url"), url):
                    why = ("we asked the sender whether they took it" if str(submission).startswith("own-")
                           else "after a copyright notice")
                    t["photo"] = {"url": "", "license": "", "attribution": "", "status": "missing",
                                  "note": "taken down %s, %s (data/copyright-claims.json)" % (today, why)}
        if changed and not dry:
            save(path, city)
    if not removed:
        raise SystemExit("no published tree shows %s: check the url (lead or strip)" % url)
    if not dry:
        import sightings_publish
        sightings_publish.drop_vendored(url)
        drop_own_files(url)
        mark_reader_leads(sightings)
        if sightings and k:
            drop_public_copies(sightings, k)
    claim = {
        "id": "cc-%03d" % (len(doc["claims"]) + 1),
        "submission": str(submission),
        "taken_down": today,
        "url": url,
        "trees": ["%s/%s" % (r["city"], r["tree"]) for r in removed],
        "removed": removed,
        "sightings": sorted(sightings),
        "accounts": sorted(accounts),
        "status": "down",
    }
    if not dry:
        doc["claims"].append(claim)
        save(LEDGER, doc)
    return claim


def drop_own_files(url, photos_dir=None):
    """Our own file and its 250 px card copy (qa check_every_own_photo_has_a_
    card_copy), which drop_vendored() leaves when the manifest lists the url
    without widths."""
    if "/photos/" not in (url or ""):
        return []
    photos_dir = photos_dir or os.path.join(ROOT, "site", "public", "photos")
    name = url.split("?")[0].rsplit("/", 1)[-1]
    stem, ext = os.path.splitext(name)
    gone = []
    for f in (name, stem + "-250" + ext):
        p = os.path.join(photos_dir, f)
        if os.path.exists(p):
            os.remove(p)
            gone.append(f)
    return gone


def mark_reader_leads(sightings, leads_path=None):
    """A reader's tree whose photograph came off says why on its lead, as
    preflight asks (`photo_unused`): it waits for their yes, or for the
    decision."""
    leads_path = leads_path or os.path.join(ROOT, "data", "leads", "_sightings.json")
    if not sightings or not os.path.exists(leads_path):
        return 0
    doc = load(leads_path, None)
    bases = {s[:36].lower() for s in sightings}
    n = 0
    for l in (doc or {}).get("leads") or []:
        if (l.get("sighting_id") or "").lower() in bases and not l.get("photo_unused"):
            l["photo_unused"] = "waits_for_their_yes"
            n += 1
    if n:
        save(leads_path, doc)
    return n


def drop_public_copies(sightings, k):
    """The shared-sightings copy (what the Feed's 'just shared' and anyone with
    the address reads) and the feed's own copies, hidden and deleted."""
    for sid in sightings:
        try:
            # A further photograph is "<sighting id>-extra-<n>" in the city
            # files (reader_extras.py): its file is extra_photos[n-1].
            base, extra = sid[:36], None
            if "-extra-" in sid:
                extra = int(sid.rsplit("-extra-", 1)[1])
            rows = call("/rest/v1/sightings?select=photo,extra_photos&id=eq.%s" % base, k) or []
            if extra:
                paths = [(r.get("extra_photos") or [])[extra - 1] for r in rows
                         if len(r.get("extra_photos") or []) >= extra]
            else:
                paths = [r["photo"] for r in rows if r.get("photo")]
            paths = [p for p in paths if p]
            if paths:
                call("/storage/v1/object/shared-sightings", k, "DELETE", {"prefixes": paths})
            # The Feed post shows the best frame of the send, so an extra can be
            # its picture (feed_publish.best_frame, 2026-12-18), and the bucket
            # can still hold a copy of a frame the post no longer shows.
            own = base.lower() + ("-x%d" % extra if extra else "") + ".jpg"
            call("/storage/v1/object/feed", k, "DELETE", {"prefixes": [own, "s/" + own, "mail/" + own]})
            feed = call("/rest/v1/feed?select=key,photo_url&key=eq.%s" % base.lower(), k) or []
            if extra:
                feed = [f for f in feed if urllib.parse.unquote(f.get("photo_url") or "").endswith("/" + own)]
            for f in feed:
                call("/rest/v1/feed?key=eq.%s" % urllib.parse.quote(f["key"]), k, "PATCH", {"hidden": True})
                u = f.get("photo_url") or ""
                mark = "/object/public/feed/"
                if mark in u:
                    name = urllib.parse.unquote(u.split(mark, 1)[1])
                    call("/storage/v1/object/feed", k, "DELETE", {"prefixes": [name, "s/" + name, "mail/" + name]})
            print("  %s: public copies down" % sid)
        except Exception as e:  # noqa: BLE001
            print("  %s: public copies NOT down (%s), do it by hand" % (sid, e))


def decide(claim_id, verdict, why, today=None):
    today = today or datetime.date.today().isoformat()
    doc = ledger()
    c = next((c for c in doc["claims"] if c["id"] == claim_id), None)
    if not c:
        raise SystemExit("no claim %s" % claim_id)
    c["status"] = verdict
    c["decided"] = today
    c["why"] = why
    save(LEDGER, doc)
    if verdict != "upheld":
        return []
    stopped = []
    w = load(WITHHELD, {"people": {}})
    for acct in c.get("accounts") or []:
        n = sum(1 for x in doc["claims"] if x.get("status") == "upheld" and acct in (x.get("accounts") or []))
        if n >= REPEAT and acct not in w["people"]:
            w["people"][acct] = {"since": today, "why": "%d upheld copyright claims (%s)" % (
                n, ", ".join(x["id"] for x in doc["claims"]
                             if x.get("status") == "upheld" and acct in (x.get("accounts") or [])))}
            stopped.append(acct)
    if stopped:
        save(WITHHELD, w)
    return stopped


def restore(claim_id):
    doc = ledger()
    c = next((c for c in doc["claims"] if c["id"] == claim_id), None)
    if not c or c.get("status") != "rejected":
        raise SystemExit("only a rejected claim is restored")
    for r in c["removed"]:
        path = os.path.join(CITIES, r["city"] + ".json")
        city = load(path, None)
        for t in city.get("trees") or []:
            if t.get("id") != r["tree"]:
                continue
            if r["where"] == "lead":
                t["photo"] = r["block"]
            else:
                t.setdefault("photos", []).append(r["block"])
        save(path, city)
    c["status"] = "restored"
    save(LEDGER, doc)
    print("restored %s; run vendor_photos.py so our copy comes back" % claim_id)


def late(rows, doc, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    out = []
    have = claimed_submissions(doc)
    for r in rows:
        if str(r["id"]) in have or r.get("outcome"):
            continue
        sent = datetime.datetime.fromisoformat(str(r["created_at"]).replace("Z", "+00:00"))
        if now - sent > datetime.timedelta(hours=TAKE_DOWN_HOURS):
            out.append("copyright notice %s waits %d h for its take-down"
                       % (r["id"], (now - sent).total_seconds() // 3600))
    for c in doc["claims"]:
        if c.get("status") == "down":
            d = datetime.date.fromisoformat(c["taken_down"])
            if (now.date() - d).days > DECIDE_DAYS:
                out.append("copyright claim %s undecided since %s" % (c["id"], c["taken_down"]))
    return out


def main(argv):
    if "--open" in argv:
        k = key()
        if not k:
            print("copyright_claims: no SUPABASE_SERVICE_KEY")
            return 1
        doc = ledger()
        have = claimed_submissions(doc)
        rows = [r for r in notices(k) if str(r["id"]) not in have and not r.get("outcome")]
        for r in rows:
            print("notice %s, %s\n  page: %s\n%s\n" % (r["id"], r["created_at"][:16],
                                                    r.get("location_hint") or "-", r.get("why")))
        print("%d copyright notice(s) open" % len(rows))
        return 0
    if "--take-down" in argv:
        i = argv.index("--take-down")
        sub, url = argv[i + 1], argv[i + 2]
        c = take_down(sub, url, k=key(), dry="--dry" in argv)
        print("%s: %s off %s" % (c["id"], url, ", ".join(c["trees"])))
        print("next: commit, push, dispatch a deploy; mail the sender from drafts/ "
              "(COPYRIGHT_CLAIMS.md, 'The mail to the sender')")
        return 0
    if "--decide" in argv:
        i = argv.index("--decide")
        stopped = decide(argv[i + 1], argv[i + 2], argv[i + 3])
        for a in stopped:
            print("REPEAT: %s's photographs no longer go on the site (data/photos-withheld.json)" % a)
        return 0
    if "--restore" in argv:
        restore(argv[argv.index("--restore") + 1])
        return 0
    if "--late" in argv:
        k = key()
        if not k:
            return 0
        for line in late(notices(k), ledger()):
            print(line)
        return 0
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
