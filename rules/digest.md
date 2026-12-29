# Rules: digest

What holds today. The text this replaces, with Hidde's words and dates: archive/rules-before-2026-12-28/evening/.

## Showing it to him

- **Read the built page whole and repair every wrong row before giving the link.** A settled "For Hidde:" line gets `(done <date>)` behind it in LOG.md.
- **Up to date, or not shown.** Run `python3 scripts/digest_state.py --check` right before giving him the link. On "NOT up to date" run `--refresh`, and give no link until the check is clean. A script that records something the page shows calls `digest_state.changed()`.
- **As a page, never retyped in chat**: `python3 scripts/show_digest.py`, then `/digest.html` on the inspect server (`preview_start {name: "inspect"}`). Chat gets only what needs him. Trees to inspect, with photographs and words: `python3 scripts/inspect_readers.py`. Readers' words and photographs stay on these local pages, never in the public DATA.md.
- **Nothing sent disappears before he saw it, and nothing he saw comes back.** The page counts from when he last looked (data/digest-seen.json). When he says he has seen it: `show_digest.py --seen` (photographs included; `reader_photos.py --seen` for photos.html alone). A new page marks the previous one seen only when it was really on his screen, and a photograph only once it was in view (scripts/looked.py). Open a page only to check it with `?check`; rebuild while he is reading with `--keep`.
- **File his answer in the session that heard it**: `judgement.py --feedback <id> "<his words>" agreed`, or the next digest shows him the tree again. Without `agreed`, any answer but ja/eens/goed counts as a disagreement.

## How it reads

- Always tables, at most two sentences of reading. Tiny volumes are said plainly, never told as a trend.
- **Short**: his part is about 60 lines, and a new block needs his yes.
- **Readers' words whole, never summed up**: every submission, note and photo note, word for word (`readers_in_full()`).

## What he sees every day

The order is the code's: `compose` in show_digest.py for the page, daily_digest.py for DATA.md.

- The urgent crash line and the north star.
- **"Where did they come from?"** on a spike, plus new articles any day: a spike is when a country's new phones reach 15 and three times its normal day, or the web does (`scripts/press_watch.py`; alerts in data/press-alerts.json, `--add-feed`). Each article appears once; one found more than three days late gets a dated "Found late" line. The Mac's morning package searches Instagram and Facebook in his Chrome only for a spike without a source, read-only, and records it with `--source`; comments go to out/night/<date>/press.md, never the repo.
- **His numbers**, week on week, strangers only (`headline_section()`): new website visitors and those from search (Google Analytics, the one visitor source), first App Store downloads, new accounts, phones back within 30 days, trees saved to Want to go, trees collected, readers' contributions, shares and visits from a shared link. And the week day by day. Never Take me there or day-one activation, and back is measured in 30 days, never a week: people plan holidays from far away (`check_the_headline_never_judges_take_me_there()`).
- **The quality line** (scripts/quality.py): one line when all is green, else only what is not. `check_the_quality_line_stays_in_the_digest()`.
- What was fixed since he last looked (`fixed_section()`; `check_fixed_bugs_reach_the_digest()`).
- **Open ambassador requests**, each its own row near the top until our mail with the questions has gone or it is granted (`check_ambassador_requests_reach_hidde()`), and who was added the day before.
- Readers' trees that are held, a lead or open (`inspect_readers.selection()`). Never what went live.
- What readers gave, each with its page link, and **every reader photograph he has not seen**, on a new tree or an existing one (photos.html; `check_every_reader_photo_reaches_hidde()`, `check_everything_sent_reaches_hidde()`).
- "Open for you" and "Waiting for you" (the runs' "For Hidde:" lines), and good mail Google put in spam (`scripts/spam_mail.py`): somebody we know until it leaves spam, a stranger until he has looked.
- What was decided in the last 7 days, yesterday's site searches, Google and Bing day by day, and the crash table only when a store build crashed.

**Mondays only** (`WEEKLY`): App Store downloads by day and source, what readers told us and who they are, Google Analytics' week, ever-totals, backlinks, Bing's index.

**Below a line, for the machines** (`MACHINE`): the night shift, photo approvals with their reversals, and the search work lists.

**Off until Search Console recovers** (`GOOGLE_DETAIL = False` in daily_digest.py): winning and losing pages, copy and language tests, cities seen but never clicked, the grouping pages, seolearn's what-converts pass.
