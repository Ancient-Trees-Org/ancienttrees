#!/usr/bin/env python3
"""The newest DATA.md day entry as one local page, for the preview pane.

Hidde, 2026-10-14, on what the daily digest costs in a session: reading the
43,000-character entry and typing it back into chat was most of it. So a
session shows him the entry AS WRITTEN on a page (his own tables, his own
order, nothing reworded), and chat carries only what needs him: the two lines
this script prints.

    python3 scripts/show_digest.py        # build the page, print the top lines
    python3 scripts/show_digest.py --seen # after he has looked: everything on that page is seen
    (building a new page marks the previous one seen; --keep skips that, for a rebuild he has not looked at)

Written to out/digest/index.html and mirrored next to the inspect page, so the
same preview server shows both: `preview_start {name: "inspect"}`, then open
http://127.0.0.1:8766/digest.html. See inspect_readers.py's docstring for the
server (four lines; /private/tmp can be cleared on a reboot).
"""
import datetime
import glob
import hashlib
import html
import json
import os
import re
import statistics
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out", "digest")
# Inside the repo (gitignored), never /private/tmp, which macOS clears. Served
# always on 127.0.0.1:8766 by ~/Library/LaunchAgents/app.ancienttrees.preview.plist
# (scripts/preview_servers.py --install), so the links keep working.
PREVIEW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "preview")
WITHHELD = re.compile(r"^(\d+) chars, read it in the database$")


def readers_words(md, day):
    """Put a reader's own words where DATA.md says "read it in the database".

    Hidde, 2026-10-19, on "The Yew of Campo Santana | correction sent in |
    49 chars, read it in the database": "please also show me these things
    always with digest". DATA.md is public, so daily_digest.py withholds what
    a reader typed; this page is local, so it fetches the words and shows
    them. A row is matched on its day, tree, kind, account marker and length,
    the same fields daily_digest.readers_said() printed.
    """
    if "read it in the database" not in md:
        return md, 0, 0
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import inbox
    key = inbox.load_key()
    if not key:
        return md, 0, -1
    since = (datetime.date.fromisoformat(day) - datetime.timedelta(days=10)).isoformat()
    try:
        rows = inbox.get("/rest/v1/submissions?select=created_at,kind,city,tree,why,user_id"
                         "&created_at=gte.%s&order=created_at.asc"
                         % urllib.parse.quote(since + "T00:00:00"), key)
    except Exception as e:
        print("reader words: database unreadable (%s)" % str(e)[:60])
        return md, 0, -1
    found = {}
    for r in rows or []:
        why = (r.get("why") or "").strip()
        uid = r.get("user_id")
        who = hashlib.sha1(str(uid).encode()).hexdigest()[:4] if uid else "no acct"
        k = (str(r.get("created_at"))[5:10], (r.get("tree") or r.get("city") or "-")[:34],
             "%s sent in" % (r.get("kind") or "?"), len(why), who)
        found[k] = why
    out, shown, missing = [], 0, 0
    for line in md.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
        m = WITHHELD.match(cells[3]) if len(cells) >= 5 else None
        if m:
            words = found.get((cells[0], cells[1], cells[2], int(m.group(1)), cells[4]))
            if words is None:
                missing += 1
            else:
                cells[3] = "“%s”" % re.sub(r"\s+", " ", words).replace("|", "/")
                line = "| " + " | ".join(cells) + " |"
                shown += 1
        out.append(line)
    text = "\n".join(out)
    if shown:
        text = text.replace("structure only; the words stay in the database",
                            "their words fetched from the database for this page")
    return text, shown, missing


SEEN_AT = os.path.join(ROOT, "data", "digest-seen.json")


def last_seen():
    """When Hidde last looked at this page, as UTC ISO, or None.

    Hidde, 2026-10-25: "zorg dat ik vanaf nu elke dag bij de digest alles wat
    wordt ingestuurd zie". The page shows everything sent since he last
    looked, not since the digest's day, so a skipped morning hides nothing.
    `show_digest.py --seen` moves the mark to when the page he saw was built."""
    try:
        return json.load(open(SEEN_AT, encoding="utf-8")).get("seen_at")
    except Exception:
        return None


def tree_page(tree_id):
    """The live page of one of our trees, as a markdown link, so a reader's
    photograph in the table can be looked at (Hidde, 2026-10-26: "i also want
    to be able to see the photo")."""
    from sightings_publish import page_url
    cities = os.path.join(ROOT, "data", "cities")
    for f in sorted(os.listdir(cities)):
        if not f.endswith(".json"):
            continue
        for t in json.load(open(os.path.join(cities, f), encoding="utf-8")).get("trees", []):
            if t.get("id") == tree_id:
                return "[%s](%s)" % (t.get("name") or tree_id, page_url(
                    {"city_slug": f[:-5], "tree_id": tree_id, "tree_name": t.get("name") or ""}))
    return None


def photo_state(row, processed):
    """What happened to a reader's photograph, in plain words. The app's own
    status ("mine" means the reader collected the tree) read as if the photo
    were ours (Hidde, 2026-11-02: "can we change the word mine")."""
    outcome = (processed.get(row.get("id")) or {}).get("outcome")
    said = {"published": "on the page", "added": "on the page", "stripped": "on the page",
            "held": "held", "rejected": "not used"}.get(outcome, outcome or "waiting for a look")
    if row.get("status") == "mine":
        said = "tree collected; photo " + said
    return said


def tip_verdicts(rows):
    """{submission id: its status in plain words} from the judge's own rows
    (`tip:3360`, `lead:tip-3344`). A form tree keeps no outcome in the
    database, so on 2027-01-01 three settled trees still read "open"."""
    words = {"publish": "on the page", "lead": "kept as a lead", "hold": "held", "reject": "not used"}
    out = {}
    for j in rows:
        m = re.fullmatch(r"(?:lead:)?tip[:-](\d+)", str(j.get("id") or ""))
        if m and j.get("verdict") in words:
            out.setdefault(m.group(1), words[j["verdict"]])
    return out


def row_names(labels, key):
    """Each label as a name he can read: a tree's name for our id, and for a
    tree sent in the app, whose submission carries only the sighting's id, the
    name of the tree it became or else the name the reader gave. Any other
    label stays as it was."""
    import inbox
    names = {}
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        with open(path, encoding="utf-8") as fh:
            for t in json.load(fh).get("trees") or []:
                names[t.get("id")] = t.get("name") or t.get("id")
    ids = sorted({s.lower() for s in labels if re.fullmatch(r"[0-9A-Fa-f]{8}(-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}", s)})
    sent = {}
    for i in range(0, len(ids), 50):
        try:
            for r in inbox.get("/rest/v1/sightings?select=id,tree_id,name&id=in.(%s)" % ",".join(ids[i:i + 50]), key) or []:
                sent[r["id"].lower()] = names.get(r.get("tree_id")) or r.get("name")
        except Exception as e:
            print("show_digest: names of readers' trees unreadable (%s)" % str(e)[:60])
            break
    return [names.get(s) or sent.get(s.lower()) or ("A tree sent in the app" if s.lower() in ids else s)
            for s in labels]


