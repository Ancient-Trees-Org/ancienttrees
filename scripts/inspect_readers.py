#!/usr/bin/env python3
"""The trees strangers sent that Hidde has not looked at, as one local page.

Hidde, 2026-10-13: "every daily digest give me the trees to inspect". The
digest (reader_trees_to_inspect() in daily_digest.py) lists them, but DATA.md
is public, so the photographs and the readers' own words cannot go there. This
builds out/inspect/index.html (out/ is never committed) with, per tree: the
photograph, everything the reader filled in, their note word for word, our
verdict and the live page when there is one. A session runs it whenever he asks
for the digest and shows him the page.

    python3 scripts/inspect_readers.py           # build the page, print its path
    python3 scripts/inspect_readers.py --all     # also the ones he already answered

Shown in the preview pane, which cannot read ~/Documents: the page is mirrored
to /private/tmp/claude-501/-Users-hidde-Documents-Ancienttrees/preview/inspect
and `preview_start {name: "inspect"}` runs preview/serve_inspect.py, which is
four lines: chdir to that folder, then http.server's ThreadingHTTPServer with
SimpleHTTPRequestHandler(directory=that folder) on 127.0.0.1:8766. /private/tmp
can be cleared on a reboot; recreate the folder and that file if so.

The selection is the digest's:not our own accounts (data/our-accounts.json),
no answer from him yet in data/judgements.json. He answers with
`python3 scripts/judgement.py --feedback <id> "..."`, and the tree leaves both.
"""
import datetime
import glob
import html
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
os.chdir(ROOT)

import inbox  # noqa: E402
import ours  # noqa: E402

KEY = inbox.load_key()
if KEY:
    os.environ["SUPABASE_SERVICE_KEY"] = KEY
import sightings_inbox as si  # noqa: E402

si.KEY = KEY
OUT = os.path.join("out", "inspect")
# Inside the repo (gitignored), never /private/tmp, which macOS clears. Served
# always on 127.0.0.1:8766 by ~/Library/LaunchAgents/app.ancienttrees.preview.plist
# (scripts/preview_servers.py --install), so the links keep working.
PREVIEW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "preview")


def tree_url(slug, name):
    s = re.sub(r"^the\s+", "", (name or "").strip(), flags=re.I)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return "https://ancienttrees.app/%s/%s" % (slug, s)


