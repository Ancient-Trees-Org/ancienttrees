# The release check (keuring)

Hidde, 2026-12-06: "voordat ik iets release een test systeem aan kunnen zetten die zorgt dat we zo zeker mogelijk zijn dat de app veilig is te releasen en dat deze in de nacht kan runnen als ik m aanvraag zonder dat ik nog iets hoef te doen zodat volgende ochtend alles klaar is". Not every night: only when he asks, before a build goes out.

He starts it by saying "releasekeuring iOS", "releasekeuring Android" or "releasekeuring beide" in a session, or with Run now on the scheduled task of that name. What he finds in the morning: `out/release-check/<stamp>/report.html`, headed **Klaar om te releasen: ja** or **nee**, with what the night fixed and what waits for him.

This file is the rulebook for the session that runs it. It asks Hidde nothing.

## Why it exists

Build 47 crashed on small old iPhones the day it went out (opening a tree overflowed the main thread's stack; the simulator's bigger stack hid it). Build 48 crashed when people opened trees from the map one after another (a pushed page without the stack's environment; every walk opened one tree). Both are now caught: `ScreenDepthTests` builds every screen on a 96 KB stack, which build 47's tree page needs more than and today's screens fit in (calibrated 2026-12-06); `scripts/test_pushed_pages_get_stores.py` fails on build 48's code because a pushed page did not get the app's stores, and it found a second such page (the privacy settings) the same day. `RapidTreeOpensWalk` opens eighteen trees in a row as well, but it cannot crash build 48 here: that bug lives in iOS 27, which this Xcode cannot simulate. `data/crash-replays.json` names, for every crash a person ever had, the check that catches it again, and `scripts/crash_ledger.py --check` fails the push when a crash in data/crash-fixes.json has no row.

## The night, step by step

1. **Stay awake and start clean.** Run every long command under `caffeinate -i`. `python3 scripts/devices_tidy.py --if-low 40`. Make a worktree off origin/main: `git worktree add .claude/worktrees/keuring-<date> origin/main -b keuring-<date>`, and work only there (never the main checkout, which Hidde and other sessions share).
2. **Fresh data in the app.** `python3 scripts/appdata.py` in the worktree, so a fresh install shows today's trees (release.py does the same at archive time).
3. **What is new since the last yes.** `python3 scripts/release_coverage.py --changed ios` (and `android`) lists the app commits since the last check that said yes, those without a test first. A control that kept its name and now does something else is what no script sees: read each change, ask whether a test checks the NEW behaviour, and write the walk or unit test where none does. What a machine cannot judge goes in notes.md as something for Hidde to try on his own phone.
4. **Run the check in the background**: `caffeinate -i python3 scripts/release_check.py --platform ios|android|both` with `run_in_background`, because a Bash call stops after ten minutes and the whole check takes five to seven hours. Wait for the notification; never poll, never start a second simulator or emulator beside it (one heavy job at a time; the Mac froze with two on 2026-11-27). The check holds `scripts/heavy_lock.py` until 07:00 (or until every stage passed), and nacht-qa does no simulator or emulator work while it does (2026-12-11: an emulator nacht-qa started at 03:00 knocked over the check's iOS test runner).
5. **Every stage that did not pass**: read its log in the run folder (`<stage>.log`, the reason is in `<stage>.json`'s `tail`), reproduce it with `release_check.py --run <dir> --stage <name>`, then:
   - **A crash, a hang or wrong logic in the app**: fix it in the app with a test that fails before the fix and passes after (a unit test where the logic allows, else a walk step). Add the crash to the ledger only if a person had it.
   - **A test that fails while the app is right**: prove that against the app first (a screenshot, the walk's own frame). A red test is the app's fault until proven otherwise (QA, 2026-11-06). Then fix the test and say why in the commit.
   - **Flaky** (passes on a second run with nothing changed): run it a third time; if it passes twice out of three, note it as flaky in notes.md with the log and move on. Never retry a crash away: a crash once is a crash.
   - **Anything that changes what a person sees, a copy line, a design, or a choice that is Hidde's** (UX and CUT rows, his hard list): do not do it. Write it in notes.md under "Waits for Hidde" and go on.
6. **After a fix**: rerun the failed stages with `release_check.py --run <dir> --failed`. When they pass and `python3 scripts/qa.py` passes, commit in the worktree (one commit per fix, the reason in the message), merge to main and push, as every session does. A fix that is not green stays on the worktree branch and is named in notes.md.
7. **Write notes.md as you go** in the run folder, plain English, short: what failed, what you found, what you fixed (commit), what waits for Hidde. report.html shows it at the top.
8. **Stop at 07:00** local time whatever is left: run `release_check.py --run <dir> --report`, append one LOG.md entry (newest first: the verdict, the fixes, what waits), commit and push that, and end with the path of report.html as the last line.

## What the night never does

- Upload, archive, submit or release anything (`release.py` is not run; Play and App Store Connect are not opened). The verdict is advice; the button is Hidde's.
- Send mail, post anywhere, or touch Google consoles.
- Ask a question. When in doubt, choose the reversible option, write it down, and continue.
- Change the stages or the time limits to get a yes. A stage removed or weakened needs Hidde (every check here is a ratchet).
- Store anything a person does on the device (hard rule 11) while fixing.

## Adding to it

- **A new crash from a person** (crashes.py, app_crashes.py): fix it, record it in data/crash-fixes.json as before, and give its cause a row in data/crash-replays.json naming the check that would have caught it (a new test if none would). `crash_ledger.py --check` refuses the push until it has one.
- **A new screen** (a top-level SwiftUI `View`): add `check(TheScreen.self)` to ScreenDepthTests; `scripts/screen_depth_list.py` fails the preflight stage when one is missing.
- **A new walk** joins by itself: the check reads which test classes exist (`scripts/release_coverage.py`; Hidde, 2026-12-29: the tests grow with the app). Give it a stage of its own only when it needs its own time or phone. One that must stay out goes in data/release-coverage.json with the reason.
- **A new page** (Route on the iPhone, Page on Android) goes in ButtonWalk's `screens` and is named in data/release-coverage.json; **a new control** gets a name and a walk that uses it. The push refuses one that has neither a test nor a reason. `open` and `unnamed` in that file only go down (`release_coverage.py --tidy`).