def readers_in_full(day):
    """Everything a stranger sent since Hidde last looked (else since the
    digest's day), word for word.

    Hidde, 2026-10-25, after a Porto ambassador request reached the digest as
    "1 feedback report": "ik wil vanaf nu altijd exacte feedback berichten in
    mn daily digest net als tree inzendingen of notities, niet samenvatten,
    gewoon geheel aan me geven". DATA.md is public, so the words never go
    there; this page is local and fetches them. Submissions (every kind,
    votes included), notes on trees, and the note under a shared app
    photograph. Never a name or an address."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import inbox
    from daily_digest import is_ours, TEST_SUBMISSION_IDS
    key = inbox.load_key()
    if not key:
        return "**Everything readers sent, in full**: no database key on this Mac, nothing read."
    since_iso = last_seen() or (day + "T00:00:00")
    # At most a week back, so a look nobody marked with --seen does not keep
    # an App Store review on the page for weeks (Hidde, 2026-11-03: "hoe lang
    # blijven die erin staan? ... Doe je dat een week? Dat zou op zich oké
    # kunnen zijn").
    week = (datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%S")
    capped = since_iso < week
    if capped:
        since_iso = week
    day = (since_iso[:16].replace("T", " ") + (" UTC (a week back)" if capped else " UTC, when you last looked")
           if last_seen() else day)
    since = urllib.parse.quote(since_iso)
    rows = []
    try:
        processed = json.load(open(os.path.join(ROOT, "data", "sightings-processed.json"))).get("done", {})
    except (OSError, ValueError):
        processed = {}
    # A tree added in the app arrives twice: a submission whose `tree` is the
    # sighting's id, and the shared sighting itself with the same photo and
    # note. One row per tree (Hidde, 2026-11-10, the Préfargier cedars:
    # "why is this still showing up in the daily digest double").
    by_sighting = {}
    try:
        amb = json.load(open(os.path.join(ROOT, "data", "ambassadors.json"), encoding="utf-8"))
        answered_requests = {str(q.get("row")) for q in amb.get("requested", []) if q.get("row")}
    except (OSError, ValueError):
        answered_requests = set()
    try:
        fl = json.load(open(os.path.join(ROOT, "data", "feedback-ledger.json"), encoding="utf-8"))
        feedback_done = {k: {"handled": "handled", "bug": "bug filed"}[v["status"]]
                         for k, v in fl.get("rows", {}).items() if v.get("status") in ("handled", "bug")}
    except (OSError, ValueError):
        feedback_done = {}
    try:
        judged = tip_verdicts(json.load(open(os.path.join(ROOT, "data", "judgements.json"),
                                             encoding="utf-8")).get("judgements", []))
    except (OSError, ValueError):
        judged = {}
    try:
        subs = inbox.get("/rest/v1/submissions?select=id,created_at,kind,city,tree,page,why,"
                         "location_hint,girth_cm,photo,outcome,reply_text,user_id"
                         "&created_at=gte.%s&order=created_at.asc" % since, key) or []
        # Reports and moved pins live in tree_reports (supabase/tree-reports.sql),
        # a follow-up in the same row as its report; before that SQL is pasted
        # the table answers 404 and only submissions is read.
        import tree_reports
        for r in tree_reports.merged(subs, tree_reports.rows(lambda p: inbox.get(p, key), since_iso)):
            if r.get("_table") != "tree_reports" and r.get("id") in TEST_SUBMISSION_IDS:
                continue
            if is_ours(r.get("user_id")):
                continue
            # A reader's answer to our mail is read in the mailbox, never here
            # (Hidde, 2026-12-08: "Mijn mail lees ik gewoon apart").
            if str(r.get("page") or "").startswith("mail-reply:"):
                continue
            extra = []
            if r.get("location_hint"):
                extra.append("where: %s" % r["location_hint"])
            if r.get("girth_cm"):
                extra.append("girth: %s cm" % r["girth_cm"])
            if r.get("photo"):
                extra.append("with a photograph")
            if r.get("reply_text"):
                extra.append("our reply: “%s”" % r["reply_text"])
            label, status = r.get("tree") or r.get("city") or "-", r.get("outcome") or "open"
            # What our own ledgers already say, so a row the reader judge or
            # a sent reply settled does not read "open" (Hidde, 2026-12-04,
            # the Atlanta request badged at 01:41 and three answered mails).
            if status == "open" and str(r["id"]) in answered_requests:
                status = "badge and mail sent"
            elif status == "open" and str(r["id"]) in feedback_done:
                status = feedback_done[str(r["id"])]
            elif status == "open" and r.get("_table") != "tree_reports" and str(r["id"]) in judged:
                status = judged[str(r["id"])]
            sid = (r.get("tree") or "").lower()
            done = processed.get(sid) if sid else None
            if done:
                # The tree went live through its sighting: say where, not "open".
                status = photo_state({"id": sid}, processed)
                page = tree_page(done.get("tree_id")) if done.get("tree_id") else None
                label = done.get("tree_id") or label
                if page:
                    extra.append(page)
            if sid:
                by_sighting[sid] = len(rows)
            kind = ("report, %s" % r.get("reason") if r.get("_table") == "tree_reports"
                    else r.get("kind") or "?")
            rows.append((r["created_at"], "%s (#%s, %s)" % (kind, r["id"], r.get("page") or "web"),
                         label, r.get("why") or "", extra, status))
    except Exception as e:
        rows.append(("", "submissions", "-", "database unreadable (%s)" % str(e)[:60], [], ""))
    try:
        for r in inbox.get("/rest/v1/tree_notes?select=user_id,tree_id,body,hidden,created_at"
                           "&created_at=gte.%s&order=created_at.asc" % since, key) or []:
            if is_ours(r.get("user_id")):
                continue
            rows.append((r["created_at"], "note on a tree", r.get("tree_id") or "-", r.get("body") or "",
                         ["hidden"] if r.get("hidden") else [], "live"))
    except Exception as e:
        rows.append(("", "tree notes", "-", "database unreadable (%s)" % str(e)[:60], [], ""))
    try:
        # The app re-sends every sighting when it gets a session, which moves
        # updated_at with nothing changed (Tangier fig, 2026-10-27). Only a
        # sighting that is new, or whose content really changed since he saw
        # it, is shown (scripts/sighting_changes.py).
        import sighting_changes
        shown = sighting_changes.load()
        pending = {}
        for r in inbox.get("/rest/v1/sightings?select=*"
                           "&shared=eq.true&updated_at=gte.%s&order=updated_at.asc"
                           % since, key) or []:
            if is_ours(r.get("user_id")):
                continue
            state = sighting_changes.status(r, shown)
            if state == "same":
                continue
            pending[r["id"]] = sighting_changes.fingerprint(r)
            if r["id"].lower() in by_sighting and state == "new":
                continue  # the submission row above already is this tree
            page = tree_page(r["tree_id"]) if r.get("tree_id") else None
            rows.append((r["updated_at"], "%s photograph" % sighting_changes.surface(r) + (" (changed since you saw it)" if state == "changed" else ""),
                         r.get("tree_id") or r.get("name") or "-",
                         r.get("note") or "", [page] if page else [], photo_state(r, processed)))
        with open(os.path.join(OUT, "sightings-pending.json"), "w", encoding="utf-8") as fh:
            json.dump(pending, fh)
    except Exception as e:
        rows.append(("", "reader photographs", "-", "database unreadable (%s)" % str(e)[:60], [], ""))
    try:
        # Written App Store reviews (Hidde, 2026-10-29: "zou je die ook mee
        # willen nemen in de daily als die er is"). The nickname stays out.
        import asc_reviews
        for r in asc_reviews.reviews(since_iso[:19]):
            stars = "%s of 5 stars" % r["rating"] if r.get("rating") else ""
            words = ("%s. %s" % (r["title"], r["body"])) if r["title"] else r["body"]
            rows.append((r["date"], "App Store review (%s)" % r["territory"], "the app",
                         words, [stars] if stars else [], "public on the App Store"))
    except BaseException as e:  # asc_auth raises SystemExit without its keys
        rows.append(("", "App Store reviews", "-", "unreadable (%s)" % str(e)[:60], [], ""))
    try:
        # The Plus question, idea and "something else" text word for word
        # (Hidde, 2026-11-15: "staan al die plus opmerkingen ook automatisch
        # in de daily digest", then "Ja, toevoegen"). Until then the digest
        # only counted them and pointed at plus_answers.py, so a typed idea
        # never reached him whole. plus_answers holds no account, so there is
        # nothing to filter as ours.
        import ours
        from plus_answers import LABELS as PLUS_LABELS
        for r in inbox.get("/rest/v1/plus_answers?select=created_at,surface,city,opened_from,choices,idea,other_text"
                           "&created_at=gte.%s&order=created_at.asc" % since, key) or []:
            idea, other = (r.get("idea") or "").strip(), (r.get("other_text") or "").strip()
            if ours.is_robot_words(idea, other):
                continue
            words = " / ".join(w for w in (idea, ("something else: " + other) if other else "") if w)
            picked = [PLUS_LABELS.get(c, "something else" if c == "other" else c) for c in (r.get("choices") or [])]
            extra = ["picked: " + ", ".join(picked)] if picked else []
            rows.append((r["created_at"], "Plus answer (%s, from %s)" % (r.get("surface") or "?", r.get("opened_from") or "?"),
                         r.get("city") or "-", words, extra, "an answer, no reply needed"))
    except Exception as e:
        rows.append(("", "Plus answers", "-", "database unreadable (%s)" % str(e)[:60], [], ""))
    rows = [r[:2] + (n,) + r[3:] for r, n in zip(rows, row_names([r[2] for r in rows], key))]
    head ="**Everything readers sent since %s, in full** (word for word; names and addresses left out)" % day
    if not rows:
        return head + "\n\nNothing."
    out = [head, "", "| When (UTC) | What | Tree or place | Their words, in full | Also | Status |",
           "|---|---|---|---|---|---|"]
    for when, what, where, words, extra, status in sorted(rows, key=lambda r: r[0]):
        cell = lambda s: re.sub(r"\s+", " ", str(s)).replace("|", "/")
        out.append("| %s | %s | %s | %s | %s | %s |" % (
            cell(when[:16].replace("T", " ")), cell(what), cell(where),
            "“%s”" % cell(words) if words.strip() else "(nothing typed)",
            cell("; ".join(extra)) or "-", cell(status)))
    return "\n".join(out)


def newest_entry():
    txt = open(os.path.join(ROOT, "DATA.md"), encoding="utf-8").read()
    m = re.search(r"^## \d{4}-\d{2}-\d{2} \(previous UTC day\)$", txt, flags=re.M)
    if not m:
        return None, ""
    nxt = txt.find("\n## ", m.end())
    return m.group(0)[3:], txt[m.end():nxt if nxt != -1 else len(txt)]


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*([^*]+)\*(?![*\w])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" target="_blank">\1</a>', s)
    return s


def render(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre>%s</pre>" % html.escape("\n".join(lines[i + 1:j])))
            i = j + 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
            body = [r for r in rows[1:] if not re.match(r"^\|[\s:|-]+\|?$", r)]
            t = ["<table><thead><tr>%s</tr></thead><tbody>" % "".join(
                "<th>%s</th>" % inline(c) for c in cells(rows[0]))]
            for r in body:
                t.append("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in cells(r)))
            out.append("".join(t) + "</tbody></table>")
            continue
        if re.match(r"^\s*- ", line):
            items = []
            while i < len(lines) and re.match(r"^\s*- ", lines[i]):
                items.append("<li>%s</li>" % inline(re.sub(r"^\s*- ", "", lines[i])))
                i += 1
            out.append("<ul>%s</ul>" % "".join(items))
            continue
        if line.strip():
            out.append("<p>%s</p>" % inline(line))
        i += 1
    return "\n".join(out)


PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Daily digest %(day)s</title><style>
body{font:15px/1.5 -apple-system,system-ui,sans-serif;max-width:1100px;margin:0 auto;padding:16px;color:#1d2a1f;background:#fbfbf8}
h1{font-size:22px;margin:8px 0 16px}p{margin:10px 0}strong{color:#22301f}
table{border-collapse:collapse;margin:8px 0 16px;font-size:13.5px;display:block;overflow-x:auto;max-width:100%%}
th,td{border-bottom:1px solid #e3e3dc;padding:5px 9px;text-align:left;vertical-align:top}
th{background:#eef0e8;position:sticky;top:0}td:first-child,th{white-space:nowrap}code,pre{font:12.5px ui-monospace,Menlo,monospace;background:#f0f1ec;border-radius:4px}
code{padding:1px 4px}pre{padding:10px;overflow-x:auto}a{color:#3d6b35}ul{padding-left:20px}
h2{font-size:17px;margin:28px 0 8px;padding-top:12px;border-top:1px solid #e3e3dc}
h3{font-size:13px;margin:18px 0 4px;color:#5d6457;font-weight:600;text-transform:uppercase;letter-spacing:.04em}
.days{table-layout:fixed;width:660px;max-width:100%%}.days td:first-child,.days th:first-child{width:190px}.days td:last-child,.days th:last-child{width:64px}
.rows{max-width:640px;margin:24px 0;border-top:1px solid #e3e3dc}
.row{display:block;border-bottom:1px solid #e3e3dc;color:inherit;text-decoration:none}
.row>summary,.row.link,div.row{display:flex;align-items:center;gap:10px;padding:11px 4px;cursor:pointer;list-style:none}
.row>summary::-webkit-details-marker{display:none}.row span{flex:1}.row b{font-weight:600}
.row i{font-style:normal;color:#8a8f84;width:12px;transition:transform .15s}.row[open]>summary i{transform:rotate(90deg)}
.row>div{padding:0 4px 12px}
.days td:nth-child(n+2):nth-child(-n+7),.days th:nth-child(n+2):nth-child(-n+7){color:#a3a89c}
.days td:nth-child(8){font-weight:600}.odd{color:#a5481f;font-weight:600}.muted{color:#5d6457;font-weight:400;font-size:13px}.note{border-top:1px solid #ecebe4;padding:8px 0}.note p{margin:2px 0}
[hidden]{display:none!important}#dd-wait{margin:80px auto;max-width:460px;text-align:center;font-size:17px;color:#5d6457}
</style></head><body><p id="dd-wait">Checking that the digest is up to date.</p><div id="dd" hidden><h1>Daily digest %(day)s <span class="muted">updated %(at)s</span></h1>
%(body)s</div>%(lock)s</body></html>"""


