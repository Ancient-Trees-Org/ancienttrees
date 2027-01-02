#!/usr/bin/env python3
"""Post-build QA over site/dist. Runs on every deploy, after the Astro build
(site/, npx astro build; the Python renderer this once followed, build_site.py,
was deleted 2026-08-09 once the Astro cutover ran a clean deploy cycle).

The Astro build validates what it is ABOUT to write (contracts, lengths,
script hygiene, as build-time errors thrown from site/src/lib's ratchet
checks); this script validates what actually landed on disk, the way a
browser will meet it. The split matters: build checks catch what the
generator knows about, this catches what it forgot it was generating.

Checks, all deterministic, no network:
  1. Internal links resolve to a real file (GitHub Pages resolution rules:
     exact file, +.html, or /index.html).
  2. Internal image/script/css sources resolve the same way.
  3. No em dash anywhere in rendered text (hard rule 3).
  4. No banned filler words in rendered text (CLAUDE.md Step 3).
  5. img src urls are http(s) or site-relative, never a Wikimedia File: page.

Exit 1 on any failure, so CI fails the deploy. Run: python3 scripts/qa.py
"""
import argparse
import ast
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "site" / "dist"

# Shared with the app since 2026-08-25: scripts/copy_rules.py is read by
# copycheck.py as well, so a word banned here is banned in the app's strings in
# the same commit. It used to live only in this file, which only ever reads
# site/dist.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from copy_rules import BANNED_WORDS  # noqa: E402

# Our own rules are not the reader's business. Hidde, 2026-08-08, on finding the
# parks index explaining its own publish gate to visitors: "Why are you saying
# this logic? That is our logic back to the end user. They just want nice data,
# nice parks with trees. They don't care about our specific rules."
#
# This is the second time the same disease shipped, after the builder-speak rule
# that already bans narrating construction, so it is a check now rather than a
# third note. Three shapes, all of which were live:
#   - the publish gate as copy ("a park earns a page once we have mapped five")
#   - the shortfall as copy ("23 parks hold three or four, not yet enough")
#   - the roadmap as copy ("more species appear as new cities join the map")
# What the reader wants is what IS here and why it is worth their afternoon.
# A count is fine ("9 trees, Madrid"); the threshold behind the count is not.
BUSINESS_RULE_PHRASES = [
    "earns a page", "earn a page", "once we have mapped", "the site has mapped",
    "not yet enough", "enough for a page", "a page of their own",
    "a page of its own", "have enough mapped", "appear as new cities join",
    "qualifies for a page", "publish gate", "we only publish",
    "below the usual four tree floor", "four tree floor",
    # The template sentences found on 2026-10-04 (Hidde, on "All 5 stand in San
    # Diego, which maps 6 remarkable trees in total": "feels completely random
    # and wrong", then "kom je er daar nog meer van tegen?"). Each existed to
    # carry a link or a count, or explained our process to the reader.
    "remarkable trees in total", "each one researched and verified",
    "suggestions feed curation", "the list itself stays editorial",
    "a themed collection spanning", "this page maps every",
    "we are mapping every remarkable tree", "download all 1 tree",
    "data/registers/",
]



# Product-copy surfaces (no editorial stories on them) may not make absolute
# promises: the paywall rule bans forever-claims, and "Nothing else, ever"
# still shipped twice before this gate existed. Story prose is exempt because
# "the tree never recovered" is legitimate narrative.
PROMISE_PAGES = {"app.html", "account.html", "contribute.html", "privacy.html",
                 "explore.html", "index.html", "cities.html"}
PROMISE_PATTERNS = [", ever", " forever", "we will never", "we will always",
                    "nothing else, ever", "no ads, ever", "always free"]


class PageScan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []      # href/src values
        self.img_srcs = []
        self.text_parts = []
        self._skip_depth = 0  # inside script/style

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style"):
            self._skip_depth += 1
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag in ("img", "script") and a.get("src"):
            (self.img_srcs if tag == "img" else self.links).append(a["src"])
        if tag == "link" and a.get("href"):
            self.links.append(a["href"])

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self._skip_depth:
            self._skip_depth -= 1

    def handle_data(self, data):
        if not self._skip_depth:
            self.text_parts.append(data)


def _time_slow_checks(threshold=5.0):
    """Print, as it happens, every check that takes longer than `threshold`
    seconds (2026-11-23). After the page loop went from minutes to 50 s the
    deploy's QA step still took 33 minutes, all of it before the page loop and
    none of it visible, because nothing printed until the end. Wraps every
    module-level check_ function; main() looks them up by name at call time,
    so the wrapped ones are what runs."""
    g = globals()
    for name, fn in list(g.items()):
        if not (name.startswith("check_") and callable(fn)):
            continue

        def timed(*a, _fn=fn, _name=name, **k):
            t = time.time()
            r = _fn(*a, **k)
            d = time.time() - t
            if d >= threshold:
                print(f"qa timing: {_name} took {d:.0f}s", flush=True)
            return r
        g[name] = timed


_LINK_FILES = {}


def _link_file(base: Path, path: str):
    """The file a link from `base` to `path` lands on (exact file, file +
    .html, or dir/index.html, as GitHub Pages resolves it), or None. Cached
    per (base, path): one site-wide nav link is otherwise resolved against
    the disk once on every page."""
    key = (base, path)
    if key not in _LINK_FILES:
        target = (base / path.lstrip("/")).resolve()
        found = None
        for cand in (target, target.with_suffix(target.suffix + ".html"),
                     target / "index.html"):
            if cand.is_file():
                found = cand
                break
        _LINK_FILES[key] = found
    return _LINK_FILES[key]


def resolves(target: Path) -> bool:
    """GitHub Pages resolution: exact file, file + .html, or dir/index.html."""
    if target.is_file():
        return True
    if target.with_suffix(target.suffix + ".html").is_file():
        return True
    if (target / "index.html").is_file():
        return True
    return False


# The only check here that looks at the repository rather than at site/dist,
# and it earns the exception the way every other ratchet check did: the same
# error shipped twice.
#
# A workflow prompt that declares the current phase goes stale invisibly,
# because the corpus gets edited in session and the YAML does not. On
# 2026-08-11 CITY_QUEUE.md was written to kill six competing city orders and
# named "the order embedded in nightly.yml" as one of them; that order was
# still sitting in the prompt, still being executed, on 2026-08-12, six days
# after the phase it encoded had been replaced. Two copies of a course means
# the one nobody edits wins.
#
# So: strategy lives in CLAUDE.md and CITY_QUEUE.md. A workflow prompt may
# carry mechanics (how to claim a pass, which build command matches the tool
# allowlist, what this runner's proxy blocks) and must not carry a phase, a
# priority order or a city work list. The patterns below are the SHAPE of that
# error rather than a word list, so an honest mechanic sentence passes.
STRATEGY_IN_WORKFLOW = [
    "is the current phase", "the current phase is", "the job for the coming runs",
    "phase-1 city", "phase 1 city", "stays closed until", "stay closed until",
    "work stops: no new", "in this order, and photos",
]


def check_workflows_carry_no_empty_expression():
    """No workflow may contain an empty `${{ }}`, comments included.

    GitHub parses expressions everywhere in a workflow file, comments inside a
    `run:` block too, and an empty one is "An expression was expected": the
    whole file is refused at validation and no job starts. On 2026-10-09 the
    comment explaining the night run's expression cap quoted the syntax as an
    empty pair of braces, and every knock from 12:02 UTC died on it while the
    fix that wrote it was believed to have worked. Write "an expression" in
    words instead. Removing this needs Hidde."""
    out = []
    root = Path(__file__).resolve().parent.parent
    for path in sorted((root / ".github" / "workflows").glob("*.y*ml")):
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"\$\{\{\s*\}\}", line):
                out.append("%s:%d: an empty ${{ }} makes GitHub refuse the whole "
                           "workflow file, even inside a comment; write it in words"
                           % (path.relative_to(root), n))
    return out


def check_run_prompt_carries_no_expression():
    """The night-run prompt must not contain a `${{ }}` expression.

    One expression anywhere in the prompt makes GitHub evaluate the WHOLE
    prompt as an expression, and expressions are capped at 21,000 characters.
    The prompt is longer than that. On 2026-10-09 a window-start time was
    written into it as `${{ steps.start.outputs.at }}`, every knock from 11:35
    UTC died at validation ("Invalid workflow file ... Exceeded max expression
    length 21000") before any job started, and nothing here could see it:
    run-health.json records runs that started, and a workflow refused at
    validation never starts. A value the run needs goes into a file the start
    step writes (out/tmp/window-start.txt) or into the step's env, never into
    the prompt text. Removing this needs Hidde."""
    out = []
    root = Path(__file__).resolve().parent.parent
    path = root / ".github" / "workflows" / "nightly.yml"
    if not path.is_file():
        return out
    try:
        import yaml
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [".github/workflows/nightly.yml: does not parse as YAML (%s)" % e]
    for job in (doc.get("jobs") or {}).values():
        for step in job.get("steps") or []:
            prompt = (step.get("with") or {}).get("prompt") or ""
            if len(prompt) > 4000 and "${{" in prompt:
                out.append(
                    ".github/workflows/nightly.yml: the prompt of step %r carries a "
                    "${{ }} expression, which caps the whole %d-character prompt at "
                    "21,000 and makes GitHub refuse the workflow at validation; pass "
                    "the value through a file or the step's env instead"
                    % (step.get("name"), len(prompt)))
    return out


def check_run_prompt_forbids_compound_commands():
    """The night-run prompt must keep telling runs to send one command per Bash
    call.

    The ratchet, on the third showing of one lesson. The tool allowlist matches
    the WHOLE command string, so a chain is refused even when every binary in it
    is allowed, and a shell keyword matches nothing at all. This has now cost
    three separate rounds of work: the 2026-08-13 widening, the 2026-08-20
    widening that explicitly recorded "guessing which binaries to add has now
    been tried once and did not work", and 2026-09-19, when the record was found
    to have been naming the wrong word for a month. Measured that day: 1,394 of
    14,692 turns across seven days were refused commands, one in eleven, and
    `for` appeared in 37 of the 39 runs.

    The fix that has ever worked here is the prompt, not the list: in August,
    changing `(cd site && ...)` to `npm --prefix site` is what brought the night
    runs back. So what this refuses is that instruction going missing again,
    which is the documented failure mode for anything living in a workflow
    prompt (CLAUDE.md's own note on the 2026-08-11 city order still being
    executed on 08-12).

    A presence check on purpose. Flagging compound commands by pattern would
    fire on the prompt's own worked examples of what not to type, and a check
    that cries wolf on its own documentation is a check somebody deletes.

    Removing this needs Hidde."""
    out = []
    root = Path(__file__).resolve().parent.parent
    path = root / ".github" / "workflows" / "nightly.yml"
    if not path.is_file():
        return out
    low = path.read_text(encoding="utf-8").lower()
    if "one command per bash call" not in low:
        out.append(
            ".github/workflows/nightly.yml: the prompt no longer tells runs to "
            "send ONE COMMAND PER BASH CALL. The allowlist matches the whole "
            "command string, so a chain is refused even when every binary in it "
            "is allowed; on 2026-09-19 that was one turn in eleven. Put the rule "
            "back, or change this check with Hidde."
        )
    # Same ratchet, third rule (2026-10-09): the prompt must say that an
    # inline `python3 -c "a; b"` is a chain too. The matcher reads the
    # semicolons and newlines INSIDE the quotes, so that form is refused like
    # `a && b`, and for a week the prompt itself recommended it: measured
    # over the 46 runs to 2026-10-09 the two inline-python shapes were the
    # most refused commands, 9 runs each, 15 percent of all turns refused.
    # The prompt had already recommended a heredoc until 2026-10-03 for the
    # same reason. Twice is the ratchet.
    if "never `python3 -c" not in low:
        out.append(
            ".github/workflows/nightly.yml: the prompt no longer warns that an "
            "inline `python3 -c \"a; b\"` is refused as a chain. That form was "
            "the most refused command shape of the week to 2026-10-09, while "
            "the prompt recommended it. Put the warning back (the sentence "
            "starts NEVER `python3 -c`), or change this check with Hidde."
        )
    # Same ratchet, second rule (2026-09-26): an attempt that dispatches in
    # the background and then stops talking loses the agent's whole result,
    # because this runner has no notifications. Five attempts did exactly
    # that on 2026-09-25.
    if "run_in_background false" not in low:
        out.append(
            ".github/workflows/nightly.yml: the prompt no longer tells runs to "
            "dispatch agents with RUN_IN_BACKGROUND FALSE. An attempt ends when "
            "it stops producing turns and a background agent's result dies with "
            "it; on 2026-09-25 that cost two whole runs. Put the rule back, or "
            "change this check with Hidde."
        )
    # Third rule (2026-09-27): the prompt said to run the site build before
    # every commit, the build outgrew what one Bash call may block, and runs
    # backgrounded it, waited on a Monitor, and ended with their trees
    # uncommitted. Telling them to wait in the foreground (the rule above,
    # 09-26) did not help, because a foreground wait that long is impossible.
    # So the build and the Monitor are refused outright, and this keeps it so.
    text = path.read_text(encoding="utf-8")
    dis = next((l for l in text.splitlines() if "CLAUDE_DISALLOWED:" in l), "")
    allowed = next((l for l in text.splitlines() if "CLAUDE_ALLOWED:" in l), "")
    if ("npm --prefix site run build" not in dis or "Monitor" not in dis
            or ",Monitor," in allowed or "do not run the site build" not in low):
        out.append(
            ".github/workflows/nightly.yml: night runs may run the site build or "
            "wait on a Monitor again. The build takes longer than a Bash call may "
            "block, so a run can only background it and then ends waiting, trees "
            "uncommitted (2026-09-26/27: five runs, nothing shipped). Keep "
            "`npm --prefix site run build` and Monitor in CLAUDE_DISALLOWED and "
            "'DO NOT RUN THE SITE BUILD' in the prompt, or change this with Hidde."
        )
    # Fourth (2026-09-27, Hidde's rule): save each place as it is written, and
    # a run with no tree committed at minute 30 stops to save and says why.
    for phrase, what in (("save each place the moment", "commit each place as its trees land"),
                         ("thirty minutes in with no tree committed", "stop and save at minute 30"),
                         ("never clean up", "no rm and no multi-line code in a Bash call")):
        if phrase not in low:
            out.append(".github/workflows/nightly.yml: the prompt lost the rule to "
                       + what + ". Put it back, or change this check with Hidde.")
    return out


def check_scripts_are_valid_python():
    """Every tracked scripts/*.py must at least parse.

    Written 2026-09-24, the REVIEW.md WARN of the same day: `5259e750`
    committed scripts/mailcheck.py with a stash pop's unresolved conflict
    markers still in it (`<<<<<<< Updated upstream`) and it sat on main for
    about four hours, taking contributor_reply.py down with it (that script
    imports mailcheck.py), before it was self-caught. Nothing anywhere would
    have caught the next one: qa.py checks the built site, not the toolchain
    that builds it, and there is no py_compile/ast.parse gate for scripts/
    at all. This is the same class of failure check_inline_scripts_parse()
    and check_css_braces_balance() already close for the site's own
    TypeScript and CSS, one language later.

    ast.parse is enough: a conflict marker, a bare backtick's Python
    equivalent, or any other local-git accident that leaves broken text in a
    tracked file is a SyntaxError, and that is the only thing this needs to
    catch. It does not run the scripts or check that they behave, only that
    they are valid Python.
    """
    out = []
    root = Path(__file__).resolve().parent
    for path in sorted(root.glob("*.py")):
        try:
            src = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as e:
            out.append(f"scripts/{path.name}: cannot read as utf-8 ({e})")
            continue
        try:
            ast.parse(src, filename=str(path))
        except SyntaxError as e:
            out.append(
                f"scripts/{path.name}: does not parse as Python (line "
                f"{e.lineno}: {e.msg}). A stash pop or a merge that left "
                "conflict markers in a tracked file is the usual cause."
            )
    return out


def check_no_strategy_in_workflows():
    out = []
    wf = Path(__file__).resolve().parent.parent / ".github" / "workflows"
    if not wf.is_dir():
        return out
    for path in sorted(wf.glob("*.yml")):
        low = path.read_text(encoding="utf-8").lower()
        for pat in STRATEGY_IN_WORKFLOW:
            if pat in low:
                out.append(
                    f".github/workflows/{path.name}: declares strategy ({pat!r}). "
                    "A phase or city order in a workflow prompt goes stale invisibly; "
                    "put it in CLAUDE.md or CITY_QUEUE.md and point at it."
                )
    return out


READER_MAIL_SENDER = re.compile(
    r"(contributor_reply|tree_approved|bug_fixed_mail|ambassador|ambassador_quiet|signin_watch|signin_last_call|weekly_mail)\.py[^\n]*--send"
    r"|sightings_publish\.py[^\n]*--flush-mail")
READER_MAIL_QUEUE = "group: reader-live-mail"


def check_reader_mail_runs_in_one_queue(wf=None):
    """Every workflow job that sends reader mail sits in the one queue.

    2026-12-06 (Hidde: "Ja, doe het"): tell-readers.yml at 10:17 and the
    knock at 10:19 on 2026-11-26 each pulled the send log before the other
    pushed, and three readers got "Fixed, thanks to you" twice; 38 doubled
    lines in the send log came the same way. These mails carry recent_ok, so
    the week's rest does not stop a second copy: only running one after the
    other does. A job that runs one of these senders with --send carries
    concurrency group reader-live-mail and checks out ref main. Outreach
    batches (outreach_send, outreach_continue) keep the week's rest and are
    not in this list.
    """
    out = []
    wf = Path(wf) if wf else Path(__file__).resolve().parent.parent / ".github" / "workflows"
    if not wf.is_dir():
        return out
    for path in sorted(wf.glob("*.yml")):
        lines = path.read_text(encoding="utf-8").splitlines()
        try:
            start = lines.index("jobs:")
        except ValueError:
            continue
        jobs, name = {}, None
        for line in lines[start + 1:]:
            m = re.match(r"^  ([A-Za-z0-9_-]+):\s*$", line)
            if m:
                name = m.group(1)
                jobs[name] = []
            elif name and (line.startswith("   ") or not line.strip()):
                jobs[name].append(line)
            elif line and not line.startswith(" "):
                name = None
        for job, body in jobs.items():
            code = "\n".join(l for l in body if not l.strip().startswith("#"))
            hit = READER_MAIL_SENDER.search(code)
            if not hit:
                continue
            if READER_MAIL_QUEUE not in code or "ref: main" not in code:
                out.append(f".github/workflows/{path.name} job {job}: sends reader mail "
                           f"({hit.group(0).split('.py')[0]}.py) outside the one mail queue; give the job "
                           "concurrency group reader-live-mail and checkout ref main (two runs "
                           "minutes apart mailed three readers twice, 2026-11-26)")
    return out


def check_reader_mail_asks_the_send_log_first():
    """The reader mails that went twice ask the live send log before sending.

    2026-12-06 (Hidde: "Ja, zet ze dicht"): sightings_publish.send_mail (the
    congratulation, the photo-live mail, the bug-fixed mail) and the two
    ambassador editor mails call sent_once.check() before the mail and
    sent_once.record() after it; the photo-live mail leaves out a new tree's
    own sighting; the "on the site now" template yields to the
    congratulation. Tests: scripts/test_sent_once.py."""
    out = []
    s = Path(__file__).resolve().parent
    need = {
        "sightings_publish.py": ["sent_once.check(", "sent_once.record(", "new_tree_sightings()"],
        "ambassador.py": ["sent_once.check(addr, subject)", "sent_once.record("],
        "ambassador_quiet.py": ["sent_once.check(addr, subject, ref)", "sent_once.record("],
        "contributor_reply.py": ["congratulated_elsewhere(r)", "except mailer.RecentlyMailed"],
    }
    for name, parts in need.items():
        text = (s / name).read_text(encoding="utf-8") if (s / name).exists() else ""
        for part in parts:
            if part not in text:
                out.append(f"scripts/{name} no longer has {part!r}: a reader mail can go twice again "
                           "(2026-12-06, scripts/sent_once.py)")
    if "ambassador.py" in need and (s / "ambassador.py").exists():
        n = (s / "ambassador.py").read_text(encoding="utf-8").count("sent_once.check(addr, subject)")
        if n < 2:
            out.append("scripts/ambassador.py: the welcome and the request answer must both ask "
                       "sent_once.check (2026-12-06)")
    return out


def check_the_pages_run_before_they_go_live():
    """A real Chrome opens the pages before the upload, every hour after it,
    and a good build can be put back in minutes.

    Hidde, 2026-11-06, after /explore crashed every visitor's tab while every
    check was green ("ons platform wordt steeds groter, dit soort fouten
    worden steeds duurder"; "doe het"): deploy.yml runs scripts/pagecheck.py
    before "Upload site artifact", pages-live.yml runs it on the live site,
    quality.py reads livecheck for the Web Live light, and rollback.yml
    republishes an earlier build. Removing any part needs Hidde.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    wf = root / ".github" / "workflows"
    deploy = (wf / "deploy.yml").read_text(encoding="utf-8") if (wf / "deploy.yml").exists() else ""
    run_at, up_at = deploy.find("scripts/pagecheck.py"), deploy.find("Upload site artifact")
    if run_at < 0 or up_at < 0 or run_at > up_at:
        out.append("deploy.yml no longer runs scripts/pagecheck.py before the upload: "
                   "a page that crashes in Chrome can go live again (2026-11-06)")
    if not (root / "scripts" / "pagecheck.py").exists():
        out.append("scripts/pagecheck.py is missing: nothing opens the pages in a browser before they go live")
    live = wf / "pages-live.yml"
    if not live.exists() or "pagecheck.py --live" not in live.read_text(encoding="utf-8"):
        out.append("pages-live.yml no longer opens the live pages in Chrome every hour")
    if "pages-live.yml" not in (root / "scripts" / "quality.py").read_text(encoding="utf-8"):
        out.append("quality.py no longer reads pages-live.yml: a crashing live page would not reach the digest")
    rb = wf / "rollback.yml"
    if not rb.exists() or "download-artifact" not in rb.read_text(encoding="utf-8"):
        out.append("rollback.yml is gone: putting back a good build means a full 30 to 55 minute deploy")
    # The map walk (Hidde, 2026-11-20: "welke vraag moet ik jou stellen dat je
    # overal dezelfde kaart ervaring goed fixed"): every kind of website map
    # walks the same steps in that Chrome before the upload.
    pc = (root / "scripts" / "pagecheck.py").read_text(encoding="utf-8") if (root / "scripts" / "pagecheck.py").exists() else ""
    for kind in ("city map", "explore map", "country map", "state map"):
        if '"%s"' % kind not in pc:
            out.append("pagecheck.py's MAP_WALK no longer walks the %s: one web map can drift from the others again" % kind)
    for step in ("position:absolute", "does not light it", "moved %d other pin", "covers its own pin", "keep its place in the address"):
        if step not in pc:
            out.append("pagecheck.py's map walk lost a step (%s)" % step)
    if "run_walk(" not in pc.split("def run(", 1)[-1]:
        out.append("pagecheck.py's run() no longer runs the map walk")
    # Three Chromes share the list in the deploy (2027-01-01): none may drop out.
    r = subprocess.run([sys.executable, str(root / "scripts" / "test_pagecheck_split.py")],
                       capture_output=True, text=True)
    if r.returncode:
        out.append("scripts/test_pagecheck_split.py fails: " + (r.stdout + r.stderr).strip()[-400:])
    return out


def check_the_code_is_read_every_week():
    """The weekly code review of the app and the website stays wired.

    Hidde, 2026-11-04, after one review found bugs no screenshot could show:
    "how can we make sure that this kind of analysis is part of our system not
    me thinking to ask you". This holds the three parts in place: the step in
    review.yml that runs BRIEF_CODE_AUDIT.md when it is due (every 7 days), the brief itself, and
    data/code-audit.json, the ledger that stops a finding being reported twice
    and that the night run's ladder reads. Removing this check needs Hidde.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    wf = root / ".github" / "workflows" / "review.yml"
    brief = root / "BRIEF_CODE_AUDIT.md"
    ledger = root / "data" / "code-audit.json"
    if not wf.exists() or "BRIEF_CODE_AUDIT.md" not in wf.read_text(encoding="utf-8"):
        out.append("review.yml no longer runs BRIEF_CODE_AUDIT.md: the weekly code review is gone")
    if not brief.exists():
        out.append("BRIEF_CODE_AUDIT.md is missing: the weekly code review has nothing to follow")
    try:
        rows = json.loads(ledger.read_text(encoding="utf-8"))["findings"]
        ids = [r["id"] for r in rows]
        bad = [r.get("id", "?") for r in rows
               if r.get("surface") not in ("APP", "WEB")
               or r.get("kind") not in ("BUG", "SPEED", "UX", "CUT", "CODE")
               or r.get("status") not in ("open", "fixed", "declined", "not_a_bug")]
        if bad:
            out.append("data/code-audit.json: rows with an unknown surface, kind or status: %s" % ", ".join(bad[:5]))
        if len(ids) != len(set(ids)):
            out.append("data/code-audit.json: a finding id appears twice")
    except (OSError, ValueError, KeyError, TypeError):
        out.append("data/code-audit.json is missing or unreadable: the code review's ledger")
    return out


def check_app_crashes_reach_a_person():
    """The app's crash reports are read, flagged and acted on, every day.

    2026-10-16: one reader's 1.0.2 crashed 37 times over three days in the
    `diagnostics` table while nothing read it; he had to mail. Hidde: "can
    this be added to our nightrun rhythm? check for crashes, flag them and
    improve for the next build", and flag a crash that needs an immediate
    update. This holds the wiring in place: health.py turns a burst into
    rung-2 work, the digest carries the table and the URGENT line, brief.py
    shows URGENT at session start, the thresholds do not loosen, and
    data/crash-fixes.json stays readable. Removing this check needs Hidde.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    scripts = root / "scripts"

    def text(name):
        p = scripts / name
        return p.read_text(encoding="utf-8") if p.exists() else ""

    wiring = [
        ("crashes.py", "def assess(", "crashes.py lost assess(), which decides urgent, act, reapply"),
        ("health.py", "crashes.assess(", "health.py no longer turns an app crash burst into rung-2 work"),
        ("daily_digest.py", "block(app_crashes_section", "the digest no longer carries the App crashes table"),
        ("daily_digest.py", "urgent_crash_line(today)", "the digest no longer puts an URGENT crash above the headline"),
        ("brief.py", "app_crashes(out)", "brief.py no longer shows an URGENT crash at session start"),
        # Hidde, 2026-11-20: "if you find about crashes you dive into them i
        # shouldnt have to ask you": the app's own reports ring in health.py.
        ("health.py", "app_crashes.health_line(", "health.py no longer rings for crashes the app reports to PostHog"),
        # 2026-11-24: an unanswered report rings until answered, not 48 hours.
        ("health.py", "crashes.load(days=crashes.UNANSWERED_DAYS)", "health.py reads only recent crashes again, so an unanswered one expires"),
        ("health.py", "app_crashes.load(days=app_crashes.UNANSWERED_DAYS)", "health.py reads only recent app reports again, so an unanswered one expires"),
        ("app_crashes.py", "reason, on_screen = IOS_EXIT", "app_crashes.py drops the iPhone's own exit reports again (they carry no reason)"),
    ]
    for name, needle, why in wiring:
        if needle not in text(name):
            out.append(f"scripts/{name}: {why} (check_app_crashes_reach_a_person).")
    limits = {"BURST": 3, "BURST_HOURS": 24, "URGENT_SAME_PHONE": 3,
              "URGENT_PHONES": 2, "HANG_REPEAT": 2}
    src = text("crashes.py")
    for name, most in limits.items():
        m = re.search(r"^%s = (\d+)" % name, src, re.M)
        if not m:
            out.append(f"scripts/crashes.py: {name} is gone (check_app_crashes_reach_a_person).")
        elif (int(m.group(1)) < most) if name == "BURST_HOURS" else (int(m.group(1)) > most):
            out.append(f"scripts/crashes.py: {name} = {m.group(1)} loosens the crash alarm "
                       f"(was {most}); that needs Hidde.")
    fixes = root / "data" / "crash-fixes.json"
    try:
        for f in json.loads(fixes.read_text(encoding="utf-8")).get("fixes", []):
            # The app's own reports (scripts/app_crashes.py, 2026-11-20) answer a
            # signature on the builds they name and no other, so a later build's
            # crash still rings even when nothing was fixed.
            if f.get("platform"):
                if not f.get("signature") or not (f.get("builds") or f.get("first_fixed_build")):
                    out.append("data/crash-fixes.json: a %s entry without signature or builds."
                               % f.get("platform"))
                continue
            if not f.get("signature") or not f.get("build"):
                out.append("data/crash-fixes.json: an entry without signature or build.")
            # `answered_at` (looked into, no cause found, 2026-11-24) quiets only
            # the reports before it, so a newer one rings again; it needs what
            # was looked at, or it is a silencer.
            if f.get("answered_at") and not (f.get("first_fixed_build") or f.get("server_remedy")):
                if not f.get("what") or not re.match(r"\d{4}-\d{2}-\d{2}", str(f["answered_at"])):
                    out.append(f"data/crash-fixes.json: {f.get('signature')} has answered_at "
                               "without a date or without what was looked at.")
            elif not (f.get("first_fixed_build") or f.get("server_remedy")):
                out.append(f"data/crash-fixes.json: {f.get('signature')} names neither a "
                           "fixed build, a server remedy nor answered_at, so it would hide a live crash.")
    except (OSError, ValueError) as e:
        out.append(f"data/crash-fixes.json unreadable ({e.__class__.__name__}).")
    return out


def check_sign_out_is_for_this_device():
    """Every sign-out says scope=local (Hidde, 2026-12-20: "ik moet voor me
    gevoel vaak inloggen"). Supabase's default ends every session of the
    account, so signing out on one phone signed the others out as well; Google
    signs out the device in your hand and lists the others apart."""
    out = []
    for top, ext in (("site/src", (".ts", ".astro")), ("ios/AncientTrees/AncientTrees", (".swift",)),
                     ("android/app/src/main", (".kt",))):
        for f in (ROOT / top).rglob("*"):
            if f.suffix not in ext:
                continue
            for n, line in enumerate(f.read_text(encoding="utf-8").split("\n"), 1):
                if re.search(r"""["']/auth/v1/logout["']""", line):
                    out.append(f"{f.relative_to(ROOT)}:{n} signs the account out on every device; use /auth/v1/logout?scope=local")
    return out


def check_a_server_blip_does_not_sign_out():
    """atRenew clears the session only on 400/401/403, never on a 429
    or 5xx (code-audit WEB-BUG-refresh-blip-signs-out, 2026-11-18)."""
    src = (ROOT / "site/src/lib/signin-js.ts").read_text(encoding="utf-8")
    if "r.status === 400 || r.status === 401 || r.status === 403" not in src or "'blip'" not in src:
        return ["signin-js.ts: atRenew must clear the session only on 400/401/403, so a 429 or 5xx cannot sign a visitor out"]
    return []


def check_a_stored_session_is_verified_with_the_server():
    """Every page that carries a heart must also carry the code that checks a
    stored session with Supabase and forgets it when the server says no.

    Hidde, 2026-10-02: "I can still do thumbs up save and collect tree without
    being logged in on the website how many times did we look at this please
    close this gap forever! No local storage!" The site had trusted a session
    object in localStorage by its own expiry, so a token revoked elsewhere
    painted everything signed in and lit a heart on a save the server threw
    away. collection-js.ts now asks /auth/v1/user once per load and forgets
    the session on a refusal, every refused write does the same, and all three
    controls listen for the sign-out. This check reads the BUILT page for the
    two markers that code leaves, so a rewrite that drops either cannot
    deploy; the smoke test proves the behaviour with a planted fake session.
    Removing this check needs Hidde.
    """
    out = []
    pages = [p for p in DIST.rglob("*.html") if "save-btn" in p.read_text(encoding="utf-8", errors="replace")]
    if not pages:
        return out
    for page in pages[:200]:
        html = page.read_text(encoding="utf-8", errors="replace")
        if "/auth/v1/user" not in html:
            out.append(f"{page.relative_to(DIST)}: has a save heart but never verifies the stored session with the server (/auth/v1/user missing)")
        if "at:signedout" not in html:
            out.append(f"{page.relative_to(DIST)}: has a save heart but no sign-out event, so a refused session cannot repaint the controls")
    return out[:6]


def check_every_site_route_is_claimed_or_excluded():
    """Every top-level route the website serves is either handed to the app by
    the association file or excluded from it on purpose.

    Hidde, 2026-10-02: "I have the app but whenever clicking it opens the
    website but it should prefer app open if there." The association file at
    site/public/.well-known/apple-app-site-association now carries a catch-all
    for content pages above a list of exclusions, and Kit/WebLink.swift turns a
    path into a screen. A NEW page type added to site/src/pages would fall into
    the catch-all and open the app to nothing, so this check makes the author
    decide: either WebLink handles it (add it to HANDLED here beside the Swift)
    or the association file excludes it. Apple takes the first matching entry,
    so the exclusions must come before the catch-all, which this also checks.
    Removing this check needs Hidde.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    aasa = root / "site" / "public" / ".well-known" / "apple-app-site-association"
    pages = root / "site" / "src" / "pages"
    if not aasa.is_file() or not pages.is_dir():
        return out
    comps = json.loads(aasa.read_text(encoding="utf-8"))["applinks"]["details"][0]["components"]
    excluded = {c["/"] for c in comps if c.get("exclude")}
    order = [c["/"] for c in comps]
    if "/*" not in order:
        return ["apple-app-site-association: no catch-all '/*', so tree and city links open Safari (2026-10-02)"]
    if any(order.index(e) > order.index("/*") for e in excluded):
        out.append("apple-app-site-association: an exclusion sits BELOW the catch-all; Apple takes the first match, so it is dead")
    # What Kit/WebLink.swift resolves (keep in step with its parse()).
    handled = {"[city]", "[country]", "explore", "species", "collections", "t", "auth", "open",
               "de", "es", "fr", "it", "nl", "pt", "ja"}
    for entry in sorted(pages.iterdir()):
        # An Astro page serves at its stem; an endpoint keeps its own extension
        # (feed.xml.ts serves /feed.xml), so only the source suffix comes off.
        name = entry.name
        for suf in (".astro", ".ts"):
            if name.endswith(suf):
                name = name[: -len(suf)]
                break
        if name in handled or name == "index" or name.startswith("_"):
            continue
        candidates = {"/" + name, "/" + name + "/*", "/" + name + "*"}
        if name.endswith(".gpx"):
            candidates.add("/*.gpx")
        if not (candidates & excluded):
            out.append(f"site/src/pages/{entry.name}: a route the association file neither hands to the app "
                       f"(Kit/WebLink.swift) nor excludes; add '/{name}' or '/{name}/*' with exclude true, "
                       f"or teach WebLink the screen and list it in HANDLED here")
    return out


def check_the_digest_never_shows_bots():
    """The digest counts PEOPLE and never shows a bot.

    Hidde, 2026-10-02, on a digest that explained most beacon visits were
    headless crawlers and printed them in a "Bots (left out)" column: "can you
    please never ever count en show bots again evr." The filter itself is
    right and stays (a desktop pageview with no referrer is left out of every
    beacon query); what is refused is any trace of it in the output. No column,
    no total, no sentence about what was left out. Read in the digest code
    (so the next person who adds the column back is told at push time) and in
    DATA.md's newest entry (so a digest written by an older checkout is caught
    the next morning). Removing this check needs Hidde.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    bad_cells = ("| bots", "bots (left out)", "| bot |", "crawlers (left out)")
    for name in ("scripts/daily_digest.py", "scripts/weekly_analysis.py", "scripts/seo_diagnose.py"):
        path = root / name
        if not path.is_file():
            continue
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            low = line.lower()
            if low.lstrip().startswith("#") or '"""' in line:
                continue
            if any(c in low for c in bad_cells):
                out.append(f"{name}:{i}: prints a bot column or count ({line.strip()[:70]!r}). "
                           "The digest counts people; bots are filtered silently and never shown "
                           "(Hidde, 2026-10-02).")
    data = root / "DATA.md"
    if data.is_file():
        text = data.read_text(encoding="utf-8")
        heads = [m.start() for m in re.finditer(r"^## ", text, re.M)]
        newest = text[heads[0]:heads[1]] if len(heads) > 1 else text[heads[0]:] if heads else ""
        for i, line in enumerate(newest.splitlines(), 1):
            low = line.lower()
            if line.startswith("|") and any(c in low for c in bad_cells):
                out.append(f"DATA.md newest entry, line {i}: a table shows bots ({line.strip()[:70]!r}). "
                           "People only (Hidde, 2026-10-02).")
    # At the source: our own checks walk the live site every hour, and what
    # they typed was counted as a visitor's search ("bernburg", 2026-12-15).
    base = root / "site" / "src" / "layouts" / "Base.astro"
    track = re.search(r"at\.track = function.*?\n\};", base.read_text(encoding="utf-8"), re.S)
    if not track or not re.search(r"^\s*if \(navigator\.webdriver\) \{ return; \}", track.group(0), re.M):
        out.append("site/src/layouts/Base.astro: at.track no longer skips automated browsers "
                   "(navigator.webdriver), so our own live checks count as visitors.")
    return out


def check_a_readers_tree_links_its_sighting():
    """Every reader-found tree links the sighting it grew from, photo used or not.

    Damien's Glynburn Road gum (adelaide/ads_002, 2026-11-16): we published the
    tree but not his photograph (an archive print), and sightings_link.wanted()
    read only photographs, so his row kept tree_id null. His profile then showed
    it as his own loose tree beside the real one, without Approved. Hidde: "why
    is the second one not approved?". This runs wanted() over the city files and
    fails on any found_by_reader sighting it leaves out.
    """
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import sightings_link
    want = sightings_link.wanted()
    out = []
    root = Path(__file__).resolve().parent.parent
    for path in sorted((root / "data/cities").glob("*.json")):
        for t in json.loads(path.read_text(encoding="utf-8")).get("trees") or []:
            sid = sightings_link.sighting_row_id((t.get("found_by_reader") or {}).get("sighting_id"))
            if sid and want.get(sid) != t["id"]:
                out.append(f"{path.stem}/{t['id']}: reader sighting {sid[:8]} is not linked to it by "
                           "sightings_link.wanted(); the reader's profile shows it twice, without Approved.")
    return out


def check_mail_never_counts_as_feedback():
    """Mail is never feedback; Feedback is the app's feedback button only.

    Hidde, 2026-12-08, after 33 of a week's 37 "written feedback" rows proved
    to be readers' answers to our mails: "wat voor mij het kopje feedback moet
    zijn is als mensen in de app gaan naar het feedback-knopje en daar iets
    invoeren ... vanaf nu niet meer mail onder feedback gooien. Mijn mail lees
    ik gewoon apart". So daily_digest.is_mail() spots a mail-reply row (run
    here on sample rows), the day table and the headline's contributions skip
    it, feedback_kind() calls only page "app-profile" Feedback, and the digest
    page's readers-in-full list leaves mail out. Removing this check needs Hidde.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    src = (root / "scripts/daily_digest.py").read_text(encoding="utf-8")
    ns = {}
    pr = re.search(r'^PLAY_REVIEW_PAGE = "([^"]+)"', src, re.M)
    ns["PLAY_REVIEW_PAGE"] = pr.group(1) if pr else None
    ns["FEEDBACK_BUTTON_PAGE"] = None
    for name in ("is_mail", "feedback_kind"):
        m = re.search(r"^def %s\(.*?(?=^def |\Z)" % name, src, re.M | re.S)
        if not m:
            return [f"scripts/daily_digest.py: {name}() is gone; mail is never feedback (Hidde, 2026-12-08)."]
        try:
            exec(m.group(0), ns)
        except Exception as e:
            return [f"scripts/daily_digest.py: {name}() does not run ({e})"]
    ns["FEEDBACK_BUTTON_PAGE"] = re.search(r'^FEEDBACK_BUTTON_PAGE = "([^"]+)"', src, re.M).group(1) \
        if re.search(r'^FEEDBACK_BUTTON_PAGE = "', src, re.M) else None
    if ns["FEEDBACK_BUTTON_PAGE"] != "app-profile":
        out.append('daily_digest.FEEDBACK_BUTTON_PAGE must be "app-profile", the page the app\'s '
                   "feedback button sends (Contribute.swift, Contribute.kt).")
    for page, want in (("mail-reply:607", True), ("mail-reply:unknown", True),
                       ("app-profile", False), ("/willistown/x", False), (None, False)):
        if ns["is_mail"]({"page": page}) != want:
            out.append(f"daily_digest.is_mail() calls page {page!r} {'not mail' if want else 'mail'} "
                       "(Hidde, 2026-12-08).")
    for why, page, want in (("The map is slow", "app-profile", "Feedback"),
                            ("This oak is a beech", "/london/x", "Correction on a tree"),
                            ("This oak is a beech", "app:suggest-edit", "Correction on a tree"),
                            # Hidde, 2026-12-14: a Play review is never a correction.
                            ("New review ★★★★★", "play-console", "Play Store reviews"),
                            ("report: could not tell which tree report detail: x", "app", "Could not tell which tree"),
                            ("report: wrong location", "app", "Report on a tree")):
        got = ns["feedback_kind"](why, page)
        if got != want:
            out.append(f"daily_digest.feedback_kind({why!r}, {page!r}) is {got!r}, want {want!r}: "
                       "only the app's feedback button is Feedback (Hidde, 2026-12-08).")
    day = re.search(r"^def day_by_day_section\(.*?(?=^def )", src, re.M | re.S)
    if not day or "not is_mail(r)" not in day.group(0):
        out.append("daily_digest.day_by_day_section() counts mail replies as feedback (Hidde, 2026-12-08).")
    hl = re.search(r"^def _hl_supabase\(.*?(?=^def )", src, re.M | re.S)
    if not hl or "is_mail(r)" not in hl.group(0):
        out.append("daily_digest._hl_supabase() counts mail replies as readers' contributions (Hidde, 2026-12-08).")
    sd = (root / "scripts/show_digest.py").read_text(encoding="utf-8")
    if 'startswith("mail-reply:")' not in sd:
        out.append("show_digest.readers_in_full() shows mail replies among readers' words (Hidde, 2026-12-08).")
    return out


def check_votes_never_count_as_contributions():
    """A worth-it vote is never counted with trees, photos, corrections or notes.

    Hidde, 2026-11-16, after a session reported "84 submissions" of which 27
    were worth-it taps: "kun je vanaf nu nooit meer worth it stemmen en
    boominzendingen onder 1 kap gooien dit zijn hele andere dingen". One tap
    from the sofa and a tree somebody walked to and photographed answer
    different questions. So daily_digest.is_vote() decides what a vote is (run
    here on sample rows), the headline's contributions count skips votes and
    votes have their own headline row, and the day table's Feedback row skips
    them beside its own Worth-it votes row. Removing this check needs Hidde.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    src = (root / "scripts/daily_digest.py").read_text(encoding="utf-8")
    m = re.search(r"^def is_vote\(.*?(?=^def |\Z)", src, re.M | re.S)
    if not m:
        return ["scripts/daily_digest.py: is_vote() is gone; worth-it votes are never counted "
                "with trees and photos (Hidde, 2026-11-16)."]
    ns = {}
    try:
        exec(m.group(0), ns)
    except Exception as e:
        return [f"scripts/daily_digest.py: is_vote() does not run ({e})"]
    for why, want in (("worth it", True), ("Not worth it", True), ("vote undone: worth it", True),
                      ("Moved the pin on the map, 40 m", False), ("A huge oak by the church", False)):
        if ns["is_vote"]({"why": why, "kind": "feedback"}) != want:
            out.append(f"daily_digest.is_vote() calls {why!r} {'a vote' if not want else 'not a vote'}; "
                       "votes and contributions are counted apart (Hidde, 2026-11-16).")
    hl = re.search(r"^def _hl_supabase\(.*?(?=^def )", src, re.M | re.S)
    if not hl or "is_vote(r)" not in hl.group(0) or 'out["votes"]' not in hl.group(0):
        out.append("daily_digest._hl_supabase(): the contributions count must skip is_vote() rows "
                   "and count them as out[\"votes\"] (Hidde, 2026-11-16).")
    hs = re.search(r"^def headline_section\(.*?(?=^def )", src, re.M | re.S)
    if hs:
        body = hs.group(0)
        row = re.search(r'\("Readers\' contributions",[^\n]*', body)
        if not row or "vote" in row.group(0).lower():
            out.append("daily_digest.headline_section(): the Readers' contributions row names votes; "
                       "votes have their own row (Hidde, 2026-11-16).")
        if '"Worth-it votes"' not in body:
            out.append("daily_digest.headline_section(): no Worth-it votes row beside contributions.")
    dd = re.search(r"^def day_by_day_section\(.*?(?=^def )", src, re.M | re.S)
    if not dd or "not is_vote(r)" not in dd.group(0) or 'fill("Worth-it votes"' not in dd.group(0):
        out.append("daily_digest.day_by_day_section(): the Feedback row must skip is_vote() rows, "
                   "which fill their own Worth-it votes row (Hidde, 2026-11-16).")
    return out


def check_reports_are_read_from_their_own_table():
    """Reports on a tree and moved pins are read from tree_reports.

    Hidde, 2026-11-16: the one catch-all submissions table was "een troep";
    votes moved to tree_votes (step 1), reports, their follow-ups and moved
    pins to tree_reports (step 2, supabase/tree-reports.sql). A trigger moves
    every report still posted to submissions across, so a reader of these rows
    that only reads submissions sees them vanish the day the SQL is pasted:
    the follow-up question would come back on every tree, the reply mailer
    would never answer a report, and the knock would sleep through one.
    Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    out = []
    readers = {
        "site/src/lib/worthit-js.ts": "your reports under the thumbs",
        "ios/AncientTrees/AncientTrees/Kit/WorthIt.swift": "your reports in the iPhone app",
        "android/app/src/main/java/app/ancienttrees/account/Feedback.kt": "your reports in the Android app",
        "scripts/contributor_reply.py": "the reply to a report",
        "scripts/daily_digest.py": "the digest's feedback counts",
        "scripts/show_digest.py": "readers' words in full",
        "scripts/inbox.py": "the session's inbox",
        "scripts/reader_words.py": "a report's words for the page",
        "scripts/claude_gate.py": "the knock's count of what arrived",
    }
    for rel, what in readers.items():
        f = root / rel
        if not f.exists():
            continue
        if "tree_reports" not in f.read_text(encoding="utf-8"):
            out.append(f"{rel}: never reads tree_reports, so {what} misses every report sent "
                       "since supabase/tree-reports.sql (Hidde, 2026-11-16).")
    sql = root / "supabase/tree-reports.sql"
    if not sql.exists() or "before insert on public.submissions" not in sql.read_text(encoding="utf-8"):
        out.append("supabase/tree-reports.sql: the trigger that moves reports out of submissions "
                   "is gone; every build out there still posts reports to submissions.")
    return out


def check_the_headline_never_judges_take_me_there():
    """The headline never grades a first day by Take me there, and "back" is 30 days.

    Hidde, 2026-10-19, after a session quoted the old activation table and
    called "2 of 14 tapped Take me there on day one" the weakest link: "people
    are often scouting for their holidays and are way too far away for that
    button". A person browsing from the sofa and saving a tree for a trip is
    doing what we want, and a week between visits punishes normal use (trees
    are a weekend and holiday thing). So the headline table carries no
    "Take me there" row, no "first day" or "day one" rate, no "weakest link"
    sentence, and its returning-phones row says 30 days, never a week. Read in
    headline_section's own code and in DATA.md's newest entry dated after the
    ruling (so a digest written by an older checkout is caught the next
    morning). Removing this check needs Hidde.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    bad = ("take me there", "first day:", "day one", "weakest link", "weakest row",
           "back within a week")
    src = (root / "scripts/daily_digest.py").read_text(encoding="utf-8")
    m = re.search(r"^def headline_section\(.*?(?=^def )", src, re.M | re.S)
    if not m:
        out.append("scripts/daily_digest.py: headline_section() is gone; his numbers on top "
                   "are the digest (Hidde, 2026-10-19).")
    else:
        body = m.group(0)
        body = body[body.find('"""', body.find('"""') + 3) + 3:]  # skip the docstring
        for i, line in enumerate(body.splitlines(), 1):
            low = line.lower()
            if low.lstrip().startswith("#"):
                continue
            if any(b in low for b in bad):
                out.append(f"headline_section, line {i}: grades the first day or a week "
                           f"({line.strip()[:70]!r}). Take me there and day-one rates are not "
                           "headline numbers; back is 30 days (Hidde, 2026-10-19).")
    data = root / "DATA.md"
    if data.is_file():
        text = data.read_text(encoding="utf-8")
        heads = [m.start() for m in re.finditer(r"^## (\d{4}-\d{2}-\d{2})", text, re.M)]
        if heads:
            newest = text[heads[0]:heads[1]] if len(heads) > 1 else text[heads[0]:]
            date = re.match(r"## (\d{4}-\d{2}-\d{2})", newest).group(1)
            if date >= "2026-10-20":
                head = newest.split("**Trees readers sent")[0]
                for i, line in enumerate(head.splitlines(), 1):
                    low = line.lower()
                    if any(b in low for b in bad):
                        out.append(f"DATA.md newest entry, line {i}: the headline grades Take me "
                                   f"there, a first day or a week ({line.strip()[:70]!r}). "
                                   "Scouting from far away is use, not a miss (Hidde, 2026-10-19).")
    return out


def check_the_digest_page_shows_readers_words():
    """The local digest page shows what a reader wrote, not "read it in the database".

    Hidde, 2026-10-19, on a correction row reading "49 chars, read it in the
    database": "please also show me these things always with digest". DATA.md
    is public and keeps withholding the words; scripts/show_digest.py fetches
    them for the local page by matching that exact phrase. So both files must
    carry the same phrase, and show_digest.py must still call readers_words().
    Removing this check needs Hidde.
    """
    root = Path(__file__).resolve().parent.parent
    digest = (root / "scripts/daily_digest.py").read_text(encoding="utf-8")
    show = (root / "scripts/show_digest.py").read_text(encoding="utf-8")
    phrase = "chars, read it in the database"
    out = []
    if phrase not in digest:
        out.append("scripts/daily_digest.py no longer writes '%d " + phrase + "', so show_digest.py "
                   "cannot find the rows whose words it should show; change both together.")
    if phrase not in show or "readers_words(md, day)" not in show:
        out.append("scripts/show_digest.py no longer puts readers' words on the digest page "
                   "(Hidde, 2026-10-19: show them always with the digest).")
    return out


# The eighth ratchet check, and the same disease as the one above: a second
# copy of something that already has one place to live. data/city-list.json
# carried rank/queue/tier from an older scheme while CITY_QUEUE.md carried the
# real order, and they disagreed hard (Porto 62 against 2, Rome 4 against 12).
# CLAUDE.md Step 0 tells every run to read city-list.json first, so the stale
# order was the one being obeyed. Hidde, 2026-08-12: "kunnen we 1 wachtrij /
# city order maken". The json is inventory now; the order lives in CITY_QUEUE.md
# and is regenerated by scripts/city_queue.py.
def check_a_deleted_account_keeps_its_photographs():
    """The photographs are ours: an account's deletion never removes one.

    Hidde, 2026-09-04 and 2026-10-04, and again 2026-10-25 after a session
    called the night-run step "take down photos of deleted accounts": "were
    not taking down photos of deleted accounts!!! ... the photos are ours".
    photo_takedown.py unlinks (the account id and name go, the picture
    stays). This holds the script to that: no file removal, no manifest pop,
    and the workflow step is named for what it does. Removing this check
    needs Hidde.
    """
    root = Path(__file__).resolve().parent.parent
    script = (root / "scripts/photo_takedown.py").read_text(encoding="utf-8")
    flow = (root / ".github/workflows/nightly.yml").read_text(encoding="utf-8")
    out = []
    for bad in ("os.remove(", "os.unlink(", "shutil.rmtree(", "photo-manifest.json"):
        if bad in script:
            out.append("scripts/photo_takedown.py uses %s: a deleted account's photograph stays "
                       "on the page, only the link to the person goes (Hidde, 2026-10-25)." % bad)
    if "Take down a photograph" in flow or "photograph and badge came off" in flow:
        out.append(".github/workflows/nightly.yml says a deleted account's photograph is taken "
                   "down; it is unlinked and stays (Hidde, 2026-10-25).")
    # AND THE UNPUBLISHED ONES TOO (Hidde, 2026-11-12: "het hele idee is toch dat
    # we de bomen houden", "als we een boom niet approven maar nog 2 andere m
    # aanmelden we m alsnog goed kunnen keuren"): deleting an account removes
    # only the avatar from storage, never a photograph of a tree.
    settings = (root / "site/src/pages/account/settings.astro").read_text(encoding="utf-8")
    purge = settings[settings.find("function purgeFiles"):]
    purge = purge[:purge.find("\n  }\n")]
    if "sightings" in purge:
        out.append("site/src/pages/account/settings.astro: deleting an account deletes photographs of "
                   "trees; only the avatar goes, the trees stay (Hidde, 2026-11-12).")
    # The two apps, the same rule: their account deletion touches no sightings
    # bucket, directly or through a helper it calls (the iPhone's old
    # SightingSync.purge).
    def body(text, start):
        i = text.find(start)
        if i < 0:
            return None
        depth, j = 0, text.find("{", i)
        while j < len(text):
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            if depth == 0:
                return text[i:j + 1]
            j += 1
        return text[i:]
    for rel, start in (("ios/AncientTrees/AncientTrees/Kit/Account.swift", "func deleteAccount("),
                       ("android/app/src/main/java/app/ancienttrees/account/Account.kt", "fun deleteAccount(")):
        path = root / rel
        if not path.exists():
            continue
        fn = body(path.read_text(encoding="utf-8"), start)
        if fn is None:
            out.append("%s: no deleteAccount found; the check that it keeps photographs of trees cannot "
                       "read it (Hidde, 2026-11-12)." % rel)
            continue
        code = "\n".join(l for l in fn.splitlines() if not l.lstrip().startswith(("//", "*", "/*")))
        if re.search(r"sightings|purge\(", code):
            out.append("%s: deleteAccount deletes photographs of trees (the sightings or shared-sightings "
                       "bucket); only the avatar goes, the trees stay (Hidde, 2026-11-12)." % rel)
    return out


def check_notes_are_read_before_they_are_marked_read():
    """A note on a tree is marked read only by the run that read it.

    Found 2026-10-25: the knock ran `tree_notes.py --new --seen` into the
    Actions log, so every note was marked read and no run ever saw one; Hidde:
    "fix the tree notes bug so the night run actually reads new notes". The
    knock may count them (--waiting); --seen belongs to the agent that read them:
    the reader judge since 2026-12-28, when Hidde stopped the night run. Its
    brief must read them and its poll must wake it for one left waiting.
    Removing this check needs Hidde.
    """
    root = Path(__file__).resolve().parent.parent
    flow = (root / ".github/workflows/nightly.yml").read_text(encoding="utf-8")
    out = []
    if re.search(r"^\s*python3 scripts/tree_notes\.py[^\n]*--seen", flow, re.M):
        out.append(".github/workflows/nightly.yml marks tree notes read in a shell step; only the "
                   "run that read them may (rung 1, tree_notes.py --new then --seen).")
    brief = (root / "BRIEF_READER_JUDGE.md").read_text(encoding="utf-8")
    if "tree_notes.py --new" not in brief or "--seen" not in brief:
        out.append("BRIEF_READER_JUDGE.md no longer has the judge read new notes on trees "
                   "(tree_notes.py --new, then --seen), and nobody else does.")
    if "tree_notes.unread()" not in (root / "scripts/reader_poll.py").read_text(encoding="utf-8"):
        out.append("scripts/reader_poll.py no longer wakes the judge for a note left unread, so "
                   "one could wait for days (Hidde, 2026-10-25).")
    return out


def check_everything_sent_reaches_hidde():
    """The digest page shows everything readers sent since Hidde last looked.

    Hidde, 2026-10-25: "zorg dat ik vanaf nu elke dag bij de digest alles wat
    wordt ingestuurd zie". Submissions, tree notes and app-photo notes word for
    word (readers_in_full), counted from his last look (last_seen, set by
    `show_digest.py --seen`), never only from the digest's day, so a skipped
    morning hides nothing. Removing this check needs Hidde.
    """
    root = Path(__file__).resolve().parent.parent
    show = (root / "scripts/show_digest.py").read_text(encoding="utf-8")
    need = {"def last_seen(": "a record of when he last looked",
            "since_iso = last_seen()": "readers_in_full() counting from his last look",
            "md = readers_in_full(day)": "the page calling readers_in_full()",
            "def mark_seen(": "the --seen mark",
            "tree_notes?select": "notes on trees",
            "sightings?select": "app-photo notes",
            "submissions?select": "submissions",
            # Hidde, 2026-11-15: the Plus ideas were only counted ("Ja, toevoegen").
            "plus_answers?select": "the Plus answers and ideas"}
    return ["scripts/show_digest.py lost %s: the digest page must show everything readers sent since "
            "Hidde last looked (Hidde, 2026-10-25)." % why for frag, why in need.items() if frag not in show]


def check_every_reader_photo_reaches_hidde():
    """The digest page counts and links every reader photograph he has not seen.

    Hidde, 2026-10-25: "i want to see all photos even from existing trees ...
    het is echt kwalijk als ik niet weet van ambassadeurs of fotos of trees".
    The inspect page only ever showed photographs of new trees; 11 on existing
    trees had gone by without him. scripts/reader_photos.py builds the page and
    show_digest.py must run it. Removing this check needs Hidde.
    """
    root = Path(__file__).resolve().parent.parent
    show = (root / "scripts/show_digest.py").read_text(encoding="utf-8")
    if not (root / "scripts/reader_photos.py").exists() or '"reader_photos.py"' not in show:
        return ["scripts/show_digest.py no longer shows every reader photograph Hidde has not seen "
                "(scripts/reader_photos.py; Hidde, 2026-10-25)."]
    return []


def check_ambassador_requests_reach_hidde():
    """Every open ambassador request is its own row in the daily digest.

    Hidde, 2026-10-25: "ambassadeur aanvragen is ongeveer het belangrijkste
    wat er is", after New York (10-20) and Buçaco (10-22) never reached him:
    the 10-19 cut had silenced the only block that named them. The block must
    exist and run among the daily blocks, never quiet() or weekly. Removing
    this check needs Hidde.
    """
    root = Path(__file__).resolve().parent.parent
    digest = (root / "scripts/daily_digest.py").read_text(encoding="utf-8")
    if "def ambassador_requests_section(" not in digest or \
            "    block(ambassador_requests_section, today)" not in digest:
        return ["scripts/daily_digest.py no longer shows open ambassador requests among the daily "
                "blocks (Hidde, 2026-10-25: the most important thing there is)."]
    return []


def check_notifications_say_what_is_true():
    """A notification cannot be taken back, so what sends them is tested on every
    push (Hidde, 2026-12-21: "gaan we echt gekke dingen doen"): the caps, the
    quiet night, the switch, who is told what (scripts/test_push_send.py), the
    choice and the words in eight languages (scripts/test_push_trees.py), and
    each tree's lines. No network. Removing this check needs Hidde."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    out = []
    for t in ("test_push_send.py", "test_push_trees.py", "test_push_learn.py", "test_heads_up_mail.py", "test_weekly_mail.py",
              "test_feed_publish.py", "test_posed_lead.py"):  # the last: the brake (2026-12-21)
        r = subprocess.run([sys.executable, str(root / "scripts" / t)], capture_output=True,
                           text=True, cwd=root, timeout=120)
        if r.returncode:
            out.append("scripts/%s fails: %s" % (t, (r.stdout + r.stderr).strip().splitlines()[-1:]))
    sys.path.insert(0, str(root / "scripts"))
    import push_trees
    return out + push_trees.faults()


def check_the_first_tree_is_one_rule():
    """The tree that opens by itself on a new phone is picked by one sum, written
    in Swift, Kotlin and TypeScript (Hidde, 2026-12-28); each answers
    data/first-tree-cases.json, the phones in their own tests and the website's
    here (scripts/test_first_tree.py, no network)."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    r = subprocess.run([sys.executable, str(root / "scripts/test_first_tree.py")], capture_output=True, text=True, cwd=root, timeout=60)
    return ["scripts/test_first_tree.py fails: %s" % (r.stdout + r.stderr).strip()[-400:]] if r.returncode else []


def check_a_mail_link_opens():
    """A link to our own site in an outreach mail opens, or the mail is held.

    2026-12-28: 715 press mails waiting for January linked to tree pages the
    Google cut had removed four days earlier. Runs scripts/test_press_links.py
    (no network), which sends a batch through outreach_send.py with a dead link
    in it, and scripts/test_private_store.py: the repaired lists stay repaired
    when another folder pushes its older copy. And scripts/test_send_log.py:
    a mail's row stays in the send log when two sessions send in the same second
    (2027-01-02). Removing this check needs Hidde."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    out = []
    for t in ("test_press_links.py", "test_private_store.py", "test_send_log.py"):
        r = subprocess.run([sys.executable, str(root / "scripts" / t)],
                           capture_output=True, text=True, cwd=root, timeout=120)
        if r.returncode:
            out.append("scripts/%s fails: %s" % (t, (r.stdout + r.stderr).strip()[-400:]))
    return out


def check_nothing_mailed_is_lost():
    """What people mail us is never lost: every mailed photo gets an outcome
    per file, and their newest mail is not counted as answered by a reply of
    ours to an older one.

    Hidde, 2026-12-11: "wat gaat er systematisch mis ... ik merk dat je foto's
    vergeet" and "de waste mail is mij ook nooit ter ogen gekomen". Runs
    scripts/test_mail_photos.py and scripts/test_answers_newest.py (no network,
    under a second), and fails when the digest page stops showing the mailed
    photos row. Removing this check needs Hidde."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    out = []
    for t in ("test_mail_photos.py", "test_answers_newest.py"):
        r = subprocess.run([sys.executable, str(root / "scripts" / t)], capture_output=True,
                           text=True, cwd=root, timeout=120)
        if r.returncode:
            out.append("scripts/%s fails: %s" % (t, (r.stdout + r.stderr).strip().splitlines()[-1:]))
    src = (root / "scripts" / "show_digest.py").read_text(encoding="utf-8")
    if "rows.append(mailed_photos_row())" not in src:
        out.append("show_digest.py no longer shows the Mailed photos row on Hidde's digest page")
    return out


def check_a_readers_lead_is_never_lost():
    """A tree marked `lead` keeps its lead: scripts/test_lost_lead.py (no
    network). 2026-12-14, cop_064: the mark was pushed without the lead."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    r = subprocess.run([sys.executable, str(root / "scripts" / "test_lost_lead.py")],
                       capture_output=True, text=True, cwd=root, timeout=120)
    if r.returncode:
        return ["scripts/test_lost_lead.py fails: " + (r.stdout + r.stderr).strip()[-400:]]
    return []


def check_a_replaced_lead_is_the_same_tree():
    """A reader's photograph replaces ours only when it is the same tree or a
    source says ours was wrong, under its own file name:
    scripts/test_replaced_lead.py (no network). 2026-12-16, lon_048."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    r = subprocess.run([sys.executable, str(root / "scripts" / "test_replaced_lead.py")],
                       capture_output=True, text=True, cwd=root, timeout=120)
    if r.returncode:
        return ["scripts/test_replaced_lead.py fails: " + (r.stdout + r.stderr).strip()[-400:]]
    return []


def check_one_readers_whole_view_leads():
    """A reader's whole view may lead over their own close-up without a blind
    look, and only then: scripts/test_same_send_lead.py. 2026-12-27, sto_003."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    r = subprocess.run([sys.executable, str(root / "scripts" / "test_same_send_lead.py")],
                       capture_output=True, text=True, cwd=root, timeout=120)
    if r.returncode:
        return ["scripts/test_same_send_lead.py fails: " + (r.stdout + r.stderr).strip()[-400:]]
    return []


def check_a_new_photo_is_the_same_trunk():
    """A reader's photograph joins a tree's page only on a feature of the tree
    itself, never its setting, and with a blind second look agreeing:
    scripts/test_same_trunk.py (no network). 2026-12-17, nyc_146."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    r = subprocess.run([sys.executable, str(root / "scripts" / "test_same_trunk.py")],
                       capture_output=True, text=True, cwd=root, timeout=120)
    if r.returncode:
        return ["scripts/test_same_trunk.py fails: " + (r.stdout + r.stderr).strip()[-400:]]
    return []


def check_a_run_without_a_machine_is_no_verdict():
    """The quality table reads past a run GitHub had no machine for, and never
    past one that failed a step: scripts/test_quality_runs.py (no network).
    2026-12-25."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    r = subprocess.run([sys.executable, str(root / "scripts" / "test_quality_runs.py")],
                       capture_output=True, text=True, cwd=root, timeout=120)
    if r.returncode:
        return ["scripts/test_quality_runs.py fails: " + (r.stdout + r.stderr).strip()[-400:]]
    return []


def check_a_photo_that_became_its_own_tree_has_its_own_mail():
    """Its reader gets the question Hidde approved, by itself, never "the tree
    you added": scripts/test_own_page_mail.py (no network). 2026-12-25."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    r = subprocess.run([sys.executable, str(root / "scripts" / "test_own_page_mail.py")],
                       capture_output=True, text=True, cwd=root, timeout=120)
    if r.returncode:
        return ["scripts/test_own_page_mail.py fails: " + (r.stdout + r.stderr).strip()[-400:]]
    return []


def check_photographs_are_compared_by_a_script_too():
    """Plain bands wait until a judge looked, one picture never stands on two
    trees, and a further photograph or a new lead is compared with the page
    first, on every route: scripts/test_photo_checks.py and
    scripts/test_reader_extras.py; what neither judge can settle reaches Hidde's
    digest: scripts/test_ask_hidde.py (no network). Hidde, 2026-12-18, the
    Elephant-Trunk Fig of Tilaran ("Yes, do it all"). Removing this needs Hidde."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    out = []
    for name in ("test_photo_checks.py", "test_reader_extras.py", "test_ask_hidde.py"):
        r = subprocess.run([sys.executable, str(root / "scripts" / name)],
                           capture_output=True, text=True, cwd=root, timeout=120)
        if r.returncode:
            out.append("scripts/%s fails: %s" % (name, (r.stdout + r.stderr).strip()[-400:]))
    return out


def check_one_faulty_place_never_stops_the_site():
    """deploy.yml runs its four gates through scripts/hold_places.py, so a
    fault in one place holds that place and not the site (Hidde, 2026-12-15,
    "Ja, bouw dat"). Runs scripts/test_hold_places.py. Removing this needs Hidde."""
    import subprocess
    root = Path(__file__).resolve().parent.parent
    out = []
    deploy = (root / ".github" / "workflows" / "deploy.yml").read_text(encoding="utf-8")
    for g in ("preflight", "i18n", "build", "qa"):
        if "hold_places.py --gate %s\n" % g not in deploy:
            out.append("deploy.yml no longer runs the %s gate through hold_places.py" % g)
    if "name: held-places" not in deploy:
        out.append("deploy.yml no longer records the places it held back (held-places)")
    r = subprocess.run([sys.executable, str(root / "scripts" / "test_hold_places.py")],
                       capture_output=True, text=True, cwd=root, timeout=120)
    if r.returncode:
        out.append("scripts/test_hold_places.py fails: " + (r.stdout + r.stderr).strip()[-400:])
    return out


def check_fixed_bugs_reach_the_digest():
    """The digest shows what was fixed since Hidde last looked, and every
    fixed bug names the commit that fixed it (the date the table goes by).

    Hidde, 2026-11-20, "do i get an overview of the bugs fixed in dd?", then
    "Yes, add it": daily_digest.fixed_section() under the quality line. A
    data/code-audit.json row set `fixed` without `fixed_in` would never
    reach it. Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    out = []
    try:
        src = (root / "scripts" / "daily_digest.py").read_text(encoding="utf-8")
    except OSError:
        src = ""
    if "fixed = fixed_section(today)" not in src:
        out.append("scripts/daily_digest.py: the digest no longer shows the bugs fixed since Hidde's "
                   "last look (check_fixed_bugs_reach_the_digest).")
    try:
        rows = json.loads((root / "data" / "code-audit.json").read_text(encoding="utf-8")).get("findings") or []
    except (OSError, ValueError):
        rows = []
    for r in rows:
        if r.get("status") == "fixed" and not r.get("fixed_in"):
            out.append(f"data/code-audit.json: {r.get('id')} is fixed without `fixed_in` (the commit), "
                       "so the digest's Fixed table cannot date it (check_fixed_bugs_reach_the_digest).")
    return out


def check_the_quality_line_stays_in_the_digest():
    """The quality line sits under Hidde's numbers, on DATA.md and on the
    digest page, with every input it was given.

    Hidde, 2026-11-04: "I'd rather have some sort of overview and a green,
    red, or orange light somewhere in the daily digest than more text. I
    don't want to have to look at it if everything's green." And the same
    afternoon, "please add the three quality lines": the site-up check, page
    speed and the libraries' security alerts. This holds the line in the
    digest (daily_digest.py inserts it right under the headline, show_digest.py
    redraws it with lights), each input in scripts/quality.py, the page's
    error reporter in Base.astro, the outside check, the speed measure and
    Dependabot's config. Review due by date, never by weekday, rides along.
    Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent

    def text(rel):
        try:
            return (root / rel).read_text(encoding="utf-8")
        except OSError:
            return ""
    need = [
        ("scripts/daily_digest.py", "blocks.insert(1, quality_section(today))", "the line under his numbers"),
        ("scripts/show_digest.py", "quality_html()", "the lights on the digest page"),
        ("scripts/quality.py", "ci_cell(\"deploy.yml\"", "the web build on main"),
        ("scripts/quality.py", "ci_cell(\"ios.yml\"", "the iOS build on main"),
        ("scripts/quality.py", "review_cells(today)", "the code and fresh-eyes reviews being current"),
        ("scripts/quality.py", "bug_cell(\"WEB\"", "open web bugs"),
        ("scripts/quality.py", "bug_cell(\"APP\"", "open app bugs"),
        ("scripts/quality.py", "ios_live()", "app crashes"),
        ("scripts/quality.py", "web_live()", "website errors"),
        ("scripts/quality.py", "uptime_cell(now)", "the site-up check"),
        ("scripts/quality.py", "speed_cell()", "page speed"),
        ("scripts/quality.py", "security_cell(now)", "the libraries' security alerts"),
        ("scripts/quality.py", "backup_cell(now)", "the database backup"),
        (".github/workflows/db-backup.yml", "pg_dump", "the weekly database backup"),
        ("site/src/layouts/Base.astro", "<Fragment set:html={WEB_ERRORS_JS} />", "every page reporting its errors"),
        (".github/workflows/uptime.yml", "ancienttrees.app", "the outside site-up check"),
        (".github/workflows/page-speed.yml", "page_speed.py --if-due", "the weekly page speed measure"),
        (".github/dependabot.yml", "package-ecosystem: \"npm\"", "security updates for the site's libraries"),
        (".github/workflows/review.yml", "scripts/review_due.py", "the weekly fresh-eyes review"),
        (".github/workflows/review.yml", "-ge 7 ]", "the code review due after seven days, not on a weekday"),
        ("scripts/quality.py", "compliance_cell(today)", "the weekly compliance review and the privacy page check"),
        (".github/workflows/review.yml", "BRIEF_COMPLIANCE.md", "the weekly compliance review"),
    ]
    out = []
    for rel, needle, what in need:
        if needle not in text(rel):
            out.append("%s no longer carries %s (`%s`): the digest's quality line "
                       "(Hidde, 2026-11-04)." % (rel, what, needle))
    return out


def check_the_privacy_page_names_what_we_store():
    """Every table in supabase/, every service that handles reader data and
    every part GDPR article 13 asks for is named on the privacy page.

    Hidde, 2026-11-10, after a compliance audit found the page six weeks
    behind the product: "hoe dichten we dit gat". The rules and the map live
    in scripts/privacycheck.py and data/privacy-map.json; a new table fails
    here until the privacy page says what it stores. Removing this check
    needs Hidde."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        import privacycheck
    except Exception as e:
        return ["scripts/privacycheck.py cannot be imported (%s)" % e]
    return ["%s (compliance audit, 2026-11-10)" % p for p in privacycheck.problems()]


def deleted_photograph_faults(texts):
    """[fault] for {file name: source}."""
    # Where each surface deletes a reader's own sighting: the function (or the
    # handler) from its opening words to its closing ones.
    places = (("SightingSync.swift", "static func remove(", "sightings.deleted(id)", "deletePublicCopy("),
              ("SightingSync.swift", "func deletePublicCopy(", "\n    }\n", "bucket: sharedBucket"),
              ("MyTrees.kt", "suspend fun remove(", "return ok", 'deleteObject("shared-sightings"'),
              ("add-photo-js.ts", "[data-own-del-yes]", "dropShot(fig)", "/object/shared-sightings/' + path, { method: 'DELETE'"),
              ("edit-tree-js.ts", "$('.et-remove')", "ctx.onRemoved(", "/object/shared-sightings/' + gone.photo, { method: 'DELETE'"))
    out = []
    for name, start, end, need in places:
        text = texts.get(name, "")
        i = text.find(start)
        j = text.find(end, i) if i >= 0 else -1
        if j < 0:
            out.append("%s: the place where a reader deletes their own photograph (%s) was not found, so nothing "
                       "checks that its public copy goes too (2026-12-23)." % (name, start))
            continue
        code = "\n".join(l for l in text[i:j].splitlines() if not l.lstrip().startswith(("//", "*", "/*")))
        if need not in code:
            out.append("%s: a reader deletes their own photograph and the copy in the PUBLIC bucket "
                       "shared-sightings stays behind (2026-12-23)." % name)
    return out


def check_a_deleted_photograph_leaves_the_public_bucket():
    """Deleting your own photograph takes its public copy with it, everywhere.

    Found 2026-12-23 while testing with our own account: the iPhone and the
    website deleted the row and the private file and left
    shared-sightings/<user>/<sighting>.jpg readable by anyone with the
    address. The tile in shared-thumbs follows on the next run of
    shared_thumbs.py. A photograph published on a tree's page lives in the
    photos bucket and stays. Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    files = ("ios/AncientTrees/AncientTrees/Kit/SightingSync.swift",
             "android/app/src/main/java/app/ancienttrees/account/MyTrees.kt",
             "site/src/lib/add-photo-js.ts", "site/src/lib/edit-tree-js.ts")
    return deleted_photograph_faults({Path(f).name: (root / f).read_text(encoding="utf-8")
                                      for f in files if (root / f).exists()})


def check_web_add_photo_is_shared():
    """A photograph sent from a tree page on the website says `shared: true`.

    Found 2026-11-11 when Hidde asked why a week brought no photos: the only
    two photographs ever sent from the website (Padua 11-01, Lisbon 11-10) were
    stored unshared, because the web insert left the field to the column's
    default, which is false in production. The inbox and the photos page read
    shared rows only, so both sat unseen while the page had told the sender
    "we look at every photograph". The app has always sent it explicitly
    (SightingSync.push, Android Collector). Removing this check needs Hidde."""
    src = Path(__file__).resolve().parent.parent / "site" / "src" / "lib" / "add-photo-js.ts"
    try:
        text = src.read_text(encoding="utf-8")
    except OSError:
        return ["site/src/lib/add-photo-js.ts is missing"]
    out = []
    if "/rest/v1/sightings', {" in text and "shared: true" not in text:
        out.append("site/src/lib/add-photo-js.ts inserts a sighting without shared: true, "
                   "so the photograph never reaches the inbox (2026-11-11)")
    # And a photograph is a visit, whichever button sent it (2026-11-12: the
    # Lisbon photographer's profile showed nothing under Collected, because only
    # the collect flow ticked the tree). The tick must not sit inside the
    # `if (collecting` branch.
    if "window.atPushVisited && !(window.atHasVisited && window.atHasVisited(treeId))" not in text:
        out.append("site/src/lib/add-photo-js.ts: a photograph sent with Add photo no longer "
                   "ticks the tree as collected, as the app does (2026-11-12)")
    return out


def check_a_sign_in_ends_where_the_tap_was_going():
    """A sign-in asked for by a tap ends where that tap was going.

    Hidde, 2026-11-12: a name in the home page's New from visitors row asked
    for a sign-in and the sign-in came back to the home page, not to the
    profile ("als je inlogt kom je op de pagina waar ze al op hadden
    geklikt"). Two causes: Supabase returns to redirect_to, a path without its
    query, so /profile?u=X came back as /profile; and the name's gate kept no
    note of where it was going. CONVENTIONS.md "Where you land after signing
    in": the act that asked is finished. Removing this check needs Hidde.

    Web: the sheet writes the exact address (back) into the pending act and
    the head relays to it; the visitors row passes kind 'visitor'.
    iPhone and Android: the visitor name's sign-in carries a job that opens
    the profile (nudge.require(...) { ... } / act.signIn { ... }).
    """
    root = Path(__file__).resolve().parent.parent
    out = []
    lib = root / "site" / "src" / "lib"
    si = (lib / "signin-js.ts").read_text(encoding="utf-8")
    if "back: location.pathname + location.search + location.hash" not in si:
        out.append("signin-js.ts: the sign-in sheet no longer keeps the address it was opened on (2026-11-12)")
    if "location.replace(dest)" not in si or "r.relay" not in si:
        out.append("signin-js.ts: the head no longer returns a sign-in to the page it was asked from (2026-11-12)")
    vr = (lib / "visitors-row-js.ts").read_text(encoding="utf-8")
    if "kind: 'visitor'" not in vr or "atGoVisitor" not in vr:
        out.append("visitors-row-js.ts: a visitor's name asks for a sign-in without keeping whose profile it opens (2026-11-12)")
    # The tile is 180 to 200 px wide; a bigger number in `sizes` makes every
    # laptop fetch the 800 px file for it (489 KB for a 191 px tile, 2026-12-20).
    if "nfvImg(u, '(max-width: 800px) 180px, 200px'" not in vr:
        out.append("visitors-row-js.ts: feedImg's sizes are not the tile's own width (180 px, 200 px from 800), so the browser fetches a file too big for it")
    home = root / "ios" / "AncientTrees" / "AncientTrees" / "Screens" / "Home.swift"
    if home.exists():
        t = home.read_text(encoding="utf-8")
        i = t.find("private func openVisitor(")
        body = t[i:t.find("\n    }\n", i)] if i > -1 else ""
        if "nudge.require(.general) {" not in body or ".person(" not in body:
            out.append("Home.swift: a visitor's name signs in without opening the profile after (2026-11-12)")
    disc = root / "android" / "app" / "src" / "main" / "java" / "app" / "ancienttrees" / "ui" / "Discover.kt"
    if disc.exists():
        t = disc.read_text(encoding="utf-8")
        i = t.find("val openVisitor:")
        body = t[i:i + 900] if i > -1 else ""
        if "act.signIn {" not in body or "openPerson" not in body:
            out.append("Discover.kt: a visitor's name signs in without opening the profile after (2026-11-12)")
    return out


def check_sightings_link_asks_only_for_real_rows():
    """sightings_link.py puts every contributor photograph's sighting id in one
    id=in.() query. A mailed tip ("tip-692") or a second frame ("<uuid>-extra-1")
    made that query a 400, the knock's continue-on-error hid it, and no reader's
    new tree reached New from visitors or got linked in the app (Hidde,
    2026-11-15: "waarom is de lijst dan nog zo t zelfde"). Every id it asks
    for must be a bare uuid. Removing this check needs Hidde."""
    import re
    import sys as _sys
    root = Path(__file__).resolve().parent.parent
    _sys.path.insert(0, str(root / "scripts"))
    import sightings_link
    bad = [s for s in sightings_link.wanted()
           if not re.fullmatch(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", s)]
    return ["sightings_link.py would ask Supabase for %d id(s) that are no sightings row (%s), "
            "which fails the whole link (2026-11-15)" % (len(bad), ", ".join(bad[:3]))] if bad else []


def check_a_photo_is_a_visit_on_every_surface():
    """A photograph of one of our trees ticks it as collected, on every surface.

    Hidde, 2026-11-12: "je kan niet een foto hebben zonder er te zijn geweest
    ... waar je hem ook vandaan komt (van web, Android, wherever)". The web half
    is check_web_add_photo_is_shared; this is the two apps. A reader's NEW tree
    gets its tree id only when we publish it, and scripts/sightings_link.py
    ticks those on every knock. Removing this check needs Hidde.

    iPhone: every sightings.record(...) that carries a tree id (not treeId: nil)
    sits after a saved.toggleVisited in the same function (CollectSheet.claim).
    Android: a sighting with a tree id is only ever sent through
    Collector.collecting (Collector.collect until 2026-12-27), the work PhotoSends
    runs, which is only done once tick() landed; every direct Collector.send passes
    null as the tree.
    """
    import re
    root = Path(__file__).resolve().parent.parent
    out = []
    for p in (root / "ios" / "AncientTrees" / "AncientTrees").rglob("*.swift"):
        text = p.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"sightings\.record\(treeId:\s*([^,]+),", text):
            if m.group(1).strip() == "nil":
                continue
            fn = text.rfind("func ", 0, m.start())
            if "toggleVisited(" not in text[fn:m.start()]:
                out.append("%s: a photograph of one of our trees is recorded without "
                           "saved.toggleVisited before it, so it never reaches Collected (2026-11-12)"
                           % p.relative_to(root))
    android = root / "android" / "app" / "src" / "main" / "java"
    if android.exists():
        for p in android.rglob("*.kt"):
            text = p.read_text(encoding="utf-8", errors="replace")
            for m in re.finditer(r"Collector\.send\(([^)]*)\)", text):
                args = [a.strip() for a in m.group(1).split(",")]
                if len(args) >= 3 and args[2] != "null":
                    out.append("%s: Collector.send with a tree id skips the tick; use Collector.collecting "
                               "(2026-11-12)" % p.relative_to(root))
        col = android / "app" / "ancienttrees" / "account" / "Collector.kt"
        if col.exists():
            t = col.read_text(encoding="utf-8")
            start = t.find("fun collecting(")
            body = t[start:t.find("\n    }\n", start)] if start >= 0 else ""
            code = re.sub(r"//[^\n]*", "", body)
            if not re.search(r"\bticked = ticked \|\| tick\(account, treeId\)\s+up && ticked\s", code):
                out.append("android Collector.collecting no longer ends in tick(), so a photograph "
                           "of one of our trees is not collected (2026-11-12)")
    return out


def check_every_register_has_a_public_name():
    """/sources printed our import notes as register names ("filtered to
    REMARQUABLE IS NOT NULL", "verbatim wording as specified above"). Hidde
    saw it (2026-12-23). Every register gets a line written for readers in
    PUBLIC_CREDIT, site/src/lib/sources.ts."""
    src = Path("site/src/lib/sources.ts").read_text(encoding="utf-8")
    block = src.split("const PUBLIC_CREDIT", 1)[-1].split("\n};", 1)[0]
    return [f"data/registers/{f.name} has no line in PUBLIC_CREDIT (site/src/lib/sources.ts): "
            "/sources would print the import note as its name"
            for f in sorted(Path("data/registers").glob("*.json"))
            if f'"{f.stem}": {{' not in block]


def check_a_readers_words_go_public_only_after_the_field_said_so():
    """scripts/reader_text_notes.py turns the words a reader typed with the
    tree they sent into their note on its page (Hidde, 2026-11-15: "Ja, bouw
    het", "maar zeg dus ook dat het openbaar wordt"). Words typed before the
    field said they show on the page stay private; a bare link is not a note;
    a surface with no date set publishes nothing. Removing this check needs Hidde."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import importlib
    try:
        rtn = importlib.import_module("reader_text_notes")
    except Exception as e:
        return [f"reader_text_notes.py does not import: {e}"]
    errs = []
    since = "2026-11-15T21:00:00+00:00"
    if rtn.eligible("A huge old oak", "2026-11-15T20:59:00+00:00", since) is not None:
        errs.append("words typed before the field said they are public would be published")
    if rtn.eligible("A huge old oak", "2026-11-16T09:00:00+00:00", since) != "A huge old oak":
        errs.append("words typed after the field said so are not published")
    if rtn.eligible("famousredwoods.com/giant_tree/", "2026-11-16T09:00:00+00:00", since) is not None:
        errs.append("a bare link would become a note")
    if rtn.eligible("A huge old oak", "2026-11-16T09:00:00+00:00", None) is not None:
        errs.append("a surface whose field does not say so yet would publish")
    for line in ("Shows on the tree's page",):
        if line not in Path("site/src/pages/contribute.astro").read_text(encoding="utf-8"):
            errs.append(f"the website's form no longer says '{line}' under its words field")
    if "Shows on the tree's page" not in Path(
            "ios/AncientTrees/AncientTrees/Screens/TreeDetail.swift").read_text(encoding="utf-8"):
        errs.append("the app's 'What makes this tree special?' no longer says it shows on the page")
    return errs


def check_a_pull_keeps_unpushed_send_lines():
    """private_store.py pull never throws away a send-log line written here
    and not pushed yet (2026-11-15: a reply's line was lost that way, and the
    one-mail-a-day guard stopped knowing the reader had been mailed). Runs
    pull() in a temp folder against a fake remote: a local line survives, and
    with no local change the remote still wins. Removing this check needs Hidde."""
    import tempfile
    import importlib
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        ps = importlib.import_module("private_store")
    except Exception as e:
        return ["private_store.py does not import (%s)" % str(e)[:80]]
    saved = {k: getattr(ps, k) for k in ("ROOT", "_snapshot", "_save_snapshot", "remote")}
    out = []
    try:
        tmp = tempfile.mkdtemp()
        ps.ROOT = tmp
        path = "data/outreach-sent.json"
        os.makedirs(os.path.join(tmp, "data"))
        base = json.dumps({"sent": [{"date": "d", "to": "a"}]}, indent=1) + "\n"
        remote_txt = json.dumps({"sent": [{"date": "d", "to": "a"}, {"date": "d", "to": "b"}]}, indent=1) + "\n"
        ps._snapshot = lambda: {path: ps._hash(base)}
        ps._save_snapshot = lambda s: None
        ps.remote = lambda keys=None: {path: remote_txt}
        with open(os.path.join(tmp, path), "w") as fh:
            fh.write(json.dumps({"sent": [{"date": "d", "to": "a"}, {"date": "d", "to": "local"}]}, indent=1) + "\n")
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            ps.pull()
        got = {s["to"] for s in json.load(open(os.path.join(tmp, path)))["sent"]}
        if got != {"a", "b", "local"}:
            out.append("private_store.py pull overwrote a send-log line that was not pushed (%s)" % sorted(got))
        with open(os.path.join(tmp, path), "w") as fh:
            fh.write(base)
        with contextlib.redirect_stdout(io.StringIO()):
            ps.pull()
        got = {s["to"] for s in json.load(open(os.path.join(tmp, path)))["sent"]}
        if got != {"a", "b"}:
            out.append("private_store.py pull no longer takes the remote when nothing changed here (%s)" % sorted(got))
    finally:
        for k, v in saved.items():
            setattr(ps, k, v)
    return out


def check_no_daily_cap_on_reader_mail():
    """The daily mail cap is for outreach only (Hidde, 2026-11-15: "de limiet
    moet niet staan voor interne mails alleen voor outreach"). On the Guardian
    day the cap in contributor_reply.py, which counted every logged mail of the
    day, held fourteen answers to readers. The scripts that answer what a
    reader sent us, or tell them their tree or photo is live, carry no cap;
    outreach_send.py keeps one and counts only its own first-contact mails.
    Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent / "scripts"
    out = []
    for name in ("contributor_reply.py", "tree_approved.py", "ambassador.py",
                 "sightings_publish.py", "tree_notes.py"):
        p = root / name
        if p.exists() and re.search(r"DAILY_CAP|daily cap of", p.read_text(encoding="utf-8")):
            out.append("%s carries a daily mail cap; the cap is for outreach only "
                       "(outreach_send.py)" % name)
    src = (root / "outreach_send.py").read_text(encoding="utf-8")
    if '"via": "outreach_send"' not in src or 's.get("via") == "outreach_send"' not in src:
        out.append("outreach_send.py's daily cap must count only its own first-contact mails "
                   "(the `via` field), not every mail in the send log")
    return out


def check_every_supabase_read_pages():
    """No script reads a Supabase table in one request (Hidde, 2026-11-30: "ik
    wil geen alarm ik wil dat dit niet meer gebeurd"). PostgREST stops at
    1,000 rows without a word; the reader intake read the oldest 1,000 shared
    sightings and sixteen readers' trees went unjudged for a night and a
    morning while every check stayed green. Every helper that GETs a table
    hands it to scripts/supa_page.py, and a limit= above 1,000 is refused
    (the server cuts it). Rule and allow list: scripts/supa_readcheck.py.
    Removing this check needs Hidde."""
    import supa_readcheck
    return ["%s: reads a Supabase table in one request (stops at 1,000 rows); "
            "go through supa_page.read_all" % s for s in supa_readcheck.suspects()]


def check_a_website_tree_says_approved_on_my_trees():
    """A tree a reader added on the website and we published reads "Approved"
    on their own My trees page, mail or no mail (2026-11-16: the Arbour Oak's
    reader signed in with Google on a dead domain, the congratulation bounced,
    and their page still said "Sent", as it did for all twelve website trees).
    tree_approved.py sets the submissions row's outcome, which my-trees-js.ts
    reads. Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    src = (root / "scripts" / "tree_approved.py").read_text(encoding="utf-8")
    js = (root / "site" / "src" / "lib" / "my-trees-js.ts").read_text(encoding="utf-8")
    out = []
    if "def mark_tip_published" not in src or "mark_tip_published(sid" not in src \
            or '"outcome": "changed"' not in src or '"replied_at"' not in src:
        out.append("tree_approved.py must mark a published website tree's submissions row "
                   "(outcome changed, reply_text, replied_at) so My trees says Approved")
    if "changed: 'published'" not in js:
        out.append("my-trees-js.ts no longer maps outcome 'changed' to Approved; "
                   "tree_approved.py's mark_tip_published relies on it")
    return out


def check_one_mail_route_rule():
    """Signed where it matters, Gmail for the rest (Hidde, 2026-11-16): Yahoo's
    servers and first mails to strangers go through Resend, mail a person asked
    for through Gmail, each route standing in for the other. The rule lives in
    scripts/mailer.py and, for Supabase's sign-in and welcome mail, in
    supabase/functions/send-email/index.ts. The Yahoo list is written in both
    and must be the same list; and every script that mails a reader says it is
    EXPECTED mail, so a press day never spends Resend's allowance on them.
    Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    out = []
    py = (root / "scripts" / "mailer.py").read_text(encoding="utf-8")
    ts_path = root / "supabase" / "functions" / "send-email" / "index.ts"
    m_py = re.search(r"YAHOO_FAMILY = \(([^)]*)\)", py)
    if not m_py:
        return ["mailer.py has no YAHOO_FAMILY list"]
    if not ts_path.exists():
        return ["supabase/functions/send-email/index.ts is missing (Supabase's mail hook)"]
    m_ts = re.search(r"YAHOO_FAMILY = \[([^\]]*)\]", ts_path.read_text(encoding="utf-8"))
    if not m_ts:
        return ["the send-email hook has no YAHOO_FAMILY list"]
    a = set(re.findall(r'"([a-z]+)"', m_py.group(1)))
    b = set(re.findall(r'"([a-z]+)"', m_ts.group(1)))
    if a != b:
        out.append("the Yahoo list differs: mailer.py has %s, the hook has %s"
                   % (sorted(a - b) or "-", sorted(b - a) or "-"))
    ts = ts_path.read_text(encoding="utf-8")
    for d in ("privaterelay.appleid.com", "btinternet.com"):
        if '"%s"' % d not in py or '"%s"' % d not in ts:
            out.append("%s must go through Resend in both mailer.py and the hook "
                       "(Apple's relay and BT bounce unsigned mail, 2026-11-17)" % d)
    for name in ("contributor_reply.py", "sightings_publish.py", "ambassador.py"):
        src = (root / "scripts" / name).read_text(encoding="utf-8")
        for call in re.findall(r"mailer\.connect\([^)]*\)", src):
            if "mailer.EXPECTED" not in call:
                out.append("%s calls %s without kind=mailer.EXPECTED (reader mail goes "
                           "through Gmail, Resend only for Yahoo)" % (name, call))
    return out


def check_no_script_mails_through_google():
    """No script mails through a Google mailbox (Hidde, 2026-11-23 and
    2026-11-24: Google blocked his Gmail after a week of machine mail through
    it, and the next day the night run still sent 100 through Workspace).
    GOOGLE_ROUTE stays False in scripts/mailer.py, outreach_send.py opens
    mailer with google=False, and no script outside mailer.py passes
    google=True or opens its own SMTP connection. Only the sign-in hook in
    supabase/ keeps Gmail as a fallback when Resend is down. Flipping
    GOOGLE_ROUTE or removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    out = []
    py = (root / "scripts" / "mailer.py").read_text(encoding="utf-8")
    if not re.search(r"^GOOGLE_ROUTE = False\s*$", py, re.M):
        out.append("scripts/mailer.py must say GOOGLE_ROUTE = False (no script mails "
                   "through Google; flipping it needs Hidde)")
    send = (root / "scripts" / "outreach_send.py").read_text(encoding="utf-8")
    calls = re.findall(r"mailer\.connect\((?:[^()]|\([^()]*\))*\)", send)
    if not calls:
        out.append("outreach_send.py no longer calls mailer.connect; check its route by hand")
    for call in calls:
        if "google=False" not in call:
            out.append("outreach_send.py calls %s without google=False" % " ".join(call.split()))
    skip = {"mailer.py", "qa.py", "test_mailer.py"}
    for f in sorted((root / "scripts").rglob("*.py")):
        if f.name in skip:
            continue
        src = f.read_text(encoding="utf-8", errors="ignore")
        rel = f.relative_to(root)
        if re.search(r"google\s*=\s*True", src):
            out.append("%s passes google=True to the mailer (no script mails through Google)" % rel)
        if re.search(r"smtplib\.SMTP(_SSL)?\(", src):
            out.append("%s opens its own SMTP connection; mail goes through mailer.py" % rel)
    return out


def check_no_address_in_a_public_log():
    """No workflow prints a person's address (2026-12-29). On GitHub
    scripts/log_safe.py turns every address into a code. This holds its
    two doors: PYTHONPATH in every workflow that runs a script, install() in
    mailer.py; nothing writes around it; and scripts/test_log_safe.py prints
    an address through both and fails when one comes out."""
    root = Path(__file__).resolve().parent.parent
    out = []
    want = re.compile(r'^env:\n(?:(?:[ ]+.*|\s*#.*)?\n)*?  PYTHONPATH: "scripts/ci:\.\./scripts/ci"\s*$', re.M)
    for f in sorted((root / ".github" / "workflows").glob("*.y*ml")):
        src = f.read_text(encoding="utf-8")
        if not re.search(r"\bpython3?\b|scripts/\w+\.sh", src):
            continue
        if not want.search(src):
            out.append('%s runs a script without PYTHONPATH: "scripts/ci:../scripts/ci" in its '
                       "top-level env, so it can print an address in a public log "
                       "(scripts/log_safe.py)" % f.name)
        if len(re.findall(r"PYTHONPATH\s*[:=]", src)) > 1 or re.search(r"python3? +-[A-Za-z]*[IES]", src):
            out.append("%s sets PYTHONPATH a second time or runs python with -I, -E or -S, "
                       "which skips scripts/log_safe.py" % f.name)
    if not re.search(r"^log_safe\.install\(\)", (root / "scripts" / "mailer.py").read_text(encoding="utf-8"), re.M):
        out.append("scripts/mailer.py no longer calls log_safe.install()")
    for f in sorted((root / "scripts").rglob("*.py")):
        if f.name != "qa.py" and re.search(r"(sys\.(__)?std(out|err)(__)?\.buffer|sys\.__std(out|err)__|os\.write\([12],)",
                                           f.read_text(encoding="utf-8", errors="ignore")):
            out.append("%s writes around scripts/log_safe.py; use print" % f.relative_to(root))
    r = subprocess.run([sys.executable, str(root / "scripts" / "test_log_safe.py")],
                       capture_output=True, text=True, cwd=root, timeout=120)
    if r.returncode:
        out.append("scripts/test_log_safe.py fails: %s" % (r.stdout + r.stderr).strip()[-400:])
    return out


def check_nobody_reaches_the_public_repo():
    """The two nets of 2026-12-29 (Hidde: "Ja, bouw ze") stay up: every push is
    read by scripts/publiccheck.py, called from here because a worktree runs
    the hook of the main folder, which can be days old; and outsider.yml looks from outside every
    week, watched by health.py. Runs both tests. Removing one needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    out = []
    for f, want, why in (
            ("scripts/hooks/pre-push", "scripts/qa.py --source-only", "no longer reads a push for people's addresses"),
            (".github/workflows/outsider.yml", "python3 scripts/outsider.py", "no longer looks from outside"),
            (".github/workflows/outsider.yml", "cron:", "no longer runs every week"),
            ("scripts/health.py", '"outsider.yml"', "no longer watches the look from outside")):
        p = root / f
        if not p.is_file() or want not in p.read_text(encoding="utf-8"):
            out.append("%s %s" % (f, why))
    r = subprocess.run([sys.executable, str(root / "scripts" / "publiccheck.py")], capture_output=True, text=True, cwd=root, timeout=60)
    if r.returncode:
        out.append((r.stdout + r.stderr).strip()[-900:])
    for t in ("test_publiccheck.py", "test_outsider.py"):
        r = subprocess.run([sys.executable, str(root / "scripts" / t)], capture_output=True, text=True, cwd=root, timeout=120)
        if r.returncode:
            out.append("scripts/%s fails: %s" % (t, (r.stdout + r.stderr).strip()[-400:]))
    return out


def check_the_storage_warning_is_wired():
    """Red from 70% of Supabase's file storage (Hidde, 2026-12-30: "Bouw de
    waarschuwing"): measured daily, read by health.py and the digest."""
    root = Path(__file__).resolve().parent.parent
    out = []
    for f, want in ((".github/workflows/data-digest.yml", "scripts/storage_room.py --record"),
                    (".github/workflows/data-digest.yml", "git add data/storage-room.json"),
                    ("scripts/health.py", "storage_room.assess("),
                    ("scripts/daily_digest.py", "storage_room.assess(")):
        if want not in (root / f).read_text(encoding="utf-8"):
            out.append("%s no longer has `%s`: nobody hears when the file storage fills up" % (f, want))
    r = subprocess.run([sys.executable, str(root / "scripts" / "test_storage_room.py")], capture_output=True, text=True, cwd=root, timeout=60)
    if r.returncode:
        out.append("scripts/test_storage_room.py fails: " + (r.stdout + r.stderr).strip()[-400:])
    return out


def check_google_is_touched_through_one_door():
    """Nothing gets enthusiastic with Google again (Hidde, 2026-11-24: "kunnen
    we ook iets inbouwen dat we niet ergens anders enthousiast dingen met
    google doen die ons weer gebanned kan krijgen?"). Google disabled the
    Gmail after weeks of machine traffic that each script had added a piece
    of: hundreds of mails a day, ~125 mailbox logins a day from GitHub's
    servers, one login per mail filed in Sent. So:
    - only scripts/google_gate.py opens an IMAP connection;
    - every script that names a Google host (imap/smtp.gmail.com,
      googleapis.com, accounts.google.com) has a row in data/google-touch.json;
    - the ledger's mailbox logins a day stay within its budget.
    Raising the budget or removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    out = []
    try:
        led = json.loads((root / "data" / "google-touch.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return ["data/google-touch.json is missing or unreadable (%s)" % e.__class__.__name__]
    listed = {r.get("script") for r in led.get("touches", [])}
    google = re.compile(r"imap\.gmail\.com|smtp\.gmail\.com|googleapis\.com|accounts\.google\.com")
    skip = {"google_gate.py", "qa.py"}
    for f in sorted((root / "scripts").glob("*.py")):
        if f.name in skip or f.name.startswith("test_"):
            continue
        src = f.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"IMAP4(_SSL)?\(", src):
            out.append("scripts/%s opens its own IMAP connection; log in to Google through "
                       "google_gate.mailbox() (one connection a run, a ceiling)" % f.name)
        if (google.search(src) or "google_gate" in src) and f.name not in listed:
            out.append("scripts/%s touches Google but has no row in data/google-touch.json "
                       "(where it runs, how often a day)" % f.name)
    total = sum(int(r.get("logins_per_day", 0) or 0) for r in led.get("touches", []))
    budget = int(led.get("mailbox_logins_per_day_budget", 0) or 0)
    if total > budget:
        out.append("data/google-touch.json adds up to %d Google mailbox logins a day, over its "
                   "budget of %d; raising it needs Hidde" % (total, budget))
    return out


def check_one_email_domain_list():
    """"Did you mean ...?" under the email field (Hidde, 2026-11-16; CONVENTIONS.md
    "A mistyped email address") runs on three surfaces from one list,
    data/email-domains.json: the website reads it at build time, the iPhone
    (Kit/EmailSuggest.swift) and Android (account/EmailSuggest.kt) carry copies
    between DOMAINS-BEGIN and DOMAINS-END. A copy that drifts would suggest a
    different address on one surface than on another. Removing this check
    needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    want = set(json.loads((root / "data" / "email-domains.json").read_text(encoding="utf-8"))["domains"])
    out = []
    # The sign-in mail hook carries a copy too (2026-11-18): it refuses an
    # address whose domain is a typo of a listed one and takes no mail.
    for rel in ("ios/AncientTrees/AncientTrees/Kit/EmailSuggest.swift",
                "android/app/src/main/java/app/ancienttrees/account/EmailSuggest.kt",
                "supabase/functions/send-email/index.ts"):
        p = root / rel
        if not p.exists():
            out.append("%s is missing (the app's copy of data/email-domains.json)" % rel)
            continue
        m = re.search(r"DOMAINS-BEGIN(.*?)DOMAINS-END", p.read_text(encoding="utf-8"), re.S)
        got = set(re.findall(r'"([^"]+)"', m.group(1))) if m else set()
        if got != want:
            out.append("%s's domain list differs from data/email-domains.json (missing %s, extra %s); "
                       "copy it in again" % (rel, sorted(want - got)[:5] or "-", sorted(got - want)[:5] or "-"))
    return out


def check_the_copyright_route_holds():
    """Somebody whose photograph is on the site can tell us, without an
    account, from every page, and the notice is acted on within a day.

    Hidde, 2026-12-06, after a former story-platform founder warned about
    photo-claim agencies: "timmer dit traject echt helemaal goed dicht", then
    "maar ga dit allemaal doen!". EU hosting protection (DSA art. 6) holds only
    while a host acts fast once it knows, and art. 16 asks for an easy notice
    route; every reference product has one (CONVENTIONS.md "A photograph
    somebody says is theirs"). The chain: the footer link on every page, the
    form at /contribute?kind=copyright marking its message "Copyright notice",
    the terms saying so, the judge woken by it (reader_poll.py), late after a
    day (reader_backlog.py), and scripts/copyright_claims.py reading the same
    mark. Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    out = []

    def has(rel, *needles):
        try:
            text = (root / rel).read_text(encoding="utf-8")
        except OSError:
            out.append("%s is missing (the copyright notice route)" % rel)
            return
        for n in needles:
            if n not in text:
                out.append("%s no longer carries %r: the copyright notice route is broken "
                           "(Hidde, 2026-12-06)" % (rel, n))

    has("site/src/layouts/Base.astro", '/contribute?kind=copyright', "t.copyright")
    has("site/src/pages/contribute.astro", "copyright: 'copyright'", "'Copyright notice", "sg-faith")
    has("site/src/pages/terms.astro", "/contribute?kind=copyright")
    has("site/src/pages/privacy.astro", "A copyright notice")
    has("scripts/copyright_claims.py", 'MARK = "Copyright notice"')
    has("scripts/reader_poll.py", "Copyright notice")
    has("scripts/reader_backlog.py", "copyright_claims.late(")
    has("BRIEF_READER_JUDGE.md", "copyright_claims.py --open")
    # The same route from the tree's own report menu, on every surface
    # (Hidde, 2026-12-06, "bouw 1-3"): a photographer looks there first.
    has("site/src/components/WorthIt.astro", "worthit-mine", "kind=copyright")
    has("ios/AncientTrees/AncientTrees/Kit/WorthIt.swift", "copyrightForm(tree)", '"copyright"')
    has("android/app/src/main/java/app/ancienttrees/ui/TreeDetail.kt", "report_photo_mine", '"copyright"')
    # A small reader photograph is flagged before anyone judges it.
    has("scripts/fetch_waiting_photos.py", "photo_size.mark(")
    has("scripts/sightings_inbox.py", "photo_size.long_edge(")
    has("BRIEF_READER_JUDGE.md", "photo_size.py --small")
    return out


# The licences that give no 30 days to fix a missing credit (CC 4.0 does).
OLD_CC = re.compile(r"\bCC[ -]BY(?:[ -](?:SA|ND|NC))*[ -]?(?:1\.0|2\.0|2\.5|3\.0)\b", re.I)
# Hosts whose file address names its source page: the same three
# photoSourceUrl() in site/src/lib/images.ts works the link out from.
SOURCE_FROM_URL = re.compile(r"https://(upload\.wikimedia\.org/wikipedia/commons/"
                             r"|inaturalist-open-data\.s3\.amazonaws\.com/photos/\d+/"
                             r"|s\d\.geograph\.org\.uk/)")


def check_an_old_cc_photo_keeps_its_credit():
    """Every photograph under CC BY 1.0 to 3.0 names its maker and links its source.

    Hidde, 2026-12-06 ("bouw 1-3"), after the photo-rights warning: those
    versions give no grace period, so one missing credit is what a copyleft
    claim invoices for. The page credits the name, links it to the source and
    links the licence deed (creditPieces in site/src/lib/images.ts); that
    needs `attribution`, and `attribution_url` or a file address the source
    can be worked out from (a Commons, iNaturalist or Geograph file). A photo
    copied onto our own host loses that address, so it must carry
    attribution_url. 473 such photos on 2026-12-06, none short. Removing this
    check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    out = []
    for path in sorted((root / "data" / "cities").glob("*.json")):
        city = json.loads(path.read_text(encoding="utf-8"))
        for t in city.get("trees") or []:
            shots = [t.get("photo") or {}] + [p for p in (t.get("photos") or []) if p]
            for p in shots:
                if not p.get("url") or not OLD_CC.search(p.get("license") or ""):
                    continue
                gaps = []
                if not (p.get("attribution") or "").strip():
                    gaps.append("no maker's name (attribution)")
                if not (p.get("attribution_url") or SOURCE_FROM_URL.match(p["url"])):
                    gaps.append("no source link (attribution_url)")
                if gaps:
                    out.append("%s/%s: a %s photo with %s; CC 2.0/3.0 gives no time to fix a "
                               "missing credit (Hidde, 2026-12-06)"
                               % (path.stem, t.get("id"), p.get("license"), " and ".join(gaps)))
    return out


def check_no_old_cc_photo():
    """No photograph under CC BY 1.0 to 3.0 anywhere on a tree, lead or gallery, any status.

    Hidde, 2026-12-06, after the photo-rights review: "ik heb geen zin in het
    gezeik zullen we gewoon al deze 400 fotos van ons platform verwijderen".
    Those versions give no time to fix a missing credit, the app shows the
    licence without its link, and place cards, the homepage rows and share
    previews show the picture without a credit at all. 403 came off that day;
    photo_hunt.py's licence_ok() no longer proposes them. Use a CC 4.0, CC0 or
    reader's photograph instead. Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    out = []
    for path in sorted((root / "data" / "cities").glob("*.json")):
        city = json.loads(path.read_text(encoding="utf-8"))
        for t in city.get("trees") or []:
            for p in [t.get("photo") or {}] + [x for x in (t.get("photos") or []) if x]:
                if p.get("url") and OLD_CC.search(p.get("license") or ""):
                    out.append("%s/%s: a %s photo; no CC 1.0 to 3.0 photographs on the platform "
                               "(Hidde, 2026-12-06). Use CC 4.0, CC0 or a reader's photo"
                               % (path.stem, t.get("id"), p.get("license")))
    return out


def check_app_translations_keep_their_placeholders():
    """Every translation in the iPhone app fills its slots in the English order, or numbers them.

    Hidde, 2026-12-09: the app crashed on opening the Feed in Japanese. The
    Japanese "Photographed %lld trees in %@" read "%@で%lld本...": the place
    first, with no position numbers, so the number went into the text slot
    and the app crashed formatting it. A translation that moves a slot must
    write it as %1$lld / %2$@. Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    spec = re.compile(r"%(\d+\$)?(lld|ld|d|u|@|\.\d+f|f|lf)")

    def slots(text):
        found, k = {}, 0
        for m in spec.finditer(text):
            kind = "@" if m.group(2) == "@" else "n"
            if m.group(1):
                found[int(m.group(1)[:-1])] = kind
            else:
                k += 1
                found[k] = kind
        return found

    out = []
    for path in sorted((root / "ios").rglob("*.xcstrings")):
        cat = json.loads(path.read_text(encoding="utf-8"))
        for key, v in cat.get("strings", {}).items():
            want = slots(key)
            for lang, loc in (v.get("localizations") or {}).items():
                units = [loc["stringUnit"]] if "stringUnit" in loc else []
                for var in (loc.get("variations") or {}).values():
                    units += [x["stringUnit"] for x in var.values() if "stringUnit" in x]
                for u in units:
                    got = slots(u.get("value") or "")
                    if got and got != want:
                        out.append("%s %s: %r reads %r; a moved slot needs its number (%%1$lld, %%2$@)"
                                   % (path.name, lang, key, u.get("value")))
    return out


MAKER_SINCE = "2026-12-07"  # a yes recorded from this day names the photographer


def check_a_given_photo_records_the_yes():
    """A photograph somebody gave us by mail goes up only with their yes on file.

    Compliance audit, 2026-11-10: a mailed photo used to go up at once and the
    reply asked afterwards (2026-10-14), so for a while we published without
    the maker's permission. Hidde agreed to narrow it ("ja punt 5 doen en
    moeten we kritisch blijven dat we dat blijven doen"): it goes up at once
    when the mail itself says we may use it, otherwise on the yes. Either way
    the photo record carries `permission`: {"words": "<their sentence>",
    "date": "YYYY-MM-DD"}. A photograph from the app is covered by the terms
    and is not this check's business; photos live on 2026-11-10 are in
    data/gift-photo-baseline.json. Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    try:
        base = set(json.loads((root / "data" / "gift-photo-baseline.json").read_text(encoding="utf-8"))["urls"])
    except (OSError, ValueError, KeyError):
        base = set()
    gift = ("provided by", "with permission", "by permission")
    out = []
    for p in sorted((root / "data" / "cities").glob("*.json")):
        try:
            trees = json.loads(p.read_text(encoding="utf-8")).get("trees") or []
        except ValueError:
            continue
        for t in trees:
            for ph in [t.get("photo") or {}] + (t.get("photos") or []):
                lic = (ph.get("license") or "").lower()
                if not ph.get("url") or ph["url"] in base or not any(g in lic for g in gift):
                    continue
                # A photograph from the app carries its account code; a mailed
                # one marked "contributor" with `unlinked` does not, and is a
                # gift like any other (photo rights audit 2026-12-06: eight
                # mailed photos had slipped past this check that way).
                if (ph.get("source") == "contributor" and ph.get("contributor_user_id")) \
                        or "ancient trees app" in lic:
                    continue
                perm = ph.get("permission") or {}
                if not ((perm.get("words") or "").strip() and perm.get("date")):
                    out.append("%s/%s: a photograph given to us carries no `permission` "
                               "{words, date}; put the sender's own yes on it, or take it "
                               "down until they say yes (compliance, 2026-11-10)" % (p.stem, t.get("id")))
                elif str(perm.get("date")) >= MAKER_SINCE and not (perm.get("maker") or "").strip():
                    # A society or a park may give only what its photographer
                    # let it give (Hidde, 2026-12-06, the photo rights work):
                    # the yes names who took it ("the sender" when they did).
                    out.append("%s/%s: a given photograph's `permission` names no `maker`; "
                               "write who took it (\"the sender\" when they did) and, for an "
                               "organisation, that its photographer agreed" % (p.stem, t.get("id")))
    return out


def check_sign_in_buttons_never_grey_while_one_works():
    """While one sign-in route works, the other sign-in pills keep their look.

    Hidde, 2026-12-11, build 51 on his phone: "het lijkt alsof de knop van
    apple ingedrukt is als je google knop indrukt". Both pills carried
    `.disabled(account.state == .working)`, which dims a plain button, so the
    black Apple pill turned grey, as if pressed, while Google's page opened.
    A second tap is refused with `.allowsHitTesting` and a guard in the
    action instead. Escaped bug; removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    f = root / "ios" / "AncientTrees" / "AncientTrees" / "Screens" / "SignIn.swift"
    try:
        src = f.read_text(encoding="utf-8")
    except OSError:
        return []
    out = []
    for ident in ("signin-apple", "signin-google"):
        i = src.find('.accessibilityIdentifier("%s")' % ident)
        if i < 0:
            out.append("SignIn.swift: no %s button found; the sign-in pills moved, "
                       "check_sign_in_buttons_never_grey_while_one_works() must follow them" % ident)
            continue
        tail = src[i:i + 600]
        if ".disabled(" in tail.split("\n\n")[0] or ".disabled(account.state" in tail[:300]:
            out.append("SignIn.swift: %s uses .disabled while signing in, which greys it as if "
                       "pressed (build 51, 2026-12-11); use .allowsHitTesting and a guard" % ident)
    return out


def check_a_reader_photo_is_filed_by_season():
    """A month we know never stays off the photograph: when a reader's lead
    carries `taken_month` (the photo's own date, from the app or the tip
    form), the published photograph carries it too.

    Hidde, 2026-11-19, a chestnut in copper leaf and cherries in full blossom,
    each with an empty Seasons row: "waarom staat er geen foto in autumn?";
    the reader judge writes photo blocks by hand and left the month out.
    Narrowed 2026-11-20 (Hidde: "het mag zonder maar als de info er is moeten
    we het opslaan"): a photo with no known date is fine as it is; only a
    month that was there and got lost fails. The tree page files a photo
    under a season by this month (TreeDetail.astro, seasons.ts). Removing
    this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    try:
        leads = json.loads((root / "data" / "leads" / "_sightings.json").read_text(encoding="utf-8"))["leads"]
    except (OSError, ValueError, KeyError):
        return []
    known = {str(l.get("sighting_id") or "").lower(): l.get("taken_month")
             for l in leads if isinstance(l.get("taken_month"), int)}
    out = []
    for p in sorted((root / "data" / "cities").glob("*.json")):
        try:
            trees = json.loads(p.read_text(encoding="utf-8")).get("trees") or []
        except ValueError:
            continue
        for t in trees:
            for ph in [t.get("photo") or {}] + (t.get("photos") or []):
                if ph.get("source") != "contributor" or not ph.get("url") or ph.get("taken_month"):
                    continue
                # A month shown wrong by the photo itself (spring flowers
                # under the day it was sent, 2026-12-08): left off on purpose,
                # the photo files by what it shows (season_seen).
                if ph.get("season_seen") and str(ph.get("taken_month_basis") or "").startswith("not the photo's date"):
                    continue
                m = known.get(str(ph.get("sighting_id") or "").lower())
                if m:
                    out.append("%s/%s: the reader's photograph was taken in month %d (its lead "
                               "says so) but the photo carries no `taken_month`, so its Seasons "
                               "row stays empty; copy it over (BRIEF_READER_JUDGE.md, Hidde "
                               "2026-11-20)" % (p.stem, t.get("id"), m))
    return out


def check_autumn_months_never_file_as_winter():
    """A photograph from September, October or November is never filed under
    Winter (north; flipped south). seasons.ts may move an early-autumn photo
    to summer when the species has not started colouring, but a month after
    the colour months stays autumn.

    Hidde, 2026-11-24, the Rungis lime: a green November photo sat under
    Winter because the lime's phenology file colours in October only ("dit
    gaat niet goed qua seizoenen"). Reads the one line in seasonOfMonth.
    Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    try:
        src = (root / "site" / "src" / "lib" / "seasons.ts").read_text(encoding="utf-8")
    except OSError:
        return ["site/src/lib/seasons.ts: missing, so no photograph is filed by season"]
    line = next((l for l in src.splitlines() if "m >= 9 && m <= 11" in l), "")
    if not line:
        return ["site/src/lib/seasons.ts: the autumn-month rule in seasonOfMonth is gone; "
                "check a November photo still files as autumn (Hidde, 2026-11-24)"]
    if '"winter"' in line:
        return ["site/src/lib/seasons.ts: seasonOfMonth files an autumn month under winter; "
                "a month after the colour months stays autumn (Hidde, 2026-11-24, the Rungis lime)"]
    return []


def check_a_photo_is_filed_by_what_it_shows():
    """What a photograph shows files it by season before its month does.

    Hidde, 2026-12-08 ("Ja, bouw het"): the Seasons row filed photos by their
    month alone, so an early-April poplar still bare, a mild green November or
    a forwarded photo dated the day it was picked went into the wrong tile.
    The judge records `photo.season_seen` (site/src/lib/season-seen.json);
    seasonOfShot() in seasons.ts reads it first. Fails when a photo carries a
    state the table does not know, or when the tree page or the app feed
    files a photo by seasonOfMonth directly again. Removing this check needs
    Hidde."""
    root = Path(__file__).resolve().parent.parent
    out = []
    try:
        table = json.loads((root / "site" / "src" / "lib" / "season-seen.json").read_text(encoding="utf-8"))
        known = set(table["states"])
    except (OSError, ValueError, KeyError):
        return ["site/src/lib/season-seen.json: missing or unreadable, so no photo is filed by what it shows"]
    for rel in ("site/src/components/TreeDetail.astro", "site/src/lib/app-feed.ts"):
        try:
            src = (root / rel).read_text(encoding="utf-8")
        except OSError:
            continue
        if "seasonOfShot(" not in src or "seasonOfMonth(" in src:
            out.append("%s: files photos by season without seasonOfShot(), so what a photo shows "
                       "is ignored (Hidde, 2026-12-08)" % rel)
    for p in sorted((root / "data" / "cities").glob("*.json")):
        try:
            trees = json.loads(p.read_text(encoding="utf-8")).get("trees") or []
        except ValueError:
            continue
        for t in trees:
            for ph in [t.get("photo") or {}] + [x for x in (t.get("photos") or []) if isinstance(x, dict)]:
                s = ph.get("season_seen")
                if s is not None and s not in known:
                    out.append("%s/%s: season_seen %r is not one of %s (scripts/season_seen.py)"
                               % (p.stem, t.get("id"), s, ", ".join(sorted(known))))
    return out


def check_no_gps_in_public_copy():
    """Shown text never narrates how a pin was obtained ("with a GPS fix
    taken at its foot"); coordinates a visitor can type in are fine.

    Hidde, 2026-11-20, on "met een GPS fix": "is dit voor de gebruiker of
    voor jou", then "ja" to taking it out. The GPS fact lives in pin_source;
    public copy never narrates our process (CLAUDE.md "Copy layers"). Reads
    every text field the site or the app shows, English and translations;
    "GPS" followed by a coordinate passes. Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    shown = {"story", "intro", "question_answer", "question_context", "how_to_recognise",
             "recognise", "access", "address", "a", "q", "meta_description", "question_meta"}
    # Allowed: a coordinate after it ("GPS 41.7", "GPS N44 32"), and the
    # device as advice ("Bring a GPS", Achnacarry's off-path fir).
    gps = re.compile(r"(?<!\ba )\bGPS\b(?! device)(?![\s:~]*[-+NSns]?\s?\d)")
    out = []

    def walk(x, key, where):
        if isinstance(x, dict):
            for k, v in x.items():
                yield from walk(v, k, where)
        elif isinstance(x, list):
            for v in x:
                yield from walk(v, key, where)
        elif isinstance(x, str) and key in shown and gps.search(x):
            yield where, key

    files = sorted((root / "data" / "cities").glob("*.json")) + sorted((root / "data" / "i18n").glob("*/*.json"))
    for p in files:
        try:
            doc = json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            continue
        rel = str(p.relative_to(root))
        for where, key in walk(doc, None, rel):
            out.append("%s: a shown `%s` says GPS about how we placed a tree; say where it "
                       "stands instead, the fix belongs in pin_source (Hidde 2026-11-20)" % (where, key))
    return out


def check_every_own_photo_has_a_card_copy():
    """Every photograph on our own domain, lead or strip, has its 500 copy in
    the manifest, unless the original is no wider than that.

    Hidde, 2026-11-18, the New from visitors row and a tree's strip: "something
    feels off with the quality of the photos ... weve made this mistake
    before". 395 readers' photographs had no small copy, so every tile loaded
    the 1600 pixel original and the browser shrank it seven times (the
    2026-09-24 fault, masters served as cards, through a new door).
    vendor_photos.py's own_copies() makes them, nightly and in the deploy
    before the build; this fails the deploy when that step stops working.
    Removing this check needs Hidde."""
    root = Path(__file__).resolve().parent.parent
    photos = root / "site" / "public" / "photos"
    try:
        man = json.loads((root / "data" / "photo-manifest.json").read_text(encoding="utf-8"))["photos"]
    except (OSError, ValueError, KeyError):
        return ["data/photo-manifest.json unreadable; run python3 scripts/vendor_photos.py --manifest"]
    try:
        from PIL import Image
    except ImportError:
        Image = None
    out = []
    for p in sorted((root / "data" / "cities").glob("*.json")):
        try:
            trees = json.loads(p.read_text(encoding="utf-8")).get("trees") or []
        except ValueError:
            continue
        for t in trees:
            for ph in [t.get("photo") or {}] + (t.get("photos") or []):
                url = (ph or {}).get("url") or ""
                if "ancienttrees.app/photos/" not in url or 500 in (man.get(url) or {}).get("widths", []):
                    continue
                src = photos / url.rsplit("/", 1)[-1]
                if not src.exists():
                    continue
                if Image is not None:
                    try:
                        with Image.open(src) as im:
                            if im.width <= 575:
                                continue
                    except Exception:
                        pass
                out.append("%s/%s: %s has no 500 copy, so cards and the strip load the "
                           "original; run python3 scripts/vendor_photos.py --manifest"
                           % (p.stem, t.get("id"), url.rsplit("/", 1)[-1]))
    return out


def check_every_copy_is_its_photograph():
    """The small copy a card shows is the same picture as the photograph on
    the page (2026-11-18, Palermo's ficus: its card showed an old Commons
    frame that shared the reader photo's file name; the 2026-11-15 Birnam Oak
    was the same fault). Only for photographs on our own domain, the ones
    whose original is in the repository. A 24 by 24 grey thumbnail of each,
    turned upright first, mean difference under 12 of 255 (matching pairs
    measure under 3, wrong ones 40 to 75). Needs Pillow; without it, nothing
    is checked. Removing this check needs Hidde."""
    try:
        from PIL import Image, ImageOps
    except ImportError:
        return []
    root = Path(__file__).resolve().parent.parent
    photos = root / "site" / "public" / "photos"
    try:
        man = json.loads((root / "data" / "photo-manifest.json").read_text(encoding="utf-8"))["photos"]
    except (OSError, ValueError, KeyError):
        return []

    def thumb(p):
        with Image.open(p) as im:
            return list(ImageOps.exif_transpose(im).convert("L").resize((24, 24)).getdata())

    out = []
    for url, v in sorted(man.items()):
        if "ancienttrees.app/photos/" not in url:
            continue
        orig = photos / url.rsplit("/", 1)[-1]
        copy = photos / ("%s-%d.jpg" % (v["base"], min(v["widths"])))
        if not orig.exists() or not copy.exists():
            continue
        try:
            a, b = thumb(orig), thumb(copy)
        except Exception:
            continue
        diff = sum(abs(x - y) for x, y in zip(a, b)) / len(a)
        if diff >= 12:
            out.append("%s is shown on cards as %s, which is a different picture (difference %.0f); "
                       "rename the photograph and run python3 scripts/vendor_photos.py --manifest"
                       % (orig.name, copy.name, diff))
    return out


def check_every_crash_names_its_catch():
    """Every crash a person had names the check that catches it before the next release.

    Hidde, 2026-12-06, after builds 47 and 48 each shipped a crash no test
    knew about: "een teststraat die zorgt dat we niet nog een keer dezelfde
    crash fout krijgen". data/crash-replays.json groups data/crash-fixes.json
    by cause and names the release-check stage that would catch each again, or
    plainly why none can (scripts/crash_ledger.py; RELEASE_CHECK.md).
    Also: every top-level screen is in ScreenDepthTests
    (scripts/screen_depth_list.py). Removing this check needs Hidde."""
    here = Path(__file__).resolve().parent
    out = []
    for script in ("crash_ledger.py", "screen_depth_list.py", "test_pushed_pages_get_stores.py"):
        r = subprocess.run([sys.executable, str(here / script)], capture_output=True, text=True)
        if r.returncode != 0:
            out += [l for l in (r.stdout + r.stderr).splitlines() if l.strip()][:10] or [script + " failed"]
    return out


def check_the_release_check_grows_with_the_app():
    """A new test, page or button of either app is in the release check, or says why not.

    Hidde, 2026-12-29: "op een manier dat als de app zich uitbreidt, dat de tests
    vanzelf meegaan". The release check named its walks by hand and had missed
    five; Activity, Edit tree and a person's profile were in no button test.
    scripts/release_coverage.py; what is left out stands in
    data/release-coverage.json with its reason. Removing this check needs Hidde."""
    import release_coverage
    try:
        return release_coverage.check()
    except (OSError, ValueError, KeyError, IndexError, AttributeError) as e:
        return ["release_coverage.py could not read the apps' tests: %s: %s" % (type(e).__name__, e)]


def check_an_escaped_bug_has_a_test():
    """A bug a person found is closed only with the test that now catches it.

    Hidde, 2026-11-08, after finding Discover's dead ambassador seat and the
    blinking pins himself and asking how a professional tester would judge
    our testing: a bug that reaches a person is a lesson about the tests, and
    it is learned only when a test that would have caught it exists.
    scripts/escaped.py records them in data/code-audit.json with `found_by`;
    a row found by Hidde or a reader that is `fixed` needs `test` or
    `no_test_reason`. Removing this check needs Hidde."""
    path = Path(__file__).resolve().parent.parent / "data" / "code-audit.json"
    try:
        rows = json.loads(path.read_text(encoding="utf-8")).get("findings") or []
    except (OSError, ValueError):
        return []
    out = []
    for r in rows:
        if r.get("found_by") in ("hidde", "reader") and r.get("status") == "fixed" \
                and not r.get("test") and not r.get("no_test_reason"):
            out.append("%s was found by a person and closed without a test: name the test "
                       "that catches it now, or why no machine can (scripts/escaped.py; "
                       "Hidde, 2026-11-08)." % r.get("id"))
    return out


def check_the_contribute_form_never_drops_a_photo_silently():
    """A photo that fails to upload stops the first press and says so (a
    Scarborough reader, 2026-11-29, believed photos were sent; none arrived).
    Refuses the guard going missing from contribute.astro."""
    src = Path(__file__).resolve().parent.parent / "site" / "src" / "pages" / "contribute.astro"
    try:
        text = src.read_text(encoding="utf-8")
    except OSError:
        return []
    out = []
    if "paths.length < staged.photos.length" not in text or "A photo could not be sent" not in text:
        out.append("contribute.astro sends a tree without a photo that failed to upload and says "
                   "nothing; the first press must stop and tell the sender.")
    if "A photo could not be read" not in text:
        out.append("contribute.astro does not tell the sender when a chosen photo cannot be read.")
    return out


def check_app_downloads_are_their_own_block():
    """App Store downloads is its OWN digest block, never appended to the app
    table's.

    The ratchet, on the second showing of one lesson. Hidde, 2026-09-08: "ik
    mis app downloads in deze lijst", after the number kept arriving as a
    sentence under the app table. It got a table, and the table was built by
    appending lines INSIDE app_section, which reads the same and is not: on
    2026-09-17 a PostHog query timed out, block() caught it, and Apple's
    numbers vanished with a service they do not come from. Neither table was
    printed and the workflow went green.

    They are separate fetches from separate companies answering separate
    questions, so they fail separately. This refuses the fold coming back."""
    root = Path(__file__).resolve().parent.parent
    try:
        src = (root / "scripts" / "daily_digest.py").read_text(encoding="utf-8")
    except OSError as e:
        return [f"app-downloads check could not read daily_digest.py: {e}"]
    out = []
    body = src.split("def app_section(")[-1].split("\ndef ")[0]
    if "app_store_downloads_lines()" in body:
        out.append(
            "daily_digest.py: app_section calls app_store_downloads_lines(). "
            "App Store downloads is its own block (Hidde, 2026-09-08); folded "
            "in, a PostHog failure takes Apple's numbers down with it.")
    # Since 2026-10-19 the daily count is a headline row and the table comes on
    # Mondays (Hidde: "kill a lot out of the digest"), so weekly_block counts.
    if "block(app_store_section" not in src:
        out.append(
            "daily_digest.py: main() does not call block(app_store_section) or "
            "weekly_block(app_store_section). Without it the digest prints no "
            "App Store downloads table at all.")
    return out


def check_auth_corpus_agreement():
    """AUTH_ENABLED and CLAUDE.md's hard rule 1 must tell the same story.

    The mechanism the 2026-08-14 fresh-eyes review demanded after the third
    hard-list exception shipped with stale corpus text: accounts opened in
    production while CLAUDE.md still said "No accounts, logins". A flag and a
    rule that disagree mean either the site or the corpus is lying, and both
    are one commit away from being read as truth by the next run."""
    root = Path(__file__).resolve().parent.parent
    try:
        cfg = (root / "site" / "src" / "lib" / "site-config.ts").read_text(encoding="utf-8")
        corpus = (root / "CLAUDE.md").read_text(encoding="utf-8")
    except OSError as e:
        return [f"auth-consistency check could not read its inputs: {e}"]
    auth_on = "AUTH_ENABLED = true" in cfg
    rule_says_open = "Accounts: OPENED" in corpus
    if auth_on and not rule_says_open:
        return ["site-config.ts has AUTH_ENABLED = true but CLAUDE.md hard rule 1 "
                "does not say accounts are open. Update the rule text (and "
                "DECISIONS.md) in the same change that flips the flag."]
    if not auth_on and rule_says_open:
        return ["CLAUDE.md hard rule 1 says accounts are open but AUTH_ENABLED "
                "is false. One of the two is stale."]
    return []


# A photograph's identity, independent of the size it is being served at.
# Wikimedia puts the size in a "960px-" filename prefix; iNaturalist names every
# file medium.jpg and carries the identity one segment up, in the photo id. A
# basename comparison therefore says "different tree" for every iNaturalist
# photograph the moment og:image asks for another size, which is exactly what it
# said about Hilversum, Portland, Strasbourg and Trieste on 2026-09-10.
_SIZE_FILE = re.compile(r"^(original|large|medium|small|thumb|square)\.\w+$", re.I)


def photo_key(url):
    path = (url or "").split("?")[0].rstrip("/")
    parts = [p for p in path.split("/") if p]
    if not parts:
        return ""
    last = parts[-1]
    if _SIZE_FILE.match(last) and len(parts) >= 2:
        return parts[-2]
    # A photograph we host is served at fixed widths beside its original
    # (photos/hbg_002-name-1000.jpg next to photos/hbg_002-name.jpg), so the
    # width suffix and the extension are not part of WHICH photograph it is
    # (2026-10-10: eight German cities read as two trees when they were one).
    if "/photos/" in path:
        last = re.sub(r"(-\d+)?\.(jpe?g|png|webp)$", "", last, flags=re.I)
    return re.sub(r"^\d+px-", "", last)


def built_page(slug):
    """The built file for a top-level page.

    astro.config.ts sets `format: "file"`, so a city is dist/london.html and
    NOT dist/london/index.html. Both checks below got that wrong on the day
    they were written (2026-09-10): one failed the deploy for a bug that was
    not there, the other silently checked nothing at all. One helper now, so
    the layout is written down once."""
    return DIST / f"{slug}.html"


def check_one_face_per_city():
    """The tree a city wears in Google must be the tree it wears in the app.

    Added 2026-09-10 on Hidde's "keep it consistent at all times", after Prague
    turned out to front the Beethoven Plane in search results and the Plane of
    Karlovo namesti in the app, with Seville doing the same. Both surfaces were
    already reading a face; they were reading two different functions for it.

    check_faces_travel_to_the_app() guards browse.json against the Swift
    screens and could not see this, because the third reader of a city's face
    is a meta tag. This compares the built og:image against the face
    browse.json publishes, which is the only pairing that was never checked."""
    browse = DIST / "api" / "browse.json"
    if not browse.exists():
        return []
    try:
        cities = json.loads(browse.read_text(encoding="utf-8")).get("cities", [])
    except ValueError:
        return ["api/browse.json is not valid JSON"]
    bad = []
    for c in cities:
        face, slug = c.get("face"), c.get("slug")
        if not face or not slug:
            continue
        page = built_page(slug)
        if not page.exists():
            continue
        m = re.search(r'<meta property="og:image" content="([^"]+)"',
                      page.read_text(encoding="utf-8")[:6000])
        if not m:
            continue
        og = m.group(1)
        # The face's own photograph, read from the same data the feed used.
        src = ROOT / "data" / "cities" / f"{slug}.json"
        if not src.exists():
            continue
        try:
            trees = json.loads(src.read_text(encoding="utf-8")).get("trees") or []
        except ValueError:
            continue
        tree = next((t for t in trees if t.get("id") == face), None) or {}
        # The first SHOWN photograph, as usablePhoto() picks it: a held lead
        # is skipped and the strip's first approved picture fronts the tree
        # (bil_001, 2026-11-16: a held Commons lead made this check fail every
        # deploy while the page and the app agreed).
        shown = [p for p in [tree.get("photo")] + list(tree.get("photos") or [])
                 if (p or {}).get("url") and (p or {}).get("status") in ("approved", "found_needs_check")]
        url = shown[0]["url"] if shown else ""
        if not url:
            continue
        # Compare the photograph's identity, not the url: og:image is resized
        # and the feed is not.
        key = photo_key(url)
        if key and key != photo_key(og):
            bad.append(f"{slug}: app face {face} but og:image is a different tree")
    if bad:
        return [f"{len(bad)} cities wear one tree in search and another in the app: "
                + "; ".join(bad[:5])]
    return []


def check_copy_test_renders():
    """A running copy test must actually be visible in the built pages.

    Added 2026-09-10, the hour the test was wired, because the first version
    looked up `city.slug` in a file whose variable is `cslug`. Everything
    compiled, every page built, and every single page silently rendered the
    control. A test that quietly has one arm is worse than no test: it burns
    eight weeks and then reports no difference, which is exactly what it would
    report if the idea were wrong.

    So this asserts the challenger wording reaches the pages assigned to it.
    It cannot judge whether the wording is any good, only whether the split is
    real. Removing it needs Hidde."""
    reg = ROOT / "data" / "copy-tests.json"
    if not reg.exists():
        return []
    try:
        tests = json.loads(reg.read_text(encoding="utf-8")).get("tests", [])
    except ValueError:
        return ["data/copy-tests.json is not valid JSON, so no page can read it"]
    test = next((t for t in tests
                 if t.get("status") == "running" and t.get("surface") == "city title"), None)
    if not test:
        return []
    assigned = [c for c, a in test.get("assignment", {}).items() if a != "control"]
    if not assigned:
        return []
    seen = 0
    found = 0
    for slug in assigned:
        page = built_page(slug)
        if not page.exists():
            continue
        found += 1
        head = page.read_text(encoding="utf-8")[:4000]
        m = re.search(r"<title>([^<]*)</title>", head)
        # The challenger names the age before the count. The control names the
        # count first. Anything else means the arm did not reach the page.
        if m and re.search(r":\s*Oldest\b", m.group(1)):
            seen += 1
    if found == 0:
        # Said separately on purpose. "I could not find the pages" and "the arm
        # is not rendering" are different faults with different fixes, and
        # collapsing them into one message is what cost a deploy here.
        return ["copy test %s: none of its %d challenger pages were found under "
                "%s, so nothing was checked" % (test["id"], len(assigned), DIST)]
    if seen == 0:
        return ["copy test %s is running and NOT ONE of its %d challenger pages "
                "renders the challenger title: the arm is not reaching the build"
                % (test["id"], found)]
    if seen < found * 0.6:
        return ["copy test %s reaches only %d of %d built challenger pages; the "
                "split is not what the registry says" % (test["id"], seen, found)]
    return []


def check_one_city_order():
    import json as _json
    root = Path(__file__).resolve().parent.parent
    out = []
    path = root / "data" / "city-list.json"
    if path.exists():
        d = _json.loads(path.read_text(encoding="utf-8"))
        rows = d if isinstance(d, list) else d.get("cities", [])
        bad = sorted({k for r in rows if isinstance(r, dict)
                      for k in ("rank", "queue", "tier") if k in r})
        if bad:
            out.append(f"data/city-list.json: carries ordering field(s) {', '.join(bad)}; "
                       "it is generated inventory. Run python3 scripts/city_queue.py")
    # And the rendering must match its source. CITY_QUEUE.md is written from
    # data/city-queue.json; a row edited by hand in the markdown is a second
    # source again, silently, until the next regeneration wipes it.
    src, md = root / "data" / "city-queue.json", root / "CITY_QUEUE.md"
    if src.exists() and md.exists():
        cities = _json.loads(src.read_text(encoding="utf-8"))["cities"]
        want = {c["rank"]: c["city"] for c in cities if c.get("rank")}
        got = {}
        for line in md.read_text(encoding="utf-8").split("\n"):
            m = re.match(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", line)
            if m:
                got[int(m.group(1))] = m.group(2)
        if got and got != want:
            diff = sorted(set(want.items()) ^ set(got.items()))[:3]
            out.append("CITY_QUEUE.md's table disagrees with data/city-queue.json "
                       f"(e.g. {diff}); the json is the source. "
                       "Run python3 scripts/city_queue.py")
    return out


# A sitemap whose every URL claims to have changed today tells Google nothing,
# and Google discounts lastmod entirely once it proves unreliable. Ours did
# exactly that on every build until 2026-08-13, which is a plausible part of why
# 349 URLs sat at "Discovered - currently not indexed": found, never crawled.
# The fix dates each page from the commit that last touched its source, so this
# check is simply that the dates vary. One distinct date across a thousand pages
# means the git lookup silently fell back (a shallow clone has no history), and
# the deploy would ship the old bug without anyone noticing.
def check_photo_orientation():
    """A photograph we host ourselves must be upright in its PIXELS, with no
    EXIF orientation flag left telling the browser to turn it again.

    Hidde, 2026-08-21, twice in two weeks: "je hebt alle fotos weer 90 graden
    gedraaid erin gezet ... zorg dat het niet nog een keer gebeurt." Both times
    the cause was the same and it is invisible on the desktop: a phone writes
    the picture sideways plus an orientation tag, a rotate tool turns the pixels
    and leaves the tag behind, and the browser then applies the tag on top and
    the tree lies on its side. Preview, Finder and this repo's own image reader
    all honour the tag, so the file looks right everywhere except the one place
    that matters.

    The fix is to rotate the pixels and set the tag to 1, and this is the check
    that proves it stayed done. Only files we serve ourselves are checkable:
    Wikimedia and iNaturalist deliver their thumbnails already upright.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    photos = root / "site" / "public" / "photos"
    if not photos.is_dir():
        return out
    for f in sorted(photos.glob("*.jpg")) + sorted(photos.glob("*.jpeg")):
        d = f.read_bytes()
        i = d.find(b"Exif\x00\x00")
        if i < 0:
            continue
        tiff = i + 6
        be = d[tiff:tiff + 2] == b"MM"
        end = ">" if be else "<"
        try:
            ifd = tiff + struct.unpack(end + "I", d[tiff + 4:tiff + 8])[0]
            n = struct.unpack(end + "H", d[ifd:ifd + 2])[0]
        except Exception:
            continue
        for k in range(n):
            e = ifd + 2 + k * 12
            try:
                tag = struct.unpack(end + "H", d[e:e + 2])[0]
            except Exception:
                break
            if tag == 0x0112:
                val = struct.unpack(end + "H", d[e + 8:e + 10])[0]
                if val != 1:
                    out.append(
                        "%s carries EXIF orientation %d, so a browser rotates it "
                        "again on top of its pixels. Rotate the pixels upright and "
                        "set the tag to 1." % (f.name, val))
                break
    return out


def check_photo_resolution():
    """A photograph must have the pixels for the box we paint it in.

    Hidde spotted soft thumbnails three times on 2026-08-21 (the country
    mosaic, the species shelf, the map sidebar) and asked for a fix he would
    not have to spot again. The cause is never the markup: a source file can
    simply be smaller than the card. So scripts/photo_res.py measures every
    photograph once and stores width/height beside the url, the homepage
    pickers refuse anything under MIN_CARD for a card, and this check is the
    ratchet that keeps both true.

    It fails on the MISTAKE, never on the gap: a city whose hero is soft while
    a bigger photograph sits in the same city file is a choice we got wrong and
    can fix in one edit. A city whose only photograph is small is an honest gap,
    and blocking a deploy over it would be exactly the kind of gate the mandate
    warns about. The second failure is the data going stale (run photo_res.py;
    the digest runs it daily).
    """
    from findable import app_only
    MIN_CARD, MIN_HERO = 540, 960
    out = []
    root = Path(__file__).resolve().parent.parent
    total = 0
    unmeasured = []
    small_heroes = []
    soft = 0
    for path in sorted((root / "data" / "cities").glob("*.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        hero_id = doc.get("hero_tree_id")
        for t in doc.get("trees", []):
            p = t.get("photo") or {}
            if not p.get("url"):
                continue
            total += 1
            w = p.get("width") or 0
            if not w:
                unmeasured.append(t.get("id") or path.stem)
            elif w < MIN_CARD:
                soft += 1
        hero = next((t for t in doc.get("trees", [])
                     if hero_id and t.get("id") == hero_id), None)
        hero_photo = (hero or {}).get("photo") or {}
        hero_w = hero_photo.get("width") or 0
        # A photo not "approved" (e.g. "held") never renders, per images.ts's
        # usablePhoto(): the real face-picking logic falls through to another
        # tree's photo, so grading this hero's width grades a photo the site
        # never shows. Caught 2026-09-27 on New Orleans: a viewing pass set
        # nol_001's status to "held" and this check fired on its old width.
        if hero and hero_w and hero_photo.get("status") == "approved" and hero_w < MIN_CARD:
            # An app-only tree's photograph is no choice the website has
            # (2026-12-15: Akaroa's second tree, new in the app, stopped
            # every deploy over the one photograph its page can show).
            better = max((((t.get("photo") or {}).get("width") or 0)
                          for t in doc.get("trees", []) if not app_only(t)), default=0)
            if better >= MIN_CARD:
                small_heroes.append("%s: hero %s is %dpx while a %dpx photo sits "
                                    "in the same city" % (doc["city"], hero["name"],
                                                          hero_w, better))
    if small_heroes:
        out.append("%d city hero photo(s) soft while a bigger one is available: %s"
                   % (len(small_heroes), "; ".join(small_heroes[:4])))
    if unmeasured:
        # Zero tolerance rather than a share, because /api/trees.json carries
        # photo.width and photo.height and feedshape.py refuses a null there:
        # one hand-written photo block without them fails the deploy at the
        # very last step with a message about installed apps. Robenhausen did
        # exactly that on 2026-09-03 while this check let it through, so the
        # two now agree. The remedy is one command.
        # One line per tree, so hold_places.py can hold the place it is in.
        out += ["%s: its photograph has no measured width; run "
                "`python3 scripts/photo_res.py` (the digest runs it daily)" % i
                for i in unmeasured]
    return out


# A tree page's photograph, as it landed. Tolerant of extra attributes and of
# whatever the generator puts between the figure and the img, because the point
# is to notice the ATTRIBUTES going missing, not to fail the day somebody adds a
# class or a wrapper. It once demanded the img immediately after the figure and
# that is exactly what broke it: PhotoFigure.astro wrapped the thumbnail in a
# <button> when the light box landed (2026-09-03), the count fell to zero and
# the deploy went red on a check that was measuring nothing.
#
# It takes the FIRST img in the figure, which is the thumbnail. The figure now
# also holds the light box's own copy, and counting both would double every
# total for no gain.
TREE_PHOTO_IMG = re.compile(
    r'<figure[^>]*\bclass="[^"]*\btree-photo\b[^"]*"[^>]*>'
    r'(?:(?!<img\b|</figure).)*?<img\b([^>]*)>', re.S)


def check_tree_photo_dimensions(pages):
    """A tree page's photograph must reserve its own space before it loads.

    Measured live on /ede/beuk-marjan, 2026-09-01: the img carried no width or
    height, so the browser gave the figure zero height and painted the credit,
    the recognition line and the whole story directly under the chips. When the
    file arrived they dropped 518 pixels at 375 wide and over a thousand on a
    desktop, with the photograph above the fold in both cases. That is a
    Cumulative Layout Shift, Google ranks on it, and DISTRIBUTION is this
    project's binding constraint, so a shift on 410 pages is a ranking cost
    rather than a cosmetic one.

    The fix is two attributes carrying the ratio, which every one of those
    photographs already records in data/cities. So this is the ratchet: the
    render site cannot quietly drop them again.

    It fails on the MISTAKE and not on the gap, the same way
    check_photo_resolution() does. A render site that stops passing the
    dimensions loses them on every page at once; a photograph somebody adds by
    hand before photo_res.py has measured it loses them on one, and blocking a
    deploy over that would be the gate the mandate warns about. Hence a
    tolerance rather than a zero.
    """
    out = []
    total = bare = 0
    examples = []
    for page in pages:
        for m in TREE_PHOTO_IMG.finditer(page.read_text(encoding="utf-8")):
            total += 1
            attrs = m.group(1)
            if not (re.search(r'\swidth="\d+"', attrs)
                    and re.search(r'\sheight="\d+"', attrs)):
                bare += 1
                if len(examples) < 4:
                    examples.append(str(page.relative_to(DIST)))
    if not total:
        out.append("no <figure class=\"tree-photo\"> in the build: this check "
                   "no longer checks anything. Point it at whatever renders a "
                   "tree page's photograph now, or delete it deliberately.")
    elif bare > max(5, total // 20):
        out.append("%d of %d tree photos render with no width/height, so the page "
                   "below them jumps when the image loads (CLS): %s. Pass "
                   "photoDims(photo) into imgSrcset, and run "
                   "`python3 scripts/photo_res.py` if the data is what is missing."
                   % (bare, total, ", ".join(examples)))
    return out


def check_save_flow_integrity():
    """Two checks born of 2026-08-14's bugs, per the ratchet.

    (1) A modal dialog knocked out of the top layer: .signin-dialog carried
    position:relative, which overrides the UA's position:fixed and parks the
    dialog at the top of the document. CI cannot click, but it can refuse the
    CSS that caused it. (2) A page that renders save hearts without the
    sign-in dialog and its scripts would make the first-save funnel a silent
    no-op; every page with a heart must carry the dialog."""
    out = []
    root = Path(__file__).resolve().parent.parent
    css = (root / "site" / "public" / "assets" / "style.css").read_text(encoding="utf-8")
    m = re.search(r"\.signin-dialog\s*\{([^}]*)\}", css)
    if m and "position:" in m.group(1):
        out.append("style.css: .signin-dialog sets its own position, which knocks a "
                   "modal dialog out of the browser's fixed top-layer placement "
                   "(the 2026-08-14 dialog-at-top-of-page bug)")
    hearts_no_dialog = []
    gated_no_dialog = []
    for page in sorted(DIST.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        if 'save-btn' in html and 'id="signin-dialog"' not in html:
            hearts_no_dialog.append(str(page.relative_to(DIST)))
        # Feedback is account-gated since 2026-08-21: a worth-it control or
        # the contribute form without the dialog would open nothing on tap,
        # which is the same silent no-op the hearts check exists for.
        if (('worthit-btn' in html or 'id="suggest"' in html)
                and 'id="signin-dialog"' not in html):
            gated_no_dialog.append(str(page.relative_to(DIST)))
    if hearts_no_dialog:
        out.append("%d page(s) render save hearts without the sign-in dialog "
                   "(first-save funnel is a silent no-op there), e.g. %s"
                   % (len(hearts_no_dialog), ", ".join(hearts_no_dialog[:5])))
    if gated_no_dialog:
        out.append("%d page(s) render gated feedback controls (worth-it or the "
                   "contribute form) without the sign-in dialog, e.g. %s"
                   % (len(gated_no_dialog), ", ".join(gated_no_dialog[:5])))
    return out


def check_nothing_is_stored_locally():
    """The sixteenth ratchet check, from 2026-09-02.

    Hidde: "ik wil dat je ervoor zorgt dat er niets meer lokaal wordt
    opgeslagen. Alles wat wordt opgeslagen, moet op je account zijn. Dus zodra
    je iets liket of wat dan ook, moet dat achter een account staan."

    Saving was already account-gated, and a localStorage CACHE sat behind the
    gate anyway. That is what filled his account with trees he had never kept:
    saves made in a browser before the gate existed were merged into the
    account as a union on the next sign-in, and a union cannot tell a
    deliberate save from a leftover.

    So the browser holds exactly one thing, `ancienttrees_session`, which is
    not a saved tree, it is the token that says whose account this is. Anything
    a person accumulates lives in the account. sessionStorage counts as storage
    and is refused for the same reason.

    The deliberate exceptions are not listed here any more. They are read from
    `data/cross-device.json`, which since 2026-09-11 registers EVERY store on
    either surface with a verdict: `device` means staying on the phone or in
    the browser is correct, `account` means it hangs under the account. So the
    browser may keep exactly the stores ruled `device`, and this check and
    crossdevice.py cannot drift apart, because there is one register rather
    than a list per script (2026-09-18: a session wrote a second list for the
    app before noticing the first one existed, which is the duplication this
    corpus keeps recording under another name).

    A key built from a variable is refused whatever it holds, because a list
    can only read literals; write the name out."""
    out = []
    root = Path(__file__).resolve().parent.parent
    src = root / "site" / "src"
    if not src.exists():
        return out
    register = json.loads((root / "data" / "cross-device.json").read_text(encoding="utf-8"))
    allowed = {k for k, v in register["stores"].items() if v["verdict"] == "device"}
    offenders = []
    for f in sorted(list(src.rglob("*.ts")) + list(src.rglob("*.astro"))):
        text = f.read_text(encoding="utf-8")
        for line_no, line in enumerate(text.splitlines(), 1):
            if "//" in line and line.strip().startswith("//"):
                continue
            for m in re.finditer(r"""(?:local|session)Storage\.(?:set|get|remove)Item\(\s*['"]([^'"]+)['"]""", line):
                if m.group(1) not in allowed:
                    offenders.append("%s:%d writes %r"
                                     % (f.relative_to(root), line_no, m.group(1)))
            # A key built from a variable is the same fault wearing a disguise.
            if re.search(r"""(?:local|session)Storage\.(?:set|get|remove)Item\(\s*[A-Za-z_$]""", line):
                offenders.append("%s:%d uses a computed storage key"
                                 % (f.relative_to(root), line_no))
    if offenders:
        out.append("%d place(s) store something on the device. Only the session "
                   "token may live there; everything a person keeps belongs to "
                   "their account (2026-09-02). %s"
                   % (len(offenders), "; ".join(offenders[:6])))
    return out


def check_walks_go_to_the_app():
    """The walks left the website on 2026-09-02 and must not creep back.

    Hidde: "er moet dus niet een dieper liggende pagina zijn waar je die walks
    kan lezen ... stuur ze maar gewoon naar de app." The walks are the Plus
    product, so a web page that shows the route undercuts what is being sold
    and a web page that teases it half-delivers.

    This is the ratchet, and this particular line has now been wrong twice: it
    pointed at the app-promotion anchor while promising a route (found on Oahu,
    2026-08-28), then at /[city]/walks, which no longer exists. Two days, two
    faults, one check.

    Two things are refused. A live link into a /walks path, which is the page
    coming back or a stale link to it; the redirect stubs themselves are
    allowed, since hard rule 3 requires them and they are how an old URL keeps
    resolving. And a walk control that does not open the app overlay: every
    element carrying data-ev="walks-app" must also carry data-app-modal, and
    every page that has one must render the overlay it opens."""
    out = []
    linking = []
    not_modal = []
    no_dialog = []
    for page in sorted(DIST.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        # A redirect stub is the mechanism that keeps the retired URL alive.
        if "Moved:" in html and 'http-equiv="refresh"' in html.lower():
            continue
        if re.search(r'href="[^"]*/walks/?"', html):
            linking.append(str(page.relative_to(DIST)))
        for tag in re.findall(r"<a\b[^>]*>", html):
            if 'data-ev="walks-app"' in tag and "data-app-modal" not in tag:
                not_modal.append(str(page.relative_to(DIST)))
                break
        if 'data-ev="walks-app"' in html and 'id="app-dialog"' not in html:
            no_dialog.append(str(page.relative_to(DIST)))
    if linking:
        out.append("%d page(s) link to a /walks page, which was retired on "
                   "2026-09-02 (blueprint Contract K), e.g. %s"
                   % (len(linking), ", ".join(linking[:5])))
    if not_modal:
        out.append("%d page(s) carry a walk control that navigates instead of "
                   "opening the app overlay (needs data-app-modal), e.g. %s"
                   % (len(not_modal), ", ".join(not_modal[:5])))
    if no_dialog:
        out.append("%d page(s) show a walk control without the app overlay it "
                   "opens (silent no-op on tap), e.g. %s"
                   % (len(no_dialog), ", ".join(no_dialog[:5])))
    return out


def links_to_small_question(html, small, qslugs):
    """True when `html` has an href ending in /<slug>/<question slug> (one
    optional trailing slash) for a slug in `small`: the same match as
    r'href="[^"]*/<slug>/(?:<q>)/?"' tried per slug, in one read."""
    for m in re.finditer(r'href="([^"]*)"', html):
        h = m.group(1)
        if h.endswith("/"):
            h = h[:-1]
        parts = h.split("/")
        if len(parts) >= 3 and parts[-1] in qslugs and parts[-2] in small:
            return True
    return False


def check_one_tree_places_have_no_question_page():
    """Contract B v1.18 (2026-09-17): a place with one tree publishes no
    question page, and its old URL keeps resolving.

    Hidde, on the Search Console report of 36 pages crawled and not indexed:
    "ze verdienen ze niet - maar uiteindelijk komen er meer bomen in grote
    steden - in afgelegen plekken weghalen." The finding behind it: for a
    one-tree place, /<city>, /<city>/oldest-tree and the tree's own page were
    three URLs paraphrasing one tree. Lebec spent 87 words of intro, 139 of
    question_answer, 193 of question_context and 234 of story on one oak, all
    of it naming the same grizzly, the same bark and the same entry fee.
    Google indexed one and filed the others, which is Google reading it
    correctly. 328 of 609 published places were in that state.

    It is a check rather than a sentence in CLAUDE.md because the rule lives
    in four route families plus two components plus the redirect map, and
    nothing a corpus file says can refuse a push that re-links one of them.

    Three things are refused. A built question page for a place under the
    threshold, in English or in any of the seven languages. A one-tree place
    whose retired URL does not resolve, which would be hard rule 3 broken by
    our own hand. And a live link into one, which is how a page comes back by
    accident; the redirect stubs themselves are exempt, being the mechanism.

    Removing this check needs Hidde."""
    import json as _json
    out = []
    qslugs = {"oldest-tree", "arbol-mas-antiguo", "albero-piu-antico", "oudste-boom",
              "aeltester-baum", "arvore-mais-antiga", "arbre-le-plus-vieux", "saiko-rei-no-ki"}
    min_trees = 2
    root = Path(__file__).resolve().parent.parent
    small = {}
    # An app-only tree (findable.app_only, APP FIRST 2026-11-05) never had a
    # web page, so a place made only of them never had a question URL to
    # retire; counting them asked for stubs of URLs that never existed.
    import sys as _sys
    _sys.path.insert(0, str(root / "scripts"))
    from findable import app_only
    for f in sorted((root / "data" / "cities").glob("*.json")):
        doc = _json.loads(f.read_text(encoding="utf-8"))
        n = sum(1 for t in doc.get("trees", [])
                if t.get("story") and (t.get("location") or {}).get("latitude") is not None
                and (t.get("location") or {}).get("longitude") is not None
                and not app_only(t))
        if 0 < n < min_trees:
            small[f.stem] = n
    if not small:
        return out

    def is_stub(html):
        return "Moved:" in html and 'http-equiv="refresh"' in html.lower()

    try:
        gone = set(_json.loads((DIST / "api" / "gone.json").read_text(encoding="utf-8"))["p"])
    except (OSError, ValueError, KeyError):
        gone = set()
    live, unresolved = [], []
    for slug in sorted(small):
        for q in qslugs:
            for cand in (DIST / slug / f"{q}.html", DIST / slug / q / "index.html"):
                if cand.exists() and not is_stub(cand.read_text(encoding="utf-8")):
                    live.append(str(cand.relative_to(DIST)))
        # The Google cut (Hidde, 2026-12-24): a place without a page answers 404
        # and 404.astro takes people on from /api/gone.json.
        if not (DIST / slug / "oldest-tree.html").exists() and slug not in gone:
            unresolved.append(f"{slug}/oldest-tree")
    if live:
        out.append("%d question page(s) built for a place with fewer than %d trees "
                   "(Contract B v1.18), e.g. %s"
                   % (len(live), min_trees, ", ".join(live[:5])))
    if unresolved:
        out.append("%d retired question URL(s) no longer resolve, which breaks hard "
                   "rule 3; redirect-map.ts should emit a stub, e.g. %s"
                   % (len(unresolved), ", ".join(unresolved[:5])))

    # One pass per page (2026-11-24): this loop ran one regex per small place
    # on every page, ~300 x 29,000, and took 23 of the deploy's 28 QA minutes
    # while readers waited for their tree to go live. links_to_small_question()
    # reads each href once and gives the same answer.
    linking = []
    for page in sorted(DIST.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        if not any(q in html for q in qslugs) or is_stub(html):
            continue
        if links_to_small_question(html, small, qslugs):
            linking.append(str(page.relative_to(DIST)))
    if linking:
        out.append("%d page(s) link to a question page of a one-tree place, which "
                   "Contract B v1.18 retired, e.g. %s"
                   % (len(linking), ", ".join(linking[:5])))
    return out


def check_one_season_draws_one_badge():
    """A tree's year never carries two badges of the same kind.

    Hidde, 2026-10-15 on the Santo Amaro olives ("does this tree have fruit
    twice?") and again 2026-10-24 on the Paiva Couceiro ginkgo ("there are
    still two icons"): the species calendar, shifted for latitude, landed its
    autumn moment one month from the tree's own best_time and both were drawn.
    seasonBlock() in site/src/lib/phenology.ts draws at most one badge per
    kind; this reads every built tree page and refuses a second badge whose
    icon is the same as another's. Removing this check needs Hidde.
    """
    out = []
    for page in sorted(DIST.rglob("*.html")):
        html = page.read_text(encoding="utf-8", errors="replace")
        if 'class="season-plot"' not in html:
            continue
        icons = re.findall(r'<span class="sc-peakbadge"[^>]*>(.*?)</span>', html, re.S)
        seen = set()
        for icon in icons:
            key = re.sub(r"\s+", "", icon)
            if key in seen:
                out.append(str(page.relative_to(DIST)))
                break
            seen.add(key)
    if out:
        return ["%d tree page(s) draw two season badges of the same kind, one season "
                "gets one badge (phenology.ts seasonBlock), e.g. %s"
                % (len(out), ", ".join(out[:5]))]
    return []


def check_an_organisation_beside_a_name_was_asked_for():
    """An ambassador's organisation is printed only on an explicit yes.

    Hidde, 2026-10-05: "we can only add their company if they explicitly say
    so". Pražské stromy went onto the Prague page beside Aleš Rudl because the
    ask had offered to name it, which is not the same as him asking for it.
    So an `affiliation` in data/ambassadors.json needs `affiliation_consent`
    beside it, saying who said yes and when. Removing this check needs Hidde.
    """
    try:
        doc = json.load(open(os.path.join(ROOT, "data", "ambassadors.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return []
    bad = [a.get("display_name") or a.get("place_slug") or "?"
           for a in doc.get("ambassadors", [])
           if a.get("affiliation") and not (a.get("affiliation_consent") or "").strip()]
    if bad:
        return ["data/ambassadors.json prints an organisation beside %s without "
                "affiliation_consent: an organisation is named only when the person "
                "asked for it or Hidde vouched for it (2026-10-05)." % ", ".join(bad)]
    return []


def check_no_owner_name():
    """The thirteenth ratchet check, from 2026-08-24.

    Hidde: "zet mijn naam er nooit onder altijd die van het bedrijf." It is the
    same rule the blueprint's P5 has carried since 2026-07-28, where the
    site-level entity is the Organization "Ancient Trees" and never a named
    Person, and it is now the second time he has had to say it, which is what
    turns a rule into a check here.

    Nothing rendered has ever carried it: the matches in the repo are all in
    source comments, which is fine and is where the reasoning belongs. This
    exists so that stays true the day somebody writes an about line, a terms
    page or a press quote in a hurry. The reader's own name is a separate rule
    with its own history and is not this check's business.

    One page is excepted, by his own choice: on 2026-10-14 he wrote the About
    page himself, "Hi, I'm Hidde" with his photo ("alleen hidde lijkt me
    genoeg"), because a tree expert we wrote to could find nothing about who
    makes this. So his FIRST name may render on /about and nowhere else; the
    surname stays refused on every page, that one included.

    A second exception, 2026-10-18: he became the Baarn ambassador and said
    "je mag mijn naam wel gewoon op de site zetten", so his first name may also
    render on the page of a place where data/ambassadors.json lists him by
    that first name with public consent (and its language copies). The
    session that named him did not widen this check, and every deploy failed
    on baarn.html until it was. The surname stays refused there too.

    A third, 2026-12-31: the new press page carries his first name and portrait
    ("ok top", asked in those words; blueprint v1.32). The surname stays refused.
    """
    out = []
    hits = []
    pattern = re.compile(r"\bHidde\b|\bBurgmans\b", re.I)
    surname = re.compile(r"\bBurgmans\b", re.I)
    first_name_ok = {"about", "press"}
    try:
        amb = json.loads((ROOT / "data" / "ambassadors.json").read_text(encoding="utf-8"))
        for a in amb.get("ambassadors") or []:
            if a.get("public") and (a.get("display_name") or "").strip().lower() == "hidde":
                first_name_ok.add(a["place_slug"])
    except (OSError, ValueError, KeyError):
        pass
    for page in sorted(DIST.rglob("*.html")):
        scan = PageScan()
        scan.feed(page.read_text(encoding="utf-8"))
        rel = page.relative_to(DIST).as_posix()
        parts = rel[:-5].split("/")
        if parts and parts[-1] == "index":
            parts = parts[:-1]
        slug = parts[-1] if parts else ""
        place_page = len(parts) == 1 or (len(parts) == 2 and len(parts[0]) == 2)
        rule = surname if place_page and slug in first_name_ok else pattern
        if rule.search(" ".join(scan.text_parts)):
            hits.append(str(page.relative_to(DIST)))
    if hits:
        out.append("%d page(s) render the owner's personal name, which is never "
                   "published: the site's entity is the organisation Ancient "
                   "Trees (blueprint P5). %s"
                   % (len(hits), ", ".join(hits[:5])))
    return out


def check_one_owner_per_event():
    """The twelfth ratchet check, from 2026-08-20.

    Three funnel events were being counted twice, because two click listeners
    each claimed them: the href-matching listener in Base.astro fired
    "app-cta" for any /app link while those same links carried
    data-ev="app-cta", and at.track() calls inside AppModal and the tree
    actions repeated events the data-ev listener already had. Every number in
    DATA.md for app-cta, directions and walks-app before that date is roughly
    double the truth, and nothing could see it.

    So: an event name is either an attribute or a literal at.track() call,
    never both. This catches the duplication that has a name on both sides;
    it cannot catch a listener that matches on something other than the event
    name (the href branch), which is why that branch now tracks exactly the
    one event that has no attribute to hang off."""
    root = Path(__file__).resolve().parent.parent
    src = root / "site" / "src"
    attrs, calls = {}, {}
    for f in sorted(src.rglob("*")):
        if f.suffix not in (".astro", ".ts", ".js") or not f.is_file():
            continue
        text = f.read_text(encoding="utf-8")
        rel = str(f.relative_to(root))
        for name in re.findall(r'data-ev=["\']([^"\']+)["\']', text):
            attrs.setdefault(name, set()).add(rel)
        # Literal single-argument calls only. at.track('search-' + ctx) builds
        # its name at runtime and has no attribute anywhere to collide with.
        for name in re.findall(r"at\.track\(\s*['\"]([^'\"]+)['\"]\s*[,)]", text):
            calls.setdefault(name, set()).add(rel)
    out = []
    for name in sorted(set(attrs) & set(calls)):
        out.append("event %r is counted twice: data-ev in %s and an at.track() "
                   "call in %s. One owner per event (2026-08-20 double-count)"
                   % (name, ", ".join(sorted(attrs[name])), ", ".join(sorted(calls[name]))))
    return out


def check_a_state_class_dies_without_an_actor_hop():
    """Every class of the app that can die does so without a MainActor hop
    (2026-11-17, widened 2026-12-15).

    Under the app's default MainActor isolation a class's deinit goes through
    Swift's back-deployed deinit-on-executor, and on iOS 18 that hop can abort
    ("pointer being freed was not allocated" in TaskLocal::StopLookupScope).
    It was SheetDragClock on 2026-11-16, MapTab's TreesMemo a day later, PinPull
    on 12-10 and Account on 12-15. Until then this looked only at classes a
    `@State private var` builds, so ContentView's `@State fileprivate` stores and
    the map's own classes (its Coordinator, the map view) were never read. Now
    every class counts, unless it is `nonisolated`, carries `nonisolated
    deinit {}`, or is a `static let shared` that lives as long as the app.
    """
    app = ROOT / "ios" / "AncientTrees" / "AncientTrees"
    if not app.is_dir():
        return []
    out = []
    for f in sorted(app.rglob("*.swift")):
        text = f.read_text(encoding="utf-8")
        for m in re.finditer(r"^([ \t]*)((?:@?\w+(?:\([^)\n]*\))?\s+)*)class\s+([A-Z]\w*)\b[^{\n]*\{",
                             text, re.M):
            end = re.search(r"^%s\}" % re.escape(m.group(1)), text[m.end():], re.M)
            body = text[m.end():m.end() + (end.start() if end else 400)]
            if ("nonisolated" in m.group(2) or "nonisolated deinit" in body
                    or re.search(r"static let shared\b", body)):
                continue
            out.append("%s (%s): its deinit hops to the MainActor, which can abort on iOS 18: "
                       "add `nonisolated deinit {}` as its first line (see SheetDragClock, "
                       "BottomSheet.swift)" % (m.group(3), f.relative_to(ROOT)))
    return out


def check_one_tree_card():
    """The eleventh ratchet check, from 2026-08-18.

    Hidde asked for one component so that "als we in de toekomst daar
    verbeteringen doorvoeren zorgen dat dat overal gebeurt consistent". Before
    it, a tree rendered two ways: the city page's .tree-card and a smaller
    .entry with a 96px thumb on the park, species and collection pages, and
    every improvement to one missed the other. A component only holds the line
    while nobody hand-rolls a second card next to it, which is exactly what
    happened last time (the 2026-08-14 audit found the same with hearts).

    So: no built page may ship the retired .entry-thumb/.entry-body markup for
    a tree. Cheap, and it fails the moment someone copies the old pattern back
    in rather than adding a prop to TreeCard.astro."""
    out = []
    offenders = []
    for page in sorted(DIST.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        if "entry-thumb" in html or "entry-body" in html:
            offenders.append(str(page.relative_to(DIST)))
    if offenders:
        out.append("%d page(s) render the retired .entry tree markup instead of "
                   "TreeCard.astro, which is how the two cards drifted apart in the "
                   "first place: %s" % (len(offenders), ", ".join(offenders[:5])))
    return out


def check_species_face_is_chosen():
    """The twelfth ratchet check, from 2026-08-23. This class of error has now
    appeared on two separate days, which is what turns a lesson into a check.

    On 2026-08-21 Hidde said the London Plane and Ginkgo cards were showing the
    wrong pictures, and `face_tree_id` was added to the species schema so a
    person could pin one. It was wired into the homepage shelves by hand and
    nowhere else. Two days later he opened /species and got the Horse Chestnut
    card fronted by a close-up of red survey paint around a wound on a trunk,
    because that page still took the first photograph it happened to find.

    No ranking can catch that. Only a person can see that a picture is of bark
    rather than of a tree, and the pin is how they say so, which makes a page
    that ignores the pin worse than one with no ranking at all.

    So: any page that reads the species collection and draws a card must go
    through speciesFace() or consult face_tree_id itself. Source-level, because
    the built HTML cannot tell you how a url was chosen."""
    out = []
    root = Path(__file__).resolve().parent.parent
    pages = root / "site" / "src" / "pages"
    if not pages.exists():
        return out
    for f in sorted(pages.rglob("*.astro")):
        src = f.read_text(encoding="utf-8")
        draws_species_card = ("speciesCards" in src or "speciesShelf" in src
                              or "pinnedSpeciesPhoto" in src)
        if not draws_species_card:
            continue
        if "speciesFace(" in src or "face_tree_id" in src:
            continue
        out.append("%s draws a species card without speciesFace() or face_tree_id, "
                   "so a person cannot override what it picks. That is how a bark "
                   "close-up came to front the Horse Chestnut page."
                   % f.relative_to(root))
    return out


def check_park_key_is_one_function():
    """The fourteenth ratchet check, from 2026-08-25, and the cheapest lesson in
    this file: a composite key belongs to a function, not to a template literal
    copied from page to page.

    groupTreesByPark() keyed its map with a NUL byte between the city slug and
    the park name. Five pages built the same key with a plain space. Nothing
    broke for as long as every page only ever looked its own map up with its own
    key, and the two schemes never met. Then two real lookups crossed them: the
    parks facet in /api/browse.json came back empty (467 groups, 24 intros, zero
    matches), and every tree page's link to its park page had been silently
    missing for as long as that filter had existed. No error, no failing test,
    nothing in the built HTML to notice.

    So: nobody writes that key by hand any more. parkGroupKey() in
    site/src/lib/parks.ts owns it."""
    out = []
    root = Path(__file__).resolve().parent.parent
    src = root / "site" / "src"
    if not src.exists():
        return out
    # `${something-slug} ${something-park}`, in either order, which is the shape
    # every one of the five hand-built keys had.
    pattern = re.compile(r"\$\{[^}]*(?:[Ss]lug|city\.id)\}[^`$]{0,3}\$\{[^}]*[Pp]ark")
    for f in sorted(list(src.rglob("*.ts")) + list(src.rglob("*.astro"))):
        for line_no, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if pattern.search(line):
                out.append("%s:%d builds a park key by hand. Use parkGroupKey(): the "
                           "separator is a NUL byte and a space silently matches "
                           "nothing" % (f.relative_to(root), line_no))
    return out



def check_every_feed_is_in_the_version():
    """The fourteenth ratchet check, from 2026-08-28.

    THE GATE IN FRONT OF THE FEEDS ASKED ABOUT THE WRONG FILE. /api/version.json
    is the cheap poll an app makes on launch: same version, nothing to fetch.
    Its hash covered the TREE data alone, so a change to any other feed was
    invisible to every installed phone. Four city faces were pinned by hand on
    2026-08-28, went live on the website and in /api/browse.json within minutes,
    and could not reach a single app. Hidde: "still not seein new thumbs in app".

    Second time this exact shape has bitten, which is what makes it a check
    rather than a note. site/src/lib/walks.ts already carries the story of a
    phone that was "up to date with a file it had never heard of", from when
    browse.json was added and no synced phone ever asked for it.

    The app's own Sync.swift is the source of truth for which feeds exist,
    because it is the thing doing the downloading. Anybody adding a feed there
    is told here that the version has to cover it, before a release rather than
    after one.
    """
    sync = ROOT / "ios" / "AncientTrees" / "AncientTrees" / "Kit" / "Sync.swift"
    version = ROOT / "site" / "src" / "pages" / "api" / "version.json.ts"
    if not sync.exists() or not version.exists():
        return []

    feeds = set(re.findall(r'"/api/([a-z]+)\.json"', sync.read_text()))
    feeds.discard("version")          # the poll cannot poll itself
    if not feeds:
        return ["qa: could not read any feed out of Sync.swift, so this check "
                "proved nothing. Look at it rather than deleting it."]

    # THE IMPORT, not the word. The first version of this asked whether the
    # feed's name appeared anywhere in the file, and the long comment above the
    # imports names every one of them, so a file that had stopped hashing
    # browse.json still passed. Proved by deleting the import and watching this
    # find nothing (2026-08-28). It asks for the module specifier now, which is
    # code rather than prose.
    #
    # Since 2026-12-15 the hash is made in lib/catalogue-version.ts, which trees.json
    # shares, so that is where the imports are read; and version.json has to take its
    # version from there, or the imports would cover nothing.
    src = version.read_text()
    shared = ROOT / "site" / "src" / "lib" / "catalogue-version.ts"
    hashed = shared.read_text() if shared.exists() else ""
    if "const version = await catalogueVersion(trees);" not in src:
        return ["api/version.json.ts does not take its version from catalogueVersion(trees) "
                "(lib/catalogue-version.ts), the hash of every feed the app downloads."]

    def covered(feed):
        # Every feed reaches the hash through its own route's GET, except the
        # trees, which this endpoint already builds itself with feedTrees in
        # order to report the count. Both are real coverage; only a feed that
        # arrives by neither is invisible to a phone.
        m = re.search(r'import \{ GET as (\w+) \} from "\.\./pages/api/%s\.json"' % feed, hashed)
        if m:
            return m.group(1) + "()" in hashed
        return feed == "trees" and "feedTrees(" in src and "JSON.stringify(trees)" in hashed

    missing = sorted(f for f in feeds if not covered(f))
    if not missing:
        return []
    return [f"lib/catalogue-version.ts does not cover {', '.join(missing)}, which the app "
            f"downloads (Kit/Sync.swift). A change to those feeds would be invisible "
            f"to every installed phone: it asks version.json, sees no change, and "
            f"never fetches the file that moved. Hash them into the version."]


def check_no_collection_is_empty():
    """A collection page nobody can see any trees on.

    Four of them shipped that way and stayed that way. A GENERATED collection
    (the tallest, the thickest, the autumn and the harvest lists) ranks itself
    at build time and carries an EMPTY entries array in its own file, so every
    reader other than the collection page itself saw a collection with nothing
    in it: /collections printed "0 trees, 0 cities" under a placeholder where a
    photograph belongs, and /api/browse.json dropped them from the app outright
    on a "has no trees" filter. The pages themselves were fine the whole time,
    which is why nobody caught it from the pages.

    So the check asks the question a reader asks, of both surfaces at once:
    does this collection show me any trees. It cannot be answered from the data
    files, because for half of them the answer is only true after a build."""
    out = []
    index = DIST / "collections.html"
    if not index.exists():
        return ["collections.html missing from the build"]
    html = index.read_text(encoding="utf-8")
    cards = re.findall(r'<a class="exc-card" href="/collections/([^"]+)">(.*?)</a>', html, re.S)
    if not cards:
        return ["collections.html lists no collections at all"]
    for slug, body in cards:
        m = re.search(r"<span>\s*(\d+) trees", body)
        if not m:
            out.append(f"/collections: the {slug} card names no tree count")
        elif m.group(1) == "0":
            out.append(f"/collections: the {slug} card says 0 trees; a generated "
                       f"collection's own file holds an empty entries array, so "
                       f"read it through collectionEntries()")
        page = DIST / "collections" / f"{slug}.html"
        if page.exists() and "tree-card-top" not in page.read_text(encoding="utf-8"):
            out.append(f"/collections/{slug}: the page renders no tree cards")

    browse_path = DIST / "api" / "browse.json"
    if browse_path.exists():
        feed = json.loads(browse_path.read_text(encoding="utf-8"))
        in_feed = {c.get("slug") for c in feed.get("collections", [])}
        for slug, _ in cards:
            if slug not in in_feed:
                out.append(f"/api/browse.json: {slug} is public on the website and "
                           f"missing from the app's feed")
    return out


def check_a_thumbnail_is_actually_a_thumbnail():
    """A file named -500 that is 5431 pixels wide is not a thumbnail.

    scripts/vendor_photos.py fetches Wikimedia's OWN rendering at each width,
    which is right and is why it re-encodes nothing. For every other source
    there is no such rendering, so it fell back to the ORIGINAL url and wrote
    the master verbatim into the -500 file. Nothing looked wrong: the page
    renders, the picture is correct, and the browser scales it down.

    Measured 2026-09-24, after Hidde asked for a Danish register's photographs
    to go live: 94 files, 93.6 MB between them, the largest 4.9 MB at 5431 px,
    every one of them served to a phone as a card thumbnail. Cadiz, the
    photograph calibration city, held six of them. After the fix, 8.2 MB.

    This is the cheapest check on the list and it guards the thing no other
    layer measures: not whether the page is right, but whether it is heavy.
    """
    import re as _re
    out = []
    try:
        from PIL import Image
    except ImportError:
        return []
    photos = os.path.join(ROOT, "site", "public", "photos")
    for name in sorted(os.listdir(photos)) if os.path.isdir(photos) else []:
        m = _re.search(r"-(\d+)\.jpg$", name)
        if not m:
            continue
        want = int(m.group(1))
        path = os.path.join(photos, name)
        try:
            with Image.open(path) as im:
                w = im.width
        except Exception:
            continue
        if w > want * 1.15:
            out.append("%s is %d pixels wide in a -%d file (%.0f KB). "
                       "vendor_photos.py downscales a master; re-run it or resize the file."
                       % (name, w, want, os.path.getsize(path) / 1000.0))
    return out


def check_the_app_never_loads_our_original():
    """The app feed never hands a phone the original of a photograph we host.

    Hidde, 2026-12-08, after a map card's photograph loaded slowly: "hoe zorg
    je dat je deze fout niet steeds maakt". The website's map card loaded the
    1600 pixel original (924 KB) for a 320 card; fixed the same morning, and
    then the app's map card turned out to do it too, through the feed's
    `hero`, which asked for 1280 where only the original stood: 925 trees.
    photocheck.py measures the website in a browser; nothing measured what the
    feed gives the phones. This reads the built feed: a `thumb` or `hero` on
    our own domain without a width in its name is the original, and fails
    when the photograph is wider than the copy that should have been there.
    """
    import re as _re
    path = DIST / "api" / "trees.json"
    if not path.exists():
        return []
    doc = json.loads(path.read_text(encoding="utf-8"))
    trees = doc.get("trees", []) if isinstance(doc, dict) else doc
    bad = []
    for t in trees:
        p = t.get("photo") or {}
        for ph in [p] + list(p.get("photos") or t.get("photos") or []):
            if not isinstance(ph, dict):
                continue
            width = ph.get("width") or 0
            for field, copy in (("thumb", 800), ("hero", 1200)):
                u = ph.get(field) or ""
                # Ours on either host: the site's /photos/ until 2026-12-09,
                # the Supabase bucket since (images.ts hosted()).
                ours = "ancienttrees.app/photos/" in u or "/storage/v1/object/public/photos/" in u
                if not ours or _re.search(r"-\d{3,4}\.jpg$", u):
                    continue
                # A photo swiped inside a hero frame much narrower than itself
                # is cropped by height and needs more than the 1200 copy
                # (app-feed.ts WIDER_THAN_FRAME, Hidde 2026-12-09, option 2).
                frame = p.get("frame") or 0
                if (field == "hero" and frame and ph.get("height")
                        and width / ph["height"] / frame > 1.2):
                    continue
                if width > copy * 1.15:
                    bad.append("%s %s: %s (%d px)" % (t.get("id"), field, u.rsplit("/", 1)[-1], width))
    out = []
    if bad:
        out.append("the app feed hands phones %d original photograph(s) where a %s copy belongs "
                   "(vendor_photos.py --small makes them; thumbUrl must ask for a width we host): %s"
                   % (len(bad), "800/1200", "; ".join(bad[:5])))
    # And Wikimedia's own 1280 (up to 1.5 MB) where our 1200 belongs (Hidde,
    # 2026-12-08, "Ja, bouw het"): photos.yml fetches the copies into the
    # Actions cache each night and the deploy restores it, so a few new trees
    # may wait a night; hundreds means the cache did not come back.
    wiki = sorted({t.get("id") for t in trees
                   if "upload.wikimedia.org" in ((t.get("photo") or {}).get("hero") or "")})
    if len(wiki) > 25:
        out.append("the app feed sends %d heroes to Wikimedia's own 1280 where our 1200 copy belongs "
                   "(the phone-copies cache did not come back: gh workflow run photos.yml, then deploy): %s"
                   % (len(wiki), ", ".join(wiki[:5])))
    return out


def check_species_answer_to_their_latin_name():
    """A species answers to its scientific name on every surface, 2026-10-03.

    A reader asked for Latin names, and Hidde: "which makes a lot of sense".
    Somebody who knows a tree as Quercus robur should find the Pedunculate Oak
    page by typing either, which is what iNaturalist's autocomplete does
    (CONVENTIONS.md, "Searching a species by its scientific name"). The name is
    an ANSWER the species intro already holds, so it travels as data: `l` on
    the search index row, `scientific` on the browse.json facet, and an
    italic line under the species page's H1. The app reads the feed field and
    the website reads the index; neither parses a parenthetical.

    This guards the three places it travels through, because the facet field
    had been in browse.json for six weeks with nothing decoding it, which is
    exactly how a feature stops at one surface without anybody noticing."""
    out = []
    index = DIST / "search-index.json"
    if index.exists():
        rows = json.loads(index.read_text(encoding="utf-8")).get("s", [])
        missing = [r.get("n") for r in rows if not (r.get("l") or "").strip()]
        if missing:
            out.append("search-index.json: %d species row(s) carry no scientific name (l): %s"
                       % (len(missing), ", ".join(str(m) for m in missing[:5])))
    browse = DIST / "api" / "browse.json"
    if browse.exists():
        facets = json.loads(browse.read_text(encoding="utf-8")).get("species", [])
        missing = [f.get("name") for f in facets if not (f.get("scientific") or "").strip()]
        if missing:
            out.append("browse.json: %d species facet(s) carry no scientific name: %s"
                       % (len(missing), ", ".join(str(m) for m in missing[:5])))
    species_dir = DIST / "species"
    if species_dir.exists():
        for page in sorted(species_dir.glob("*.html")):
            if page.stem == "index":
                continue  # the /species index, not a species
            if '<p class="sci-name"><i lang="la">' not in page.read_text(encoding="utf-8", errors="replace"):
                out.append("/species/%s: no scientific name under the H1" % page.stem)
    return out


def check_species_answer_to_every_name():
    """A species answers to every name it goes by, on both surfaces, 2026-10-31.

    Hidde: "when adding a tree I often dont know the english name - some
    people might even prefer latin names can we make the specie database
    smarter and easier to search through on every occasion in the app
    possible". The names are data (data/species-names.json, written by
    scripts/species_names.py) and travel as `names` on /api/species.json for
    the app and as `a` on the search index's species rows for the website.

    Guarded here: the dictionary exists and covers the species we map, both
    feeds carry it, and every app screen that searches species goes through
    the one matcher (Kit/SpeciesSearch.swift) rather than a filter of its own,
    which is how the Latin reached three screens and missed none only because
    somebody went looking."""
    out = []
    root = Path(__file__).resolve().parent.parent
    names_path = root / "data" / "species-names.json"
    if not names_path.exists():
        return ["data/species-names.json is missing: run python3 scripts/species_names.py"]
    rows = json.loads(names_path.read_text(encoding="utf-8")).get("species", [])
    mapped = {r["common"] for r in rows if r.get("mapped", True)}
    named = sum(1 for r in rows if r.get("mapped", True) and r.get("names"))
    if len(mapped) and named < len(mapped) // 3:
        out.append("data/species-names.json: only %d of %d mapped species have another name to search by"
                   % (named, len(mapped)))
    feed = DIST / "api" / "species.json"
    if feed.exists():
        if not json.loads(feed.read_text(encoding="utf-8")).get("names"):
            out.append("api/species.json carries no `names`: the app's species search is English and Latin only")
    index = DIST / "search-index.json"
    if index.exists():
        s = json.loads(index.read_text(encoding="utf-8")).get("s", [])
        if s and not any(r.get("a") for r in s):
            out.append("search-index.json: no species row carries its other names (a)")
        # A place whose address is only a redirect to its one tree opens the
        # map from the search, never that redirect (Hidde, 2026-12-20, Etoy).
        for r in json.loads(index.read_text(encoding="utf-8")).get("c", []):
            stub = DIST / ("%s.html" % r["u"])
            if not r.get("o") and stub.exists() and "Moved: this tree" in stub.read_text(encoding="utf-8")[:3000]:
                out.append("%s: its search row opens a redirect to its one tree, not the map (o in search-index.json)" % r["u"])
    screens = root / "ios" / "AncientTrees" / "AncientTrees" / "Screens"
    for name in ("SpeciesPicker.swift", "SpeciesChooser.swift", "MapSearch.swift", "IndexPages.swift"):
        f = screens / name
        if f.exists():
            text = f.read_text(encoding="utf-8")
            if "filterSpecies(" not in text and "speciesHit(" not in text:
                out.append("%s searches species without Kit/SpeciesSearch.swift" % name)
    # The website's map filter is the app's SpeciesPicker too (Hidde, same day:
    # "can we improve this also on app please thing cross platform always"): a
    # sheet you type into that reads the same names, never a select of 521
    # English names.
    # Since 2026-11-01 the row is one component and one script, shared by
    # /explore and the city map (MapFilters.astro, map-filters-js.ts).
    explore = root / "site" / "src" / "components" / "MapFilters.astro"
    mapjs = root / "site" / "src" / "lib" / "map-filters-js.ts"
    if explore.exists() and mapjs.exists():
        e, m = explore.read_text(encoding="utf-8"), mapjs.read_text(encoding="utf-8")
        if 'id="sp-sheet"' not in e or "<select" in e:
            out.append("MapFilters.astro: the species filter is not the species sheet")
        if "/api/species.json" not in m:
            out.append("map-filters-js.ts: the species sheet does not read the names from /api/species.json")
    else:
        out.append("MapFilters.astro or map-filters-js.ts is gone: the map's species sheet has no home")
    return out


def check_faces_travel_to_the_app():
    """The thirteenth ratchet check, from 2026-08-25.

    Hidde, on a species card fronted by a photograph of a fountain: "do you save
    the thumbnails between app and web and make sure we use the same ones?" We
    did not. The website ranks the photographs in a set and honours a pin set by
    hand (hero_tree_id, face_tree_id); the app took the FIRST tree it found with
    a picture, because /api/browse.json carried no answer for it to read. So one
    city could wear two faces depending on which screen you were holding, and a
    pin fixed exactly one of them.

    This is the same class of error as the twelfth check above, one surface
    further out: there, a page ignored the pin; here, a whole platform did. The
    fix is that the choice travels as DATA (a tree id in the feed) rather than as
    a rule implemented twice, so this check guards both halves of that.

    Half one: every facet in the feed names its face, and every face it names is
    a live tree with a usable photograph.

    Half two: no Swift screen picks a card face by taking the first tree with a
    photograph. That line is what this whole exercise was about, and it reads so
    naturally that it will be typed again."""
    out = []
    root = Path(__file__).resolve().parent.parent
    browse_path = DIST / "api" / "browse.json"
    trees_path = DIST / "api" / "trees.json"
    if browse_path.exists() and trees_path.exists():
        browse = json.loads(browse_path.read_text(encoding="utf-8"))
        feed = json.loads(trees_path.read_text(encoding="utf-8"))
        trees = feed["trees"] if isinstance(feed, dict) else feed
        photographed = {t["id"] for t in trees if t.get("photo")}
        live = {t["id"] for t in trees}
        # Which trees each facet holds, so "no face" can be told apart from "no
        # photograph anywhere in this facet", which is an honest null.
        members = {}
        for kind in ("collections", "parks", "species"):
            for f in browse.get(kind, []):
                members[(kind, f.get("slug") or f.get("name"))] = set(f.get("trees") or [])
        by_city, by_country = {}, {}
        for t in trees:
            by_city.setdefault(t.get("city_slug"), set()).add(t["id"])
            by_country.setdefault(t.get("country"), set()).add(t["id"])
        for f in browse.get("cities", []):
            members[("cities", f.get("slug"))] = by_city.get(f.get("slug"), set())
        for f in browse.get("countries", []):
            members[("countries", f.get("slug"))] = by_country.get(f.get("name"), set())

        for kind in ("cities", "countries", "species", "parks", "collections"):
            facets = browse.get(kind)
            if facets is None:
                out.append("/api/browse.json carries no %s facet, so the app has "
                           "nothing to read and goes back to guessing" % kind)
                continue
            for f in facets:
                key = f.get("slug") or f.get("name")
                if "face" not in f:
                    out.append("%s facet %s names no face, so the app picks its own "
                               "picture and the two surfaces drift" % (kind, key))
                    continue
                face = f.get("face")
                mine = members.get((kind, key), set())
                if face is None:
                    if mine & photographed:
                        out.append("%s facet %s has a photographed tree and still "
                                   "names no face" % (kind, key))
                elif face not in live:
                    out.append("%s facet %s names face %s, which is not a live tree"
                               % (kind, key, face))
                elif face not in photographed:
                    out.append("%s facet %s names face %s, which has no usable "
                               "photograph" % (kind, key, face))

    ios = root / "ios"
    if ios.exists():
        for f in sorted(ios.rglob("*.swift")):
            src = f.read_text(encoding="utf-8")
            for line_no, line in enumerate(src.splitlines(), 1):
                if "first { $0.photo != nil }" in line or "first { $0.photo != nil &&" in line:
                    out.append("%s:%d picks a card face by taking the first tree with "
                               "a photograph. The face is decided on the server and "
                               "travels in the feed; read catalogue.face(...)"
                               % (f.relative_to(root), line_no))
                # The credit's wording was the same failure one field along: the
                # app trimmed the host out of the photographer's name while the
                # website printed it in full, so one photograph carried two
                # credits. Hidde picked the short one (2026-08-26, "ingekort
                # natuurlijk"), creditName() owns it, and the feed carries the
                # output as attribution_short. A host name in Swift means
                # somebody has started trimming here again.
                if "Wikimedia Commons" in line and "//" not in line.split("Wikimedia")[0]:
                    out.append("%s:%d names a photo host in code. The credit is "
                               "shortened by creditName() on the server and arrives "
                               "as attribution_short; read Photo.name"
                               % (f.relative_to(root), line_no))
    return out


def check_inline_scripts_parse():
    """Every inline script in the built pages must actually parse.

    Written 2026-09-18, after the whole sign-in script was dead on every page
    of the site and not one gate said so. A regex written into a TypeScript
    template literal lost a backslash on its way out, so the emitted file
    carried `replace(//+$/, '')`, the browser refused the entire <script>, and
    with it went atOpenSignIn, the save heart's funnel, the drag-to-dismiss and
    the magic-link catcher. 11,836 pages carried it. The build passed, qa
    passed, preflight passed, the smoke test passed, because a broken inline
    script is SILENT: the browser drops it and renders the page perfectly.

    That is the gap this closes. qa already refuses script source LEAKING as
    visible text (the 2026-07-29 bug class) and never asked whether the script
    it cannot see is valid.

    The work is scripts/inline_scripts.js, because node is the only thing in
    this toolchain that can answer "would a browser accept this", and one node
    process walking the whole tree costs 24 seconds where spawning one per page
    costs seven minutes. So every page is checked and no sampling rule has to
    be trusted.
    """
    out = []
    node = shutil.which("node")
    if not node:
        return out  # CI has node; a machine without it is not the gate
    helper = Path(__file__).resolve().parent / "inline_scripts.js"
    r = subprocess.run([node, str(helper), str(DIST)],
                       capture_output=True, text=True)
    if r.returncode not in (0, 1):
        return [f"inline script check could not run: {(r.stderr or '').strip()}"]
    for line in (r.stdout or "").splitlines():
        if line.strip():
            out.append(line.strip())
    return out


def check_sheet_integrity():
    """The tenth ratchet check, from 2026-08-18.

    The phone city page is a Google Maps bottom sheet, and it is three parts
    that only work together: the CSS that makes .panel a fixed, transformed
    sheet, the markup that gives it a grab handle and an inner scroller, and
    the script that sets the transform. On 2026-08-17 the CSS shipped alone.
    With no script the sheet sits at translateY(0) covering the map, and with
    no .sheet-body the overflow:hidden lands on the panel itself, so 114 city
    pages in two languages served no map AND could not be scrolled. Nothing
    failed: the build passed, the smoke test passed, the deploy went green.

    This is the same shape as the hearts-need-the-dialog check above: a set of
    parts that must never separate. So it is enforced the same way, against the
    built pages rather than the templates, because what ships is what matters.

    Widened on 2026-08-18 to every page built on the .split layout, which is
    now /explore as well as the city pages (Hidde: "kunnen we die paginas
    consistent met elkaar houden"). That is the point of keying on the layout
    rather than on a page name: a future page that adopts the split gets the
    same sheet or it does not ship.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    css = (root / "site" / "public" / "assets" / "style.css").read_text(encoding="utf-8")
    if "[data-detent=" not in css:
        return out  # the sheet layout is not in the stylesheet; nothing to pair
    need = (('id="sheet"', "the id the script looks for"),
            ("sheet-grab", "the drag handle the peek is measured from"),
            ("sheet-body", "the inner scroller, without which the list cannot scroll"),
            ("atSheetFocus", "the sheet script itself"))
    broken = []
    for page in sorted(DIST.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        # The layout is the trigger, not the page: any page built on .split
        # owes the sheet its parts. panel-head is that layout's own marker and,
        # unlike a class attribute, cannot be missed by an attribute reorder.
        if "panel-head" not in html and 'class="split"' not in html:
            continue
        missing = [why for token, why in need if token not in html]
        if missing:
            broken.append("%s (missing %s)" % (page.relative_to(DIST), "; ".join(missing)))
    if broken:
        out.append("%d page(s) carry the bottom-sheet CSS without all of its parts, "
                   "which serves a city page with the map hidden and the list unscrollable: %s"
                   % (len(broken), ", ".join(broken[:5])))
    return out


# The ninth ratchet check, and the class has now failed twice, which is the
# threshold. On 2026-08-11 a run rendered a submitter's name on a tree page and
# Hidde ruled it out absolutely, on any channel: "privacy technisch echt een no
# go... ookal is het via formulier niet meer doen nooit". On 2026-08-16 the
# Spanish tree template was found still PROMISING it, "y aparecerá en esta
# página con tu nombre", on every photo-less Spanish tree page, while
# /contribute said in English that we never publish a name. The site was
# contradicting itself and offering something we must not deliver.
#
# A promise is worse than the act: it invites people to send a name expecting
# publication. So this greps the built pages rather than the templates, because
# what ships is what matters and a new template would have to be remembered.
# Photo credits are deliberately not caught: "Photo: X (CC BY)" names a
# photographer whose licence obliges the credit, which is a different thing.
#
# "con su nombre" is deliberately NOT on this list, though it once was. Spanish
# "su" is both third-person ("his/her/their") and formal second-person
# ("your"), and the site's own copy always addresses the reader informally
# ("tu", see TranslatedTreePage.astro), so "su" in translated prose is
# essentially always someone else's "his/her", not a promise to the reader.
# It fired on Palma de Mallorca's Spanish story on 2026-09-02, a documented
# 1989 civic gift ("le prometió a Batle una placa con su nombre", the city
# promised Batle, the tree's donor, a plaque with HIS name) and failed the
# deploy gate twice on a sentence that was never a privacy problem. The
# original 2026-08-16 violation this check exists for used "con tu nombre"
# specifically, which "su" was only ever a guessed formal-register variant of.
NAME_PROMISES = (
    "con tu nombre",
    "with your name",
    "met je naam",
    "met jouw naam",
    "credited by name",
    "we will credit you",
)


def check_no_name_promise(pages):
    out = []
    for page in pages:
        try:
            low = page.read_text(encoding="utf-8").lower()
        except OSError:
            continue
        for pat in NAME_PROMISES:
            if pat in low:
                out.append(
                    f"{page.relative_to(DIST)}: promises to publish a person's name ({pat!r}). "
                    "We never publish a submitter's name, whatever channel it arrived through; "
                    "a photographer's licence credit is the only name on this site."
                )
    return out


def _ages_disagree(said):
    """agesDisagree() of site/src/lib/age-short.ts: a later clause states an age
    that the first clause's age does not overlap."""
    found = []
    for clause in re.sub(r"\([^)]*\)", "", said).split(";"):
        ages = [(int(m[1].replace(",", "")), int((m[2] or m[1]).replace(",", ""))) for m in re.finditer(
            r"(\d[\d,]*)(?:\s*(?:-|\u2013|to|and)\s*(?:over |nearly |about )?(\d[\d,]*))?\+?[\s-]years?\b"
            r"(?!\s+(?:when|since|later|after|before|ago)\b)", clause, re.I)]
        found.append(next((a for a in ages if a[0] >= 10), None))
    return bool(found[0]) and any(a and (a[0] > found[0][1] or a[1] < found[0][0]) for a in found[1:])


def check_pages_say_what_is_true(pages):
    """The built pages, held against the data, for the sentences that were false
    in the audit of 2026-12-25: a planting year as an age in the text Google
    shows ("A 1863-year-old Pedunculate Oak", 29 pages), a city that names a
    tree of 163 its oldest above a card that says 530 (5 cities), country totals
    on the homepage below the country's own page (all 10), "every tree page
    lists its sources" with 220 pages that list none, and "every country on the
    map" over a list without 30 of them.

    Reads the HTML and not the code, so it holds whichever file writes the
    sentence next. Hidde, 2026-12-25: the promise has to be a check, not my word.
    Removing this needs Hidde."""
    import html as _html
    out = []
    num = lambda x: int(x.replace(",", ""))
    by_name = {}
    for f in (ROOT / "data" / "cities").glob("*.json"):
        for t in json.loads(f.read_text(encoding="utf-8")).get("trees") or []:
            by_name[(f.stem, t.get("name"))] = t
    no_sources, totals, home, index, promises = [], {}, "", "", []
    for page in pages:
        rel = page.relative_to(DIST).as_posix()
        rel = re.sub(r"(/index)?\.html$", "", rel)
        rel = "" if rel == "index" else rel
        text = page.read_text(encoding="utf-8", errors="replace")
        if rel == "":
            home = text
        elif rel == "countries":
            index = text
        m = re.search(r'<p class="eyebrow">([\d,]+) trees? · ([\d,]+) places?', text)
        if m and "/" not in rel:
            totals[rel] = (num(m[1]), num(m[2]))
        for m in re.finditer(r"\b(?:every|each) tree page (?:lists|names)[^.<]*source|\bevery country on the map", text, re.I):
            promises.append((rel, m[0]))
        m = re.search(r"The oldest on this page is (.{3,90}?) \(~?[^)]*?([\d,]+) years?\)", text)
        if m:
            cards = [num(n) for n in re.findall(r'data-meta="[^"]*? · ~?(?:[\d,]+-)?([\d,]+) years?"', text)]
            if cards and max(cards) > num(m[2]):
                out.append(f"/{rel}: says the oldest is {_html.unescape(m[1])} ({m[2]} years), "
                           f"and a card on the same page says {max(cards)} years (lib/trees.ts oldestTree)")
        if rel.count("/") != 1:
            continue
        m = re.search(r'"@type":"TouristAttraction","name":("(?:[^"\\\\]|\\\\.)*")', text)
        tree = by_name.get((rel.split("/")[0], json.loads(m[1]))) if m else None
        if not tree:
            continue
        if "tree-sources" not in text.split("</style>")[-1]:
            no_sources.append(rel)
        said = tree.get("age_estimate") or ""
        lo, hi = tree.get("age_min") or 0, tree.get("age_max") or 0
        meta = re.search(r'<meta name="description" content="([^"]*)"', text)
        title = re.search(r"<title>(.*?)</title>", text, re.S)
        for where, line in (("description", meta), ("title", title)):
            a = re.search(r"\b([\d,]+)\+?[- ]year[- ]old\b", line[1] if line else "", re.I)
            # The composed opening only: a story may say "a 400-year-old church".
            if not a or (where == "description" and a.start() > 3):
                continue
            n = num(a[1])
            # Two sources, two ages ("over 1,500 by the sign; 400 to 800 by the
            # register"): the description states neither (Perth, 2026-12-28).
            if where == "description" and _ages_disagree(said):
                out.append(f"/{rel}: the description says {a[0]!r}, and the data gives two ages that "
                           f"disagree: {said!r} (lib/age-short.ts agesDisagree)")
                continue
            stated = re.search(r"(?<![\d,])0*%s(?![\d,]*\d)[^.;]{0,30}?years?\b" % re.escape(f"{n:,}"), said) \
                or re.search(r"(?<!\d)%d(?!\d)[^.;]{0,30}?years?\b" % n, said)
            # "often cited as roughly 800" inside bounds of 300-800 is an age too.
            stated = stated or (where == "title" and lo and hi and re.search(r"\byears?\b", said))
            if (lo and n < lo * 0.97) or (hi and n > hi * 1.03) or not stated or "million" in said:
                out.append(f"/{rel}: the {where} says {a[0]!r}, and the data says {said!r} "
                           f"({lo or '?'}-{hi or '?'}). An age is a number followed by years (lib/age-short.ts statedAge)")
    for rel, words in promises:
        if no_sources or "country" in words.lower():
            out.append(f"/{rel}: {words!r} is not true: {len(no_sources)} tree pages list no source"
                       if "country" not in words.lower() else
                       f"/{rel}: {words!r} is not true: /countries lists only the countries with a page")
    seen = 0
    for name, body in (("homepage", home), ("/countries", index)):
        for href, card in re.findall(r'<a class="(?:shelf|exc)-card" href="/([a-z-]+)"(.*?)</a>', body, re.S):
            m = re.search(r"([\d,]+) cit(?:y|ies) &middot; ([\d,]+) trees?<", card)
            if not m or href not in totals:
                continue
            seen += 1
            places, trees = num(m[1]), num(m[2])
            if (trees, places) != totals[href]:
                out.append(f"{name}: {href} is {places} cities and {trees} trees on its card, "
                           f"and {totals[href][1]} and {totals[href][0]} on its own page")
    if home and index and seen < 15:
        out.append(f"only {seen} country cards could be compared with their pages: the markup changed, "
                   "so teach check_pages_say_what_is_true the new one")
    return out


def check_tree_count_claims(pages):
    """A rendered "N trees" claim may never overstate what we actually map.

    Added 2026-08-23 with the app overlay, which is the first site-wide count
    this project has published. Hidde asked the right question before it
    shipped ("die aantal trees gaat natuurlijk de hele tijd omhoog dus hoe
    doen we dat"), and the answer is that the overlay generates its number
    from the data and rounds it down. This check exists for the NEXT one:
    the moment somebody types a figure into a page by hand it starts going
    stale, which is exactly the failure check_count_promises() already guards
    one city at a time. The ratchet in CLAUDE.md says the fix ships with the
    check that makes the mistake unshippable, so here it is.

    Deliberately one-sided. Understating is fine and is what rounding down
    produces; only a claim larger than the truth is a lie.
    """
    total = 0
    for f in sorted((ROOT / "data" / "cities").glob("*.json")):
        try:
            city = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for t in city.get("trees", []):
            loc = t.get("location") or {}
            if t.get("story") and loc.get("latitude") is not None and loc.get("longitude") is not None:
                total += 1
    if not total:
        return []
    # Four figures and up only: "10 trees" is a city page counting its own,
    # which check_count_promises() already owns.
    # Only OUR OWN claim about OUR OWN collection, which is rendered in exactly
    # one sentence, by AppModal.astro from roundedTrees(): "Over 1,800 old trees
    # worth the walk", and its Spanish twin. Nothing else on a page is this
    # check's business.
    #
    # The first version scanned every page for any four-digit number followed by
    # "trees" and it was wrong twice in one afternoon. It read the footer's
    # "(c) 2026 Ancient Trees" as a claim of 2,026 trees, on all 3,206 pages.
    # With that fixed it still refused Athens, whose Zappeion story says "most
    # of the original 1857 trees have since been replaced", and Cork, whose
    # story calls the Boole arboretum "around 2,500 trees of some 120 species".
    # Both are true facts about somebody else's planting, and a check cannot
    # tell them from a boast by counting digits.
    #
    # So it guards the thing it can actually guarantee: that the one generated
    # site-wide figure never overstates the map, and that nobody replaces the
    # helper with a number typed by hand. Editorial prose is deliberately out
    # of scope; a story that misdescribes an arboretum is a research error and
    # a reader will tell us.
    pat = re.compile(
        r"\b(\d{1,3}(?:,\d{3})+|\d{3,})\s+(?:old |ancient |remarkable )*trees worth the walk"
        r"|\b(\d{1,3}(?:\.\d{3})+|\d{3,})\s+(?:\u00e1rboles viejos|arboles viejos)", re.I)
    out = []
    for page in pages:
        try:
            text = page.read_text(encoding="utf-8")
        except OSError:
            continue
        for m in pat.finditer(text):
            raw = m.group(1) or m.group(2)
            n = int(raw.replace(",", "").replace(".", ""))
            if n > total:
                out.append(
                    f"{page.relative_to(DIST)}: claims {raw} trees, and we map {total}. "
                    "Site-wide counts are generated and rounded DOWN "
                    "(site/src/lib/tree-count.ts); never type one by hand."
                )
    return out



def check_photos_load_from_the_bucket():
    """No page or feed loads one of our photographs from the site itself.

    Hidde, 2026-12-09, "Ja, verhuis ze": the photographs moved to the public
    Supabase bucket `photos` (images.ts `hosted()`, scripts/photo_bucket.py),
    because GitHub Pages allows a 1 GB site and they were 2.35 GB of it, and
    the build output no longer carries them. A page that still names
    ancienttrees.app/photos/ or /photos/ shows a broken picture once the folder
    is gone, so any address of that shape in the built HTML, feeds, sitemaps
    or scripts fails here, before the upload. Reads the switch in images.ts:
    with PHOTOS_FROM_BUCKET false the site serves its own folder again.
    """
    src = (ROOT / "site" / "src" / "lib" / "images.ts").read_text(encoding="utf-8")
    if "export const PHOTOS_FROM_BUCKET = true" not in src:
        return []
    if not DIST.exists():
        return []
    needles = [b"ancienttrees.app/photos/", b'"/photos/', b"'/photos/", b" /photos/",
               b"(/photos/", b",/photos/", b"=/photos/"]
    hits = {}
    for path in DIST.rglob("*"):
        if path.suffix.lower() not in (".html", ".json", ".xml", ".js", ".css", ".txt", ".webmanifest"):
            continue
        rel = path.relative_to(DIST).as_posix()
        if rel.startswith("photos/"):
            continue
        try:
            blob = path.read_bytes()
        except OSError:
            continue
        for n in needles:
            i = blob.find(n)
            while i >= 0:
                # Grouped by what stands just before the address (an
                # attribute, a JSON key), so one build names every kind of
                # leak, not only the first one it met.
                before = blob[max(0, i - 24):i].decode("utf-8", "replace").replace("\n", " ")
                key = re.sub(r"[^A-Za-z_\-:=\"' ]", "", before)[-18:]
                if key not in hits:
                    hits[key] = (rel, blob[max(0, i - 60):i + 70].decode("utf-8", "replace").replace("\n", " "))
                i = blob.find(n, i + 1)
    if not hits:
        return []
    some = "; ".join("%s: ...%s..." % v for _k, v in sorted(hits.items())[:8])
    return ["%d kind(s) of built file still load a photograph from the site's own /photos/, which the "
            "deploy no longer carries (images.ts hosted() gives the bucket address): %s" % (len(hits), some)]


def check_vendored_photos_are_served():
    """Every photograph we host must actually be pointed at, and exist.

    Written 2026-08-27, the day the tree photographs stopped loading in the
    app. The cause was not a bug: the app fetched each one straight from
    upload.wikimedia.org, and a burst of 24 the way a card grid loads them
    came back 13 x HTTP 429 and 11 x 200. Wikimedia does not block us, it
    rate-limits, and the app simply grew past the threshold.

    The fix copies the files onto our own domain and points thumbUrl() at
    them, which moves the website and the app feed together because both
    already called that one function. This check exists so the fix cannot rot
    back the way it arrived: silently, with everything still green.

    Three ways it can rot, each checked:
      1. The manifest names a file that is not in the build. Every reader gets
         a 404 where a tree should be.
      2. A file sits in site/public/photos that no manifest entry points at.
         Dead weight in a repo already carrying 131 MB of photographs.
      3. The app feed hands out a relative path. A phone has no page to
         resolve it against, which would break the app worse than the rate
         limit did.
    """
    failures = []
    man_path = ROOT / "data" / "photo-manifest.json"
    if not man_path.exists():
        return []
    man = json.loads(man_path.read_text(encoding="utf-8")).get("photos", {})
    # The folder photo_bucket.py copies into the Supabase bucket before the
    # build (2026-12-09): the build output may no longer carry the photographs.
    photos_dir = ROOT / "site" / "public" / "photos"
    on_disk = {f.name for f in photos_dir.glob("*.jpg")} if photos_dir.exists() else set()

    pointed_at = set()
    for url, rec in man.items():
        for w in rec.get("widths", []):
            name = f"{rec['base']}-{w}.jpg"
            pointed_at.add(name)
            if w == 500:  # the build's row-thumbnail copy (vendor_photos.py --small)
                pointed_at.add(f"{rec['base']}-250.jpg")
                pointed_at.add(f"{rec['base']}-800.jpg")  # its sharp card copy, same step
                pointed_at.add(f"{rec['base']}-1200.jpg")  # the app's phone-wide copy, same step
            if name not in on_disk:
                failures.append(
                    f"photo-manifest names {name}, which is not in the build: "
                    "every reader gets a 404 where a tree should be"
                )
    # A photograph somebody GAVE us is stored here directly and its tree points
    # at it by url, so it never appears in the manifest, which only maps an
    # external original to a local copy. Until 2026-09-01 four such files were
    # exempted by hardcoded filename, which broke the deploy the first time a
    # fifth arrived: the Orto botanico di Firenze sent a photograph of their
    # Himalayan cedar and qa called it dead weight. Read the tree data instead,
    # so the next gift needs no edit here.
    # EVERY photograph on the tree, not only the lead (2026-09-12). This check
    # found its own version of the bug the same afternoon trees gained photos[]:
    # the second Munakata camphor picture rendered on the page and read here as
    # dead weight, because a file is orphaned only relative to what you looked at.
    for path in sorted((ROOT / "data" / "cities").glob("*.json")):
        for t in json.loads(path.read_text(encoding="utf-8")).get("trees", []):
            for shot in [t.get("photo") or {}] + list(t.get("photos") or []):
                u = ((shot or {}).get("url") or "")
                if "/photos/" in u:
                    pointed_at.add(u.rsplit("/", 1)[-1])
    orphans = on_disk - pointed_at
    for o in sorted(orphans)[:10]:
        failures.append(f"site/public/photos/{o} is in the build but nothing points at it")

    feed = DIST / "api" / "trees.json"
    if feed.exists():
        data = json.loads(feed.read_text(encoding="utf-8"))
        trees = data if isinstance(data, list) else data.get("trees", [])
        for t in trees:
            for p in [t.get("photo") or {}] + list(t.get("photos") or []):
                hit = False
                for field in ("thumb", "hero"):
                    v = (p or {}).get(field)
                    if isinstance(v, str) and v.startswith("/"):
                        failures.append(
                            f"api/trees.json {t.get('id')}: {field} is a relative path "
                            "and the app has no page to resolve it against"
                        )
                        hit = True
                        break
                if hit:
                    break
    return failures


def check_every_feed_field_reaches_the_app():
    """A feature the website sends must be one the phone can read.

    Hidde, 2026-09-12: "remember somewhere to always by default work cross
    platform." The work lives in scripts/crosscheck.py; this is the deploy
    gate's copy of its verdict, because the WEBSITE push is the moment the
    fault is created. The feed is the contract between the two surfaces, and a
    field sent to every phone that no Swift model decodes is a feature that
    stopped at the web with nothing going red: Swift's decoder ignores keys it
    does not know, so the symptom is a phone quietly missing something.

    Deliberately not a second implementation. Removing this check needs Hidde.
    """
    import subprocess
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "crosscheck.py")],
                       capture_output=True, text=True)
    if r.returncode == 0:
        return []
    lines = [l.strip() for l in (r.stdout + r.stderr).splitlines() if l.strip()]
    return lines or ["crosscheck failed without saying why"]


def check_one_catalogue_version():
    """The version in /api/version.json is the one inside /api/trees.json.

    A phone compares the two and downloads the whole catalogue when they differ.
    From 2026-08-28 they were hashes of different things, so every launch and every
    return to the app fetched 15 MB again, on both phones, and it froze Android
    (feedback 2557, 2026-12-15). Both come from lib/catalogue-version.ts."""
    said, held = DIST / "api" / "version.json", DIST / "api" / "trees.json"
    if not (said.exists() and held.exists()):
        return []
    a = json.loads(said.read_text(encoding="utf-8")).get("version")
    b = json.loads(held.read_text(encoding="utf-8")).get("version")
    if a and a == b:
        return []
    return ["/api/version.json says version %s and /api/trees.json holds %s: every phone "
            "downloads the whole catalogue again at every launch and every return "
            "(lib/catalogue-version.ts gives both)" % (a, b)]


def check_an_app_only_tree_stays_off_the_web():
    """A new tree of ours is in the app's feed and nowhere on the website
    until a reader adds to it (Hidde, 2026-11-05, APP FIRST; the rule in
    scripts/findable.py app_only() and site/src/lib/app-first.ts).

    Two implementations of one rule, Python for the scripts and TypeScript
    for the build, is exactly where the two drift apart with nothing going
    red: a tree the scripts call app-only that the build still gives a page
    is a new URL for Google to read, which is the thing the rule exists to
    stop; a tree the build leaves out of trees.json is a tree no phone ever
    sees. So on the built site: no page, no line in either sitemap, and its id
    in /api/trees.json. Removing this check needs Hidde.
    """
    from findable import app_only, APP_FIRST
    if not APP_FIRST or not DIST.exists():
        return []
    from thin_pages import slugify
    feed = DIST / "api" / "trees.json"
    try:
        feed_ids = {t.get("id") for t in json.loads(feed.read_text(encoding="utf-8")).get("trees") or []}
    except (OSError, ValueError):
        return ["app first: %s is missing or unreadable" % feed.relative_to(ROOT)]
    # The website's own data files, which its maps and search read in the
    # browser: an app-only id in any of them is a pin or a result that opens a
    # page that does not exist (found 2026-11-05, the explore map's pins).
    # PINS, NOT PAGES (Hidde, 2026-11-06: "put all pins live of the app only
    # trees"): with APP_ONLY_PINS on in site/src/lib/app-first.ts the map's
    # pins and cards carry app-only trees, but a card must carry no "u" (no
    # page to open) and search and places still never name one.
    pins_on = bool(re.search(r"export const APP_ONLY_PINS = true",
                             (ROOT / "site" / "src" / "lib" / "app-first.ts").read_text(encoding="utf-8")))
    cards = {}
    if pins_on:
        try:
            cards = json.loads((DIST / "api" / "cards.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            cards = {}
    web_files = ("search-index.json",) if pins_on else \
        ("api/pins.json", "search-index.json", "api/cards.json")
    web_text = ""
    for name in web_files:
        try:
            web_text += (DIST / name).read_text(encoding="utf-8")
        except OSError:
            pass
    maps = ""
    for name in ("sitemap.xml", "sitemap-bing.xml"):
        try:
            maps += (DIST / name).read_text(encoding="utf-8")
        except OSError:
            pass
    out, n = [], 0
    for path in sorted((ROOT / "data" / "cities").glob("*.json")):
        slug = path.stem
        try:
            city = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for t in city.get("trees") or []:
            loc = t.get("location") or {}
            if not (t.get("story") and loc.get("latitude") is not None and loc.get("longitude") is not None):
                continue
            if not app_only(t):
                continue
            n += 1
            page = "/%s/%s" % (slug, slugify(t.get("name") or ""))
            if (DIST / slug / slugify(t.get("name") or "") / "index.html").exists():
                out.append("app first: %s (%s) is app-only but the build made %s" % (t.get("id"), t.get("name"), page))
            if page + "<" in maps or page + "\n" in maps:
                out.append("app first: %s is app-only but a sitemap names %s" % (t.get("id"), page))
            if t.get("id") not in feed_ids:
                out.append("app first: %s (%s) is app-only but missing from /api/trees.json" % (t.get("id"), t.get("name")))
            # The search row of a tree without a page opens it on the map
            # (explore#tree=<id>, the Google cut, 2026-12-24), so it names the
            # id; what it may never carry is the page's address.
            if web_text and '"%s"' % page.lstrip("/") in web_text:
                out.append("app first: %s is app-only but the website's %s name it"
                           % (t.get("id"), "places or search" if pins_on else "pins, cards, places or search"))
            if pins_on and (cards.get(t.get("id")) or {}).get("u"):
                out.append("app first: %s is app-only but its map card links to a page" % t.get("id"))
    if n:
        print("app first: %d tree(s) in the app and not on the website" % n)
    return out


def check_approved_photos_reach_the_feed():
    """Every approved photograph in the data must reach the app feed.

    Written 2026-09-11. usablePhoto() in site/src/lib/images.ts asked every
    photograph for an attribution, and a reader's photograph has none on
    purpose (no names beside them since 2026-09-04). So all six reader
    photographs ever approved were dropped from every page and from the app,
    one of them replacing a working iNaturalist picture, and every gate stayed
    green, because a missing photograph looks exactly like a tree nobody has
    photographed yet. The data said approved; nothing asked whether the build
    agreed.
    """
    feed = DIST / "api" / "trees.json"
    if not feed.exists():
        return []
    data = json.loads(feed.read_text(encoding="utf-8"))
    trees = data if isinstance(data, list) else data.get("trees", [])
    has = {t.get("id"): bool(t.get("photo")) for t in trees}
    # How many photographs of this tree the feed actually carries. `photos` is
    # sent only when there is more than one, so its absence means one.
    count = {t.get("id"): (len(t.get("photos") or []) or (1 if t.get("photo") else 0))
             for t in trees}
    failures = []
    for path in sorted((ROOT / "data" / "cities").glob("*.json")):
        for t in json.loads(path.read_text(encoding="utf-8")).get("trees", []):
            p = t.get("photo") or {}
            if (p.get("status") == "approved" and p.get("url") and p.get("license")
                    and t.get("id") in has and not has[t.get("id")]):
                failures.append(
                    f"{t['id']}: photo is approved in {path.name} but the app feed "
                    "carries none, so no page and no phone shows it (usablePhoto refused it)")
            # The same fault one layer down, and the reason this check exists at
            # all: an approved photograph that reaches nothing looks exactly like
            # a tree nobody has photographed, so it fails silently. Extras gained
            # their own way to disappear on 2026-09-12 (a zod schema that strips
            # what it does not name, a feed that forgets to send the set), and
            # they deserve the same alarm the lead has.
            want = 1 if (p.get("status") == "approved" and p.get("url")) else 0
            want += sum(1 for x in (t.get("photos") or [])
                        if (x or {}).get("status") == "approved" and (x or {}).get("url")
                        and (x or {}).get("license"))
            if t.get("id") in count and want > 1 and count[t["id"]] < want:
                failures.append(
                    f"{t['id']}: {want} approved photographs in {path.name} but the app "
                    f"feed carries {count[t['id']]}, so the phone shows fewer than the "
                    "website does")
    return failures


def check_our_own_site_is_read_by_name():
    """Our site refuses (403) a request with Python's default User-Agent, so a
    bare urlopen of our own domain always fails, and the Google page brake
    skipped itself on it unseen (2026-12-17). Read it through live_site.py."""
    bare = re.compile(r"""urlopen\(\s*f?(?:["']https://ancienttrees\.app|["']\{BASE(?:_URL)?\}|BASE(?:_URL)?\s*\+)""")
    return ["scripts/%s: urlopen of our own site without a name gets a 403; use live_site.read()" % f.name
            for f in sorted((ROOT / "scripts").glob("*.py")) if bare.search(f.read_text(encoding="utf-8"))]


def check_index_grows_with_the_trees():
    """The Google demotion of 2026-09-28, as a gate (Hidde, 2026-10-02: "hoe
    zorgen we dat we nooit meer deze google fout maken").

    What Google punished was SHAPE, not any one page: 12,923 pages for 3,522
    trees, most of them templates (English text on seven language URLs, a
    question page per place, places of one tree), and ~200 trees in the five
    days before the spam update. Every rule that would have stopped it existed
    as a sentence and none could refuse a deploy. Two questions now can:

    1. Pages per tree. What we ask Google to index (sitemap.xml, which noindex
       pages leave by themselves) against the trees we publish. 1.23 on the day
       this was written. Above PAGES_PER_TREE a new page TYPE or a template set
       has crept back into the index, and that is a decision for Hidde, not a
       build.
    2. Pages per deploy. New indexable urls against the sitemap that is live
       right now. The publishing pace is ten trees a day; a deploy adding more
       than NEW_URLS_PER_DEPLOY urls is a burst, which is the other half of
       what scaled content looks like from outside.

    Raising either number needs Hidde, like every ratchet check.
    """
    PAGES_PER_TREE = 1.5
    NEW_URLS_PER_DEPLOY = 80
    sm = DIST / "sitemap.xml"
    if not sm.exists():
        return []
    built = set(re.findall(r"<loc>([^<]+)</loc>", sm.read_text(encoding="utf-8")))
    trees = 0
    for f in (ROOT / "data" / "cities").glob("*.json"):
        try:
            trees += len(json.loads(f.read_text(encoding="utf-8")).get("trees") or [])
        except (OSError, ValueError):
            pass
    out = []
    if trees and len(built) / trees > PAGES_PER_TREE:
        out.append("sitemap.xml: %d indexable pages for %d trees (%.2f per tree, limit %.1f). "
                   "This is the shape Google demoted on 2026-09-28: a page type or template "
                   "set is back in the index. Noindex it (data/noindex.json) or ask Hidde."
                   % (len(built), trees, len(built) / trees, PAGES_PER_TREE))
    try:
        import live_site
        live = live_site.sitemap_urls()
    except Exception as e:  # the live site being down must not stop a fix to it
        live_site.warn("qa: live sitemap unreadable (%s), page-burst check skipped" % e)
        return out
    new = sorted(built - live)
    if live and len(new) > NEW_URLS_PER_DEPLOY:
        out.append("sitemap.xml: %d new indexable urls in one deploy (limit %d), e.g. %s. "
                   "A burst of pages is what scaled content looks like to Google; "
                   "spread it over days or noindex the template pages."
                   % (len(new), NEW_URLS_PER_DEPLOY, ", ".join(new[:5])))
    return out


def check_sitemap_dates():
    sm = DIST / "sitemap.xml"
    if not sm.exists():
        return []
    found = re.findall(r"<lastmod>([^<]+)</lastmod>", sm.read_text(encoding="utf-8"))
    dates = set(found)
    if len(dates) <= 1:
        return ["sitemap.xml: every url carries the same lastmod (%s). The dates come "
                "from each page's last source commit, so one date means git history "
                "was unavailable at build time (check fetch-depth on the checkout)."
                % (next(iter(dates), "none"))]
    # The softer form of the same lie, found 2026-09-04 in Search Console's
    # own numbers: 2,035 of 4,244 URLs claimed 2026-09-03, because one commit
    # re-indented 21 city files and another touched 69 for a field on 139
    # trees, and lastmod was per FILE. Google discounts lastmod once it proves
    # unreliable, on a domain whose crawl is already rationed (655 pages found
    # and never crawled that week). Dates are per PAGE now (scripts/lastmod.py,
    # read by sitemap-integration.ts), so a quarter of the site claiming one
    # day means either that script did not run before the build or a genuine
    # rewrite of a quarter of the site, which is a session's event, not a
    # build's.
    #
    # The share alone cannot answer that, which this check learned the hard way
    # on 2026-09-08: the machine genuinely reworked a quarter of the site in one
    # day (recognition lines across seven cities, three register batches, a
    # dozen new places) and the gate went red on a sitemap that was telling the
    # truth. Worse, it would have STAYED red, because those pages keep that date
    # for good: a share test over the whole sitemap does not decay, so one busy
    # day bricks every future deploy until enough other pages move.
    #
    # So ask the question directly instead. data/lastmod.json is the per-page
    # record of what actually changed, by content hash, and the sitemap must not
    # claim more than it. A sitemap stamping pages the map did not is the
    # original failure this check was written for (lastmod.py not run, or the
    # git fallback restamping a whole file); a sitemap that agrees with the map
    # is reporting real edits however many there are.
    if len(found) >= 500:
        top = max(dates, key=found.count)
        share = found.count(top) / len(found)
        if share > 0.25:
            recorded, covered = _lastmod_counts(top)
            # Pages with a file of their own (species, country, collection) are
            # not in the map and take their date from git, so allow for them.
            # Counted from the sitemap itself since 2026-10-01: the map also
            # covers the 7,855 pages now kept out of the sitemap by noindex,
            # so "sitemap size minus map size" went negative and a real day of
            # species rewrites read as a restamp.
            locs = re.findall(r"<loc>https?://[^/]+(/[^<]*)</loc>", sm.read_text(encoding="utf-8"))
            cities = {p.stem for p in (ROOT / "data" / "cities").glob("*.json")}
            langs = {"de", "es", "fr", "it", "ja", "nl", "pt"}

            def in_map(path):
                seg = [x for x in path.split("/") if x]
                if seg and seg[0] in langs:
                    seg = seg[1:]
                return bool(seg) and seg[0] in cities

            uncovered = sum(1 for (loc, d) in zip(locs, found) if d == top and not in_map(loc))
            if found.count(top) > recorded + uncovered:
                return ["sitemap.xml: %d of %d urls (%.0f%%) carry the same lastmod "
                        "%s, and data/lastmod.json records only %d page(s) changing "
                        "that day. Per-page dates come from that map (scripts/"
                        "lastmod.py --write, run by deploy.yml before the build); a "
                        "bulk rewrite of the source files must not restamp pages "
                        "whose content did not change."
                        % (found.count(top), len(found), share * 100, top,
                           recorded)]
    return []


def _lastmod_counts(date):
    """How many pages data/lastmod.json says changed on `date`, and how many it covers."""
    path = ROOT / "data" / "lastmod.json"
    if not path.exists():
        return 0, 0
    entries = json.loads(path.read_text(encoding="utf-8")).get("entries") or {}
    n = 0
    for v in entries.values():
        d = v[1] if isinstance(v, (list, tuple)) else v.get("date") or v.get("d")
        if d == date:
            n += 1
    return n, len(entries)


def check_every_map_shows_pins_the_same_way():
    """Every map, web and app, draws its trees the Airbnb way and with the SAME
    distance: a full pin where it fits, a dot where it does not, never a
    counted bubble, and a tap always opens the tree.

    Hidde, 2026-10-24, after the city map had been given the counted bubbles
    the other maps had: "je wil ook niet nodeloos bubbels openklikken en je
    wil trouwens ook niet dat je altijd inzoomt bij bubbels klikken", then,
    with Airbnb and Google Maps looked at (CONVENTIONS.md, "How close two
    pins have to be"): "doe de Airbnb-manier overal ... nooit bubbels, een
    tik opent altijd de boom. Web en app." It is the third time the map
    interaction has been asked to be the same everywhere (2026-10-15,
    2026-10-24 twice), so a check holds it rather than prose.

    Three things refuse here. A web map source that clusters again
    (`cluster: true` in lib/*map*.ts). The app growing a cluster pin or a
    grid again (clusterPin, clusterCellPoints in TreeMap.swift). And the two
    surfaces drifting apart on the one number the rule has: PIN_DISTANCE in
    lib/map.ts and pinDistance in TreeMap.swift must be equal, and the city
    map must read the website's from lib/map.ts rather than write its own.
    The same-spot stack (one bubble on one coordinate, 2026-10-15) is the one
    bubble that stays, by Hidde's choice that day.

    Removing this needs Hidde."""
    problems = []
    lib = ROOT / "site" / "src" / "lib"
    for f in sorted(lib.glob("*map*.ts")):
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if re.search(r"cluster\s*:\s*true", line):
                problems.append("%s:%d clusters a source again; every map draws pins and dots (PINS_JS)"
                                % (f.name, i))
    web = (lib / "map.ts").read_text()
    m = re.search(r"export const PIN_DISTANCE = (\d+);", web)
    if not m:
        problems.append("lib/map.ts no longer exports PIN_DISTANCE")
    # ONE TREE PIN (Hidde, 2026-11-20: "we zijn nu de hele tijd verschillende
    # versies aan het onderhouden ik wil gewoon 1 goede"). Every website map
    # draws its trees through tree-pins-js.ts, which places them by
    # PIN_DISTANCE from lib/map.ts with dots for the rest. A map script that
    # draws a pin of its own (a .pin-tree element, a symbol layer of circles)
    # is the second version this replaced.
    engine = lib / "tree-pins-js.ts"
    eng = engine.read_text() if engine.exists() else ""
    if "function atTreePins(" not in eng or "${PIN_DISTANCE}" not in eng or "${FAR_PIN_DISTANCE}" not in eng:
        problems.append("tree-pins-js.ts no longer places the one tree pin by PIN_DISTANCE from lib/map.ts")
    # The pin's own CSS never sets position: a pin is a MapLibre marker, placed
    # absolutely; a position written after MapLibre's sheet stacked every pin
    # under the ones before it (2026-11-20, Kyoto: pins jumped on hover and the
    # chosen pin stood far from its card). Same for style.css's .pin-tree.
    css_fn = re.search(r"function pinCss\(.*?\n\}", eng, re.S)
    if css_fn and re.search(r"position\s*:", re.sub(r"//[^\n]*", "", css_fn.group(0))):
        problems.append("tree-pins-js.ts pinCss() sets a position on .pin-tree: MapLibre places markers absolutely, and this overrides it")
    style = ROOT / "site" / "public" / "assets" / "style.css"
    if style.exists():
        for m in re.finditer(r"(^|\})\s*\.pin-tree\s*\{([^}]*)\}", style.read_text()):
            if re.search(r"position\s*:", m.group(2)):
                problems.append("style.css gives .pin-tree a position: MapLibre places markers absolutely, and this overrides it")
    # And the map around the pins is one too (Hidde, 2026-11-20: "zijn de
    # explore kaart de stadskaart en de kaart op profiel nu een en hetzelfde
    # product?"): every map script that draws trees builds its map through
    # atTreeMap (tree-map-js.ts). The tree page's small inset map and the
    # single-pin map are the exceptions: one tree, no list, no card.
    shell = lib / "tree-map-js.ts"
    if not shell.exists() or "function atTreeMap(" not in shell.read_text():
        problems.append("tree-map-js.ts no longer defines atTreeMap, the one map")
    for f in (lib / "map.ts", lib / "city-map-script.ts", lib / "map-page-script.ts"):
        for part in re.split(r"\n(?=export )", f.read_text()):
            fm = re.match(r"export function (\w+)", part)
            if fm and fm.group(1) != "singlePinScript" and "new maplibregl.Map(" in part:
                problems.append("%s: %s builds a map of its own; use atTreeMap (tree-map-js.ts)" % (f.name, fm.group(1)))
    for f in sorted(lib.glob("*.ts")):
        if f in (engine, shell):
            continue
        src = f.read_text()
        if "maplibregl.Map(" not in src and "mapScript(" not in src:
            continue
        for i, line in enumerate(src.splitlines(), 1):
            if re.search(r"""className\s*=\s*['"]pin-tree""", line) or "function atPinLayers(" in line:
                problems.append("%s:%d draws a tree pin of its own; every map uses atTreePins (tree-pins-js.ts)"
                                % (f.name, i))
        for part in re.split(r"\n(?=export )", src):
            fm = re.match(r"export function (\w+)", part)
            if fm and "atTreePins(" in part and "${treePinsJs()}" not in part:
                problems.append("%s: %s calls atTreePins without carrying treePinsJs()" % (f.name, fm.group(1)))
    swift = ROOT / "ios" / "AncientTrees" / "AncientTrees" / "Screens" / "TreeMap.swift"
    if swift.exists():
        src = swift.read_text()
        for word in ("clusterPin(", "clusterCellPoints", "clusterMaxZoom"):
            if word in src:
                problems.append("TreeMap.swift carries %s again; the app draws pins and dots, never a counted bubble" % word)
        a = re.search(r"static let pinDistance\s*=\s*(\d+(?:\.\d+)?)", src)
        if not a:
            problems.append("TreeMap.swift no longer names pinDistance")
        elif m and float(a.group(1)) != float(m.group(1)):
            problems.append("the app places pins %s apart and the website %s: one rule, one number"
                            % (a.group(1), m.group(1)))
        # And the priority is one arithmetic: a photograph, then readers' saves.
        if "(hasPhoto ? 0 : 100000) - Math.min(Math.max(0, Math.round(saves)), 99999)" not in web \
                or "(hasPhoto ? 0 : 100_000) - min(max(0, saves), 99_999)" not in src:
            problems.append("pinPriority differs between lib/map.ts and TreeMap.swift: photo first, then saves, one arithmetic")
        # And where a same-spot stack becomes its bubble, the one bubble left.
        wz = re.search(r"export const STACK_ZOOM = (\d+);", web)
        az = re.search(r"static let stackZoom\s*=\s*(\d+(?:\.\d+)?)", src)
        if not wz or not az:
            problems.append("STACK_ZOOM (lib/map.ts) and stackZoom (TreeMap.swift) must both exist")
        elif float(wz.group(1)) != float(az.group(1)):
            problems.append("a stack becomes a bubble at zoom %s on the web and %s in the app" % (wz.group(1), az.group(1)))
        # And zoomed out, the Airbnb split (2026-11-03, design B): the same
        # zoom and the same pin spacing on both, and the app reads WHICH trees
        # are mini pins from the feed (`mini`), never a hash of its own.
        for web_name, app_name in (("FAR_ZOOM", "farZoom"), ("FAR_PIN_DISTANCE", "farPinDistance"),
                                   ("MINI_RADIUS", "miniRadius")):
            w = re.search(r"export const %s = (\d+(?:\.\d+)?);" % web_name, web)
            a2 = re.search(r"static let %s\s*=\s*(\d+(?:\.\d+)?)" % app_name, src)
            if not w or not a2:
                problems.append("%s (lib/map.ts) and %s (TreeMap.swift) must both exist" % (web_name, app_name))
            elif float(w.group(1)) != float(a2.group(1)):
                problems.append("%s is %s on the web and %s in the app" % (web_name, w.group(1), a2.group(1)))
        if "unicodeScalars" in src and "mini" in src.split("unicodeScalars")[0][-200:]:
            problems.append("TreeMap.swift decides the mini pins itself; it reads `mini` from the feed")
        # And THE PIN ITSELF is one drawing on both (Hidde, 2026-11-20: "B, de
        # app-pin", "maken we hier gelijk ook 1 component van?"): PIN_SPEC in
        # lib/map.ts against what TreeMap.swift draws.
        problems += pin_spec_problems(web, src)
    # And Android draws the same pin (Hidde, 2026-11-20; data/map-parity.json).
    kt_dir = ROOT / "android" / "app" / "src" / "main" / "java" / "app" / "ancienttrees" / "map"
    if (kt_dir / "TreeMapView.kt").exists():
        problems += android_pin_problems(web, (kt_dir / "TreeMapView.kt").read_text(),
                                         (kt_dir / "PinRules.kt").read_text())
    return problems


def android_pin_problems(web, kt, rules):
    """PIN_SPEC (lib/map.ts) against Android's pinBitmap() and its dots."""
    out = []
    spec = re.search(r"export const PIN_SPEC = \{(.*?)\} as const;", web, re.S)
    if not spec:
        return ["lib/map.ts no longer exports PIN_SPEC"]
    def num(key):
        m = re.search(r"\b%s:\s*([0-9.]+)" % key, spec.group(1))
        return float(m.group(1)) if m else None
    fill = re.search(r'fill:\s*"#([0-9a-fA-F]{6})"', spec.group(1))
    moss = re.search(r"private val MOSS = Color\.rgb\((\d+), (\d+), (\d+)\)", kt)
    if fill and moss and "".join("%02x" % int(v) for v in moss.groups()) != fill.group(1).lower():
        out.append("the pin is #%s on the web and rgb%s on Android" % (fill.group(1), moss.groups()))
    body = kt.split("private fun pinBitmap(", 1)
    body = body[1][:1600] if len(body) > 1 else ""
    size = re.search(r"const val PIN_SIZE = ([0-9.]+)f", rules)
    ring = re.search(r"strokeWidth = ([0-9.]+) \* density", body)
    glyph = re.search(r"val glyph = ([0-9.]+) \* density", body)
    scale = re.search(r"iconSize\(([0-9.]+)f\)", kt)
    dr = re.search(r"const val DOT_RADIUS = ([0-9.]+)f", rules)
    dw = re.search(r"const val DOT_RING = ([0-9.]+)f", rules)
    pairs = [("size", float(size.group(1)) - 4 if size else None), ("ringWidth", float(ring.group(1)) if ring else None),
             ("glyph", float(glyph.group(1)) if glyph else None), ("chosenScale", float(scale.group(1)) if scale else None),
             ("dotRadius", float(dr.group(1)) if dr else None), ("dotRing", float(dw.group(1)) if dw else None)]
    for key, app in pairs:
        w = num(key)
        if app is None or w is None:
            out.append("PIN_SPEC.%s or its Android counterpart is missing" % key)
        elif abs(app - w) > 0.01:
            out.append("PIN_SPEC.%s is %g on the web and %g on Android: one pin" % (key, w, app))
    return out


def pin_spec_problems(web, swift):
    """PIN_SPEC (lib/map.ts) against TreeMap.swift's pin(colour:...) and dots."""
    out = []
    spec = re.search(r"export const PIN_SPEC = \{(.*?)\} as const;", web, re.S)
    if not spec:
        return ["lib/map.ts no longer exports PIN_SPEC, the one pin's numbers"]
    def num(key):
        m = re.search(r"\b%s:\s*([0-9.]+)" % key, spec.group(1))
        return float(m.group(1)) if m else None
    fill = re.search(r'fill:\s*"#([0-9a-fA-F]{6})"', spec.group(1))
    moss = re.search(r"static let moss = UIColor\(red: ([0-9.]+), green: ([0-9.]+), blue: ([0-9.]+)", swift)
    if not fill or not moss:
        out.append("PIN_SPEC.fill or TreeMap.swift's moss is missing")
    else:
        app = "".join("%02x" % round(float(v) * 255) for v in moss.groups())
        if app.lower() != fill.group(1).lower():
            out.append("the pin is #%s on the web and #%s in the app" % (fill.group(1), app))
    body = swift.split("private static func pin(colour:", 1)
    if len(body) < 2:
        return out + ["TreeMap.swift no longer draws its pin in pin(colour:...)"]
    body = body[1][:1200]
    d = re.search(r"let d: CGFloat = ([0-9.]+)", body)
    lw = re.search(r"ring\.lineWidth = ([0-9.]+)", body)
    gl = re.search(r"let s: CGFloat = ([0-9.]+)", body)
    pairs = [("size", float(d.group(1)) - 4 if d else None), ("ringWidth", float(lw.group(1)) if lw else None),
             ("glyph", float(gl.group(1)) if gl else None)]
    sc = re.search(r"chosen\.iconScale = NSExpression\(forConstantValue: ([0-9.]+)\)", swift)
    pairs.append(("chosenScale", float(sc.group(1)) if sc else None))
    dr = re.search(r"static let dotRadius: CGFloat = ([0-9.]+)", swift)
    dw = re.search(r"static let dotRing: CGFloat = ([0-9.]+)", swift)
    pairs += [("dotRadius", float(dr.group(1)) if dr else None), ("dotRing", float(dw.group(1)) if dw else None)]
    for key, app in pairs:
        w = num(key)
        if app is None or w is None:
            out.append("PIN_SPEC.%s or its TreeMap.swift counterpart is missing" % key)
        elif abs(app - w) > 0.01:
            out.append("PIN_SPEC.%s is %g on the web and %g in the app: one pin" % (key, w, app))
    return out


def check_every_map_shows_one_world():
    """Zoomed all the way out, every map shows ONE world, web and app.

    Hidde, 2026-07-29 ("ik hoef niet 2 werelden te zien") for the explore
    map, and again 2026-11-03 for the city map, which could be zoomed out to
    several worlds: "kun je daar gewoon de max op zetten ... en check gelijk
    even overal waar we een kaartmodus hebben". Second time, so a check.

    Every `new maplibregl.Map(` in site/src carries `${ONE_WORLD}` (lib/map.ts:
    renderWorldCopies off and a zoom floor), and the app's MLNMapView gets
    minimumZoomLevel = worldMinZoom, the same number as WORLD_MIN_ZOOM.

    Removing this needs Hidde."""
    problems = []
    site = ROOT / "site" / "src"
    for f in sorted(site.rglob("*.ts")) + sorted(site.rglob("*.astro")):
        src = f.read_text()
        for m in re.finditer(r"new maplibregl\.Map\(", src):
            block = src[m.end():src.find("})", m.end())]
            if "${ONE_WORLD}" not in block:
                line = src.count("\n", 0, m.start()) + 1
                problems.append("%s:%d builds a map without ${ONE_WORLD}: zoomed out it shows several worlds"
                                % (f.relative_to(ROOT), line))
    web = (site / "lib" / "map.ts").read_text()
    wm = re.search(r"export const WORLD_MIN_ZOOM = (\d+(?:\.\d+)?);", web)
    if not wm or "renderWorldCopies: false" not in web:
        problems.append("lib/map.ts no longer defines WORLD_MIN_ZOOM and ONE_WORLD with renderWorldCopies off")
    swift = ROOT / "ios" / "AncientTrees" / "AncientTrees" / "Screens" / "TreeMap.swift"
    if swift.exists():
        src = swift.read_text()
        am = re.search(r"static let worldMinZoom\s*=\s*(\d+(?:\.\d+)?)", src)
        if not am or "map.minimumZoomLevel = MapLayers.worldMinZoom" not in src:
            problems.append("TreeMap.swift no longer sets minimumZoomLevel = worldMinZoom on its map")
        elif wm and float(am.group(1)) != float(wm.group(1)):
            problems.append("the app zooms out to %s and the website to %s: one world, one number"
                            % (am.group(1), wm.group(1)))
    return problems


def check_a_map_is_only_built_when_it_can_be():
    """A map that cannot be built must never stop the rest of the page.

    Without WebGL (web_errors, 2026-11-04) or without the library itself
    (2026-11-10 and 11-11: a script that never arrived, or Chrome 75 that
    cannot parse it) the first use of maplibregl threw and everything after it
    on the page was dead. atCanMap() asks both; every `new maplibregl.Map(`
    in site/src stands behind it.

    Removing this needs Hidde."""
    problems = []
    site = ROOT / "site" / "src"
    guard = re.search(r"function atCanMap\(\).*?return atCanMap\.v;", (site / "lib" / "map.ts").read_text(), re.S)
    if not guard or "window.maplibregl" not in guard.group(0) or "WebGLRenderingContext" not in guard.group(0):
        problems.append("lib/map.ts: atCanMap() no longer asks for both the library and WebGL")
    for f in sorted(site.rglob("*.ts")) + sorted(site.rglob("*.astro")):
        src = f.read_text()
        for m in re.finditer(r"new maplibregl\.Map\(", src):
            if "atCanMap()" not in src[max(0, m.start() - 1500):m.start()]:
                line = src.count("\n", 0, m.start()) + 1
                problems.append("%s:%d builds a map without asking atCanMap() first: a browser that cannot draw it loses the whole page"
                                % (f.relative_to(ROOT), line))
    return problems


def check_one_tree_card_on_every_map():
    """A tapped tree on any website map shows the one card from
    lib/map-card-js.ts, and no map builds its own.

    Hidde, 2026-10-24, after the Airbnb card went onto the city map and not
    onto /explore: "kun je altijd de city maps en de explore map gelijk houden
    en hoe zorgen we dat die dingen nooit meer uit elkaar lopen". The pins were
    already held by check_every_map_shows_pins_the_same_way(); what a TAP did
    was not, so each map script had its own. Now the interaction is one piece
    and this refuses three ways back: a map script (lib/*map*.ts) that makes
    its own .map-pop or a tree Popup, a tree pin whose tap jumps straight to
    `p.url`, and a map script that draws tree pins without carrying
    mapCardJs() and calling the shared card.

    Removing this needs Hidde."""
    problems = []
    lib = ROOT / "site" / "src" / "lib"
    shared = lib / "map-card-js.ts"
    if not shared.exists() or "function atMapCard(" not in shared.read_text():
        return ["lib/map-card-js.ts no longer defines atMapCard: the one tapped-tree card is gone"]
    for f in sorted(lib.glob("*map*.ts")):
        if f == shared:
            continue
        src = f.read_text()
        lines = src.splitlines()
        for i, line in enumerate(lines, 1):
            if re.search(r"""className\s*=\s*['"]map-pop""", line):
                problems.append("%s:%d builds its own map card; use atMapCard (map-card-js.ts)" % (f.name, i))
            # The register layer's popup stays: those dots have no tree page.
            if "maplibregl.Popup" in line and "'register'" not in "\n".join(lines[max(0, i - 6):i]):
                problems.append("%s:%d opens a MapLibre popup for a tree; use the shared card" % (f.name, i))
            if re.search(r"location\.href\s*=\s*p\.url", line):
                problems.append("%s:%d a tree pin jumps straight to its page; it shows the shared card" % (f.name, i))
        # Every function that draws tree pins carries the shared card.
        # (Split at each export: the bodies are template strings full of
        # their own braces.)
        for part in re.split(r"\n(?=export )", src):
            m = re.match(r"export function (\w+)", part)
            if not m:
                continue
            name, body = m.group(1), part
            # A map of trees whose pins open a card (the tree page's small map
            # opens the city map instead, and is not in *map*.ts).
            trees = re.search(r"atTreePins\(map, \{\s*source: '(trees|mine)'", body)
            if not trees:
                continue
            if "${mapCardJs(" not in body:
                problems.append("%s: %s draws tree pins without mapCardJs()" % (f.name, name))
            if "atTreePinCard(" not in body and "atMapCard(" not in body:
                problems.append("%s: %s never opens the shared card" % (f.name, name))
    return problems


def check_an_age_is_never_cut_inside_a_number():
    """The age a tree page and a card print is the first clause of
    age_estimate, and the comma in "2,000" is not a clause break. Cutting at
    every comma showed "500 to 2" for Kingley Vale's yews ("500 to 2,000
    years") and "about 1" on 26 more tree pages and 8 cards, live until Hidde
    saw it on 2026-11-26; the apps had the same cut fixed on 2026-11-24.

    This reads firstAgeClause()'s pattern from site/src/lib/age-short.ts, runs
    it over every published age_estimate and refuses a clause that stops
    inside a number, and refuses any other file cutting age_estimate at a
    comma by hand.

    Removing this needs Hidde."""
    problems = []
    src = ROOT / "site" / "src"
    one = src / "lib" / "age-short.ts"
    text = one.read_text(encoding="utf-8") if one.exists() else ""
    m = re.search(r"export function firstAgeClause\(.*?\.match\(/(.+?)/\)", text, re.S)
    if not m:
        return ["site/src/lib/age-short.ts no longer defines firstAgeClause() with a .match(/.../) pattern"]
    pat = re.compile(m.group(1))
    for path in sorted((ROOT / "data" / "cities").glob("*.json")):
        try:
            trees = json.loads(path.read_text(encoding="utf-8")).get("trees", [])
        except Exception:
            continue
        for t in trees:
            est = str(t.get("age_estimate") or "")
            hit = pat.match(est)
            raw = hit.group(0) if hit else ""
            if raw[-1:].isdigit() and re.match(r",\d", est[len(raw):]):
                problems.append("%s/%s: the age clause stops inside a number: %r from %r"
                                % (path.stem, t.get("id"), raw.strip(), est))
    for f in sorted(list(src.rglob("*.ts")) + list(src.rglob("*.astro"))):
        if f == one:
            continue
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if "age_estimate" in line and re.search(r"split\(/\[[^\]]*,|indexOf\(\",\"\)", line):
                problems.append("%s:%d cuts age_estimate at a comma by hand; use firstAgeClause()"
                                % (f.relative_to(ROOT), i))
    return problems


def check_every_search_finds_a_place_in_every_language():
    """A place answers to its name in every language, on all three searches.

    Hidde, 2026-12-08: "waarom kan ik suisse niet vinden in de zoekbalk", then
    "Dingen moeten gewoon in meerdere talen beschikbaar zijn. Dus kun je dat
    consistent doortrekken." Cities had their other names since 2026-08-18 and
    species since 2026-10-31; countries had none on any surface, so Suisse,
    Zwitserland and Schweiz found nothing. This refuses a mapped country
    without names in data/country-names.json, a city without the site's
    languages considered (city_names.py SITE_LANGS), and any of the three
    searches (website search-form.ts with search-index.json, the iPhone's and
    Android's MapSearch) that stops reading the country names.

    Removing this needs Hidde."""
    import json as _json
    problems = []
    names = {}
    f = ROOT / "data" / "country-names.json"
    if f.exists():
        names = _json.loads(f.read_text(encoding="utf-8")).get("names", {})
    countries = set()
    for cf in (ROOT / "data" / "cities").glob("*.json"):
        c = _json.loads(cf.read_text(encoding="utf-8")).get("country")
        if c:
            countries.add(c)
    nameless = sorted(countries - set(names))
    if nameless:
        problems.append("%d mapped country/countries have no names in other languages, so a "
                        "search for them in Dutch or French finds nothing: %s. Run "
                        "python3 scripts/country_names.py" % (len(nameless), ", ".join(nameless[:8])))
    # US states the same way (Hidde, 2026-12-08, "Ja, bouw het"): every state
    # we have a place in has names, and all three searches read them.
    states = {}
    if f.exists():
        states = _json.loads(f.read_text(encoding="utf-8")).get("states", {})
    usf = ROOT / "data" / "us-states.json"
    if usf.exists():
        want = set(_json.loads(usf.read_text(encoding="utf-8")).get("places", {}).values())
        stateless = sorted(want - set(states))
        if stateless:
            problems.append("%d US state(s) have no names in other languages: %s. Run "
                            "python3 scripts/country_names.py" % (len(stateless), ", ".join(stateless[:8])))
    readers = {
        "site/src/pages/search-index.json.ts": "stateSearchNames(",
        "site/src/lib/country-names.ts": "export function stateSearchNames",
        "ios/AncientTrees/AncientTrees/Kit/Models.swift": "public var states: [USState]?",
        "android/app/src/main/java/app/ancienttrees/feed/FeedParser.kt": 'optJSONArray("states")',
    }
    for rel, needle in readers.items():
        path = ROOT / rel
        if path.exists() and needle not in path.read_text(encoding="utf-8"):
            problems.append("%s no longer reads the US states' names (%s)" % (rel, needle))
    state_search = {
        "site/src/lib/search-form.ts": "IDX.sn",
        "site/src/pages/api/browse.json.ts": "stateSearchNames(",
        "ios/AncientTrees/AncientTrees/Screens/MapSearch.swift": "hit: .state(",
        "android/app/src/main/java/app/ancienttrees/ui/MapSearch.kt": "SearchHit.State(",
    }
    for rel, needle in state_search.items():
        path = ROOT / rel
        if path.exists() and needle not in path.read_text(encoding="utf-8"):
            problems.append("%s no longer finds a US state by name (%s)" % (rel, needle))
    readers = {
        "site/src/pages/search-index.json.ts": "countrySearchNames(",
        "site/src/pages/api/browse.json.ts": "countryNames",
        "site/src/lib/search-form.ts": "IDX.kn",
        "ios/AncientTrees/AncientTrees/Screens/MapSearch.swift": "aka(country:",
        "android/app/src/main/java/app/ancienttrees/ui/MapSearch.kt": "countryAka(",
    }
    for rel, needle in readers.items():
        path = ROOT / rel
        if path.exists() and needle not in path.read_text(encoding="utf-8"):
            problems.append("%s no longer reads the country names (%s), so its search "
                            "finds a country only by its English name" % (rel, needle))
    cn = (ROOT / "scripts" / "city_names.py").read_text(encoding="utf-8")
    if 'SITE_LANGS = ["nl", "de", "fr", "es", "it", "pt", "ja", "ko"]' not in cn:
        problems.append("scripts/city_names.py no longer keeps the site's seven languages and the app's Korean "
                        "(SITE_LANGS) in every city's search names")
    return problems


def check_one_save_button():
    """The save button is one function, saveButtonHtml() in
    site/src/lib/save-button.ts: SaveHeart.astro renders through it and every
    script that draws a button carries it (saveButtonJs()). Before 2026-11-20
    four scripts wrote the button by hand, each a little different (Hidde:
    "we zijn nu de hele tijd verschillende versies aan het onderhouden ik wil
    gewoon 1 goede"). This refuses a button written anywhere else.

    Removing this needs Hidde."""
    problems = []
    src = ROOT / "site" / "src"
    one = src / "lib" / "save-button.ts"
    if not one.exists() or "export function saveButtonHtml(" not in one.read_text():
        return ["site/src/lib/save-button.ts no longer defines saveButtonHtml(), the one save button"]
    for f in sorted(list(src.rglob("*.ts")) + list(src.rglob("*.astro"))):
        if f == one:
            continue
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"save-btn heart-btn", line):
                problems.append("%s:%d writes the save button by hand; use saveButtonHtml / atSaveButton"
                                % (f.relative_to(ROOT), i))
    return problems


# Class names of ours that the public ad-block lists hide on every website
# (Fanboy's Social and Annoyance, read 2026-12-20).
BLOCKED_CLASSES = ("share-btn",)


def check_no_control_wears_a_name_ad_blockers_hide():
    """Hidde, 2026-12-20, on a tree page in his own Chrome: "waarom staat hier
    geen deel knop?" The button was there; its class, share-btn, is on
    Fanboy's Social list, which Adblock Plus and others use to hide social
    media buttons, so every share button on the site was gone for its users.
    Our own browsers run without a blocker and cannot see it.

    Removing this needs Hidde."""
    problems = []
    names = re.compile(r"(?<![\w-])(%s)(?![\w-])" % "|".join(map(re.escape, BLOCKED_CLASSES)))
    files = [f for f in (ROOT / "site" / "src").rglob("*") if f.suffix in (".astro", ".ts")]
    files += list((ROOT / "site" / "public" / "assets").glob("*.css"))
    for f in sorted(files):
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            hit = names.search(line)
            if hit:
                problems.append("%s:%d uses the class %s, which ad blockers hide; the share button is send-btn"
                                % (f.relative_to(ROOT), i, hit.group(1)))
    return problems


def check_people_you_may_know_never_skips_the_follow_list():
    """People you may know in the Feed asks suggested_more() with an empty
    `skip`. The server leaves out whom you follow itself, and since 2026-12-08
    it answers nothing once `skip` holds 30 (the cap on Find people's pages),
    so the apps sending the follow list as `skip` emptied the row for anybody
    following 30 people (2026-12-14, Hidde: "doet het heel vaak niet").
    The web feed must not wait for six full rows before placing it either.

    Removing this needs Hidde."""
    problems = []
    ios = ROOT / "ios" / "AncientTrees" / "AncientTrees" / "Screens" / "FeedPeople.swift"
    if ios.exists() and re.search(r"morePhotographers\(skip:\s*(Array\()?following", ios.read_text()):
        problems.append("FeedPeople.swift sends the follow list as suggested_more's skip; send []")
    droid = ROOT / "android" / "app" / "src" / "main" / "java" / "app" / "ancienttrees" / "MainActivity.kt"
    if droid.exists() and re.search(r"morePhotographers\(following", droid.read_text()):
        problems.append("MainActivity.kt sends the follow list as suggested_more's skip; send emptyList()")
    web = ROOT / "site" / "src" / "lib" / "feed-page-js.ts"
    if web.exists() and "if (done && view === 'grid' && !stripped" in web.read_text():
        problems.append("feed-page-js.ts places People you may know only once the feed is done again")
    return problems


def check_every_reader_photo_has_an_owner():
    """Every photograph a reader sent carries the name of the person who took
    it, on the website and in the apps, through readerPhotoId() in
    site/src/lib/images.ts, which turns the photo's sighting_id into the id the
    server's reader-names lookup answers. On 2026-11-30 its anchored match
    refused the "-extra-N" ids of a sending's further photographs, so 350
    readers' second and third pictures showed no name (Hidde, on the
    Udrycze-Koniec lime: "waarom is de 1e en 3e foto van een gebruiker en de
    tweede zegt niks?"). This applies that function's own pattern to every
    reader photograph in data/cities and refuses one it would leave nameless.

    Removing this needs Hidde."""
    src = (ROOT / "site/src/lib/images.ts").read_text()
    body = src.split("export function readerPhotoId(")[1].split("\n}\n")[0]
    pats = re.findall(r"raw\.match\(/(.+?)/\)", body)
    tips = re.findall(r"tip = raw\.match\(/(.+?)/\)", body)
    if not pats:
        return ["images.ts readerPhotoId(): no sighting-id pattern found to check against"]
    uuid, tip = re.compile(pats[0]), re.compile(tips[0]) if tips else None
    nameless = []
    for f in sorted((ROOT / "data" / "cities").glob("*.json")):
        for t in json.loads(f.read_text()).get("trees", []):
            for p in [t.get("photo") or {}] + list(t.get("photos") or []):
                if not isinstance(p, dict) or p.get("source") != "contributor":
                    continue
                raw = str(p.get("sighting_id") or "").lower().strip()
                if not raw:
                    continue
                if uuid.match(raw) or (tip and tip.match(raw)):
                    continue
                nameless.append("%s/%s %s" % (f.stem, t.get("id"), raw))
    if nameless:
        return ["%d reader photograph(s) would show no name, readerPhotoId() refuses their id, e.g. %s"
                % (len(nameless), "; ".join(nameless[:3]))]
    return []


def check_every_photo_has_its_own_heart():
    """A heart belongs to one photograph. Until 2026-12-18 it used the id that
    names the SENDER, which every picture of one sending shares, so a tap on
    one filled the heart on all of them, web and apps (285 trees; Hidde: "op
    web zag het eruit alsof ik in een keer alles had geliket"). Reads the code
    that places the heart, and checks in the built feed that no two pictures
    of one tree carry the same heart (the pages use the same function).

    Removing this needs Hidde."""
    problems = []
    for path, want in (
        ("site/src/components/PhotoFigure.astro", "photoLikeIds(set)"),
        ("site/src/lib/reader-names-js.ts", "getAttribute('data-heart')"),
        ("site/src/lib/app-feed.ts", "photoLikeIds(shots)"),
        ("ios/AncientTrees/AncientTrees/Kit/PhotoViewer.swift", "PhotoHeart(photoId: shown?.heartId"),
        ("android/app/src/main/java/app/ancienttrees/ui/PhotoViewer.kt", "shown.heartId?.let { PhotoHeart("),
    ):
        if want not in (ROOT / path).read_text():
            problems.append("%s: the heart is no longer the photograph's own (%s)" % (path, want))
    feed = DIST / "api" / "trees.json"
    if feed.exists():
        doc = json.loads(feed.read_text(encoding="utf-8"))
        hearts = 0
        for t in (doc.get("trees", []) if isinstance(doc, dict) else doc):
            shots = t.get("photos") or ([t["photo"]] if t.get("photo") else [])
            ids = [s.get("like") for s in shots if s.get("like")]
            hearts += len(ids)
            if len(ids) != len(set(ids)):
                problems.append("%s: two photographs share one heart in the app feed" % t.get("id"))
            if any(s.get("by") and not s.get("like") for s in shots):
                problems.append("%s: a reader's photograph has no heart id in the app feed" % t.get("id"))
        if not hearts:
            problems.append("api/trees.json: no photograph carries a heart id (`like`)")
    return problems


def visitors_tile_faults(feed_trees, data_trees):
    """Where the app feed gives a sending's id to another photograph than the
    Feed would show for it. `data_trees` is {id: tree} from data/cities."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import feed_publish
    name = lambda u: (u or "").split("?")[0].rsplit("/", 1)[-1]
    out = []
    for t in feed_trees:
        shots = t.get("photos") or ([t["photo"]] if t.get("photo") else [])
        tree = data_trees.get(t.get("id")) or {}
        shown = {name(s.get("url")) for s in shots}
        pics = [p for p in [tree.get("photo") or {}] + list(tree.get("photos") or []) if name(p.get("url")) in shown]
        got = {s["sighting"]: name(s.get("url")) for s in shots if s.get("sighting")}
        seen = set()
        for p in pics:
            sid = (p.get("sighting_id") or "")
            if p.get("source") != "contributor" or not feed_publish.UUID.match(sid) or sid in seen:
                continue
            seen.add(sid)
            best = feed_publish.best_frame(p, pics)
            want = name(best.get("url")) if best else None
            if got.get(sid.lower()) != want:
                out.append("%s: New from visitors in the apps shows %s for a sending, the Feed shows %s"
                           % (t.get("id"), got.get(sid.lower()), want))
    return out


def check_a_visitors_tile_shows_the_tree():
    """The apps' New from visitors shows the photograph the Feed would, never a
    sign (Hidde, 2026-12-28; site/src/lib/send-frame.ts), and the queries
    behind it skip what the Feed hides. Removing this needs Hidde."""
    problems = []
    for f, n in (("supabase/new-from-visitors.sql", 1), ("supabase/visitor-photos.sql", 2),
                 ("supabase/visitors-skip-signs.sql", 2)):
        if (ROOT / f).read_text().count("f.key = lower(s.id::text) and f.hidden") != n:
            problems.append("%s: no longer leaves out what the Feed hides" % f)
    feed = DIST / "api" / "trees.json"
    if feed.exists():
        doc = json.loads(feed.read_text(encoding="utf-8"))
        data = {t.get("id"): t for path in (ROOT / "data" / "cities").glob("*.json")
                for t in json.loads(path.read_text(encoding="utf-8")).get("trees", [])}
        problems += visitors_tile_faults(doc.get("trees", []) if isinstance(doc, dict) else doc, data)
    return problems


def check_the_story_folds_alike():
    """A tree's story folds at the same length on the website, iPhone and
    Android: the numbers in data/story-fold.json (Hidde, 2026-12-22)."""
    spec = json.loads((ROOT / "data" / "story-fold.json").read_text())
    w, n = spec["words"], spec["lines"]
    ios = "ios/AncientTrees/AncientTrees/Screens/"
    andr = "android/app/src/main/java/app/ancienttrees/ui/"
    return ["%s: no `%s`, so the story folds differently from data/story-fold.json" % (f, need)
            for f, need in (
                ("site/src/components/TreeDetail.astro", "STORY_FOLD_WORDS = %d;" % w),
                ("site/public/assets/style.css", ".td-story { max-height: calc(%d * 17px" % n),
                (ios + "ExpandableText.swift", "static let words = %d\n" % w),
                (ios + "ExpandableText.swift", "static let lines = %d\n" % n),
                (ios + "TreeDetail.swift", "StoryFold.limit(for:"),
                (andr + "ExpandableText.kt", "const val WORDS = %d\n" % w),
                (andr + "ExpandableText.kt", "const val LINES = %d\n" % n),
                (andr + "TreeDetail.kt", "StoryFold.limit("),
                (andr + "OwnTree.kt", "StoryFold.limit("),
                # The ticket's words fold to two lines, as the access line does (Hidde, 2026-12-31).
                ("site/src/components/TreeDetail.astro", '<b>{U.ticketNeeded}</b><span class="td-clamp td-clamp-2"'),
                (ios + "TreeDetail.swift", "ExpandableText(text: translation.shown(tree.access), lines: 2"),
                (andr + "TreeDetail.kt", "ExpandableText(translated(tree.access), lines = 2"),
            ) if need not in (ROOT / f).read_text()]


def check_the_seasons_stand_above_the_story():
    """The Seasons row, then your own photographs, then the story, on the
    website, iPhone and Android (Hidde, 2026-12-22: "doe de seizoenen boven
    bij beide en hou gelijk"). The iPhone had this order and the others the
    reverse until that day."""
    problems = []
    for f, marks in (
        ("site/src/components/TreeDetail.astro",
         ('class="td-section td-seasons"', '<section class="td-yours"', '<div class="td-story-wrap"')),
        ("ios/AncientTrees/AncientTrees/Screens/TreeDetail.swift",
         ("AnyView(seasonsRow)", "AnyView(yourPhotos)", "AnyView(story)")),
        ("android/app/src/main/java/app/ancienttrees/ui/TreeDetail.kt",
         ("                SeasonsRow(tree, ", "                YourPhotos(tree, ", "StoryFold.limit(")),
    ):
        text = (ROOT / f).read_text()
        at = [text.find(m) for m in marks]
        if -1 in at or at != sorted(at):
            problems.append("%s: the order is not seasons, your photographs, story" % f)
    return problems


def check_the_save_on_a_photo_is_one_look():
    """The save button on a photograph looks the same on the iPhone, Android
    and the website: the numbers in data/save-on-photo.json (a white disc,
    the glyph, the inset from the corner, ink empty and moss once saved).
    Until 2026-11-30 the apps drew a dark see-through 35-point disc that
    vanished on dark photographs while the website drew a white 36 one, and
    some tiles sat 2 from the corner, others 6 or 10 (Hidde: "doe je het
    gelijk overal consistent en sla je ergens op dat we dit soort knoppen
    platform breed consistent houden?"). This reads each surface's own code
    for the spec's numbers and refuses a push where one drifts.

    Removing this needs Hidde."""
    spec_file = ROOT / "data" / "save-on-photo.json"
    if not spec_file.exists():
        return ["data/save-on-photo.json is missing: the one look of the save button on a photograph"]
    spec = json.loads(spec_file.read_text())
    disc, glyph, inset = spec["disc"], spec["glyph"], spec["inset"]
    ink, saved = spec["ink"].lstrip("#").upper(), spec["saved"].lstrip("#").upper()
    problems = []
    ios = (ROOT / "ios/AncientTrees/AncientTrees/Screens/SaveHeart.swift").read_text()
    on_photo = ios.split("case .onPhoto:")[-1].split("case .plain:")[0]
    # The disc is one function, also drawn on the profile's explaining picture (2026-12-23).
    if "Self.disc(saved:" not in on_photo:
        problems.append("SaveHeart.swift .onPhoto: does not draw the shared disc")
    on_photo += ios.split("static func disc(saved:")[-1].split("\n    }\n")[0]
    if "frame(width: %d, height: %d)" % (disc, disc) not in on_photo:
        problems.append("SaveHeart.swift .onPhoto: the disc is not %d points" % disc)
    if ".background(.white, in: .circle)" not in on_photo:
        problems.append("SaveHeart.swift .onPhoto: the disc is not white")
    # The callers' 6 plus the 2 inside the 44-point target make the inset.
    if ".padding([.top, .trailing], %d)" % (inset - 6) not in on_photo:
        problems.append("SaveHeart.swift .onPhoto: the disc is not %d from the corner" % inset)
    for hexv in (ink, saved):
        if "0x%s / 255" % hexv[:2] not in on_photo or "0x%s / 255" % hexv[4:] not in on_photo:
            problems.append("SaveHeart.swift .onPhoto: colour #%s is not drawn" % hexv)
    for f in (ROOT / "ios/AncientTrees/AncientTrees/Screens").glob("*.swift"):
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if "look: .onPhoto)" in line and ".padding(6)" not in line:
                problems.append("%s:%d puts the save button on a photograph without the callers' 6"
                                % (f.relative_to(ROOT), i))
    andr = ROOT / "android/app/src/main/java/app/ancienttrees/ui"
    rows = (andr / "TreeRows.kt").read_text()
    mark = rows.split("fun SaveMark(")[1].split("\n}\n")[0]
    if "SaveDisc(on)" not in mark:
        problems.append("TreeRows.kt SaveMark(onPhoto): does not draw the shared disc")
    mark += rows.split("fun SaveDisc(")[-1].split("\n}\n")[0]
    for need, what in (("Modifier.size(%d.dp)" % disc, "a %d dp disc" % disc),
                       ("background(Color.White, CircleShape)", "a white disc"),
                       ("Modifier.size(%d.dp)" % glyph, "a %d dp glyph" % glyph),
                       ("padding(top = %d.dp, end = %d.dp)" % (inset - 6, inset - 6), "%d from the corner" % inset),
                       ("0xFF%s" % ink, "ink #%s" % ink), ("0xFF%s" % saved, "moss #%s once saved" % saved)):
        if need not in mark:
            problems.append("TreeRows.kt SaveMark(onPhoto): not %s" % what)
    for f in andr.glob("*.kt"):
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if "onPhoto = true)" in line and "padding(6.dp)" not in line:
                problems.append("%s:%d puts the save button on a photograph without the callers' 6"
                                % (f.relative_to(ROOT), i))
    css = (ROOT / "site/public/assets/style.css").read_text()
    for need, what in ((".heart-card { width: %dpx; height: %dpx;" % (disc, disc), "a %d px disc" % disc),
                       (".heart-btn.heart-card .heart { width: %dpx; height: %dpx;" % (glyph, glyph), "a %d px glyph" % glyph),
                       (".tree-card-photo .heart-card { top: %dpx; right: %dpx; }" % (inset, inset), "%d from the corner" % inset)):
        if need not in css:
            problems.append("style.css .heart-card: not %s" % what)
    # Every other rule that sizes or places it too, not only the three above:
    # the feed's one-by-one view drew a 40 disc with an 18 glyph 12 from the
    # corner for a week unseen (found 2026-12-04, Hidde: "Yes, all of them").
    # The map pop-up keeps its own 16 from the corner (the _note); a row's
    # save sits in a line, not on a photograph (top: auto).
    flat = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", flat):
        sel, body = " ".join(m.group(1).split()), m.group(2)
        if "heart-card" not in sel or "::after" in sel or "tree-row-save" in sel:
            continue
        is_glyph = ".heart-card .heart" in sel or sel.endswith("svg")
        for prop, val in re.findall(r"(?<![-\w])(width|height|top|right)\s*:\s*(\d+)px", body):
            if prop in ("top", "right"):
                if ".map-pop" in sel:
                    continue
                want = inset
            else:
                want = glyph if is_glyph else disc
            if int(val) != want:
                problems.append("style.css `%s`: %s %spx, the save on a photograph is %dpx (data/save-on-photo.json)"
                                % (sel[-80:], prop, val, want))
    return problems


def check_the_share_card_is_one_look():
    """The picture "Share your photo" sends looks the same from the iPhone,
    Android and the website: the numbers in data/share-card.json (the words on
    the photograph, only the name bold, the card in the photograph's own shape
    between 3:4 and 4:3; Hidde, 2026-12-18). The website's share-card-js.ts
    reads the file; the apps carry the numbers as constants, compared here.

    Removing this needs Hidde."""
    spec_file = ROOT / "data" / "share-card.json"
    if not spec_file.exists():
        return ["data/share-card.json is missing: the one look of the share card"]
    spec = {k: v for k, v in json.loads(spec_file.read_text()).items() if not k.startswith("_")}
    ios = (ROOT / "ios/AncientTrees/AncientTrees/Kit/ShareCard.swift").read_text()
    andr = (ROOT / "android/app/src/main/java/app/ancienttrees/ui/ShareCard.kt").read_text()
    web = (ROOT / "site/src/lib/share-card-js.ts").read_text()
    problems = []
    if "data/share-card.json" not in web:
        problems.append("share-card-js.ts no longer reads data/share-card.json")
    for key, want in spec.items():
        parts = key.split("_")
        camel = parts[0] + "".join(p.title() for p in parts[1:])
        for label, text, pat in (
                ("ShareCard.swift", ios, r"static let %s(?:: CGFloat)? = ([\d.]+)" % camel),
                ("ShareCard.kt", andr, r"const val %s = ([\d.]+)f?" % key.upper())):
            m = re.search(pat, text)
            if not m:
                problems.append("%s carries no %s (data/share-card.json)" % (label, key))
            elif float(m.group(1)) != float(want):
                problems.append("%s draws %s %s, data/share-card.json says %s" % (label, key, m.group(1), want))
        if "S.%s" % key not in web:
            problems.append("share-card-js.ts does not use %s (data/share-card.json)" % key)
    return problems


def check_the_count_on_the_bell_is_one_look():
    """The count of new Activity rows on the bell looks the same on the
    iPhone, Android and the website: the numbers in data/new-count.json (a
    red 20 badge in a 2 white ring, 12 bold, one digit a true circle, past 9
    it reads "9+", its middle on the disc's edge, the bell asking for 10
    rows). Until 2026-12-14 it was a dot with 6 points of red on the app's 44
    disc and 4 px on the website (Hidde: "raar klein", then "Ja, B op 20").

    Removing this needs Hidde."""
    spec_file = ROOT / "data" / "new-count.json"
    if not spec_file.exists():
        return ["data/new-count.json is missing: the one look of the count on the bell"]
    spec = json.loads(spec_file.read_text())
    size, ring, font, pad, cap, edge, fetch = (spec[k] for k in ("size", "ring", "font", "pad", "cap", "edge", "fetch"))
    red = spec["red"].lstrip("#").upper()
    problems = []
    style = (ROOT / "ios/AncientTrees/AncientTrees/Kit/Style.swift").read_text()
    if "struct NewCount" not in style:
        problems.append("Style.swift: NewCount is missing (data/new-count.json)")
    else:
        badge = style.split("struct NewCount")[1].split("\n}\n")[0]
        for need, what in (("frame(minWidth: %d, minHeight: %d, maxHeight: %d)" % (size, size, size), "%d high, one digit round" % size),
                           ("lineWidth: %d" % ring, "a %d ring" % ring),
                           (".system(size: %d, weight: .bold)" % font, "%d bold" % font),
                           ("count > %d" % cap, "capped at %d" % cap),
                           ('"%d+"' % cap, 'reading "%d+"' % cap),
                           (".padding(.horizontal, count > %d ? %d : 0)" % (cap, pad + ring), "%d beside the text inside the ring" % pad),
                           ("0x%s / 255" % red[:2], "red #%s" % red), ("0x%s / 255" % red[4:], "red #%s" % red)):
            if need not in badge:
                problems.append("Style.swift NewCount: not %s" % what)
    disc = style.split("struct HeaderDisc")[1].split("\n}\n")[0] if "struct HeaderDisc" in style else ""
    if ".offset(x: %d, y: -%d)" % (edge, edge) not in disc:
        problems.append("Style.swift HeaderDisc: the count's middle is not on the disc's edge (offset %d)" % edge)
    act_ios = (ROOT / "ios/AncientTrees/AncientTrees/Screens/Activity.swift").read_text()
    if "n: %d)" % fetch not in act_ios:
        problems.append("Activity.swift: the bell does not ask my_activity for %d rows" % fetch)
    act = (ROOT / "android/app/src/main/java/app/ancienttrees/ui/Activity.kt").read_text()
    if "fun NewCount(" not in act:
        problems.append("Activity.kt: NewCount is missing (data/new-count.json)")
    else:
        badge = act.split("fun NewCount(")[1].split("\n}\n")[0]
        for need, what in (("heightIn(min = %d.dp, max = %d.dp)" % (size, size), "%d high" % size),
                           ("widthIn(min = %d.dp)" % size, "one digit round"),
                           ("border(%d.dp" % ring, "a %d ring" % ring),
                           ("fontSize = %d.sp" % font, "%d" % font), ("FontWeight.Bold", "bold"),
                           ("count > %d" % cap, "capped at %d" % cap), ('"%d+"' % cap, 'reading "%d+"' % cap),
                           ("horizontal = if (count > %d) %d.dp else 0.dp" % (cap, pad + ring), "%d beside the text inside the ring" % pad),
                           ("0xFF%s" % red, "red #%s" % red)):
            if need not in badge:
                problems.append("Activity.kt NewCount: not %s" % what)
        head = act.split("fun HeaderDisc(")[1].split("\n}\n")[0] if "fun HeaderDisc(" in act else ""
        if "offset(x = %d.dp, y = (-%d).dp)" % (edge, edge) not in head:
            problems.append("Activity.kt HeaderDisc: the count's middle is not on the disc's edge (offset %d)" % edge)
    if "ActivityStore.load(token(), %d)" % fetch not in act:
        problems.append("Activity.kt: the bell does not ask my_activity for %d rows" % fetch)
    css = (ROOT / "site/public/assets/style.css").read_text()
    need_css = (".bell-count { position: absolute; top: -%dpx; right: -%dpx; box-sizing: border-box; height: %dpx; min-width: %dpx; padding: 0; border-radius: %dpx; border: %dpx solid"
                % (edge, edge, size, size, size // 2, ring))
    if need_css not in css:
        problems.append("style.css .bell-count: not the badge of data/new-count.json")
    rule = css.split("\n.bell-count {")[-1].split("}")[0] if "\n.bell-count {" in css else ""
    if "font: 700 %dpx/" % font not in rule:
        problems.append("style.css .bell-count: not %d bold" % font)
    if ".bell-count.wide { padding: 0 %dpx; }" % pad not in css:
        problems.append("style.css .bell-count.wide: not %d beside the text" % pad)
    if "#%s" % red.lower() not in rule.lower():
        problems.append("style.css .bell-count: not red #%s" % red)
    base = (ROOT / "site/src/layouts/Base.astro").read_text()
    if "body: '{\"n\":%d}'" % fetch not in base or "> %d ? '%d+'" % (cap, cap) not in base:
        problems.append("Base.astro atPaintBell: not %d rows asked, or not capped at %d+" % (fetch, cap))
    if "bell-dot" in base or "bell-dot" in css:
        problems.append("the old bell dot is still drawn on the website (Base.astro or style.css)")
    return problems


def check_the_web_reads_columns_that_exist():
    """Every column the website asks of `sightings` or `submissions` is one our
    SQL files create. A PostgREST read naming a column the table lacks is
    refused whole: from 2026-12-03 to 12-04 My trees asked sightings for
    created_at, which it never had, and showed nobody any tree they had added
    (found through Bruce's report, ESC-2026-12-04). Reads the selects in
    site/src and the columns in supabase/*.sql.

    Removing this needs Hidde."""
    import re as _re
    tables = {"sightings": set(), "submissions": set()}
    for f in sorted((ROOT / "supabase").glob("*.sql")):
        sql = f.read_text(encoding="utf-8", errors="replace")
        sql = _re.sub(r"--[^\n]*", "", sql)
        for name in tables:
            m = _re.search(r"create table if not exists public\.%s\s*\((.*?)\n\);" % name, sql, _re.S)
            if m:
                for line in m.group(1).split("\n"):
                    w = line.strip().split()
                    if w and _re.match(r"^[a-z_]+$", w[0]) and w[0] not in ("primary", "unique", "constraint", "check"):
                        tables[name].add(w[0])
            for col in _re.findall(r"alter table (?:public\.)?%s\s+add column if not exists ([a-z_]+)" % name, sql):
                tables[name].add(col)
    # Columns Supabase or an earlier paste made that no file in supabase/ names.
    tables["submissions"] |= {"id", "kind", "city", "tree", "location_hint", "why", "page", "email",
                              "user_id", "created_at", "outcome", "reply_text", "replied_at",
                              "thanked_at", "name", "girth_cm"}
    tables["sightings"] |= {"girth_cm", "taken_basis", "added"}
    problems = []
    src = ROOT / "site" / "src"
    for f in sorted(list(src.rglob("*.ts")) + list(src.rglob("*.astro"))):
        text = f.read_text(encoding="utf-8", errors="replace")
        for name, cols in tables.items():
            for m in _re.finditer(r"/rest/v1/%s\?select=([a-z_,*]+)" % name, text):
                for col in m.group(1).split(","):
                    if col and col != "*" and col not in cols:
                        problems.append("%s asks %s for %s, which no file in supabase/ creates: "
                                        "the database refuses the whole read" % (f.relative_to(ROOT), name, col))
            for m in _re.finditer(r"/rest/v1/%s\?[^'\"`]*?order=([a-z_]+)\." % name, text):
                if m.group(1) not in cols:
                    problems.append("%s orders %s by %s, which no file in supabase/ creates"
                                    % (f.relative_to(ROOT), name, m.group(1)))
    return problems


def check_one_tree_card():
    """The tree card is one function, treeCardHtml() in site/src/lib/tree-card.ts:
    TreeCard.astro renders through it and every script that draws a tree's
    card carries it (treeCardJs()). Before 2026-11-20 the card catalogue and
    the explore list wrote it by hand and had drifted (no credit links,
    English words, a third "seen" badge). This refuses a tree card or a
    highlight written anywhere else. The two exceptions are the trees a person
    added themselves on their own profile (my-trees-js.ts, profile.astro's
    ownTile): a card of their own design with no save, because such a tree is
    not in the catalogue.

    Removing this needs Hidde."""
    problems = []
    src = ROOT / "site" / "src"
    one = src / "lib" / "tree-card.ts"
    if not one.exists() or "export function treeCardHtml(" not in one.read_text():
        return ["site/src/lib/tree-card.ts no longer defines treeCardHtml(), the one tree card"]
    allowed = {one, src / "lib" / "my-trees-js.ts", src / "pages" / "profile.astro"}
    for f in sorted(list(src.rglob("*.ts")) + list(src.rglob("*.astro"))):
        if f in allowed:
            continue
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"""<article class=["'\\]*(tree-card|tree-hl)""", line):
                problems.append("%s:%d writes a tree card by hand; use treeCardHtml / atTreeCard"
                                % (f.relative_to(ROOT), i))
    return problems


def check_a_sql_file_names_real_columns():
    """A file in supabase/ that Hidde pastes names only columns its tables
    have (scripts/sqlcolumns.py). 2026-11-27: profile-newest-first.sql sorted
    sightings by created_at, which it never had, and his paste failed.

    Removing this needs Hidde."""
    import subprocess
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "sqlcolumns.py")],
                       capture_output=True, text=True)
    return [line for line in r.stdout.splitlines() if line.strip()] if r.returncode else []


def check_every_route_has_a_test_or_says_so():
    """data/qa-routes.json: what a person does, and the test that walks it on
    the website, the iPhone and Android (Hidde, 2026-12-08: "het lijkt me goed
    dat we app en web dezelfde quality assurance gaan geven"). Every row names
    all three; a cell is a test whose file exists, or "open: <what is
    missing>", so a gap is written down rather than forgotten.

    Removing this needs Hidde."""
    path = ROOT / "data" / "qa-routes.json"
    if not path.exists():
        return ["data/qa-routes.json is gone: the routes every platform's tests walk"]
    try:
        rows = json.loads(path.read_text(encoding="utf-8")).get("rows", [])
    except ValueError as e:
        return ["data/qa-routes.json does not parse: %s" % e]
    problems = []
    for i, r in enumerate(rows):
        label = str(r.get("route", "row %d" % i))[:60]
        if not str(r.get("route", "")).strip():
            problems.append("qa-routes row %d names no route" % i)
        if r.get("web_when") not in ("deploy", "daily"):
            problems.append("qa-routes '%s': web_when must be deploy or daily" % label)
        for k in ("web", "ios", "android"):
            v = str(r.get(k, "")).strip()
            if not v:
                problems.append("qa-routes '%s' says nothing for %s (a test, or open: what is missing)" % (label, k))
            elif v.startswith("open:"):
                if len(v) < 12:
                    problems.append("qa-routes '%s' is open on %s without saying what is missing" % (label, k))
            elif not (ROOT / v.split()[0]).exists():
                problems.append("qa-routes '%s' names %s for %s, which does not exist" % (label, v.split()[0], k))
    return problems


def check_every_switch_reaches_the_phones():
    """A switch an app reads is one /api/version.json sends. large_photos stood
    in data/app-switches.json and in both apps from 2026-12-23 to 12-28, and
    switches() in site/src/lib/switches.ts left it out, so it worked for nobody
    and said nothing.

    Removing this needs Hidde."""
    sent = set(re.findall(r"^    ([a-z_]+):", (ROOT / "site/src/lib/switches.ts").read_text(encoding="utf-8")
                          .split("export function switches()")[-1], re.M))
    problems = []
    for f, pat in (("ios/AncientTrees/AncientTrees/Kit/AppSwitches.swift", r's\["([a-z_]+)"\]'),
                   ("android/app/src/main/java/app/ancienttrees/ui/PlaceBox.kt", r'\bs\.opt[A-Za-z]+\("([a-z_]+)"')):
        path = ROOT / f
        read = set(re.findall(pat, path.read_text(encoding="utf-8"))) if path.exists() else set()
        if not read:
            problems.append("%s: no switches found, so this check looks at the wrong place" % f)
        for k in sorted(read - sent):
            problems.append("%s reads the switch %s, which switches() in site/src/lib/switches.ts never sends" % (f, k))
    return problems


def check_map_parity_ledger():
    """data/map-parity.json, the ledger of how the maps differ between the
    website, the iPhone and Android (scripts/mapparity.py makes a one-sided
    map push write to it). Every row names what each platform does and a
    status; an open row names what is owed, a one-sided row says why.
    Hidde, 2026-11-20: "als we dingen in een kaart aanpakken moeten we altijd
    over platformen heen denken. niet alles moet hetzelfde maar als het kan wel".

    Removing this needs Hidde."""
    path = ROOT / "data" / "map-parity.json"
    if not path.exists():
        return ["data/map-parity.json is gone: the maps' cross-platform ledger"]
    try:
        rows = json.loads(path.read_text(encoding="utf-8")).get("rows", [])
    except ValueError as e:
        return ["data/map-parity.json does not parse: %s" % e]
    problems = []
    for i, r in enumerate(rows):
        label = r.get("what", "row %d" % i)[:60]
        for k in ("what", "since", "web", "ios", "android", "status"):
            if not str(r.get(k, "")).strip():
                problems.append("map-parity row '%s' has no %s" % (label, k))
        st = r.get("status")
        if st not in ("open", "one-sided", "done"):
            problems.append("map-parity row '%s' has status %r (open, one-sided or done)" % (label, st))
        if st == "open" and not str(r.get("owed", "")).strip():
            problems.append("map-parity row '%s' is open but says nothing about what is owed" % label)
        if st == "one-sided" and not str(r.get("why", "")).strip():
            problems.append("map-parity row '%s' is one-sided without a why" % label)
    return problems


def check_a_readers_photo_never_moves_a_city_cover():
    """A city's cover stays on the picture it wore when a reader's photograph
    arrives (Hidde, 2026-11-28: "doe dat niet blijf bij de uitgekozen
    thumbnail"). A reader's photo becomes the tree's lead, so the cover is
    chosen from the photographs that are not a reader's (coverView in
    site/src/lib/images.ts), and the feed names which of the tree's
    photographs it is (browse.json face_photo), read by both apps. This
    refuses a change that drops one of those pieces.

    Removing this needs Hidde."""
    problems = []
    need = [
        ("site/src/lib/images.ts", "views = (cityData.trees ?? []).map((t) => coverView(t))"),
        ("site/src/lib/images.ts", 'source !== "contributor"'),
        ("site/src/pages/api/browse.json.ts", "face_photo"),
        ("ios/AncientTrees/AncientTrees/Kit/Catalogue.swift", "cover($0, at: facets.facePhoto(city: slug))"),
        ("android/app/src/main/java/app/ancienttrees/feed/Models.kt", "cover(it, cityFacets[slug]?.facePhoto)"),
        ("android/app/src/main/java/app/ancienttrees/feed/FeedParser.kt", '"face_photo"'),
    ]
    for rel, text in need:
        f = ROOT / rel
        if not f.exists() or text not in f.read_text(encoding="utf-8"):
            problems.append("%s no longer carries %r: a reader's photograph would move a city's cover" % (rel, text))
    return problems


def check_the_apps_print_places_in_the_readers_language():
    """Both apps print a place under the name its reader uses (Hidde,
    2026-12-28, "Ja, bouwen", after the Dutch app's map said Kopenhagen and its
    photograph Copenhagen): data/place-names.json, sent on the city facets of
    browse.json, printed through PlaceShown. This refuses a fault in the file,
    a feed without the names, and a screen that prints the English `city`.

    Removing this needs Hidde."""
    import place_names
    rows = json.loads((ROOT / "data" / "place-names.json").read_text(encoding="utf-8"))
    problems = ["data/place-names.json: " + f for f in place_names.faults(rows, place_names.places())]
    for slug, lang, want in (("copenhagen", "nl", "Kopenhagen"), ("florence", "de", "Florenz"), ("paris", "ja", "パリ")):
        if rows.get(slug, {}).get(lang) != want:
            problems.append("data/place-names.json: %s should read %s in %s" % (slug, want, lang))
    browse = DIST / "api" / "browse.json"
    if browse.exists():
        named = [c for c in json.loads(browse.read_text(encoding="utf-8")).get("cities", []) if c.get("names")]
        if len(named) < 300:
            problems.append("/api/browse.json: only %d places carry their names, so the apps print English ones" % len(named))
    printed = re.compile(
        r"""(?:\bText|TagPill|FeedPill|CollectedTile|IndexRow|PlaceLink|placeButton)\((?:text: |kind: [^,]+, city: )?(?:\w+\.)*(?:city|placeName|place_name)\s*[,)]"""
        r"""|(?:shownName|shownCommonName)\)?\}?(?:,| ·| in) (?:\\\(|\$\{)(?:\w+\.)+city[)}]"""
        r"""|\bText\(p\.(?:treeName|tree_name)\b"""  # a feed post's English title: postTitle() (2026-12-29)
        r"""|\bname = n\.name,"""  # the nearest tree under an empty map (2026-12-29)
        r"""|RecentRow\(e, (?:e\.ref|it\.name),""")  # a recent search in English (2026-12-29)
    for base, ext in (("ios/AncientTrees/AncientTrees", "*.swift"), ("android/app/src/main/java", "*.kt")):
        for f in sorted((ROOT / base).rglob(ext)):
            for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if printed.search(line) and not line.lstrip().startswith("//"):
                    problems.append("%s:%d prints an English name; use shownCity, PlaceShown.name() or postTitle()" % (f.relative_to(ROOT), i))
    # French says "vous", as the iPhone does; Android mixed 35 "tu" texts in (2026-12-29).
    tu = re.compile(r"\b(?:ton|ta|tes|tu|toi)\b", re.I)
    for f in sorted((ROOT / "android/app/src/main/res/values-fr").glob("*.xml")):
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if tu.search(re.sub(r"<[^>]*>|<!--.*?-->", " ", line)):
                problems.append("%s:%d says tu; French says vous" % (f.relative_to(ROOT), i))
    return problems


def check_one_place_card():
    """The place card (a city, a species, a collection, a country, a park:
    photograph, name, one line) is one function, placeCardHtml() in
    site/src/lib/browse-card.ts, for the server (browseCard) and the browser
    (placeCardJs). Before 2026-11-20 four places wrote it by hand and had
    drifted (a bare number on the translated cities page, "trees" in English
    on every city map). This refuses one written anywhere else.

    Removing this needs Hidde."""
    problems = []
    src = ROOT / "site" / "src"
    one = src / "lib" / "browse-card.ts"
    if not one.exists() or "export function placeCardHtml(" not in one.read_text():
        return ["site/src/lib/browse-card.ts no longer defines placeCardHtml(), the one place card"]
    for f in sorted(list(src.rglob("*.ts")) + list(src.rglob("*.astro"))):
        if f == one:
            continue
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"""<a class=["'\\]*exc-card""", line):
                problems.append("%s:%d writes a place card by hand; use browseCard / atPlaceCard"
                                % (f.relative_to(ROOT), i))
    return problems


def check_one_place_head():
    """The head of a place page (crumbs, the line above the title, "Ancient
    Trees in <em>Place</em>", the share circle) and the intro under it are one
    component, PlaceHead.astro and PlaceIntro.astro, on the city page in every
    language, the country page and /explore (Hidde, 2026-11-22: "gebruik dit
    design als basis en voer het helemaal door ... maak er idd gewoon 1
    component van", after /explore had drifted in title, intro and fonts).
    This refuses the head or the intro written anywhere else. map.ts may fill
    the title's pieces into PlaceHead's markup (_headFor), nothing more.

    Removing this needs Hidde."""
    problems = []
    src = ROOT / "site" / "src"
    head = src / "components" / "PlaceHead.astro"
    intro = src / "components" / "PlaceIntro.astro"
    if not head.exists() or not intro.exists():
        return ["site/src/components/PlaceHead.astro or PlaceIntro.astro is gone, the one place head"]
    # Since 2026-11-29 the title is one function, placeTitleHtml() in
    # place-head.ts, which PlaceHead.astro renders with and every map script
    # retitles with (atPlaceTitle): the map's head had drifted to plain text
    # because two browser scripts set h1.textContent (Hidde: "ik heb meerdere
    # keren gezegd dat ik dit qua design niet mooi vind"). So h1-lead lives in
    # place-head.ts alone, and no script sets a title's text or markup except
    # through atPlaceTitle or by putting back what it saved.
    filler = src / "lib" / "place-head.ts"
    sets_title = re.compile(r"\bh1\.(textContent|innerHTML)\s*=(?!=)")
    restores = re.compile(r"=\s*(atPlaceTitle\(|_headSaved\.|W\.title)")
    for f in sorted(list(src.rglob("*.ts")) + list(src.rglob("*.astro"))):
        if f in (head, intro):
            continue
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if "h1-lead" in line and f != filler:
                problems.append("%s:%d writes a place title by hand; use placeTitleHtml (place-head.ts)"
                                % (f.relative_to(ROOT), i))
            if sets_title.search(line) and not restores.search(line):
                problems.append("%s:%d sets a title's text by hand; use atPlaceTitle (place-head.ts)"
                                % (f.relative_to(ROOT), i))
            if re.search(r"""class=["'][^"']*\bcity-intro\b""", line):
                problems.append("%s:%d writes a place intro by hand; use PlaceIntro.astro"
                                % (f.relative_to(ROOT), i))
    return problems


def check_one_map_script():
    """Every web map is a view of one map (Hidde, 2026-11-29: "dit is de hele
    reden dat ik naar 1 kaartscript wil", "zelfs voor de kleine kaart op de
    detail pagina en de kaart op je profiel het zijn andere views op hetzelfde
    script"). Five page scripts had grown on the shared core, each with its own
    head, frame, list and search, and every fix had to be made two or three
    times (the wheel zoom, the translated search, the map's head).

    So: a MapLibre map is made in one place, atTreeMap (tree-map-js.ts), apart
    from the old single-pin map of the question pages (map.ts singlePinScript,
    switched off); atTreeMap is called only by the views of map-page-script.ts
    (place, world, mine) and the tree view's body (tree-page-js.ts); and a map
    page script is wrapped (mapScript) only by mapPageScript, so every page's
    map goes through it as a view: mapPageScript({kind: "tree"}) on a tree
    page, {kind: "mine"} on the profile and account. A new map is a view
    there, never a script of its own.

    Removing this needs Hidde."""
    problems = []
    lib = ROOT / "site" / "src" / "lib"
    src_root = ROOT / "site" / "src"
    makers = {lib / "tree-map-js.ts"}
    callers = {lib / "tree-map-js.ts", lib / "map-page-script.ts", lib / "tree-page-js.ts"}
    for f in sorted(list(src_root.rglob("*.ts")) + list(src_root.rglob("*.astro"))):
        text = f.read_text(encoding="utf-8")
        nc = re.sub(r"(?m)^\s*(//|\*|/\*).*$", "", text)
        if f not in (lib / "map-page-script.ts", lib / "map.ts") and re.search(r"\bmapScript\(", nc):
            problems.append("%s wraps a map script of its own; make it a view of mapPageScript (map-page-script.ts)"
                            % f.relative_to(ROOT))
        if "new maplibregl.Map(" in text and f not in makers:
            for part in re.split(r"\n(?=export )", text):
                fm = re.match(r"export function (\w+)", part)
                if "new maplibregl.Map(" in part and not (f == lib / "map.ts" and fm and fm.group(1) == "singlePinScript"):
                    problems.append("%s builds a MapLibre map of its own; use atTreeMap (tree-map-js.ts)"
                                    % f.relative_to(ROOT))
                    break
        code = re.sub(r"(?m)^\s*(//|\*|/\*).*$", "", text)
        if re.search(r"\batTreeMap\(", code) and f not in callers:
            problems.append("%s makes a map outside the one map page script; add a view to map-page-script.ts"
                            % f.relative_to(ROOT))
    return problems


def check_the_noindex_split_holds():
    """Pages Google alone is asked not to list carry the googlebot tag and only
    that; everything else on the noindex list carries the generic robots tag;
    the two sitemaps hold the right halves; and robots.txt never names Bing's.

    Written 2026-10-08, the day Hidde said "Ok do the split". The generic
    robots meta is read by every engine, so the 2026-10-01 noindex had taken
    11,500 pages out of Bing, DuckDuckGo and Yahoo as well, and Bing had never
    demoted us: its referrals went from 30 to 40 a window to zero the day the
    tag went on. The honest tree pages without a photograph now carry
    <meta name="googlebot" content="noindex"> and are offered to Bing in
    sitemap-bing.xml. What would break it silently, and what this refuses:
    a tree page that gets the generic tag again (Bing loses it with nobody
    noticing), a duplicate fallback page that gets only the googlebot tag
    (Bing fills with duplicates), a Google-only page back in sitemap.xml
    (Google told to index a page it is told not to), and sitemap-bing.xml
    reaching robots.txt (Google reads it, and the split is gone). Removing
    this check needs Hidde.
    """
    nf = ROOT / "data" / "noindex.json"
    if not nf.exists() or not DIST.exists():
        return []
    doc = json.loads(nf.read_text(encoding="utf-8"))
    paths = doc.get("paths") or {}
    paths = set(paths if isinstance(paths, list) else paths.keys())
    google_only = set(doc.get("google_only") or [])
    out = []
    stray = sorted(google_only - paths)
    if stray:
        out.append("noindex.json: %d google_only paths are not on the noindex list, e.g. %s"
                   % (len(stray), ", ".join(stray[:3])))
    langs = {"de", "es", "fr", "it", "ja", "nl", "pt"}
    qslugs = {"oldest-tree", "aeltester-baum", "arbol-mas-antiguo", "arbre-le-plus-vieux",
              "albero-piu-antico", "saiko-rei-no-ki", "oudste-boom", "arvore-mais-antiga"}

    def is_tree_page(p):
        seg = [x for x in p.split("/") if x]
        if seg and seg[0] in langs:
            seg = seg[1:]
        return len(seg) == 2 and seg[1] not in qslugs

    # Widened 2026-10-22 (Hidde: "alleen uit Google, Bing houdt ze"): the strict
    # cut's listing and place pages may leave Google alone too. A question page
    # never may, it duplicates its city page in any index.
    strict_cut = set(doc.get("strict_cut") or [])

    def is_question_page(p):
        seg = [x for x in p.split("/") if x]
        return len(seg) >= 2 and seg[-1] in qslugs

    not_trees = sorted(p for p in google_only
                       if not is_tree_page(p) and (p not in strict_cut or is_question_page(p)))
    if not_trees:
        out.append("noindex.json: %d google_only paths are neither tree pages nor the strict cut's "
                   "listing and place pages, e.g. %s" % (len(not_trees), ", ".join(not_trees[:3])))

    def built(p):
        # The page is <path>.html; <path>/index.html beside it is the
        # trailing-slash redirect stub the build writes, so it comes second.
        f = DIST / (p.lstrip("/") + ".html")
        if not f.exists():
            f = DIST / p.lstrip("/") / "index.html"
        return f.read_text(encoding="utf-8", errors="replace") if f.exists() else None

    gbot = re.compile(r'<meta name="googlebot" content="noindex')
    robots = re.compile(r'<meta name="robots" content="noindex')
    wrong_g, wrong_a, checked = [], [], 0
    for p in sorted(google_only):
        text = built(p)
        if text is None:
            continue
        checked += 1
        if not gbot.search(text) or robots.search(text):
            wrong_g.append(p)
    # Every other listed page: a sample is enough to catch the template
    # regressing, and the whole list is 8,000 files.
    others = sorted(paths - google_only)
    for p in others[::25]:
        text = built(p)
        if text is None:
            continue
        checked += 1
        if not robots.search(text) or gbot.search(text):
            wrong_a.append(p)
    if wrong_g:
        out.append("%d Google-only pages do not carry exactly the googlebot noindex tag, e.g. %s"
                   % (len(wrong_g), ", ".join(wrong_g[:3])))
    if wrong_a:
        out.append("%d noindexed pages do not carry the generic robots noindex tag, e.g. %s"
                   % (len(wrong_a), ", ".join(wrong_a[:3])))
    base = "https://ancienttrees.app"
    sm = DIST / "sitemap.xml"
    if sm.exists():
        locs = set(re.findall(r"<loc>([^<]+)</loc>", sm.read_text(encoding="utf-8")))
        leaked = sorted(p for p in google_only if base + p in locs)
        if leaked:
            out.append("sitemap.xml lists %d Google-only pages, e.g. %s" % (len(leaked), ", ".join(leaked[:3])))
    bing = DIST / "sitemap-bing.xml"
    if google_only and not bing.exists():
        out.append("sitemap-bing.xml is missing while %d pages are Google-only" % len(google_only))
    elif bing.exists():
        locs = set(re.findall(r"<loc>([^<]+)</loc>", bing.read_text(encoding="utf-8")))
        extra = sorted(u for u in locs if u[len(base):] not in google_only)
        # A listing file that builds no page (too few trees) is on the strict
        # cut by its data file and rightly absent from the sitemap.
        missing = sorted(p for p in google_only if base + p not in locs and built(p) is not None)
        if extra:
            out.append("sitemap-bing.xml holds %d urls that are not Google-only pages, e.g. %s"
                       % (len(extra), ", ".join(extra[:3])))
        if missing:
            out.append("sitemap-bing.xml misses %d Google-only pages, e.g. %s"
                       % (len(missing), ", ".join(missing[:3])))
    rb = DIST / "robots.txt"
    if rb.exists() and "sitemap-bing" in rb.read_text(encoding="utf-8", errors="replace").lower():
        out.append("robots.txt names sitemap-bing.xml: Google reads robots.txt, so the split is gone")
    if not out:
        print("qa: noindex split holds (%d Google-only pages, %d built pages checked)" % (len(google_only), checked))
    return out


def check_robots_is_the_file_we_wrote():
    """The built robots.txt is the one in site/public/, byte for byte.

    Written 2026-09-03, the day a real robots.txt reached the live site as a
    three-line stub. sitemap-integration.ts wrote its own copy in the
    astro:build:done hook, which runs AFTER Astro has copied public/ into
    dist, so the file was overwritten every build and nothing said so: the
    crawler policy and the /api/ exclusion were simply not there. Silent
    overwrite is the failure mode this check exists for, and it is cheap
    because the two files either match or they do not.
    """
    built = DIST / "robots.txt"
    source = ROOT / "site" / "public" / "robots.txt"
    if not source.exists():
        return ["site/public/robots.txt is missing. It is the crawler policy and "
                "the only place the sitemap is advertised."]
    if not built.exists():
        return ["dist/robots.txt is missing: public/robots.txt did not reach the build."]
    if built.read_text(encoding="utf-8") != source.read_text(encoding="utf-8"):
        return ["robots.txt in the build is not the one in site/public/. Something "
                "overwrites it after the public/ copy (an astro:build:done hook "
                "is how this happened before). One file, one owner."]
    return []



def check_a_user_id_is_not_read_from_the_stored_session():
    """The stored session holds tokens only (signin-js writes access_token,
    refresh_token and expires_at), so code that reads `s.user.id` or
    `s.user_id` off it gets undefined unless it falls back to the token.

    Hidde, 2026-10-12: "als ik een foto toevoeg om te collecten komt er een
    pop up that did not go through". Every photograph sent from the website
    went to storage as "undefined/<id>.jpg", the bucket policy refused a folder
    that was not the person's own, and the reader saw a failure. No smoke test
    uploads anything, so nothing went red. A script that reads either field
    must also decode the JWT's sub claim (look for `.sub`). Removing this
    check needs Hidde."""
    bad = []
    for path in sorted((ROOT / "site" / "src").rglob("*")):
        if path.suffix not in (".ts", ".astro") or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        if ("s.user.id" in text or "s.user_id" in text) and ".sub" not in text:
            bad.append(str(path.relative_to(ROOT)))
    if bad:
        return ["reads a user id the stored session never holds, with no fallback "
                "to the token's sub claim: " + ", ".join(bad)]
    return []

def check_every_gate_asks_the_server():
    """Every control that opens sign-in decides WITH THE SERVER, through
    atCollection.gate, never from the session the browser holds.

    Hidde, 2026-10-07, the fourth and fifth time in a week on one gate or
    another: "if I press favourites or mytrees as a filter it should force
    people to login ... check whether there are more paths". The 2026-10-05
    rule put every gated tap through one door, and five scripts had stayed on
    their own door: the map's account chips, the worth-it vote and report, the
    pin report and the photo button each asked `session()` (a stored token
    believed on its own say-so), so a session the server had already refused
    passed the gate and the act was lost in silence, with no sign-in shown.
    From outside that is indistinguishable from the feature working signed
    out, which is exactly what he reported.

    So: a script under site/src/lib that opens sign-in must call `.gate(`.
    signin-js and collection-js are the door itself. Removing this check needs
    Hidde."""
    root = ROOT / "site" / "src" / "lib"
    own = {"signin-js.ts", "collection-js.ts"}
    bad = []
    for path in sorted(root.glob("*.ts")):
        if path.name in own:
            continue
        text = path.read_text(encoding="utf-8")
        if "atOpenSignIn(" in text and ".gate(" not in text:
            bad.append(path.name)
    if bad:
        return ["a gate that decides from the browser's stored session rather than "
                "with the server (no atCollection.gate call): " + ", ".join(bad)]
    return []


def check_people_s_addresses_stay_out_of_the_repo():
    """The repository is PUBLIC, and it carried 600+ email addresses of people
    we wrote to, their replies and the waitlist (found 2026-10-06). They live
    in Supabase now (scripts/private_store.py). This refuses a push that puts
    one of those files back under git, or a new draft in drafts/ carrying an
    address that is not our own. Removing it needs Hidde."""
    import fnmatch
    import subprocess
    sys.path.insert(0, str(ROOT / "scripts"))
    import private_store
    if not private_store.migrated():
        return []
    try:
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True,
                                 text=True, timeout=30).stdout.split("\n")
    except Exception:
        return []
    out = []
    for f in tracked:
        if any(fnmatch.fnmatch(f, pat) for pat in private_store.MOVED):
            out.append(f"{f}: holds people's addresses and is tracked again; it belongs in Supabase "
                       "(scripts/private_store.py push, then git rm --cached)")
    ours = re.compile(r"@(ancienttrees\.app|users\.noreply\.github\.com|example\.(com|org))$", re.I)
    addr = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
    for f in tracked:
        if not f.startswith("drafts/") or not f.endswith((".md", ".json", ".txt")):
            continue
        try:
            text = (ROOT / f).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        found = sorted({m.group(0) for m in addr.finditer(text) if not ours.search(m.group(0))})
        if found:
            out.append(f"{f}: carries {len(found)} address(es) in a public repository; keep mail drafts "
                       "in drafts/batches/ (in Supabase) or add the file to MOVED in scripts/private_store.py")
    return out


# Matched from the @ on: a pattern that starts with the local part backtracks
# through every word in a 9 MB feed and took minutes (2026-10-19).
PERSONAL_MAIL = re.compile(
    r"(?<=[A-Za-z0-9._%+-])@(?:gmail\.com|googlemail\.com|gmx\.[a-z.]+|hotmail\.[a-z.]+|outlook\.[a-z.]+|"
    r"live\.[a-z.]+|icloud\.com|me\.com|mac\.com|yahoo\.[a-z.]+|casema\.nl|ziggo\.nl|kpnmail\.nl|"
    r"xs4all\.nl|planet\.nl|hetnet\.nl|home\.nl|sapo\.pt|web\.de|t-online\.de|protonmail\.[a-z]+|"
    r"proton\.me|aol\.com|koos\.agency|privaterelay\.appleid\.com|libero\.it|orange\.fr|free\.fr|"
    r"wanadoo\.fr|telenet\.be|skynet\.be|btinternet\.com|bluewin\.ch)", re.I)


def check_no_reader_traces_in_the_repo():
    """The repository is public; a person's mail address and the moment a
    reader stood somewhere do not belong in it (privacy audit, 2026-10-19,
    Hidde: "wat als follow the money ons onderzoekt"). Refuses, in any tracked
    text file, an address at a personal mail provider (lists of people are
    kept by addr_hash() instead, as in mailcheck.py), and, under data/, a
    taken_at longer than a date: the time stays in Supabase, the sighting id
    is enough to look it up; and a reader's raw account id where people.ref()
    belongs (contributor_user_id, a lead's user_id, a photo path). Removing it
    needs Hidde."""
    import subprocess
    try:
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True,
                                 text=True, timeout=30).stdout.split("\n")
    except Exception:
        return []
    out = []
    stamp = re.compile(r'"taken_at":\s*"\d{4}-\d{2}-\d{2}[T ]')
    for f in tracked:
        if not f.endswith((".md", ".json", ".py", ".ts", ".astro", ".html", ".txt", ".yml", ".swift", ".csv")):
            continue
        if f.startswith(("site/public/photos", "out/")):
            continue
        try:
            text = (ROOT / f).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        n = len(PERSONAL_MAIL.findall(text)) if "@" in text else 0
        if n:
            out.append(f"{f}: {n} personal mail address(es) in a public repository; "
                       "keep people in Supabase (private_store.py) or by addr_hash()")
        if f.startswith("data/") and stamp.search(text):
            out.append(f"{f}: a reader's photo time (taken_at with a clock time) in a public file; "
                       "keep the day at most, the sighting id finds the rest")
        # A reader's account as a code (scripts/people.py, 2026-10-19), never
        # the id: the fields that name a reader, and a photo path's first part.
        if f.startswith("data/") and f.endswith(".json"):
            raw = re.findall(r'"(?:contributor_user_id|user_id)":\s*"([0-9a-f]{8}-[0-9a-f-]{27})"', text)
            raw += re.findall(r'"photo":\s*"([0-9a-f]{8}-[0-9a-f-]{27})/', text)
            if f == "data/ambassadors.json":
                # The website links a public profile by its id; only those may stand.
                doc = json.loads(text)
                shown = {a["user_id"] for a in doc.get("ambassadors", []) if a.get("profile_public")}
                raw = [u for u in re.findall(r'"\w*user_id":\s*"([0-9a-f]{8}-[0-9a-f-]{27})"', text) if u not in shown]
            if raw:
                out.append(f"{f}: {len(raw)} reader account id(s) where a code belongs; "
                           "write people.ref(uid) (scripts/people.py)")
    return out


def check_served_photos_carry_no_location():
    """No photograph we serve carries a GPS position in its EXIF. Found on
    2026-10-19: one of 1,222, the owner's own photo with the spot it was taken.
    Camera and date EXIF on a Commons photograph is the photographer's own
    public record and stays. Removing this check needs Hidde."""
    import struct
    out = []
    for path in sorted((ROOT / "site" / "public" / "photos").rglob("*.jp*g")):
        try:
            data = path.read_bytes()
        except OSError:
            continue
        i = 2
        while i < len(data) - 10 and data[i] == 0xFF:
            marker = data[i + 1]
            size = struct.unpack(">H", data[i + 2:i + 4])[0]
            if marker == 0xE1 and data[i + 4:i + 10] == b"Exif\x00\x00":
                t = data[i + 10:i + 2 + size]
                end = "<" if t[:2] == b"II" else ">"
                try:
                    off = struct.unpack(end + "I", t[4:8])[0]
                    n = struct.unpack(end + "H", t[off:off + 2])[0]
                    tags = {struct.unpack(end + "H", t[off + 2 + 12 * k:off + 4 + 12 * k])[0]
                            for k in range(n)}
                except struct.error:
                    tags = set()
                if 0x8825 in tags:
                    out.append(f"{path.relative_to(ROOT)}: carries a GPS position in its EXIF; "
                               "strip the APP1 segment before it is served (out/tmp/strip_exif.py)")
                break
            if marker == 0xDA:
                break
            i += 2 + size
    return out


def check_no_personal_address():
    """The fourteenth ratchet check, from 2026-09-03.

    Hidde: "ik wil nooit meer burgmans.hidde ergens zien." It is the same rule
    as PRINCIPLES.md #10 and as check_no_owner_name() one line up, applied to
    the address rather than the name, and it is a check now because the thing
    it guards only became possible today: info@ancienttrees.app started
    receiving, so there is finally a brand address to use.

    What it caught the day it was written: four scripts sent his private Gmail
    as their User-Agent contact to Wikidata, Overpass, the EU register hosts
    and the Lithuanian register, which puts it in a stranger's server log every
    time a sweep runs. Nothing rendered has ever carried it.

    Scoped to files that TRANSMIT the address rather than record it. The prose
    files keep their history: LOG.md, CURATION.md and REVIEW.md are the record
    of what happened, data/outreach-sent.json is the ledger of what was sent
    under it, and rewriting either would be forgetting rather than fixing.
    """
    out = []
    roots = [ROOT / "scripts", ROOT / ".github", ROOT / "site" / "src",
             ROOT / "ios", ROOT / "supabase"]
    exts = {".py", ".yml", ".yaml", ".ts", ".js", ".astro", ".swift", ".sql",
            ".html", ".json", ".sh"}
    hits = []
    for root in roots:
        if not root.exists():
            continue
        for f in sorted(root.rglob("*")):
            if not f.is_file() or f.suffix not in exts:
                continue
            if "node_modules" in f.parts or f.name == "qa.py":
                continue
            try:
                body = f.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            if "burgmans.hidde@" in body:
                hits.append(str(f.relative_to(ROOT)))
    if hits:
        out.append("%d file(s) carry the owner's personal email address, which "
                   "never leaves this machine: contact runs through "
                   "info@ancienttrees.app (PRINCIPLES.md #10). %s"
                   % (len(hits), ", ".join(hits[:5])))
    return out


def check_android_sets_inter_and_material_symbols():
    """Android's text sets in Inter and its icons come from Material Symbols
    Rounded, never Roboto or Material Icons again (Hidde, 2026-11-10: "waarom
    zijn alle lettertypes en iconen anders maak het zo veel hetzelfde"). The
    rule lives in scripts/android_parity.py check_type_and_icons(). Removing
    this needs Hidde."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import android_parity
    return android_parity.check_type_and_icons()


def check_android_speaks_words_not_test_names():
    """TalkBack reads a contentDescription aloud, so it is never a test name.

    Walk 1 on Android build 8 (2026-11-29) heard "activity-bell", "photo-like",
    "tree-card" and "visitor-tile": sixteen controls carried their test name as
    their spoken label. A test name goes in testTag (UI Automator still finds it
    as a resource-id through testTagsAsResourceId); the label is the iPhone's
    accessibilityLabel, in words. Refuses a kebab-case contentDescription in the
    app's source. Removing this needs Hidde."""
    pat = re.compile(r'contentDescription\s*=\s*"([a-z]+(?:-[a-z0-9]+)+)"')
    bad = []
    for p in sorted((ROOT / "android" / "app" / "src" / "main" / "java").rglob("*.kt")):
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for m in pat.finditer(line):
                bad.append("%s:%d: contentDescription \"%s\" is a test name; put it in testTag and speak words" % (
                    p.relative_to(ROOT), i, m.group(1)))
    return bad


def check_icons_are_drawn():
    """The ratchet check from 2026-09-12: no emoji standing in for an icon.

    Hidde, looking at the two surfaces side by side: "op de site is de duim een
    gele emoji, in de app een lijntekening, wil je die ook gelijk hebben."
    The vote control had carried a typed thumb since it was built, so the same
    control wore a yellow cartoon on the web and an outline glyph on the phone,
    and the web half changed colour with whatever operating system was drawing
    it. An emoji is somebody else's artwork: it ignores the palette, it cannot
    take a pressed state, and it renders differently on every machine.

    His standing instruction with it was "neem app altijd als leidend wbt
    design", so an icon on this site is drawn, in an svg we own, the way the
    heart and the share glyph already are.

    Source rather than built pages, because that is where the mistake is made
    and the line number is the fix. A tree story with an emoji in it is a
    different problem and would be caught by the corpus checks, not here.
    """
    src = ROOT / "site" / "src"
    if not src.exists():
        return []
    # Ranges kept narrow on purpose: pictographs and dingbats, never the
    # typographic marks this site uses every day (the middot between facts, the
    # arrows on "read on" links, the chevrons in the breadcrumbs).
    emoji = re.compile(
        "[\U0001F000-\U0001FAFF\U00002600-\U000026FF\U00002700-\U000027BF\U0000FE0F]")
    out = []
    for f in sorted(src.rglob("*")):
        if f.suffix not in (".astro", ".ts", ".tsx", ".js"):
            continue
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if emoji.search(line):
                out.append(f"{f.relative_to(ROOT)}:{n}: emoji where an icon belongs; "
                           f"draw it as an svg, and match the app's glyph")
    return out


def check_tick_has_its_wiring():
    """The ratchet check from 2026-09-12, and it is written from a live fault.

    Collecting is one of the four verbs, and on the website it was reachable
    from nowhere: visited-sync-js.ts read the account's list, collection-js.ts
    wrote a tick, city-map-script.ts painted the pins and the passport counter,
    the CSS for the badge was in style.css, and no template emitted the button.
    city-map-script's own head comment had said so for weeks.

    So this is the hearts-need-the-dialog check applied to the set of parts the
    tick needs. Three of them, each of which has already been missing from a
    page that shipped:

      the dialog, because a tick needs an account and a signed-out tap must
        open something rather than tick into nothing;
      atPushVisited, which is visited-sync-js.ts: without it the button paints
        from an answer that never arrives and writes nowhere;
      the handler in tree-actions-js.ts, the same delegation the heart uses.

    The same pass found the translated tree page rendering a save heart with
    neither TREE_ACTIONS_JS nor SIGNIN_JS in its slot, in seven languages, so
    the heart's own wiring is checked here too rather than only its dialog.
    """
    out = []
    no_dialog, no_sync, no_handler, heart_no_handler = [], [], [], []
    for page in sorted(DIST.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        rel = str(page.relative_to(DIST))
        if 'class="seen-btn' in html:
            if 'id="signin-dialog"' not in html:
                no_dialog.append(rel)
            if "atPushVisited" not in html:
                no_sync.append(rel)
            if "atPaintSeen" not in html:
                no_handler.append(rel)
        # A heart in the MARKUP, not the words inside a script: Base carries
        # COLLECTION_JS on every page since 2026-11-04 (recent searches), and
        # its card template holds the class as a string.
        markup = re.sub(r"<script\b[^>]*>.*?</script>", "", html, flags=re.S | re.I)
        if "save-btn" in markup and "atPaintSaves" not in html:
            heart_no_handler.append(rel)
    for bad, what in ((no_dialog, "the sign-in dialog"),
                      (no_sync, "visited-sync-js (atPushVisited)"),
                      (no_handler, "tree-actions-js (atPaintSeen)")):
        if bad:
            out.append("%d page(s) render the tick without %s, so it paints or "
                       "writes nothing, e.g. %s"
                       % (len(bad), what, ", ".join(bad[:5])))
    if heart_no_handler:
        out.append("%d page(s) render a save heart with no tree-actions-js behind "
                   "it (the 2026-09-12 translated-tree-page fault), e.g. %s"
                   % (len(heart_no_handler), ", ".join(heart_no_handler[:5])))
    return out


# The seven languages the site publishes in, and the controls a reader can tap.
# Both lists are deliberately short: this check is about whether a FEATURE
# reached a language, not about whether two pages are byte-identical.
LANGS = ["es", "it", "nl", "de", "pt", "fr", "ja"]
# PARTS rather than controls since 2026-09-12: the recognition line and the
# season chip are not things you tap, and a reader loses just as much when they
# are absent. What is deliberately NOT on this list is anything that merely
# renders differently (the nearby trees are photo cards in English and a
# compact list in the other seven, the tree bar uses different class names):
# a different design is a per-surface decision, a missing part is a gap.
PARTS = {
    "worthit-btn": "the worth-it vote",
    "save-btn": "the save heart",
    "send-btn": "the share button",
    "tree-flag": "the report flag",
    "et-suggest": "Suggest an edit",
    "wrong-open": "Something's wrong",
    "wrong-sheet": "the sheet of report reasons",
    "dir-link": "the directions button",
    "td-open": "the Open in the app button",
    "td-inset": "the map in the photograph's corner",
    "which-one": "the recognition line",
    "best-now-inline": "the season chip",
    "addphoto-btn": "the add-a-photo control",
    "tp-country": "the country under the tree's name",
}
# A question page's slug is translated, so its twin cannot be found by path.
QUESTION_SLUGS = {
    "es": "arbol-mas-antiguo", "it": "albero-piu-antico", "nl": "oudste-boom",
    "de": "aeltester-baum", "pt": "arvore-mais-antiga",
    "fr": "arbre-le-plus-vieux", "ja": "saiko-rei-no-ki",
}


def check_search_fields_speak_the_pages_language():
    """No translated page carries the English search field (Hidde, 2026-12-15:
    "translate search fields"). The map's and the homepage's fields fell back
    to English while the bar's beside them was translated."""
    out = []
    for lang in LANGS:
        lang_root = DIST / lang
        pages = [DIST / f"{lang}.html"] + (sorted(lang_root.rglob("*.html")) if lang_root.is_dir() else [])
        bad = [p for p in pages if p.is_file()
               and 'placeholder="Search a city or tree"' in p.read_text(encoding="utf-8", errors="ignore")]
        if bad:
            out.append(f"{len(bad)} {lang} page(s) show the English search field, e.g. {bad[0].relative_to(DIST)}: "
                       "pass the page's language to searchForm() (site/src/lib/search-form.ts)")
    return out


def check_translated_cards_carry_translated_names():
    """No English tree or species name on a translated map or homepage where we
    hold one in that language (Hidde, 2026-12-21: "Ja, vertaal de kaartjes").
    /de/explore read "The Fern-leaved Beech, Large-leaved Lime" while both names
    stood in data/tree-titles.json and data/species-names.json; the parts were
    there, so check_every_language_gets_the_same_controls() saw nothing."""
    import html as _html
    root = Path(__file__).resolve().parent.parent
    titles = json.loads((root / "data" / "tree-titles.json").read_text(encoding="utf-8"))
    names = json.loads((root / "data" / "species-names.json").read_text(encoding="utf-8"))
    out = []
    for lang in LANGS:
        home = DIST / f"{lang}.html"
        if not home.is_file():
            continue
        stale = {r["en"]: i for i, r in titles.items() if r.get(lang) and r[lang] != r["en"]}
        sp = {e["common"] for k in ("genera", "species") for e in names.get(k, [])
              if (e.get("shown") or {}).get(lang) not in (None, e["common"])}
        fix = f"show it through site/src/lib/tree-lang.ts (treeNameIn, speciesIn)"
        try:
            view = json.loads((DIST / "api" / "map-view" / f"{lang}.json").read_text(encoding="utf-8"))
            cards = json.loads((DIST / "api" / "cards" / f"{lang}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            out.append(f"the {lang} map's names cannot be read: {e}")
            continue
        rows = {"map list": [(f["properties"]["id"], f["properties"]["name"]) for f in view["features"]],
                "tree card": [(i, c.get("n")) for i, c in cards.items() if i != "_w"]}
        for where, got in rows.items():
            bad = [n for i, n in got if (titles.get(i) or {}).get("en") == n and stale.get(n)
                   and titles[i].get(lang) not in (None, n)]
            # A translated city page may itself keep the English name; a handful is that.
            if len(bad) > 0.02 * max(1, len(got)):
                out.append(f"{len(bad)} {lang} {where} names are English, e.g. {bad[0]}: {fix}")
        eng = [n for n in view["species"] if n in sp]
        if eng:
            # Which trees, so hold_places.py can hold the place that brought the
            # name in, not the whole site (2026-12-26; it stopped on 2026-12-21).
            on = [f["properties"]["id"] for f in view["features"]
                  if f["properties"].get("sp") is not None and view["species"][f["properties"]["sp"]] in eng]
            out.append(f"{len(eng)} species on the {lang} map are English, e.g. {eng[0]}"
                       f"{' (' + ', '.join(on[:6]) + ')' if on else ''}: {fix}")
        page = home.read_text(encoding="utf-8", errors="ignore")
        shelf = [_html.unescape(x) for x in re.findall(r'<b>([^<]+)</b><span class="shelf-meta">', page)]
        # The directory's tree and species columns under the shelves too.
        shelf += [_html.unescape(x) for x in re.findall(r'data-ev="home-dir-(?:tree|species)"[^>]*>([^<]+)<', page)]
        bad = [x for x in shelf if x in stale or x in sp]
        bad += re.findall(r'<span class="shelf-meta">[^<]*\b(?:trees|years|cities)\b[^<]*', page)
        if bad:
            out.append(f"{len(bad)} English names or words on the {lang} homepage's shelves, e.g. {bad[0][-70:]}: {fix}")
    return out


def check_every_language_gets_the_same_controls():
    """A feature shipped in English must reach all seven languages.

    Hidde, 2026-09-12, on being told the worth-it vote was missing from every
    translated tree page: "wat kan ik tegen je zeggen dat je altijd consistent
    over talen ontwikkeld." The honest answer is nothing, because he has said
    it before. On 2026-09-02 he said "alle paginas en talen moeten consistent
    blijven", and two checks came out of that day: one refuses text a
    translator never looked up, and one refuses a translated city missing
    trees its English page holds. Both watch CONTENT. Neither has an opinion
    about whether a BUTTON made the crossing, which is how the vote could be
    absent from 907 pages while every gate stayed green.

    So this compares the built pages, English against each translated twin,
    and asks one question per control: the English page has it, does this one?
    Built rather than source, because a control can go missing in three
    different places (a component that never renders it, a page type that
    never passes it, a script that never wires it) and only the output knows.

    data/lang-gaps.json carries what was already missing on the day this was
    written, so the check could ship without turning the deploy red over work
    nobody had done yet. Those are OPEN GAPS and not exceptions: each says
    what is missing and why it is still missing, and the entry is deleted when
    the control ships rather than when somebody tires of reading it. Anything
    not on that list fails the push, which is the whole point: a feature added
    to the English page tomorrow cannot quietly skip the other seven.

    EVERY CLASS TOO, since 2026-12-21. The country under a tree's name was
    missing from every translated tree page and this check stayed green,
    because PARTS is a list somebody has to remember to extend (Hidde: "kun je
    in de toekomst altijd dingen gelijk houden tussen talen?"). So any class
    three or more English pages carry, and none of their twins does, fails
    too. A known gap names its classes in lang-gaps.json (`classes`, a
    trailing * for a family). A class on only some twins is content, not a gap.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    allow = set()
    gap_classes = []

    def classes_of(html):
        body = re.sub(r"<(script|style)\b.*?</\1>", "", html, flags=re.S)
        return {c for m in re.findall(r'class="([^"]+)"', body) for c in m.split()}
    lacking, has = {}, set()
    gaps_file = root / "data" / "lang-gaps.json"
    if gaps_file.is_file():
        for e in json.loads(gaps_file.read_text(encoding="utf-8")).get("open", []):
            allow.add((e.get("part"), e.get("page_kind")))
            gap_classes += [(c, e.get("page_kind")) for c in e.get("classes", [])]
    found = {}
    for lang in LANGS:
        lang_root = DIST / lang
        if not lang_root.is_dir():
            continue
        for page in lang_root.rglob("*.html"):
            rel = page.relative_to(lang_root)
            if len(rel.parts) == 2 and rel.stem == QUESTION_SLUGS.get(lang):
                kind, twin = "question", DIST / rel.parts[0] / "oldest-tree.html"
            elif len(rel.parts) == 2:
                kind, twin = "tree", DIST / rel
            else:
                kind, twin = "city", DIST / rel
            if not twin.is_file():
                continue
            en = twin.read_text(encoding="utf-8", errors="ignore")
            tr = page.read_text(encoding="utf-8", errors="ignore")
            # A redirect stub under /[lang]/ (the fallback URLs of 2026-09-17,
            # redirected to English since 2026-10-09) is not a page to compare.
            if "Moved:" in tr and 'http-equiv="refresh"' in tr.lower():
                continue
            for marker in PARTS:
                if marker in en and marker not in tr:
                    key = (marker, kind)
                    if key in allow:
                        continue
                    found.setdefault(key, []).append(f"{lang}/{rel}")
            tr_classes = classes_of(tr)
            for c in classes_of(en):
                if c in tr_classes:
                    has.add((c, kind))
                else:
                    lacking.setdefault((c, kind), []).append(f"{lang}/{rel}")
    for (c, kind), pages in sorted(lacking.items()):
        if len(pages) < 3 or (c, kind) in has or (c, kind) in allow or (c, kind) in found:
            continue
        if any(k == kind and (c == g or (g.endswith("*") and c.startswith(g[:-1]))) for g, k in gap_classes):
            continue
        out.append('class "%s" is on the English %s page and on none of its %d translated twins, '
                   "e.g. %s. Ship it in all seven languages or record it in data/lang-gaps.json "
                   "(classes) with why." % (c, kind, len(pages), ", ".join(sorted(pages)[:3])))
    for (marker, kind), pages in sorted(found.items()):
        out.append("%s is on the English %s page and missing from %d translated "
                   "one(s), e.g. %s. Ship it in all seven languages or record "
                   "it in data/lang-gaps.json with what is missing and why."
                   % (PARTS[marker], kind, len(pages), ", ".join(sorted(pages)[:3])))
    return out


def check_the_session_is_known_before_anything_asks():
    """The nineteenth ratchet check, from 2026-09-18.

    Hidde, on the whole sign-in flow: it is clunky which pages you land on. One
    cause was underneath most of it and invisible to every gate we had. A magic
    link and a Google return come back as an ORDINARY PAGE LOAD with the tokens
    in the URL fragment, and that fragment was parsed at the FOOT of the body.
    Every script that asks who you are runs earlier: the hearts
    (tree-actions-js), the ticks (visited-sync-js), the worth-it vote,
    /account/settings. All of them asked before the answer existed, got null,
    and painted the page as signed out. You came back from Google onto the tree
    you were reading with your own saves invisible until you reloaded by hand.

    It hid for as long as it did because the two surfaces anybody checks were
    the two that happened to be fine: /account parses the fragment itself, and
    the nav's "Account" swap is a type="module" script, which the browser defers
    until after every classic script, so it was right by accident of deferral.

    So the check is the ordering itself, read off the built page rather than
    trusted to whoever next moves an import: whatever reads the session must
    read it AFTER the head has had the chance to write it."""
    out = []
    late = []
    missing = []
    deferred = []
    for page in sorted(DIST.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        reads = [i for i in (html.find("getItem('ancienttrees_session')"),
                             html.find('getItem("ancienttrees_session")'))
                 if i != -1]
        if not reads:
            continue
        caught = html.find("window.atJustSignedIn =")
        if caught == -1:
            missing.append(str(page.relative_to(DIST)))
            continue
        if caught > min(reads):
            late.append(str(page.relative_to(DIST)))
            continue
        # BEING FIRST IN THE DOCUMENT IS NOT BEING FIRST TO RUN, which is the
        # subtlety that hid the original bug: the nav's own signed-in swap is a
        # type="module" script and the browser defers those until every classic
        # script has run, so it was right by accident while the rest of the page
        # was wrong. A module here would put the catch last however early it is
        # written, and the position check above could not tell.
        tag = html.rfind("<script", 0, caught)
        if tag != -1 and "module" in html[tag:html.find(">", tag) + 1]:
            deferred.append(str(page.relative_to(DIST)))
    if missing:
        out.append("%d page(s) read the stored session and never catch the "
                   "sign-in token at all (SIGNIN_CATCH_JS is missing from the "
                   "head), e.g. %s"
                   % (len(missing), ", ".join(missing[:5])))
    if late:
        out.append("%d page(s) read the stored session BEFORE the head catches "
                   "the token from the url fragment, so landing there from a "
                   "magic link or a Google return paints the page signed out "
                   "(the 2026-09-18 landing bug), e.g. %s"
                   % (len(late), ", ".join(late[:5])))
    if deferred:
        out.append("%d page(s) catch the sign-in token in a type=\"module\" "
                   "script, which the browser defers until after every classic "
                   "script, so it runs too late however early it is written, "
                   "e.g. %s"
                   % (len(deferred), ", ".join(deferred[:5])))
    return out


def check_data_signin_only_on_controls():
    """`data-signin` means "a tap here opens the sign-in sheet" (signin-js.ts
    reads `closest('[data-signin]')` on every click), so it belongs on a link
    or a button and nowhere else.

    Found 2026-11-17 (Hidde, the Arbour Oak of Wollaton Park): the notes
    section carried its "Sign in first" sentence as data-signin, a text for
    its own script, and every tap anywhere in the notes opened the sign-in
    sheet, a tap on a writer's name included and signed in or not. Text for a
    script goes under another name (the notes now use data-signin-first).
    """
    site = ROOT / "site" / "src"
    bad = []
    tag = re.compile(r"<([a-zA-Z][\w.-]*)\b[^<>]*?\sdata-signin(?=[\s=/>])", re.S)
    for f in list(site.rglob("*.astro")) + list(site.rglob("*.ts")):
        text = f.read_text(encoding="utf-8")
        for m in tag.finditer(text):
            if m.group(1).lower() not in ("a", "button"):
                line = text.count("\n", 0, m.start()) + 1
                bad.append(f"{f.relative_to(ROOT)}:{line} <{m.group(1)}>")
    return [f"data-signin on a non-control (every tap inside opens sign-in): {b}" for b in bad]


def check_signed_in_is_never_asked_to_sign_in():
    """A signed-in person never gets the sign-in sheet (Hidde, 2026-11-17:
    "kun je herkennen of nagaan of er nog anders zon loop zit?").

    App: no signal is not a sign-out (Account.apply keeps the session when the
    renewal is unreachable), so freshToken() can be nil for somebody signed
    in. A branch that opens sign-in on that nil must ask isSignedIn first;
    five did not (notes, follow twice, ambassador, Plus).
    Web: signin-js renews a spent token after the page's scripts ran, so the
    one door (collection-js verify) waits for window.atRefreshing; it decided
    first and kept "signed out" for the page, back after an hour.
    """
    bad = []
    app = ROOT / "ios" / "AncientTrees" / "AncientTrees"
    for f in app.rglob("*.swift"):
        lines = f.read_text(encoding="utf-8").split("\n")
        for i, l in enumerate(lines):
            if "freshToken()" in l and "else" in l:
                block = "\n".join(lines[i:i + 8])
                end = block.find("return")
                block = block[:end if end >= 0 else len(block)]
                if re.search(r"[sS]ignIn\w* = true|signingIn = true", block) and "isSignedIn" not in block:
                    bad.append(f"{f.relative_to(ROOT)}:{i + 1} opens sign-in on a nil token without asking isSignedIn")
    coll = (ROOT / "site" / "src" / "lib" / "collection-js.ts").read_text(encoding="utf-8")
    sign = (ROOT / "site" / "src" / "lib" / "signin-js.ts").read_text(encoding="utf-8")
    # The door can run BEFORE signin-js (a page that includes collection-js
    # itself), so it must wait for the page to parse before reading the renewal.
    if "window.atRefreshing =" not in sign or "atRefreshing" not in coll or "renewable()" not in coll \
            or "DOMContentLoaded" not in coll:
        bad.append("collection-js verify() no longer waits for signin-js's token renewal "
                   "(window.atRefreshing, after the page has parsed)")
    return bad


def check_css_braces_balance():
    """A block left open swallows every rule after it (2026-09-24).

    On 2026-09-12 a `@media (max-width: 900px) {` in style.css went unclosed,
    and the browser did what CSS says: every rule below it, some three hundred
    lines added by later sessions, applied to screens up to 900px and to no
    desktop at all. Nothing noticed for twelve days, because every check here
    looks at a phone width and the rules worked perfectly there. Found while
    building the tree page, whose desktop layout would never have appeared.
    Counting braces outside comments is the whole check.
    """
    css = (Path(__file__).resolve().parent.parent / "site" / "public" / "assets" / "style.css").read_text(encoding="utf-8")
    depth, line, opened, i = 0, 1, [], 0
    while i < len(css):
        if css.startswith("/*", i):
            j = css.find("*/", i + 2)
            j = len(css) if j < 0 else j
            line += css.count("\n", i, j)
            i = j + 2
            continue
        c = css[i]
        if c == "\n":
            line += 1
        elif c == "{":
            opened.append(line)
        elif c == "}":
            if not opened:
                return ["style.css: a `}` at line %d closes nothing" % line]
            opened.pop()
        i += 1
    if opened:
        return ["style.css: the block opened at line %d is never closed, so every rule "
                "after it is nested inside it (the 2026-09-12 fault)" % opened[-1]]
    return []


def check_hidden_means_hidden():
    """The fourth time one cascade rule cost a visible fault, so now it is a check.

    The `hidden` attribute is display:none from the browser's own stylesheet,
    which any class in ours carrying its own `display` beats on source order.
    It has hidden nothing four times: the waitlist form sitting on top of its
    own confirmation, two sign-in dialog rules, and on 2026-09-23 the
    contribute form, where a tree tip that HAD been saved left the button
    reading "Sending..." for ever with every field still full. The first
    contributor from outside met that one and sent the same oak fourteen times.

    Each of the first three was fixed for the one class that got caught. This
    refuses a stylesheet without the single rule that fixes all of them, and
    refuses any later rule that makes a hidden element visible again.
    """
    out = []
    root = Path(__file__).resolve().parent.parent
    css = (root / "site" / "public" / "assets" / "style.css").read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", css)
    if not re.search(r"\[hidden\]\s*\{[^}]*display:\s*none\s*!important", flat):
        out.append("style.css has no global `[hidden] { display: none !important; }`, "
                   "so any class with its own display beats the hidden attribute and "
                   "an element the page thinks it has hidden stays on screen (the "
                   "2026-09-23 contribute form, and three before it)")
    for m in re.finditer(r"([^{}]*\[hidden\][^{}]*)\{([^}]*)\}", css):
        body = m.group(2)
        d = re.search(r"display:\s*([a-z-]+)", body)
        if d and d.group(1) != "none":
            out.append("style.css: `%s` sets display:%s on a hidden element, which "
                       "puts back the bug the global rule exists to stop"
                       % (m.group(1).strip()[:60], d.group(1)))
    return out


def check_every_tree_you_gave_us_comes_back():
    """The account page must read BOTH channels a person can add a tree through.

    Hidde, 2026-09-23, after reading what the first outside contributor did:
    "zorg dat de bomen vanaf nu dus wel zichtbaar zijn in je account."

    There are two write paths and there have been since the app shipped. The
    app's camera writes a row to `sightings`. The website's form writes a row
    to `submissions`. /account read the first and not the second, so a tree
    somebody typed into the form arrived nowhere they could see, while the
    thank-you mail told them to go and look at their account. One contributor
    sent the same oak fourteen times over three evenings, ten of those visits
    arriving at the form from /account.

    Nothing could catch that: the page built, the fetch it did make worked, and
    the lane showed its ordinary empty line. So this check names the two tables
    and refuses a build where the account page has stopped reading one of them.
    A third channel added later belongs on this list the day it is built.
    """
    out = []
    # This build writes account.html, not account/index.html. Written the wrong
    # way round first and caught by the build that ran it.
    page = next((p for p in (DIST / "account.html", DIST / "account" / "index.html")
                 if p.exists()), None)
    if page is None:
        return ["the account page did not build (no account.html and no "
                "account/index.html), so nobody can see the trees they added"]
    html = page.read_text(encoding="utf-8")
    # The table NAME only, never the whole query string. These urls are built
    # by concatenation in the source, so "/rest/v1/submissions" + "?select=..."
    # never appears contiguously in the built page, and a check that asked for
    # the whole thing would fail on a page that is perfectly correct. Caught
    # before the first build that ran it, which is luckier than it deserved.
    for table, what in (("sightings", "trees added with the app's camera"),
                        ("submissions", "trees sent through the website's form")):
        if "/rest/v1/%s" % table not in html:
            out.append("/account never reads the %s table, so %s are invisible "
                       "to the person who added them (the 2026-09-23 loop: the "
                       "thank-you mail sends them to a page that shows nothing)"
                       % (table, what))
    if 'id="sent-list"' not in html:
        out.append("/account has no sent-list, so trees sent through the form "
                   "have nowhere to render even if they are fetched")
    return out

def check_dist_is_newer_than_the_source():
    """Refuse to judge a build that predates the data it is supposed to contain.

    Written 2026-09-11 after making the same mistake three times in one
    session: writing a translation overlay while an Astro build was running,
    so qa walked a dist that was part old and part new. It fails in a way that
    looks like a real defect and is not. The first time it reported 188 dead
    links and 317 missing pages; the third it reported two dead links to
    Japanese pages whose overlays had been written mid-build. Each cost a
    round of diagnosis to conclude that nothing was wrong with the site.

    The invariant is simple and nothing else here holds it: qa must judge a
    dist built from the tree as it stands now. So the newest source file must
    be older than the newest thing the build wrote. It also catches the plain
    version of the same error, running qa after editing and forgetting to
    rebuild, which produces exactly the same misleading output.
    """
    def newest(root, pattern="**/*"):
        best = 0.0
        for f in Path(root).glob(pattern):
            if f.is_file():
                best = max(best, f.stat().st_mtime)
        return best

    if not DIST.exists():
        return []
    built = newest(DIST)
    source = max(newest("data", "**/*.json"), newest("site/src"))
    if source <= built:
        return []
    return ["The build is older than the source it should contain: a file "
            "under data/ or site/src changed %.0f seconds after the newest "
            "page was written. Rebuild before running qa, and never edit "
            "while a build is running. Any failures below would be about the "
            "stale build rather than about the site."
            % (source - built)]


def check_readers_content_is_in_the_html():
    """Readers' notes and our own photographs reach the HTML a crawler reads
    (Hidde, 2026-11-27: "Ja, bouw 1 en 2", after the notes turned out to be
    filled only by a script, so Google saw the empty card on every tree page,
    and visitors' photographs travelled as plain <img> tags). Source side: the
    deploy fetches the notes before the build, the tree body renders them,
    the tree page writes our own photographs as ImageObjects and the sitemap
    lists them. Removing this needs Hidde."""
    problems = []
    deploy = (ROOT / ".github" / "workflows" / "deploy.yml").read_text(encoding="utf-8")
    if "scripts/notes_for_build.py" not in deploy:
        problems.append("deploy.yml no longer runs scripts/notes_for_build.py before the build: "
                        "readers' notes would leave the HTML again")
    body = (ROOT / "site" / "src" / "components" / "TreeDetail.astro").read_text(encoding="utf-8")
    if "builtNotes(" not in body:
        problems.append("TreeDetail.astro no longer renders builtNotes(): readers' notes only by script again")
    page = (ROOT / "site" / "src" / "pages" / "[city]" / "[tree].astro").read_text(encoding="utf-8")
    if "ownImageObjects(" not in page:
        problems.append("the tree page no longer writes our own photographs as ImageObjects (lib/visitor-photos.ts)")
    smap = (ROOT / "site" / "src" / "lib" / "sitemap-integration.ts").read_text(encoding="utf-8")
    if "image:image" not in smap:
        problems.append("sitemap-integration.ts no longer lists our own photographs as image:image")
    return problems


def check_the_sources_never_show_our_own_notes():
    """Hidde, 2026-12-17, on "On-site visit 2026-10-15: the tree photographed
    behind its fence" under Sources: "is this info really relevant to show?".
    How a tree reached us stays in the data (site/src/lib/tree-sources.ts)."""
    if not DIST.exists():
        return []
    note = re.compile(r"on-?site (visit|check)\b|\((sighting|submission|feedback|tip)[ -]"
                      r"|photographed by (a|the) reader|sent by a reader|reader's (photograph|tip|note|app)", re.I)
    out = []
    for f in sorted((ROOT / "data" / "cities").glob("*.json")):
        city = DIST / f.stem
        if not city.is_dir():
            continue
        for page in sorted(city.glob("*/index.html")) + sorted(city.glob("*.html")):
            m = re.search(r'<section class="td-section tree-sources".*?</section>', page.read_text("utf-8"), re.S)
            hit = m and note.search(re.sub(r"<[^>]+>", " ", m.group(0)))
            if hit:
                out.append(f"{f.stem}: {page.relative_to(DIST)} shows our own note under Sources ({hit.group(0)!r}); "
                           "extend ownNote() or withoutHandling() in site/src/lib/tree-sources.ts")
    return out


def check_readers_content_is_in_the_built_pages():
    """The built side of check_readers_content_is_in_the_html(): when the
    deploy fetched notes, tree pages carry them; when pages carry our own
    photographs, sitemap.xml lists them. Removing this needs Hidde."""
    problems = []
    notes_file = ROOT / "data" / "build" / "tree-notes.json"
    pages = list(DIST.rglob("*.html")) if DIST.exists() else []
    if notes_file.exists():
        try:
            noted = len(json.loads(notes_file.read_text(encoding="utf-8")).get("notes") or {})
        except ValueError:
            noted = 0
        shown = sum(1 for f in pages if 'class="td-notes-list"' in f.read_text(encoding="utf-8", errors="ignore"))
        if noted and shown == 0:
            problems.append("%d tree(s) have readers' notes but no built page carries one in its HTML" % noted)
    own = sum(1 for f in pages if '"@type":"ImageObject"' in f.read_text(encoding="utf-8", errors="ignore"))
    smap = DIST / "sitemap.xml"
    if own and smap.exists() and "<image:image>" not in smap.read_text(encoding="utf-8"):
        problems.append("%d page(s) carry our own photographs but sitemap.xml lists none" % own)
    return problems


def main():
    global DIST
    parser = argparse.ArgumentParser()
    parser.add_argument("--dist", type=Path, default=None,
                        help="Override the dist directory (default: site/dist). "
                             "Used during the Astro migration to check site/dist-astro "
                             "without touching behavior against the real dist.")
    # THE CHECKS THAT NEED NO BUILD, RUN BEFORE THE BUILD (2026-09-25).
    # Hidde, after three deploys were spent on faults of mine: "kunnen we dit
    # verbeteren." Nineteen of the checks below read only the source, and they
    # were all waiting twenty-five minutes behind a full Astro build to say so.
    # One of them (check_one_city_order) failed a deploy the day this was
    # written, on a mismatch a laptop could have reported instantly.
    parser.add_argument("--source-only", action="store_true",
                        help="Only the checks that read the source, so they can "
                             "run in the pre-push hook without a built site.")
    args = parser.parse_args()
    if args.dist:
        # Must be absolute: the orphan check below resolves() every link
        # target before comparing it against `pages`, so a relative DIST
        # (exactly what --dist's own help text recommends, e.g. "site/
        # dist-astro") made every one of those comparisons compare a
        # relative Path against an absolute one, silently orphaning every
        # non-excluded page in the build.
        DIST = args.dist.resolve()

    SOURCE_ONLY = [
        check_our_own_site_is_read_by_name,
        # Before the push, not only after the build (2026-11-17: a reader judge
        # run wrote a raw account id into _sightings.json, the push went
        # through, and every deploy failed on it for over an hour).
        check_no_reader_traces_in_the_repo,
        check_the_sources_never_show_our_own_notes,
        check_no_daily_cap_on_reader_mail,
        # Bruce, 2026-12-04: one wrong column emptied My trees for a day.
        check_the_web_reads_columns_that_exist,
        check_every_supabase_read_pages,
        check_a_website_tree_says_approved_on_my_trees,
        check_one_mail_route_rule,
        check_no_script_mails_through_google,
        check_no_address_in_a_public_log,
        check_nobody_reaches_the_public_repo,
        check_the_storage_warning_is_wired,
        check_google_is_touched_through_one_door,
        check_one_email_domain_list,
        check_a_readers_words_go_public_only_after_the_field_said_so,
        check_a_pull_keeps_unpushed_send_lines,
        check_run_prompt_forbids_compound_commands,
        check_run_prompt_carries_no_expression,
        check_workflows_carry_no_empty_expression,
        check_scripts_are_valid_python,
        check_no_strategy_in_workflows,
        check_reader_mail_runs_in_one_queue,
        check_reader_mail_asks_the_send_log_first,
        check_the_pages_run_before_they_go_live,
        check_the_digest_never_shows_bots,
        check_the_headline_never_judges_take_me_there,
        check_votes_never_count_as_contributions,
        check_mail_never_counts_as_feedback,
        check_reports_are_read_from_their_own_table,
        check_a_readers_tree_links_its_sighting,
        check_the_digest_page_shows_readers_words,
        check_a_deleted_account_keeps_its_photographs,
        check_notes_are_read_before_they_are_marked_read,
        check_ambassador_requests_reach_hidde,
        check_the_quality_line_stays_in_the_digest,
        check_fixed_bugs_reach_the_digest,
        check_the_privacy_page_names_what_we_store,
        check_a_given_photo_records_the_yes,
        check_a_mail_link_opens,
        check_the_first_tree_is_one_rule,
        check_nothing_mailed_is_lost,
        check_notifications_say_what_is_true,
        check_a_readers_lead_is_never_lost,
        check_a_replaced_lead_is_the_same_tree,
        check_one_readers_whole_view_leads,
        check_a_new_photo_is_the_same_trunk,
        check_a_run_without_a_machine_is_no_verdict,
        check_a_photo_that_became_its_own_tree_has_its_own_mail,
        check_photographs_are_compared_by_a_script_too,
        check_one_faulty_place_never_stops_the_site,
        check_sign_in_buttons_never_grey_while_one_works,
        check_the_copyright_route_holds,
        check_an_old_cc_photo_keeps_its_credit,
        check_no_old_cc_photo,
        check_app_translations_keep_their_placeholders,
        check_a_reader_photo_is_filed_by_season,
        check_autumn_months_never_file_as_winter,
        check_a_photo_is_filed_by_what_it_shows,
        check_no_gps_in_public_copy,
        check_every_reader_photo_reaches_hidde,
        check_everything_sent_reaches_hidde,
        check_every_site_route_is_claimed_or_excluded,
        check_app_downloads_are_their_own_block,
        check_auth_corpus_agreement,
        check_one_city_order,
        check_nothing_is_stored_locally,
        check_one_owner_per_event,
        check_a_state_class_dies_without_an_actor_hop,
        check_species_face_is_chosen,
        check_park_key_is_one_function,
        check_every_feed_is_in_the_version,
        check_a_thumbnail_is_actually_a_thumbnail,
        check_every_feed_field_reaches_the_app,
        check_no_personal_address,
        check_people_s_addresses_stay_out_of_the_repo,
        check_every_gate_asks_the_server,
        check_icons_are_drawn,
        check_android_sets_inter_and_material_symbols,
        check_android_speaks_words_not_test_names,
        check_css_braces_balance,
        check_hidden_means_hidden,
        check_an_organisation_beside_a_name_was_asked_for,
        check_app_crashes_reach_a_person,
        check_the_code_is_read_every_week,
        check_every_map_shows_pins_the_same_way,
        check_every_map_shows_one_world,
        check_a_map_is_only_built_when_it_can_be,
        check_one_tree_card_on_every_map,
        check_one_save_button,
        check_no_control_wears_a_name_ad_blockers_hide,
        check_people_you_may_know_never_skips_the_follow_list,
        check_every_search_finds_a_place_in_every_language,
        check_the_save_on_a_photo_is_one_look,
        check_the_story_folds_alike,
        check_the_seasons_stand_above_the_story,
        check_the_share_card_is_one_look,
        check_the_count_on_the_bell_is_one_look,
        check_every_reader_photo_has_an_owner,
        check_every_photo_has_its_own_heart,
        check_a_visitors_tile_shows_the_tree,
        check_an_age_is_never_cut_inside_a_number,
        check_one_tree_card,
        check_map_parity_ledger,
        check_every_switch_reaches_the_phones,
        check_every_route_has_a_test_or_says_so,
        check_a_sql_file_names_real_columns,
        check_one_place_card,
        check_a_readers_photo_never_moves_a_city_cover,
        check_the_apps_print_places_in_the_readers_language,
        check_one_place_head,
        check_one_map_script,
        check_readers_content_is_in_the_html,
        check_every_crash_names_its_catch,
        check_the_release_check_grows_with_the_app,
        check_every_register_has_a_public_name,
    ]
    if args.source_only:
        # The photo checks are left out on purpose: they read every image in
        # the repo and take seconds rather than milliseconds, and a hook that
        # costs seconds is a hook people learn to skip.
        failures = []
        for fn in SOURCE_ONLY:
            failures += fn()
        if failures:
            print("QA FAILED (source checks): %d problem(s)" % len(failures))
            for f in failures:
                print("  - %s" % f)
            return 1
        print("qa source checks: %d checks, nothing to fix" % len(SOURCE_ONLY))
        return 0

    _time_slow_checks()
    qa_started = time.time()
    # FIRST, and it returns rather than accumulating: every failure below is
    # meaningless if the build is older than the data it should hold.
    stale = check_dist_is_newer_than_the_source()
    if stale:
        print("QA REFUSED: " + stale[0])
        return 1

    failures = []
    failures += check_scripts_are_valid_python()
    failures += check_auth_corpus_agreement()
    failures += check_people_s_addresses_stay_out_of_the_repo()
    failures += check_no_reader_traces_in_the_repo()
    failures += check_readers_content_is_in_the_html()
    failures += check_readers_content_is_in_the_built_pages()
    failures += check_served_photos_carry_no_location()
    failures += check_app_crashes_reach_a_person()
    failures += check_the_code_is_read_every_week()
    failures += check_every_gate_asks_the_server()
    failures += check_a_user_id_is_not_read_from_the_stored_session()
    failures += check_icons_are_drawn()
    failures += check_photo_orientation()
    failures += check_photo_resolution()
    failures += check_save_flow_integrity()
    failures += check_the_session_is_known_before_anything_asks()
    failures += check_tick_has_its_wiring()
    failures += check_one_season_draws_one_badge()
    failures += check_every_tree_you_gave_us_comes_back()
    failures += check_hidden_means_hidden()
    failures += check_css_braces_balance()
    failures += check_data_signin_only_on_controls()
    failures += check_signed_in_is_never_asked_to_sign_in()
    failures += check_sheet_integrity()
    failures += check_inline_scripts_parse()
    failures += check_one_tree_card()
    failures += check_the_web_reads_columns_that_exist()
    failures += check_one_owner_per_event()
    failures += check_a_state_class_dies_without_an_actor_hop()
    failures += check_no_owner_name()
    failures += check_an_organisation_beside_a_name_was_asked_for()
    failures += check_no_personal_address()
    failures += check_walks_go_to_the_app()
    failures += check_one_tree_places_have_no_question_page()
    failures += check_no_collection_is_empty()
    failures += check_nothing_is_stored_locally()
    failures += check_robots_is_the_file_we_wrote()
    failures += check_the_noindex_split_holds()
    failures += check_an_app_only_tree_stays_off_the_web()
    failures += check_one_catalogue_version()
    failures += check_approved_photos_reach_the_feed()
    failures += check_every_feed_field_reaches_the_app()
    failures += check_every_language_gets_the_same_controls()
    failures += check_search_fields_speak_the_pages_language()
    failures += check_translated_cards_carry_translated_names()
    pages = sorted(DIST.rglob("*.html"))
    if not pages:
        print(f"QA: no pages found under {DIST}, run (cd site && npx astro build) first")
        return 1

    # ONE PARSE PER PAGE, ONE DISK LOOKUP PER LINK TARGET (2026-11-23). The
    # deploy's QA step had grown to 37 of its 60 minutes at 28,938 pages:
    # every page went through the pure-Python HTML parser twice (here and again
    # for the orphan check below), and every link was resolved against the
    # disk again on every page that carries it, the same nav and footer links
    # tens of thousands of times. Readers' trees waited for it (Hidde: "ja wel
    # heel traag"). Same checks, same answers: the links are kept from this
    # parse and each (directory, path) pair is resolved once.
    started = time.time()
    links_of = {}
    for page in pages:
        rel = page.relative_to(DIST)
        scan = PageScan()
        scan.feed(page.read_text(encoding="utf-8"))
        links_of[page] = scan.links
        text = " ".join(scan.text_parts)

        if rel.name == "index.html" and rel.parent.name == "":
            import re as _re
            m = _re.search(r"<title>([^<]*)</title>", page.read_text(encoding="utf-8"))
            if m and not m.group(1).startswith("Ancient Trees"):
                failures.append(f"{rel}: homepage <title> is {m.group(1)!r}; a shelf caption once shadowed it")

        if rel.name in PROMISE_PAGES and rel.parent.name == "":
            import re as _re2
            for pat in PROMISE_PATTERNS:
                # Whole words only. A substring match reads ", every one of them"
                # as the promise ", ever" and fails an honest sentence, which is
                # how this rule blocked a deploy on 2026-08-06.
                if _re2.search(r"%s\b" % _re2.escape(pat), text.lower()):
                    failures.append(f"{rel}: absolute promise {pat!r} in product copy (forever-claims rule)")

        if "—" in text:
            failures.append(f"{rel}: em dash in rendered text (hard rule 3)")
        # A tree with no numeric age (age_min/age_max null, age_estimate with
        # no digit) once made age_token() fall back to the literal string
        # "None", shipping live as "<title>...: None Year Old Tree in City"
        # on three published pages before this check existed (2026-08-09).
        if "None Year" in text:
            failures.append(f"{rel}: literal 'None Year' in rendered text, an undated tree's age fell back to None")
        # ageToken()'s raw-number fallback (no age_min/age_max to check
        # against) once returned a capture with its trailing comma still
        # attached, because the character class that lets "1,000" read whole
        # also swallows a comma that is only punctuation: "planted 2017, a
        # genetic clone..." became the literal title fragment "2017, Years",
        # self-contradicting the same page's own FAQ (Trainiskis, found by the
        # fresh-eyes reviewer 2026-09-13). A number is never followed by a
        # comma right before the word "Year(s)" in honest rendered text.
        if re.search(r"\d,\s*Years?\b", text):
            failures.append(f"{rel}: a comma sits between a number and 'Year(s)' in rendered text, an age token kept its punctuation")
        lower = text.lower()
        for word in BANNED_WORDS:
            if word in lower:
                failures.append(f"{rel}: banned word {word!r} in rendered text")
        for phrase in BUSINESS_RULE_PHRASES:
            if phrase in lower:
                failures.append(
                    f"{rel}: explains our own publishing rule to the reader "
                    f"({phrase!r}). Say what is here and why it is worth the "
                    f"visit; the threshold behind it is ours, not theirs.")

        for src in scan.img_srcs:
            if "/wiki/File:" in src:
                failures.append(f"{rel}: img src is a wiki File: page: {src}")
            # The image standard (Hidde, 2026-07-31): every rendered image is
            # right-sized via img_srcset. A full-resolution original in an img
            # tag means a new render site skipped the helper.
            if "upload.wikimedia.org/wikipedia/commons/" in src and "/thumb/" not in src:
                failures.append(f"{rel}: full-size Wikimedia original in img (use img_srcset): {src[:90]}")
            if re.search(r"(static\.inaturalist\.org|inaturalist-open-data)[^\"]*/original\.", src):
                failures.append(f"{rel}: iNaturalist original in img (use img_srcset): {src[:90]}")
            if not (src.startswith("http") or src.startswith("data:")
                    or not re.match(r"^[a-z]+:", src)):
                failures.append(f"{rel}: img src with unexpected scheme: {src}")

        for url in scan.links + scan.img_srcs:
            if re.match(r"^(https?:|mailto:|data:|tel:)", url):
                continue
            path = url.split("#", 1)[0].split("?", 1)[0]
            if not path:
                continue  # pure #anchor
            base = DIST if path.startswith("/") else page.parent
            if _link_file(base, path) is None:
                failures.append(f"{rel}: dead internal link {url!r}")
    print(f"qa: {len(pages)} pages scanned in {time.time() - started:.0f}s", flush=True)

    # Orphan check: the machine-testable half of the whole-page rule (Hidde,
    # 2026-08-04). Country pages shipped live with nothing linking to them for
    # three days because "how does anyone reach this" was never asked. A page
    # nobody links to cannot be found by a visitor and is barely crawled.
    linked = set()
    for page in pages:
        for url in links_of[page]:
            if re.match(r"^(https?:|mailto:|data:|tel:|#)", url):
                continue
            path = url.split("#", 1)[0].split("?", 1)[0]
            if not path:
                continue
            base = DIST if path.startswith("/") else page.parent
            hit = _link_file(base, path)
            if hit is not None:
                linked.add(hit)
    # Redirect stubs and the noindexed account prototype are linked on purpose
    # by nothing; the homepage is the root.
    for page in pages:
        if page in linked or page.name == "index.html":
            continue
        text = page.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in text or "noindex" in text:
            continue
        failures.append(f"{page.relative_to(DIST)}: orphan, no page on the site links to it")

    failures += check_no_strategy_in_workflows()
    failures += check_reader_mail_runs_in_one_queue()
    failures += check_reader_mail_asks_the_send_log_first()
    failures += check_the_pages_run_before_they_go_live()
    failures += check_the_digest_never_shows_bots()
    failures += check_the_headline_never_judges_take_me_there()
    failures += check_votes_never_count_as_contributions()
    failures += check_mail_never_counts_as_feedback()
    failures += check_reports_are_read_from_their_own_table()
    failures += check_a_readers_tree_links_its_sighting()
    failures += check_the_digest_page_shows_readers_words()
    failures += check_a_deleted_account_keeps_its_photographs()
    failures += check_notes_are_read_before_they_are_marked_read()
    failures += check_ambassador_requests_reach_hidde()
    failures += check_the_quality_line_stays_in_the_digest()
    failures += check_fixed_bugs_reach_the_digest()
    failures += check_the_privacy_page_names_what_we_store()
    failures += check_a_given_photo_records_the_yes()
    failures += check_sign_in_buttons_never_grey_while_one_works()
    failures += check_the_copyright_route_holds()
    failures += check_an_old_cc_photo_keeps_its_credit()
    failures += check_no_old_cc_photo()
    failures += check_app_translations_keep_their_placeholders()
    failures += check_a_reader_photo_is_filed_by_season()
    failures += check_autumn_months_never_file_as_winter()
    failures += check_a_photo_is_filed_by_what_it_shows()
    failures += check_no_gps_in_public_copy()
    failures += check_every_own_photo_has_a_card_copy()
    failures += check_every_copy_is_its_photograph()
    failures += check_web_add_photo_is_shared()
    failures += check_a_deleted_photograph_leaves_the_public_bucket()
    failures += check_a_photo_is_a_visit_on_every_surface()
    failures += check_sightings_link_asks_only_for_real_rows()
    failures += check_a_sign_in_ends_where_the_tap_was_going()
    failures += check_an_escaped_bug_has_a_test()
    failures += check_every_crash_names_its_catch()
    failures += check_the_release_check_grows_with_the_app()
    failures += check_the_contribute_form_never_drops_a_photo_silently()
    failures += check_every_reader_photo_reaches_hidde()
    failures += check_everything_sent_reaches_hidde()
    failures += check_every_site_route_is_claimed_or_excluded()
    failures += check_a_server_blip_does_not_sign_out()
    failures += check_sign_out_is_for_this_device()
    failures += check_a_stored_session_is_verified_with_the_server()
    failures += check_run_prompt_forbids_compound_commands()
    failures += check_run_prompt_carries_no_expression()
    failures += check_workflows_carry_no_empty_expression()
    failures += check_app_downloads_are_their_own_block()
    failures += check_one_city_order()
    failures += check_copy_test_renders()
    failures += check_one_face_per_city()
    failures += check_sitemap_dates()
    failures += check_index_grows_with_the_trees()
    failures += check_our_own_site_is_read_by_name()
    failures += check_no_name_promise(pages)
    failures += check_tree_count_claims(pages)
    failures += check_pages_say_what_is_true(pages)
    failures += check_tree_photo_dimensions(pages)
    failures += check_species_face_is_chosen()
    failures += check_faces_travel_to_the_app()
    failures += check_species_answer_to_their_latin_name()
    failures += check_species_answer_to_every_name()
    failures += check_a_thumbnail_is_actually_a_thumbnail()
    failures += check_the_app_never_loads_our_original()
    failures += check_every_feed_is_in_the_version()
    failures += check_park_key_is_one_function()
    failures += check_vendored_photos_are_served()
    failures += check_photos_load_from_the_bucket()

    if failures:
        print(f"QA FAILED: {len(failures)} problem(s) in {len(pages)} pages")
        for f in failures[:60]:
            print(f"  - {f}")
        if len(failures) > 60:
            print(f"  ... and {len(failures) - 60} more")
        return 1
    print(f"QA passed: {len(pages)} pages, links resolve, text clean "
          f"({len(_LINK_FILES)} distinct link targets, {time.time() - qa_started:.0f}s in all)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
