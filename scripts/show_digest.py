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
import hashlib
import html
import json
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out", "digest")
PREVIEW = "/private/tmp/claude-501/-Users-hidde-Documents-Ancienttrees/preview/inspect"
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
BUILT = os.path.join(OUT, "built.json")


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
        from plus_answers import LABELS as PLUS_LABELS
        for r in inbox.get("/rest/v1/plus_answers?select=created_at,surface,city,opened_from,choices,idea,other_text"
                           "&created_at=gte.%s&order=created_at.asc" % since, key) or []:
            idea, other = (r.get("idea") or "").strip(), (r.get("other_text") or "").strip()
            words = " / ".join(w for w in (idea, ("something else: " + other) if other else "") if w)
            picked = [PLUS_LABELS.get(c, "something else" if c == "other" else c) for c in (r.get("choices") or [])]
            extra = ["picked: " + ", ".join(picked)] if picked else []
            rows.append((r["created_at"], "Plus answer (%s, from %s)" % (r.get("surface") or "?", r.get("opened_from") or "?"),
                         r.get("city") or "-", words, extra, "an answer, no reply needed"))
    except Exception as e:
        rows.append(("", "Plus answers", "-", "database unreadable (%s)" % str(e)[:60], [], ""))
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
details{margin:8px 0;padding:8px 12px;background:#fff;border:1px solid #ecebe4;border-radius:10px}
summary{cursor:pointer}details[open] summary{margin-bottom:8px}.odd{color:#a5481f;font-weight:600}
</style></head><body><h1>Daily digest %(day)s</h1>
%(body)s</body></html>"""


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
                  # Only what the runs left since his last look (2026-12-08).
                  "**Waiting for you": daily_digest.waiting_for_you_section(
                      datetime.date.today(), since=seen[:10] if seen else None),
                  "**What was sent in, and what we decided": "\n".join(daily_digest.judgement_lines()).strip()}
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
        from plus_answers import LABELS as PLUS_LABELS
        key = inbox.load_key()
        rows = inbox.get("/rest/v1/plus_answers?select=created_at,surface,city,choices,idea,other_text"
                         "&order=created_at.desc", key) or []
    except Exception as e:
        return md[:end] + "\n\n**What they wrote**: unreadable (%s)" % str(e)[:60] + md[end:]
    lines = []
    for r in rows:
        idea, other = (r.get("idea") or "").strip(), (r.get("other_text") or "").strip()
        if not (idea or other):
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

    def tile(label, vals, note=""):
        # vals[-2] is through yesterday, vals[-3] through the day before.
        y, w = vals[-2] - vals[-3], vals[-2] - vals[-9]
        d = ('<span class="ns-delta%s">+%d yesterday (%s)</span>'
             '<span class="ns-delta">+%d in the last 7 days</span>'
             % (" up" if y > 0 else "", y, yday.strftime("%a %d %b"), w))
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
        return tile("Trees with a photograph of their own (a reader's or given to us)", vals,
                    "of %d trees; %d only a stock photo, %d none" % (op["total"], op["commons"], op["none"]))

    def ambassador_tile():
        try:
            amb = json.load(open(os.path.join(ROOT, "data", "ambassadors.json"),
                                 encoding="utf-8")).get("ambassadors") or []
        except Exception:  # noqa: BLE001
            return ""
        since = [a.get("since") or "" for a in amb]
        vals = [sum(1 for s in since if s < c) for c in cuts]
        new = ["%s (%s)" % (a.get("display_name") if a.get("public") and a.get("display_name") else "a reader",
                            a.get("place_name") or a.get("place_slug"))
               for a in amb if (a.get("since") or "") == yday.isoformat()]
        return tile("Ambassadors", vals, ("New yesterday: " + "; ".join(new)) if new else "")

    style = ('<style>.ns{display:flex;gap:12px;flex-wrap:wrap;margin:6px 0 22px}'
             '.ns-tile{background:#fff;border:1px solid #ecebe4;border-radius:14px;padding:14px 16px 10px;width:252px}'
             '.ns-label{font-size:13px;line-height:18px;color:#5d6457;min-height:36px}'
             '.ns-value{font-size:40px;font-weight:600;line-height:1.1;margin:2px 0;color:#1f2a17}'
             '.ns-delta{display:block;font-size:13px;line-height:18px;color:#5d6457}.ns-delta.up{color:#4A6B2A;font-weight:600}'
             '.ns-note{display:block;font-size:12px;line-height:16px;color:#5d6457;margin-top:4px}'
             '.ns-tile svg{display:block;margin-top:8px}'
             '.ns-axis{display:flex;justify-content:space-between;font-size:11px;color:#5d6457;margin-top:2px}</style>')
    return (style + '<h2>North star</h2><div class="ns">'
            + tile("People who uploaded a tree or photo of their own", series(0))
            + tile("... and did it on more than one day", series(1)) + photo_tile()
            + ambassador_tile() + "</div>")


def quality_html():
    """The lights computed now (Hidde, 2026-11-04). When that fails, one line
    saying so, never an empty space where the line should be."""
    try:
        import quality
        return quality.html(quality.assess())
    except Exception as e:
        return "<p><strong>Quality</strong>: could not be drawn (%s)</p>" % html.escape(str(e)[:90])


def mark_seen(auto=False):
    """He has looked: everything up to when that page was built is seen, and
    so is every reader photograph it counted.

    auto: a new page is being built, so the page he was last SHOWN counts as
    seen. A page built with --keep (the Mac's 02:30 morning package) was never
    shown, and marking it seen hid everything sent since his real last look
    (2026-12-08: the page opened on two trees, "waarom staan die 2 bomen er en
    de rest niet?"). So auto uses `shown_at`, the last build without --keep."""
    try:
        b = json.load(open(BUILT, encoding="utf-8"))
        built = b.get("shown_at") if auto else b["built_at"]
    except Exception:
        print("show_digest: build the page first (python3 scripts/show_digest.py); nothing marked")
        return 1
    if not built:
        return 0
    prev = last_seen()
    if prev and prev >= built:
        return 0
    with open(SEEN_AT, "w", encoding="utf-8") as fh:
        json.dump({"_note": "When Hidde last looked at the digest page (show_digest.py --seen). "
                            "The page shows everything readers sent after this.", "seen_at": built}, fh, indent=1)
    # Every app sighting the page showed is now seen in that form.
    try:
        pending = json.load(open(os.path.join(OUT, "sightings-pending.json"), encoding="utf-8"))
    except Exception:
        pending = {}
    if pending:
        import sighting_changes
        shown = sighting_changes.load()
        shown.update(pending)
        sighting_changes.save(shown)
    import subprocess
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "reader_photos.py"), "--seen"])
    print("show_digest: seen up to %s UTC" % built)
    return 0


# THE PAGE'S ORDER (Hidde, 2026-12-08: "zoals je hoort gaat 80% langs me heen
# op deze manier"). DATA.md keeps every block, for the runs that read it; his
# page shows, in this order: what needs him, the north star by day, the seven
# days, the quality lights, what was searched, app crashes; then folded, to
# open when he wants them; and leaves out the rest. A block nobody placed
# here goes into "Everything else", folded, so nothing vanishes unseen.
FOR_YOU = ("**URGENT", "**Where did they come from", "**Press and mentions","**Ambassador requests", "**Open for you",
           "**Trees readers sent, for you to inspect", "**Waiting for you")
SHOWN = (("**Day by day", None), (QUALITY_MARK, None), ("**Searched yesterday", None),
         ("**App crashes", None))
FOLDED = (("**Everything readers sent", "readers"), ("**Readers' photographs", "readers"),
          ("**Plus question", "plus"), ("**What they wrote", "plus"),
          ("**Fixed since", "Fixed since your last look"),
          ("**Where trees are opened in the app", "Where in the app people open trees"),
          ("**Search**", "google"), ("**What Bing shows", "bing"))
# Gone from his page (2026-12-08): the summary line, the week against the week
# before and the return table ("haal allemaal maar weg"), the one-line north
# star and the ambassador line (both in the tiles now), what readers gave
# (photographs on their own trees read "not live yet"), the verdict table
# (the inspect page carries what he decides), and the night run's half.
DROPPED = ("**Today:", "**North star:", "**The numbers that matter", "**Return per week",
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
    or over double the average of the earlier days, on a base of 5 or more."""
    rows = _rows(text, cols)
    if len(rows) < 4:
        return None, "too few days to judge"
    day, last = rows[-1]
    odd = []
    for i, name in enumerate(names):
        before = [v[i] for _, v in rows[:-1]]
        avg = sum(before) / len(before)
        if avg >= 5 and (last[i] < avg / 2 or last[i] > avg * 2):
            odd.append("%s %d on %s against %.0f a day before" % (name, last[i], day, avg))
    if odd:
        return True, "look at this: " + "; ".join(odd)
    return False, "nothing out of the ordinary (newest full day %s)" % day


def fold(summary, inner, open_=False):
    return '<details%s><summary>%s</summary>%s</details>' % (" open" if open_ else "", summary, inner)


def compose(md, star_html, last_look):
    """His page from the entry's blocks (see the order above)."""
    top, shown, folds, rest = [], {}, {}, []
    for b in blocks(md):
        head = b.split("\n", 1)[0]
        if any(head.startswith(p) for p in DROPPED):
            continue
        if any(head.startswith(p) for p in FOR_YOU):
            top.append(b)
            continue
        hit = next((k for p, k in FOLDED if head.startswith(p)), None)
        if hit:
            folds.setdefault(hit, []).append(b)
            continue
        hit = next((p for p, _ in SHOWN if head.startswith(p)), None)
        if hit:
            shown[hit] = b
            continue
        rest.append(b)

    out = ['<h2>For you</h2>']
    out.append(render("\n\n".join(top)) if top else
               "<p>Nothing waits for you: no open feedback, no tree to inspect, no question from a run.</p>")
    if star_html:
        out.append(star_html)
    for p, _ in SHOWN:
        if p in shown:
            html_ = quality_html() if p == QUALITY_MARK else render(shown[p])
            if p == "**Day by day":
                out.append("<h2>The last seven days</h2>")
            out.append(html_)

    out.append("<h2>To open when you want it</h2>")
    rd = folds.pop("readers", [])
    if rd:
        n_photo = re.search(r"have not seen: (\d+)", "\n".join(rd))
        n_rows = sum(1 for line in "\n".join(rd).splitlines()
                     if line.startswith("| 20"))
        out.append(fold("<strong>Everything readers sent since you last looked</strong> (%d messages%s, "
                        "since %s UTC). The reader judge handled all of it; what needs you is under "
                        "For you." % (n_rows, ", %s photographs you have not seen" % n_photo.group(1)
                                      if n_photo else "", (last_look or "?")[:16].replace("T", " ")),
                        render("\n\n".join(rd))))
    pl = folds.pop("plus", [])
    if pl:
        m = re.search(r"\((\d+) answers, (\d+) new", pl[0])
        out.append(fold("<strong>Plus question</strong>%s" % (
            " (%s answers, %s new)" % m.groups() if m else ""), render("\n\n".join(pl))))
    for key, label, cols, names in (("google", "Google", (1, 2), ("clicks", "impressions")),
                                    ("bing", "Bing", (2, 1), ("clicks", "impressions"))):
        bs = folds.pop(key, [])
        if not bs:
            continue
        odd, line = anomaly("\n".join(bs), cols, names)
        out.append(fold("<strong>%s</strong>: %s%s" % (
            label, '<span class="odd">' if odd else "", html.escape(line) + ("</span>" if odd else "")),
            render("\n\n".join(bs))))
    for key, bs in folds.items():
        out.append(fold("<strong>%s</strong>" % html.escape(key), render("\n\n".join(bs))))
    if rest:
        out.append(fold("<strong>Everything else</strong> (%d blocks)" % len(rest), render("\n\n".join(rest))))
    return "\n".join(out)


def main():
    if "--seen" in sys.argv:
        return mark_seen()
    os.makedirs(OUT, exist_ok=True)
    # The page shown last time counts as seen once a new one is built, so
    # what he already read or discussed never comes back (Hidde, 2026-11-19:
    # "is there a way you can only leave the stuff i havnt seen or discussed
    # yet from now on?"; --seen had never been run, so every page went a
    # week back). --seen still marks the page in front of him at once.
    keep = "--keep" in sys.argv
    try:
        prev_built = json.load(open(BUILT, encoding="utf-8"))
    except Exception:
        prev_built = {}
    if prev_built and not keep:
        mark_seen(auto=True)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    with open(BUILT, "w", encoding="utf-8") as fh:
        # shown_at: the last page built for him to look at; a --keep build
        # carries the earlier one forward (see mark_seen).
        json.dump({"built_at": now, "shown_at": prev_built.get("shown_at") if keep else now}, fh)
    head, md = newest_entry()
    if head is None:
        print("DATA.md carries no day entry")
        return 1
    day = head.split(" ")[0]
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
    try:
        import subprocess
        out = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "reader_photos.py")],
                             capture_output=True, text=True, timeout=900).stdout
        n = int(out.split("reader photos:")[1].split()[0])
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
    star = None
    try:
        star = north_star_html(datetime.date.fromisoformat(day) + datetime.timedelta(days=1))
    except Exception as e:
        print("north star tiles: %s" % str(e)[:120])
    if star:
        md = re.sub(r"^\*\*North star:.*$", STAR_MARK, md, count=1, flags=re.M)
    body = compose(md, star, last_seen())
    page = PAGE % {"day": html.escape(day), "body": body}
    for folder, name in ((OUT, "index.html"), (PREVIEW, "digest.html")):
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
                f.write(page)
        except OSError as e:
            print("could not write %s (%s)" % (folder, e))
    print("digest %s: out/digest/index.html; preview: http://127.0.0.1:8766/digest.html" % day)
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
    raise SystemExit(main())