# The slow parts, fetched side by side while the rest of the page is made
# (2026-12-22: one after another a build took minutes, and he looked at the
# old page meanwhile). job() hands out the result, or computes it.
JOBS = {}


def start_jobs(jobs):
    from concurrent.futures import ThreadPoolExecutor
    pool = ThreadPoolExecutor(len(jobs))
    for name, fn in jobs.items():
        JOBS[name] = pool.submit(fn)
    pool.shutdown(wait=False)


def job(name, fn):
    return JOBS[name].result() if name in JOBS else fn()


OPEN_ROW = re.compile(r"^\| feedback (\S+) \| ([^|]*) \| (.*) \|$")


def person_words(text):
    """What the person typed, without the quoted mail and logo under it."""
    text = re.split(r"\n\s*_{8,}|\nFrom: |\nOn [^\n]{0,120}wrote:|\n>", "\n" + (text or ""))[0]
    text = re.sub(r"\[cid:[^\]]*\]", "", text)
    return re.sub(r"\s+", " ", text).strip().replace("|", "/")


def open_with_words(section, found):
    """The "Open for you" rows with the person's own words first and our note
    after them. Hidde, 2026-12-22, on a row that carried only our summary: "i
    dont understand this please give actual feedback". found: {row id: row}.
    Local page only: DATA.md is public and keeps the summary."""
    out = []
    for line in section.splitlines():
        m = OPEN_ROW.match(line)
        if m:
            row = found.get(m.group(1)) or {}
            about = row.get("tree") or row.get("city") or "feedback %s" % m.group(1)
            words = person_words(row.get("why"))
            line = "| %s | %s | %s |" % (about.replace("|", "/"),
                                         "“%s”" % words if words else "words not found (feedback %s)" % m.group(1),
                                         m.group(3))
        elif re.match(r"^\| report", line):
            c = [x.strip() for x in line.strip("|").split("|")]
            line = "| %s | %s | %s |" % (c[0], c[2] if len(c) > 2 else "", c[1])
        out.append(line)
    return "\n".join(out).replace("| What | Why it waits | Summary |", "| About | What they wrote | Our note |")


def open_for_you_now(today):
    """That block computed now, so a row he answered yesterday is gone."""
    import daily_digest
    import feedback
    import inbox
    key = inbox.load_key()
    if key:
        os.environ.setdefault("SUPABASE_SERVICE_KEY", key)  # the reports are read with it
    section = daily_digest.open_for_you_section(today, cost_line=False)
    ids = [rid for rid, _v in feedback.for_hidde()]
    found = {}
    nums = [i for i in ids if i.isdigit()]
    if nums and key:
        for row in inbox.get("/rest/v1/submissions?select=id,tree,city,why&id=in.(%s)" % ",".join(nums), key) or []:
            found[str(row["id"])] = row
    if key and any(i.startswith("plus:") for i in ids):
        found.update({row["id"]: row for row in feedback.plus_ideas(key)})
    return open_with_words(section, found)


def fresh_answers(md):
    """The two blocks his answers empty, computed now instead of read from the
    morning's entry. An answer given in a session (`judgement.py --feedback`)
    should take the tree off the page that day, not the next morning (Hidde,
    2026-11-03, on the Paris trees: "volgens mij hebben ze die gisteren allemaal
    behandeld ... die mogen dan gewoon weg hier")."""
    try:
        import daily_digest
        seen = last_seen()
        blocks = {"**Trees readers sent, for you to inspect": daily_digest.reader_trees_to_inspect(
                      datetime.date.today()),
                  # The seven days computed now, so a rule changed since the
                  # morning's entry shows today (2026-12-08: Feedback is the
                  # app's button only, mail never counts).
                  "**Day by day": job(
                      "days", lambda: daily_digest.day_by_day_section(datetime.date.today())),
                  # Only what the runs left since his last look (2026-12-08).
                  "**Waiting for you": daily_digest.waiting_for_you_section(
                      datetime.date.today(), since=seen[:10] if seen else None),
                  "**What was sent in, and what we decided": "\n".join(daily_digest.judgement_lines()).strip(),
                  "**Open for you": open_for_you_now(datetime.date.today())}
    except Exception as e:
        print("fresh answers: kept the morning's blocks (%s)" % str(e)[:90])
        return md
    for head, new in blocks.items():
        start = md.find(head)
        if start < 0:
            continue
        end = md.find("\n\n**", start + len(head))
        end = len(md) if end < 0 else end
        md = md[:start] + new + md[end:]
    return md


def plus_words(md):
    """Every typed Plus answer, word for word, right under the Plus table.

    Hidde, 2026-11-17: "people who say something else with plus can you write
    out those from now on". Since 11-15 the words sat in the long readers-in-
    full table among everything else; here they stand where he reads the
    counts. Local page only: DATA.md is public and never carries them. All
    answers, newest first, while there are few; plus_answers holds no account.
    """
    start = md.find("**Plus question**")
    if start < 0:
        return md
    end = md.find("\n\n**", start + 1)
    end = len(md) if end < 0 else end
    try:
        import inbox
        import ours
        from plus_answers import LABELS as PLUS_LABELS
        key = inbox.load_key()
        rows = inbox.get("/rest/v1/plus_answers?select=created_at,surface,city,choices,idea,other_text"
                         "&order=created_at.desc", key) or []
    except Exception as e:
        return md[:end] + "\n\n**What they wrote**: unreadable (%s)" % str(e)[:60] + md[end:]
    lines = []
    for r in rows:
        idea, other = (r.get("idea") or "").strip(), (r.get("other_text") or "").strip()
        if not (idea or other) or ours.is_robot_words(idea, other):
            continue
        where = " ".join(w for w in (r.get("surface") or "", r.get("city") or "") if w)
        said = []
        if other:
            said.append("Something else: “%s”" % re.sub(r"\s+", " ", other))
        if idea:
            said.append("Idea: “%s”" % re.sub(r"\s+", " ", idea))
        lines.append("| %s | %s | %s |" % ((r.get("created_at") or "")[:10], where or "-",
                                            " / ".join(said).replace("|", "/")))
    if not lines:
        return md
    block = ("**What they wrote** (every typed Plus answer, word for word, newest first)\n\n"
             "| Day | Where | Their words |\n|---|---|---|\n" + "\n".join(lines))
    return md[:end] + "\n\n" + block + md[end:]


QUALITY_MARK = "QUALITYLINEGOESHERE"


