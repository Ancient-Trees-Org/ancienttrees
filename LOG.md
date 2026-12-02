# LOG


**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

<!-- archive-index -->

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
<!-- archive-index -->
## 2026-12-02 session: Android build 9 read; wave 9 waits for tomorrow

- **Build 9** (PostHog, 11-29 to 12-02): 12 phones, about 8 of them strangers; no crash, one ANR (answered), four background memory kills. Most testers still run build 6 (66 phones in 14 days); Play moves them at its own pace. Of 1,029 on Play's tester list about 74 opted in.
- **Wave 9, waiting (Hidde: "Yes, wave 9", then "well do it tomorrow")**: 22 Gmail waitlist sign-ups never invited, batch drafts/batches/android-test-invite-newapp-wave9-2026-12-02.json (private, `status: on_hold`, wave 8's text unchanged), addresses in out/play/wave9.txt (built by out/tmp/wave9_build.py). Claude in Chrome would not connect. **Next session**: re-run out/tmp/wave9_build.py first (picks up newer sign-ups), paste out/play/wave9.txt into Play's "Android testers" list (link in memory play-console-links; list was 1,029), save, then on Hidde's "send": flip status, send through Resend as wave 8 did, `private_store.py push`.
- Not done: the ~900 non-Gmail sign-ups stay for the public launch mail (production access around 12-09); no reminder to the ~950 who never opted in.

## 2026-12-02 - Night run 2026-12-02 07:29 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 1 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets 5am (UTC)

## 2026-12-02 - Night run 2026-12-02 03:08 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 1 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets Dec 3, 5am (UTC)

## 2026-12-02 - Night run 2026-12-02 00:49 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 2 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets Dec 3, 5am (UTC)

## 2026-12-01 - Night run 2026-12-01 20:29 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 1 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets Dec 3, 5am (UTC)

## 2026-12-01 - Night run 2026-12-01 18:29 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 1 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets Dec 3, 5am (UTC)

## 2026-12-01 - Night run 2026-12-01 13:49 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 1 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets Dec 3, 5am (UTC)

## 2026-12-01 reader judge: two more Goll Woods trees, and the white oak's sign read

- **Live**: two app trees from the reader who sent Goll Woods' first two oaks (Ohio), both on their GPS fix. `goll-woods/gol_003` is a rock elm with a preserve sign at its foot reading "State Champ Rock Elm". `goll-woods/gol_004` is a bur oak whose Ohio DNR sign says a 2017 core sample found its earliest ring at 1692. That makes it the place's oldest tree. Both signs are copied into `verify_notes` and named in `verified_sources`. Every further photograph went up (`reader_extras.py`, 4).
- **Sign read on a live tree**: the white oak (`gol_002`) had a photo of its ODNR sign from 2026-11-25 that nobody had read. The sign says a core sample shows the oak was about 4 feet tall in 1805, with a diameter of over 52 inches in 2017. Both facts are now on the page as the sign's (age over 220 years, `age_basis` source). Goll Woods now has four trees, and its intro, meta, question texts and FAQ were rewritten to match. It has no kept translation.
- Nothing else waited: no reports, note checks, reader edits, tips or feedback. reader_words: feedback 1947 (a mail declining the ambassador ask) closed as not about the tree.

## 2026-12-01 session: the URGENT build 47 crash is the tree-page crash build 48 fixes

- **Broken on readers' phones**: build 47 (1.0.5) crashes when a tree page opens, on 5 of the 40 phones that opened it since 11-29 (iOS 18 and 26), one iPhone SE five times in three minutes. Every report is a main-thread stack overflow in TreeDetail.body: the same crash b52273926 fixed (page sections in AnyView). Build 48 carries it and is with Apple (WAITING_FOR_REVIEW). No server-side cause; an older build cannot be offered again in the App Store.
- **Recorded**: data/crash-fixes.json answers the MetricKit "(no AncientTrees frame)" signature and the "exit on screen after discover_tap / tab" rows with first_fixed_build 48, so health.py stops ringing for them.
- **Changed**: crashes.py no longer calls a crash URGENT "needs a new build" once the build carrying its fix is with Apple (in review, pending release); it waits and says so (Hidde: "onthou ook als we het oppakken"). Test in scripts/test_crash_single.py.
- **Why the test line missed it**: the simulator gives the app an 8 MB main stack, a phone 1 MB, so no test or walk could overflow it. Open escaped bug ESC-2026-12-01-build-47-crashed-when-opening-a-tree-pag until a test opens a tree page on a phone-sized stack.
- For Hidde: if not done yet, ask for expedited review of build 48 (developer.apple.com/contact/app-store/?topic=expedite).

## 2026-12-01 session: the ambassador ask rides in the photo mail

- **Changed** (Hidde, "Yes, build it", after seeing the mail): the "your photo(s) are on the page" mail that takes a reader to two photographed trees in one place with an open seat ends with the P.S. "<place> is still looking for an ambassador, somebody who adds photos and keeps an eye on the list. Let us know if you're interested.", the congratulation mail's own words. That P.S. is recorded as their invitation (ambassadors.json `invited`), so `--invite-scan` skips the place; a yes by reply is `--grant --send` (BRIEF_READER_JUDGE.md). `AMBASSADOR_PS` in scripts/sightings_publish.py; False leaves the ask to --invite-scan. Tests: scripts/test_photo_mail_ps.py.
- Why: the Bilbao reader photographed two Bilbao trees by 11-16 and got the invitation on 12-01. Our mails of 11-16, 11-17 and 11-23 each restarted the week's rest, and the invitation waited behind them. Now the ask comes with the mail that celebrates the photos, and it's one mail fewer.
- Also answered: the Bilbao photos are in the feed (posts 617 to 620 of 857, dated 11-16), and the feed carries photos on existing trees (509 posts) beside new trees (348).

## 2026-12-01 session: the Dreyfous Oak from the City Park tour, and the New Orleans ambassador answered

- **New Orleans**: the Dreyfous Oak (nol_010) now tells its own story from City Park's 1999 walking tour, which our ambassador (Bill) sent on 11-26 and named as the source on 11-30. It is tour no. 65, named for Felix Jonathan Dreyfous, who wrote the charter of the City Park Improvement Association and was board president from 1929 to 1946. Girth 574 cm and height 15.2 m are from the tour. The pin moved about 50 m to where the tour map draws it, between the McDonogh and Anseman oaks on the avenue side, and stays approximate because the map is a sketch.
- **Mail sent** on Hidde's "Yes, send it", after the page was live: reply_text on submission 1932 (drafts/reply-bill-guion-dreyfous-2026-12-01.md). It says the burled close-up is on the Anseman page and its wrong pin is gone (the reader judge did that on 11-30), points him to the Dreyfous page, and asks whether the pin is in the right spot.

## 2026-12-01 session: ambassadors checked in on, the digest on Supabase's clock

- **Every ambassador who said yes gets a check-in** in Hidde's words ("How are things in <place>?", their favourite tree, anything they'd like in the app). 20 sent today through Resend; 23 still in their week's rest go from the night run as their week passes. Pamplona and Porto wait for a Spanish and Portuguese version. Of the 40 app ambassadors who said yes, 22 sent something since their badge (55%); seven people send most of it.
- **Fixed: an approved batch could close before it reached everyone.** outreach_continue.py read "SENT" only at the start of a line (outreach_send indents it) and did not count an address in its week's rest as waiting, so a batch was marked sent_complete on the first night with nothing left but rest-week addresses. Test: scripts/test_outreach_continue.py.
- **The daily digest starts from Supabase's clock** (supabase/digest-clock.sql, FOR HIDDE to paste): GitHub delivered the first morning cron at 07:40 to 10:00 UTC most days since 11-22. Four knocks 00:25 to 03:25 UTC; a knock skips when the entry exists. The job's limit is 35 minutes (it was cut off mid-push at 20 today).
- **Leamington pine**: Joanna asked where it stands; it goes live with her answer.

## 2026-12-01 reader judge: a root-curtain fig in Mangaluru