def live_index():
    live = {}
    for path in sorted(glob.glob("data/cities/*.json")):
        try:
            d = json.load(open(path, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        slug = os.path.basename(path)[:-5]
        for t in d.get("trees", []):
            for p in [t.get("photo") or {}] + list(t.get("photos") or []):
                if p.get("sighting_id"):
                    live[str(p["sighting_id"]).lower()] = (slug, t)
    return live


def owners(live=None):
    """sighting id -> the account that sent it. The judgement rows do not carry
    it (their photo field is often a local path), so ask the database, and fall
    back to what the repository knows: a live photograph's contributor and the
    leads file."""
    out = {}
    if KEY:
        try:
            for r in si.supa("/rest/v1/sightings?select=id,user_id") or []:
                out[str(r.get("id")).lower()] = r.get("user_id")
        except Exception:
            pass
    for sid, (_slug, t) in (live or live_index()).items():
        for p in [t.get("photo") or {}] + list(t.get("photos") or []):
            if str(p.get("sighting_id", "")).lower() == sid and p.get("contributor_user_id"):
                out.setdefault(sid, p["contributor_user_id"])
    try:
        for l in json.load(open("data/leads/_sightings.json", encoding="utf-8")).get("leads", []):
            if l.get("sighting_id") and l.get("user_id"):
                out.setdefault(str(l["sighting_id"]).lower(), l["user_id"])
    except (OSError, ValueError, AttributeError):
        pass
    return out


def sender(sid, j, who):
    """The account behind one judgement row: the owners() map, else the first
    part of its photo path when that is an account id or code."""
    photo = str(j.get("photo") or "")
    return who.get(sid) or (photo.split("/")[0]
                            if re.match(r"^([0-9a-f-]{36}|p_[0-9a-f]{24})/", photo) else None)


def is_duplicate(j):
    """A verdict that says the row is a resend of something already judged."""
    return bool(re.search(r"\bduplicate\b|companion row", j.get("reason") or "", re.I))


OBVIOUS = ("not_public", "not_theirs", "wrong_subject", "wrong_tree", "dead", "inappropriate")
SOFT = ("not_special", "doubt_location", "doubt_photo", "doubt_info", "bad_frame", "no_location")


def obvious_hold(j):
    """A hold whose reason names a closed fact (not reachable, not their
    photograph, not this tree, dead) and no judgement call."""
    if j.get("verdict") not in ("hold", "reject"):
        return False
    why = (j.get("reason") or "").lower()
    has = lambda code: re.search(r"(?<![a-z_])%s(?![a-z_])" % code, why)  # noqa: E731
    return any(has(c) for c in OBVIOUS) and not any(has(c) for c in SOFT)


def settled_sightings(rows):
    """Sighting ids that some judgement row put live (verdict publish), under
    any prefix (`sight:`, `lead:`): an earlier hold on the same photograph is
    settled by it."""
    return {str(j.get("id", "")).split(":", 1)[-1].lower()
            for j in rows if j.get("verdict") == "publish"}


def selection(include_answered=False, live=None, fresh_days=2):
    """[(sighting id, judgement row, how many sightings of the same tree)],
    strangers only, one row per tree, newest first as judgements.json keeps them.
    A sighting whose sender cannot be established is shown: missing a reader's
    tree is the failure this exists for, showing one of ours is only noise.

    Only what needs his eye (Hidde, 2026-10-13, on the first list: "9 trees?
    most of them we already discussed or put live"): a tree that is not live
    and still waits (lead, hold, open). Since 2026-11-18 a tree that went live
    is never listed ("alles wat live gaat hoef ik niet meer te zien");
    `fresh_days` is kept for callers and no longer used."""
    import datetime
    cutoff = (datetime.date.today() - datetime.timedelta(days=fresh_days)).isoformat()
    live = live if live is not None else live_index()
    who = owners(live)
    rows = json.load(open("data/judgements.json", encoding="utf-8")).get("judgements", [])
    # The page shows one row per tree, so his answer is about the tree: other
    # photographs of it seen that day or before are answered with it (Hidde,
    # 2026-10-22, "alle vier eens", after which three sibling photos surfaced).
    answered = {}
    for j in rows:
        if j.get("hidde") and j.get("tree"):
            k = (j["tree"].lower(), (j.get("city") or "").lower())
            answered[k] = max(answered.get(k, ""), str(j.get("seen") or ""))
    # A LATER VERDICT ON THE SAME PHOTOGRAPH SETTLES IT (2026-12-11, the
    # Trephina "ghost gum": held as `sight:` for showing a Seville olive, then
    # put live as `lead:` once the reader said they took it; the page kept
    # showing the hold, and Hidde asked why a held photo was on the Feed).
    settled = settled_sightings(rows)
    by_tree, out, listed = {}, [], set()
    for j in rows:
        sid = str(j.get("id", "")).split(":", 1)[-1].lower()
        if not include_answered and j.get("verdict") != "publish" and sid in settled:
            continue
        uid = sender(sid, j, who)
        if uid and ours.is_ours(uid):
            continue
        if j.get("hidde") and not include_answered:
            continue
        k = ((j.get("tree") or "").lower(), (j.get("city") or "").lower())
        if not include_answered and str(j.get("seen") or "") <= answered.get(k, ""):
            continue
        if "SUPERSEDED" in (j.get("reason") or ""):
            continue
        # WHAT WENT LIVE IS NOT HIS TO SEE (Hidde, 2026-11-18: "alles wat live
        # gaat hoef ik niet meer te zien ik vertrouw jou"). It used to stay two
        # days (`fresh_days`) so he saw the night's publishes; now only what is
        # held, a lead or open reaches him, where the system may have been too
        # strict. A reader still reports a live tree that is wrong.
        if not include_answered and (j.get("verdict") == "publish" or sid in live):
            continue
        # A RESEND IS NOT HIS TO SEE (Hidde, 2026-11-24, on 14 of them: "A mag
        # je afwijzen en niet meer vragen"): the same photograph again, whose
        # first copy was already judged, asks him nothing.
        if not include_answered and is_duplicate(j):
            continue
        # NOTHING TO LOOK AT IS NOT HIS TO SEE (Hidde, 2026-11-26, "ja", on a
        # list where four of five had no photograph and no words: two mailed
        # tips waiting for a spot, two app rows the reader took back). Those
        # are the run's work; his eye goes to a photograph or a reader's words.
        if not include_answered and not j.get("photo") and not (j.get("reader_note") or "").strip():
            continue
        # AN OBVIOUS HOLD IS NOT HIS TO SEE (Hidde, 2026-12-07, on a woodland
        # behind university guards, a plane in a military zone, a printed
        # picture, a dead tree and a stump: "you didnt need my opinion for
        # these right? please learn from this"). His eye goes where the run
        # may have been too strict (not_special, a doubt, a bad frame); a hold
        # on a closed fact stands without him.
        if not include_answered and obvious_hold(j):
            continue
        # One photograph judged twice (`sight:` and `lead:`) is one row, also
        # when the second row carries no tree name (2027-01-01, a Paris plane).
        if not include_answered and sid in listed:
            continue
        listed.add(sid)
        key =((j.get("tree") or sid).lower(), (j.get("city") or "").lower())
        if key in by_tree:
            by_tree[key][2] += 1
            continue
        by_tree[key] = [sid, j, 1]
        out.append(by_tree[key])
    return [tuple(x) for x in out]


def reader_row(sid):
    if not KEY:
        return {}
    try:
        rows = si.supa("/rest/v1/sightings?id=eq.%s&select=*" % sid) or []
    except Exception:
        rows = []
    return rows[0] if rows else {}


def stamp_shown(picks):
    """Write today's date into each unanswered pick's `shown` list in
    data/judgements.json and return the ids he saw on an earlier day.

    Hidde, 2026-10-20, on two Lisbon photographs the page showed him again:
    "deze twee hebben we al besproken". The session that discussed them never
    filed his answer, and the page cannot know what was said in chat. So it
    remembers what it showed him: a tree shown before and still unanswered is
    not news, it is a verdict that was never written down, and the session
    asks for it and files it instead of presenting the tree as new."""
    today = datetime.date.today().isoformat()
    doc = json.load(open("data/judgements.json", encoding="utf-8"))
    rows = {j.get("id"): j for j in doc.get("judgements", [])}
    before = set()
    for _sid, j, _n in picks:
        row = rows.get(j.get("id"))
        if row is None or row.get("hidde"):
            continue
        shown = [d for d in (row.get("shown") or []) if d < today]
        if shown:
            before.add(j["id"])
        if today not in (row.get("shown") or []):
            row["shown"] = sorted(set((row.get("shown") or []) + [today]))
    with open("data/judgements.json", "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
    return before


def main():
    include = "--all" in sys.argv
    live = live_index()
    picks = selection(include, live)
    before = stamp_shown(picks)
    os.makedirs(OUT, exist_ok=True)
    cards = []
    for sid, j, _n in picks:
        r = reader_row(sid)
        photo = r.get("photo") or j.get("photo")
        img = ""
        if photo and KEY:
            dest = os.path.join(OUT, sid + ".jpg")
            if si.fetch_photo(photo, dest):
                # Beside the page, not inlined: inlined the page grew past what
                # the preview pane opens. A session serves the folder with
                # preview_start {name: "inspect"} (.claude/launch.json).
                img = '<img src="%s.jpg" alt="">' % sid
        hit = live.get(sid)
        page = ('<a href="%s">%s, live</a>' % (tree_url(hit[0], hit[1].get("name")), html.escape(hit[1].get("id")))
                if hit else "not on the site")
        facts = [
            ("Name they gave", r.get("name") or j.get("tree")),
            ("Species they gave", r.get("species") or j.get("species")),
            ("Age they gave", r.get("age")),
            ("Girth", "%s cm" % r.get("girth_cm") if r.get("girth_cm") else None),
            ("Trunk in hugs", r.get("girth_hugs")),
            ("Photo taken (UTC)", r.get("taken_at")),
            ("Where they stood", "%s, %s" % (r.get("lat"), r.get("lng")) if r.get("lat") else None),
            ("Our verdict", "%s: %s" % (j.get("verdict") or "open", j.get("reason") or "")),
            ("Your answer", j.get("hidde")),
            ("Page", None),
        ]
        dl = "".join("<dt>%s</dt><dd>%s</dd>" % (k, html.escape(str(v))) for k, v in facts if v)
        dl += "<dt>Page</dt><dd>%s</dd>" % page
        note = r.get("note") or j.get("reader_note") or ""
        seen_before = ""
        if j.get("id") in before:
            days = ", ".join(d for d in (j.get("shown") or []) if d < datetime.date.today().isoformat())
            seen_before = ('<p class="before">Shown to you on %s, no answer filed. Say it once more and the '
                           'session files it: <code>python3 scripts/judgement.py --feedback %s "..." agreed</code></p>'
                           % (html.escape(days), html.escape(j.get("id"))))
        cards.append(
            '<section><h2>%s</h2><p class="id">%s</p>%s%s<dl>%s</dl>%s</section>' % (
                html.escape(r.get("name") or j.get("tree") or "unnamed"), html.escape(j.get("id")), seen_before, img, dl,
                '<h3>Their note, word for word</h3><pre>%s</pre>' % html.escape(note) if note.strip()
                else "<p><em>No note.</em></p>"))
    body = "\n".join(cards) or "<p>Nothing waiting: every tree a stranger sent has your answer.</p>"
    page = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Trees to inspect</title>
<style>
body{font:16px/1.5 -apple-system,system-ui,sans-serif;max-width:760px;margin:0 auto;padding:16px;background:#faf8f3;color:#222}
section{background:#fff;border-radius:12px;padding:16px;margin:0 0 24px;box-shadow:0 1px 3px #0002}
img{display:block;max-width:100%%;max-height:70vh;margin:0 auto;border-radius:8px}h2{margin:0}.id{color:#888;font-size:13px;margin:2px 0 12px}
dl{display:grid;grid-template-columns:max-content 1fr;gap:4px 12px}dt{color:#666}dd{margin:0}
pre{white-space:pre-wrap;font:inherit;background:#f3f0e8;padding:12px;border-radius:8px}
.before{background:#fff3cd;border-radius:8px;padding:8px 12px;margin:0 0 12px}
</style></head><body><h1>Trees readers sent, to inspect (%d)</h1>
<p>Answer one with <code>python3 scripts/judgement.py --feedback &lt;id&gt; "..." agreed</code> (leave off <code>agreed</code> when you overrule us).</p>
%s</body></html>""" % (len(picks), body)
    path = os.path.join(OUT, "index.html")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(page)
    print("%d tree(s) to inspect: %s" % (len(picks), path))
    if before:
        print("%d of them were shown to Hidde on an earlier day and never got an answer filed: "
              "ask him for the verdict and file it with judgement.py --feedback <id> \"...\" agreed; "
              "do not present them as new." % len(before))
    # The preview pane's server may not read ~/Documents (macOS privacy), so
    # mirror the page and its photographs to the session-independent preview
    # folder; preview_start {name: "inspect"} serves it (.claude/launch.json).
    if os.path.isdir(os.path.dirname(PREVIEW)):
        import shutil
        # Never empty the folder: show_digest.py runs first and shares it,
        # writing digest.html and, through reader_photos.py, photos.html with
        # its pictures. Wiping it and keeping only digest.html left the
        # digest's "Open them all" link pointing at nothing (Hidde,
        # 2026-11-05). Files are overwritten in place; index.html links only
        # today's picks, so an older picture left here is never shown.
        os.makedirs(PREVIEW, exist_ok=True)
        shutil.copy(path, PREVIEW)
        for sid, _j, _n in picks:
            src = os.path.join(OUT, sid + ".jpg")
            if os.path.exists(src):
                shutil.copy(src, PREVIEW)
        print("preview copy: %s (preview_start name 'inspect', http://127.0.0.1:8766/)" % PREVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