def quality_placeholder(md):
    """Take the morning's quality block out and leave a marker where it
    stood (under his numbers), so the page can draw real lights computed now.
    An entry from before the line existed gets the marker under the numbers."""
    start = md.find("**Quality**")
    if start >= 0:
        end = md.find("\n\n**", start + 1)
        end = len(md) if end < 0 else end
        return md[:start] + QUALITY_MARK + md[end:]
    head = md.find("**The numbers that matter**")
    if head < 0:
        return QUALITY_MARK + "\n\n" + md
    end = md.find("\n\n**", head + 1)
    end = len(md) if end < 0 else end
    return md[:end] + "\n\n" + QUALITY_MARK + md[end:]


STAR_MARK = "NORTHSTARGOESHERE"


def north_star_html(today):
    """The north star as stat tiles with a 30-day line each, read DAY BY DAY
    (Hidde, 2026-12-08: "ik ben geïnteresseerder in dagelijkse analyse dan in
    wekelijkse, omdat ik er dagelijks op zit"; the tiles of 2026-11-12 compared
    weeks). Each tile: the number now, what yesterday added, what the last
    seven days added, and the line of the last 30 days.

    Stat-tile contract (dataviz skill): label, value, signed delta against a
    named period, and the trend. One series per tile, so one hue: the brand's
    moss. Each daily point carries a native tooltip with its date and value,
    and the numbers are written out, so nothing is read from colour alone.
    Local page only: DATA.md keeps the one-line version.

    The fourth tile is the ambassadors (Hidde, same day: "new ambassadors,
    belangrijk, zou je misschien als north star kunnen toevoegen"), with the
    names of yesterday's new ones under it."""
    import daily_digest
    days = daily_digest.contributors(today)
    if not days:
        return None
    # Point k counts everything before the start of that day, so the point for
    # `today` holds the digest's whole day; the last point is NOW (Hidde,
    # 2026-11-14: "dit is gewoon de digest van vandaag").
    dates = [today - datetime.timedelta(days=k) for k in range(29, -1, -1)]
    cuts = [d.isoformat() for d in dates] + ["9999-12-31"]
    yday = today - datetime.timedelta(days=1)

    def series(nth):
        return [sum(1 for d in days.values() if len(d) > nth and d[nth] < c) for c in cuts]

    def spark(vals, label):
        W, H, P = 220, 48, 6
        lo, hi = min(vals), max(vals)
        span = max(hi - lo, 1)
        xs = [P + i * (W - 2 * P) / (len(vals) - 1) for i in range(len(vals))]
        ys = [H - P - (v - lo) * (H - 2 * P) / span for v in vals]
        pts = " ".join("%.1f,%.1f" % p for p in zip(xs, ys))
        names = [(d - datetime.timedelta(days=1)).strftime("%d %b") for d in dates] + ["now"]
        dots = "".join(
            '<circle cx="%.1f" cy="%.1f" r="%d" fill="#4A6B2A" stroke="#fff" stroke-width="1.5">'
            '<title>%s: %d by %s</title></circle>'
            % (x, y, 4 if i == len(vals) - 1 else 2, label, v, n)
            for i, (x, y, v, n) in enumerate(zip(xs, ys, vals, names)))
        return ('<svg viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s over 30 days: %s">'
                '<polyline points="%s" fill="none" stroke="#4A6B2A" stroke-width="2" '
                'stroke-linejoin="round" stroke-linecap="round"/>%s</svg>'
                % (W, H, W, H, html.escape(label), ", ".join(map(str, vals)), pts, dots))

    def tile(label, vals, note="", yesterday=None):
        # vals[-2] is through yesterday, vals[-3] through the day before.
        y, w = vals[-2] - vals[-3], vals[-2] - vals[-9]
        # yesterday: this tile's own lines in place of "+N yesterday".
        d = "".join('<span class="ns-delta%s">+%d %s</span>' % (" up" if n > 0 else "", n, words)
                    for n, words in (yesterday or [(y, "yesterday")]))
        d += '<span class="ns-delta">+%d in 7 days</span>' % w
        return ('<div class="ns-tile"><div class="ns-label">%s</div>'
                '<div class="ns-value">%d</div>%s%s%s'
                '<div class="ns-axis"><span>%s</span><span>now</span></div></div>'
                % (html.escape(label), vals[-1], d,
                   '<span class="ns-note">%s</span>' % html.escape(note) if note else "",
                   spark(vals, label),
                   (dates[0] - datetime.timedelta(days=1)).strftime("%d %b")))

    def photo_tile():
        # Trees with a photograph only we have (Hidde, 2026-11-30), the count
        # Google's return rests on. daily_digest.own_photo_trees.
        try:
            op = daily_digest.own_photo_trees()
        except Exception:  # noqa: BLE001
            return ""
        vals = [sum(1 for d in op["days"] if d < c) for c in cuts]
        # Named UGC, with its share of all trees (Hidde, 2026-12-09: "noem
        # UGC en kun je er bij zetten hoeveel % van totaal bomen dat hebben").
        share = ("%.1f%% of all %s trees" % (100.0 * vals[-1] / op["total"], format(op["total"], ","))
                 if op.get("total") else "")
        return tile("Trees with a UGC photo", vals, share)

    def ambassador_tile():
        try:
            amb = json.load(open(os.path.join(ROOT, "data", "ambassadors.json"),
                                 encoding="utf-8")).get("ambassadors") or []
        except Exception:  # noqa: BLE001
            return ""
        # People, not places (Hidde, 2026-12-10: "gaat het meer om de persoon
        # dan de plaatsen"): one person with four places, held once under the
        # account and once under the mail grant linked to it, counted 8 times.
        person = daily_digest.ambassador_person
        first = {p: day for day, p in daily_digest.new_ambassador_days({"ambassadors": amb})}
        places, names = {}, {}
        for a in amb:
            p, s = person(a), a.get("since") or ""
            if s == yday.isoformat():
                pl = a.get("place_name") or a.get("place_slug")
                if pl and pl not in places.setdefault(p, []):
                    places[p].append(pl)
                if a.get("public") and a.get("display_name"):
                    names[p] = a["display_name"]
        vals = [sum(1 for s in first.values() if s < c) for c in cuts]
        new = ["%s (%s)" % (names.get(p, "a reader"), ", ".join(pl))
               for p, pl in places.items() if first.get(p) == yday.isoformat()]
        return tile("Ambassadors", vals, ("New yesterday: " + "; ".join(new)) if new else "")

    def account_tile():
        import inbox
        # Every account a stranger opened and used, the count of the Today
        # line (Hidde, 2026-12-17: "kun je hier ook ergens altijd het totaal
        # aantal accounts noemen"). Unreadable is said, never left out: he
        # asked for it to be there always.
        try:
            users = daily_digest._auth_users(inbox.load_key())
            made = [u.get("created_at") or "" for u in users
                    if daily_digest.is_counted_account(u)]
            if not made:
                raise ValueError("no accounts came back")
        except Exception as e:  # noqa: BLE001
            return ('<div class="ns-tile"><div class="ns-label">Accounts</div>'
                    '<span class="ns-note">could not be read (%s)</span></div>'
                    % html.escape(str(e)[:60]))
        return tile("Accounts", [sum(1 for d in made if d < c) for c in cuts])

    def active_yesterday():
        # New and returning together (Hidde, 2026-12-10: "maar 3 mensen die
        # hebben gepost ... of waren er veel mensen die al hadden gepost?"):
        # the tile's total counts first uploads only. Two short lines, his
        # wording (Hidde, 2026-12-22: "+10 people uploading, +2 for the first
        # time"), in place of "+2 yesterday" and a sentence under it.
        day = cuts[-3]
        on = [d for d in days.values() if day in d]
        fresh = sum(1 for d in on if d[0] == day)
        return [(len(on), "person uploading" if len(on) == 1 else "people uploading"),
                (fresh, "for the first time")]

    style = ('<style>.ns{display:flex;gap:10px;flex-wrap:nowrap;margin:6px 0 22px}'
             '.ns-tile{background:#fff;border:1px solid #ecebe4;border-radius:14px;padding:12px 14px 8px;flex:1 1 0;min-width:0}'
             '.ns-label{font-size:13px;line-height:18px;color:#5d6457;min-height:36px}'
             '.ns-value{font-size:40px;font-weight:600;line-height:1.1;margin:2px 0;color:#1f2a17}'
             '.ns-delta{display:block;font-size:13px;line-height:18px;color:#5d6457}.ns-delta.up{color:#4A6B2A;font-weight:600}'
             '.ns-note{display:block;font-size:12px;line-height:16px;color:#5d6457;margin-top:4px}'
             '.ns-tile svg{display:block;margin-top:8px;width:100%;height:auto}'
             '.ns-axis{display:flex;justify-content:space-between;font-size:11px;color:#5d6457;margin-top:2px}</style>')
    return (style + '<div class="ns">' + account_tile()
            + tile("People who uploaded a tree or photo", series(0), yesterday=active_yesterday())
            + tile("... and did it on more than one day", series(1)) + photo_tile()
            + ambassador_tile() + "</div>")


def quality_html():
    """The lights computed now (Hidde, 2026-11-04). When that fails, one line
    saying so, never an empty space where the line should be."""
    try:
        import quality
        return quality.html(job("quality", quality.assess), full=True)
    except Exception as e:
        return "<p><strong>Quality</strong>: could not be drawn (%s)</p>" % html.escape(str(e)[:90])