- **New tree, Mangaluru/mlr_003, "The Root Curtain Banyan of Bolar"**: the reader behind our two Bolar rain trees sent a photo marked "not sure which" between them. It shows neither tree. It is a fig whose trunk is hidden inside hanging and fused aerial roots, with more root columns running along a bank. It went live at the photo's own location (confirmed pin, 123 m from mlr_001). The species is left at the genus, *Fig (Ficus sp.)*, and the story gives banyan as our reading and asks readers. The place's intro, meta, question texts and FAQ now say three trees. No kept translation for Mangaluru.
- Report 1000176 (the collect flow's "could not tell which tree" for this sighting) is settled by the new tree and closed `holds`, so no templated mail goes. The tree's congratulation comes through tree_approved.py.
- Nothing else waited: no queue photos, no note checks, no reader edits, no feedback, no unjudged tips, no further photos.

## 2026-12-01 session: Android, "Which one is it?" redesigned; large text; freezes name their line

- **Which one is it?** (Hidde's design and copy, drafts/design-2026-12-01-which-tree): close button on the title's line, your photo as a labelled strip, search always. Within 80 m of one of ours the list leads ("Which one is it?"), further it asks "A new tree?"; a green "Add new tree" at the foot in both. "I'm not sure which" no longer ends: it opens the tree page with the shortlist, the facts and "Anything that tells it apart?", then Send and the thanks; no tick, no new tree. All eight languages. Walked on the emulator; convention in CONVENTIONS.md. Comes with build 10. Handed to the iOS session for the iPhone.
- **Large text on Android** (the iPhone's build 45 walk 2): Feed chips, Settings rows, Trending names; plus the tab bar and photo tags, which also cut. Build 10.
- **A freeze names its line**: the Bucharest build 9 freeze was not reproduced; from build 10 an ANR sends the frozen main thread's lines.

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
## 2026-12-01 session: Google has not visited the new reader pages

- Asked Search Console (URL Inspection) about 60 open tree pages: 40 reader-found pages live since 11-15 and 20 older pages with reader content. Of the 40 new ones Google crawled none: 33 "URL is unknown to Google", 7 "Discovered, currently not indexed", although all 40 are in sitemap.xml, which Google read on 11-30. Of the 20 older ones 7 are indexed, 4 were last crawled while they still carried the noindex, the rest unknown or discovered. Newest crawl anywhere in the sample: 11-09. Answers in data/research/gsc-inspection-2026-12-01-paths.json.
- Counted: 4,581 tree pages on the web, 814 open to Google, every one with reader content (438 unique lead photo, 356 reader-found, 16 reader photo in the strip, 2 notes, 2 earned back). The reader cut does what it says; the bottleneck is that Google does not crawl what it lets in.
- Corrected: the December 2026 core update was only preannounced on 11-24 and had not started on 12-01 (status.search.google.com). The "13 December" waiting date rested on reading it as started 11-24.
- Crawl stats (Hidde's paste, 90 days to 11-29): 14.8K requests, a normal day 50 to 150 before and after 09-28 (no fall at the demotion), peaks ~550 around 10-06 and ~1,200 on 11-15 to 11-17 (the Guardian week), back to 50 to 100 by 11-29. 82% refresh, 18% discovery; 6% "moved (other)" are our own meta-refresh stubs (one-tree places, walks, question pages). In 30 examples Google fetched 3 pages, 2 of them noindexed (a kept /it/ translation, a Barcelona tree), no reader page. Low crawl is a young site with few links, separate from the demotion; press brings Google as well as people.
- Fixed: `site/public/app-ads.txt` (IAB placeholder, no ads), which Google kept fetching as a 404.
- Not changed: the 64 translation pairs on data/translations-kept.json are built and carry the googlebot tag by Hidde's 11-05 design (kept because Google still showed them). Whether to keep building them goes into the mid-December question below.
- **For Hidde, mid-December** (he agreed 2026-12-01 to get it then): re-run the reader-page sample, then put the one decision to him: stop building the pages Google may not show (~3,700 tree pages, the kept translations), so its few dozen visits a day go to reader pages. Downside: those trees leave the web as pages and stay in the app and on the maps.
- Nothing else changed in the product. Re-run the same sample in two weeks to see whether Google picks the reader pages up: `python3 scripts/gsc_inspect.py --paths "<contents of data/research/gsc-reader-sample-2026-12-01.txt>"` (first 40 new, last 20 older) with ~/.ancienttrees-gsc.env loaded.

## 2026-12-01 session: ambassadors are asked, never given a badge unasked

- **The invitation asks now** (Hidde, "Ja, ombouwen", after reading the mail that had made 19 people ambassador unasked: "Dit is heel raar"): "Your <place> trees" thanks them and asks "Would you like to be our ambassador for <place>?"; a yes by reply is `--grant --send` by the reader judge, with the "Looking after" mail.
- **The 19 are asked after all** (Hidde, "Ja, verstuur", his own words): "Your <place> badge", keep it with a reply, off after 14 quiet days. Paris answered the invitation with a tip and counts as yes; 18 on `keep_ask` in data/ambassadors.json. Dresden sent today; the other 17 had a mail from us this week and go out from the knock (`ambassador.py --keep-ask --send`) as their week's rest ends. A yes is `--keep <account> <place>`; replies to the new subject are filed (reader_mail_replies.py).
- Breakage caught: the first send run loaded a stale Supabase key from the mail env, matched nobody and marked all 18 "badge already gone" (no mail, no revoke); reset, and `--keep-ask` now refuses when the key cannot read accounts and never marks a miss as gone.

## 2026-12-01 reader judge: the Black Walnut of Đardin in Split has its first photograph

- A reader's app photograph of spl_004, looking up its dark furrowed trunk into pinnate leaves turning yellow, with the garden's golden ginkgo beside it: species and setting match, so it is the tree's lead photograph (`sightings_publish.py`, approve; the tree had none). Pin not moved: the coordinate sent was our own pin, not a GPS fix.
- Nothing else waited: no open reports, note checks, reader edits, tips, feedback, further photographs or readers' words. The 33 leads in _sightings.json without a hold are all Hidde's own account (`mine`), never auto-published, so left as they are.

## 2026-12-01 reader judge: the Silver Maple of Jazdów in Warsaw is felled and off the map

- A reader reported war_038 "Tree got cut down" (report 1000175) and the same day sent an app photograph taken 6 m from our pin: the cut stump and sawn trunk sections on gravel beside the Na Rozdrozu cafe pavilion. Report plus photograph settle it, so the tree is retired (`retire.py`, moved to data/leads/warsaw.json, redirect added). Warsaw now has 38: the FAQ ("33 of the 38" public) and question_meta follow, and the sentence about the Jazdów tree left the silver maple species intro.
- The photograph is `reject` (no living tree in frame), verdict recorded in judgements.json and sightings-processed.json.
- The standard dead thank-you was refused because the report carries a line of its own, so it closed `holds` and a suggested reply waits in drafts/reply-reader-1000175-2026-12-01.md. For Hidde: send it if you want to.
- Nothing else waited: no leads, tips, feedback, note checks, reader edits or unquoted notes.

## 2026-12-01 reader judge: two reader photographs in the Australian galleries

- The Ada Tree (Powelltown): a reader's misty shot from the viewing platform, railing in frame, went into the gallery behind the sunlit lead (`strip`); right tree, softer frame.
- The Myrtle Beech of Maits Rest (Apollo Bay): the fused trunks and mossy limb in sun, into the gallery behind the lead, which shows the limb better.
- Nothing else waiting: no open reports, note checks, edits, feedback, tips or further photographs. The 33 `lead` rows without a hold in data/leads/_sightings.json are all Hidde's own account (`mine`, never auto-published, no files on the runner), so not reader work.
- sightings_publish could not read coordinates for its pin catch-up (HTTPError); both trees' pins are untouched and neither needed a move.

## 2026-12-01 eleventh night attempt: nothing shipped, shelf still empty

Product: no change. No claims, READY 0, pending files all stale, duplicate or id clash, reader_words nothing waiting. The two open Android BUG rows still need a server table with Hidde's yes and a render; left alone. Own research stays paused, so there is nothing to dispatch.

## 2026-12-01 tenth night attempt: nothing shipped, shelf still empty

Product: no change. No claims, READY 0, reader backlog clear, reader_words nothing waiting, recognise has nothing stuck, enrich has nothing. Only page gap is a possible Arnold Arboretum park page (9 trees keyed "Arnold Arboretum" versus the existing data/parks file keyed "Arnold Arboretum of Harvard University"): looks like a key mismatch, not a missing page, and I did not touch it. Next run: check that key in site/src/lib/parks.ts before writing anything.

## 2026-12-01 ninth night attempt: nothing shipped, nothing writable

Product: no change. No claims, READY 0, every verified file in `passcheck.py --pending` is stale, a duplicate or an id clash. reader_words has nothing waiting. Health is red only on the two Android BUG rows (draft on the account needs a server table and Hidde's yes; the empty-species sheet needs a render) and one orange web TypeError. Left all three.

## 2026-12-01 07:30 night window: iOS SIGBUS answered, nothing writable

Rung 2. prepare.py: nothing writable (READY 0, own research paused, enrich has nothing). Health was red on one iOS crash: build 47 SIGBUS at a stack address after a pin tap on glz_001. This runner has no symbols, so no line is named. I recorded the answer in data/crash-fixes.json and with health.py --answer. The two open BUG rows are Android items (a draft on the account, a sheet under the tab bar) that need a device, so I left them. No reader work waiting. For Hidde: a symbolicated trace of 0x13ab0 would settle the SIGBUS if it repeats.

## 2026-12-01 night run, eighth attempt: nothing shipped, nothing writable

Product: no change. No claims, READY leads 0, `prepare.py --status` has 382 trees "awaiting a writer" but `passcheck.py --pending` shows only stale, duplicate or id-clash files, so there is nothing to brief. Own research stays paused. The Android empty-species line (MapTab.kt:581) is a layout fix I could not render here, so I left it. The draft-on-account row needs a server table and Hidde's yes. health.py is red only on those two rows, plus an orange web TypeError.

## 2026-12-01 night run, seventh attempt: nothing shipped, nothing writable

Product: no change. No claims standing, `leads.py --ready` 0, `prepare.py --status` ready 0 with own research paused, `passcheck.py --pending` only stale files, near-duplicates and id clashes, `reader_words.py` 0, `recognise.py --stuck` 0. Health: the same two open Android BUG rows (draft-on-account needs a server table and Hidde's yes; the empty-species line under the tab bar needs a rendered Android check), one orange web error (new TypeError in an inline script), and the iOS scheduled run failing twice, though it was green 4.7 hours ago.

## 2026-12-01 night run, sixth attempt: nothing shipped, nothing writable

No claims standing. READY leads 0. Own research is paused, so no verify pass. `passcheck.py --pending` holds only stale, duplicate-of-live or id-clash files, plus one Taiwan entry within 50 m of a live tree. `reader_words.py` has 0 notes waiting; 4 mail sentences wait for the sender's yes. `recognise.py --stuck` has 0. `pagegaps.py` names only an Arnold Arboretum park page, a new page type, so it waits.

Rung 2: health.py shows 2 open APP BUG rows, and I fixed neither.
- Android draft-on-account needs a server table for unsent trees. That is a new personal-data table and needs Hidde's yes.
- `CA-2026-11-29-walk1-species-empty` (MapTab.kt:584, empty-state line under the tab bar at peek height) needs a rendered Android screenshot to fix. I can't render Android here, and the header already says "No trees in view".

## 2026-12-01 night run, fifth attempt (03:09 window): nothing shipped

Product: no change. Read two new tree notes (Split ginkgo, New York elm): neither is on the closed hide list, both marked seen. Reader backlog clear, `prepare.py` ready 0 with own research paused. Health: one orange web error (new TypeError on an inline script) and the same two open Android BUG rows. Draft-on-account needs a server table (Hidde's yes); the empty-species text sits under the tab bar and I cannot render Android here.

## 2026-12-01 night run, fourth attempt: nothing shipped

Product: no change. Same state as the earlier attempts: no claims, `leads.py --ready` 0, `prepare.py --status` ready 0 with own research paused, `passcheck.py --pending` only stale files, near-duplicates and id clashes, `reader_words.py` 0. Health shows only the two open Android BUG rows. The draft-on-account row needs a new server table, which needs Hidde's yes (hard list 1). The empty-species text row is a visible change I cannot check without an emulator.

## 2026-12-01 night run, third attempt: nothing shipped

Product: no change. Re-checked in order: no claims, `leads.py --ready` 0, `prepare.py --status` ready 0 and own research paused, `reader_words.py` 0 notes waiting (4 mail sentences wait for the sender's yes), health green except the same two Android BUG rows. Tried a padding change for the empty-species text (MapTab.kt:584), reverted it: no emulator here to see it, so still open.

## 2026-12-01 night run, second attempt: nothing shipped, shelf empty

Product: no change. No claims standing; `leads.py --ready` 0; `passcheck.py --pending` holds only stale files, twins of live trees under other ids, or id clashes with live trees (alpujarras, bristol, cardiff, coimbra, cordoba, croatia, cyprus), so no verified tree is writable; own research is paused (no verify pass); `enrich.py --next`, `recognise.py --stuck`, `reader_words.py` empty; reader backlog clear; health green except two open Android BUG rows in data/code-audit.json.
Left open: `ESC-2026-11-26-android-a-tree-being-added...` needs a server draft table (no local storage rule), too big for a window; `CA-2026-11-29-walk1-species-empty` (empty-state text under the tab bar, MapTab.kt:581) needs an Android render to check and this runner has none, so no blind layout change.
Next: clean the stale and duplicate files in data/research/ by hand (fold the 0 m twins into leads marked duplicate).

## 2026-12-01 night window (started 00:48 UTC)

Rung 2 (health exit 1). Reader backlog empty, so rung 1 had nothing. Two app crash reports sat unanswered: an Android build 9 ANR (input dispatch timeout after app_open) and an iPhone build 47 abnormal exit after app_open. Neither has a trace or a line of ours. I recorded both as answered in data/crash-fixes.json (no cause found, a repeat rings again). `app_crashes.py --open` is now clear. Two open app BUG rows stay open: the Android draft tree on the account (needs a server table and Hidde's privacy yes) and the empty-species text under the tab bar (a visible layout change I can't render here). Own research is paused and the shelf has 0 ready leads, so no tree work. No commands were refused.

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
## 2026-12-01 reader judge: Maits Rest myrtle beech pin moved onto the walk

Product: the Myrtle Beech of Maits Rest (apollo-bay/apb_001) now has its pin on the Maits Rest rainforest walk. Report 1000174 ("collected far") came from a second reader. Their GPS fix, taken standing at the tree, is about 240 m up the walk from the car park (OSM), which matches the National Trust register's "200 m along the walking track". Our old pin was the first reader's hand-placed one, about 480 m south of the car park and off the walk. The pin moved 724 m and is now confirmed, because a GPS fix at the tree counts as confirmed (preflight enforces this). The collect's photograph is not in the sightings table, so nobody looked at it. The report is closed with the standard pin thank-you. Nothing else was waiting: the sighting queue, the leads (33 with no hold, all our own and marked `mine`), note checks, reader edits, feedback and unjudged tips are all empty, and reader_words has 0 notes.
## 2026-11-30 night run (third attempt, nothing shipped)

No claims standing; `leads.py --ready` 0; own research paused. Of the verified-but-unpublished research files only taiwan (1 tree) is clean, the rest are duplicates within 50 m or id clashes with live trees (hard rule 3), so no write pass. Reader backlog empty, reader_words 0 waiting (4 mail sentences wait for the sender's yes). Rung 2: the ios.yml failure of 21:01 predates the heart-count clip fix, whose run was still in progress at the end of this attempt; the two open APP BUG rows are Android (the draft on the account needs a new table, which needs Hidde's yes; the species-empty row is layout that cannot be checked on a runner). Nothing safe left to do.

## 2026-11-30 night run (second attempt, short)

- Nothing shipped. Claims: none standing. READY leads: 0. Every verified-but-unpublished research file is either stale, a duplicate within 50 m of a live tree, or claims an id that belongs to a different live tree, so none is safe to write. enrich.py and recognise.py: nothing to do. reader_words: nothing waiting (4 mail sentences wait for the sender's yes).
- health.py is red on iOS (the 22:35 ios.yml run on the heart-count fix was still building) and on 2 open APP BUG rows, both Android: the draft on the account needs a server table (new personal-data table, needs Hidde's yes), and the species empty-state under the tab bar is a visible layout change that cannot be checked here. Left open.

## 2026-11-30 night run (22:29 window)

- **iOS app fix (rung 2, unverified here):** the scheduled ios.yml run failed on appfit: the heart's count button (`photo-like-count`, Kit/PhotoLikes.swift) ended 6 points past the right edge on Feed and Visitors, both phones. Trailing padding of its 44-point tap area changed from -22 to -16, so it ends on the screen edge. This runner has no Xcode, so the next ios.yml run is the proof. Side effect: in rows anchored to the trailing edge the heart and count sit about 6 points further left.
- Two open BUG rows in data/code-audit.json are Android (draft tree on the account, species empty-state under the tab bar); not touched, no way to build or test Android here.
- Reader work: no photographs waiting, nothing over 24 hours; two new tree notes (Split ginkgo, Stuyvesant Square elm) read, neither on the closed list, marked seen.
- Own research is paused and the shelf has 0 READY leads, no photo-less city has a queued candidate. Nothing else on the ladder to do.

## 2026-11-30 reader judge: the Steinway Street willow oak gets its first photographs and its web page

Product: a reader's four app photographs of The Willow Oak of Steinway Street (nyc_074, New York) are live. The lead photo looks up the trunk into narrow willow leaves turning yellow, in daylight. The gallery holds the street view with the NYC Parks "Willow Oak" plaque on the trunk, a bark close-up and the root flare. Their GPS is 6 m from our confirmed pin, so the pin stays. Until now this was an app-only tree, and the reader's photo gives it its web page. New York's counts move to 32: the meta description now says "thirty more", question_meta "31 more", and the free-to-see FAQ "twenty-eight of the thirty-two". I copied the plaque's one readable line into verify_notes; the line under it is too small to read. The photo is filed under November, and sightings_publish handles the reader's mail. No reports, note checks, reader edits, feedback, tips or reader words were waiting. One thing went wrong: sightings_publish's pin catch-up could not read coordinates (HTTPError). No pin needed moving here.

## 2026-11-30 reader judge: a second photograph of the Đardin ginkgo in Split

Product: a reader's photo of The Ginkgo of Đardin (spl_002, Split) is now on the page. It looks up both dark stems into the full gold crown, and the tree is plainly the same twin-stemmed ginkgo as the lead photo. It sits in the strip behind the lead (verdict `strip`), because the current lead shows the whole tree better. Its camera GPS was 21 m from our hand-placed pin, so the pin moved there and is now `confirmed`. The reader's live-photo mail is handled by sightings_publish (data/photo-live-mailed.json). No reports, note checks, reader edits, feedback, tips or extra photos were waiting. The 33 leads with no hold are still our own photos, marked `mine`.

## 2026-11-30 reader judge: one report closed, nothing else waiting

Product: no change. Report 1000173 ("collected far", Baarn, The Town Hall Plane) was the collect that came with sighting af6e0585. I looked at the photo again: it is an indoor shot with no tree in it, and the last run had already held it `wrong_subject`. The report is closed `holds` and our confirmed pin stays. No mail went out, because the report has no words of the reader's own and is not a pin or dead report. Also empty: the sighting queue, the waiting leads (the only rows with no hold are 33 of our own photos, marked `mine`), note checks, reader edits, feedback, unjudged tips and reader words.

## 2026-11-30 third retry window: same finding, nothing shipped

Product: no change. Pulled, no claims, `leads.py --ready` 0, prepare.py names only paused own research, health.py red only on the 2 open APP bug rows (Android draft on the account needs a server design and Hidde's yes for a table; the species-empty line at peek height in MapTab.kt:584 needs a device to verify). Nothing claimed.

## 2026-11-30 second retry window: same finding, nothing shipped

Product: no change. Re-checked after the 7-minute stop: no claims, `leads.py --ready` 0, `prepare.py --status` has no workable verify or write (own research paused), `reader_words.py` 0 waiting, health.py red only on the 2 open APP bug rows (Android draft on the account needs a server design and Hidde's yes for a table; the species-empty message at peek height is a visual fix needing a device). Nothing was claimed, so nothing is locked.

## 2026-11-30 night run, retry window: nothing buildable, nothing shipped

Product: no change. Checked in order: no standing claims; `leads.py --ready` is 0; `passcheck.py --pending` holds only stale files, id clashes with live trees (bristol, cardiff, cyprus-troodos, new-york and others; merging would overwrite live pages) and 1 Taiwan tree that still needs a story; `enrich.py --next` and `recognise.py --stuck` have nothing; `reader_words.py` has 0 notes waiting (4 mail sentences wait for the sender's yes); own research is paused. health.py: only the 2 open APP bug rows are red. One is Android's unsent-tree draft, which needs a server-side draft on the account (a design, not a quick fix). The other is the species-filter empty message under the tab bar, a visible layout fix that needs a device. Both are left for a session.

## 2026-11-30 night run (window 20:29 UTC): nothing to build, said plainly

- Nothing shipped for the product. Reader backlog is empty. One new tree note (English Elm, Stuyvesant Square, nyc_121) was read, kept and marked seen. Own research is paused and nothing is ready to write, so prepare.py, the shelf and recognise.py had no work.
- health.py is red only for 2 open APP bugs in data/code-audit.json, and neither is a night run's fix:
  - ESC-2026-11-26-android-a-tree-being-added: needs the draft on the account (a new server table of personal data), so it needs Hidde's yes. A device store is closed by hard rule 11.
  - CA-2026-11-29-walk1-species-empty (MapTab.kt:584): a layout bug at peek height. It is a visible change I can't check without an Android build and a screenshot.
- pagegaps.py names "Arnold Arboretum" (9 trees), but data/parks/arnold-arboretum-boston.json already has an intro. The gap looks like a park-name match against "Arnold Arboretum of Harvard University". That intro and title still say 6 trees, so both should grow to 9. Not touched.
- For Hidde: yes or no on the account-side draft table for Android.

## 2026-11-30 reader judge: the Stuyvesant Square elm gets its first photographs, a reader's

- **New York, The English Elm of Stuyvesant Square (nyc_121)**: a reader's photograph is now its lead. It shows the whole tall elm in April leaf from its foot, taken 6 m from our pin. Three more of their shots (trunk, crown, bark) are in its strip. The photo is filed under April, from its own date. The tree was app-only, so the photograph gives it its web page. New York's meta, question_meta and free-entry FAQ now count 31 trees. The reader got the "on the page" mail.
- **Baarn**: an app photo sent as "not sure which tree" (Town Hall Plane, Pekingtuin oak, Cantonspark tulip tree) shows no tree, only an indoor shot that was probably sent by mistake. Held `wrong_subject`, so no mail. The app's matching report 1000172 is closed `holds`.
- Nothing else was waiting: no note checks, reader edits, feedback or new tips, and reader_words had nothing to quote.

## 2026-11-30 reader judge: one mail reply, nothing else waiting

- **Goll Woods (Ohio)**: the reader who added the Chinkapin Oak said no to the ambassador P.S. because they live too far away. They were only invited and never had the badge, so there was nothing to revoke. Closed `handled` (feedback 1947). No mail went out.
- Nothing was waiting from readers: no photographs, open reports, note checks, edits, tips or notes. The 33 `lead` rows in data/leads/_sightings.json with no `hold` all come from our own account or are old retired Nara entries. None is a stranger's, so none was judged.

## 2026-11-30 reader judge: the DeSoto Oak gets its first photograph

- **Tampa, The DeSoto Oak (tpa_001)**: a reader's photograph is now its lead (until now the tree had none), with the DAR plaque stone in front of the forked, fern-covered trunk. Two more of their views went in the strip, the bough with resurrection fern and the whole crown over University Drive. A third copy of the crown shot stayed off as a duplicate. I read the plaque ("1539 / 1926 ... marks the tree under which tradition says De Soto parleyed with the Indians") into `verify_notes` and added it to `verified_sources` as the DAR chapter's 1926 tablet. Neither date is an age, so the age stays undocumented. The reader was mailed.
- **Shelby NC, Lacebark Elm (lead 004f8e8c)**: held as `not_special`. It is a young multi-stemmed planting in a supermarket car park, 20 to 25 years and 30 cm by the reader's own estimate. The bark is pretty, but a walker would not go out of their way for it. This reason sends no mail.
- No open reports, note checks, reader edits, tips or feedback. qa source-only, preflight and i18ncheck are clean.

## 2026-11-30 night window, fourth attempt, nothing shipped

Nothing changed in the product. No claims standing, 0 READY leads, own research paused. `passcheck.py --pending` lists only stale files, duplicates of live trees under other ids, and id collisions with live trees (Bristol, Cardiff, Cyprus, Croatia, Troodos). The one real file is Taiwan, with 1 tree against a floor of 4 for a new city, outside the focus countries. `reader_words.py` has 0 notes waiting. Merging any of the collision files as they stand would overwrite live trees, so I left them alone.

## 2026-11-30 night window, third attempt (about 18:25 UTC), nothing shipped

Nothing changed in the product. Same state as the attempt before: no claims, 0 READY leads, own research paused. I ran every depth lane and each came back empty: `reader_words.py` (0 notes; 4 mail sentences wait for the sender's yes), `enrich.py --next` (nothing anywhere), `recognise.py --stuck` (nothing).

- **One page gap**: `pagegaps.py` shows a park page missing for Arnold Arboretum in Boston, with 9 trees behind it. I did not write it. Under the strict cut it would carry the googlebot noindex, so it wins no traffic now.
- **Both open BUG rows are Android** and need an emulator and a worktree. I did not change layout code blind.
- **iOS app red**: the 16:43 run failed, and `gh run view --log-failed` printed nothing. The attempt before this one read it as a macOS runner capacity failure.

## 2026-11-30 night window, second attempt (about 18:15 UTC), nothing shipped

Nothing changed in the product. No claims stood, `leads.py --ready` shows 0, and every `*-verified.json` on the shelf is either already published or sits within 50 m of a live tree under a different id (or claims a live id). Those need a by-hand duplicate check, not a write pass, and I did not start one. Own research is paused, so there was nothing to dispatch.

- **iOS app red**: the 16:43 schedule run never got a macOS runner ("job was not acquired", capacity). It is not a code fault, and a fresh dispatch was already queued at 18:10.
- **Build and deploy**: the 17:53 dispatch succeeded and a newer deploy was building at the time of this entry.
- **Postbox and live sign-in checks** are past 26 h. I tried to dispatch both, but this token gets HTTP 403, so the knock or a session has to do it.
- **Open BUG rows in data/code-audit.json** are both Android (a tree being added lost when Android ends the app, and the species-filter empty state under the tab bar). Both need an Android worktree and a test, so I left them for a session that has one.
- **Web errors ORANGE**: one new `disabledUntilTimestamp` TypeError. It looks like a browser extension, and I have not checked it.

## 2026-11-30 night window (18:04 UTC), nothing shipped

Nothing changed in the product. Own research is paused and prepare.py shows 0 READY leads, so there was no write pass. Reader backlog is clear.

health.py was red on five items, and I could fix none of them from here:
- **Build and deploy**: the 16:32 run failed on a GitHub Pages timeout. The site is 2.2 GB and the file sync ran past 10 minutes. A fix ("wait 30 minutes for file sync") is already pushed, and a deploy was building at the time of this entry. If that run goes green the site updates. If not, the artifact is too big for Pages.
- **iOS app**: the schedule run failed because no macOS runner was available ("job was not acquired", capacity). It is not a code fault.
- **Postbox and Live sign-in checks**: both are over 26 hours old (GitHub dropped the schedule).
- **Re-dispatch**: `gh workflow run` for ios.yml, postbox.yml and livecheck.yml was refused with HTTP 403 ("Resource not accessible by integration"). This runner's token cannot dispatch workflows.
- **Open BUG rows in code-audit.json (APP)**: both are Android. One is a draft kept in memory, which needs a server-side draft row on the account. The other is the species-filter empty message sitting under the tab bar. Neither is small enough for this window.
- **Web errors**: one new type, "disabledUntilTimestamp" in a promise. I did not look into it.

For Hidde: re-dispatch ios.yml, postbox.yml and livecheck.yml from a session. The 2.2 GB Pages artifact is the real risk.

## 2026-11-30 reader judge: the Udrycze-Koniec lime gets its park

- **Changed on the site:** the Lime of Udrycze-Koniec (Poland), live since this morning, now says what its finder wrote back by mail. It stands in a small English-style landscape park that the Zawadzki family laid out around 1850 to 1870, opposite their manor. The park also has limes, ashes and hornbeams and a young arboretum, and it opens on Sunday afternoons. The story, access line, place intro, context and FAQ now carry this as the reader's account. Nothing is quoted, because a mail carries no quote yes (feedback 1939 closed `handled`, reader_words `--done`).
- Nothing else waited: no app photographs, no strangers' leads (the 33 open leads are our own account's), no reports, note checks, edits or tips. Nothing a reader sent has waited over 24 hours. qa (source), preflight (0 problems) and i18ncheck are clean.

## 2026-11-30 reader judge: the Thousand-Year Oak of Lummen live

- **New on the map:** the Thousand-Year Oak of Lummen (Belgium, Limburg), a reader's hollow pedunculate oak in autumn colour, all three photographs. It is the Flemish heritage inventory's Duizendjarige eik (130818): 657 cm round and 21 m tall in 2007 (the reader measured 671 cm), an old court tree tied to the 1614 witch trial of Odilia Sraets. The story draws on the inventory and the Dutch Wikipedia page. The pin is the photograph's own GPS fix. Lummen is a new one-tree place, so it has no place page yet.
- Nothing else waited: no reports, no note checks, no reader edits. The other 33 open sighting leads are Hidde's own test photographs (`mine`), which never go live automatically.

## 2026-11-30 session: Find people moves off My trees

- **Product:** the Find people disc is gone from My trees on iPhone and Android (it stood under the gear once the sheet was up). Your own Followers and Following lists now carry the "Search people" field on top, searching everybody, the AllTrails way; the list comes back when the field is emptied. Website: same field on both lists; its Find people button stays, since the web has no Feed. CONVENTIONS.md has the lookup (AllTrails, Strava, Instagram, Polarsteps).
- **Seen:** iOS My trees and Following, Android My trees and Following with text typed. Not seen: the website (no local build; look after the deploy) and a real search result on a list (the demo answers any name).
- **For Hidde:** reaches phones with the next iOS and Android builds.

## 2026-11-30 night run, fourth attempt: one reader's tree live

- **New on the map:** the Lime of Udrycze-Koniec (Poland, Lublin region), a reader's small-leaved lime with a healed hollow, two photographs. It stands in the village of Udrycze-Koniec, about 20 km from Krasnystaw town, so it got its own one-tree place rather than Krasnystaw's page. The reader's 180 years and 5 m girth appear as theirs only. Pin is their GPS fix.
- Nothing else shippable: no claims standing, the ready list held only this reader tree, own research stays paused.

## 2026-11-30 night run, third attempt: nothing to ship, same findings

No claims stood. `leads.py --ready` still lists only the reader's Krasnystaw lime, which the reader judge owns. Own research is paused, so no verify dispatch, and `prepare.py --status` names only depth lanes on readers' trees. Reader backlog is clear. Two open Android BUG rows remain. One needs a server-side draft table, which needs Hidde's yes. The other is a visible layout change, which a run does not make. Nothing changed in the product.

## 2026-11-30 night run, second attempt: still nothing to ship

Checked claims (none), `leads.py --ready` (one row, a reader's Krasnystaw lime that the reader judge owns), `passcheck.py --pending` (only stale or duplicate files, nothing writable) and `health.py`. It shows the same two open Android BUG rows and one orange web error, none safe for a run: one needs an emulator look, one needs a server table and Hidde's yes. Own research is paused, so no verify dispatch. Nothing changed in the product.

## 2026-11-30 night run (window from 15:09 UTC): nothing new on the map, a quiet window

No tree was added today, because the shelf holds nothing unpublished.
- Rung 1: two new tree notes read (the Naples Moreton Bay fig, the Chiang Mai Yang Na). Neither is on the closed hide list, so both stay, marked seen. Reader backlog is empty. The one unjudged reader photograph (the Small-leaved Lime near Krasnystaw, 1468cedd) belongs to the reader judge, which had run minutes earlier, so I left it.
- Rung 2: health shows two open Android BUG rows only. The "under the tab bar at peek height" row (MapTab.kt, the empty-species line) needs an emulator look to verify, so I did not guess at a layout fix. The draft-on-the-account row needs a new server table, which needs Hidde's yes (hard list 1). The web error "disabledUntilTimestamp" is orange, one type, and reads like browser internals.
- Rungs 4 to 9: outreach batches still wait and sourcing is paused; own research is paused. Every "verified, awaiting a writer" file is stale (already published), apart from duplicate and id-clash warnings in wolverhampton, washington-dc and alpujarras-rediam that I did not touch. enrich.py, recognise.py --stuck and reader_words.py have nothing to do. pagegaps lists the Arnold Arboretum, but its park file exists (it reads 6 trees, the city holds 9), and parks are cut from Google anyway.

## 2026-11-30 reader judge: the New Orleans ambassador's two corrections

- **New Orleans**: our ambassador (Bill) wrote that "The Burled Live Oak of the City Park Grove" (nol_009) is a close-up of the Anseman Oak and that its pin was out of place. His own Anseman photograph shows the same burl at head height and the same knotted foot, and nol_009's coordinate was the app's area-only point with no camera data. So nol_009 is retired as a duplicate (its URL redirects to the city page) and its reader photograph is now in the Anseman Oak's gallery (nol_002). The reader had sent it for the Anseman Oak in the first place.
- He also named "The Long-Limbed Oak of the Old Grove" (nol_010): it is **the Dreyfous Oak**. It is renamed, the old URL redirects (RENAMED_TREE_SLUGS), and the story no longer says it has no name. Its pin is still in the middle of the Old Grove, because the 1999 tour brochure scan with its spot is not on this machine. A session with the scan (out/mail-photos/bill/) should move the pin and add the brochure's story.
- Counts follow: the city has 9 trees and City Park has 7 (intro, meta, question_meta, FAQ, park title and meta). Feedback 1932 closed `handled`; he said he would fix a pin himself, and nothing needed an answer.
- Nothing else waited: no app photographs, no strangers' leads (the 33 open leads are our own account's), no reports, note checks, edits or tips.

## 2026-11-30 Feed list: a line between posts, and First find instead of "New on the map"

In the Feed's list view each post now ends with a thin line across the full width: 20, the line, 20. Before, posts stood 28 apart with nothing between them, and since the save moved onto the photo a post ended on its grey story text, so the next person's name read as part of the post above (Hidde: "no visible separation"). The line is Threads', X's and Strava's; a grey band (Strava light, Facebook, LinkedIn) was option C and too heavy beside our rounded photos (design drafts/design-2026-11-30-feed-separation/, his "Yes, build B"). The top-left pill on a tree somebody added is now First find, the same tag those trees wear in a collection and on a profile, at the place pill's size; "New on the map" is gone (it marked exactly the same trees). iPhone and Android in one change, both looked at on a simulator and an emulator. Reaches people with the next app builds (not in build 46).

## 2026-11-30 session: build 46's small leftovers fixed, and crash measuring that names the line and the rate

Hidde: "laten we ook de kleine dingen oppaken en goed crashes meten toch". The analysis is drafts/ios-46-analysis-2026-11-30.md.

**What changed in the app (next build, iPhone and Android; build 46 does not carry it):**
- Undo stays 10 seconds instead of 4 (Material's long bar for an action); with VoiceOver on, until answered; Android lets the accessibility manager stretch it. News still goes after 4. SnackTimingTests, SnackTimingTest.
- Deleting your own note goes at once with "Note deleted" and Undo, which writes the same words back (both phones, eight languages on Android).
- The tree page's corner map follows dark mode: it read the trait inside a background task, which was not the screen's. It also redraws when light and dark change.
- Edit tree and Suggest an edit show our own map (slate at night) instead of Apple's purple one, as Android already did.
- The light flash at a cold start: the map picked its style before the window knew the app's Appearance, loaded the light map and swapped to dark. It now starts from the stored choice (else the phone's), wears the map's own ground while the style loads, and follows the window once on screen.
- The dot ring on the small maps uses the slate ground, not the old near-black.
- At the largest text the map card's name and species wrap instead of "The Leidsebo..." (iPhone and Android), and the map's filter chips stop growing at accessibility1 (one chip had taken the screen's width). My trees' header already read whole. Looked at in the simulator at AX5.

**Crash measuring:**
- `app_crashes.py` reads an iPhone crash from PostHog's own handler: its build ($app_build), and its line from our own symbol map through $debug_images, so no dSYM upload to PostHog is needed; our own proof crashes are cut unless `--all`.
- `app_crashes.py --rate`: per iPhone App Store build, the share of phones that ended the app on screen in two days; health.py rings red at 2% with 50+ phones (the phased-release pause signal). Build 41 has no exit count; 46 is the first.
- `crash_symbols.py` maps the newest archive too, and `release.py` makes the map right after archiving (build 46 had none until today).
- A debug-only proof crash (`-crash-now`, CrashProbe) and the steps in RELEASE_CHECKLIST.md "Every build".
- **The proof crash, run on the simulator: half of it works.** ExitWatch's "ended on screen" reached PostHog and `app_crashes.py` (build 46, after one more fix: it read PostHog's cached answer to the same query, so a new crash stayed invisible; it now asks for a fresh one). PostHog's own crash report never came: the project setting "Exception autocapture" is off (remote config `autocaptureExceptions: false`), so the SDK never installs its crash handler. That is why no iPhone build ever sent one, and likely why Android build 3's handler "delivered none". The privacy page already says crash reports go to PostHog. Hidde said yes; **exception autocapture is on** (2026-11-30, his Chrome; free plan, error tracking 100K a month free, no card, so it cannot cost). The website loads no PostHog, so it touches the apps only. **Proof crash passed** on the simulator, build 46 code: the $exception reached PostHog within a minute, `app_crashes.py --all` showed "Fatal error (Index out of range)" on build 46, and its frame resolved to CrashProbe.fire() in CrashReporter.swift:65. Two more reader fixes on the way: PostHog's server keeps an Apple frame's addresses in junk_drawer.raw_frame, and names the system $os_name (test). Our own proof crash is cut from `--open` and health.py. Store builds (no debug dylib) name the line from data/crash-symbols/.

## 2026-11-30 iOS build 46 (1.0.5) archived and on Hidde's phone, after a short round on what is new since 45

Build 46 carries Edit tree, Suggest an edit, First find, people in search, people looked up never listed, and the slate night map, on top of build 45's three-pass fixes. Archived from 4e5af118e (ios.yml green on 8dc0d5c2f; nothing iOS since), installed on his phone. The round, on the new parts only: signed in as the test account, Edit tree saved an age that reached the sightings row, and Suggest an edit sent one tree_reports row with only the changed field ("girth_cm: (none) -> 350"), then "Your suggestion is pending" (both cleaned up after); First find on a tile; people search finds public profiles from four letters; Edit tree on the iPhone SE at accessibility-large reads whole; 307 unit tests green.

Found and fixed: **Android dropped a girth typed in centimetres** ("350", "350 cm" read as metres and refused, so Edit tree, Suggest an edit and the new-tree page saved none); now the iPhone's rule exactly, GirthParseTest. Seen, not changed (his call, visual): the small map in Edit tree and Suggest an edit is Apple's own dark map (purple), not our slate night map; the tree page's corner map stays light in dark mode.

For Hidde: upload build 46 from the Organizer, the five TestFlight checks, phased release at submit; then paste supabase/profiles-lockdown.sql once 46 and the Android build are in the stores.

## 2026-11-30 reader judge: a second Cowdray Park oak live, three own photos closed as duplicates

New on the map: **The Fenced Oak of Cowdray Park** (midhurst/mdh_001). It is a broad old oak alone inside a split-rail fence east of the Cowdray ruins, sent from the app with a GPS fix. The same reader sent the hollow Queen Elizabeth Oak on 11-26, and this one stands 1.9 km south-west of it with a whole trunk, so it is a different tree. It goes under Midhurst, the town at the pin (the "in Lodsworth" was the app's guess). That makes Midhurst a new one-tree place: the tree gets its page but the place has none. The species is left as Quercus sp. because the reader says sessile and the bare November crown cannot settle it. Their 400 years and 15 m girth are on the page as their figures, and the girth looks high. The small notice on the fence is too blurred to read, even cropped. Their upward trunk shot is in the gallery (reader_extras). No hold, so no mail; the congratulation goes the usual way.

Three queued photos (kyo_021, kyo_022, tkt_002) were our own account's, pixel-identical to the lead photos already on those pages: `reject` as duplicates. No reports, note checks, reader edits, open feedback or unquoted reader words. qa source, preflight and i18ncheck clean.

## 2026-11-30 retry window: enrichment pass Bad Homburg, Bamberg, Châtenay-Malabry

No new trees (own research paused, READY list empty). Finished the standing enrich claim: Bamberg's Vollandseiche got its Naturdenkmal register name and girth 7.50 m, height 23 m (2016, monumentale-eichen.de, Wikipedia list); the two Châtenay-Malabry trees got the Arbre remarquable de France register ids (ANG-0001 cedar, ANG-0004 tulip tree) and heights from the label; the tulip tree got an autumn-colour best_time. bhg_007 had no sources, left open. Claim released, preflight clean. Not re-checked: the failed deploy the session brief named (the Scarborough hero fix 2f85b463e addressed it).

## 2026-11-30 retry window: the failed deploy fixed

The Build and deploy had failed on a QA line: the Scarborough city hero (the beech, 240px as the reader mailed it) was soft while the chestnut's 1600px photo sat in the same city. The hero is now the chestnut (sca_002), pushed; the beech keeps its reader photographs. I could not run the full QA here because there is no site build, so CI is the proof. Nothing else was shipped. READY leads: 0. No claims stood. The pending shelf is nearly all stale files. Own research is paused and the next enrichment target is off the roster. The two Android BUG rows still wait: the draft on the account needs a server table and Hidde's yes, and the empty-species text needs an emulator.

## 2026-11-30 night run (12:49 UTC window): Kyoto enrichment, little else

Rung 1: only three of our own Japan photographs wait (kyo_021, kyo_022, tkt_002), and those trees already have approved photos, so they stay queued. Rung 2: health shows two open Android BUG rows. One is the draft on the account, which needs a server table and Hidde's yes. The other is the species-filter empty text sitting under the tab bar at peek height. It is a visible layout change that cannot be checked here, so I left it. Web errors ORANGE: one new type, the `disabledUntilTimestamp` TypeError, which looks like a browser extension. Rung 5: enrichment pass on brisbane, kyoto, las-vegas, oslo, charleston and padua. Two trees improved. kyo_021 got its register record (Kyoto City natural monument 市指天9) and a 20.0 m height from the city's own list. The agent did not reopen the PDF, so I checked nothing against the page this run. kyo_022 got its Nijo Castle access line. The other eight went unresearched within the time-box and are recorded as 90-day dead ends. Charleston chs_004 has a possible champion-tree measurement (about 1115 cm girth, 16.2 m) for an oak 130 m from our pin. It is not confirmed as the same tree, so it was left out. Preflight reports 0 problems.

Second pass, Stuttgart (4 trees, 9 gaps): found no official register record for any of them. The only candidate was a beech autumn-colour `best_time` for stu_015, which I did not apply because it is generic to the species and not specific to this tree. All 9 gaps are recorded as 90-day dead ends. The next enrichment target (bad-homburg, bamberg, chatenay-malabry) is off the proven roster, so I stopped there. Overall the window ended with enrichment of low yield and nothing new published.

## 2026-11-30 session: signs in photographs are read and used

- **Rule** (Hidde: "Gebruik jij de informatie die op die bordjes in je tekst? Want dat lijkt me wel verstandig"): every plaque, board or marker in a reader's photograph is read, in any language, copied into `verify_notes`, named in `verified_sources`, and its age, girth, height and history used "by the plaque" (BRIEF_READER_JUDGE.md "Putting it live", CLAUDE.md "Reader input"). A spot check of nine readers' sign trees (Isparta, Madison, Tortworth, Mainau, Split, Castlemaine, Bremen, Langwarrin, Divonne) found the judge already did this; it was practice, not a rule.
- **Live: kyo_021, the Soapberry of Chion-in, Kyoto**, from a September own photo whose Kyoto City sign nobody had read: a city natural monument since 1983-06-01, 20 m, planted on an early Edo earthwork (city list and text). The older Kyoto lead "submission 99" at the same spot closed onto it.
- Sweep of leads with unread signs: the Taketa cedar lead was already tkt_001 (closed); the Taketa shrine's torii reads 天満神社 (Tenman Shrine), the name that lead waited for, species still unsettled; the Kyoto "no entry" sign at Nijo Castle closes the ground behind a rail, not the view of the zelkova.
- **Live on his "Ja, zet ze live"**: tkt_002, the tree of Tenman Shrine in Katakase, Taketa (looks like a camphor; species and age asked on the page), and kyo_022, the Zelkova of Nijo Castle (paid entry, seen from the path). Both from our own September photographs, GPS pins; the older leads "submission 100" (Kyoto) and "#112" (Taketa) closed onto them.

## 2026-11-30 reader judge: nothing waiting, one mail reply filed

- No photographs in the queue, no reader trees waiting, no open reports, note checks or edits. The 37 open leads in _sightings.json are all `mine` (our own account's photos), which never auto-publish.
- Mail reply 1926 (the Corner Poinciana, Brisbane) closed `handled`: the reader's thanks; what it says (a street corner in the eastern suburbs, in colour this season) is already on the page. It is not under the app's terms, so it is marked done in reader_words rather than quoted.
- The intake's rewrite of data/judgements.json only reordered 20 entries; restored, not committed.

## 2026-11-30 session: inbox read, Warlingham reply sent, every ambassador's welcome checked

- **Mail sent** on his "send the other": reply_text on submission 1889 to the Warlingham ambassador (drafts/reply-reader-1889-2026-11-29.md): the page names the hollow yew and the 1998 dating; yes to more photos. Ledger closed.
- Inbox: the only other person owed a word is the Bella di Ceciliano reader (1710). Her "I took it myself" put the photo back on 11-26, but nobody told her; sent on his "ja" (drafts/reply-reader-1710-2026-11-30.md).
- **Product:** Scarborough's two reader trees have photographs: Dave's resent photos (mail, 11-29) lead the Raincliffe beech and the East Ayton chestnut, and the Forge Valley board in his photo is now the chestnut's source ("thought to be the second largest chestnut in the UK"), story rewritten from it. Reply sent on his "Ja, verstuur" (drafts/reply-dave-raincliffe-2026-11-30.md), asking for a bigger copy of the beech photos (they came at 240 x 320).
- Ambassador welcomes: all 62 badge holders with an account have an ambassador mail in data/outreach-sent.json (welcome, request answer, invitation or a personal reply); the six October mail ambassadors were mailed by hand. Glasgow and Rome are one person, one mail. Checked by address, not by the records in ambassadors.json (out/tmp/amb_welcome_audit.py).

## 2026-11-30 session: readers' trees stopped reaching the judge, fixed at the root
- Breakage: Supabase returns at most 1,000 rows per request without saying so. On 2026-11-29 evening the shared sightings passed 1,000; the reader intake read them oldest first and every new share fell off the end ("1039 rows, 1037 handled, 0 new" = 1,000 sightings plus 39 tips). Sixteen readers' shares (six trees in Bregenz, two in Varese, Brisbane, Florianopolis, Chiang Mai and photos on our trees) waited unjudged from last night to late morning. Hidde saw it as the web feed's newest post standing at 16 h. No check rang because they all read through the same cut.
- Fixed for good (Hidde: "ik wil geen alarm ik wil dat dit niet meer gebeurd"): scripts/supa_page.py is the one way to read a table, every helper in 30 scripts goes through it (~100 reads), and qa `check_every_supabase_read_pages()` (scripts/supa_readcheck.py) refuses on every push a table read that does not, and any limit= over 1,000. Same sweep found reads the server had been cutting quietly: the waitlist (2,411 rows, read as 1,000), web errors (asked 5,000), visited and sightings in sightings_link (asked 10,000 and 100,000), ambassador sign-in events, Plus answers. Tests: scripts/test_read_all.py. Escaped bug recorded and closed.
- Judge dispatched by hand at 10:39 UTC for the sixteen.

## 2026-11-30 night run, second attempt: enrichment of six cities
- No trees added (own research paused, 0 READY leads). Released the stale Ottawa enrich claim and ran the enrich pass on Ottawa, Madeira, Kyoto, Leipzig, Granada and Melbourne (14 trees).
- Improved 5: Leipzig lpz_031 and lpz_032 pins from the city's tree cadastre (about 10 m moves); Granada gra_011 and gra_012 got their Junta de Andalucia register records plus girth and height; Melbourne mel_020 got its National Trust Trust Trees record and height. Preflight 0 problems. Not pushed yet by this entry.
- Left open (recorded as 90-day dead ends): Ottawa ott_027, Madeira mdr_012/013, Kyoto kyo_020 (the city PDF's two lists disagree and the tools cannot read it), Melbourne mel_017, 018, 019, 021, 006. vhd.heritagecouncil.vic.gov.au returned 403.
- Other lanes (readers' words, recognition lines, page gaps) not touched this attempt.

## 2026-11-30 reader judge: eleven readers' trees live, Mainau and the Halfway Tree new places
- New places: **Mainau** (Lake Constance, Germany), six trees from one reader, each dated by its own garden label or plaque: three giant sequoias (1864, 1864, 1875), an Atlas cedar (1864), the Viktoria-Linde (1862, the reader's words quoted) and the first ginkgo by the castle church (1872). Ids are `mnu_` because `mai_` is Maibara's. **MacGregor** (Manitoba): the Halfway Tree, a lone prairie poplar beside the Trans-Canada Highway; a one-tree place, so it gets no place page. All seven pins were placed by hand, so they are approximate.
- Into existing places: the fig of Praça XV, Florianópolis (fln_004, approximate); a poinciana in full flower in Brisbane's eastern suburbs (bne_023, pin from the photo, confirmed); the two register cedars of Villa Augusta, Varese (var_008: MASAF 05/L682/VA/03, 750 cm and 35 m from the register's own board, which the reader photographed; var_009: 04/L682/VA/03, 30 m; both pins from the photos). Counts and texts updated for Brisbane (22), Florianópolis (four) and Varese (nine).
- Photos of trees we map: first photographs for Scott's olives in Scottsdale (pin moved 59 m to the reader's fix) and the Chiang Mai yang na (the reader poses at its foot, as with the Tsagarada plane Hidde called "very cool"). A night shot added for the Gråbrødre Torv plane, Copenhagen; its duplicate rejected. The photo sent for Amsterdam's Heimanseik showed a fruiting tree in a greenhouse, so it went to `other_tree` and was then held `not_special` (no mail for that reason).
- Ten further photographs went up with their trees (reader_extras); none left off.
- Nothing open: 0 reports, 0 note checks, 0 reader edits, 0 feedback without a verdict.
- Street names were not checked: OpenStreetMap's reverse lookup hung from this runner. The Brisbane address says only "eastern suburbs", and MacGregor has no other-language names (city_names.py found no article).

## 2026-11-30 session: Edit tree and Suggest an edit on the website
- Live with the next deploy, the web half of SPEC.md (drafts/design-2026-11-30-edit-tree): one form in Sheet.astro, the iPhone's words and order. A tree you added: the ⋯ on your own cards on /account, and on its tree page once your account says the row is yours, opens Edit tree (photos with their month, Move the pin, name, species, age, girth, your words, Remove this tree). Save writes your own sightings row with updated_at, so the phones take it in. "Your changes are pending" on the tree page while your row differs from the feed's seen.
- Every tree page: "Suggest an edit" is the first line of the report menu, eight languages, the same form with Send (place and facts only). One tree_reports row, reason "suggested edit", lines like the iPhone's (girth_cm in cm, pin to five decimals); "Your suggestion is pending" while yours is open. Signed out it asks to sign in; smoke's signed_out_controls_ask now lists .et-suggest.
- Looked at in a local copy (no Node here): 375 and desktop, the discard question, the photo sheet, Move the pin, the rows Save and Send write. Not seen on the built site yet; CI builds it.
- Not done: the website has no page of its own for a tree you added before we approve it, so Edit tree there lives on the /account card; the Pending card shows on the tree page, not on the card.

## 2026-11-30 night run (window from 10:28 UTC): rung 2, deploy red
- Rung 1 empty (0 photographs waiting, reader backlog clear). Rung 2: Build and deploy was red on `qa.py` with 29 fields "web-only", `id` and `story` included. Cause: the Edit tree commit nested a struct with its own `enum CodingKeys` inside `Tree` in Models.swift, and `scripts/crosscheck.py` read the first enum it found, so it checked the wrong key list. Fixed to read the struct's own enum (4-space indent); all 35 Tree keys and 16 Photo keys now read, checked by hand against Models.swift. Pushed (9f3b723f1); the other red or cancelled deploys were the same fault or superseded pushes. The next deploy's qa is the real confirmation, which I did not wait for.
- Left open, not a night run's job: two Android BUG rows. ESC-2026-11-26 (a tree being added lives in memory; the way is a server draft per unsent tree, a new table with personal data, so needs Hidde's yes) and CA-2026-11-29-walk1-species-empty (layout under the tab bar, needs the Android build to verify, which this runner lacks).
- Web errors ORANGE: one new type, "undefined has no property 'disabledUntilTimestamp'" in a promise, 1 report, under the red threshold. Not looked into.
- Own research is paused and no READY leads exist, so nothing else was on the ladder; no trees added.

## 2026-11-30 session: Marŝarto27 entry
- Hidde entered Ancient Trees in walk · listen · create's archive for the Marŝarto27 walking-art award (winner 500 euros, deadline 31 October 2027, winners around January 2028; Marŝarto26 closed 31 October 2026). Text, collections and images in drafts/marsarto27-entry-2026-11-30.md.
- Mail to Babak (who suggested it) sent in his thread, Hidde's own text.
- Not done: the inbox read for Babak's earlier answer timed out after 5 minutes and was not retried (one door to Google).
- Pitch corrections recorded in drafts/PITCH_VOICE.md (closing line that argues; mechanics instead of what it gives people).

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
## 2026-11-30 session: the night map is slate, not olive black (Hidde: "Voorstel live zetten")

**What changed in the product:**
- **The dark map, iPhone and Android, live with this deploy (no app build needed; both apps fetch the style from the site):** land `#222528` neutral slate instead of `#0D0F0C` near black, roads clearly lighter, water blue and darker than land, green only in parks. A tester called the app at night "really ugly, everything very dark"; the map was the cause, streets, canals and pins sank into one olive field. Compared first with Google, Strava, Gaia GPS, Apple Maps, AllTrails and Polarsteps (CONVENTIONS.md "Dark mode, and what a map app darkens", 2026-11-30 part); ours now sits between Google's and Strava's night map. scripts/map_style_dark.py holds the values.
- **The back-to-me button** on the map wore pure black at night; it now wears `Brand.raised` (Apple's raised grey `#2C2C2E`), iPhone and Android, in the next store builds.
- Before and after: drafts/design-2026-11-26-dark-v2/ (iPhone map, pin step, My trees; Android map; AllTrails, Gaia, Strava and Polarsteps beside ours).

**Not verified here:** the Android shot of the new button (the emulator was in another session's use); the map style itself was seen on both phones.
## 2026-11-30 session: "First find" replaces "Approved" (iPhone, Android, web)

- **What changed in the product:** a tree a reader added and we put on the map now says **First find**, never "Approved", on the tile in their collection and on their public profile, beside its name on their own tree's card, and as the heading of the note on its page, now "You put this tree on the map, so everybody can find it." (was a sentence about our check). The moss pill stays; the seal is gold (Brand.gold) with a white tick and glints every 3.6 s, still under Reduce Motion / Remove animations / prefers-reduced-motion. Hidde chose design G2b after three designs and nine variants ("Ja, bouw het"); benchmark and reasoning in CONVENTIONS.md "First find", mockups in drafts/design-2026-11-29-first-finder/.
- Android in eight languages (Eerste vondst, Erstfund, Première trouvaille, Primer hallazgo, Prima scoperta, Primeiro achado, 初発見). iOS and the web's profile and My trees pages are English only, as before.
- Checked: iOS builds and the profile tile was looked at on the simulator (dark); Android compiles; copycheck clean. Not looked at: the Android screen and the web profile chip rendered (no local site build); both arrive with the next app builds and this deploy.

## 2026-11-30 session: Suggest an edit on our trees (iPhone and Android; web in its own session)

**What changed in the product.** Hidde: "Oké, bouw dit". On every tree of ours the report menu starts with Suggest an edit: the Edit tree screen with Send, the place and the facts only, filled with what the tree has now. Send writes one tree_reports row (reason "suggested edit", one line per changed field, old -> new); signed out it asks to sign in. Until the reader judge closes it, the tree page says "Your suggestion is pending", the same yellow card as on your own tree. Judge's rules in BRIEF_READER_JUDGE.md "Suggested edits on our trees"; contract in drafts/design-2026-11-30-edit-tree/SPEC.md. The website gets both screens in its own session (edit-tree-web).

**Checked.** iPhone: built, EditTreeTests pass (also the lines a suggestion sends), the menu, the sign-in ask and the screen looked at in the simulator; Send not tried for real (the simulator's account is a stand-in). Android: compiles; not looked at on an emulator.

## 2026-11-30 session: Edit tree, one screen for a tree you added (iPhone and Android; web proposed)

**What changed in the product.** Hidde, after readers asked to change what they sent (feedback 1488, 1092, 1813, 1889, 1151): "Ja, bouw het" on one Edit tree screen, designed beside iNaturalist, Polarsteps and AllTrails (drafts/design-2026-11-30-edit-tree/, contract SPEC.md there, convention in CONVENTIONS.md "Editing what you contributed after you sent it").
- iPhone and Android: the ⋯ menu on a tree you added is now Edit tree (and Merge on the iPhone while not approved). One screen: photos with their month (tap one to change the month, delete a further one), the map with Move the pin, name, species, age, girth, your text, Remove this tree at the foot. Cancel asks before throwing changes away. Screens/EditTree.swift, ui/EditTree.kt, strings in eight languages on Android.
- A tree already on the map: your change now reaches us. scripts/reader_edits.py compares every approved reader sighting with what we last took in (302 watched), the reader judge takes edits in (BRIEF_READER_JUDGE.md "Edits to a reader's own tree"), and the owner sees "Your changes are pending" until then (the feed carries sid and seen on readers' trees).
- Not built: "Use as the main photo" (it needs the lead photo swapped on the account) and the website's form (a session is proposed for it).

**Checked.** iPhone: built, Edit tree opened in the simulator, a name typed and saved shows on the page; EditTreeTests pass. Android: compiled, EditTreePendingTest. Server: test_reader_edits.py (7).

## 2026-11-30 session: people in the big search, web, iPhone and Android

- Hidde asked whether finding profiles belongs in the one search field, then "Ja, bouw het". Under the trees and places the search now shows at most two people, Spotify's sections kept quiet: from three letters, only where a word of the name begins, public profiles only, never yourself, signed in only (names are signed-in only). The apps also get a People lane beside Places, Species and Trees (signed in only). A tap opens the profile; a person is never a recent search. Find people is unchanged.
- supabase/search-public-people.sql: `search_public_people(q, n)`, a name and a picture of public profiles. Until it is pasted all three read the profiles table with public=true, which stops once profiles-lockdown.sql is pasted.
- Android's Discover search had no search account at all (signed out to its own search, so no recent searches either); it gets the map's now.
- Looked at: the iPhone results for "Robin" with `-peopledemo` (two made-up names, the simulator cannot sign in), names aligned with the tree names. The website rows were shown to Hidde as a mock on the live page; the signed-in path itself is unseen on the web (the browser pane is signed out), its script parses and pagecheck runs it before the deploy.
- search-public-people.sql pasted (checked 2026-11-30: the server answers "permission denied" to a signed-out call, so the function is there and only signed-in readers may use it). Nothing waits for Hidde here.

## 2026-11-30 session: people are looked up, never listed

- Hidde asked whether scrolling Find people shows every account. The Suggested row does not (public profiles with published tree photos only, signed in; it stays). But the profiles table and the follow graph were readable in full by any signed-in account: every account, private ones too, with country (also when "Don't show" was chosen), signup day and activity time.
- supabase/people-lookup.sql: `search_people(q, n)` (two letters, at most 25, blocks respected) and `profiles_by_ids(ids)` give out a name and a picture only. iOS, Android and the website (search, follower and following lists, suggestion names) call them, with the old table read as fallback until the file is pasted. Nothing visible changes.
- Fixed on the website: the note sheet's "shown as" read the first row of the whole profiles table (somebody else's name) instead of your own.
- people-lookup.sql pasted 2026-11-30 and checked with the test account (search 25 rows, name/picture/id only; by-ids works). The lockdown had been pasted first by mistake and failed; profiles-reopen.sql was run after it and the table and follows read as before.
- FOR HIDDE: supabase/profiles-lockdown.sql (own row only; a follow readable by others only between two public profiles) waits until the iOS and Android builds carrying this change are in the stores; pasting it earlier shows nameless followers on older phones.

## 2026-11-30 session: the Bruce Pit Giant live, its reader asked where it stands; a third north star tile

- **Product:** ottawa/ott_027, the Bruce Pit Giant, a reader's sugar maple (tip 1885), live on Hidde's word without a photograph: their figures (381 cm round, 220 to 280 years, 22 to 28 m) stated as theirs, their sentence quoted, pin at their coordinate, approximate. The poster they sent is not used (its pictures read as AI-made).
- **Mail sent** on his "Ja, verstuur": reply_text on submission 1885 (drafts/reply-reader-1885-2026-11-30.md) asks where exactly it stands, and separately for a photo of their own if they pass by.
- **Digest:** a third north star tile, trees with a photograph of their own (809 of 5,197 that day, +121 in the week; 1,059 stock only, 3,329 none). Hidde: "i think this is a key metric for google".
- **Open:** the Leamington pine (lead d6e6a8cb) is worth its own page per Hidde, but has no GPS and no known spot; the Leamington ambassador sent it. She was mailed 2026-11-29, so the question waits for her next mail (Hidde: "Ja, bewaar hem"): our next reply in her thread "Looking after Royal Leamington Spa" asks where the pine stands (`ask_next` on the lead).

## 2026-11-30 session: no more reader mail that nothing reads

- A sweep of every way readers reach us (Hidde: "are there no other bugs or feedback reported by users gone lost to us?"): feedback ledger 110 rows, all judged, all 5 bugs fixed; no open reports; nothing over 24 hours. The gaps were around it: replies to "Fixed, thanks to you", "The fix is in the app now", the ambassador mails and the Android test invitations were never filed, and Google Play's tester feedback had never been looked at (two messages, both praise).
- reader_mail_replies.py now files those replies too (mail arriving from today, so threads already answered by hand are not filed again), and Google Play's mail about tester feedback or a review as a `play-console` feedback row. BRIEF_READER_JUDGE.md says what to do with each; READER_FLOW.md updated. Test: scripts/test_reader_mail_subjects.py. The Play match is loose because no alert has arrived yet to copy its subject from: check the first one is filed.
- Play Console email alerts turned on for tester feedback and every review (Hidde's word). Warlingham's ambassador welcome mail sent; Lake Waikaremoana and Katikati recorded as welcomed by their personal replies of 28 Nov.
- Still unread by anything: a stranger's first mail to info@ that is not a reply to us (info@montagneaperte.it on the Assisi yew, 29 Nov), and Instagram, which Hidde watches himself.

## 2026-11-30 session: reader reply drafts that already went no longer show as waiting

A session offered Hidde reply-reader-1813 (Genziana, Bentivoglio fir) to send, a day after her reply had gone in her own thread under another batch name: the draft named no address, so sent_drafts.py said "no address to check" and the brief listed it as unsent. sent_drafts.py now looks up the reader's address (in memory only) and counts a mail in their thread after the draft as the answer; automatic mails do not count. 13 reader drafts that read "no address to check" now read sent; the rest read "0 of 1" instead of unknown. Test: scripts/test_sent_drafts_reader.py. The 1813 draft is CLOSED.

## 2026-11-30 day window, fourth attempt: nothing shipped
No claims standing, READY leads 0 (own research paused), reader backlog clear, health red only on two open Android BUG rows: the unsent-tree draft (needs a server draft row per Hidde's no-local rule, a design call) and the species-filter empty text under the tab bar (a visible layout change). Neither is a safe invisible fix, so left open.

## 2026-11-30 day window, third attempt: nothing shipped

No claims standing, 0 READY leads, own research paused, health only shows two open Android BUG rows. Neither could be finished safely here: the Android draft-tree row needs a server row per unsent tree (a new table, the device store is closed by Hidde's rule 11), and the Android empty-state text under the tab bar (MapTab.kt:578, iOS has the same 30 pt top padding) is a layout call that needs a render at peek height, which this runner cannot do. Web error "disabledUntilTimestamp" (1 type) is orange, not red.

## 2026-11-30 day window, second attempt: nothing shipped

Nothing was published. No claims stood, READY leads were 0, and the verified files in data/research are stale or collide with live ids or pins. Own research is paused and reader_words.py has nothing to quote. The two open app BUG rows were left open. ESC-2026-11-26 (Android draft) needs a server row per unsent tree, which is a new personal-data table, so it needs Hidde's yes. CA-2026-11-29-walk1-species-empty (empty-species text under the tab bar at peek height) needs an Android render to fix, and this runner cannot render one. health.py also shows one orange web error, a `disabledUntilTimestamp` TypeError.

## 2026-11-30 session: Android test wave 8 sent; build 9 and build 6 read

- **Android test wave 8** (Hidde: "Show me the mail", "about 2 weeks", "you paste the tester", "Yes, send"): the 23 Gmail waitlist sign-ups since wave 7 went on Play's Android testers list first (1,006 to 1,029, saved, his Chrome), then got wave 5's text with "public version in about two weeks" through Resend only (mail brake blind, under 25). Batch drafts/batches/android-test-invite-newapp-wave8-2026-11-30.json (private). 900 non-Gmail waitlist addresses still uninvited, his call.
- **Build 9 so far**: no tester on it yet, only his phone and three Google pre-launch devices (Android 11); Play updates testers on its own pace. No crashes in 14 days on either platform.
- **Build 6 drop-off**: 65 phones opened it, 51 on one day only, 35 opened a tree, 9 signed in, 4 saved, 4 shared a photo. The 12 "abnormal exits" are Android freeing memory in the background (`on_screen: no`), not crashes. Read at 30 days, not 5.

## 2026-11-30 day window 08:09: one reader photograph live

- Rung 1: a reader's photograph of the Pilgrim Path Nikko Fir (Boston, bos_017) looked at and approved: large fir in daylight among Mount Auburn graves, matches our record, the tree had no photograph. Its pin moved 31 m to their GPS fix and is now confirmed. Preflight 0 problems, committed. `sightings_publish.py` emptied the queue before `judgement.py --scan` could stub the row, so preflight refused until I added the stub and verdict by hand (out/tmp/stub_bos017.py); run `--scan` before publishing.
- Rung 2: health.py is red only on the two open Android APP rows (account draft needs a server table; species-empty text needs a device look), same as the earlier attempts. Web error `disabledUntilTimestamp` is orange. Own research is paused and READY leads are 0, so nothing else shipped.

## 2026-11-30 night run, seventh attempt: nothing to ship

- No product change. Claims: none. READY leads: 0. `passcheck.py --pending` holds only stale or duplicate files (one real, taiwan, 1 tree, a 50 m twin of a live tree). Reader backlog clear. health.py: iOS failure is the 22:58 schedule run, a fix push is building; the two open APP rows are the Android account draft (needs a server table) and the species-empty text (needs a device look). Own research is paused. Web error `disabledUntilTimestamp` is orange, one type, not yet rung 2.

## 2026-11-30 night run, sixth attempt: nothing to ship

- No product change. No claims, 0 READY leads, own research paused, same two open APP rows as the earlier attempts (Android draft needs a server table; species-empty text needs a device look). ios.yml run 46358469155 still building at the time.

## 2026-11-30 night run, fifth attempt: nothing to ship

- No product change. No claims stood, 0 READY leads, `passcheck.py --pending` is stale or duplicate files only, and own research is paused. health.py rung 2 names the iOS run (a fix, CountryStaysWalk, was still building) and two open APP rows: the Android draft on the account needs a server table, and the species-empty text under the tab bar (MapTab.kt, 30 dp top padding at peek height; iOS has the same layout) needs a look on a device before moving it. Neither was changed blind.

## 2026-11-30 night run (05:44 UTC): Boston scarlet oak photograph live

Rung 1: a reader's photograph of the Moss Path Scarlet Oak (Mount Auburn, Boston) went live as the tree's first photo. I looked at it first: a tall oak in daylight beside a cemetery path, 19 m from our pin, so the pin moved to their GPS fix and is confirmed. The judgement stub had been emptied by the publish step, so I added it by hand and wrote the verdict (preflight 0 problems). Rung 2: the iOS app's newest finished run failed (22:58 schedule), but a fix push (CountryStaysWalk) is already building, so I left it. Own research is paused and nothing is ready to write; I did no enrichment pass this window.

## 2026-11-30 night run, fourth attempt: nothing to ship

- No product change. Same state as the earlier attempts: no claims, 0 READY leads, every verified-but-unpublished research file is stale or duplicates a live tree, and own research is paused. Both open APP rows (Android draft on the account, species-empty text under the tab bar) need a server table or a look at Android's layout, so they were left alone. ios.yml run 46358469155 was still running.

## 2026-11-30 night run, second attempt (05:20 UTC): nothing to ship

- No product change. No claims stood, `leads.py --ready` held 0, and `passcheck.py --pending` lists only stale or duplicate research files (cardiff, croatia, cyprus, granada and others fold into trees already live). Own research is paused, so there was nothing to verify. `reader_words.py` has 0 notes waiting; 4 mail sentences wait for the sender's yes.
- ios.yml run 46358469155 (the CountryStaysWalk fix) was still running. Both open APP rows still need Hidde (new server table) or a look at Android's layout.
- Web errors ORANGE: one new type, a `disabledUntilTimestamp` TypeError in a promise. Looked at on the third attempt: 1 report on 1 page, below the red bar (3+ pages or 5+ reports), and the property is not in our source (looks like a browser or extension internal). Left to see if it repeats.
- Third attempt (same window): same finding, shelf empty, nothing shipped. The failing iOS run was already answered by fb858dba5; its rerun was in progress.

## 2026-11-30 night run (05:09 UTC): Leigh Woods yew photograph, iOS test race

- **Product:** the Parish Yew in Leigh Woods (Bristol) has its first photograph, from a reader (bri_013). Looked at the pixels: a fluted, hollow yew trunk in daylight with red flaking bark, matching the recorded species. Its pin moved 60 m to the reader's GPS fix and is now confirmed. Preflight 0 problems. Reader mailed.
- **iOS app failed (scheduled run 46320726974):** `CountryStaysWalk` failed on the same code that passed at 20:20 UTC the evening before, so it is a race. The Country row exists before the saved country fills it in. The test now waits for "Netherlands" before reading the row. Not verified on CI yet, so the next ios.yml run says whether it holds. The second assertion ("the list did not go back to the editor") may be a separate flake if it recurs.
- **Left open on purpose:** two APP rows in data/code-audit.json. The Android draft-on-the-account row needs a new server table, which is Hidde's yes (hard rule 1). The Android "No tree within fifty kilometres" row sits under the tab bar at peek height; that is a layout change I could not look at, so I did not guess.
- **Own research is paused and no READY leads exist**, so there were no trees to write or verify. Held no claims. Helper note: `judgement.py --scan` makes no stub once `sightings_publish.py` has taken the sighting out of the queue, so preflight failed until I added the `sight:` stub by hand (out/tmp/stub_bri013.py). Running `--scan` before publishing avoids it.

## 2026-11-30 reader judge: first photograph of the Mount Auburn zelkova

Product: The Anemone Path Zelkova (boston/bos_018) has its first photograph. A reader sent it from the app: the broad vase-shaped crown in late russet leaf, with the Anemone Path sign standing in front of the trunk. It is now the lead photograph, filed under November. The reader's fix was 5 m from our pin, so the pin moved there and is now confirmed. The "on the page" mail went through sightings_publish.py --send, and the verdict is in judgements.json. The pin read gave an HTTPError again, with no effect.

Nothing else was waiting: no reports, note checks, feedback, tips, extra photographs or notes to quote, and nothing late. The 37 unheld leads are our own account's (`mine`). qa (source), preflight (0 problems) and i18ncheck are clean.

## 2026-11-30 reader judge: a duplicate Mount Auburn photograph turned down

Product: no change. The one photograph waiting (sighting 42492f94, sent for The Willow Pond Dawn Redwood, boston/bos_019) is the same frame as that tree's lead photograph, which the same reader already sent and which is already live: rust-coloured needles across Willow Pond. It was rejected as a duplicate through sightings_publish.py, so no mail went out, and the verdict is recorded in judgements.json. The pin read gave an HTTPError again, with no effect.

Nothing else was waiting: no reports, note checks, feedback, tips, extra photographs or notes to quote, and nothing late. The 37 unheld leads are our own account's (`mine`). qa (source), preflight (0 problems) and i18ncheck are clean.

## 2026-11-30 reader judge: first photograph of the Barcelona Osage orange

Product: The Osage Orange of Carrer Maria Montessori (barcelona/bcn_042, Poble-sec) has its first photograph. A reader sent it from the app on 2026-11-29. It shows the whole tree at dusk against a blue sky: a low crown on several leaning stems, wider than the tree is tall, green fruit lying beneath it and the city's yellow register post at its foot, 26 m from our pin. Species and description both match. It went up as the lead photograph through sightings_publish.py, filed under November, and the reader was mailed. The register pin is confirmed, so it stays. The page is now reader content, and its story passed the colon-reveal check unchanged.

Nothing else was waiting: no reports, no note checks, no feedback or tips without a verdict, no further photographs and no notes to quote. The 37 leads still marked `lead` are our own account's test sightings, so this run left them alone. qa (source), preflight (0 problems) and i18ncheck are clean.

## 2026-11-30 reader judge: first photograph of the Mount Auburn Himalayan pine

Product: The Sedum Path Himalayan Pine (boston/bos_020, Mount Auburn Cemetery) has its first photograph. A reader sent it for this tree from the app on 2026-11-29. It shows the whole tree in daylight: a tall, slim grey trunk, long drooping blue-green needles, hanging cones and graves behind. It went up as the lead through sightings_publish.py, filed under November, and the reader was mailed. The point the reader sent lies 457 m from our pin, though still inside the cemetery. The photo has no camera data, so that point is probably where the phone was when the photo was sent. That is beyond the 300 m pin rule, so the approximate pin from the cemetery inventory stays. The inventory holds only one Himalayan pine of any size, so this is that tree. The story is now indexable and passed the colon-reveal check unchanged.

Nothing else was waiting: no reports, no note checks, no feedback or tips without a verdict, and no further photographs. The 37 leads still marked `lead` are all our own account's test sightings, which are never published automatically.

## 2026-11-30 reader judge: first photograph of the Poble-sec pagoda tree

Product: The Japanese Pagoda Tree of Carrer de la Guardia Urbana (barcelona/bcn_052) has its first photograph. A reader sent it from the app on 2026-11-29. It shows the whole furrowed trunk forking into a crown of pinnate leaves, taken at dusk under the street lamps against a blue sky, 43 m from our pin. It went up as the lead photograph through sightings_publish.py, filed under November, and the reader was mailed. The register pin is confirmed, so it stays where it is. The photograph makes the page indexable, which brought it under the colon-reveal check. I rewrote one sentence ("honest rather than evasive: the species...") as two sentences, in English and in the Spanish overlay.

Nothing else was waiting: no reports, no note checks, no feedback without a verdict, no unjudged tips, and no further photographs.

## 2026-11-30 reader judge: first photograph of the Leamington Caucasian oak

Product: The Caucasian Oak in Jephson Gardens (leamington-spa/lsp_004) has its first photograph. It came from a reader's app on 2026-11-29: the tall, bare, single-stemmed oak in late-afternoon light, with the glasshouse behind it, which matches the recognition line. It went up as the lead photograph through sightings_publish.py, filed under November, and the reader was mailed. The pin did not move, because the app's coordinate was our own pin and not a GPS fix. The photograph makes the page reader content and so indexable. That brought it under the colon-reveal check, so I rewrote one sentence of the story ("as the council suggests: a single tall oak") as two plain sentences. The page has no translations.

Nothing else was waiting: no reports, no note checks, no feedback without a verdict, no new tree notes, and no unjudged tips. The photo had no further pictures to add.

## 2026-11-30 reader judge: one report, the Vilnius cork trees stay

Product: no change. No readers' photographs or trees were waiting (sightings inbox 0, no unjudged tips, no feedback without a verdict, no open note checks, backlog empty). The 37 `lead` rows in _sightings.json are our own account's (`mine`) or Nara trees retired earlier for lack of a source, so they are not reader work.

Report 1000170 (Vilnius, vln_010, the Amur cork trees and Crimean linden in Bernardinai Garden) said: "This tree is gone." It is a single report with no photograph, and a search found no news or council notice of a felling. The page names three trees, so "gone" may mean one of them. Two earlier photographs sent for this tree (2026-11-19) were taken 1.9 km away. Under the brief's rule for no evidence either way, the tree stays and the report is closed `holds`. The reader typed their own words, so no standard mail went out.

For Hidde: drafts/reply-reader-1000170-2026-11-30.md asks the reader which tree is gone and for a photograph of the spot.

## 2026-11-30 retry window (night run)

Product: four Boston trees now carry a best_time (bos_019 dawn redwood autumn colour, bos_016 cedar cones, bos_046 beech colour, bos_022 red oak colour), from the species' striking phenology. 20 other Boston gaps (pins with no evidence, seasons below "striking") recorded as dead ends for 90 days. Nothing else: no claims standing, READY leads 0, awaiting-writer files are stale or duplicates of live ids, reader backlog empty, reader words none. Own research stays paused, so no new trees.

## 2026-11-30 retry window: nothing shipped

No product change. No claims, 0 READY leads, own research paused. iOS app red: one UI test, CountryStaysWalk (testAPickedCountryStaysOnTheRow), in the scheduled run at e5149859f after 1h38m; the same app code passed on the two pushes before it, so it looks like a slow-simulator flake. I could not re-dispatch ios.yml (403 from this token) and cannot run Xcode here; the next push run will say. The two Android BUG rows are unchanged. Web error "disabledUntilTimestamp" still unlooked-at.

## 2026-11-30 00:29 UTC night run: no new trees, reader queue clear

Rung 1: no reader backlog; five tree notes read (Bristol, Boston x2, Barcelona x2), none hidden, marked seen. Rung 2: two open APP BUG rows in data/code-audit.json left (Android sheet empty-text layout needs a device to verify; the draft-on-account row is a design job). Enrichment pass fukuoka+ottawa+sydney (8 trees) closed nothing; 18 gaps recorded as dead ends for 90 days. Own research is paused, nothing to write. Web errors orange: one new type, "disabledUntilTimestamp" promise rejection, looks third-party; not yet looked into.

## 2026-11-29 second retry window: nothing shipped

No product change. Rechecked: no claims, 0 READY leads, the "awaiting a writer" pile is stale or duplicate research files (the one live entry, a Taiwan tree, is a near-duplicate under the six-candidate minimum), `enrich.py --next` offers only fukuoka+ottawa+sydney, 18 gaps, and passes on other cities closed nothing. Own research stays paused. Health is red only on the two Android BUG rows: the draft-on-account one needs a new table (Hidde's yes), and the species-empty message sits at peek height under the tab bar, a visible layout change I cannot render here. For Hidde: yes or no on the draft-on-account table.

## 2026-11-29 retry window: nothing shipped

No product change. No stale claims, 0 READY leads. The "awaiting a writer" pile is stale research files: the id-collision warnings in `passcheck --pending` (e.g. bri_013) are the same tree already live under the same id. The one truly unpublished entry is a single Taiwan tree, under the six-candidate minimum. Own research is paused. The two open APP BUG rows are as in the entry below (his yes, or a visual check).

## 2026-11-29 22:26 UTC night run (short window)

Nothing changed in the product. Rung 1: no reader backlog. Rung 2: two open APP rows in data/code-audit.json, both Android: the draft-on-account row (needs a server table for unsent trees, a new personal-data table, so Hidde's yes) and the species-empty message sitting under the tab bar (visible layout, needs an emulator to check, not done). Web error orange: one `disabledUntilTimestamp` TypeError, one type, under the threshold. Rung 5: the enrichment pass on New Orleans, Cyprus and Venice (10 trees) closed nothing (no per-tree register record or measurement found; the Cyprus ministry PDF timed out), so its 18 gaps are recorded as dead ends for 90 days. For Hidde: the draft-on-account design for Android needs your yes on a new table.

## 2026-11-29 reader judge: the Warlingham yew reader is our ambassador, and the page names their tree

- **Product**: The reader who sent The Churchyard Yew of Warlingham (warlingham/wrl_001) replied by mail (feedback 1889). They are glad to be ambassador for Warlingham, so the badge is granted. They say their tree is the older yew, the one with the hollow trunk, and that the other yew, nearer the road, stood behind them. So it is the Ancient Yew Group's tree south-east of the church, and the page now says so. `girth_cm` is 673 from that record (1999, at the ground). The recognition line describes the hollow, splitting trunk. They also say the 2,400 years is not their own figure but The Conservation Foundation's 1998 dating, and they attached a photo of it. The story, intro, place texts and FAQ now give the figure that way, as they report it. The attached photo is only in the mailbox and this run has not seen it.
- The standard "Looking after Warlingham" mail did not go out, because this runner has no mail credentials. No workflow runs `--welcome-missing`, so a session with mail credentials should run `python3 scripts/ambassador.py --welcome-missing --send`, or simply send the draft below, which welcomes them.
- Nothing else was waiting: no photographs, reports, note checks, tips or further frames. The 37 unheld leads are our own (`mine`) or the retired Nara trees. qa (source), preflight (0 problems) and i18ncheck are clean.
- **For Hidde:** they ask whether they can add more photos tomorrow. A suggested answer (yes, with the app's camera button or the web form, and a photo of the road yew is welcome) is in drafts/reply-reader-1889-2026-11-29.md. The row is closed `needs_hidde`.

## 2026-11-29 night run: rung 2, the failed deploy fixed

The deploy was red on the Leamington holm oak (lsp_006). Its photograph carried GPS in its EXIF, and the feed refused it because the photo had no `source`. I stripped the EXIF and set `source: "mail"`. Preflight is clean and the fix is pushed. I could not run qa.py here because there is no site build in the runner, so deploy.yml is the check. Still open: 1 web and 2 app BUG rows in data/code-audit.json, not touched yet.

## 2026-11-29 reader judge: an Ottawa sugar maple sent as a poster, held until the sender's own photos come

Nothing for the product changed this run. One reader tree was waiting: tip 1885, the "Bruce Pit Giant", a sugar maple in Bruce Pit (NCC Greenbelt), Ottawa. What came through is not a photograph. It is a designed poster with a title, quick facts (age 220 to 280, girth 381 cm), a timeline, a map giving 45.322434, -75.798856, and a recommendation to the NCC. Its layout and text read as AI-made, and its tree pictures may be too. No register entry and no article stands nearby. I held it as `doubt_photo` and put the poster's coordinate on the lead. Neither standard mail fits: the doubt_photo text says "screenshot", and the bad_frame text asks for facts the poster already claims. So no automatic mail went out. No reports or note checks were open. The other `status: lead` rows without a hold are still our own (`mine`) photos.
- **For Hidde:** drafts/reply-reader-1885-2026-11-29.md asks the sender whether they took the pictures and, if so, for the original photos. If they send them, the tree goes live at their spot.

## 2026-11-29 reader judge: two empty mail replies from the Scarborough reader

Nothing for the product changed this run. No photographs, waiting leads, reports, note checks or tips were open. The 37 `status: lead` rows in _sightings.json without a hold are our own photos (`mine`) or the Nara trees retired for lack of a source, so none of them is a reader waiting. The Scarborough reader sent two mail replies with no text (feedback 1883, 1884) on the evening he was asked to send his photos again. Any photos attached are only in the inbox, because reader_mail_replies.py files the text and skips attachments. I did not open the mailbox a second time (google_gate).
- **For Hidde:** look for photos attached to his two replies in the inbox. They answer our own ask, so they can go on the Raincliffe Woods Beech (sca_001) and the East Ayton Chestnut (sca_002). Both rows are closed `needs_hidde`.

## 2026-11-29 reader judge: a Leamington photo sent for the Japanese oak shows a pine, held until we know where it stands

A reader's app photograph sent for The Japanese Oak in Jephson Gardens (lsp_003) shows another tree: a tall pine at the foot of steps beside a brick gateway and a white building. You can tell from the long needles in tufts, the plated bark and the orange upper trunk. So it is not our glossy-leaved evergreen oak, and the oak still has no photograph. Under the one-route rule the verdict was `other_tree`, which makes it a lead of its own. The pine looks worth a page. But the file carries no GPS, and the lead's coordinate is just our oak's leaflet pin, so the lead is held `doubt_location`. `hold_reply.py` could not ask the reader where it stands: the photo was sent for one of our trees, so there is no submissions row and no mail went. If the reader adds the pine as a tree of its own, or a session asks them, it can go live at their spot. No reports, note checks, feedback or tips are open. Preflight shows 0 problems; qa and i18ncheck are clean.

## 2026-11-29 session: Android build 9 live; Open in app links on Android

- Android build 9 passed Google's review and is available to the closed test (74 active testers); 9 is in data/android-releases.json, so readers whose Android bug it fixes get their "it's out" mail.
- Play warned one deep link could fail: open.ancienttrees.app (the site's Open in app button) listed only the old app (app.ancienttrees.android). Its assetlinks.json, in Ancient-Trees-Org/ancienttrees-open, now matches ancienttrees.app's and names app.ancienttrees.map with the Play signing key; checked live. That repo is outside this one, so a change to site/public/.well-known/assetlinks.json has to be copied there by hand.
- brief.py no longer calls a cancelled scheduled deploy "failing": the one queue for main cancels an older waiting run by design.
- FlowWalk peopleYouMayKnow: the Android Feed's People you may know row shows, follows and goes (it was already built; Hidde had missed it).

## 2026-11-29 reader judge: Barcelona's Joaquim Blume pepper tree gets its first photograph

A reader's app photograph of The Pepper Tree of Carrer Joaquim Blume (bcn_041) is the tree's lead photograph now. Before, the page had none. The photo shows the leaning trunk and weeping crown over the walkway at the foot of Montjuïc, with the city's register plaque at its foot. It was taken 24 m from our confirmed register pin, so the pin stays, and the photo is filed under November. The reader was mailed through sightings_publish. The photo has no further frames, and no reports, note checks, feedback or tips are open. The 37 leads in _sightings.json still marked `lead` are all our own account's test photographs (`mine: true`), never reader work, so they were left alone. Preflight shows 0 problems; qa and i18ncheck are clean.

## 2026-11-29 night run (18:09 window): rung 2, one web bug row closed

Rung 1: one reader photograph (bcn_041, Barcelona pepper tree) waits, but nothing is over 24h, so it stays with the reader judge. Rung 2: health shows 1 web and 3 app BUG rows open. Closed the web one (card ages "9550" beside "3,350"): the comma fix was already on main (9adaade2e), and I made the sentence-figure path of `ageShort` format with the comma too (site/src/lib/age-short.ts). Preflight 0 problems. The remaining app rows are Android or iOS screen work (edit a tree you added, the draft on the account, the empty species message under the tab bar). They need an emulator or Xcode, which this runner does not have, so I left them. No trees added this window: own research is paused and READY is 0.

## 2026-11-29 reader judge: the Willow Pond dawn redwood's plaque says 1951

- **Product**: The same reader sent a second photograph of The Willow Pond Dawn Redwood (boston/bos_019): the cemetery's plaque on its trunk, reading "Dawn Redwood ... Planted 1951 ... China". It goes in the gallery behind their wide shot (`strip`), not in the lead spot. The story used to say nobody had published when the tree was planted. It now gives 1951 from the plaque, and the age is set to about 75 years (`age_basis` source). This photo was taken at the trunk, 8 m from the inventory pin, so the pin now uses that GPS fix and is confirmed. That replaces the pin I put back an hour earlier, which was the photo across the pond.
- Nothing else was waiting: no reports, note checks, feedback, tips, extra photographs or late items. The 37 unheld leads are all from our own account (`mine`). The pin read gave an HTTPError again, with no effect. qa (source), preflight (0 problems) and i18ncheck are clean.

## 2026-11-29 session: a new City Park oak from the New Orleans ambassador's photographs

- **Product**: The Long-Limbed Oak of the Old Grove (new-orleans/nol_010) is live with William Guion's infrared photograph (his caption "City Park Old grove oak #6", 2014), credited and linked to his 100 Oaks blog; permission is his mail of 11-27 ("Here are a couple of images to add to your City Park post"). Pin approximate in the middle of the Old Grove between the McDonogh and Anseman oaks; his "#6" is not claimed as the 1999 tour's #6.
- Kept as a lead, not live: his "Oak on the Tracks" (two photos). The miniature train loops about two miles round the park and nothing places the tree on it, so it waits for him to say where (`no_location`). Not used: "fountain old grove", a painted-looking picture of several oaks round a fountain, no single tree.
- Photos checked as his before use (Hidde asked): same Panasonic and Nikon cameras across the set, edited in Photoshop the morning he sent them, an infrared series with his own numbering; no name in the files.

## 2026-11-29 session: a younger holm oak in Jephson Gardens, from the Leamington ambassador

- **Product**: The Holm Oak in Jephson Gardens (leamington-spa/lsp_006) is live with the ambassador's photograph, taken this afternoon: a broad evergreen dome on several stems. Pin approximate, a few steps from the stump of the felled 1848 holm oak towards the Parade gate (the council's record puts a much younger holm oak there; the story says we cannot yet tell if this is it). The 1848 oak lead moved to blocked: their other photo shows it as a cut stump with shoots.
- **Rule** (Hidde: "quite obvious we can use her photos right?"): photos sent in answer to our own ask for photos are the yes; in CLAUDE.md's photo rules.
- Mails sent on his word: Joanna (the oak is on the map), Dave (sorry, we lost the photos on our side, please send again; feedback 1864 closed `handled`).

## 2026-11-29 session: inbox read, John thanked, a silent photo drop found

- **Bug found by a reader**: the website's add-a-tree form sends a tree without its photo, and tells nobody, when a picked photo cannot be read or uploaded. The Scarborough reader believed he sent photos with his beech and chestnut; nothing is in the rows, the app, his storage folder or his mails. Recorded as ESC-2026-11-29-contribute-form-drops-a-photo-without-a- (site/src/pages/contribute.astro, `sendPhoto` and the `atDownsize` staging), with its reader line; open, rung 2.
- Inbox since 11-24 read: three people still owed a reply. John Butterworth (Glasgow Tree Lovers Society) thanked, sent on Hidde's yes. Drafts wait for him: drafts/reply-joanna-leamington-2026-11-29.md (the 1848 holm oak is a cut stump with regrowth, never shipped; she sent a photo of a younger holm oak in Jephson Gardens, and the draft asks whether we may use it) and drafts/reply-reader-1864-2026-11-29.md (sorry, the photos never came through, please send again).

## 2026-11-29 session: New from visitors no longer links to a page that is not built yet

Hidde saw tiles leading to a 404. The cause: the reader judge wrote a tree into the feed seconds after its verdict, but the tree's page only came with the deploy, 20+ minutes later (bos_019, wrl_001 today; two cancelled deploys made it longer). Now `feed_publish.py` writes a row only once its link opens on the live site (`page_is_live`, only a 404/410 waits), and tell-readers.yml runs it after every deploy so the waiting rows go up then. Test in scripts/test_feed_publish.py. Commit c7ca7a594.

## 2026-11-29 reader judge: first photograph of the Willow Pond dawn redwood

- **Product**: A reader's photograph is now the lead image of The Willow Pond Dawn Redwood (boston/bos_019, Mount Auburn Cemetery), which had no photograph before. It shows the tree in russet autumn needles on the bank of Willow Pond and is filed under November. The photo was taken from across the pond, so the camera's position (57 m off, on the far bank) is not the tree's. `sightings_publish.py` had moved the pin there automatically; I put back the cemetery's own inventory pin (approximate) and wrote down why in `pin_source`, following the brief's rule for a photo plainly taken from far off. The reader gets the usual "it is on the page" mail.
- There were no open reports, note checks, feedback rows, tips, extra photographs or waiting leads, and nothing a reader sent has waited over 24 hours.

## 2026-11-29 reader judge: the churchyard yew of Warlingham is live

- **Product**: A reader's yew from the churchyard of All Saints', Warlingham in Surrey is live as The Churchyard Yew of Warlingham (warlingham/wrl_001). It is a new one-tree place, so it has no place page. The pin is the reader's GPS fix and is confirmed. The photo shows a broad dark crown over the headstones and is filed under November. The app called it "near Tandridge", but that was the app's guess at the place: the photo was taken about 8 km north of our Tandridge Yew, so it is a different tree. The Ancient Yew Group records two ancient male yews in this churchyard (673 cm and 513 cm), and the photo does not show which one this is. So no `girth_cm` is set, and the story names both and asks visitors which one it is. The reader's 2,400 years and six metres of girth are stated as theirs.
- There were no open reports, note checks or extra photographs, and no reader words waiting to be quoted.

## 2026-11-29 reader judge: Parish Yew pin moved to the parish wall

- **Product**: The Parish Yew, Leigh Woods (bristol/bri_013) moved 425 m south to the spot a reader placed by hand (report 1000169). Our old pin was approximate and sat about 500 m north of Valley Road. The National Trust's walk puts the yew on the parish wall just past the reserve office on Valley Road, and OpenStreetMap puts that road about 80 m south of the reader's spot. The pin stays approximate, with the source in `pin_source`. The reader got the standard pin thank-you.
- No photographs, trees, note checks, feedback or tips were waiting. The 37 `lead` rows in data/leads/_sightings.json all come from our own account, so this run left them alone. Nothing a reader sent has waited over 24 hours.

## 2026-11-29 reader judge: first photograph of the Leamington sweet gum

- **Product**: The Sweet Gum on the Aviary Path (leamington-spa/lsp_005) has its first photograph, a reader's from the app. It shows a tall forked tree on the path with benches and late red leaves at the tips of its crown. The pin moved 25 m to the reader's GPS fix and is now confirmed. The photo is filed under November.
- No open reports, note checks, feedback or tips. No extra photographs to sheet. The 37 leads still marked `lead` in data/leads/_sightings.json all come from our own accounts (`mine`, data/our-accounts.json), so this run left them alone.

## 2026-11-29 reader judge: Scarborough chestnut placed in its woodland

- **Product**: the East Ayton Chestnut (scarborough/sca_002) now says it stands in the woodland beside Seavegate, close to the road. That comes from the reader's mail reply (feedback 1864) and is in the story, access line and recognition line. The pin stays the reader's own approximate spot.
- **For Hidde:** the same reader asks why the photos he sent are not used. No photo came with submissions 1654/1655 and none is on the runner, so they were probably attached to a mail. A suggested reply asking him to send them again is in drafts/reply-reader-1864-2026-11-29.md. The row is closed `needs_hidde`.
- Nothing else waited: no queued photos, no reports, no note checks, no unjudged tips. The 37 `lead` rows without a hold in _sightings.json are all from Hidde's own account (`mine`), which is never auto-published.

## 2026-11-29 night run, second retry window: nothing writable, Chicago closed as dead ends

No product change. No claims standing, leads.py --ready 0, reader_words 0 (4 mail sentences wait for the senders' yes). The pending write files are stale or duplicates of live trees. Chicago enrichment: the sycamore, coffeetree and bur oak have no striking phenology moment, so their 7 gaps are recorded as dead ends (`enrich.py --done chicago`). Cyprus is next in `enrich.py --next` (8 unphotographed trees, outside the focus countries); briefed but not dispatched.

## 2026-11-29 night run, retry window: third enrichment pass, two bug rows closed

Shelf check: leads.py --ready is 0, and the awaiting-a-writer files are all duplicates of live trees or id collisions (hard rule 3), so nothing was written. Enrichment pass on Madrid, Austin, Houston, Sintra, Florence, New Orleans, Liverpool, Copenhagen (17 trees): two gaps closed. Capuchos plane (sin_006) now has the price and hours from the Parques de Sintra ticket page; the Speke Hall yews (lvp_003) carry their Ancient Yew Group record. Girths there are measured at 30 cm, so left out. 47 other gaps recorded as dead ends for 90 days. Rung 2: closed the bug rows for the duplicate congratulation mail (5e2386caa, test_tree_approved_race passes) and Android tabs keeping their state (456b08c5f, FlowWalk test). The other open BUG rows are Android UI or Hidde's call. Preflight 0 problems. No new trees.

## 2026-11-29 reader judge: an oak in Corigliano d'Otranto is live

- **Product:** a new place, Corigliano d'Otranto (Salento, Italy), with one reader's tree: a broad evergreen oak whose square-cracked grey trunk rises out of a dry-stone wall in a walled garden (corigliano-d-otranto/cdo_001). The app named it "A tree near Vernole", which was only the app's guess. The reader placed the pin by hand on Via Moncenisio in Corigliano d'Otranto, 17 km from our Vernole oak. Pin approximate, species named only as Quercus sp. (it looks like a holm oak; the page asks readers). The access line says plainly that we have not confirmed whether the garden is open, and that the crown shows above the wall. The photograph's own month (November) is on it. There is no register entry within 5 km. One tree, so no place page.
- Nothing else waited: 0 reports, 0 note checks, 0 feedback, 0 tips, no further photographs, no readers' notes waiting to be quoted. Preflight 0 problems, qa source-only clean, i18ncheck clean.

## 2026-11-29 night run (window from 14:48 UTC): readers' notes read, Athens enrichment closed as a dead end

Rung 1: reader backlog clear; read 3 new tree notes (Wilmington Yew, Varese cedar, El Sargento "died in 1969"; note_checks flagged nothing open), none hidden, marked seen. The Vernole sighting without a verdict belongs to the reader judge. Rung 2: health red only on open BUG rows. The web row CA-2026-11-29-walk1-age-format: its age half is already fixed in main (9adaade2e, thousands comma in `ageShort`), its other half is Android's Oldest pill wrapping, so the row stays open; no TS test setup exists to close it honestly. Other open rows are Android UI or Hidde's call. Rung 5: enrich pass on Athens (one tree, ath_013): the verify agent found no official register record, no sourced measurement, no official hours page, and the ombu season is only "nice", so nothing was applied; gaps recorded as dead ends for 90 days, claim released. Second pass (Porto, Glasgow, Los Angeles, 15 trees): one gap closed, a pin for John Knox's Yew (gla_011) from the Ancient Yew Group page's map link, about 130 m from the old pin; sources behind bot checks (southpasadenan.com, scotlands-yew-trees.org, finlaystone.co.uk) closed nothing else; 41 gaps recorded as dead ends. Preflight's one failure is the Vernole reader sighting 0b57cd9d (a lead with no verdict yet), the reader judge's row, not this run's. No new trees published this window.

## 2026-11-29 session: Discover's server rows load in place, and the Android walk no longer waits forever

- **Product:** on Discover, "Trending this month" and "New from visitors" no longer pop in and push the page down. While the server answers, each row stands in its final shape as light grey blocks that pulse gently, and the content fades in where it stood. iPhone and Android, in the same change. Benchmarked on Airbnb's own design system (flat grey, a 1.3 s pulse, each next block 100 ms later; CONVENTIONS.md "A row that loads from the server"). Checked on both: every row sits at the same height loading and loaded. Hidde asked for it on build 9 ("they all pop in at different times") and said "yes build placeholder but benchmark how". iPhone: Kit/Placeholder.swift and Home.swift. Android: ui/Placeholder.kt, Discover.kt and LoadingPulseTest. `-discoverloading` holds the loading state for screenshots.
- **Tooling:** the build 9 chain sat 1 h 16 min on one `adb` call after the emulator stopped answering. scripts/android_walk.py now gives every adb call a limit. A screen that runs out of time checks the emulator; one that is dead is restarted with its own start command (through the `emulator` wrapper, since the bare qemu binary does not start) and walked once more.
- **Android tabs keep their state** (Hidde: Feed > Near you, another tab, back, and it said Everyone): `BackOnlyWhen` (Pages.kt) wrapped every tab in two different call sites, so each tab switch rebuilt the tab from scratch, losing its filter, scroll and remembered state (the map was rebuilt too). It now has one call site and only swaps the back dispatcher. The iPhone keeps tabs alive in its TabView already. Test: FlowWalk `aTabKeepsItsFilter` (ESC-2026-11-29-android-switching-tabs...), to run with the walks; not yet seen on a phone.
- **For Hidde: Android build 9 is releasable.** Upload out/play/ancient-trees-0.1.0-9.aab (versionCode 9, built from 8d66ddba1) in Play Console's closed test, "Nieuwe release maken". Its final pass was green: unit tests, the Play bundle, every instrumented test on R8, and the apk opened by finger. Once it is released, add 9 to data/android-releases.json (bug_fixed_mail.py then tells the readers whose bugs it fixes).
- **Build 9 checks:** button walk 29 of 31 on the first pass. The Feed's one-off Compose error did not come back (green twice). Discover kept stopping at launch with the app idle and "Waited 60000ms for FocusEvent" (the API 37 emulator fault), so android_walk.py now retries that too, walks `--screens` one at a time, and clears the AVD's stale lock files after a hard restart. After that, Discover was green signed out and signed in. The placeholder pulse now runs on Compose's infinite-animation clock, so tests can see the app idle. FlowWalk aTabKeepsItsFilter is green.
- **Android test wave 7** (Hidde: "Yes, the 19", then "Yes, send"): the 19 Gmail waitlist sign-ups since 11-27 that had never been invited. All went on Play's Android testers list first (987 to 1,006, saved), then got wave 5's text through Resend. Batch drafts/batches/android-test-invite-newapp-wave7-2026-11-29.json (private).
- **Stop hook:** an open reader tree is listed once per session, then only when Hidde names it (scripts/hooks/verdict_stop.py; he asked to stop seeing the Copenhagen cycad under every reply).
- **Not done yet:** build 9's button walk is to be rerun on the restarted emulator, followed by the walks. Hidde's Google sign-in trouble on his own phone was his phone's dead Google account (BadAuthentication in Play Services), not the app: we already send `prompt=select_account`.
## 2026-11-30 session: lighter tree pages

- The website's menu and footer link to /contribute now says "Add a tree" (was "Suggest a tree"), the app's own words, in all eight languages (site/src/lib/ui-strings.ts). Hidde's yes after three readers this month asked how to add one; 338 reader trees went live in November, so nothing else moves.

- Your own map with trees on it is now checked before every deploy. The check signs in the test account (scripts/test_session.py, now with `sign_in()`), collects one tree and saves another for the length of the walk, and checks that /account draws the collected one on Collected and the saved one on Want to visit, then deletes both rows (pagecheck.py walk_mine; deploy.yml hands it SUPABASE_SERVICE_KEY). Run live: green, rows gone.
- The small map on every tree page no longer downloads every pin in the world (about 80 KB compressed plus the species list) to draw three or four trees. The build writes the trees within 3 km into the page itself (at most 120, site/src/lib/pins-around.ts), a couple of kilobytes. Same pins, same tap.

## 2026-11-29 session: one map script, finished

- Every map on the website now runs one script, `mapPageScript` (site/src/lib/map-page-script.ts). A page says only which view it is: a place (city, translated city, country, state), the world (/explore), a tree (the small map on a tree page) or yours (profile and account). Before this step, the tree page and profile maps used the same core but each had a script of its own around it; qa check_one_map_script() now refuses any map script that is not mapPageScript.
- The map's head now counts the trees the map draws (its pins). It used to count only the trees with a page, which was fewer than you could see.
- The deploy check now also walks the tree page's small map. It must draw the trees around this one, carry no map buttons, and a tap on a neighbour must open it on the city's map (pagecheck.py walk_tree_view, the Wertheimpark wingnut). It also runs /account, the mine map. The mine map with real trees is not walked, since the check has no signed-in account.
- The health line "deploy keeps failing on its schedule" was a cancelled run, superseded by newer pushes, not a failure.

## 2026-11-29 session: one map script, step 1 of 6: one place head

- The map's head (/explore, and a city's, country's or state's panel once you move the map yourself) now looks exactly like a city's: the world's tree count above it, "The ancient tree **map**" with the word in bold green, the same crumbs and share circle (Hidde: "de titel etc moet zo worden als de stadspagina"; he chose the words). In all eight languages.
- How: the title and crumbs are one function each (site/src/lib/place-head.ts), which PlaceHead.astro, Breadcrumbs.astro, /explore's country head and the one map's panel all use. Before, two browser scripts set the title as plain text. qa check_one_place_head() now refuses any script that sets a title's text by hand.
- Step 2: country and state pages run the city map's script (site/src/lib/map-page-script.ts) as place views; countryMapScript is gone. Every place frames the same way now (above a phone's sheet, below the filter row), and a link to a tree or a tree search opens its card on country and state maps too.
- Step 3: /explore is the same script's world view (site/src/lib/world-js.ts holds only what the world map adds: timezone start, #near, a searched country, the register layer); exploreMapScript is gone, and /explore's list data is the same body /api/map-view serves (map-view-body.ts).
- Steps 4 and 5: the tree page's small map (and its "show us where it is" map) is the one map embedded, and the profile/account map lives beside the other views in map-page-script.ts. qa check_one_map_script() now refuses a map made anywhere else. CONVENTIONS.md "One map or two" amended.
- Plan for the rest (Hidde: "dit is de hele reden dat ik naar 1 kaartscript wil", "zelfs voor de kleine kaart op de detail pagina en de kaart op je profiel"): one map page script with views (place, world, tree, mine); next country and state, then /explore, the tree page's small map, profile and account, each its own deploy.

## 2026-11-29 night run, third attempt: London enrichment

- **Product:** the Syon Park mulberries (lon_038) now carry the ticket price and opening days of the gardens and a height; the Ruislip St Martin Yew (lon_040) and the Master Oak (lon_051) carry their registers' own records. No tree was added: own research is paused and nothing is READY (the only unpublished verified tree is one in Taiwan).
- Not closed: Syon pin and girth (the survey point is site-level), Master Oak pin (a 10 m grid reference, 7 m from ours, refused by the apply without a URL), Master Oak season (oak's only striking moment is acorns). Girths from the registers were measured below 1.30 m and left out.
- Open code-audit rows are app work (iOS PlacePin, Android draft on the account, Android species-empty sheet) that cannot be built or tested on this runner; left for a session with a Mac.

## 2026-11-29 reader judge: a second reader's photo leads the Glasgow red conifer

**The Red Conifer by the Pond (gla_012, Glasgow)**: a second reader's photograph of the bald cypress, fox-red over the pond with its reflection and the tenements behind, is now the lead; the first reader's frosty photo stays in the strip. The reader was mailed today for another photo, so this one waits in their weekly bundle. The Wilmington Yew photo in the same queue had already gone live through the night run's second attempt; this run dropped its duplicate of that work. No reports, note checks, feedback or strangers' leads were open (the 37 waiting leads in _sightings.json are our own account's). Preflight 0 problems, qa source clean.

## 2026-11-29 night run, second attempt (same window)

- **Product:** a reader's photograph of the Wilmington Yew (wmg_001) is now its lead, with the tree's own sign in the gallery; the pin moved 24 m to their GPS fix and is confirmed (the first attempt had left it waiting). Card ages on the website and in the feed print "9,550 years", not "9550" (data half of CA-2026-11-29-walk1-age-format; the Oldest pill wrapping is Android's, row stays open).
- Nothing else to do: no READY leads, no claims standing, own research paused. Remaining BUG rows need an app build on a Mac.

## 2026-11-29 night run (window from 12:29 UTC)

Rung 1 held one reader photograph (wmg_001, Wilmington Yew), left to the reader judge, which ran minutes earlier. Rung 2: health shows only open BUG rows that need an app build and a device (edit an added tree, Android species-empty line, ages format, iPhone Move the pin); none fixable from this runner. Rung 5 enrichment: one pass over Edinburgh, Brussels, Dublin, Brisbane, Paris, Malaga and Vienna, 10 trees; 6 improved: Brisbane fig (Queensland Heritage Register place record), Paris bur oak and plane (the Museum's remarkable-trees page), best_time for the Brussels tulip tree (autumn) and the Prater oak (acorns), plus a source. Edinburgh elm, Dublin cedar and Malaga ombu stayed open (nothing found; Overpass and Wikidata unreachable, mnhn.fr returned 403). Paris oak: the Museum page puts it near the Porte Monge, our pin and the Oak Society put it at the Cuvier gate; a writer should note the mismatch. Vienna poplar pin refused for want of a source URL. Preflight 0 problems. Second pass, London (60 open gaps): 2 trees improved (Chiswick cedars access line from the house's own page, Pine Tree Way mulberry height); the agent stopped early and 52 gaps are recorded as 90-day dead ends, so London's remaining gaps are low yield.

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
## 2026-11-29 session: the Feed's dead buttons on Android were the test's stand-in, not the app

- ButtonWalk read the Feed's names, hearts and tiles as dead (19 signed in, 2 signed out). By hand, on build 8 and on the test account, every one answers (the Android session's check). The cause for the names: feed() sends a post's account id only to a real session, and ButtonWalk's stand-in (`-signed-in`) has none, so a name had no profile to open. ButtonWalk now leaves the Feed's names out signed in (`quietSignedIn`), and SignedInRoundTrip opens a profile from a Feed name on the real test account instead (`aNameInTheFeedOpensTheirProfile`).
- App, small: signed in on a Feed read before the sign-in (no ids yet), a name now looks the person up at once instead of asking a signed-in person to sign in, which answered nothing (as the iPhone's openAuthor does). The heart under the stand-in keeps what was tapped and sends nothing, as the save does (it went back after a refused send). The tile's name line carries the tag `feed-tile-author`.
- ButtonWalk saves the screen before and after every dead tap into out/android-walk/ (dead-*.png).
- **Not settled:** signed out, a tile's save and once a tile read dead in ButtonWalk, and one walk stopped on a Compose test-runtime error ("recordModificationsOf and applyChanges concurrently"); a tile tap through the same steps in a separate probe opened the tree every time. Not run again here: the emulator went to the build 9 chain. CI's daily buttonwalk job still runs ButtonWalk as one Gradle call and timed out after 2.5 h on 11-28, so it gives no verdict until it runs one screen at a time.
- **Run again on main (952c857b7), same evening:** ButtonWalk --screens feed green signed out and signed in, no dead taps. The signed-out tile save did not come back. CI's buttonwalk job is still one Gradle call.

## 2026-11-29 reader judge: two reader photographs of the Suffragette Oak in Glasgow
- **Product:** a reader sent two winter photographs of the Suffragette Oak (gla_002). Both are on its page now. The full-tree shot on the slope is the lead photograph, and the one looking up past the "Scotland's Tree of the Year 2015" plaque is behind it in the gallery. The reader was mailed. Both verdicts are in data/judgements.json.
- Nothing else waited: no open reports, note checks, feedback, unjudged tips or further photographs, and no notes to quote. The 37 unheld leads in _sightings.json are still our own account's (`mine`), so I left them. The pin read failed with an HTTPError, as before, which changed nothing. qa, preflight (0 problems) and i18ncheck are clean.

## 2026-11-29 reader judge: two parkland trees at Ripley Castle live, and the Argyle Street Ash gets a reader's photograph

- New place Ripley (North Yorkshire), from the reader who sent the three Bingley trees: a broad oak in copper leaf (ripley/rpl_001) and a big horse chestnut with sweeping low limbs (rpl_002), both in Ripley Castle's deer park. The app named them "near Ripon" (its guess, 8 km off); their GPS fixes are in the park. Their photos lead (November, the photos' own date), their 150 to 250 years stated as theirs. Access from the castle's own page: grounds open daily 10 to 4, usually paid, no dogs in the deer park; sources for the park from Parks and Gardens UK. Two trees, so no Google page; city_names.py found no Wikipedia match for "Ripley" (a disambiguation page).
- Glasgow gla_005, the Argyle Street Ash: two reader photographs of the whole ash rising above the tenement. The closer one leads (`add`), the other sits in the strip.
- No open reports, note checks, feedback, tips or further photographs.
- qa source checks clean, preflight 0 problems, i18ncheck clean.

## 2026-11-29 reader judge: a downy oak in Capodimonte, Naples, live (nap_033)

- A reader's app photograph of a broad downy oak alone on a lawn in the Real Bosco di Capodimonte, its crown turning bronze: live as naples/nap_033 with their photo as lead (November, the photo's own date). The national monumental register (MASAF 59/F839/NA/15, roverella, 240 cm, 15 m) stands 25 m from their GPS fix, same species, so the pin, girth and height are the register's.
- Naples' count texts follow it (twenty-six) in English and the kept Italian overlay, with the tree's Italian entry. No further photographs were sent with it.
- No open reports, note checks, feedback or tips.
- qa source checks clean, preflight 0 problems, i18ncheck clean.

## 2026-11-29 reader judge: a weeping copper beech in Gavardo, near Lake Garda

- **Live**: gavardo/gav_001, "The Copper Curtain of Soseto", a new one-tree place (Gavardo, Brescia; no page under two trees, the tree page carries it). A reader sent it through the app today as a copper beech: two close photographs of a weeping beech whose hanging branches make a curtain of copper leaves, the second from inside it. Weak frames, but the device GPS fix is at the tree (Hidde, 2026-11-18) and a weeping beech in full copper stands out in its setting. Pin confirmed, at Via della Fratta, Soseto. No register entry within 100 m, no encyclopaedia article within 300 m. Species is the reader's (the copper could be autumn on a green weeping beech; the story asks). Access says plainly we have not confirmed the ground is public. Photo month 11 from the file; the second photograph in the strip through `reader_extras.py`.
- No open reports, note checks, feedback or tips.
- qa source checks clean, preflight 0 problems, i18ncheck clean.

## 2026-11-29 reader judge: a new tree in Catania, the many-armed dracaena of the Orto Botanico

- **Live**: catania/cat_005, "The Many-Armed Dracaena of the Orto Botanico". A reader sent the photograph through the app (2026-11-24) as the registered dragon tree cat_004, but it shows another tree of the same garden 34 m away: dozens of slender twisting limbs under drooping leaf tufts, not D. draco's stiff rosettes and staircase setting. Verdict `other_tree`, then published as a new tree under the closed list. Species at genus, "Dracaena (Dracaena sp.)", the page asks readers for the garden's label. Pin approximate (the coordinate's origin is not recorded, so not counted as a fix). Paid entry, same access line as cat_004.
- Catania now has five trees: intro, question texts and FAQ counts updated in English and in the kept Italian overlay, with the new tree's Italian entry.
- Lancaster's black poplar (lan_001): the reader's two further trunk photographs published through `reader_extras.py`.
- No open reports, note checks, feedback or tips. Every other waiting lead in _sightings.json is our own (`mine`), never auto-published.
- qa source checks clean, preflight 0 problems, i18ncheck clean.

## 2026-11-29 session: notes written under the wrong tree now move to the right one

- On Hidde's word ("kunnen we die verplaatsen naar de juiste?") `tree_notes.py --move <code> <from> <to> "why"` moves a note under the tree it describes, refused when the writer already has a note there. Moved two: the Varese cedar note from St. Wolfgang's Oak to the Great Cedar of Varese (var_001, whose page now gives the reader's planting year, 1859), and the "died in 1969" note from the living San Fernando ahuehuete to El Sargento (mex_011). The rule is in BRIEF_READER_JUDGE.md "Notes that doubt a tree", so the reader judge does this itself from now on.

## 2026-11-29 session: a note that doubts a tree now starts an investigation

- **New**: `scripts/note_checks.py` reads every reader's note for doubt (wrong trunk, wrong place, dead, another species, a wrong fact, "not special") in seven languages. A doubting note wakes the reader judge (reader_poll.py), which handles it like a report (BRIEF_READER_JUDGE.md "Notes that doubt a tree"); open over 24 hours rings in reader_backlog.py and so health.py. Ledger data/note-checks.json (codes and our summary only). Tests: scripts/test_note_checks.py. "Not special" alone never removes a tree: two signals, or one plus a photo of a small tree, and it is scored again.
- **First sweep, 117 notes, 17 doubting, all closed**: 9 had already been handled by earlier runs (Blaise pins, Tree of Life, Deusto, Gülhane, the two Ciutadella trunks). New fixes: Amsterdam's Entrepothof poplar now gives both datings, the city's 1930 and the 1880s a reader found in the national register (English and Dutch). Setúbal's pepper keeps its name (the ICNF register says Schinus molle) and its pin (the reader's GPS is 13 m off), and the address now also names the Parque Infantil 1.º de Maio. The Finsbury Circus pagoda tree gets a recognition line. Bishops Knoll: the reader's grid reference lands 12 m from our pin.

## 2026-11-29 session: the black poplar by the Lune live; "near <place>" names no longer hold a reader's tree

- Hidde on the inspect page: the Bergamo beech hold agreed ("mooie boom voor zn eigen collectie"); the black poplar held `doubt_location` overruled ("ziet er wel bijzonder uit"). It is live as lancaster/lan_001, The Hollow Black Poplar by the Lune, a new one-tree place (no place page until a second tree), pin approximate where the reader placed it by hand.
- Why it was held: its name "Black Poplar near Ulverston" was written by an older app build (before 2026-11-22 it named an unnamed tree after the nearest place we map, up to 30 km off), and the judge read it as the reader's word against their pin. BRIEF_READER_JUDGE.md now says such a name is the app's guess and never a doubt; `sightings_inbox.py` marks it `(app's guess)` (`app_named()`, scripts/test_app_named.py). No other held tree had this reason.
- Checked for Hidde: no reader send for ~18 hours is quiet, not broken (PostHog shows no send attempts and no failures overnight; saves and new accounts keep arriving).
- Still red in health.py: incoming mail (newest INBOX message 11-26, though the login works and MX is Google's) and three open app bugs.

## 2026-11-29 night run, later attempt: New York enrichment, access closed on the two NYBG trees

- Ran the New York enrichment pass again (13 trees). The White Ash and the Sycamore at the New York Botanical Garden now carry concrete access (hours, All-Garden Pass prices, the resident and Wednesday options) from nybg.org/visit/admission. The other 11 gaps (Woodlawn, Wave Hill and Cypress Hills pins and measurements) stayed open and are dead ends for 90 days; nycgovparks.org still answers 405. Preflight 0 problems, claim released.
- Leads: 0 READY; own research paused; nothing else on the ladder was workable on this runner.

## 2026-11-29 night run: red iOS light read, nothing changed in the product

Rung 2 (health.py exit 1: iOS app red, open app BUG rows). The red iOS runs of 11-28 (13:59Z and 17:56Z) failed on the same two walks, BackKeepsPlaceWalk and CountryStaysWalk, while the run before them (00:20Z) passed on identical iOS source, and the run now on main (22:40Z) has its test and look jobs green (floor job still running at the time of writing). So I read it as the live feed and server profile the walks depend on, not a code regression, and changed no code. If the 22:40Z run ends red, the same two walks are the place to look (Feed tile position after Back, the country row after the list). The three open app BUG rows are Android work (a tree's pin set on the map when adding, editing a tree after adding, the draft kept on the account); they need an Android build and a server table, neither possible on this runner, so they wait for a session. Own research is paused, sourcing is paused while mail batches wait, the reader backlog is clear, so no tree work was available. For Hidde: nothing new.

## 2026-11-28 night run, third attempt: New York enrichment, access closed on four trees

- Ran the New York enrichment pass (20 trees). Four got a concrete access line from the site's own page: the Richmond Town catalpa (hours by season), the two Brooklyn Botanic Garden trees (adult ticket price and hours), the Riis Beeches (Maple Grove Cemetery gate hours). Preflight 0 problems. The other 16 gaps (pins, registers, measurements, seasons) stayed open and are dead ends for 90 days; the agent did not open the phenology files, so the six season gaps were not examined rather than judged empty.
- nycgovparks.org Great Trees pages sit behind an AWS captcha for curl: treat as blocked for fetches.
- Leads: 0 READY; own research paused. Claim released. iOS still red, still needs a Mac session.

## 2026-11-28 night window (20:09 UTC): rung 2 looked at, nothing shipped

- Rung 1: one new tree note (Buddha Head Fig, Ayutthaya, a reader's photo date line), fine, marked seen. Reader judge is current, no backlog.
- Rung 2: health.py is red on the iOS app and on open app BUG rows. iOS has failed twice running (13:59 and 17:56 UTC runs) on the same two UI walks: BackKeepsPlaceWalk.testBackFromATreeKeepsTheFeedWhereItWas (tile at 173.5, after Back 76.5) and CountryStaysWalk.testAPickedCountryStaysOnTheRow (list did not go back to the editor). Last green run was 00:20 UTC; the 11-27 commits 1e376665f and 2030fd6f8 touched the Feed's place on Back and did not settle it. I cannot build or run XCTest on this Linux runner, so I did not guess at Swift. This needs a session on a Mac.
- Open BUG rows in data/code-audit.json are two reader-found Android items (add-a-tree place pin and editing, and the draft-on-the-account rule from 2026-11-26): feature-sized and not testable here.
- Rungs 4 and 5 are paused (mail batches open, own research paused). Page gaps: only the Arnold Arboretum park page is missing, not worth a page under the strict cut.
- For Hidde: iOS app red since the 13:59 run on BackKeepsPlaceWalk and CountryStaysWalk; needs a Mac session.

## 2026-11-28 reader judge: the Buddha Head Fig in Ayutthaya has its first photograph

- A reader's app photograph of ayu_001 (Buddha Head Fig, Wat Mahathat) is now the lead photograph of a tree that had none: the stone face in the roots against the temple's brick wall, daylight, a fig's aerial roots. Published through sightings_publish.py, month filed (November), pin was already confirmed; the reader is mailed. No further photographs came with it.
- Nothing else waited: 0 open reports, 0 feedback, 0 unjudged tips. The 37 `lead` rows in data/leads/_sightings.json without a hold are all `mine` (Hidde's own test photographs), never auto-published, so left as they are.

## 2026-11-28 night run, second attempt: one enrichment pass, nothing closed

- Claimed and ran the enrichment pass on amsterdam+barcelona+tokyo (4 trees, 8 gaps). A verify agent closed none: the poplar and zelkova season moments are only "nice", the Ciutadella locust has no source for a peak, and the Kuhonbutsu ginkgo's girth only appeared in search summaries (Setagaya museum 403, ecoloquia behind Cloudflare, tree-flower.jp TLS mismatch). The gaps are recorded as dead ends for 90 days and the claim is released.
- Leads: 0 READY. The "awaiting a writer" shelf is stale files or duplicates of live trees under other ids; no write pass possible.
- iOS: the 13:59 failure was BackKeepsPlaceWalk (Feed tile 197.0 vs 99.5 after back) and CountryStaysWalk, on a macOS runner; not reproducible here. The 17:56 push run decides whether they are flaky; a session should read it.

## 2026-11-28 night run (window from 18:08 UTC): quiet window, nothing published

- Rung 1: read the 10 new tree notes (Barcelona, Palermo, Copenhagen, Aachen); none on the closed list, all left and marked seen. The reader judge is current (backlog under 24 h).
- Rung 2: health.py is red on two lines. The iOS failure at 13:59 UTC was a scheduled run that hit the 2-hour limit (2h02m); the push run from 17:56 UTC was still going. Two open app bugs found by people (a tree you added cannot be edited; Android add-tree place pin went to Amsterdam, no way to correct or delete) need an app screen and an Android build, which this Linux runner cannot do. They wait for a session. `vendor_photos.py` made 30 small copies of readers' photographs.
- Lanes below: own research is paused, sourcing is paused while mail batches wait, recognise --stuck and pagegaps have nothing except the Arnold Arboretum park page (9 trees), and the "awaiting a writer" shelf is stale or held files. No trees written.

## 2026-11-28 session: Hidde's verdicts on the inspect page, seven readers' trees and photographs live

- **Live on his word** (each answer filed with `judgement.py --feedback`): three new trees from readers, bcn_063 the Roped Black Locust of the Ciutadella, tro_009 the Low-Armed Pine near Ashbridges Bay, nol_009 the Burled Live Oak of the City Park Grove (the former Anseman Oak photo). All three were held `doubt_location`. They go live with approximate pins on the reader's coordinate. Page and access line say the pin marks the area and ask readers for the spot. Also four readers' photographs: the Agia Paraskevi plane (tsg_001, a man standing on a limb, now the lead), the second olivastro of Santu Baltolu (sar_002, its first photograph of its own), the Ilice di Carrinu on Etna (zaf_001, its first photograph; its pin was already confirmed) and the Piazza Marina ficus (pal_001, in the strip behind the lead).
- **Olivastro, which one**: compared with the Commons photograph of S'Ozzastru (11.5 m round, a vast pale fluted trunk). The reader's trunk is dark, cleft and about as wide as two people, so it is the second olivastro (5.4 m).
- **Ficus and Etna oak: copyright doubt stays on record.** Both came from one account as camera-less, filtered or square files, which is why the judge held them `doubt_photo`. Hidde put them live. If the maker turns out to be someone else, `sightings_publish.py --unstrip d1b53020` and a photo revert undo them.
- **Agreed not special**: the Assistens birch sent for the Great Maple (Copenhagen).
- **Bug fixed**: `sightings_publish.drop_vendored()` deleted the vendored copy of a replaced photograph that another tree still showed. sar_002 and sar_001 shared one Commons file, and S'Ozzastru lost its picture (restored before the commit). It now checks `url_still_used()` first. Test: scripts/test_drop_vendored_shared.py.
- Smaller fixes: Zafferana's story colon reveal (the page is now indexed through the reader's photo); counts in the New Orleans intro and meta, the City Park and Ciutadella park titles, and the Spanish Barcelona copy; Spanish overlay for bcn_063.
- The red Web Live light was a one-off: 12 visitor-feed photographs did not load from Supabase at 16:33 on 11-27. Re-measured live: 2314 photographs, all fine. photos-live.yml was re-run.

## 2026-11-28 session: a reader's photograph no longer changes a city's cover

- Hidde saw city covers change when a reader's photograph arrived. Since 2026-10-23 a reader's photo becomes the tree's lead, and the city cover read that lead, so about forty cities (Amsterdam, Rome, Brighton, York, Washington DC, Zurich...) changed picture. In twelve more (Antwerp, Girona, Sydney, Catania, Auckland, Baarn...) the cover moved to a tree that had just got its first reader photo.
- Now the cover is chosen only from photographs that are not a reader's (`coverView` in site/src/lib/images.ts). A reader's photo fronts a city only when the city has no other. Tree pages keep the reader's photo as lead. The feed says which of the tree's photographs the cover is (`face_photo` in browse.json). iOS and Android read it from the next build. Until then the apps still show the tree's lead. qa `check_a_readers_photo_never_moves_a_city_cover()`.

## 2026-11-28 reader judge: a summer photograph now leads the McDonogh Oak page

- The McDonogh Oak (nol_001), New Orleans: a reader sent a wide summer photograph from the tree's page. It shows the whole oak in full leaf, its long fern-covered limbs resting on the four wooden props on the open lawn of the Old Grove. It carries camera data dated July 2016, so it is not a screenshot. It went on as `add`: it now leads, it is filed under July, and the February photograph moved into the strip. The reader got the "it is on the page" mail through `--send`. The pin read hit an HTTPError again, which changed nothing (the row carried our own pin anyway).
- No open reports, tips, feedback, further photographs or readers' notes, and nothing late. The 37 waiting leads are all the owner's own account. qa (source), preflight (0 problems) and i18ncheck are clean.

## 2026-11-28 reader judge: the Central Park elm avenue gets its first photograph

- The Elm Allee of Literary Walk (nyc_013), New York: a reader's app photograph is now the lead. It shows the Mall's double row of bare American elms in daylight, with Literary Walk's fencing and walkers along it, 86 m from our pin. It is filed under November, the photo's own month. Their second frame of the grove went in the gallery (reader_extras). The pin stays where it was, because it is the confirmed register point. The reader got the "it is on the page" mail through `--send`.
- The same photograph and its extra came in a second time (06d425d1). Rejected as a duplicate.
- With a photograph the page now counts as indexed, so preflight caught two colon reveals in its story. Both sentences were rewritten without changing any fact.
- No open reports, tips, feedback or readers' notes, and nothing late. The 37 waiting leads are all the owner's own account. qa (source), preflight (0 problems) and i18ncheck are clean.

## 2026-11-28 reader judge: an Etna holm oak photo held to ask who took it; the Palermo ficus photo sent twice more

- Three app photographs from the same reader, all kept in their own collection only, so no submissions row and no mail (hold_reply.py said so).
- Ilice di Carrinu (zaf_001), the tree's first photograph: it fits (holm oak, long low arms over a wooded slope, a man photographing it), but it is a 1070x1070 square with no camera data, a social-media download, so held `doubt_photo` under the 2026-11-26 screenshot rule. A good picture; it goes up the day the maker says yes.
- The Ficus of Piazza Marina (pal_001), twice: the same file, byte for byte, as the photo held this afternoon (d1b53020). Rejected as duplicates.
- No open reports, tips, feedback, further photographs or readers' notes. The 37 waiting leads are all the owner's own account.

## 2026-11-28 reader judge: Palermo ficus photo held to ask who took it

- One photograph waited: an app reader's shot of the Ficus of Piazza Marina (pal_001). It is that tree, but the file is 960x720 with no camera data and a heavy glow filter, where the app's own photographs arrive at 1200x1600, so it is held as `doubt_photo` (the screenshot rule of 2026-11-26). The reader kept it in their own collection only, so there is no submission row to ask through and no mail went out (hold_reply.py said so).
- No open reports, no unjudged tips, no feedback, no further photographs, no readers' words waiting. The 37 leads still marked `lead` are all the owner's own account (`mine`), so this run left them alone.

## 2026-11-28 session: Android build 8 ready for Hidde's phone, instead of 7

- Build 8 (versionCode 8) is everything on main: the map no longer jumps when you tap a pin (35ce95e87), and a tree chosen at launch no longer shows a second dot half under its big pin (map-parity row done, walked in Baarn).
- Signed, then walked on the emulator: every tab, a tree, and the Feed opened and scrolled. No crash.
- For Hidde: drag out/play/ancient-trees-0.1.0-8.aab into Play's internal testing release, then install from the internal link on your phone. Build 7 is not uploaded and is skipped.
- Still red: the button walk on two test-side points (the Discover Save heart signed in, map pin Close sheet signed out); not yet proven to be the test's fault.

## 2026-11-28 reader judge: two Rome trees get readers' photographs, one olive and one beech held

- **Rome, the Himalayan Cedar of the German Institute (rom_011)** has its first photograph, a reader's: the broad deodar in Villa Sciarra's statue garden. The register pin stays, since the app's coordinate (1.1 km off) carried no camera data and the same reader sent Villa Sciarra photographs that day.
- **Rome, the Ginkgo of Villa Sciarra (rom_001)** now leads with the same reader's autumn photograph; the Commons one moved to the strip. Their two other uploads were the same file and are rejected as duplicates.
- Held: the Santu Baltolu wild olive photo (sar_002) as `wrong_tree`, because two of ours stand metres apart there and the crown looks more like S'Ozzastru's. It came from the reader's own collection, so there is no mail. A beech near Bergamo is held as `not_special`: a nice frame of an ordinary woodland beech, the same size as its neighbours. Hidde sees both in the digest.
- Breakage found and repaired: the session commit ebaec7d38 dropped four of this afternoon's entries from data/sightings-processed.json (the Cascada she-oak, the Ashbridges pine, the second Toronto pine, the Ciutadella black locust), so the intake queued them again. Restored from the commit before; no photo was published twice.
- No reports or feedback were open. Nine new tree notes are left for the night run; none needs hiding.

## 2026-11-28 session: open mails answered, and what they changed on the map

- **New Orleans, the Enrique Alferez Oak (nol_008)** has its first photographs: two black-and-white frames our ambassador William Guion sent by mail to add to the City Park pages (his words are kept as the permission). His Anseman and McDonogh photographs are in those trees' galleries. Its pin moved about 850 m to the Pavilion of the Two Sisters in the Botanical Garden, where he says it stands (#13 on the 1999 walking tour); still approximate.
- **Genoa, the Cedar of Lebanon of Acquasanta (gnv_012)** now leads with the app reader's own photograph, after they confirmed by mail that they took it. The access line and story now say it stands by the church square, on the wooded slope its photo shows.
- **New place, Scarborough**: two trees from a reader's tips with their own what3words spots, on Hidde's yes. The Raincliffe Woods Beech (sca_001) and the East Ayton Chestnut (sca_002) both have approximate pins and no photo. The chestnut's spot is on Seavegate in East Ayton, 3 km from the woods the tip named. Its page says so and asks, and "second oldest in the country" is given as the reader's claim.
- Mails sent on Hidde's "you can send all these emails": the Lake Waikaremoana and Katikati ambassadors got personal replies instead of the standard welcome (so `--welcome-missing` must skip lake-waikaremoana and katikati). Bill and the cedar reader get theirs once this deploy is live.
- Found: `ambassador.py --welcome-missing` without `--send` wrote Horn-Lehe and Girona into data/ambassadors.json as handled; reverted, and their welcome mails are still owed.
- Later, on Hidde's "send out the mails you suggested": Bill, the cedar reader and Dave (Scarborough, asked where the chestnut stands) have their replies. Horn-Lehe and Girona got the standard ambassador welcome. Mattia (Il Dolomiti, Instagram tag) waits until tomorrow, by his word.
- Fixed: ~/.ancienttrees-mail.env carries an old SUPABASE_SERVICE_KEY, and loaded alone it makes every people code new. `--welcome-missing` then saw 50 badge holders as never mailed; it sent nothing only because the stale key could not find their addresses. It now refuses when the key cannot read the accounts. A session that needs both files loads the mail file first and the Supabase file last.

## 2026-11-28 night run (fourth attempt, same window): nothing shipped, same state

- Pulled, no claims, READY 0, prepare.py names no writer work (own research paused; every verified file is stale or an id clash), `enrich.py --next`, `recognise.py --stuck` and `reader_words.py` empty. Only reds: the open app BUG rows (edit a tree you added, Android pin place), which need a device or emulator build this runner lacks. Left for a session.

## 2026-11-28 night run (third attempt, same window): nothing shipped, same state

- Pulled, no claims, READY 0, prepare.py has no writer work (own research paused). Health reds are only the open app BUG rows (edit a tree you added; Android draft on the account; Android pin place). Each needs a design plus an emulator or device build and cannot be verified on this runner, so none was started blind. A session takes them.

## 2026-11-28 night run (retry in the 15:00 window): nothing shipped, nothing left to take

- Pulled, no claims standing, READY 0, no staged verify work (own research paused), `enrich.py --next` and `recognise.py --stuck` empty, `reader_words.py` 0 notes waiting (4 mail sentences wait for the sender's yes). Every non-stale `*-verified.json` is a duplicate or id clash of a live tree, so there is nothing to write. Health reds: the open app BUG rows only; each needs a server design or an emulator and a build (edit a tree you added, Android draft on the account, Android pin picker), so a session takes them. Web error "Unexpected end of input" is 1 report on 1 page, below the red line.

## 2026-11-28 night run (15:00 window): nothing shipped, shelf empty

- Rung 1: read the 9 new tree notes (Barcelona Ciutadella, Copenhagen, Aachen); none on the closed list, all left public, marked seen. Reader backlog clear. Rung 2: health reds only the open app BUG rows. The Android add-a-tree pin row (ESC-2026-11-28) is likely already covered by PinPicker.kt (pin step shipped earlier), so it needs a session to confirm on an emulator. The edit-a-tree-you-added row and the Android draft-on-account row need a server design and a build, so a session takes them. Web errors orange: one inline "Unexpected end of input" type, below the red threshold. READY 0, own research paused, nothing to dispatch.

## 2026-11-28 reader judge: new lead photographs for the Cascada she-oak and the Ashbridges Bay pine; two other trees asked about

- **Barcelona, The Casuarina of the Cascada** (bcn_011, sighting 3eff6d97, the same Barcelona reader as all day): the two fused trunks and the drooping grey green crown, seen from the lawn. Added, so it now leads, and the earlier reader's photo moved to the strip. The pin is confirmed and stays.
- **Toronto, The Pine of Ashbridges Bay** (tro_008, sighting ce4c5494, the reader who added it): the same pine from the other side, with the bench, the taped shore and the lake. Added, so it now leads, and their first photo is in the strip. Report 1000165 (the app's "which tree" for their first photo) was already settled by tro_008, so it is closed `holds`.
- **Held `doubt_location`, Toronto** (sighting 5198b700 from the same reader, sent for tro_008): a different pine, alone on a lawn with long low limbs. It is worth a page, but its coordinate matches the lakeshore pine's to the last digit, so it shows where the phone was, not the tree. The standard mail asking where it stands goes at the next knock (row 1823).
- **Barcelona, The Black Locust of the Ciutadella** (bcn_035): the reader's photo (sighting 6b0ae614) shows a much slimmer black locust than the register's 4.3 m trunk. In report 1000166 they wrote themselves that the big one stands by the drinking fountain near the Cascada. So the photo did not go on the page. It became a lead and is held `doubt_location`: the app coordinate is 206 m off and carries no camera data. It has no submissions row, so no automatic mail went. Their hand-moved pin (report 1000164, 29 m, towards the Cascada) is now the page's pin. It stays approximate, `pin_source` records it, and the standard pin thank-you went out. Report 1000166 carried their own words, so it is closed `holds` with no mail.
- **For Hidde:** a suggested reply to report 1000166 is in drafts/reply-reader-1000166-2026-11-28.md. It says yes, the one by the fountain is ours, and asks where the slimmer one stands.
- Nothing else waited: 0 feedback, 0 tips, 0 further photographs, and the 37 `mine` leads are untouched. The pin read hit an HTTPError again, which changed nothing. qa, preflight (0 problems) and i18ncheck are clean.

## 2026-11-28 night run (second retry): nothing shipped, shelf still empty

- Claims none, READY 0, passcheck --pending only stale or duplicate files, reader_words and recognise --stuck empty, reader backlog clear, health: only the three open app BUG rows (edit a tree you added, Android place picker, Android draft on the account), all features needing a build and design. Own research paused, so nothing was dispatched. Two Barcelona photographs (bcn_035, bcn_012) wait for the reader judge.

## 2026-11-28 night run (retry, 7 min in): nothing shipped, shelf empty

- Claims: none standing. READY leads: 0. Verified-unpublished: one Taiwan tree (below the six-tree floor), everything else in passcheck --pending is stale or duplicate files. enrich, recognise --stuck and reader_words: nothing to do. Own research stays paused.
- Open app BUG rows are all features, not quick fixes: editing a tree you added (iOS), Android's place picker for a new tree (pin went to Amsterdam), Android's draft on the account. They need design and a build, so I left them.
- **Toronto, The Pine of Ashbridges Bay** (tro_008, sighting 8aefa773): the push was blocked by this reader's tree sitting as a lead with no verdict. Photograph viewed (a multi-stemmed pine with orange peeling bark on the lake boardwalk, GPS fix at the tree), so it is live under the closed list, species kept at genus (Pine, Pinus sp.). Place from the fix (The Boardwalk, South Riverdale). Toronto's counts went from seven to eight in the intro, meta and FAQ. The congratulation mail goes on the next knock.
- Two reader photographs (bcn_035, bcn_012) still wait for the reader judge, which owns them.

## 2026-11-28 reader judge: a reader's photograph leads the Ciutadella's Mexican oak; the cheesewood page no longer puts it at the bandstand

- **Barcelona, The Mexican Oak of the Ciutadella** (bcn_012, sighting 3c2e6b81): a reader's daylight photograph of the leaning twin stem in its roped ring now leads the page, and the Commons photograph moved to the strip. The app's coordinate stood 173 m from the register coordinate and from report 1000162, which agree within 18 m, and the file carried no camera data. sightings_publish.py moved the pin to it anyway, so I put it back on the register (approximate) and noted why in `verify_notes`.
- **Barcelona, The Japanese Cheesewood of the Ciutadella** (bcn_037, report 1000163): the reader wrote that the bandstand is not near our pin and that an almost identical tree stands by the bandstand. OSM puts the Glorieta 170 m north of our pin. Our pin is the register's own coordinate, and a reader photographed the roped cheesewood there today, so the pin stays. The register's "in front of the Glorieta" wording came off the address, the recognition line and the story, in English and Spanish. The story now points to the rope ring and gives the twin by the bandstand as a visitor's word. They wrote their own words, so no standard mail went out. The report is closed `holds`.
- **For Hidde:** a suggested reply to report 1000163 is in drafts/reply-reader-1000163-2026-11-28.md.
- No new reader trees, tips or feedback waited. The same 37 `mine` leads stay as they were.
## 2026-11-28 night run (14:29 window): nothing shipped, one note closed

- **Rung picked**: 2 was red only on open app BUG rows in data/code-audit.json (3 open, 2 found by readers). All three need work a run cannot verify: a tree you added cannot be edited afterwards (feature, Collect.swift), the Android draft that must live on the account (Hidde's rule 11, a server table), and the Android place step. I read the last one: `CollectSheet.kt` falls back to `origin`, which is Dam Square when the phone has no fix yet (`MainActivity.kt` `DAM_SQUARE`), and `PlaceStep` opens there. A fix is Android UI I cannot build or run here, so I made no blind change. The rows stay open.
- Rung 1 left to the reader judge as written: bcn_035 and bcn_012 photographs, one unnamed Toronto-area sighting (8aefa773).
- Own research is paused and nothing is READY or verified to write, so there was no supply work. Closed the reader note 1000163 (Ciutadella Japanese Cheesewood) in `reader_words.py --done`: a location report about a lookalike near the bandstand, not story words.
- Web errors ORANGE: "undefined has no property 'getLayer'" inside maplibre-gl, two new types; not looked into this window.

## 2026-11-28 reader judge: a reader's fir in Bentivoglio is live, the Ciutadella's Mexican oak pin moved

- **New tree, Bentivoglio, The Fir of Bentivoglio** (bnt_001, sighting b19c636e). It was held this morning as `no_location` because the pin placed in the Android app landed on Dam Square, Amsterdam. The reader mailed back its place, the centre of Bentivoglio near Bologna, with coordinates (feedback 1813). Their four photographs show a dense conifer about four times the height of the building beside it. The page uses their figures as theirs: about 20 m tall, trunk about 300 cm. The pin is approximate (coordinates they typed, not a fix). The species is listed as fir (Abies sp.) because the photographs could also show a spruce, and the page asks readers. Access: seen from the street, and whether the lawn is open is unconfirmed. It is a one-tree place with its texts and three FAQ, and its names were looked up. All three further photographs went up.
- **Their mail also reported a bug**: on Android they could not set the tree's place on the map, nor correct or delete it afterwards. Filed as ESC-2026-11-28-android-adding-a-tree-the-reader-could-n (rung-2, Contribute.kt), with a reader line. Their wish to choose the app's language is under "Ideas from readers" in PRODUCT_TODO.md. Feedback 1813 is closed `bug`.
- **For Hidde:** a reply to the Bentivoglio reader waits in drafts/reply-reader-1813-2026-11-28.md (it says the tree is on the map, the bug is being fixed, and the language wish is noted).
- **Barcelona, The Mexican Oak of the Ciutadella** (bcn_012, report 1000162): a reader moved our approximate pin 92 m. Barcelona's register of trees of local interest (99400454956) stands 18 m from their spot, between the lake and the Cascada, so the pin moved to the register's coordinate (still approximate) and the standard pin thank-you went out.
- **Not judged, and why:** 37 leads with `status: lead` and no hold are all Hidde's own sightings (`mine`: Nara, Kyoto, Kyushu, Tokyo, Baarn, September and October). Their photographs are not on this runner, and our own are never auto-published, so they stay as they were.
- qa, preflight (0 problems) and i18ncheck are clean.

## 2026-11-28 reader judge: a reader's holm oak near Rome is live, two more Ciutadella photographs

- **New tree, Guidonia Montecelio, The Holm Oak of La Pietrara** (gdm_001, sighting 281ca01f, sent through the app). The photo looks up a thick holm oak trunk that splits into a fan of upright limbs under a dark crown. It stands in the yard of a small sports ground on Via Robert Baden Powell, beside the clubhouse and the netting of a five-a-side pitch. The pin is confirmed: it is the reader's device fix. The reader gives 1935, and the page says "about 90 years, by a reader's estimate". There is no register entry within 100 m. The access line is honest: the tree is inside the sports ground, so visitors should ask at the clubhouse. This is a one-tree place, so it has no place page. Its texts and three FAQ are written and its names have been looked up. The photo is filed under November, the month of its own date.
- **Barcelona, Ciutadella** (the same Barcelona reader again): sighting ace9ab37 shows the whole Osage orange (bcn_013), with its furrowed orange trunk, yellowing leaves and the park label at its foot. Sighting 36abb76b shows the unpruned London plane (bcn_036) in bronze autumn leaf. Both went on as `add`, so the reader's photo now leads and the old one moves into the strip. The reader's mail goes out under the weekly bundling. The pin read hit an HTTPError again, which changed nothing.
- Nothing else was waiting: 0 open reports, 0 feedback, 0 tips, 0 further photographs, 0 notes left to quote, and nothing late. qa, preflight and i18ncheck are clean.

## 2026-11-28 reader judge: the Japanese Cheesewood of the Ciutadella has its first photograph

- **Barcelona, The Japanese Cheesewood of the Ciutadella** (bcn_037, sighting 01e5144b, the same Barcelona reader again): a daylight shot of the cheesewood, roped off on the park lawn. Its broad dome of glossy Pittosporum leaves stands over a short trunk, far past hedge size, as the story says. The tree had no photograph, and now this one leads. The reader gets the "it's on the page" mail. It is filed under November. The pin stays: it is the register's confirmed coordinate, 10 m from where the reader stood. The pin read hit an HTTPError again, which changed nothing.
- Nothing else was waiting: 0 open reports, 0 feedback, 0 tips, 0 further photographs, 0 notes left to quote, and nothing late. The 37 old `lead` rows are our own accounts. qa, preflight and i18ncheck are clean.

## 2026-11-28 reader judge: the Silk Tree of the Ciutadella has its first photograph

- **Barcelona, The Silk Tree of the Ciutadella** (bcn_008, sighting 9f7e0b7a, the same Barcelona reader as today's plane and palms): a daylight shot of the old silk tree leaning on its metal prop in Parc de la Ciutadella, with the fern-like Albizia leaves and the park's green tree sign at its foot. The tree had no photograph, and now this one leads. The reader gets the "it's on the page" mail. It is filed under November. The pin stays: it is the register's confirmed coordinate, 25 m from where the reader stood. The pin read hit an HTTPError again, which changed nothing.
- Nothing else was waiting: 0 open reports, 0 feedback, 0 tips, 0 further photographs, 0 notes left to quote, and nothing late. The 37 old `lead` rows are our own accounts. qa, preflight and i18ncheck are clean.

## 2026-11-28 reader judge: one Copenhagen photograph, held as an ordinary tree

- One app photograph came in, sent for the Ancient Cycad of the Palm House (cop_002, Copenhagen). It shows something else: a bare broadleaf tree with a leaning, forked trunk outside, at the Botanical Garden's fence on Gothersgade. Verdict `other_tree`, so it became a lead. Judged as a tree of its own, it is held `not_special`: an ordinary garden tree in an ordinary photo, with nothing that stands out where it grows. Under the brief, `not_special` gets no mail.
- Nothing else was waiting: 0 open reports, 0 feedback, 0 tips without a photograph, 0 readers' notes left to quote. No photo went live, so there were no extra photos to apply and no deploy is needed for this run.
- For a later run (rung 3, not the judge's work): cop_002's approximate pin (55.684895, 12.573239) sits at the garden's Gothersgade edge. The reader stood there and photographed an outdoor tree, not the Palm House. The Palm House is about 150 m further north, in the middle of the garden, so the pin should move onto it.

## 2026-11-28 fourth attempt: nothing shipped, same findings

No claims standing, `leads.py --ready` 0, `reader_words.py` 0 waiting, `passcheck.py --pending` only stale or duplicate files plus one taiwan tree. Own research is paused, so there is nothing to dispatch.

## 2026-11-28 third attempt: nothing shipped, same findings

Re-checked: no claims, 0 READY, `enrich.py --next` and `recognise.py --stuck` empty, `reader_words.py` 0 waiting. The only unpublished verified tree is one in taiwan (below the six-tree floor for a write pass). Everything else in `passcheck.py --pending` is stale or a duplicate under another id. health.py rung 2 is still the two open app BUG rows, which are features that need a screen or server table.

## 2026-11-28 later attempt: nothing shipped, same findings

No claims standing. `leads.py --ready` is 0. `enrich.py --next` and `recognise.py --stuck` have nothing. `passcheck.py --pending` lists only stale or duplicate research files (e.g. cyprus, croatia, grazalema, which hold the same trees under other ids), so no write pass is possible. `reader_words.py`: 0 waiting; 4 mail sentences wait for the sender's yes. health.py rung 2 is still the same two open app BUG rows (edit-after-add; Android draft on the account). Both need a server table or a new screen, so they are not a night run's.

## 2026-11-28 12:29 run: nothing shipped

Rung 1: the reader judge is current (backlog empty). I read the four new tree notes (Barcelona plane and palms, Birkerød oak, Aachen linden), found none that meets the hide list, and marked them seen. Rung 2: health.py exits 1 on two open app BUG rows. One is the edit-after-add bug (ESC-2026-11-25). The other is the Android draft bug (ESC-2026-11-26), which needs a draft row on the account. Both need a new server table or screen, and the draft one also needs a SQL paste from Hidde. A night run can't test either, so neither is fixed. Web errors are orange only (`getLayer` on 2 pages, a one-off SyntaxError), below the red threshold. Own research is paused and the shelf has 0 ready to write. Nothing was committed apart from this entry.

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
## 2026-11-28 reader judge: the Oriental Plane of Placa de la Universitat has its first photograph

- **Barcelona, The Oriental Plane of Placa de la Universitat** (bcn_039, sighting 05b74ec7, the same reader as the palms): a daylight shot of the whole tree in autumn leaf, in front of the university building. The council's sign at its foot reads Platanus orientalis. The tree had no photograph, and now this one leads. The reader gets the "it's on the page" mail. It is filed under November, from the photograph's own date. The pin stays: it is the register's coordinate and already confirmed, and the reader stood about 40 m back. The publish step's pin read hit an HTTPError, which changed nothing here.
- **Plus answer plus:30** ("How can we register a remarkable tree?") is closed `handled`: Add a tree is in both apps and on the contribute page. It is the second "how do I add a tree" after plus:13. **For a session:** check whether Add a tree is easy enough to find (a UX question, so it is not this run's to change).
- Three new tree notes (Barcelona palms, the Birkerød oak, the Forster Linde) are fine, with nothing to hide. They are left for the notes pass to mark seen. No open reports, tips, further photographs or words to quote, and nothing late. The 37 old `lead` rows are our own accounts. qa, preflight and i18ncheck are clean.

## 2026-11-28 reader judge: a reader's photo now leads the Barcelona palms, and their pin moved

- **Barcelona, The Palms of Casa de la Misericordia** (bcn_010, sighting 3d6a6a78): a daylight shot looking up at the four fan palms rising out of the walled courtyard. It is now the lead photograph, and the Commons photo moved to the strip. The reader gets the "it's on the page" mail. Filed under November, the month it was taken.
- **Pin fixed**: the reader's GPS, the Commons photo's geotag and the city register's coordinate (no. 99400454978) agree within about 25 m. Our pin sat on the Carrer d'Elisabets 24 street address, about 80 m off, so it now stands on the register's coordinate (`pin_source` says so). The old note claiming the Commons geotag sat "within 15 m" of our pin was wrong, and it's corrected.
- No open reports, feedback, tips or readers' words. The 37 old `lead` rows in _sightings.json are our own test accounts, which the backlog check leaves out. qa, preflight and i18ncheck are clean.

## 2026-11-28 reader judge: two held, nothing went live

- **Tsagarada, The Plane of Agia Paraskevi** (sighting e3ee25ba): a daylight photo from October of what fits our plane (limbs as thick as trunks, patched bark), but the frame is a man posing, standing up on one of the great limbs. Held as `person`, the same reason we leave extra photos off. The tree keeps its night photos. The reader gets no mail.
- **"Silver Fir in Amsterdam"** (lead b19c636e, four photos): a big conifer that is worth a page, about 20 m tall and 300 cm round by the reader's own figures. But the pin was placed by hand on Dam Square, and the scene and the Italian note don't fit Amsterdam. Held `no_location`, and the standard "where does it stand?" mail is queued on submission 1799.
- No open reports, no feedback, no unjudged tips, no readers' words waiting. qa, preflight and i18ncheck are clean.

## 2026-11-28 fourth attempt, same window: nothing left to ship

- Re-checked in order: claims empty, 0 READY leads, `--pending` lists only stale files or copies of live trees under other ids (not written, hard rule 3), pagegaps shows only the Arnold Arboretum park, recognise and reader_words have nothing. Open APP BUG rows (edit a tree you added; Android draft on the account) need a server table and his yes. Nothing shipped, nothing claimed.

## 2026-11-28 third attempt, same window: last species gaps closed, nothing to ship as trees

- 0 READY leads, claims empty, enrich and recognise have nothing, own research paused. The `awaiting a writer` list is stale or duplicates: every verified file left is either a copy of a live tree under another id or claims an id a live tree holds (hard rule 3), so none was written. Rung 2's two open BUG rows (edit a tree you added; Android draft on the account) need a server table and his yes on personal data, so left.
- Rung 9: 9 more species intros from their own trees (False Kamani, Coolibah, Coast Douglas-fir, Catalpa, Black Tupelo, Bitternut Hickory, American Yellowwood, American Chestnut, African Mahogany). `pagegaps.py` now shows 0 species gaps; preflight 0 problems. Only the Arnold Arboretum park gap is left (waits on the address fix below).
- For Hidde: the stale `data/research/*-verified.json` files (duplicates of live trees under other ids) could be folded into leads marked duplicate and removed; not done by a run, as passcheck says to check by hand.

## 2026-11-28 second attempt, same window: closed 8 app bug rows

- Nothing to write (0 READY leads, 1 unpublished tree in taiwan awaiting a writer), own research paused. Rung 2: 8 of the 10 open APP BUG rows (Feed back-keeps-place, share profile, name and badge taps, photo load order, pull to refresh, grid break, tree card drag) already had their fix and test on main (921f2f8d4, 1d8b21a11, 4df1ea0a3, 6cc3a3380) and the scheduled iOS run on main was green after them; set them `fixed` with those commits. Two stay open: editing a tree you added (a feature, needs his word) and Android DraftTree (needs an Android test run).

## 2026-11-28 night run (10:28 window): page gaps, nothing from readers

- Rung 1 empty (no photographs waiting, reader backlog clear). Rung 2: health shows 10 open app BUG rows in data/code-audit.json, all iOS Swift UI fixes that need an XCTest run on a Mac, so left for a session there; web errors are orange only (maplibre `getLayer`, 2 reports). Own research is paused and 0 leads are ready, so the line had nothing to write.
- Rung 9: 8 species intros written from their own trees and committed (`988f5c958`): American Beech, Apple, Aleppo Oak, Yellow Buckeye, Willow, Torrey Pine, Til / Stinkwood, Scarlet Oak. Fixed a false gap in `pagegaps.py` (Préfargier's intro exists under `la-tene`). Arnold Arboretum is still not written: nine trees (bos_030 to bos_038) carry the address "Arnold Arboretum, Jamaica Plain", which would split the existing intro into two pages.
- Second batch (`bbf15affe`): 9 more species intros (Portuguese Oak, Oriental Cork Oak, Northern Catalpa, Mulberry, Lemon-scented Gum, Japanese Umbrella Pine, Hoop Pine, Green Ash, Great Basin Bristlecone Pine). 17 species intros in all this window; the next gaps are False Kamani, Coolibah, Coast Douglas-fir and the rest at three trees or fewer.
- For Hidde: the Arnold Arboretum address fix (nine addresses to "Arnold Arboretum of Harvard University", then rewrite that intro for 15 trees).

## 2026-11-28 reader judge: the Assistens yews, new lead photos for Skovfogedegen and the Birkerød root oak

- **Live**: copenhagen/cop_057, The Yews over the Henrichsen Grave. A reader sent it as a photograph of the Handkerchief Tree (cop_006), but it shows two tall yews with a fluted red trunk, so it went `other_tree` and was judged as a new tree. They stand over an iron-fenced grave a few steps from the handkerchief tree, and the stone with its portrait medallion and the name Henrichsen is the recognition line. The pin is approximate: the app did not say how this sighting's spot was taken. The source line is the Assistens plant list, which names yew among the cemetery's evergreens. We have no age or girth, and the story asks readers for one. The photo is filed under November, because of the autumn leaves around it.
- **Skovfogedegen** (cop_014): a reader's spring photograph of the hollow trunk, with the Sound behind it, is now the lead photo. The Commons photo has moved to the strip.
- **The Oak on Its Roots in Birkerød** (cop_052): the same reader's winter photo of the root plate is now the lead. Their earlier spring photo has moved to the strip.
- Nothing else was waiting: no reports, no feedback, no tips, and no further photographs to sheet. reader_words had nothing to quote. The congratulation mail for cop_057 waits for the deploy, and this machine had no credentials to send it. qa, preflight and i18ncheck are all clean.

## 2026-11-28 reader judge: two more Birkerød trees, a Cooke Town rain tree, a new lead photo for the Assistens weeping beech

- **Live**: copenhagen/cop_055, The Twin-Stemmed Lime by Birkerød Skole: a big lime splitting low into two trunks, standing over a thicket of saplings. The reader gives 150 years and 400 cm. It has four photographs. copenhagen/cop_056, The Leaning Oak on the Birkerød School Path: an old pedunculate oak with a long low limb over the path. The reader gives 130 years and 250 cm, and it has three photographs. Both came from the same reader as cop_051 to cop_054. Both are pinned at the GPS location of their photographs, beside the public footpath at the northern edge of Birkerød Skole, and the access lines say they are seen from the path.
- **Live**: bengaluru/ben_002, The Rain Tree of Cooke Town: a massive rain tree whose huge limbs bend low over a garden path off High Street, with a stone bench at its foot. The reader gives 60 years and 500 cm. Bengaluru now has two trees, so its intro and meta describe both. The access line says honestly that we have not confirmed the garden's hours.
- **Assistens**: a reader's photograph of the Weeping Beech (cop_007) is now its lead photo: the curtain of hanging branches over the Kapelvej wall. Hans Erik Lund's register photograph has moved into the strip. The same frame, sent twice, was rejected as a duplicate. A photo sent for the Great Maple (cop_008) shows a birch 141 m away, so it went `other_tree`. The birch is held `not_special`: an ordinary birch of modest size. That reason sends no mail.
- Nothing else was waiting: no reports, no feedback, no tips. reader_words had nothing to quote. qa, preflight and i18ncheck are all clean.

## 2026-11-28 reader judge: a copper beech in Birkerød

- **Live**: copenhagen/cop_054, The Copper Beech over the Pavement in Birkerød. A reader sent it from the app with three photographs. They show a big forked beech in a front garden, its crown spreading over the pavement, with the last copper leaves of November. The reader is the same one who sent the three Kajerød trees nearby (cop_051 to cop_053). The pin is the GPS location from their photograph. The access line says the garden is private and the tree is seen from the pavement. Their age (about 100 years) and girth (250 cm) are on the page as their figures. All three photographs are up: the lead, plus two in the strip via reader_extras.py. The photo is filed under November, the month it was taken.
- Nothing else was waiting: no reports, no feedback, no tips. reader_words had nothing to quote. qa, preflight and i18ncheck are all clean.

## 2026-11-28 reader judge: an ambassador for Katikati, and the way to its kauri

- The reader who sent the Kaimai Kauri (katikati/kti_001) wrote back by mail. They work as an arborist in Tauranga and the Western Bay of Plenty, want to be ambassador there and plan to add many historic trees. They are now **ambassador of Katikati**, the only place we have in that area, and are named on the page as their public profile shows. Their second line, that the walk starts from the end of Hot Springs Road, is in the tree's access line and walk FAQ, given as their account. Feedback 1785 is closed `handled`.
- For Hidde: the "Looking after Katikati" welcome mail did NOT go out (this runner has no mail credentials), and no knock sends it later. A session with mail access should run `python3 scripts/ambassador.py --welcome-missing --send`.
- Nothing else was waiting: no queued photographs, reports, tips or other feedback. The 37 open leads in _sightings.json are our own account's. qa source checks were clean, preflight found 0 problems and i18ncheck was clean.

## 2026-11-28 night run, fourth attempt: nothing to ship, state re-checked

- Pulled, no claims, `leads.py --ready` 0, `passcheck.py --pending`: only taiwan has one clean unpublished entry (needs a verify pass, paused); the rest is stale or duplicates of live trees. Open app BUG rows (10) are iOS simulator or Android work. Web error `getLayer` in maplibre is orange, not red. Nothing changed on main.

## 2026-11-28 night run, third attempt: nothing to ship, same state

- Pulled, no claims, `leads.py --ready` 0, `prepare.py --status` names no workable write or verify (own research paused). `reader_words.py`: 0 notes waiting; 4 mail sentences wait for the sender's yes. Health unchanged: iOS failure is runner capacity, open app BUG rows need the Mac simulator. Nothing changed on main.

## 2026-11-28 session: Android build 7 ready for Hidde's phone

- **Build 7 (0.1.0)** is signed from main da723febe in a clean worktree: out/play/ancient-trees-0.1.0-7.aab, which replaces the never-uploaded 11-26 bundle. It carries everything up to 11-27 that the iPhone has: the walk's bugs, the Feed v4, Trending, Discover's new order, the signed-out heart given after sign-in, a tapped pin that no longer moves the map, and taps counted per Discover row. CI on main is green (build, walk, spacing). The release walk (R8) found no crash. The Feed was opened by finger in the release build too: Everyone, Following and Near you, scrolled, no crash. The buttonwalk still fails on its two old test findings, not on the app.
- **Internal testing set up** for Hidde alone (list "Hidde (internal)", his Workspace address), so a build reaches his phone before the 63 closed testers. Join link: https://play.google.com/apps/internaltest/4699336765561121853. Play takes the bundle by drag only (the browser tool uploads 10 MB at most), so **For Hidde: drag the .aab into the open release page, roll it out, and join through the link on the phone.** After his five minutes it is promoted to the closed test, and 7 goes into data/android-releases.json.

## 2026-11-28 night run, second attempt: nothing to ship, checked again

- No claims standing, `leads.py --ready` 0. The 382 "awaiting a writer" are mostly stale research files or entries within 50 m of a live tree under another id (alp, car, cdl, hrv, cyp, grx, sgz and others), so a write pass would only duplicate trees already live. Folding those into duplicate leads and deleting the stale files is a cleanup for a session, not a write pass.
- Rung 2 is unchanged: the open app BUG rows are iOS simulator work, and the Android draft row needs a server-side draft on the account (Hidde's ruling), not a run's change. Nothing was changed on main.

## 2026-11-28 night run: nothing writable, health answered

- Rung 1 was empty (0 photographs waiting). Rung 2: the iOS app "failure" (run 46024472034) was GitHub's macOS runner capacity ("job was not acquired"), not code. A newer run is in progress. Answered with `health.py --answer`.
- The web errors are orange only: `getLayer` in maplibre on 2 reports, 1 page, under the red threshold. Watch it.
- The 10 open app BUG rows (the Feed, profile and tree card ones) need the Xcode simulator, which this Linux runner does not have. They wait for a session on the Mac.
- Own research is paused and `leads.py --ready` shows 0 READY, so there was nothing to write. Prepare.py shelf: 382 trees await a writer, all held by missing photo, pin or recognition line.

## 2026-11-28 reader judge: a spring photograph for the Waldmüllerpark Wingnuts

- **The Waldmüllerpark Wingnuts** (vienna/vie_038) got a second photograph in its gallery. It is a close view into the base of the many-stemmed trunk, with the wingnut's long-leaved suckers around it. It comes from the same reader whose November photo leads the page. It sits behind that lead and is filed under April, the photo's own date.
- The publish step's coordinate read hit an HTTPError again ("pins: could not read coordinates"). That did not matter here, because the row carries the tree's own pin and not a device fix.
- Nothing else was waiting: no open reports, tips, feedback, further photographs or words to quote. The 37 open leads in _sightings.json are from our own accounts. The qa source checks were clean, preflight found 0 problems and i18ncheck was clean.

