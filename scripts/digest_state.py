#!/usr/bin/env python3
"""Is the digest page he opens up to date? If not, it shows nothing.

Hidde, 2026-12-22, after the page listed a mail as "ready" that had gone an
hour before, and a row he had answered: "the dd needs to be up to date its my
daily moment to see if everything is ok", and "id rather you not show than one
that is not up to date".

out/preview/digest-state.json says whether the page is current. The page reads
it on opening and every ten seconds, and keeps its content hidden unless the
state says fresh, for this very build, built today, about yesterday. No state,
no answer from the server or a failed build all mean hidden.

  changed("why")   a script recorded something the page shows (an answer, a
                   sent mail): the page hides at once and a rebuild starts in
                   the background; an open page comes back by itself
  begin()/done()   around a build (show_digest.py). A change during the build
                   leaves the page hidden and builds once more

    python3 scripts/digest_state.py --check      up to date? exit 1 and why when not
    python3 scripts/digest_state.py --refresh    rebuild now, again when something changed meanwhile

A session runs --check before it gives him the link.
"""
import datetime
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW = os.path.join(ROOT, "out", "preview")
STATE = os.path.join(PREVIEW, "digest-state.json")
CHANGED = os.path.join(ROOT, "out", "digest", "changed.json")
LOCK = os.path.join(ROOT, "out", "digest", "refresh.lock")
LOG = os.path.join(ROOT, "out", "digest", "refresh.log")
INPUTS = ("DATA.md", "data/judgements.json", "data/feedback-ledger.json", "data/photo-questions.json",
          "data/mail-photos.json", "data/ambassadors.json", "data/outreach-sent.json",
          "data/sightings-processed.json", "data/code-audit.json", "data/crash-fixes.json")


def _write(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = "%s.%d" % (path, os.getpid())
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=1)
    os.replace(tmp, path)


def _read(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def _git(*args, timeout=60):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=timeout)


def merge_judgements(main, here):
    """Main's rows, plus what only this Mac holds: a row main has not got, and
    his answer or a `shown` day main's row lacks."""
    rows = {r.get("id"): r for r in main.get("judgements", [])}
    extra = []
    for r in here.get("judgements", []):
        m = rows.get(r.get("id"))
        if m is None:
            extra.append(r)
            continue
        if r.get("hidde") and not m.get("hidde"):
            m["hidde"], m["agreed"] = r["hidde"], r.get("agreed")
        if r.get("shown"):
            m["shown"] = sorted(set((m.get("shown") or []) + r["shown"]))
    return dict(main, judgements=extra + main.get("judgements", []))


def behind():
    """The page's own files that main has newer than this checkout."""
    out = _git("diff", "--name-only", "HEAD...origin/main", "--", "LOG.md", "data/cities", *INPUTS)
    return out.stdout.split() if out.returncode == 0 else []


def sync():
    """Bring this checkout up to main before a build. On 2026-12-29 the page
    was built seven commits behind: a tree already live stood under "Trees to
    inspect", and --check called it up to date. Only a fast-forward: git itself
    refuses when that would touch a file somebody is editing, and --check then
    says the page is behind."""
    try:
        _git("fetch", "-q", "origin", "main")
        if _git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip() != "main" or not behind():
            return
        rel = "data/judgements.json"
        path, mine = os.path.join(ROOT, rel), None
        if _git("diff", "--quiet", "--", rel).returncode and rel in behind():
            with open(path, encoding="utf-8") as fh:
                mine = fh.read()
            json.loads(mine)
            _git("checkout", "--", rel)
        try:
            got = _git("merge", "--ff-only", "-q", "origin/main")
            if got.returncode:
                print("digest: could not take in main (%s)" % got.stderr.strip()[:200])
        finally:
            if mine is not None:
                if behind():
                    text = mine
                else:
                    with open(path, encoding="utf-8") as fh:
                        text = json.dumps(merge_judgements(json.load(fh), json.loads(mine)),
                                          ensure_ascii=False, indent=1)
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(text)
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        print("digest: could not take in main (%s)" % str(e)[:120])


def prints():
    """A fingerprint per file the page is made from."""
    paths = list(INPUTS)
    night = os.path.join(ROOT, "out", "night")
    try:
        days = sorted(d for d in os.listdir(night) if os.path.isfile(os.path.join(night, d, "mail.md")))
    except OSError:
        days = []
    if days:
        paths.append(os.path.join("out", "night", days[-1], "mail.md"))
    out = {}
    for p in paths:
        try:
            with open(os.path.join(ROOT, p), "rb") as fh:
                out[p] = hashlib.sha1(fh.read()).hexdigest()[:12]
        except OSError:
            out[p] = "missing"
    return out


def hide(why):
    _write(STATE, {"fresh": False, "why": why, "at": time.time()})


def begin():
    hide("refreshing")
    return {"started": time.time(), "prints": prints()}