def mark_seen(auto=False):
    """What he looked at is seen, and nothing else (Hidde, 2026-12-15).

    auto: a new page is being built. Only pages that were really on his screen
    count (scripts/looked.py); a page nobody opened marks nothing, so a reader's
    tree or photograph on it comes back. This replaces "the last page built
    without --keep counts as seen", which had hidden 36 photographs nobody had loaded.

    --seen: he said he has seen it, so the page he last opened counts with the
    photographs it counted; without an opening on record, the last page built
    for him (a --keep build only when there is no other)."""
    import looked
    prev = last_seen() or ""
    fresh = [p for p in looked.pages() if p["built_at"] > prev]
    opened = looked.opened_pages()
    picked = [p for p in fresh if looked.number(p["built_at"]) in opened]
    if not auto and not picked:
        picked = ([p for p in fresh if not p.get("kept")] or fresh)[-1:]
        if not picked:
            print("show_digest: no page newer than the last look; nothing marked")
            return 0 if looked.pages() else 1
    if not picked:
        return 0
    with open(SEEN_AT, "w", encoding="utf-8") as fh:
        json.dump({"_note": "When Hidde last looked at the digest page (scripts/looked.py, show_digest.py --seen). "
                            "The page shows everything readers sent after this.",
                   "seen_at": picked[-1]["built_at"]}, fh, indent=1)
    # Every app sighting those pages showed is now seen in that form, oldest
    # page first so the newest form he saw is the one kept.
    import sighting_changes
    shown = sighting_changes.load()
    for p in picked:
        shown.update(p.get("sightings") or {})
    sighting_changes.save(shown)
    if not auto:
        import reader_photos
        reader_photos.mark(picked[-1].get("photos") or [])
    print("show_digest: seen up to %s UTC" % picked[-1]["built_at"])
    return 0


# THE PAGE'S ORDER (Hidde, 2026-12-08: "zoals je hoort gaat 80% langs me heen
# op deze manier", then "less is more ... nummers, en doorklikken"). DATA.md
# keeps every block, for the runs that read it. His page: the north star, the
# seven days as a table, then one list of a label and a number per line, each
# opening its block (compose). A block nobody placed goes under "Everything
# else", so nothing vanishes unseen.
PLACES = (("**URGENT", "urgent"), ("**Where did they come from", "press"), ("**Press and mentions", "press"),
          ("**Ambassador requests", "amb"), ("**Open for you", "open"),
          ("**Trees readers sent, for you to inspect", "inspect"), ("**Waiting for you", "waiting"),
          ("**Day by day", "days"), ("**Searched yesterday", "searched"), ("**App crashes", "crashes"),
          ("**Everything readers sent", "readers"), ("**Readers' photographs", "readers"),
          ("**Plus question", "plus"), ("**What they wrote", "plus"), ("**Fixed since", "fixed"),
          ("**Where trees are opened in the app", "opened"), ("**Search**", "google"),
          ("**What Bing shows", "bing"))
# Gone from his page (2026-12-08): the summary line, the week against the week
# before and the return table ("haal allemaal maar weg"), the one-line north
# star and the ambassador line (both in the tiles now), what readers gave
# (photographs on their own trees read "not live yet"), the verdict table
# (the inspect page carries what he decides), and the night run's half.
DROPPED = (QUALITY_MARK, "**Today:", "**North star:", "**The numbers that matter", "**Return per week",
           "**New ambassadors yesterday", "**What readers gave us", "**What was sent in",
           STAR_MARK)


def blocks(md):
    """The entry cut into its blocks, each starting at a bold heading (or a
    marker). Everything below the night run's rule is left out."""
    md = md.split("\n---\n", 1)[0]
    # A heading straight under a list (Bing under Google's top queries) is
    # still its own block.
    md = re.sub(r"\n(\*\*[A-Z])", r"\n\n\1", md)
    out = []
    for para in re.split(r"\n\s*\n", md.strip()):
        if para.startswith("**") or para.strip() in (QUALITY_MARK, STAR_MARK) or not out:
            out.append(para)
        else:
            out[-1] += "\n\n" + para
    return out


def _rows(text, cols):
    """(day, values) for the complete days of a markdown day table."""
    got, started = [], False
    for line in text.splitlines():
        if started and not line.startswith("|"):
            break  # the first table only
        started = started or line.startswith("|")
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or not re.match(r"^\d{2}-\d{2}$", cells[0]):
            continue
        try:
            got.append((cells[0], [int(cells[i]) for i in cols]))
        except (ValueError, IndexError):
            continue
    return got


def anomaly(text, cols, names):
    """One plain line: does the newest complete day stand out from the days
    before it? (Hidde, 2026-12-08, on Google and Bing: "openklikbaar ... maar
    ik zou wel aangeven als jij er een anomaly in ziet"). Odd means under half
    or over double a normal earlier day, on a base of 20 or more (5 flagged
    Google for 6 clicks against 12, noise; Hidde 2026-12-09: "you said to look
    at google but nothing is happening"). A normal day is the median: a three-
    day peak of 644 and 700 impressions pulled the average up and made the
    ordinary 39 after it read as a fall (2026-12-22). The words stand in the
    row itself (same day: "better you say to look at google why")."""
    rows = _rows(text, cols)
    if len(rows) < 4:
        return None, "too few days to judge"
    day, last = rows[-1]
    odd = []
    for i, name in enumerate(names):
        before = [v[i] for _, v in rows[:-1]]
        normal = statistics.median(before)
        if normal >= 20 and (last[i] < normal / 2 or last[i] > normal * 2):
            m, d = day.split("-")
            odd.append("%s %s: %d on %d %s, normally about %.0f" % (
                name, "down" if last[i] < normal else "up", last[i], int(d),
                datetime.date(2000, int(m), 1).strftime("%b"), normal))
    if odd:
        return True, "; ".join(odd)
    return False, "nothing out of the ordinary (newest full day %s)" % day


def _n(pattern, text, default=0):
    m = re.search(pattern, text or "")
    return int(m.group(1)) if m else default


def _row(label, value, inner=None, href=None, odd=False):
    """One line of the list: a label and a number; a click opens the rest."""
    val = '<b class="%s">%s</b>' % ("odd" if odd else "", html.escape(str(value)))
    head = '<span>%s</span>%s' % (html.escape(label), val)
    if href:
        return '<a class="row link" href="%s" target="_blank">%s<i>›</i></a>' % (href, head)
    if inner:
        return '<details class="row"><summary>%s<i>›</i></summary><div>%s</div></details>' % (head, inner)
    return '<div class="row">%s<i></i></div>' % head


def _table_only(block):
    """A block's first table, without its heading or footnotes."""
    lines = [ln for ln in block.splitlines() if ln.startswith("|")]
    return render("\n".join(lines)) if lines else render(block)


def _day_tables(block):
    """The seven days as one small table per stage (Arriving, Using, Giving,
    Telling us; daily_digest.DAY_GROUPS), each under its own heading (Hidde,
    2026-12-14, "Yes, split it"). An entry written before the split has no
    stage lines and shows as the one table it was."""
    parts, title, rows = [], None, []

    def flush():
        if rows:
            table = render("\n".join(rows)).replace("<table>", '<table class="days">', 1)
            parts.append(("<h3>%s</h3>" % html.escape(title) if title else "") + table)

    for ln in block.splitlines():
        m = re.match(r"^\*([^*].*?)\*$", ln.strip())
        if m:
            flush()
            title, rows = m.group(1), []
        elif ln.startswith("|"):
            # Visitors are the website's (Google Analytics); Hidde 2026-12-15: "cookie yes mag weg".
            rows.append(re.sub(r"^\| Visitors \|", "| Web visitors |", ln))
    flush()
    return "".join(parts)


def night_mails():
    """The replies the Mac's morning package drafted (out/night/<day>/mail.md),
    on the page he opens (Hidde, 2026-12-08: "we hadden afgesproken dat je
    mails zou klaarzetten daar heb ik niks van gemerkt"; they sat only in
    mail.md and morning.html). A draft whose file is gone was sent or dropped."""
    import sent_drafts
    night = os.path.join(ROOT, "out", "night")
    try:
        days = sorted(d for d in os.listdir(night) if os.path.isfile(os.path.join(night, d, "mail.md")))
    except OSError:
        return []
    if not days:
        return []
    with open(os.path.join(night, days[-1], "mail.md"), encoding="utf-8") as fh:
        text = fh.read()
    got = []
    # And what a session drafted today: three replies written at eleven stood
    # nowhere on the page (2026-12-29, "volgens mij zijn er meer emails").
    import glob
    fresh = sorted(os.path.relpath(p, ROOT) for p in glob.glob(
        os.path.join(ROOT, "drafts", "reply-*-%s.md" % datetime.date.today().isoformat())))
    for path in dict.fromkeys(re.findall(r"Draft: (drafts/[\w./-]+\.md)", text) + fresh):
        full = os.path.join(ROOT, path)
        if not os.path.isfile(full):
            continue
        # Sent since the morning's overview was written (2026-12-22, a reply
        # that stood under "ready for you" an hour after it had gone).
        if sent_drafts.marked_sent(full) or sent_drafts.status_of(path) == "sent":
            continue
        with open(full, encoding="utf-8") as fh:
            draft = fh.read()
        note, _, mail = draft.partition("\n---\n")
        if not mail:
            note, mail = "", draft
        title = note.split("\n", 1)[0].strip()
        note = "\n".join(ln for ln in note.split("\n")[1:] if ln.strip() and not ln.startswith("audience:"))
        got.append((title or path, note.strip(), mail.strip(), path))
    return got


def _mails_html(mails):
    parts = []
    for title, note, mail, path in mails:
        # One mail per line, a click opens it (Hidde, 2026-12-08: "kun je die
        # emails ook openklikbaar maken").
        parts.append('<details style="border-top:1px solid #eee;padding:8px 0"><summary style="cursor:pointer;'
                     'font-weight:600">%s</summary>%s<pre style="white-space:pre-wrap;font:inherit;background:#f4f1ea;'
                     'padding:10px 12px;border-radius:8px">%s</pre><p style="color:#888">%s</p></details>'
                     % (html.escape(title), render(note) if note else "", html.escape(mail), html.escape(path)))
    return "".join(parts)


def mailed_photos_row():
    """Every photo or photo link people mailed, per file (scripts/mail_photos.py;
    Hidde, 2026-12-11: "ik heb graag dat ik elke ochtend in dd dingen bijwerk
    zodat we dan rond zijn"). The number is what has no outcome yet; inside,
    those files and the `waiting` rows, each with what we still have to ask."""
    import mail_photos
    got = mail_photos.received()
    items = mail_photos.load()["items"]
    open_ = [(k, r) for k, r in got.items() if k not in items]
    waiting = [(k, items[k], got.get(k)) for k in items if items[k]["outcome"] == "waiting"]
    parts = []
    if open_:
        parts.append("<p><b>No outcome yet</b></p><ul>%s</ul>" % "".join(
            "<li>%s (%s, %.0fh)</li>" % (html.escape(r["paths"][0].split("/")[0]), r["kind"], r["age_h"])
            for _k, r in open_))
    people = {}
    if waiting:
        # One line per person: what we still have to ask them (a file and its
        # link are the same question, so they fold together).
        for _k, row, r in waiting:
            who = (r or {}).get("from") or ((r or {}).get("paths") or ["?"])[0].split("/")[0]
            who = who.replace("unionridge", "unionridgecemetery").replace("cemeterycemetery", "cemetery")
            whys = people.setdefault(who, [])
            short = row.get("why", "").split(":")[0].split(";")[0].strip()
            if short and short not in whys:
                whys.append(short)
        parts.append("<p><b>Waiting on an answer</b></p><ul>%s</ul>" % "".join(
            "<li>%s: %s</li>" % (html.escape(w), html.escape("; ".join(y))) for w, y in people.items()))
    value = "%d open, waiting on %d %s" % (len(open_), len(people), "person" if len(people) == 1 else "people")
    return _row("Mailed photos", value, inner="".join(parts) or None, odd=bool(open_))


def tree_notes_html(last_look):
    """Readers' notes on trees, written out, newest first, for one openable
    row (Hidde, 2026-12-09: "kun je een section in de dd maken thats openable
    that has the notes added to trees written out"). Since he last looked, at
    most a week back; ours left out. Returns (count, html)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import glob
    import inbox
    from daily_digest import is_ours
    key = inbox.load_key()
    if not key:
        return "?", "<p>no database key on this Mac</p>"
    # The whole week, the ones after his last look marked new (Hidde,
    # 2026-12-15: "why 0 notes on trees while there are notes on tres": the
    # row counted only notes since his last look and said 0 beside 13).
    week = (datetime.datetime.now(datetime.timezone.utc)
            - datetime.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%S")
    since = last_look or week
    rows = [r for r in inbox.get("/rest/v1/tree_notes?select=user_id,tree_id,body,hidden,created_at"
                                 "&created_at=gte.%s&order=created_at.desc" % urllib.parse.quote(week), key) or []
            if not is_ours(r.get("user_id"))]
    names = {}
    for path in glob.glob(os.path.join(ROOT, "data", "cities", "*.json")):
        try:
            doc = json.load(open(path, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        place = doc.get("city") or os.path.basename(path)[:-5]
        for t in doc.get("trees") or []:
            names[t.get("id")] = "%s, %s" % (t.get("name") or t.get("id"), place)
    # A tree taken off the map keeps its name here, never its bare id.
    try:
        titles = json.load(open(os.path.join(ROOT, "data", "tree-titles.json"), encoding="utf-8"))
    except (OSError, ValueError):
        titles = {}
    for r in rows:
        tid = r.get("tree_id")
        if tid not in names and (titles.get(tid) or {}).get("en"):
            names[tid] = "%s (no longer on the map)" % titles[tid]["en"]
    if not rows:
        return 0, None
    out = []
    new = 0
    for r in rows:
        tree = names.get(r.get("tree_id")) or r.get("tree_id") or "?"
        fresh = r["created_at"][:19] > since[:19]
        new += fresh
        out.append('<div class="note"><p><b>%s</b> <span class="muted">%s%s%s</span></p><p>%s</p></div>'
                   % (html.escape(tree), html.escape(r["created_at"][:16].replace("T", " ")),
                      " · new" if fresh else "", " · hidden" if r.get("hidden") else "",
                      html.escape(r.get("body") or "").replace("\n", "<br>")))
    return "%d this week, %d new" % (len(rows), new), "".join(out)


def _play_review(why):
    """(stars, words) out of the Play Console alert mail filed as a submission:
    the star line and the review text, without Google's wrapping."""
    lines = [ln.strip() for ln in (why or "").splitlines()]
    stars, words, on = "", [], False
    for ln in lines:
        # A review: "New review on <date>", then the star line. Beta
        # feedback has no stars: "New beta feedback on <date>".
        if not on and re.match(r"^New (review|beta feedback) on ", ln):
            on = True
            if "beta" in ln:
                stars = "beta feedback"
            continue
        if on and not words and re.match(r"^[★☆]{1,5}$", ln):
            stars = ln
            continue
        if not on and re.match(r"^[★☆]{1,5}$", ln):
            stars, on = ln, True
            continue
        if on:
            if ln.startswith("Reply") or ln.startswith("<http"):
                break
            words.append(ln)
    text = " ".join(w for w in words if w).strip()
    return stars, text or (why or "").strip()