# On every page when the database answers, zeros included. On 2026-12-31 it
# refused our key for a few minutes: the rebuild lost all of these and was
# still called up to date (Hidde: "er missen een hoop gegevens").
NEEDED = ("New accounts", "Saves", "Tree notes", "Photo likes", "New trees added", "iPhone photos",
          "Android photos", "People who uploaded a tree or photo", "Trees with a UGC photo")


def holes(text):
    """What a built page misses because a source did not answer."""
    out = [n for n in NEEDED if n not in text]
    if "YOUR NUMBERS ARE MISSING" in text:
        out.append("the number tiles")
    return out


def incomplete(missing):
    hide("incomplete: no %s" % ", ".join(missing))


def done(token, page, day):
    """The build finished: fresh, unless something changed while it ran."""
    if (_read(CHANGED).get("at") or 0) >= token["started"] or prints() != token["prints"]:
        hide("refreshing")
        return False
    _write(STATE, {"fresh": True, "page": page, "day": day, "at": time.time(),
                   "built": datetime.date.today().isoformat(), "prints": token["prints"]})
    return True


def changed(why, path=None):
    """Never raises: recording his answer matters more than the page. `path` is
    the ledger just written: a test writes one of its own, outside data/, and
    that is no answer (the commit hook's tests kept the page refreshing)."""
    if path is not None and not os.path.abspath(str(path)).startswith(os.path.join(ROOT, "data") + os.sep):
        return
    if os.environ.get("CI") or os.environ.get("DIGEST_BUILDING"):
        return
    try:
        if not os.path.exists(os.path.join(PREVIEW, "digest.html")):
            return
        _write(CHANGED, {"at": time.time(), "why": why})
        hide("refreshing")
        with open(LOG, "a", encoding="utf-8") as log:
            subprocess.Popen([sys.executable, os.path.abspath(__file__), "--refresh"], cwd=ROOT,
                             stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
    except Exception as e:  # noqa: BLE001
        print("digest page: could not start a refresh (%s)" % str(e)[:80])


def problems():
    s = _read(STATE)
    if not s.get("fresh"):
        return ["the page is hidden (%s)" % (s.get("why") or "no build on record")]
    out = []
    yesterday = (datetime.datetime.now(datetime.timezone.utc).date() - datetime.timedelta(days=1)).isoformat()
    if s.get("day") != yesterday:
        out.append("it is about %s, not %s" % (s.get("day"), yesterday))
    if s.get("built") != datetime.date.today().isoformat():
        out.append("it was built on %s" % s.get("built"))
    late = behind()
    if late:
        out.append("main has newer %s" % ", ".join(late[:4]))
    now = prints()
    out += ["%s changed since" % p for p in now if now[p] != (s.get("prints") or {}).get(p)]
    return out


def refresh(tries=4):
    """One refresher at a time; the running one picks up later changes."""
    os.makedirs(os.path.dirname(LOCK), exist_ok=True)
    with open(LOCK, "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            print("a refresh is already running")
            return 0
        time.sleep(2)  # answers often come in pairs
        for n in range(tries):
            if n and str(_read(STATE).get("why")).startswith("incomplete"):
                time.sleep(15 * n)  # a source that refused; give it a moment
            code = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "show_digest.py"), "--keep"],
                                  cwd=ROOT).returncode
            if code:
                hide("failed")
                return code
            if not problems():
                return 0
        if str(_read(STATE).get("why")).startswith("incomplete"):
            hide("failed")
        return 1


def main():
    if "--refresh" in sys.argv:
        return refresh()
    if "--check" in sys.argv:
        _git("fetch", "-q", "origin", "main")
        bad = problems()
        print("digest page: up to date" if not bad else "digest page NOT up to date: " + "; ".join(bad))
        return 1 if bad else 0
    print(__doc__)
    return 2


PAGE_JS = """<script>(function(){var mine='%(page)s',day='%(day)s',box=document.getElementById('dd'),msg=document.getElementById('dd-wait');
function two(n){return (n<10?'0':'')+n}
function show(t){box.hidden=!!t;msg.hidden=!t;if(t)msg.textContent=t}
function look(){fetch('/digest-state.json?'+Date.now(),{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(s){
var n=new Date(),y=new Date(n.getTime()-864e5).toISOString().slice(0,10),today=n.getFullYear()+'-'+two(n.getMonth()+1)+'-'+two(n.getDate());
if(!s.fresh)return show(s.why==='failed'?'The digest could not be refreshed. Type dd in Claude to build it again.':'The digest is being refreshed. It opens here by itself when it is ready.');
if(s.page>mine)return location.reload();
if(s.page!==mine||s.day!==y||s.built!==today)return show('No up-to-date digest yet. Type dd in Claude to build today\\u2019s.');
show('')}).catch(function(){show('The digest could not be checked, so it is not shown. Type dd in Claude.')})}
look();setInterval(look,10000);document.addEventListener('visibilitychange',look)})()</script>"""


if __name__ == "__main__":
    sys.exit(main())