def feedback_html(last_look):
    """Feedback, like the Using and Giving blocks: App Store reviews, Play
    reviews and what people typed into the app's feedback button, each counted
    and every message written out in full (Hidde, 2026-12-15: "ik zou graag
    willen dat de feedback berichten uitgesplitst staan app of play review
    altijd volledig tonen in die categorie ... mail hoeft niet mee als
    feedback die behandel ik apart"). The last seven days, newest first, the
    ones after his last look marked new. Mail replies never come in here."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import inbox
    import daily_digest as dd
    week = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=7))
    since = (last_look or week.strftime("%Y-%m-%dT%H:%M:%S"))[:19]
    groups = [("App Store reviews", []), ("Play Store reviews", []), ("Written feedback in the app", [])]
    try:
        import asc_reviews
        for r in asc_reviews.reviews(week.date().isoformat()):
            groups[0][1].append((r["date"][:16].replace("T", " "), "★" * int(r.get("rating") or 0),
                                 " ".join(x for x in (r.get("title"), r.get("body")) if x),
                                 r.get("territory") or ""))
    except Exception as e:  # noqa: BLE001
        groups[0][1].append(("", "", "App Store reviews could not be read (%s)" % str(e)[:80], ""))
    key = inbox.load_key()
    if key:
        rows = inbox.get("/rest/v1/submissions?select=id,user_id,why,page,created_at&kind=eq.feedback"
                         "&page=in.(%s,%s)&created_at=gte.%s&order=created_at.desc"
                         % (dd.PLAY_REVIEW_PAGE, dd.FEEDBACK_BUTTON_PAGE,
                            urllib.parse.quote(week.strftime("%Y-%m-%dT%H:%M:%S"))), key) or []
        for r in rows:
            if r.get("id") in dd.TEST_SUBMISSION_IDS or dd.is_ours(r.get("user_id")) or dd.is_mail(r):
                continue
            when = r["created_at"][:16].replace("T", " ")
            if r.get("page") == dd.PLAY_REVIEW_PAGE:
                stars, text = _play_review(r.get("why"))
                groups[1][1].append((when, stars, text, "#%s" % r.get("id")))
            elif not dd.is_vote(r):
                groups[2][1].append((when, "", (r.get("why") or "").strip(), "#%s" % r.get("id")))
    else:
        groups[2][1].append(("", "", "no database key on this Mac", ""))
    parts, total, fresh_total = [], 0, 0
    for title, items in groups:
        new = sum(1 for it in items if it[0] and it[0].replace(" ", "T") > since[:16])
        total += sum(1 for it in items if it[0])
        fresh_total += new
        parts.append('<div class="fb"><p class="fb-head"><b>%s</b> %d%s</p>' % (
            html.escape(title), len(items), (" &middot; %d new" % new) if new else ""))
        for when, stars, text, extra in items:
            fresh = when and when.replace(" ", "T") > since[:16]
            parts.append('<div class="note"><p><span class="muted">%s%s%s%s</span></p><p>%s</p></div>' % (
                html.escape(when), (" &middot; " + stars) if stars else "",
                (" &middot; " + html.escape(extra)) if extra else "", " &middot; new" if fresh else "",
                html.escape(text).replace("\n", "<br>")))
        parts.append("</div>")
    # One line that opens, like every other row (Hidde, 2026-12-15: "maak het
    # feedback kopje ook openklikbaar").
    return ('<style>.fb{margin:6px 0 14px}.fb-head{margin:10px 0 4px}</style><div class="rows">%s</div>' % _row(
        "Feedback, last 7 days", "%d%s" % (total, (", %d new" % fresh_total) if fresh_total else ""),
        inner="".join(parts)))


def compose(md, star_html, last_look):
    """His page (Hidde, 2026-12-08, on the first rebuild: "less is more, ik heb
    fucking overload ... ik wil alleen essentiële tekst zien, en dan nummers,
    en doorklikken als ik meer nodig heb"). The north star, the seven days as a
    table, then one list: a label and a number per line, each opening its
    block. No sentence of explanation anywhere on the face of the page."""
    found, rest = {}, []
    for b in blocks(md):
        head = b.split("\n", 1)[0]
        if any(head.startswith(p) for p in DROPPED):
            continue
        key = next((k for p, k in PLACES if head.startswith(p)), None)
        if key:
            found.setdefault(key, []).append(b)
        else:
            rest.append(b)
    get = lambda k: "\n\n".join(found.get(k, []))

    out = []
    if star_html:
        out.append(star_html)
    if found.get("days"):
        # Yesterday stands out; the six days before it in light grey (Hidde,
        # 2026-12-08). Columns: label, six days, yesterday, the total.
        out.append("<h2>Last 7 days</h2>" + _day_tables(get("days")))
    try:
        out.append(feedback_html(last_look))
    except Exception as e:  # noqa: BLE001
        out.append("<h3>Feedback</h3><p>could not be read (%s)</p>" % html.escape(str(e)[:120]))

    rows = []
    if found.get("urgent"):
        rows.append('<p class="odd">%s</p>' % inline(get("urgent").split("\n")[0].replace("**", "")))
    rows.append(_row("Trees to inspect", _n(r"\((\d+) you have not looked at", get("inspect")),
                     href="http://127.0.0.1:8766/"))
    # Photographs neither judge can settle, with the pictures (Hidde,
    # 2026-12-18: "use me if you cant figure it out - put them in the dd").
    try:
        import ask_hidde
        n_q, q_inner = ask_hidde.digest_html()
        if n_q:
            rows.append(_row("Photos I can't settle", n_q, inner=q_inner, odd=True))
    except Exception as e:  # noqa: BLE001
        rows.append(_row("Photos I can't settle", "?", inner="<p>%s</p>" % html.escape(str(e)[:120])))
    o = get("open")
    rows.append(_row("Open for you", _n(r"Open for you\*\* \((\d+);", o), inner=_table_only(o) if "|" in o else None))
    try:
        mails = night_mails()
        rows.append(_row("Mails ready for you", len(mails), inner=_mails_html(mails) if mails else None,
                         odd=bool(mails)))
    except Exception as e:  # noqa: BLE001
        rows.append(_row("Mails ready for you", "?", inner="<p>%s</p>" % html.escape(str(e)[:120])))
    # A good mail Google put in spam (Hidde, 2026-12-23: "een goede mail in mijn
    # spam ... Kan je dit verbeteren?"). Only when there is one, or when we
    # could not look.
    try:
        import spam_mail
        part = spam_mail.digest_part(last_look)
        if part:
            rows.append(_row("Mail in your spam", part[0], inner=part[1], odd=part[2]))
    except Exception as e:  # noqa: BLE001
        rows.append(_row("Mail in your spam", "could not look", inner="<p>%s</p>" % html.escape(str(e)[:120]), odd=True))
    # The press machine (Hidde, 2026-12-11: "make this a habit machine not
    # randomly"): lists the night task made, what went, LinkedIn due, the score.
    # The press map and its LinkedIn list open from here, with today's numbers
    # (Hidde, 2026-12-24: "kun je deze perskaart integreren in de dd").
    try:
        import press_map
        d = job("pressmap", press_map.write)
        now_li = sum(1 for m in d["markets"] if m["status"] != "archief"
                     for p in m["linkedin"] if p["when"] == "nu")
        rows.append(_row("Press map", "%d mailed, %d ready" % (
            sum(m["mailed"] for m in d["markets"]), sum(m["ready"] for m in d["markets"])),
            href="http://127.0.0.1:8766/press.html"))
        rows.append(_row("LinkedIn to send", now_li, href="http://127.0.0.1:8766/press.html#linkedin"))
    except Exception as e:  # noqa: BLE001
        rows.append(_row("Press map", "?", inner="<p>%s</p>" % html.escape(str(e)[:120])))
    try:
        import press_markets
        for label, value, inner, odd in press_markets.digest_parts():
            rows.append(_row(label, value, inner=inner, odd=odd))
    except Exception as e:  # noqa: BLE001
        rows.append(_row("Press machine", "?", inner="<p>%s</p>" % html.escape(str(e)[:120])))
    try:
        rows.append(mailed_photos_row())
    except Exception as e:  # noqa: BLE001
        rows.append(_row("Mailed photos", "?", inner="<p>%s</p>" % html.escape(str(e)[:120])))
    # Who asked to be taken off this week, put on do_not_contact by the inbox
    # read (scripts/opt_out.py; Hidde, 2026-12-14, "Yes, build 1"). Only when
    # there is one; each line says how to undo it.
    try:
        import opt_out
        offs = opt_out.recent()
        if offs:
            rows.append(_row("Taken off our list", "%d this week" % len(offs), inner="<ul>%s</ul>" % "".join(
                "<li>%s, &ldquo;%s&rdquo;, %s%s</li>" % (
                    html.escape(r["address"]), html.escape(r["phrase"]), r["added"],
                    " (undone)" if r.get("undone") else
                    " &middot; undo: <code>python3 scripts/opt_out.py --undo %s</code>" % html.escape(r["address"]))
                for r in offs)))
    except Exception as e:  # noqa: BLE001
        rows.append(_row("Taken off our list", "?", inner="<p>%s</p>" % html.escape(str(e)[:120])))
    if found.get("amb"):
        a = get("amb")
        rows.append(_row("Ambassador requests", _n(r"\((\d+) ", a), inner=render(a), odd=True))
    w = get("waiting")
    nw = sum(1 for ln in w.splitlines() if ln.startswith("- "))
    rows.append(_row("Waiting for you", nw, inner=render("\n".join(
        ln for ln in w.splitlines() if ln.startswith("- "))) if nw else None))
    p = get("press")
    if "Where did they come from" in p:
        # A spike our own mail caused is no press (Hidde, 2026-12-15: "and you
        # say press 3 new? but wasnt it just the android mailing?").
        lines = [ln for ln in p.splitlines() if ln.startswith("- ")]
        ours = sum(1 for ln in lines if "our own" in ln.lower())
        press = len(lines) - ours
        rows.append(_row("Press", ("%d new" % press) if press else
                         "nothing new (%d spike%s from our own mail)" % (ours, "" if ours == 1 else "s"),
                         inner=render(p), odd=bool(press)))
    else:
        rows.append(_row("Press and mentions", "nothing new"))
    try:
        n_notes, notes_inner = tree_notes_html(last_look)
        rows.append(_row("Notes on trees", n_notes, inner=notes_inner))
    except Exception as e:  # noqa: BLE001
        rows.append(_row("Notes on trees", "?", inner="<p>%s</p>" % html.escape(str(e)[:120])))
    rd = get("readers")
    rows.append(_row("New reader photographs", _n(r"have not seen: (\d+)", rd),
                     href="http://127.0.0.1:8766/photos.html"))
    full = "\n\n".join(b for b in found.get("readers", []) if b.startswith("**Everything readers sent"))
    rows.append(_row("Readers sent since you looked", sum(1 for ln in full.splitlines() if ln.startswith("| 20")),
                     inner=_table_only(full) if full else None))
    # Quality goes to the top when a light is not green (CLAUDE.md's digest
    # order puts it right under his numbers; on 12-14 "build failure on main"
    # for iOS and Android sat at the bottom of the page).
    try:
        import quality
        q = job("quality", quality.assess)
        qrow = _row("Quality", "", inner=quality_html()).replace(
            '<b class=""></b>', '<b>%s</b>' % quality.lights(q), 1)
        bad = any(quality.overall(q, p) in ("red", "amber", "orange", "yellow") for p in quality.PLATFORMS)
    except Exception:  # noqa: BLE001
        qrow, bad = _row("Quality", "?", inner=quality_html()), True
    rows.insert(1 if found.get("urgent") else 0, qrow) if bad else rows.append(qrow)
    # Computed now, not read from the stored entry, so a crash that no longer
    # rings leaves the page at once (Hidde, 2026-12-10).
    try:
        import daily_digest
        c = daily_digest.app_crashes_section() or ""
    except Exception:  # noqa: BLE001
        c = get("crashes")
    if c:
        rows.append(_row("App crashes without a fix", c.count("no code fix"), inner=_table_only(c),
                         odd=c.count("no code fix") > 0))
    s = get("searched")
    if s:
        terms = re.sub(r"\s*\(\d+ times?\)", "", s.split(":**", 1)[-1]).strip(" .").split(", ")
        rows.append(_row("Searched yesterday", ", ".join(terms[:3]), inner=render(s)))
    for key, label, cols, names in (("google", "Google", (1, 2), ("clicks", "impressions")),
                                    ("bing", "Bing", (2, 1), ("clicks", "impressions"))):
        if found.get(key):
            odd, why = anomaly(get(key), cols, names)
            rows.append(_row(label, why if odd else "normal", inner=render(get(key)), odd=bool(odd)))
    pl = get("plus")
    if pl:
        m = re.search(r"\((\d+) answers, (\d+) new", pl)
        rows.append(_row("Plus answers", "%s (%s new)" % m.groups() if m else "?", inner=render(pl)))
    f = get("fixed")
    if f:
        rows.append(_row("Fixed", _n(r"Fixed since [^:]*: (\d+)", f), inner=_table_only(f)))
    # Where trees are opened changes slowly: Mondays only (2026-12-15 review).
    if found.get("opened") and datetime.date.today().weekday() == 0:
        rows.append(_row("Where in the app trees are opened", "", inner=render(get("opened"))))
    if rest:
        rows.append(_row("Everything else", len(rest), inner=render("\n\n".join(rest))))
    out.append('<div class="rows">%s</div>' % "".join(rows))
    return "\n".join(out)


def own_key():
    """The database key from its own file, never one a caller left behind. A
    mail run starts this build with the mail settings loaded, and those held a
    dead key: twice on 2026-12-31 the page lost its numbers after a mail went."""
    import inbox
    if os.path.exists(inbox.ENV_FILE):
        os.environ.pop("SUPABASE_SERVICE_KEY", None)
        key = inbox.load_key()
        if key:
            os.environ["SUPABASE_SERVICE_KEY"] = key


def main():
    if "--seen" in sys.argv:
        return mark_seen()
    own_key()
    os.makedirs(OUT, exist_ok=True)
    import digest_state
    import subprocess
    os.environ["DIGEST_BUILDING"] = "1"
    digest_state.sync()
    # What a mail has answered since the night is not "Open for you" any more.
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "feedback.py"), "--replied"],
                   capture_output=True, timeout=120)
    # The list behind "Trees to inspect", built with the page and never apart:
    # the page once said 1 while the list it opens was empty (2026-12-29).
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "inspect_readers.py")],
                   capture_output=True, timeout=300)
    token = digest_state.begin()
    # A page he opened counts as seen once a new one is built, so what he
    # already read or discussed never comes back (Hidde, 2026-11-19); a page
    # he never opened does not (2026-12-15, mark_seen). --keep marks nothing:
    # a rebuild of the page he is reading now.
    keep = "--keep" in sys.argv
    if not keep:
        mark_seen(auto=True)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    for name in ("sightings-pending.json",):  # never an earlier build's list
        if os.path.exists(os.path.join(OUT, name)):
            os.remove(os.path.join(OUT, name))
    head, md = newest_entry()
    if head is None:
        print("DATA.md carries no day entry")
        return 1
    day = head.split(" ")[0]
    import daily_digest
    import inbox
    import quality
    if inbox.load_key():
        os.environ.setdefault("SUPABASE_SERVICE_KEY", inbox.load_key())
    # Which drafts have gone, from the send log, before "Mails ready for you".
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "sent_drafts.py"), "--no-mail", "--quiet"],
                   capture_output=True, timeout=120)
    start_jobs({
        "days": lambda: daily_digest.day_by_day_section(datetime.date.today()),
        "star": lambda: north_star_html(datetime.date.fromisoformat(day) + datetime.timedelta(days=1)),
        "quality": quality.assess,
        "pressmap": __import__("press_map").write,
        "photos": lambda: subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "reader_photos.py")],
                                         capture_output=True, text=True, timeout=900).stdout})
    md = fresh_answers(md)
    md = plus_words(md)
    # An entry written before 2026-10-19 has no block for photographs on
    # existing trees; compute it now so the page always answers that. Only
    # for those: the 10-19 cut took the block out of new entries on purpose,
    # and adding it back put the same reader photographs on the page twice
    # (Hidde, 2026-11-03: "kunnen we daar even naar kijken en wat
    # verdubbelingen weghalen?").
    if day < "2026-10-19" and "Photographs added to trees already live" not in md:
        try:
            import daily_digest
            extra = daily_digest.photos_on_existing_section()
        except Exception:
            extra = None
        if extra:
            md = extra + " (computed now)\n\n" + md if extra.endswith("none.") else \
                extra.replace("\n\n", " (computed now)\n\n", 1) + "\n\n" + md
    # The spike block as it stands now: the morning package may have found the
    # source after the digest was written (press_watch.py, Hidde 2026-12-07).
    try:
        import press_watch
        fresh = press_watch.block(day)
        if fresh:
            pat = re.compile(r"^\*\*Where did they come from\?\*\*.*?(?=\n\n(?!- )|\Z)", re.S | re.M)
            md = pat.sub(lambda _m: fresh, md, count=1) if pat.search(md) else fresh + "\n\n" + md
        elif "**Where did they come from?**" not in md:
            md = press_watch.status_line(day) + "\n\n" + md
    except Exception as e:
        print("press block: %s" % str(e)[:120])
    md, shown, missing = readers_words(md, day)
    # Every reader photograph he has not seen, new tree or existing (Hidde,
    # 2026-10-25: "het is echt kwalijk als ik niet weet van ambassadeurs of
    # fotos of trees"). reader_photos.py builds photos.html beside this page.
    photos = []
    try:
        out = job("photos", None)
        n = int(out.split("reader photos:")[1].split()[0])
        photos = json.load(open(os.path.join(ROOT, "out", "photos", "shown.json"), encoding="utf-8"))
        md = ("**Readers' photographs you have not seen: %d.** [Open them all](http://127.0.0.1:8766/photos.html), "
              "new trees and trees we already had." % n) + "\n\n" + md
    except Exception as e:
        md = "**Readers' photographs**: the photo page failed (%s)\n\n" % str(e)[:90] + md
    try:
        md = readers_in_full(day) + "\n\n" + md
    except Exception as e:
        md = "**Everything readers sent, in full**: failed (%s)\n\n" % str(e)[:90] + md
    if missing < 0:
        print("READER WORDS NOT SHOWN: no database key (~/.ancienttrees-supabase.env); the page still says 'read it in the database'.")
    elif missing:
        print("reader words: %d shown, %d not matched in the database" % (shown, missing))
    md = quality_placeholder(md)
    # The north star line becomes two tiles with their trend (2026-11-12).
    # A dropped connection once left the page without his numbers and he had
    # to ask for them (Hidde, 2026-12-09: "waar zijn de stats? en waarom moet
    # ik daar steeds naar vragen"): try three times, and if they still fail,
    # say so in red at the top instead of leaving the tiles out silently.
    star = None
    star_err = None
    for attempt in range(3):
        try:
            star = (job("star", None) if attempt == 0 else
                    north_star_html(datetime.date.fromisoformat(day) + datetime.timedelta(days=1)))
            star_err = None
            break
        except Exception as e:
            star_err = str(e)[:120]
            print("north star tiles (try %d): %s" % (attempt + 1, star_err))
            import time
            time.sleep(5 * (attempt + 1))
    if star:
        md = re.sub(r"^\*\*North star:.*$", STAR_MARK, md, count=1, flags=re.M)
    elif star_err:
        md = ("**YOUR NUMBERS ARE MISSING**: the stat tiles could not be fetched three times (%s). "
              "Rebuild with `python3 scripts/show_digest.py --keep`.\n\n" % star_err) + md
    body = compose(md, star, last_seen())
    import looked
    # A hidden page is not one he has seen.
    seen_js = (looked.PAGE_JS % looked.number(now)).replace(
        "if(document.visibilityState!=='visible')", "if(document.visibilityState!=='visible'||document.getElementById('dd').hidden)")
    page = PAGE % {"day": html.escape(day), "at": datetime.datetime.now().strftime("%H:%M"), "body": body + seen_js,
                   "lock": digest_state.PAGE_JS % {"page": looked.number(now), "day": html.escape(day)}}
    try:
        pending = json.load(open(os.path.join(OUT, "sightings-pending.json"), encoding="utf-8"))
    except Exception:
        pending = {}
    looked.write_page(now, pending, photos, kept=keep)
    for folder, name in ((OUT, "index.html"), (PREVIEW, "digest.html")):
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
                f.write(page)
        except OSError as e:
            print("could not write %s (%s)" % (folder, e))
    missing_parts = digest_state.holes(body)
    if missing_parts:
        digest_state.incomplete(missing_parts)
        print("digest page: INCOMPLETE, so it stays hidden (no %s); run python3 scripts/digest_state.py --refresh"
              % ", ".join(missing_parts))
    elif digest_state.done(token, looked.number(now), day):
        print("digest page: up to date")
    else:
        print("digest page: something changed during this build, so it stays hidden; "
              "run python3 scripts/digest_state.py --refresh")
    print("digest %s: out/digest/index.html; preview: http://127.0.0.1:8766/digest.html" % day)
    print("only checking it yourself? open http://127.0.0.1:8766/digest.html?check, or it counts as seen by him")
    # Hidde, 2026-10-15, after being shown the 13th on the 15th: when he asks
    # in the morning, yesterday's digest is made first, not shown stale.
    yesterday = (datetime.datetime.now(datetime.timezone.utc).date()
                 - datetime.timedelta(days=1)).isoformat()
    if day < yesterday:
        print("STALE: the newest entry is %s, not %s. Run `gh workflow run data-digest.yml --ref main`,"
              " watch it, git pull, then run this again before showing him the link." % (day, yesterday))
    # The lines for chat: the headline and the trees waiting for him.
    for line in md.splitlines():
        if line.startswith("**Today:") or line.startswith("**Trees readers sent"):
            print(re.sub(r"\*\*", "", line))
    return 0


if __name__ == "__main__":
    try:
        code = main()
    except BaseException:
        if "--seen" not in sys.argv:
            import digest_state
            digest_state.hide("failed")
        raise
    raise SystemExit(code)
