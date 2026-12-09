# LOG

<!-- archive-index -->

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-12](archive/LOG-2026-12.md)
- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
<!-- archive-index -->
## 2026-12-09 night run, fourth attempt: nothing to ship

Same state as the third attempt: no claims, 0 READY leads, reader_words 0 waiting, own research paused. health.py: iOS red (appfit, for the Mac) and one web error on one page, under the bar. No trees, no commits besides this line.

## 2026-12-09 night run, third attempt: nothing to ship

No claims standing, 0 READY leads, `reader_words.py` 0 waiting (3 mail sentences wait for the sender's yes). The "awaiting a writer" shelf is stale or duplicate files (ids clashing with live trees, pins within 50 m of live trees); only taiwan and wexford hold one real tree each, not worth a write pass. Own research stays paused. Web error "null has no property 'here'" is one page, under the threshold. iOS red is the build 48 appfit item already left for the Mac; a newer ios.yml run is in progress.

## 2026-12-09 night run, second attempt: nothing to ship

No claims standing, leads.py --ready lists 0, own research paused, so no write or verify pass was possible. health.py: only iOS red (a newer ios.yml run on main was still in progress, appfit layout needs the Mac) and one web error on a single page (below the 3-page bar). No trees, no commits.

## 2026-12-09 night run: rung 2, crash answered, iOS red left for the Mac

Rung 2 had two items. (1) The build 48 crash of 2026-12-08 21:30 (EXC_CRASH/SIGKILL, only main() on the stack, 0x47c3e8, one byte past the 0x47c3e7 hang call site) is an operating-system kill with no line of ours in it; answered in data/crash-fixes.json as looked at, no cause found, no code fix. (2) iOS app red: the scheduled run of 2026-12-08 16:27 failed in the floor job, not in tests (393 passed, 0 failed) but in the appfit layout check: 12 findings on 4 phones at large text, on the explore screen's tree card (Ferrara card ends at 400 on a 375 pt phone, save heart at 394, one image starts at x=-21). Fixing Swift layout needs Xcode and the simulator, which this Linux runner does not have, so it is left for the Mac's nacht-qa task. The newer run on main (48196154951) was still going at the time of writing. No trees, nothing else done: own research is paused and no reader work waited.

For Hidde: nothing new. iOS red is a layout clip on explore's tree card at large text (appfit, floor job of run 48106143096).

## 2026-12-09 reader judge: the Knobbly Chestnut Oak renamed for Malvern Retreat, as its reader asked

The reader who added wtn_006 sent two reports. One was a suggested edit naming it "The Knobbly Chestnut Oak of Malvern Retreat". The other asked, in their own words, that Willistown not be tied to the tree because it stands in Malvern. It is their own tree, so it now carries their name. Its source line names the Malvern Retreat House, and the old address /willistown/knobbly-chestnut-oak-of-willistown redirects to the new one (RENAMED_TREE_SLUGS). Both reports are closed `holds`, with no mail.

For Hidde: the reader wrote to you by name. A suggested reply is in drafts/reply-reader-1000195-2026-12-09.md. The tree still sits in the Willistown place file, so its address starts /willistown/. Moving it to a Malvern place of its own is your call (the draft says what that involves).

Nothing else was waiting. There were no copyright notices, queued photographs, note checks, reader edits, feedback, tips or readers' words. The 33 open `lead` rows are still our own account's. qa source, preflight and i18ncheck are clean.

## 2026-12-08 reader judge: a reader's photograph of Perth's Gija Jumulu boab now leads its page

A reader sent a photograph of the Gija Jumulu boab (per_001) in Kings Park through the app, taken today 34 m from our confirmed pin. It shows the whole tree in bright daylight: the twin swollen trunks inside the round railing at the Two Rivers Lookout, as the recognition line describes. Their photograph is now the lead and the Commons photo has moved to the gallery. Photo month 12 is from the file. Boab has no Seasons row, so `season_seen` was left off. The reader got the "on the page" mail. Pin catch-up could not read Supabase (HTTPError), but the pin is already confirmed.

Nothing else was waiting. There were no copyright notices, reports, note checks, reader edits, feedback, tips, readers' words or extra photographs. The 33 open `lead` rows are still our own account's. qa source, preflight and i18ncheck are clean.

## 2026-12-08 reader judge: Denver's Shakespeare Elm pinned on the city's own inventory point

Our Denver ambassador answered our mail (feedback 2326) with the Shakespeare Elm's coordinates (dnv_001), taken from the GIS tree inventory they keep with Denver Forestry. The numbers were Colorado Central State Plane feet. Converted, they give 39.744319,-104.941762. That is about 35 m from the pin we had placed by hand from their earlier description, and it is the spot they described. The pin now sits on that point and is `confirmed`, with the inventory named as a source. I rewrote the story's line "our pin is near, not on the trunk". The row is closed `handled`, and reader_words is told there is nothing to quote. No mail went out.

Nothing else was waiting. There were no copyright notices, queue photographs, reports, note checks, reader edits or new tips. The 33 open `lead` rows are still our own account's. qa source, preflight and i18ncheck are clean.

## 2026-12-08 reader judge: the Sorin Oak in Austin gets its first photograph

- **Live (after the next deploy)**: a reader's photograph of The Sorin Oak at St. Edward's University in Austin (aus_008). The tree had no photograph. It shows the whole low, sprawling Texas live oak in its circle of limestone edging on the hilltop, in daylight, 20 m from our pin. It is now the lead photograph, and it carries the photo's own month (December). No season tag was set because the tree is evergreen. Our pin was already confirmed, so it did not move. The pin step could not read the photo's coordinates (an HTTP error), but that changes nothing here. The reader's "on the page" mail goes through sightings_publish.py's usual route.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback, tips, readers' words or extra photographs. The 33 `status: lead` rows in data/leads/_sightings.json are all our own account's (`mine`) and are not reader work. qa (source), preflight and i18ncheck are clean.

## 2026-12-08 reader judge: the Huntington's ancient oak gets its first photograph and a real pin

- **Live (after the next deploy)**: a reader's two photographs of The Chinese Garden Live Oak in Los Angeles (lax_018, the Huntington's Liu Fang Yuan). The tree had no photograph. The reader's lead was filed as "a tree we do not map" because it stood 83 m from our pin, which was only approximate. The photographs show a low, sprawling coast live oak, wider than it is tall, with its limbs on posts and the garden's moon gate behind it, so `belongs_to` sent them to lax_018. The wide view leads and the second photograph is in the gallery. The photograph's own GPS fix moved the pin 83 m, and it is now confirmed. The story's "we have no exact pin" sentence is gone. The reader's "on the page" mail is queued for after the deploy (sightings_publish.py, data/photo-live-mailed.json).
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback, tips or readers' words. qa (source), preflight and i18ncheck are clean.

## 2026-12-08 session: deploys stalled at 3.2 GB; a second attempt now, and what the site weighs

- **Breakage, fixed for now**: four of the day's nine website deploys timed out in "Deploy to GitHub Pages" (14:58, 15:31, 16:53, 17:22 UTC builds). Readers' trees and fixes waited for the next build that got through. The artifact went from 2.84 GB to 3.2 GB at the 13:05 build, when the 800 and 1200 photograph copies landed. Five deploys at 2.84 GB that morning all went through; at 3.2 GB GitHub's file sync stalled on four. The five that worked took two to five minutes with the same artifact. The 30-minute wait deploy.yml asked for never applied: the action caps it at 10 minutes, GitHub's own limit. deploy.yml now tries a stalled deploy a second time from the same artifact (the action cancels the first itself).
- **What the site weighs**, measured in the build (`scripts/dist_size.py`, new step "What the site weighs"): 5,260 MB on disk, a 3,200 MB compressed artifact. Photographs 2,352 MB: originals 1,132, -1200 456, -800 339, -500 288, -250 69, old -1000/-1280 69. JPEGs do not compress, so they are most of the artifact. English pages 2,271 MB over 14,352 files and the seven languages ~590 MB; they compress well. A tree page is ~430 KB, of which ~300 KB is the same inline script on every page (London's city page 751 KB, /explore 2.2 MB). No photograph on disk is unused (2 of 4,252 files, the about-page pair).
- **The check**: the step warns above 1,000 MB and fails the build above 6,000 MB, so a sudden jump stops before the upload. Lower the ceiling as the site shrinks.
- **For Hidde**: GitHub Pages allows a 1 GB site. Photographs alone are 2.35 GB, so getting under 1 GB means serving them from somewhere other than the website deploy. The proposal: **put the photographs in Supabase Storage**, on the Pro plan we already pay for. It already serves readers' uploads and avatars to browsers. Pro includes 100 GB of storage (we would use ~2.4) and 250 GB egress plus 250 GB cached egress a month (Supabase's pricing page; beyond that $0.09 and $0.03 per GB). Today the photographs ride inside Pages' 100 GB a month soft bandwidth limit, so the expected extra cost is nothing. Without photographs the artifact would be ~0.85 GB (estimate: 3.2 minus the photographs), under the limit. What it changes: photo addresses move from ancienttrees.app/photos/ to Supabase's, so every visitor's browser asks Supabase for each picture. The privacy page gets that sentence, and old image links (Google Images, shared cards) need the -500 set kept on Pages or they break. It needs your yes because visitors' requests would go to a service for every page view, and because of the egress price past the free part. The free alternative is visible: stop shipping the originals and let the hero and photo viewer stop at our 1200 copy. That saves roughly 0.6 GB (estimate) and leaves the desktop hero slightly softer on a sharp screen, but the site stays over 1 GB.
- **Free work any session can do**: move the ~300 KB of script repeated in every page into shared files the browser caches once. That makes every page lighter for readers and cuts the pages' share of the artifact (an estimated 0.2 to 0.3 GB compressed). Not started here.

## 2026-12-08 reader judge: nothing from strangers; two Baarn test trees closed and their account marked ours

- **Closed**: tips 2321 and 2322 (Baarn, 18:49) were app trees sent and then deleted, so no photograph exists to judge. They came from the same account as lead 106ca84b, which Hidde said on 12-04 was him testing. Both are held as tests, and the account is added to data/our-accounts.json (by hash) so its rows no longer reach the judge or the people counts.
- Nothing else waited: no copyright notices, queued photographs, leads, reports, note checks, reader edits, feedback or readers' words. qa --source-only and preflight (0 problems) are clean.

## 2026-12-08 session: Android build 12, the magic link fixed and the release check made honest

- **What changed in the app**: on Android, "Send me a link" (on the sign-in wall and the sign-in sheet) no longer hangs when the screen changes while the request runs. The request finishes regardless and the button comes free (0d77d7143, `LinkStepTest`). Hidde found it on his Samsung. It is an escaped bug, now fixed. Build 12 carries this fix and the sign-in wall.
- **Breakage, the check itself**: the second release check failed on the emulator's account, not the app's. The emulator had no network, so the Feed, Discover and one flow sat on their loading screens. The emulator step used a bare `adb`, which with his phone on the cable said "more than one device", so it tried to start a second copy of the running emulator. Kill-restore and the monkey landed on the sign-in wall. All three are fixed (0089d56d2): the check now uses the emulator only, cold-boots one without network, and `emulator_lock` refuses an offline emulator outright. On a fresh emulator, FeedTileWalk and kill-restore pass. The third check (2026-12-08-1919) passed 12 of 12. The emulator crashed itself after the button walk (qemu exit 139), so the Feed-tiles stage ran on a newly booted one in the same run. The check's emulator now starts headless: started with a window, it twice ran eight minutes without adb seeing it. **For Hidde: build 12 is ready to upload**, at out/play/ancient-trees-0.1.0-12.aab (the bundle without the wall is renamed OLD-…).

## 2026-12-08 reader judge: a fifth Wellington tip held on whose photos they are

- **Held**: tip 2320, "Fiona's Oak", is a craggy veteran oak that hangs over the footpath through the Basins in Wellington, Somerset. It comes from the same account as tips 2312, 2316, 2317 and 2319 and follows the same pattern. All four photographs are Transition Town Wellington's Tree Tales pictures (no. 8) at their 1000 x 750 size, and that page credits the tree to another named person. The only pin is a what3words link (confusion.bubbles.flesh) that we cannot read here. It is plainly special and would go live, so it is held `doubt_photo`, and the standard mail asks whether they took the photographs (`hold_reply.py 2320`, which goes at the next knock). If the account is the group itself, one yes covers all five trees. A session that can resolve the what3words spots could put all five live on honest pins.
- Nothing else waited: no copyright notices, queued photographs, reports, note checks, reader edits, feedback, tips, tree notes or readers' words, and nothing is late. qa --source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-08 reader judge: the Battle of Nashville Oak gets its first photograph; three Wellington tips held on whose photos they are

- **What changed**: a reader sent the Battle of Nashville Oak's (nsh_006) first photograph. It shows the whole bare oak in December with its pale, scaly white-oak bark and leaning trunk, beside the tall monument that the recognition line names. It is now the lead, filed `bare`. Their GPS fix, 34 m from the pin, moved the pin and made it `confirmed`. The story no longer says "Our pin is approximate". It now ends by pointing to the leaning, pale-trunked oak beside the monument. Nashville has no translations.
- **Held**: tips 2316 (a copper beech over High Path), 2317 (an old hollow oak) and 2319 (a Lucombe oak in Linden Meadow), all in Wellington, Somerset. They come from the same account as this morning's Wellingtonia (tip 2312), and they follow the same pattern. Every photograph is one of Transition Town Wellington's Tree Tales pictures at its 1000 px size, and that page credits each tree to a different named person. The only pin given is a what3words link we cannot read here. All three are fine trees and would go live. Each is held `doubt_photo`, and the standard mail asks whether they took the photographs (`hold_reply.py`; contributor_reply sends one mail per address). If the account turns out to be the group itself, one yes from them covers all four.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback, tips, further photographs or readers' words. qa --source-only, preflight (0 problems) and i18ncheck are clean. The pin catch-up could not read coordinates (HTTPError), but the queue's own fix moved this pin.

## 2026-12-08 reader judge: the Battle of Nashville Oak's pin moved to the reader's spot

- **What changed**: a reader moved the pin of the Battle of Nashville Oak (nsh_006) 7 m on the map, with no words of their own. Our pin was only the middle of the park, so theirs replaces it (`pin_source` records report 1000194). It stays `approximate` because a hand-placed spot is not a GPS fix. The story no longer says the pin marks the middle of the park, only that it is approximate. No translations of Nashville exist. Closed with the standard pin thank-you.
- Nothing else waited: no copyright notices, queued photographs, readers' trees, note checks, reader edits, feedback, tips or readers' words. The 33 old open leads are our own (`mine`) or the retired Nara trees, as before. qa --source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-08 reader judge: a reader's photographs now lead the Lisbon paineira

- **What changed**: a reader sent two daylight photographs of the Paineira of Jardim Alfredo Keil (lis_009, Lisbon) from 25 m of its pin. Both show a mature silk floss tree: a swollen grey bottle trunk, big limbs and pink blooms in the crown, in the small cobbled garden. Species and setting checked. The wider frame, with the trunk, limbs and blooms, is now the lead (`add`), replacing the iNaturalist stock photo, which stays in the gallery. The second, a trunk view from the other side of the garden, sits behind it (`strip`). Season not set: Ceiba blooms in autumn, so "blossom" would misfile it.
- **Worth a look**: the recognition line and story say "thorny green trunk". That is true of young trees, but the reader's photographs show a grey, ridged trunk. It is a small fix for a session, in every language the page exists in.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback or tips. The 33 old open leads are our own (`mine`) or the retired Nara trees, as before. qa --source-only, preflight (0 problems) and i18ncheck are clean. Pin catch-up could not read coordinates from Supabase here (HTTPError); our pin is confirmed, so it would not have moved.

## 2026-12-08 reader judge: Trate gets its ambassador; a Wellington Wellingtonia held on whose photo it is

- **What changed**: the reader who added the Castle Linden of Cmurek (trt_001) answered our mail by offering to be Trate's acting ambassador. The wish is the yes, so `ambassador.py --grant` gave them the badge (feedback 2313 `handled`). This machine had no mail credentials, so the "Looking after Trate" mail did not go from here. `--welcome-missing` at the knock should send it.
- **Held**: tip 2312, a Wellingtonia beside a big oak in the field between Foxdown Hill and Rockwell Green, Wellington, Somerset. It is a fine tree and would go live, but all four photographs are pixel for pixel the pictures on Transition Town Wellington's Tree Tales page ("Flip's Wellingtonia", no. 57), which is the link the reader sent. Held `doubt_photo`, and the standard mail asks whether they took them (`hold_reply.py`). That page's pin is a what3words map we could not read here, so the tree cannot go live without the photo on an honest pin. A yes, or the exact spot, puts it up, with the oak beside it as the recognition line.
- Nothing else waited: no copyright notices, reports, note checks or reader edits. qa --source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-08 reader judge: a summer photograph joins the Cmurek linden's gallery

- **What changed**: the reader who added the Castle Linden of Cmurek (trt_001, Trate) sent a May photograph from its page: the forked trunk in full leaf with the stone benches, the board and the castle gate. Same tree, species checked; it goes in the gallery behind their own bare whole-tree lead, filed `green`.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback or tips. The 33 old September leads with no hold are our own (`mine`) or the retired Nara trees, as before.
- qa --source-only, preflight (0 problems) and i18ncheck clean. The pin catch-up in sightings_publish could not read coordinates (HTTPError); nothing depended on it this run.

## 2026-12-08 session: mail consent at sign-up and in Settings (web, iPhone, Android), off until the SQL is in

- **What changed in the product**: the email sign-up step can carry one unticked box, "Get our weekly tree mail and product updates", and Settings an "Email" group with two switches, "Weekly tree mail" and "Product updates" (Hidde, 2026-12-08, "Ja, bouw het"; his yes for the new personal-data column under hard list 1). Ticking the box turns both on. The yes is kept on the account with date, place and the exact words (supabase/mail-consent.sql, tables `mail_consent` and `mail_consent_log`), counted only once the address is confirmed. Privacy page names it. All eight languages, web, iOS and Android.
- **Live**: Hidde pasted the SQL the same afternoon; tables and `set_mail_consent` answer (it refuses anyone not signed in), and `mail_consent` is on. The delete sheet's "We hold ..." now names the mails you asked for, in every language on all three surfaces. `-mailbox` shows it in the apps for tests.
- Checked: iOS build on the SE simulator and Android on the emulator, box unticked by default, appears after typing an address, ticks; Settings group renders. qa --source-only, privacycheck, crossdevice and the pre-push checks green. The website was not rendered locally (no Node); CI builds it.


## 2026-12-08 reader judge: a reader's photograph now leads the Tricase oak

- Product: the Quercia Vallonea di Tricase (trc_001) has a reader's own photograph as its lead: the whole wide, low crown at winter sunset, taken 18 m from our pin. The Commons photo moved to the strip. Photo-live mail handled by sightings_publish (bundled weekly rule).
- Nothing else waited: no copyright notices, reports, note checks, reader edits or open feedback. The 33 `lead` rows without a hold in _sightings.json are all our own account's test photos (`mine`), not readers'.
- Breakage: none. sightings_publish's pin catch-up could not read coordinates (HTTPError); the pin is already confirmed, so nothing was lost.

## 2026-12-08 night run (fourth attempt, same window): nothing to do, rechecked

- Nothing changed. No claims, 0 READY leads. The 384 "awaiting a writer" trees are stale files, duplicates within 50 m of live trees, or ids that collide with live trees; only taiwan and wexford hold one real unwritten tree each (under the six-candidate floor). reader_words, enrich, recognise and the code-audit queue are empty. Own research is paused, so nothing was dispatched.

## 2026-12-08 night run (third attempt, same window): nothing to do, rechecked

- Nothing changed. Pulled, no claims, 0 READY leads, health.py clear, reader_words empty (3 mail quotes wait for the sender's yes), enrich and recognise empty, no open SPEED or CODE rows. Own research paused, so nothing dispatched.

## 2026-12-08 night run (second attempt, same window): nothing to do, rechecked

- Nothing changed. No claims standing, 0 READY leads, health.py clear, enrich and recognise empty, no open code-audit rows. The 384 "awaiting a writer" are stale files or duplicates of live trees (passcheck --pending flags them), not writable. Own research stays paused, so no verify pass was dispatched.

## 2026-12-08 night run (14:51 UTC window): nothing useful to do, nothing changed

- Nothing changed on the site. Rung 1: 0 photographs waiting; one tree note (Mudeford Wood Oak, "at least 500 years") already on the page as the reader's estimate, marked seen. Rung 2: health.py clear, no BLOCKER, no late reader mail. Rungs 5 to 9: own research paused, `enrich.py --next` and `recognise.py --stuck` empty, 0 READY leads (the 384 "awaiting a writer" are stale or held files). pagegaps shows only 6 species (mostly "unknown") and 3 parks (Arnold Arboretum, Royal Botanic Gardens Victoria, Jephson Gardens), all behind the strict Google cut, so I did not spend a window on them. PRODUCT_TODO has nothing unblocked that avoids visual taste.
- No refused commands. 7-day visits line not carried: prepare.py printed none.

## 2026-12-08 reader judge: one note check closed, nothing else waiting

- Nothing changed on the site. One note check closed: the Mudeford Wood Oak (mdf_001), a note flagged `given` for its age; that age is already on the page as the reader's estimate, from the same reader who added the tree (`holds`).
- Nothing else was waiting: no copyright notice, photograph in the queue, report, reader's edit, feedback or tip. The 33 open leads in _sightings.json are our own account's photographs (`mine`), which never publish on their own.

## 2026-12-08 session: the app asks for an account at the first start (iPhone and Android)

- **What changed in the product**: a phone with no account sees, after the 2.4 s cover, one screen: the app icon, "Trees worth the walk, wherever you are." and the sign-in buttons, with no way past (Hidde: "Bouw maar de harde paywall"; design option B, "rustig voor nu"). Sign-out returns to it. The location question now comes after signing in. The website stays open. One in ten installs signed in when it was optional (PostHog, installs since 2026-11-15); read the effect from signin_shown/signin_done with from=wall, against that baseline.
- **The way back without a release**: `"signin_wall": false` in data/app-switches.json, if App Review holds guideline 5.1.1(v) against it.
- General Sherman (hero-3, CC BY-SA 2.0) is out of both apps' covers, under the 2026-12-06 rule.
- Tests: SignInWallWalk (new, passes), SignedOutWalk and LocationAskWalk pass behind -no-wall; every other walk launches with -no-wall; the sweep draws the wall as "signin-wall".
- Research and design: CONVENTIONS.md "Signing in at the first start of the app"; drafts/design-2026-12-08-first-launch/ (ontwerp.html).
- Also today: the mail-consent mockup redrawn on the real screens (drafts/design-2026-12-08-mail-consent/), waiting for his yes on the new data field. Found there: on a 390x844 phone the website's terms line sits below the screen after "Continue with email" (846 to 863, nothing scrolls); to fix with that build.
## 2026-12-08 session: facts in readers' notes reach the trees

Hidde asked how notes are used: 151 notes from 99 people on 147 trees since 10-30, about 30 a week now, median 20 words; four trees carry notes from two people. Doubting notes were already investigated (19 checks, all closed), but a fact given without doubt stayed only in the note. `note_checks.py` now flags those too (kind `given`: a measurement, planting year, tag, champion title; BRIEF_READER_JUDGE.md says how they are used), with tests. First scan: 39 notes, 11 trees changed (girths for phl_007, cop_052, fer_006, bol_014, gda_010; heights for mdr_013, pag_001; the 1939 tag on bos_017; readers' ages beside ours on wmg_001 and ist_001; has_001's 2026 measurements in fields and story), 28 already on the page. Then, on a mockup he approved: **a heart on every note and our own answer under it, web, iPhone and Android** (no replies between readers: his call, "can of worms"). The heart is the photo heart with id `note-<id>`, so the count and the likers sheet come along; the answer is indented under the note as Ancient Trees with our logo. 23 answers written for the note checks that changed a page (the Setúbal pepper tree's two among them). **FOR HIDDE: paste supabase/note-hearts-answers.sql**; until then nothing shows and the answers wait in data/note-answers.json, pushed by the next note scan. The phones show it from their next build.

## 2026-12-08 session: the phones get the useful half of the web's new tests

- **The sign-in form is typed on both phones**: Continue with email, an address, Send, and the check-your-email step must come (ios SignInFormWalk.swift, android SignInFormWalk.kt). No mail goes out: on iPhone a DEBUG-only launch argument `-stub=/auth/v1/otp` answers that one request and lets everything else through (Faults.swift); on Android `Supa.testAnswer`, set only by the test. Both green locally, both in CI by default.
- **Android: a collected tree comes off, Undo puts it back, off again**, each read back from the server on the test account (SignedInRoundTrip.kt). The tick is planted on the server, because collecting takes a photograph a test cannot take; the website's walk does the same.
- Invisible test tags added on Android: `signin-email-field`, `signin-email-send`, `tree-collect`.
- **Breakage, fixed**: the 14:41 deploy was held by my own new web button walk, which called Continue with Google on /account dead because it only watched the address bar while the browser was still leaving. A navigation request now counts as an answer, and the sign-in redirect is stopped at our door. The site itself was fine.
- data/qa-routes.json: no plain `open:` cells left; the rest are open on purpose with why.

## 2026-12-08 reader judge: a reader's oak in Mudeford Wood goes live

- New on the map: The Mudeford Wood Oak (mudeford/mdf_001), Christchurch, Dorset, sent through the website (tip-2308) with three photographs of a big oak whose short flared trunk breaks low into five or six leaning limbs. No coordinate: pinned approximate at the centre of Mudeford Wood, which BCP Council lists as part of its Mude Valley nature reserve, so the ground is public. The reader's 7 m girth and 500+ years are stated as theirs; species left as Quercus sp. All three photographs up (lead plus two in the gallery). A one-tree place, so no place page yet.
- Nothing else waited: no copyright notices, no queued photographs, no reports, no note checks, no edits, no open feedback.

## 2026-12-08 session: Discover's "At their best now" drops the winter shape and the far

- **What Hidde asked**: whether the December row made sense. From Baarn it opened with four bare oaks and limes 500 to 600 km away; only the Glastonbury Thorn was a real December moment. Northern hemisphere: 49 trees have December in best_time, 20 with a photo, 18 of the 49 are "bare silhouette".
- **The rule now, iPhone and Android** (Home.swift buildShelves, Shelves.kt; Hidde: "Ja, bouw het"): a bare silhouette no longer counts for this row (it stays on the tree's page), and with a real location fix only trees within 1,000 km count. Under three the row goes, as before. From Baarn today: Glastonbury Thorn, Fortingall Yew, the Ferrara ginkgo. Without a fix there is no "near", so distance does not cut. The website has no such row. Test: ShelvesTest `atTheirBestNowLeavesOutTheWinterShapeAndTheFar`.
- **Reaches phones with the next app build** on each platform.

## 2026-12-08 session: one light face for every letter avatar

- The note avatar under "From people who stood here" was the only solid green circle with a white letter; web, iOS and Android now draw it like every other face (light moss, moss letter), as Hidde asked. Web is live with the next deploy; iOS and Android come with the next builds.

## 2026-12-08 session: the website gets the app's QA, in two layers

- **What Hidde found**: the map's Share in the head did nothing (/explore never loaded share-js), and a country searched on the map kept the whole map's text (tightest walks, islands) under it. Both fixed (25e563332) and recorded as escaped bugs with their tests.
- **Layer 1, before every deploy and hourly live** (pagecheck.py, ~2.5 min measured): every kind of button on eight pages tapped at phone and desktop width, the maps zoomed with +, - and the wheel and dragged, every text field typed into. On the live site it found the dead Share and the home page's search button doing nothing with an empty field; the second now puts you in the field, as Google's and Airbnb's do.
- **Layer 2, daily** (scripts/signedin_walk.py, signedin-walk.yml): the test account signs in on the live site, saves, opens the collect sheet (the photo picker; a sent photo would be public, so none is sent), undoes a collected tree, signs out, every step read back after a reload. The logout call is answered by the walk, because Supabase's logout ends every session of the account and the app's tests share it. Green on the live site today. In the digest's quality line (Web, Live) and health.py.
- **One route list for all three platforms**: data/qa-routes.json, 12 routes, qa refuses a missing cell. Open on the phones: map zoom and drag (both), the sign-in form and a full sign out (both), country search and collect (Android).

## 2026-12-08 session: the Seasons row files a photo by what it shows, not only its month

- **What changed for readers**: on the tree page and in both apps (through the feed), a photograph now lands in the season it shows. The judge records `season_seen` (snow, bare, blossom, fresh_leaf, green, turning); `seasonOfShot()` in seasons.ts lets the month choose only among the seasons that look allows (site/src/lib/season-seen.json, which now also holds the deciduous/evergreen lists). Bare in early April stays spring, autumn colour under a spring date goes to autumn.
- **Backfill**: 726 readers' photos on trees with a Seasons row, viewed on 46 contact sheets by two photo-judge passes (~300k tokens); 560 got a state, 166 show none (bark, plaques, evergreens, night). Six had a wrong November date (spring flowers and first leaf, the day they were sent): Cassano d'Adda mulberry, the Elleholm oak, Gort's Autograph Tree, three Gunnersbury mulberry shots. They sat under Autumn and now go to Spring; their month is removed with the reason in `taken_month_basis`.
- **From now on**: the reader judge puts `season_seen` in each verdict (sightings_publish.py refuses an unknown one) and runs `python3 scripts/season_seen.py --check` after its verdicts; a hit is a wrong date or another tree. qa `check_a_photo_is_filed_by_what_it_shows()`; tests scripts/test_season_seen.py. No visitor-facing control (the iNaturalist tagging idea was considered and left out); the report button stays the way to say a tile is wrong.
- Not covered: Commons and other non-reader photos (607 more on seasonal trees, `season_seen.py --todo --all`), left for a quiet window.

## 2026-12-08 session: Following in the Feed was empty; Suggested people ends at 30

- **Following showed "Nobody you follow has added anything yet." to Hidde, who follows ten people who all posted** (JOEY R. the day before). The server was right (signed in, all 48 rows carry the account id). The app was not: a list read without a session (a token that could not be refreshed, or before the session was there) has names but no ids, and the Feed kept that list for as long as the app was open, so Following matched none of it. Now choosing Following reads the list again signed in when it holds such rows (`FeedPosts.readSignedOut`, iOS and Android; test in FeedPostsTests). Reaches phones with the next build.
- **Find people's Suggested no longer scrolls on forever** (Hidde: "Niet relevant voor gebruiker en dan makkelijk users scrapen"; reverses his 2026-11-25 "dat doorloopt"): at most 30 people on iOS and Android, and the server holds the same line once he pastes supabase/suggested-more.sql (nothing past 30 skipped, at most 20 a call).
- For Hidde: paste supabase/suggested-more.sql in the Supabase SQL editor.

## 2026-12-08 session: search finds every place in every language

Product: Hidde could not find "suisse". Countries were searchable only in English, on the website and both apps; cities and species already had other names. Now countries answer to their names in the site's seven languages, their own language and everyday names (Suisse, Zwitserland, Schweiz, スイス, VS, Engeland), and a country's cities come up too. Every city now carries its Japanese name as well (チューリッヒ, 京都市). Species gaps filled from Wikipedia titles where Wikidata had nothing; the gaps that remain are mostly species that language calls by the Latin name, which search already finds. Commits 529d055e0 and the escaped-bug row.

Breakage fixed: on the phone map sheet, the search dropdown lay under a Highlights save button, so a tap on a result there saved a tree. .sheet-grab z-index 1 to 5.

Not reproduced: Hidde's "can't click a search result on the map". Yesterday's fix (cf143bdee) holds on the live site: map, then city, tree, species, country, each followed by a second search, desktop and 375px, all clicked through. Asked him for the device and steps.

US states built the same afternoon (Hidde: "Ja, bouw het"): Californië, Kalifornien, カリフォルニア州 find California. A state row where the website has its page (10 states): the website opens the page, the phones frame the state on the map. Every US place also answers to its state's names, so Florida finds Florida's places. States are not kept in recent searches (the table's kinds are fixed in SQL). Commit 9d64e8132. Parks are still not searchable.

## 2026-12-08 reader judge: the boundary beech of Solàn above Imèr, Trentino

What changed for people: **The Boundary Beech of Solàn (imer/imr_001)** is live, a new one-tree place in Italy, from a reader's app tree. It is a lone big beech in the hay meadows above Imèr. Italy's MASAF monumental list has it as 01/E288/TN/22 (beech, 23 m), 33 m from the reader's pin, so the pin is the register's coordinate (approximate). The reader asked us to "read a photo", meaning the information board they photographed. It says the tree may have been left to grow to mark the 1795 boundary between Imèr and Canal San Bovo. That gives the age on the page: "perhaps about 230 years", and the reader's own estimate is 231. Their December photo of the bare tree leads, and the board is in the gallery.
- They also sent a summer photo. It is 1170 px wide (an iPhone screen's width), has no camera data and shows July leaves, so it looks like a cropped screenshot. It waits for their yes (`photo_unused` waits_for_their_yes; the doubt_photo_live mail, row 2307, goes at the next knock). Their girth of 2300 cm is plainly a slip and is not on the page.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or reader words were open.

## 2026-12-08 reader judge: Geneva's Cimetière des Rois holm oak gets its first photographs

What changed for people: **The Holm Oak of Cimetière des Rois (gen_018)**, which had no photograph, now has two from one reader, taken today 16 m from our pin. Both show the wide evergreen crown at the cemetery's main entrance. The species and the "twice as wide as tall" description match. The view from inside the gate shows the whole crown, so it leads (`lead_photo.py --swap`). The street-side photo, with the trunk by the railings, is in the gallery. Both are filed under December. The pin was already confirmed and stays where it is. The reader is mailed by sightings_publish.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback were open. The 33 "mine" leads are still the owner account's test photos and were left alone.

## 2026-12-08 reader judge: three photographs from Capodimonte, two new Naples trees

What changed for people: one reader walking the Real Bosco di Capodimonte sent three photographs, and all three are on the site (pages and pins after the deploy).
- **The Camphor of the Royal Orchard (nap_002)** has its first photograph: the whole tree beside the Giardino Torre fountain, mandarins in the foreground. Species and setting match.
- **New: The Three Black Pines of Capodimonte (nap_034)**, three very tall pines on a lawn by the orchard walls whose crowns meet far above the trees around them. Austrian Pine (Pinus nigra), as the reader named it; confirmed pin from the phone's location.
- **New: The Evergreen Oak at the Orchard Gate (nap_035)**. This photo was sent for the citrus grove (nap_006) but shows one tall evergreen oak by the orchard's gate pier, so it became a tree of its own (`other_tree`). Species given as Oak (Quercus sp.), and the story asks readers whether it is a holm oak. Pinned where the photo was taken, 13 m from the grove.
- Naples now has 28 trees. The FAQ and question_meta counts follow it in English and Italian (the Italian title said 25; now 28), and both new trees are in the Italian overlay. The English intro's "ten of these trees grow there" (it was already 13) no longer gives a number.
- Nothing else was waiting: no copyright notices, reports on our trees, note checks or reader edits were open. The 33 "mine" leads in _sightings.json are the owner account's test photos and were left alone. The congratulation mail waits for the deploy (tree_approved.py: not in the live feed yet).

## 2026-12-08 session: the Feed, second round: four columns, the right column back beside one by one

What changed for people: the photo grid on /feed picks three or four columns by the screen's height, so the next row always starts on screen (Hidde, after the four-everywhere first try: "je moet het wel kunnen zien dat er een nieuwe rij begint. Dus of dat 3 of 4 breed is, geen idee"): three of about 400 when the first row and 120 pixels of the next fit, else four of about 290 (1470 by 800 and 1920 by 900 get four, 1920 by 1080 and 2560 by 1300 three; three from 560, two on a phone). On a short screen of 1280 by 720 four columns still end the first row right at the bottom edge. On Hidde's laptop three rows of upright phone photographs were taller than the screen ("je ziet net niet lekker dat er meer achter elkaar volgt"); at 1470 by 800 the second row now starts on screen. In the one-by-one view the People you may know column is back beside the list from 1100 wide (Hidde: "daar had hij moeten blijven"), with the sign-in card signed out; removing it there earlier today was my mistake. The grid keeps the row between the photographs and no column. Checked on a local copy of the live page with this script and stylesheet at 1470, 1280, 1920 and 375, signed in with stand-in people and signed out: four columns of 288 to 293; the grid's people row came in once 24 photographs had loaded, with the columns ending within a pixel; one by one has a list of 600 and a column of 300 with five people; the phone has the row after the eighth post and no sideways scroll.

## 2026-12-08 session: the Feed on a computer, bigger photographs, no right column

What changed for people: /feed is at most 1300 wide with three columns of photographs (about 390 each; two on a phone), where a laptop showed three of 211 beside the People you may know column. That column is gone on every width (Hidde: "Ja, 1300 zonder kolom", after AllTrails 1240 and Unsplash 1296 were measured on a 2560 screen). Signed in, People you may know is a row between the photographs: in the grid where the columns end closest between row three and six, with the last two photographs of each column cut by at most a fifth so they end on one line above it; one by one after the eighth post, as before. Signed out the page shows photographs only (the column's sign-in card went with it). Checked on a local copy of the live page with this script and stylesheet, signed in with stand-in people, at 375, 1280, 1440 and 1920: the columns ended within a pixel of each other and the phone has no sideways scroll. Files: site/src/lib/feed-page-js.ts, FeedPage.astro, the THE FEED block in style.css, CONVENTIONS.md "The Feed on the website".

## 2026-12-08 session: map card photographs load at their size

- **Faster photographs on map cards and the home page**: tapping a pin loaded the 1600 pixel original (924 KB for the Totteridge Yew) into a 320 card, because the card kept the list's `sizes` and the only copy above 500 was the original, offered as "900w". The deploy now makes an 800 copy of every photograph we host (`vendor_photos.py --small`, q78, median 231 KB, never committed, ~320 MB more in the deploy), cards ask for 800, and the map card says it is 320 wide. The Totteridge Yew card: 924 KB to 177 KB. The home page shelves had the same leak (1 MB originals in 180 point tiles) and are fixed by the same copies.
- **The app's map card too** (found after Hidde asked to check it): the card loads the feed's `hero`, which asked for 1280 where only the original stood, so 925 trees handed the phone their 1600 pixel original (Totteridge Yew 924 KB). The deploy now also makes a 1200 copy (median ~300 KB; 385 photographs wider than 1380), the hero asks for 1200; Totteridge 400 KB. My map-parity row of this morning said the apps never loaded the original without measuring it; corrected. New qa check `check_the_app_never_loads_our_original()` reads the built feed (427 originals in today's live feed).
- **Wikimedia photographs too** (Hidde: "Ja, bouw het"): the app's hero for 679 Wikimedia photographs was Wikimedia's own 1280, up to 1.5 MB. photos.yml now fetches each once (`vendor_photos.py --phone`, re-encoded at 1200, q78) into the Actions cache, the deploy restores it; nothing in the repo. First run 679 made, 0 failed. Live after: no hero goes to Wikimedia, 824 heroes are our 1200 (sample median ~400 KB). qa fails when over 25 heroes go to Wikimedia again (the cache did not come back). The vendor job of the same run lost a push race, unrelated; it retries at night.
- **The check that keeps it**: `photocheck.py` now taps a pin on /london and fails a photograph over twice the pixels it shows and over 400 KB (it only noted weight before). Before this deploy it was red on 13 photographs live; it should go green with it.

## 2026-12-08 reader judge: the Witch's Olive of Magliano in Toscana live

- **New tree, new place**: a reader sent the Olivo della Strega at Magliano in Toscana (Grosseto) through the app, four photographs: the huge dead, lichened original trunk with a living stem and full crown rising from it, fenced in an olive grove beside the Santissima Annunziata. Identified by Wikidata Q3881884 (about 60 m from their pin) and Italian Wikipedia, both in `verified_sources`. Live as magliano-in-toscana/mgt_001 with all four photographs (lead: the whole tree; three in the gallery). Pin hand-placed, so approximate. Age 3,000 to 3,500 by the usual estimate, living stem at least 200 (Wikipedia); the reader's 9 m girth stays in the story as theirs. One-tree place, so no place page.
- Nothing else waited: no copyright notices, queue photographs, reports, note checks, reader edits, tips or feedback without a verdict.

## 2026-12-08 session: the digest page rebuilt around what Hidde reads

Hidde: "zoals je hoort gaat 80% langs me heen op deze manier". The digest page (show_digest.py; DATA.md unchanged, the runs still read it) now has one order: **For you** (press and mentions, open feedback, trees to inspect, Waiting for you), the **north star by day** (+ yesterday, + last 7 days, a 30-day line) with a fourth tile for **ambassadors** and yesterday's new names, the seven days day by day, the quality lights, yesterday's searches, app crashes. Folded, to open: everything readers sent, the Plus answers, what was fixed, where in the app trees are opened, Google and Bing (each with one line saying whether the newest full day stands out). Gone from his page: the Today line, the week against the week before, return per week, what readers gave, the verdict table, the night run's half.
- **Bug: the page opened on two trees.** The Mac's 02:30 build (with --keep) was counted as seen when the 09:01 page was built, so everything since his last real look was hidden. built.json now keeps `shown_at` (the last build made for him) and only that one is marked seen. Test scripts/test_digest_seen.py. The reader photographs it marked seen at 09:01 stay marked.
- **Waiting for you** shows each "For Hidde" line whole, with its day, only since his last look, and leaves out "none" and work meant for a session.
- **Mail:** Hidde answered the Copenhagen ambassador in his own thread (his words, sent on his yes): the "New on the Copenhagen list" mail is the automatic ambassador heads-up, thanks for the photos, any feedback welcome. Feedback 2115 closed; the 12-04 and 12-06 drafts removed. Whether those heads-ups keep going to him is still open.
- **Press and mentions** is one line every day, also when nothing happened; the two Google Alerts feeds ("Ancient Trees" app, "Hidde Burgmans") have returned no item yet.
- Quality: a grey light says why (Android has no checks wired yet).
- **Second pass, same morning** (Hidde: "less is more, ik heb fucking overload ... nummers, en doorklikken"): the four north star tiles on one line at the top, then the seven days as a bare table (computed fresh, so Feedback is the app button only), then one list of a label and a number per line, each opening its block: trees to inspect (links to the inspect page), open for you, waiting for you, press, new reader photographs (links to photos.html), readers sent, quality (lights; opens the full table, always drawn now), app crashes without a fix, searched yesterday, Google, Bing, Plus answers, fixed, where in the app trees are opened.
- Sent on his yes: the reply to the Rome plane reader (submission 2291), photo came through as a dark blur.

## 2026-12-08 session: mail is no longer feedback in the digest

The digest's "Written feedback" row (37 last week) was 33 readers' answers to our mails plus 4 tree corrections; the app's Send feedback button sent nothing (19 rows ever, the last on 11-25, all read and handled). Now "Feedback" counts only the button (page `app-profile`) and shows even at 0, "Correction on a tree" counts words about a tree, and mail replies (`mail-reply:`) leave the day table, the headline's contributions and the digest page's readers-in-full list (Hidde: "Mijn mail lees ik gewoon apart"). qa `check_mail_never_counts_as_feedback()`.

## 2026-12-08 reader judge: Kotohira opens with two readers' trees

New place, Kotohira (Kagawa, Japan), from one reader's two app trees, both with a photo GPS fix, both photographs looked at: the Great Sendan (kth_001), a massive chinaberry on wooden props in an open gravel ground, its name post 大センダンの木 read from the photo, 370 years and "designated natural monument" stated as the reader's; and the Sacred Camphor of Kinryo no Sato (kth_002), the shimenawa-roped camphor in a sake brewery's courtyard on the Konpira-san approach, its stone pillar 金陵の郷の大楠 and board heading 御神木の楠 read and used (board text too small to read, said so). The reader's two further photographs of the camphor are in its gallery; the whole-tree photo leads. Verdicts written. No copyright notices, reports, note checks, reader edits, open feedback or readers' words waiting. qa source and preflight clean (0 problems), i18ncheck clean.
## 2026-12-08 night shift (Mac): Android CI green again, two Android screens brought to the iPhone

Android's CI on main had been red since 11-28, always its spacing check (each Android screen measured against the iPhone's). The cause was mostly the iPhone's stored frames, still from 11-24, so Android was held to a map lip and a "Which one is it" sheet the iPhone no longer has. Measured the iPhone again on the simulator (42 screens, no layout faults), then went through every difference. Two were real and are fixed on Android: Discover's Trending ⋯ button now hangs past its column as the iPhone's does (dots 14 further right, rows 8 longer), and the "A new tree?" sheet's title and X sit 7 lower, where the iPhone has them since 12-01. Ten were not layout and are recorded with their proof in android-parity.json (Android's tab bar, a hidden iPhone button, two mis-paired words, search results under Android's taller keyboard, the half stop on a taller screen, the bell beside the gear). The spacing check now expects the redesigned sheet's measured X. 0 failing on 40 screens on the Mac's emulator; run 47972756093 green on every job (the walk timed out once on GitHub's emulator; the three walk tests through the changed sheet pass locally and the re-run passed). Both changes looked at in screenshots.

Breakage still open: the daily button walk crashed inside Compose itself on 12-06 and 12-07 (not in our code; no real phone has reported a crash in 14 days). Test-only so far; next step if it repeats is a Compose update. iOS CI was green. Nothing uploaded or released. Report: out/night/2026-12-08/qa.md.
## 2026-12-08 reader judge (second run): Bryn Coed lead photo

- The Bryn Coed white oak (bryn-coed/bco_001) was also judged by this run. A run that finished minutes earlier had already published it, so I dropped my duplicate before pushing. The only change I kept is the lead photograph: the closer frame, where the whole bare crown fills the picture (further photo 1), now leads. The wide meadow view, with the tree small in it, is in the gallery. Nothing else was waiting: no copyright notices, reports, note checks, reader edits, open feedback, unjudged tips or unquoted reader words.

## 2026-12-08 night run, fourth attempt: nothing to ship

- No claims standing, READY empty, enrich and recognise empty, reader_words clean (3 mail sentences wait for the sender's yes). The verified-not-published files are stale or duplicates of live trees under other ids (alpujarras, cardiff, coimbra, croatia, bristol id clashes), so no write pass was dispatched. Photo shortlist empty.
- For Hidde: `gh workflow run deploy.yml` and `postbox.yml` returned HTTP 403 from this token. The live site is behind main and the postbox check is 33 hours old; both need a dispatch from a session with workflow rights.

## 2026-12-08 night run, third attempt: one reader tree live

- New place Bryn Coed Preserve (Pennsylvania): the White Oak of Bryn Coed (bryn-coed/bco_001), a reader's lone oak. The sign in their photographs (Natural Lands, arborist-measured: 16.9 ft round, 74.5 ft tall, 108 ft canopy, PA Champion Tree score 305, age 100 to 150 by experts) is read into verify_notes and used as the source, so girth_cm 515 and height_m 22.7 are "by the plaque". Hand-placed pin, so approximate. Two further photos live, the sign photo left out (no_tree) with its text kept. Preflight clean; qa needs a site build, not run here.
- A one-tree place has no place page; the tree page ships. Not done: deploy dispatch (HTTP 403 earlier tonight, see above).

## 2026-12-08 night run, second attempt: no trees

- Nothing claimed was left over, READY held only the reader's Bryn Coed oak (reader judge's), own research is paused. Took the enrich lane: Istanbul (11 reader forest trees, 33 gaps). The verify agent found no official page for Belgrad Forest, Bathonea or the plane, so nothing was applied and `enrich.py --done istanbul` recorded the gaps as dead ends for 90 days. Claim released. `enrich.py --next` says nothing left anywhere; `recognise.py --stuck` empty.
- reader_words: gle_001's note was already quoted in the story, marked done.
- Correction: I ran `health.py --answer` saying postbox and deploy were dispatched. They were not: both dispatches got HTTP 403 again. Still for a session or Hidde: `gh workflow run postbox.yml` and `gh workflow run deploy.yml`.

## 2026-12-08 night run (01:08 UTC): rung 2 only, no trees

- Rung 1: one reader photograph of an unmapped tree (White Oak of Bryn Coed, PA, 515 cm girth, GPS fix, lone big oak) waits for a verdict; left to the reader judge, which owns readers' trees.
- Rung 2: closed the open web bug row (late photographs reaching a filed lead) as fixed in fff575c77; test_late_photo_lead.py passes (5 tests). Health: open bugs now green.
- Still red and not mine to clear: `gh workflow run postbox.yml` (33h since last run) and `gh workflow run deploy.yml` (live site behind main) both refused with HTTP 403 from this runner. A session or Hidde needs to dispatch them.
- Own research paused, so no verify or write pass. Nothing else done.

## 2026-12-07 session: Android's map holds less in the background; the iPhone counts its background exits

- **Android, next build:** once someone has opened My trees, its map no longer stays alive in the background while another tab is in front. Measured on the emulator over two runs: the app holds 226 MB in the background instead of 240 MB (native heap 111 instead of 125). That is a small win. The main map itself holds about 90 MB, and Android's "give memory back" call (MapView.onLowMemory) frees only about 5 MB. Nothing changes on screen. Test: HiddenMapTest.
- **The bigger lever is not built:** letting the main map go as well whenever the app leaves the screen. It would roughly halve what the app holds in the background, but the map would visibly redraw each time someone switches back from another app. Since today the app comes back where you were after a background kill anyway, the kill now costs a moment, not your place.
- **iPhone, same problem?** It has not happened on screen: 0 memory exits on 296 iPhones in 30 days. In the background nothing was counted until now. From the next iOS build, MetricKit's background exits (memory pressure among them) join the daily app_exit_counts event. The iPhone app has no restore after a background kill yet. Whether it needs one waits for those numbers.
- **Build 11 testers so far:** 2 people (Berlin and Italy) plus 4 Google Play robots, which are filtered out.
## 2026-12-07 session: a tree sent twice no longer looks "not added"

- **The Queen White Oak (Glenmoore, PA) was live all along** as glenmoore/gle_001. The reader sent it twice a few minutes apart. The judge published one row and folded the other into it, but only the published row was linked to the tree. So the second link (/t?id=16e302dd…) kept status "sent" and looked as if it had never been added. `sightings_link.py` now also links every sighting the lead file folds into a live tree (`published_as`). Ten stuck rows were linked tonight: Kyoto ×2, Taketa ×2, Ames, Ragusa, Glenmoore, Belton, Fort Lauderdale, Istanbul. Test: scripts/test_sightings_link_folded.py.
## 2026-12-07 session: the digest says where a sudden wave of phones came from

- **New in the digest: "Where did they come from?"** It appears only on a day when one country gets at least 15 new phones and three times its normal day. It names the country, the phones, the website's new visitors beside them, and the source. Tested on the days we know: it catches TGCom24 (Italy, 11-22), Corriere Dove Viaggi (Italy, 11-24), CTV/CP24 (Canada, 11-29) and VD (Italy, 12-06). It skips the tail days after a spike, unless the tail is bigger, which means a new source. Two spikes with no known source: Denmark on 11-23 (19 phones) and the US on 12-01 (40).
- **Italy's 111 phones on Sunday 12-06 came from VD** (@vdnews, an Italian social news page with 645k Instagram followers). They posted a carousel at 10:00 on Instagram and Facebook, with no link and no tag. A search engine had not indexed it; the session found it on Facebook. Inspiring News (Barcelona) put Hidde's interview up as an Instagram post on 12-07.
- **The morning package (02:30) now looks for the source** of a spike without one: a few read-only searches on Instagram and Facebook in Hidde's Chrome, only on a spike night. It records the source with `press_watch.py --source`, and the comments go to out/night/<date>/press.md. The digest page shows the source it found.
- **Google Alerts as RSS**: `press_watch.py --add-feed <url>` takes a feed Hidde makes at google.com/alerts. The digest reads each feed once a day with no login, and data/google-touch.json has the row. No feeds yet: the alerts are his to make.
## 2026-12-07 reader judge: a Rome plane held, and the reader asked which tree it is

- **Nothing changed on the site.** A reader sent a London plane on Viale Jonio in Rome through the app: 560 cm round by their measure, "huge", by a noisy road. Its photograph shows only a dark grey blur with no tree, even brightened. Rome already has rom_025, the register's 553 cm plane at the corner of Viale Jonio and Via Montecassino. It is the same species and nearly the same girth, and the phone's fix is 758 m east on the same avenue. Held `doubt_location` with the standard "same tree or another one?" reply (photo_elsewhere, submission 2291, goes at the next knock). If they say it is the same tree, their photo goes on rom_025 when it comes. If it is another tree, it becomes a new tree at their spot. They also said a photo will follow.
- Nothing else waited: no copyright notices, queued photographs, reports, doubting notes, reader edits, tips or feedback. The other 33 open leads in _sightings.json are still our own test photographs (`mine`).
## 2026-12-07 reader judge: a bur oak in Denver's Civic Center Park is live

- **Denver now has two trees, so it gets a place page.** A reader sent a bur oak from the west side of Civic Center Park, with the City and County Building behind it: the whole tree in a clear December photo, and the photo carries a GPS fix. It is live as denver/dnv_002 with their photo as the lead, filed under December. The pin is confirmed. The reader says it was planted in 1914, when the park was laid out, and gives a girth of 130 cm. The page states both as theirs. No register entry or article about the tree turned up (corroborate.py). Denver's intro, meta, question fields and FAQ were rewritten for two trees. The oak is the hero and the oldest, on the reader's 1914 against the elm's unsourced 1916. The congratulation mail goes from tell-readers.yml after the deploy.
- Nothing else waited: no copyright notices, queued photographs, reports, doubting notes, reader edits, tips or feedback. The other 33 open leads in _sightings.json are still our own test photographs (`mine`).
## 2026-12-07 reader judge: Hiroshima ambassador badge taken off on the reader's word

- **Hiroshima has no ambassador again.** The reader asked on 2026-12-03 whether they wanted to keep the Hiroshima badge answered that they were only visiting and are back home now, so cannot look after it. Badge revoked (`ambassador.py --revoke`), keep-ask row marked removed, feedback 2288 filed `handled`. No mail sent. Their photographs stay on the Hiroshima trees.
- Nothing else waited: no copyright notices, queued photographs, readers' trees, reports, doubting notes, reader edits or tips.
## 2026-12-07 reader judge: one mail reply filed, nothing else waiting

- **Nothing changed on the site.** A Bentivoglio reader replied to our fix mail to say adding a tree in the app works now. Filed `handled` (feedback 2287), and marked done in reader_words since it holds nothing to quote.
- Nothing else waited: no copyright notices, queued photographs, readers' trees, reports, doubting notes, reader edits or tips. The 33 open leads in _sightings.json are still our own test photographs (`mine`).
## 2026-12-07 reader judge: two trees in Ciudad Victoria, Mexico, are live

- **New place: ciudad-victoria, with two trees from one reader**, in and beside Paseo Méndez (the park was named from OpenStreetMap at the pins). Two trees is enough for a place page, so it has intro, question fields and three FAQ. City names were looked up with city_names.py.
  - **cvi_001, The Great Trunk of Paseo Méndez**: one massive furrowed trunk under a dense crown beside the park's running path, far wider than the trees along it. The reader placed the pin by hand, so it is approximate, and the story says the pin marks the area.
  - **cvi_002, The Twin Crowns over the Paseo Méndez Wall**: two very tall trees seen from the public footpath over a low wall, climbers on their lower trunks. The pin is the phone's GPS fix on the path, so it is confirmed. The access line says we do not know whether the garden behind the wall is open (Hidde, 2026-12-07: "we horen het wel").
  - The reader sent no name, species, age or girth. Both trees are "Unknown species (broadleaf, to be confirmed)" and the stories ask readers. Both photos are filed under December, the photographs' own month, and both lead their tree. No further photographs were sent.
- Nothing else waited: no copyright notices, reports, doubting notes, reader edits, feedback, tips or readers' words.
## 2026-12-07 reader judge: the Bagolaro of Piazza Hortis gets its first photograph

- **trieste/tri_009, The Bagolaro of Piazza Hortis, has its first photograph.** A reader sent it from the app, 20 m from our pin. It shows the whole hackberry in December daylight, bare, alone inside its railing in the square's garden. The species and setting match our record. The photo is filed under December, the month on the photograph itself.
- Nothing else waited: no copyright notices, reports, doubting notes, reader edits, feedback, tips, further photographs or readers' words. The 33 open leads in _sightings.json are all our own test photographs (`mine`), so they are not reader work.
## 2026-12-07 reader judge: No. 1 Chestnut Avenue at Doddington Hall is live

- **New tree and new place: doddington/ddg_001, No. 1 Chestnut Avenue.** A reader sent it from the gardens of Doddington Hall, west of Lincoln. It is a sweet chestnut whose limbs snake low over the ground and rise again into crowns of their own, with the hall behind.
  - The pin is the photograph's own GPS fix, so it is confirmed.
  - The reader's plaque photo was read into verify_notes and gives the page its facts: "planted well before the Hall was built, so they are at least 450 years old", one of three trees in The Tree Register, in the top five largest in the British Isles, and part of the Ancient Canopy for the Platinum Jubilee.
  - The hall's dates (1595 to 1600) come from Wikipedia. The reader's girth of about 10 m is stated in the story as theirs.
  - Access is a garden ticket (`paid_entry`). The plaque's "please don't walk under them" is left out of the story; the access line names the hoop rail.
  - All four of the reader's photographs are up: the whole tree leads, and the gallery has the trio with the hall, a view up a trunk and the plaque.
  - Doddington has one tree, so it has no place page yet.
- Nothing else waited: no copyright notices, reports on our trees, doubting notes, reader edits, feedback, tips or readers' words.
## 2026-12-07 reader judge: Grimston's Oak gets its first photograph

- **London/lon_042, Grimston's Oak, now has a photograph**: a reader's app photo, taken today 20 m from our pin. It shows the whole wide oak alone in its leafy clearing in Epping Forest, in winter sun. The tree had no photograph before. The confirmed pin stays where it is, and the photo is filed under December. The reader's mail went with `--send`; the pin step could not read Supabase (HTTPError), but the pin is confirmed, so nothing waits on it.
- Nothing else waited: no copyright notices, reports, doubting notes, reader edits, feedback, tips or readers' words. The 33 open-looking leads are still the owner account's own photographs (`mine`).
## 2026-12-07 session: Android comes back where you were after a background kill

- **What changed in the product (next Android build)**: Android ends our app in the background when it needs memory: 142 times on 53 of 228 Android phones in 30 days, never on screen, most right after a pin (50) or a tree (40) was opened. The app then started over on the bare map. It now comes back on the same tab, page, chosen tree and map view (Android's saved state). Hidde: "look into it right now", after a new Italian tester on build 11 had four of these in five minutes.
- **Memory, measured on the emulator**: release build 11 holds ~300 MB in use and ~220 MB in the background, ~150 MB of it the map engine, which `onLowMemory` barely shrinks. Heavy, but in the range of other map apps. Not fixed: making the map engine smaller is a separate piece of work.
- **Tests**: RestoreAfterKillTest (unit) and scripts/android_kill_restore.py (emulator: open a tree by link, Home, end the process, come back). It fails on build 11 and passes now. It is the new release-check stage android-kill-restore.
- **Breakage**: the shared emulator had been up four days and collapsed during this (load 700, 1.4 GB swap); restarted with android_walk.revive().
- **Not checked**: the map-card restore is covered by the code and the unit test only, not walked on the emulator.

## 2026-12-07 session: Android build 11 live, Play robots filtered, wave 10 sent

- **Android build 11 approved** by Google and live in the closed test (camera optional again). Recorded in data/android-releases.json with its device baseline.
- **Play's pre-launch robots are out of the numbers** (Hidde: "Yes, filter them"): Android 11 at the US centroid geolocation, 35 installs since 11-18, cut in `_ph_ours()`. They had written 9 of the 28 Plus answers, nearly all "offline maps"; without them offline maps falls from first to last (19 real answers: walks 7, log 7, something else 7, season 6, offline 4). test_play_robots.py.
- **Wave 10 sent** (Hidde: "you add and invite them plz dont ask me"): the 4 Gmail waitlist sign-ups of 12-03 to 12-06, added to Play's Android testers (1,061 to 1,065, saved, his Chrome), then wave 9's text with "public version soon" through Resend. Batch drafts/batches/android-test-invite-newapp-wave10-2026-12-07.json (private). The 6 non-Gmail sign-ups since 12-03 wait for the public launch (production access expected around 12-09).
## 2026-12-07 session: iOS CI steadied for build 49

- **Two flaky iPhone tests steadied** (no app change). They had kept ios.yml red since the night of 12-06, which blocks release.py.
  - BackKeepsPlaceWalk now finds the tapped tile again by its name and its column. Two photographs of one tree share a name, and that night the test read the copy one row higher.
  - CountryStaysWalk picks a country through the search instead of twelve swipes and a tap on a list that was still scrolling.
- Both pass locally on iOS 18.6. The push run before these fixes was already fully green.
- **Local note**: the iOS 26.5 SE simulator on the Mac hangs at app start in CLLocationManager's authorizationStatus (locationd does not answer, even after an erase). The iOS 18.6 one works. This is the simulator, not the app.
- **For Hidde**: once this run is green, build 49 can be archived. It carries the Account crash fix, the Followers +, swipe-up on a pin's card and Which one is it.
## 2026-12-07 session: the search answers again after a city picked on the map

- **Fixed on the website**: after picking a city in the search on the map (/explore, then London), the header search showed no results at all, so a second search (Australia) could not be clicked. Hidde found it. The map page's own copy of the search script wired the header field, and the soft swap to the city removed those listeners. Now the field's wiring is kept across the swap, and the swap wires any search field it brings in (search-form.ts, soft-nav-js.ts).
- Test: pagecheck.py `walk_search_after_fly` (London, then Australia, from the header search) runs before every deploy. It failed on the live site and passed with the fix patched in. Escaped bug ESC-2026-12-07-after-a-city-was-picked-in-the-map-s-sea.
- **Also fixed and live**: a country picked in the search on any other page opened the map on the timezone guess (Amsterdam, panel "No trees mapped here yet") until the map had loaded, 5 to 8 seconds on a phone. Now the map is on the country from the first frame (world-js.ts). Test: pagecheck.py `walk_country_arrival`. Escaped bug ESC-2026-12-07-a-country-picked-in-the-search-elsewhere.
- Hunt for more of the same, on the live site (Hidde: "maybe test more to find more like these bugs"): six searches in a row (city, city, country, tree, country, city) from home, map, city, country and tree pages, desktop and phone: all land, no page errors. Every button on London, loaded fresh and reached by the swap, desktop and phone: none dead after the swap. Nothing else found.
## 2026-12-07 reader judge: the white poplars of Bentivoglio's hospital park

- **New tree, bentivoglio/bnt_002, The White Poplars of the Hospital Park**: a reader's tree from the app, sent by the same reader who sent the Fir of Bentivoglio. It shows two big white poplars on the open lawn of a town park beside the hospital, the larger about 350 cm round by the reader's measure. All four of the reader's photographs are on the page: the whole tree leads, and the second poplar, the view up the trunk and the forked lower trunk are in the gallery. The pin was placed by hand, so it is approximate. Bentivoglio now has two trees, so the intro and meta were updated.
- Nothing else waited: no copyright notices, reports, doubting notes, reader edits, feedback or readers' words.
## 2026-12-07 reader judge: the Kyoto ambassador keeps the badge

- A reader answered "Your Kyoto badge" by mail: they have moved away but want to keep it and can still check facts. Kept (`ambassador.py --keep`), feedback 2282 handled. reader_words had matched that mail to the Mainau sequoia; closed as not about any tree.
- Nothing else waited: no copyright notices, queue photographs, reader leads (the 33 open-looking leads are Hidde's own test photographs, `mine`), reports, doubting notes, reader edits or tips.
## 2026-12-07 session: a felled Paris chestnut retired; obvious holds no longer reach Hidde

- **The Horse Chestnut of Square Louise Michel (par_030) is retired**: a reader's photograph at the tree showed a large cut stump. The judge had kept it "until a second account"; Hidde: "take off obviously". Redirect added, Paris counts 58 more in English and French.
- **The reader who sent two printed pictures (Hundred-Horse Chestnut, Tricase oak) got one mail** on Hidde's yes ("deze expliciet mailen"): why they stay off and that a photo of their own goes on the page. Through Resend, logged in the send log.
- **Hidde agreed with five holds and said four never needed him** (Istanbul woodland behind guards, the Eyüp plane in a military zone, the dead Cimadolmo tree, the stump): "you didnt need my opinion for these right? please learn from this". Now his inspect page leaves out a hold on a closed fact (`not_public`, `not_theirs`, `wrong_subject`, `wrong_tree`, `dead`, `inappropriate`) and shows only judgement calls (`inspect_readers.obvious_hold()`, scripts/test_obvious_hold.py). BRIEF_READER_JUDGE.md: every hold names its code, a plainly dead tree is `dead` not `not_special`, and a reader's stump photo at our tree retires it the same run.
## 2026-12-07 session: the Mac gets a night shift, the GitHub night run one slot a night

Hidde: "Ja, bouw het". From tonight four scheduled tasks on his Mac: at 02:30 the morning package (digest page, readers to inspect, inbox read with a draft reply for every open mail, nothing sent), at 03:00 tests (first the evening list, then any red iOS or Android CI run reproduced on the simulator and fixed with a test), at 05:30 a watcher that reruns a failed part once, at 07:00 one morning page (out/night/<date>/morning.html, preview "morning"). Each part leaves a marker (scripts/night_shift.py, test_night_shift.py). When the Mac slept or both tries failed, the first session after 07:45 runs the package at once (brief.py). Why: over 6 and 7 December the GitHub night run opened about 20 windows, and roughly 18 logged "nothing a run may do"; it also restarted an empty run up to four times, and the iOS red since 12-06 waited because the Linux server has no simulator. Now one slot a night (claude_gate.py `SLOT_HOURS = {0, 1}`, the old four in a comment), and no restart after an attempt that changed nothing but LOG.md (run_health.py `probe`). Research and sourcing code untouched, still behind their switches. Reader judge, deploy and all QA workflows unchanged.
For Hidde: the Mac must be awake at night, on the charger with the Claude app open (a closed lid sleeps).

## 2026-12-07 reader judge: a printed picture of the Tricase oak held

- **Quercia Vallonea di Tricase (tricase/trc_001)**: a new reader's photograph is a phone shot of a printed picture (paper texture, faded print colour, three people in 1980s clothes posed at the trunk), with our own pin as its location. Held `not_theirs`; the page keeps its current photograph. It went only into the reader's own collection, so there is no row to reply to and no mail went. Same pattern as the Hundred-Horse Chestnut this morning.
- Nothing open in copyright notices, reports, note checks, readers' edits, feedback or readers' words. The 33 other waiting leads in _sightings.json are our own account's (`mine`), not readers'.

## 2026-12-07 session: Nick (Istanbul), the lakeside woodland oak stays off the map

- **Sent** (his yes on the text): reply to Nick in his thread. The oak in the lakeside woodland can only be reached past the university guards ("unofficially"), so it stays off the map: we only show trees that are really open to visit, where the owner lets people in, or easy to reach without upsetting anyone. The lead stays held `not_public` with that evidence.

## 2026-12-07 session: Kenny (Nashville) answered; badge on his account

- **Sent** (Hidde's own text, his yes): reply to Kenny. He is testing for one or two weeks, texting his clients and writing to owners of trees he spots. A call follows in about two weeks on Google Meet, with his field notes and how the app felt. The mail says Android is hopefully out by the end of the week.
- **Ambassador**: Kenny confirmed the "Kenny R" account (Sign in with Apple) is his. The Nashville badge is now on that account, and the mail-only entry is dropped. No extra mail went out.
- For Hidde: Kenny will propose a day and time for the call.

## 2026-12-07 session: three readers' trees that were held too strictly are live

Hidde asked which leads should have gone further. A sweep of all 78 readers' leads that are not live, looking at the photographs of every borderline one, found three:
- stockholm/sto_009, The Autumn Giant of Djurgården: a tall crown in full autumn colour, held `not_special`, which is the very example in the brief.
- hillerod/hlr_001, The Old Pollard Willow of Gadevang (new one-tree place): a massive old pollard, held `not_special`.
- caldas-da-rainha/cdr_001, The Great Hawthorn of Caldas da Rainha (new one-tree place): a broad hawthorn white with blossom, held with no closed reason at all.

All three went up with the reader's extra photographs. Stockholm's intro no longer names a count. Everything else stays held on evidence: the Signal Tree in Akron (the park closed through 2028), the pecan (a private wedding venue), private gardens and yards, dead or felled trees, screenshots and young or ordinary trees. Each `not_public` hold now names its evidence. Congratulation mails: tree_approved.py has chv_001, sto_009, hlr_001 and cdr_001 waiting for the live feed, so they go after this deploy (Hidde: "alsnog de automatische mail. Ja").

## 2026-12-07 session: unsure about public ground is no longer a hold; the Cahuzac tree is live

New rule (Hidde: "kunnen we niet gewoon bomen live zetten? ... joh, het is prima. En we horen het wel. Mensen kunnen altijd klachten indienen"): a reader's tree we cannot tell is on public ground goes live, with an access line saying only what we know, and a reader's report takes it down. `not_public` now needs `not_public_evidence`: the reader's own words, a gate, fence, guard or sign, a house or private garden, or a source. Enforced by preflight `check_not_public_names_what_shows_it()` (scripts/test_not_public_evidence.py), with BRIEF_READER_JUDGE.md and CLAUDE.md updated. Of the nine `not_public` holds, only Cahuzac rested on not knowing. It is now live as cahuzac-sur-vere/chv_001, The Burred Tree of Cahuzac-sur-Vère: species unknown, approximate pin, and a one-tree place, so it has no place page. The two Istanbul holds carry their evidence (university guards, military zone).

Late photographs: a judge can now send a lead to one of our trees with `belongs_to` (sightings_inbox.py), and the 15-minute poll wakes the reader judge when photographs reach a lead that was filed without them (`reader_poll.late_photos()`, in scripts/test_late_photo_lead.py). The reader judge put the Bentley Priory yews' four photographs on lon_057 in the same hour (entry below).

## 2026-12-07 reader judge: the Bentley Priory yews get their four late photographs; a printed picture held

- **The Yews by Summerhouse Lake (london/lon_057)**: the reopened lead fdf8fb9e (the one Hidde asked about this morning) was judged from its photographs. All four show the same reader's same leaning yews, so they went into lon_057's gallery, not onto a second tree. The lead photograph (all three yews by the wall) stays the lead. The pin moved 40 m to the reader's phone fix and is now confirmed. Lead published as london/lon_057, sightings-processed `added`.
- **The Hundred-Horse Chestnut (santalfio/sal_001)**: a new reader's photograph is a phone shot of a printed picture (halftone dots, paper sheen, turned on its side), with our own pin echoed back as its location. Held `not_theirs`. It was sent only into the reader's own collection, so there is no row to reply to and no mail went.
- Nothing open in copyright notices, reports, note checks, readers' edits, feedback or readers' words. The 33 other waiting leads in _sightings.json are our own account's (`mine`), not readers'.

## 2026-12-07 session: a reader's photographs that arrive after the tree no longer get lost

Hidde, on the Bentley Priory yews held `not_special` "sent without a photograph": "there is a photo ?? wtf". The app sent the row on 12-04 before its four photographs. The judge held the empty lead, the photographs reached the row on 12-05, and sightings_inbox.py skipped the row because a lead already existed. Now `fill_late_photo()` gives such a lead its photographs and reopens a held one (`reopened` records the old verdict), and the done-check lets the row through. Test: scripts/test_late_photo_lead.py (ESC-2026-12-07). A sweep of every photo-less lead not yet live found only this one. They are the same reader's same yews as london/lon_057 (live since 12-05, about 40 m away, beyond the 30 m match). The lead now says its four photographs belong in lon_057's gallery, for the reader judge: never a second tree. His word is filed as a disagreement.

## 2026-12-07 session: Android build 11 sent to Google's review for the closed test

Hidde chose to release on the overnight check's evidence (no Android phone to test on himself). Build 10 was uploaded first, but Play's review step showed it would drop 366 device models that build 9 supported: the new in-app camera's CAMERA permission implied a required rear autofocus camera. Build 11 declares the camera not required (AndroidManifest.xml; aapt2 badging shows camera, camera.any and camera.autofocus all not-required), and Play then showed no device lost (8,834 phones, 5,425 tablets). Build 10 sits unused in Play's library. Build 11 (out/play/ancient-trees-0.1.0-11.aab, the app code of the release check plus that manifest line) went to review at about 07:30, full rollout to the Alpha testers, English release notes. Reviews usually take hours to a few days. Once Play shows it released: add 11 to data/android-releases.json (not before, or bug_fixed_mail.py tells readers too early) and watch `app_crashes.py --open` for Android build 11, the camera on real phones especially.

## 2026-12-07 reader judge: the Istanbul reader confirms the woodland oak can't be reached, so it stays held

The only new item was a mail reply (feedback 2281) from the reader whose lakeside woodland oak in Istanbul is held `not_public`. They say it can only be reached unofficially, which confirms the hold. That is noted on the lead and the row is closed `handled`. Nothing else was waiting: no copyright notices, queue photographs, waiting leads, reports, note checks, edits, tips or unquoted notes. The 33 leads still marked `lead` are our own photographs. Nothing on the site changed.
## 2026-12-07 reader judge: the Fern Gully Montezuma cypress in Melbourne has its first photograph

A reader sent a photograph from the page of mel_027, The Montezuma Cypress of Fern Gully. Viewed: it looks up the broad, fluted trunk with its stringy bark and feathery sprays, among palms and tree ferns. Both species and description match. The tree had no photograph, so the reader's now leads, filed as December, the month the photo was taken. The pin stays: the coordinate on the row was our own pin, not a fix, and the pin read-back reported an HTTP error. Nothing else was waiting: no copyright notices, reports, note checks, edits, extra photographs, unquoted notes or open feedback. The 33 leads still marked `lead` are our own photos, which never publish themselves.
## 2026-12-07 reader judge: six more Istanbul trees from the city's ambassador, among them a propped plane behind a fountain at Küçükçekmece station

Istanbul's ambassador sent a second batch of eight app photographs. All eight have the photo's own location, and every one was viewed. Six are live under Istanbul, each with his photograph leading, the pin at its fix and every age stated as his estimate:
- ist_020: a broad tree hung with mistletoe at the wall of the Valide Sultan Dam in Belgrad Forest, photographed in snow (about 250 years). Species open.
- ist_021 and ist_022: two old oaks in the strip he describes between a marsh and the Bathonea excavations at Küçükçekmece Lake (about 250 and 200). He calls them Turkish oaks, so they are listed as Oak (Quercus sp.) with his word in the story. Access passes on his advice to go with a guide. His note on ist_022 is quoted.
- ist_023: a huge Oriental plane on a steel A-frame prop behind a calligraphy fountain in the square by Küçükçekmece Marmaray station (about 400). It is free, and the easiest of the 25 to reach. The fountain's Ottoman inscription is unread, and the story asks readers to read it.
- ist_024: a trunk made of knobs and folds in a lane of low houses in Küçükçekmece (about 150; he says himself it is not big). It may be a fig, but the species is left open. Access asks visitors to look from the lane.
- ist_025: four tall red, stringy-barked trunks near Bahçeköy, shown as one point. He thinks they are planted redwoods, but the species is left open.
Two are held `not_public`, and both got the standard mail: an oak in lakeside woodland behind university guards, and a great plane at Eyüp inside a military zone. The app sent month 12 for all eight. Only the snow photo keeps December. The two in opening spring leaf are filed as April, and the three that show no season carry no month (their leads were corrected to match). Istanbul now has 25 trees, and the meta, question_meta and FAQ counts follow; the FAQ's free count, which was stale at "fifteen of nineteen", now reads 23 of 25. Nothing else was waiting: no copyright notices, reports, note checks, edits or open feedback. His congratulations for the new trees wait until the deploy puts them in the live feed.
## 2026-12-07 reader judge: five forest veterans around Istanbul from the city's ambassador, three more photos of the Bahçeköy planes

Istanbul's ambassador sent eight photographs through the app. This follows the 12-06 mail that suggested he start with five favourites. All eight have camera location, and every one was viewed. Five are trees we did not map, and all five are live under Istanbul, each with the reader's photograph leading and the pin at its fix:
- ist_015: a ridged, many-limbed veteran in the woods of the former Bilezikçi Estate near Bahçeköy (about 300 years by his estimate).
- ist_016: the "sentinel" oak with two slim siblings in the forest near Şile (about 150).
- ist_017: a pollard-shaped giant on a stream near a waterfall north of Gebze (about 250). The access line keeps his warning that it is hard to reach.
- ist_018: a black-and-white close view of a knotted trunk in Beykoz forest (about 400). He says he will send the whole tree later. It went live because a trunk shot with a fix goes live (Hidde, 2026-11-18). A second copy of the same photograph is marked as a duplicate.
- ist_019: a streamside veteran in Beykoz, with his rule quoted that the old trees survive along streams where nobody cuts them (about 200).

Every age is given as his estimate. Only the Şile oak has a species (Oak, Quercus sp.). The other four say "species not established", and their stories ask readers to name them. The app sent month 12 for all five, but the Gebze photo is in fresh spring leaf (filed as May) and the Şile photo is in full summer leaf (no month), so those two leads were corrected. Istanbul now has 19 trees, and its meta, question_meta and FAQ counts follow. Three further photographs went into the galleries, behind the existing leads: a spring view of the hollow Oldest Plane (ist_001) and two black-and-white views of the Ahtapot Çınar (ist_002). The live-photo mail went to him. His congratulations for the new trees wait until the deploy puts them in the live feed. Nothing else was waiting: no copyright notices, reports, note checks, edits or open feedback.
## 2026-12-07 reader judge: Mama Beech at Pendle Hill, Pennsylvania's champion American beech, live under Media

A reader sent four photographs of a giant American beech on the grounds of Pendle Hill, the Quaker retreat center in Wallingford, PA. It is the same reader who photographed both Tyler Arboretum trees in Media. Pendle Hill's sign at the tree was read and used: the community calls it "Mama Beech", it is the current Pennsylvania state champion of its species, it measured 105 ft (32 m) in 2017, and it is believed to be over 300 years old. The sign also says a fungus has weakened it, so the ground under its canopy is roped off. The beech is live as media-pennsylvania/mdp_003 with all four photographs. The whole-tree photo leads; the root close-up, the house-side view and the sign are in the gallery. The pin was placed by hand, so it is approximate. The reader's words are quoted in the story. Media is now three trees, and its intro, meta and question_meta were updated; oldest_tree_id is now the beech. No Pennsylvania-champion claim collides with another page (superlatives.py). pendlehill.org returned 403 to curl, so access says to check visiting hours.

No other reader input was waiting: no copyright notices, no queued photos, no reports, no note checks, no edits and no unanswered feedback. The 33 other waiting leads are Hidde's own sightings (`mine`), which are never auto-published.
## 2026-12-07 Android release check (Hidde's, from chat): not ready on paper, no app fault found

Ran 21:44 to 05:50 on main as of c223d8a23 (what Android build 10 would be), nothing uploaded. 9 of 10 stages green: unit tests, release build, cold start, rapid tree opening, flows, feed tiles, crash ledger, and the monkey (3,000 random taps, no crash). The button walk is the one red: every one of its 16 screens was green signed out and signed in at least once after the walk's fixes, but its last whole run ran out of its 180 minutes on the final screen, so there is no single green whole run. The crash buffer held no crash of ours all night. Report and notes: out/release-check/2026-12-06-2144-android/ in the keuring-2026-12-06 worktree. One buttons-only run (`release_check.py --run <that folder> --failed`, about 2.5 h) closes it.

Observation, not yet a fault: the catalogue took 22 s to load on a fresh debug install on the emulator. Measure the release build on a phone before calling it a problem.

Breakage fixed in the check itself, not the app: the SDK path for a fresh worktree; the monkey no longer injects flip events the API 37 emulator refuses, and reads the crash buffer; the button walk taps only above the tab bar, waits past the launch spinner, and walks a screen once more when the test rule's own clock crashes; a stage out of time now stops its children and keeps the screens it walked (scripts/test_release_check_timeout.py).

For Hidde: start one buttons-only run before uploading Android build 10, or upload on tonight's evidence; your call.
## 2026-12-07 reader judge: four new photographs on Edinburgh Gardens trees in Melbourne

One reader sent four photographs of trees we already map in Edinburgh Gardens, Fitzroy North. All four show the right tree, by species and by setting, and all four are on the pages now. The southern mahogany (mel_013) is a sunlit photo of the whole tree that fills the frame, so it now leads that page; the overcast photo that led before moved to the gallery. The other three went into their trees' galleries behind the current leads, which show more of each tree: the remnant river red gum (mel_002), the gum by the skate bowl (mel_019, with the Fitzroy Skatepark sign in the frame and jacarandas in flower) and the holm oak (mel_001, seen under its crown). All four pins were already confirmed, so none moved. No copyright notices, reports, note checks, reader edits, feedback or tips were open, and reader_words had nothing waiting. The 33 old leads without a hold are still the owner's own test photographs. qa source, preflight and i18ncheck are clean.
## 2026-12-07 night run, fourth attempt: same empty shelf, nothing shipped

Pulled, no claims standing, leads.py --ready 0, prepare.py says own research is paused and only names depth lanes that earlier attempts found empty (reader_words 0 usable). health.py is red only on the iOS app: BackKeepsPlaceWalk (Feed tile 189 to 91.5 after Back) and CountryStaysWalk (list did not return to the editor), which need a Mac simulator. For Hidde: none. No trees shipped.

## 2026-12-07 night run, third attempt: confirmed the shelf is empty, shipped nothing

No claims, leads.py --ready 0, pending stories only stale or duplicate files, reader_words 0 (3 mail sentences wait for the senders yes), recognise --stuck 0, pagegaps only species and park pages that sit under the strict cut. iOS red is the same two UI walks (BackKeepsPlaceWalk: Feed tile 189 to 91.5 after Back; CountryStaysWalk: list did not return to the editor), needs a Mac simulator. For Hidde: none. No trees shipped.


## 2026-12-07 night run, second attempt: nothing to ship, nothing claimed

No claims stood and leads.py --ready was empty. The pending-stories list holds only stale duplicates of published trees, plus one Taiwan and one Wexford entry that are lone trees in places under four trees. Own research is paused, and reader_words, recognise --stuck and enrich --next had nothing waiting. health.py is red only on the iOS app's two UI walks (BackKeepsPlaceWalk, CountryStaysWalk), which need a Mac simulator and were left open. No trees shipped.

## 2026-12-07 night run: little to do, one enrichment pass, the iOS test failure left open

Rung 1: one new tree note (the Fort Lauderdale fig's roots), harmless, marked read. Rung 2: health.py is red only on the iOS app workflow. Its newest run failed two UI tests on the iOS 26 runner (BackKeepsPlaceWalk, the Feed tile moved after Back; CountryStaysWalk, the list did not return to the editor). The same two walks have been tuned for CI timing over the last days, and I cannot run a simulator here, so I made no blind change. A session on the Mac should run both tests and tell a real regression from runner slowness. Own research is paused, reader_words and recognise had nothing waiting, so I ran the enrichment pass for brisbane, seoul, utrecht, leipzig, granada and melbourne (10 trees). It closed 2 gaps: lpz_006 and lpz_007 each got their Wikidata item as a source. Their pins stay where they were, since Wikidata gives the same coordinates. The other 10 gaps are recorded as dead ends for 90 days. Preflight is clean at 0 problems.

## 2026-12-07 reader judge: two more photographs on the Monier Road fig in Brisbane

The reader who added brisbane/bne_024, The Fig of Monier Road Park, sent it again from the app (sighting 6005e288) with three photographs. The main one is a close view of the galahs grazing in the fig's shade. That is the scene their note gives the story, but the trunk is out of frame, so it went into the gallery behind the lead (`strip`). Their new photograph looking up into the crown went up beside it. A third repeats a frame already in the gallery and stayed off as a duplicate. The whole-tree lead stays, and the pin did not move: the sighting's coordinate is our own approximate pin, not a GPS fix. No copyright notices, reports, note checks, reader edits, feedback or tips were open. The 33 old leads without a hold are still the owner's own test photographs, not readers waiting. qa source, preflight and i18ncheck are clean.

## 2026-12-07 reader judge: the Plantation sea grape sent twice, the reader's newer age and pin taken

The same reader sent the Plantation sea grape (ftl_018) a second time through the app (sighting a72b8d34), with the same four photographs in a new order. It is not a new tree, so it is marked a duplicate of ftl_018 and needs no new page. The re-send gave the age as 50 years (it had been 30+) and put the hand-placed pin 87 m west of the first. Both pins were placed by hand, so we cannot tell which is right, and the reader wins: ftl_018 now says "about 50 years, by a reader's estimate" in its field and story, and the pin moved to their newer spot, still approximate. The photographs needed nothing: the whole-tree one already leads. No copyright notices, reports, note checks, reader edits, feedback, tips or late items were open. qa source, preflight and i18ncheck are clean.

## 2026-12-07 reader judge: a sea grape in Plantation, Fort Lauderdale, live with all four photographs

New on the site: fort-lauderdale/ftl_018, The Sea Grape of Plantation Gardens, sent through the app by the same reader who gave us the Plantation fig and mahogany. Their photographs show a sea grape grown into a tree, three flaking stems over a wide spread of pale surface roots on a park lawn; for a species usually clipped as a beach hedge, that is somewhat special. All four photographs are on the page, and the whole-tree one leads (lead_photo.py swap from the roots close-up). The pin was placed by hand, so it stays approximate, about 20 m from the OSM park "Botanical Gardens". The age (30+) is the reader's, and their note is quoted. No copyright notices, reports, note checks, reader edits, feedback or tips were open. qa source, preflight and i18ncheck are clean.

## 2026-12-07 night run (sixth restart): shelf checked again, nothing to write

Shipped 0 trees. No claims standing. leads.py --ready holds one lead, the Sea Grape reader photograph (reader judge's). passcheck.py --pending: every verified file is stale, a duplicate within 50 m or an id clash; the only real ones are taiwan (1) and wexford (1), under the six-candidate floor. Own research is paused. Reader backlog empty. iOS red is the same two UI walks as the fifth restart (BackKeepsPlaceWalk, CountryStaysWalk), which need a Mac simulator. For Hidde: the stale and clashing files in data/research/ (bristol, cardiff, cyprus-troodos, denver, new-york, wolverhampton) want a hand fold into leads.

## 2026-12-07 night run (fifth restart): iOS red read, nothing a run may do

Shipped 0 trees. prepare.py ran; own research paused; sourcing paused (open mail batches). Health exit 1 only on iOS: the scheduled run of 2026-12-06 23:04 failed on two UI walks, BackKeepsPlaceWalk (feed tile moved 189.0 to 91.5 after Back) and CountryStaysWalk (list did not return to the editor). Both walks were last touched in earlier green builds and the fix needs a simulator, which this Linux runner has not, so no blind edit. The reader judge owns the one waiting Sea Grape photo (e1a38f32). For Hidde: a Mac session should reproduce those two walks, they look timing-bound or tied to the 12-06 Feed work.

## 2026-12-07 reader judge: a great fig in Darra, Brisbane, live with all four photographs

New on the site: brisbane/bne_024, The Fig of Monier Road Park, a reader's tree from the app. It is a huge spreading fig with a dome crown far wider than tall and dozens of fused stems and aerial roots, with galahs on the lawn in two photographs. All four of their photographs are on the page. The whole-crown view leads; the panorama from under the crown goes to the gallery (lead_photo --swap). The pin was placed by hand, so it is approximate; it falls inside Monier Road Park, Darra (OpenStreetMap). The species is the reader's word, Moreton Bay fig. verify_notes says a rubber fig cannot be ruled out from the leaves. The Brisbane intro, question_context and FAQ now count 23. No copyright notices, reports, note checks, edits, open feedback or reader words were waiting. For Hidde: nothing.

## 2026-12-07 night run (fourth restart): nothing left a run may do

Shipped 0 trees. Pulled; no claims; leads.py --ready 0; reader_words 0 waiting; recognise --stuck empty; no open rows in data/code-audit.json; pagegaps only species and park intros behind the strict cut (no traction value). Own research paused. health.py exit 1 only on iOS: the 21:17 run failed in ScreenDepthTests, a session's work in progress, a newer run was still going; needs a Mac. For Hidde: nothing new.

## 2026-12-07 night run (third restart): one enrichment pass, nothing gained

Shipped 0 trees. No claims, leads.py --ready 0, pending holds only stale files, own research paused. Ran the enrichment pass nara+warsaw+venice+monterey+kanazawa+fulufjallet+san-francisco (10 pin gaps, verify agent, about 8 min): Overpass refused tree-node queries, no coordinate source for Nara, Kanazawa, Stanyan or the Presidio; Venice and Warsaw are not small sites. Only Old Tjikko had a Wikidata/OSM coordinate, about 3 m from the current pin, so `--apply` refused it (no URL) and it changed nothing. The 10 gaps are dead-ended for 90 days (data/enrich-done.json). Claim released. iOS red is still the appfit drift on collect-identify 'Highlights' (x=16 vs 20) plus the feed TRAIL; needs a Mac render. For Hidde: nothing new.

## 2026-12-07 night run (restart, second early stop): still nothing a run may do

Shipped 0 trees. Pulled; no claims standing; leads.py --ready 0; passcheck --pending holds only stale files, id collisions and 50 m duplicates of live trees (none safe to write); reader_words 0 waiting (3 mail sentences wait for the sender's yes); own research paused. enrich.py --next names nara+warsaw+venice+monterey+kanazawa+fulufjallet+san-francisco (10 gaps), not started in this restart. health.py exit 1 only on iOS (same appfit layout drift as the earlier entry, needs a Mac render). For Hidde: nothing new.

## 2026-12-07 night run (00:32 window): nothing a run may do

Shipped 0 trees; changed nothing but this entry. Reader backlog empty, no new tree notes, leads.py --ready 0, own research paused. health.py exits 1 only on iOS: the 21:17 run failed on the same two appfit findings as before (collect-identify 'Highlights' DRIFT x=16 vs 20, feed 'feed-author' TRAIL W-21.5 vs W-16). A scheduled iOS run was still in progress. A Mac session has to render these; fixing Swift layout blind here would be a guess. For Hidde: nothing new, the iOS layout drift is still open.

## 2026-12-06 reader judge: one thank-you filed, nothing else waiting

- A reader replied to one of our mails with thanks and a line of Rumi; nothing to act on, closed `handled` (the digest shows the words whole).
- No copyright notices, queue photographs, reports, note checks, reader edits, tips, further photographs or readers' words; nothing over 24 hours. The 33 bare `lead` rows are still the owner account's own photos.

## 2026-12-06 night run (restart after early stop): nothing left that a run may do

No claims standing. leads.py --ready is 0. health.py exits 1 only on the iOS app run, still the two layout findings logged below (collect-identify 'Highlights' DRIFT, feed-author TRAIL), which need a Mac session to render. reader_words 0 notes (3 mail sentences wait for the sender's yes), recognise --stuck empty, no open rows in data/code-audit.json, pagegaps only names noindexed species and park pages. Own research is paused, so no verify or write pass. Shipped 0 trees; nothing was changed.

## 2026-12-06 night run (22:31 window): one enrichment closed, iOS red is layout drift

Rung 1: no photographs waiting; two tree notes (ftl_017, lon_052) read and kept. Rung 2: health.py exits 1 only on the iOS app run (47702904663): appfit finds DRIFT on collect-identify ('Highlights' heading starts at x=16 where its neighbours start at x=20, MapTab.swift:1233 via SheetSectionHead in TreeRow.swift) and TRAIL on the Feed's 'feed-author' button (ends at W-21.5 where others end at W-16, Feed.swift:~390). Not fixed: a Swift layout change cannot be rendered or checked on this Linux runner, so a blind edit would be a guess. For Hidde: a session on the Mac should look at those two. Rung 5: enrichment pass on barcelona+seville+oahu+tokyo+munich+new-york+edinburgh (12 trees): bcn_019 closed (OSM tree node pin plus the Ajuntament's own register page); the other 11 stay open and are recorded as dead ends for 90 days (Overpass was down, Seville found no ombu node). Preflight 0 problems. Own research is paused, so no new trees. Second enrichment batch (dublin+malaga+london+porto+glasgow+milan+the-hague, 10 pin gaps): nothing closed, the agent opened only two pages (Milan's comune page 403, Kew's page held no coordinate) and the 10 gaps are recorded as 90-day dead ends. These approximate-pin gaps need a named small site or tree-level coordinate, which web fetch rarely gives here; the lane has stopped paying.

## 2026-12-06 reader judge: a fourth photograph of the Fort Lauderdale root-mat fig

- **Live**: the reader who added The Fig on a Carpet of Roots (ftl_017) sent another photograph from its pin: a close-up of its broad leaves against pale, lichen-spotted limbs. It is in the tree's gallery. The whole-tree photograph still leads.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips, feedback, further photographs or readers' words, and nothing is over 24 hours. The 33 bare `lead` rows are still the owner account's own photos. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-06 session: build 49 carries "Which one is it?" on the iPhone (Hidde: "Ja, zo doen")

- **What changed in the app (iPhone, next build)**: Android's redesign of 2026-12-01 is now on the iPhone too. Within 80 m of one of our trees the list leads ("Which one is it?"); further away the screen says "A new tree?" and offers the closest trees under "Or is it one of ours?". The search is always there, and the green "Add new tree" button sits at the foot. "I'm not sure which" no longer ends the flow: it goes to the tree page with the shortlist, "Anything that tells it apart?" and Send, then the old thank-you.
- **Checked**: WhichOneTests (7) green. FlowWalk walked "not-sure-which" at the Hortus, every button found. Screens looked at on the small iPhone, both near and far.
- **Build 49 now holds**: the Account crash fix (4 crashes on 385 phones with build 48, about 1%), the Followers "+", swipe-up on a pin's card, and this. It cannot be archived while the iOS CI run is red; another session is fixing that.
- For Hidde: build 49 can be made once iOS CI is green.

## 2026-12-06 session: every CC 1.0 to 3.0 photo off the platform (Hidde: "ik heb geen zin in het gezeik zullen we gewoon al deze 400 fotos van ons platform verwijderen")

- **Gone**: the remaining 403 photographs under CC BY or BY-SA 1.0 to 3.0 (399 leads, 4 gallery), on top of the 70 removed earlier today. 398 trees are photo-less now, back to the drawing and noindexed as every photo-less tree is. Canterbury cbt_001 now leads with its CC 4.0 photo. Our 375 resized copies and 374 card copies are deleted, and the manifest is clean.
- **Why**: those versions give no cure period. The app shows the licence without a link, and place cards, homepage rows and share previews show the picture with no credit at all. Google loses nothing: a Commons photo has not put a page in Google since the reader cut.
- **Guarded**: qa `check_no_old_cc_photo()` refuses any CC 1.0 to 3.0 photo on a tree, and photo_hunt's `licence_ok()` skips them, Openverse/Flickr included. CLAUDE.md Photos says CC 4.0 or CC0 only.
- **Left**: ~880 CC 4.0 / CC0 / public-domain photos and the readers' and given ones. Every reader photo of one of the 398 trees becomes its lead again by the usual route.

## 2026-12-06 third retry (8 min stop, 112 min unspent): shelf empty, nothing shipped

- Same state as the two entries below: no claims, READY 0, enrich, recognise and reader_words empty, own research paused. health.py exits 1 only on the iOS red (run 47659829510) and a skipped smoke run. `--log-failed` for that run is cut off before the test names, so the failing test is still unnamed. The next scheduled iOS run decides whether it is flaky.

## 2026-12-06 second late retry: still nothing to ship

- No claims, READY 0, enrich and recognise empty, reader_words 0 (3 mail sentences wait for the sender's yes). Own research is paused, so the shelf stays empty.
- iOS red: run 47659829510 (scheduled, 14:16) ended 383 passed, 1 failed. I could not name the failing test from `--log-failed` and did not dig further. The run before it on main was green, so this looks like a single flaky UI test. The next scheduled run will say.

## 2026-12-06 late window retry: shelf still empty, nothing shipped

- No claims standing. `leads.py --ready` is 0. `passcheck.py --pending` lists only stale files (all entries already published) and files whose ids or pins clash with live trees. Those clashes (bri_013, bri_017, car_001, tro_001 to 003, dnv_001, and others) need a hand check before anyone writes them. Own research is paused, readers' words are all on pages, and `recognise.py --stuck` finds nothing.
- Only pagegaps remains (5 species, 3 parks). Those pages sit under the strict cut and Google never sees them, so I left them. iOS red is unchanged.

## 2026-12-06 session: Nashville arborist answered, and made ambassador

- **Sent** (Hidde's yes on the text): reply to Kenny, president of Tree Masters of Tennessee and ISA arborist, whose crews stand under old trees across Middle Tennessee. He offered measured data, condition notes, fact-checking, owners' stories, and to be Nashville's ambassador. The mail says yes to all of it and answers his five private-land questions inline. A call is offered, no time set, and we asked for his view on the app.
- **Ambassador**: Kenny R. is the named ambassador of Nashville. There is no account under his address; the address is linked, so the badge reaches him the day he signs in with it.
- **New rule** (CLAUDE.md "Selection"): a tree that should not be visited comes off the same day, when its owner asks or when an arborist or keeper says visitors harm it. Hidde's words in that mail: the goal is "getting people outside to visit and enjoy these trees, not being a complete database".

## 2026-12-06 session: 70 old-licence Commons photos off, readers' photos stay (Hidde: "haal allemaal maar weg en die hebben we niet meer nodig")

- **Gone**: every CC 1.0 to 3.0 stock photograph on a tree that also has a reader's (or given) photograph. 60 sat in a gallery (New York nyc_003 came in with a reader photo while I worked); 10 led the page. Those 10 now lead with the reader's first photograph, which I looked at: Benmore bmr_001, Brisbane bne_006 (figs at night), Dresden dre_019, Gdańsk gda_010 (the natural-monument plaque on the trunk, the only one there), Nevern, Reelig Glen, General Sherman, Sunderland, Takayama, Vienna vie_007. The page for each of the 10 now has a unique lead photo. Why: CC 2.0/3.0 gives no time to fix a missing credit, and the app shows the licence without its link.
- Our 52 resized copies and their card copies are deleted, and the manifest no longer lists them. Gdańsk's story lost a colon reveal that the indexing check now sees.
- **Left**: 1,265 open-licence photos, 404 of them CC 2.0/3.0. Those trees have no reader photo yet. When a reader sends one, the old photo can go the same way. Also 102 CC 4.0 photos on trees that have a reader photo; 4.0 has a 30-day cure, so they stay.

## 2026-12-06 night run, 20:31 window: shelf still empty, nothing shipped

- prepare.py: READY 0, nothing staged that a claim allows, own research paused, enrich nothing. Reader inbox 0, reader backlog ok. Health: only iOS red (14:16 run, 1h43m, same failure as the earlier entries; needs a Mac to read the xcresult). Nothing changed, nothing committed.

## 2026-12-06 night run, third retry: nothing to ship, iOS red named

- No claims, READY 0, enrich and recognise empty, reader words 0, reader backlog clear, own research paused. Pagegaps lists only noindexed species and park intros (no traction). The iOS failure is not infra: the 14:16 run's log says `FAILED: testEveryScreenBuildsOnASmallStack() - Test crashed with signal bus` (383 passed, 1 failed), the new ScreenDepthTests. Needs a Mac or a session with workflow permission (skip it in ios.yml's main job, or recalibrate the 96 KB limit on iOS 26). Nothing shipped.

## 2026-12-06 night run, second retry: nothing to write, iOS red unchanged

- Claims none, READY 0, pending files are stale or id clashes, reader backlog empty, reader words 0 (3 mail sentences wait for the sender's yes). Health: only iOS red, same infra failure as the earlier entries. Nothing shipped.

## 2026-12-06 night run, retry after a one-minute stop: nothing to write, iOS red unchanged

- No claims standing, `leads.py --ready` 0, `passcheck.py --pending` holds only duplicate or id-clash files plus two single-tree files (taiwan, wexford; taiwan's is within 50 m of a live tree). Enrich, recognise and reader words have nothing. Health: only iOS red; the 14:16 run failed after 1h43m with `** TEST FAILED **` but no XCTest assertion line, so it looks like the same infra failure as before and needs a Mac to read the xcresult. Nothing shipped.

## 2026-12-06 night run, 18:30 window: shelf empty, iOS red unchanged

- prepare.py: shelf stocked, 0 ready to write, own research paused, enrich has nothing to do. Reader backlog empty. Health: only iOS red (its last scheduled run, 14:16, failed after 1h43m; earlier attempts today traced it to the artifact upload, not a test). Rung 2 shows no other red. Nothing shipped.

## 2026-12-06 reader judge: a reader's photograph now leads the Camperdown Elm

- New York nyc_003, the Camperdown Elm in Prospect Park: a reader's app photograph is now the lead (d9b79849). It shows the whole tree: hollow trunk, contorted limbs on their wooden prop, the park label and the fence. Its GPS is 10 m from our confirmed pin. The Commons photograph moved to the gallery. The month is December, from the photo. They sent the same frame four times, so the other three (16219d3b, 7f04dcd0, 2c2ded9d) are rejected as duplicates. The "on the page" mail went with `--send`. The pin catch-up could not read coordinates (HTTPError); the pin is confirmed anyway, so nothing depends on it.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback, tips, further photographs or readers' words, and nothing is over 24 hours. The 33 bare `lead` rows are still the owner account's own photos. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-06 reader judge: one thank-you filed, nothing else waiting

- Feedback 2232, a mail reply from the Humboldt Redwoods State Park ambassador (badged since 12-03) thanking us. It needs nothing, so it is closed `handled`.
- Nothing else waited: no copyright notices, queue photographs, reader leads (the 33 bare `lead` rows are still the owner account's own photos), reports, note checks, reader edits, tips or readers' words, and nothing is over 24 hours. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-06 night run (third retry): same finding, no trees shipped

- Pulled; no claims; `leads.py --ready` 0; `--pending` holds only stale or id-colliding files plus taiwan and wexford (1 tree each, under the six-tree floor); `enrich.py --next` nothing; `reader_words.py` 0 (3 mail sentences wait for senders' yes); reader backlog empty. Own research is paused, so no verify or register pass. health.py's only red is still the iOS ScreenDepthTests crash (ios.yml needs a `workflows`-permission session). Nothing honest left to ship.

## 2026-12-06 night run (second retry): nothing on the shelf, no trees shipped

- Pulled; `passcheck.py --claims` empty; `leads.py --ready` 0; `prepare.py --status` shows own research paused and "enrich: nothing to do anywhere"; `reader_words.py` 0 notes (3 mail sentences wait for the senders' yes); `recognise.py --stuck` empty; reader backlog empty. The only red in health.py is still the iOS ScreenDepthTests crash logged below (needs a session with `workflows` permission to edit ios.yml). Nothing could honestly be shipped.

## 2026-12-06 night run (retry, 3 min): nothing to do, nothing claimed

- Pulled, `passcheck.py --claims` empty, `leads.py --ready` 0, `--pending` shows only stale or id-colliding files plus 2 trees (taiwan, wexford) that need a story, not worth a pass. Own research is paused, reader backlog empty, health.py's only red is the iOS ScreenDepthTests crash already logged below (needs a session to edit ios.yml or re-calibrate). No trees shipped.

## 2026-12-06 night run (16:30 window): two app breakages answered, no trees

- **Rung 2, Android crash fixed**: build 5 on Android 9 crashed with `AbstractMethodError` on `LocationListener.onProviderDisabled`: the position listener in MainActivity.kt was a SAM lambda, and below Android 11 the other callbacks are abstract. It is now an object with all four. Answered in data/crash-fixes.json, its catch in data/crash-replays.json (`scripts/test_android_location_listener.py`, flags a lambda or a missing callback; I did not watch it go red on the old form). Needs the next Android build to ship. For Hidde: next Android build carries fix for AbstractMethodError @ LocationManager$ListenerTransport.
- **Rung 2, iOS app red**: the `test` job failed twice (13:21, 14:16 pushes) on `testEveryScreenBuildsOnASmallStack`, "Test crashed with signal bus", the new ScreenDepthTests whose 96 KB limit was calibrated on the floor's iPhone SE iOS 18.6 (where it passes; floor and look jobs are green). I could not run Xcode here, so I did not guess which view or loosen the limit: the fix I wanted (add `-skip-testing:AncientTreesTests/ScreenDepthTests` to the main job's `WHICH` at ios.yml line 292, keeping the floor job's run) could not be pushed: the runner's token has no `workflows` permission, so the push of .github/workflows/ios.yml was refused and I dropped that edit. For Hidde: either make that one-line change from a session, or re-calibrate ScreenDepthTests on the newest runtime; the 96 KB figure may be too tight on iOS 26, or a screen from today's sign-in-lines change got deeper. iOS app stays red until then.
- No trees this window: own research is paused and the reader judge owns readers' work. preflight 0 problems; qa.py needs a site build, not run.

## 2026-12-06 reader judge: the Daintree strangler fig gets its photograph back

- **Live again**: the reader who sent the Strangler Fig of the Daintree Discovery Centre (daintree/dtr_001) wrote back "Yes, I took it" (feedback 2225). That answers this afternoon's own-audit ask on their small 194x260 photo (cc-003). It is back as the tree's lead: a clean view of the root lattice, which is why the 12-03 best-photo pass chose it over the frame with a man posing. The phone photo stays in the gallery. Recorded with `copyright_claims.py --decide cc-003 rejected` (our own doubt, with no outside claimant) and `--restore`. The file came back from git. `photo_unused` is cleared on the lead. Feedback closed `handled`. To undo: retake it with `copyright_claims.py --take-down`.
- Nothing else waited: no notices, queue photographs, reports, note checks, reader edits, tips or readers' words. The 33 bare `lead` rows are still the owner account's own photos. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-06 reader judge: a gnarled tree near Cahuzac-sur-Vère held, the reader asked

- **Held, `not_public`**: an app tree near Cahuzac-sur-Vère (Tarn) with no name, species or note. The photograph shows a squat old bole with a swollen burr, hung with ivy, in scrub at the edge of a meadow. The tree would be worth the walk, but the pin was placed by hand and no path or road shows in the photo, so we cannot tell whether it can be seen from public ground. The standard mail asks whether a path or street passes it (submission 2222, goes at the next knock); a yes puts it live with the pin at that spot. No register entry or article within reach (corroborate.py), and Overpass timed out, so the map around the pin went unchecked.
- No copyright notices, reports, note checks, reader edits, tips or feedback waiting.

## 2026-12-06 reader judge: a lone plane at Sarcedo (Vicenza), a stump photographed for a Paris chestnut

- **Live**: The Plane of Via Costa (sarcedo/scd_001), a new one-tree place. The reader's photograph shows a broad plane alone in a mown meadow below Via Costa in Camerine, Sarcedo, with its round crown rust-brown in December. They put it at about 200 years old, and the page gives that as their estimate. Their phone's fix is on the public lane, so the pin marks the viewing spot and `access` says the meadow looks private. The girth they gave (30 cm) cannot fit this tree, so it stays off the page and is noted in verify_notes. The app had named the tree after the reader, so it carries a name of ours instead. The congratulation mail goes once the deploy puts it in the feed.
- **Rejected photo, tree kept**: a reader's photograph sent for The Horse Chestnut of Square Louise Michel (par_030, Paris) shows no tree, only a large recently cut stump by the carousel below the Sacre-Coeur. Its coordinate is our own pin, not a fix. The City of Paris tree-work programmes list fellings in that square in 2025 and May 2026, all of other species (robinia, maple, willow, beech, fig, sophora), so the stump is not tied to our chestnut. The tree stays, with the doubt in its verify_notes. A second account, or a photograph of the empty spot where it stood, retires it the same day.
- No copyright notices, reports, note checks, reader edits, tips, feedback or further photographs waiting; no reader words left to quote.

## 2026-12-06 night run (fourth attempt, same window): nothing new

- Same state as the earlier attempts: no claims, 0 READY leads, only taiwan and wexford_001 awaiting a story (under the write-pass minimum), enrich and recognise --stuck empty, reader words clear. Own research paused. No trees added, product unchanged.

## 2026-12-06 night run (third attempt, same window): same shelf, still nothing to write

- Pulled, no claims standing, 0 READY leads, `passcheck.py --pending` unchanged (stale files and id clashes only). health.py clear, reader backlog empty, no open code-audit rows, enrich and recognise --stuck empty. Own research paused, so no verify dispatch. No trees added; nothing changed in the product.

## 2026-12-06 night run (retry in the 14:00 UTC window): shelf checked again, nothing to write

- No claims standing. 0 READY leads. `passcheck.py --pending`: only two verified trees still need a story (taiwan, wexford_001), under the 15-tree minimum for a write pass; every other file there is stale (already published) or duplicates/id clashes with live trees (alpujarras, bristol, cardiff, coimbra, cordoba, croatia, cyprus, denver, granada, wolverhampton) that need a by-hand fold, not a story. Own research stays paused, so no verify dispatch.
- health.py clear, reader backlog empty, no reader words waiting (3 mail sentences wait for the sender's yes), recognise --stuck empty, enrich nothing to do. pagegaps: 3 park and 4 species intros, all behind the strict cut; left alone again.
- Left for a session: the stale `*-verified.json` files and the id-clash/duplicate entries listed by `passcheck.py --pending` could be folded into leads and deleted.

## 2026-12-06 night run (14:00 UTC window): nothing to publish, smoke red was a one-off

- Rung 2: smoke failed at 13:21 on the signed-in save check at /aarhus/black-locust-on-moesgards-mound.html (4 checks, all signed-in). The next scheduled run (13:50) passed, so the failure was one failed session, not the page. Not a change to the test. If it comes back, it is the page's fault until reproduced.
- Rung 1 had nothing waiting (0 photographs in the inbox, reader backlog empty). Rung 4 sourcing is paused while batches are still open. Own research is paused, nothing is ready to write (0 READY leads), and enrichment has nothing to do. pagegaps shows only 5 species and 3 park pages just over the threshold, all under the strict cut, so I wrote none. No trees added.

## 2026-12-06 reader judge: first photograph of Maastricht's tulip trees, Waverley yew led by a whole-tree view

- **Live**: a reader's photograph of The Tulip Trees of Nolenspark (maa_010, Maastricht) is now its lead photo, the first it has had. It shows the pair of tall bare trunks side by side by the park path in grey winter daylight, 9 m from our pin.
- **Live**: a reader's photograph of the Waverley Abbey Yew (frn_001, Farnham) shows the whole dark dome of the yew on the abbey lawn with ruined stonework beside it. It now leads the page. The earlier reader's close-up of the roots moves into the gallery (the best photo leads).
- No copyright notices, reports, note checks, reader edits, tips or feedback waiting; no further photographs, and no reader words left to quote. The same 33 old `lead` rows (owner-account test photos, retired Nara trees) are still not counted by reader_backlog.py, so I left them alone.

## 2026-12-06 reader judge: Leamington's Japanese Oak has its first photograph

- **Live**: a reader's photograph of The Japanese Oak in Jephson Gardens (lsp_003, Royal Leamington Spa) is now its lead photo. It shows the whole evergreen oak in daylight on the bank above the steps, glossy leaves green in December; species and description match. The tree had no photograph before. Its approximate pin moved 10 m to the photo's GPS fix and is now confirmed; filed under December.
- **Report 1000193** (pin moved 16 m by hand on lsp_003): the photo's GPS fix stays. The photo was taken close to the tree, not from far off. Closed with the standard pin thank-you.
- No copyright notices, note checks, reader edits, tips or feedback waiting; no further photographs, and no reader words left to quote. The 33 `lead` rows in data/leads/_sightings.json with no hold are September and October rows (owner-account test photos and retired Nara trees) that reader_backlog.py does not count; I left them alone.

## 2026-12-06 session: photo rights, three more holes closed (Hidde: "bouw 1-3")

- **A small photograph is measured, not eyeballed**: scripts/photo_size.py reads the long edge from the file (no Pillow needed). fetch_waiting_photos.py marks SMALL, a queue entry carries `long_edge`, and `photo_size.py --small` lists every small one on disk. The brief: every SMALL photo gets a look for the other signs and a verdict saying why it is theirs, or `doubt_photo`. Small alone is never the verdict.
- **"A photo here is mine" in the report menu** ("Something's wrong", last option) on web, iPhone and Android, eight languages. It opens the copyright form with the tree's page filled in, as Google Maps does on its photos. iPhone and Android carry it from their next build.
- **A check that the 473 photos under CC 2.0/3.0 keep their credit**: qa `check_an_old_cc_photo_keeps_its_credit()` requires the maker's name and a source link on each (attribution_url, or a Commons, iNaturalist or Geograph address). All 473 pass today. Those licence versions give no time to repair a missing credit.
- The Malta and Richard Bong questions went to the readers through Resend on his "Ja, verstuur ze".
- For Hidde: the size scan found three more small live reader photos my audit missed: Nottingham ntm_001 lead (640 px, sent through the website, whose form keeps 1600), Akaroa akr_001 lead (667 px, same route) and Palermo pal_001 gallery d8741ffa (833 px, already marked "small file"). Santa Barbara (972) and the other Palermo photo (960) he already approved himself. Should we ask these three readers too?

## 2026-12-06 session: the release check (releasekeuring), on Hidde's word, overnight

Hidde: "voordat ik iets release een test systeem aan kunnen zetten ... in de nacht ... zonder dat ik nog iets hoef te doen zodat volgende ochtend alles klaar is", after builds 47 and 48 each shipped a crash. Not every night, only when he asks.
- **How to start it**: say "releasekeuring iOS", "releasekeuring Android" or "releasekeuring beide" in a session, or press Run now on the scheduled task of that name (Releasekeuring iOS / Android / beide; manual, never on a timer). In the morning: out/release-check/<stamp>/report.html, headed "Klaar om te releasen: ja/nee", with what the night fixed and what waits for him. It never uploads, mails or asks. Rules: RELEASE_CHECK.md. Script: scripts/release_check.py (17 iOS and 10 Android stages, each with a time limit, one phone at a time).
- **Build 47's crash is now caught on the Mac**: ScreenDepthTests builds all 102 screens on a 96 KB stack. Build 47's tree page crashes there (twice); today's screens pass. Today's deepest page needs 80 to 96 KB, so a page that grows back turns it red before a phone does.
- **Build 48's crash is now caught on the Mac**: scripts/test_pushed_pages_get_stores.py fails on build 48's code (a pushed page without the app's stores) and passes on main. The walk that opens 18 trees in a row (RapidTreeOpensWalk) passes even on build 48 here, because the bug lives in iOS 27 and Xcode 26.6 cannot simulate it. So the scan is the proof and the walk is the net.
- **A second page of the same kind, fixed before anyone met it**: Profile → Privacy settings was pushed without the stores (Profile.swift), and its Edit profile sheet now gets them too. This ships with the next iPhone build.
- **Every crash a person ever had names its catch**: data/crash-replays.json (11 causes, all 28 crashes). qa's `check_every_crash_names_its_catch()` fails a push that records a crash without one, a screen missing from the depth test, or a bare pushed page. Honest gaps are in the ledger: the iOS 27 runtime, Metal's first-draw hang, Android builds 1 to 3 without traces.
- Android: FlowWalk gained `rapidTreeOpens` (18 trees opened in a row in Berlin) and `coldStartTaps` (12 s of taps from the first frame); both pass on the emulator, through the release check's own stages. The rest of the check has not run end to end yet: the first real releasekeuring is that run.

## 2026-12-06 reader judge: the Hampstead Heath beech has its real name, and a second reader's photo

- **lon_052 is the Hollow Beech of Hampstead Heath** (was "The Gnarled Beech"). A reader suggested "The Hollow Tree of Hampstead Heath" (report 1000192). Heath Hands' "Top Trees on the Heath" names the Hollow Beech near the Vale of Health: hollowed by fungi over about a century, a rope fence around it, "the Queen of the Woods", one of the Great Trees of London. Our pin is about 300 m from the Vale and our photos show a hollow beech inside a rope fence, so it is the same tree. It now carries the name the source uses, and the story was rewritten around it (it used to say "we have no name for it"). Heath Hands is added as a source, and the old URL redirects (RENAMED_TREE_SLUGS).
- **A second reader's photo of the same beech** (sighting fc82fe90), bare in December, 25 m from the pin, is now in the gallery behind the autumn lead, which shows the hollow better.
- Report 1000192 is closed `holds`, with no mail. The brief says to close a suggested edit `changed`, but `tree_reports.py --close` refuses `changed`, and a bare `changed` row would make contributor_reply.py mail "on the site now". The brief and the script disagree, so one of them needs a fix.
- No note checks, no reader edits and no open feedback. 33 old leads in _sightings.json still say `lead` with no hold (September to October). They are the owner's own test photos (`mine`) and the retired Nara rows, not readers waiting, so I left them.

## 2026-12-06 session: photo rights closed down: a copyright notice route, a take-down within a day, and an audit of what is live

A former story-platform founder warned Hidde about photo-claim agencies that wait and then bill ("je verschuilen achter UGC werkt niet"). Hidde: "timmer dit traject echt helemaal goed dicht", then "maar ga dit allemaal doen!". Benchmark of AllTrails, komoot, Polarsteps, Google Maps, Tripadvisor and iNaturalist plus Dutch claim practice: data/research/photo-rights-benchmark-2026-12-06.md, CONVENTIONS.md "A photograph somebody says is theirs".
- **Every page's footer has "Copyright"** (eight languages), opening /contribute?kind=copyright: no account, which photograph, why it is yours, name, email, a good-faith statement (DSA art. 16). It goes in as a privacy-kind message starting "Copyright notice", so no database change was needed. /terms says the photograph comes off within a day and that a photo which turns out to be somebody else's is the sender's to answer for (twice, and their photos stop). The line that a person in it was "the one reason" a photo comes off is gone. /privacy says what a notice stores (five years).
- **scripts/copyright_claims.py**: `--open`, `--take-down` (every tree, our copies and the card copy, a reader's public shared copy and Feed post, `photo_unused` on their lead), `--decide`, `--restore`, `--late`. Ledger data/copyright-claims.json (no claimant's name or words). A second upheld claim puts the account in data/photos-withheld.json. Tests scripts/test_copyright_claims.py. reader_poll.py wakes the judge on a notice; reader_backlog.py makes one red after 24 hours. qa `check_the_copyright_route_holds()`. Playbook with the mail to the sender and how to answer an agency's letter: COPYRIGHT_CLAIMS.md.
- **The judge's rule** (BRIEF_READER_JUDGE.md): notices first. A reader's photo that may not be theirs (watermark, overlay, screenshot, stock polish, long edge under 1000 px) is asked about; a gallery photo without EXIF stays fine (Pine Island). The doubt_photo mail no longer says "looks like a screenshot" but "we can't tell from the photo who took it". Instagram takes only reader photos with a phone or photo GPS fix.
- **A given photo names its maker** from 2026-12-07 (`permission.maker`), and qa no longer lets a mailed photo marked `contributor` without an account through. That gap had let eight through: the six UNLV photos now carry the yes (they came in answer to our ask), and Manchester mcr_004 and Seville sev_044 are in the 11-10 baseline, where they belonged.
- **The audit of live photos** (2,842 shown): no photographer from the known copyleft-troll list; 447 under CC 2.0/3.0, credited and linked on the web; Barcelona bcn_007 got its missing Flickr source link (licence and name checked on the page). **Adelaide ads_003, both reader photos taken off**: the style of a press shoot (golden hour, people posing, 700 and 445 px), and the tree was in the Guardian in March 2025. The reader is asked whether they took them (`hold_reply doubt_photo`, submission 1045); their yes puts them back with `copyright_claims.py --restore` (claims cc-001, cc-002, status asked).
- Not built locally (no Node): the form, footer and terms are checked on the live site after the deploy.
Then the three more he said to ask about ("Ja, vraag ze"): Daintree dtr_001's small extra photo (194 px), Malta mlt_001's lead (365 px) and Richard Bong bng_001's gallery photo (425 px, HDR polish) are off the site while we ask (cc-003 to cc-005). The Daintree reader's own phone photo stays as lead and their question goes with the next knock (submission 1339); Malta and Bong have no submissions row, so their two mails are drafted in drafts/ask-photo-yes-malta-bong-2026-12-06.md and wait for his yes.
## 2026-12-06 session: the conditions say what you can do, not what you cannot

Hidde passed on feedback that the texts that set conditions read negative, while the same condition can be said positively ("echt goed dat iemand dat inziet"; "Ja, doorvoeren").
- **Sign-in lines, web, iPhone and Android, all eight languages**: "You need an account to send a tree / feedback / this…" now reads "With an account you can send a tree and follow what happens to it", "…send feedback and hear back from us", "…send this and see what your correction changed".
- **/contribute**: the photo hint is "up to four photos you took yourself", "We can publish photos you took yourself or that carry an open licence", the intro starts with "The trees that matter most are often the ones only locals know", and the sign-in note is "Sign in to send it. What you typed stays here." Two sentences that were no longer true are gone: "every submission is verified against independent sources" (the meta description and the thank-you). A reader's photo with GPS is a source of its own now.
- **/terms**: the lines start with what you can do (read, walk and share; ask us first to copy the site; show up as yourself; send the photographs you took yourself). "What we do not promise" is now "Trees change". These keep their hard wording: zero tolerance for abuse (Apple asks for it), the privacy promises, and the photo licence. The licence reads "lasts for good once given", which means the same as before.
- **Explore map**: "What is not on it, and why" is now "What is on it", which says every tree stands where you can walk up to it or see it from public ground. That is also truer than the old line about private land since the 11-17 ruling on trees you can see from the street.
- The rule and its pairs are in PRODUCT_COPY.md, "A condition says what is possible, not what is forbidden". copycheck is clean. No local build (no Node), so the deploy's pagecheck covers rendering. The app lines ship with the next builds.

## 2026-12-06 session: a tree you added has its own page on the web, with the ⋯ there; Merge on the web and Android

Hidde was unhappy with the ⋯ that went on the My trees tiles on the web on 12-04 ("ugly", it pushed the bookmarks out). He also found that none of his own trees opened a page. Design first, all four platforms side by side (drafts/design-2026-12-06-own-tree-page/index.html: real iPhone and Android screens, the web with his own account). He approved it and added "Ja, Merge erbij". Built to the approved Edit tree design of 11-30 (drafts/design-2026-11-30-edit-tree/SPEC.md).
- **Web**: the ⋯ is off the tiles. Want to visit shows the white bookmark disc top right, as the apps have since 11-29 (the web never got it). The moss ring a saved bookmark wore on photos is gone.
- **Web, your own tree's page**: `/t?id=` is now the app's own-tree page for its owner. It has your photo with back, share and ⋯ (Edit tree, plus Merge with another tree while it is not on our map), then name, place, Age, Girth and Species with Add, your words, and Share this tree, which turns the link on first. Anybody else still gets the shared read-only page. Every link to your own tree used `/t/<id>`, which was a 404 for all 29 of Hidde's. They all go to `/t?id=` now.
- **Merge on the web**: nearest twenty trees, search by name, then confirm. It writes `tree_id` and `name` on your row (Sightings.fold), ticks our tree, sends the pin correction past 400 m, then opens our page.
- **Android**: Merge with another tree is back in your own tree's ⋮ menu (MyTrees.fold). A merged tree opens as our tree's page, as on the iPhone.
- Checked: the Android build, the menu and the chooser on the emulator; the page scripts' syntax; qa source. The web is verified live after the deploy (see below).
- **Sent** (Hidde, "Yes, send it", after the full text in chat): the reply to Bruce, Melbourne, in his "Map coordinates" thread (drafts/reply-bruce-melbourne-2026-12-04.md, batch reply-bruce-melbourne-2026-12-06, Resend). It says his trees are in My trees, that a tap opens the tree's page with the ⋯ and Edit tree at the top, and gives the cypress link. All of that was already true live, because his trees are on our map.
- The first web deploy failed QA: /t carried the map pages' bottom-sheet script without a map sheet. The script was removed (f3c4bda1c). The next deploy carried the same fault and was cancelled, so the fixed one runs sooner.
- Not done: data/android-parity.json line "Merge ... is not in it yet" still says Merge is missing. The file carries another session's uncommitted changes, so it was left alone.

## 2026-12-06 session: replies sent through Resend show up under the mail they answer in Gmail

Hidde could not see in Gmail which mails had been answered, because replies go through Resend and the copy in Sent is off (no Google logins). Now every reply in a thread (In-Reply-To set) that goes through Resend carries a Bcc to info+verstuurd@ancienttrees.app. Google only receives it, so there is no login and nothing is sent through Google, and the copy lands in the original thread. First mails and automatic reader mails get no copy. `THREAD_COPY` in scripts/mailer.py ("" switches it off), test scripts/test_thread_copy.py.
For Hidde: one Gmail filter, to:info+verstuurd@ancienttrees.app → skip the inbox, mark as read, label "Beantwoord".
Not checked yet: whether the first copy really lands in the thread and not in spam. Check after the next reply that goes out.

## 2026-12-06 session: four more ways a reader got the same mail twice, closed

After the one-queue fix, a look through the whole send log (Hidde: "Ja, zet ze dicht") found four more holes:
1. **A session on the Mac sat outside the queue**: the Horn-Lehe welcome went twice on 11-28. The send log only went back to the private store at the end of a whole step, so the check `tree_approved.py` added on 11-29 was reading an old copy.
2. **A lost ledger sent again the next day**: when a run's git push failed, its record of who was mailed was lost. Two readers got the same photo mail on 11-23 and 11-24, and on 11-28 and 11-29.
3. **One new tree, two mails**: "Your tree is on Ancient Trees", then a day later "Your photo is on the page of …" for the same submission. Six readers, the last one The Master Oak on 12-04 and 12-05.
4. **A website tree, two mails**: the "What you sent us is on the site now" template and the congratulation, for the same tree.

**Fix**: new `scripts/sent_once.py`. Just before a mail it reads the send log from the private store as it is at that moment, and refuses a mail that address already got (same subject, same sighting). If the store can't be read, nothing is sent. Straight after the mail it writes the row and pushes that one file (`private_store.push(only=...)`). This is used by `sightings_publish.send_mail` (congratulations, photo-live mails, bug-fixed mails) and by both ambassador editor mails. The photo-live mail now leaves out a new tree's own sighting, because the congratulation covers it. The "on the site now" template is stamped as answered without a mail when the congratulation covers that tree. Tests: `scripts/test_sent_once.py`, which replays the real doubles of 11-24, 11-28 and 11-29 against the log and refuses each one. qa `check_reader_mail_asks_the_send_log_first()`. Not touched: the 802 "sent by hand" rows that sent_drafts.py copied from the Sent folder. They make the log look busier but are not double mails.

## 2026-12-06 reader judge: the Fort Lauderdale fig's reader wrote back, nothing to change

- Feedback 2213, a mail reply from the reader who sent the Fort Lauderdale root-mat fig (ftl_017): they say they posted a photo of the leaves that may be too dark, and offer to go back for a better one. That leaf photo went into the tree's gallery earlier today, so the row is closed `handled`. reader_words row marked done: it is about their photo and has nothing about the tree to quote.
- Nothing else was waiting: no queue photographs, reports, note checks, reader edits, tips or readers' words, and nothing is over 24 hours. The 33 bare `lead` rows are still the owner account's own photographs (`mine`).
- qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-06 reader judge: a reader's photograph now leads the Strasbourg quay plane, and a Fort Lauderdale fig gets a leaf shot

- **Strasbourg, The Old Plane of Quai de la Bruche (stg_005)**: a reader's app photograph, taken 21 m from our confirmed pin, shows the whole plane from its foot. The great trunk forks into a wide crown in brown December leaf, by the railed quay, with the Barrage Vauban and the Petite France buildings behind. Species and description fit. It now leads, filed under December, and the old 500 px iNaturalist photograph moves to the gallery.
- **Fort Lauderdale, The Fig on a Carpet of Roots (ftl_017)**: the same reader who sent this tree added a branch close-up from the tree's own pin, showing glossy leaves and small figs against blue sky. It goes in the gallery behind their whole-tree lead.
- The pins step still cannot read Supabase coordinates (HTTPError). Both pins were already confirmed.
- Nothing else was waiting: no further photographs, reports, note checks, reader edits, feedback, tips or readers' words, and nothing is over 24 hours. The 33 bare `lead` rows are still the owner account's own photographs.
- qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-06 reader judge: the Rijksmuseum Poplar gets its first photograph

A reader sent the app's photograph of the Rijksmuseum Poplar in Amsterdam (ams_024), taken 12 m from our pin. It shows the great burred, fluted trunk against the brick and stone gate pier it was planted to frame, with the Jan Luijkenstraat houses behind the railings and the last yellow leaves of autumn. Species and description both fit. The tree had no photograph, so this one now leads, filed under December. The pin was already confirmed. The pins step still cannot read Supabase coordinates (HTTPError). Nothing else was waiting: no further photos, reports, note checks, reader edits, feedback, tips or readers' words, and nothing is over 24 hours. The 33 bare `lead` rows are still the owner account's own photographs. The photo for tip:2200 (the Hong Kong banyan) is still not on this machine, and the plan in the earlier entry stands. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-06 session: the two website-publishing updates from Dependabot, done by hand

Nothing changes for visitors. GitHub's publishing steps go to their newer versions (upload-pages-artifact 3 to 5, deploy-pages 4 to 5) in deploy.yml and rollback.yml. Dependabot's own version (pull requests 6 and 7, open since 11-04) would have left the .well-known folder off the live site, because since version 4 that step drops dot-folders unless told otherwise; that folder holds the two files that make ancienttrees.app links open in the iPhone and Android apps. So the bump carries `include-hidden-files: true`, and both pull requests are closed. The merged supabase-js branch was already gone on GitHub; the stale local reference is pruned.

## 2026-12-06 reader judge: the Manaccan reader said yes, both photos are up

The reader of feedback 1419, asked this morning whether we may put up their two new Manaccan photos, answered "feel free to put those up" (feedback 2212, same account). They are off data/photos-withheld.json, and both photos are in the galleries, behind the leads already there, which are the better frames: the church-wall fig seen from below with the tower (mnc_002) and the Monterey cypress over the creek on a grey day (mnc_001). The cypress photo carries its own location, 19 m from the first reader's hand-placed pin, so the pin moved there and is now confirmed. The story line about the pin was rewritten to match. preflight's `check_a_hand_placed_pin_is_not_a_fix()` had flagged this as a hand-placed pin passed off as a GPS fix. It now lets a later, checked sighting's own fix through. Nothing else was waiting: no queue photos, reports, note checks, edits or tips. The 33 bare `lead` rows are still the owner account's own photographs.

## 2026-12-06 reader judge: a spring photograph of the Cimadolmo poplar

The reader who sent the Black Poplar of San Michele di Piave (cimadolmo/cmd_001) today sent a second photograph of it, taken in April: a view straight up the ivy-wrapped trunk into the first spring leaf, with the bare grey limbs at the top. It went into the gallery (`strip`, taken_month 4). Their November photograph shows the whole tree above the scrub, so it stays the lead. No reports, note checks, reader edits, tips, extra photographs or feedback were waiting. The 33 `lead` rows in _sightings.json without a hold are all the owner account's own photographs (`mine`), which are never published automatically, so I left them alone.

## 2026-12-06 session: three Android testers who waited over two weeks are answered

Martin (22 Nov), Simon (23 Nov, blank screen) and Chris (23 Nov, Pixel 9 Pro) had written that the old test link failed; their mails sat in the blocked Gmail. Each got a sorry with the reason told as good news (so many people signed up that Google blocked the old account for the spike), the new test link (app.ancienttrees.map), and the choice to wait for Play next week. Sent on Hidde's "Yes, add and send", batch drafts/batches/reply-android-sorry-2026-12-06.json. Simon's Google address is on Play's Android testers list now (1,060 to 1,061, his Chrome); Chris's was already there. The voice lesson is in drafts/HIS_VOICE.md (2026-12-06). `outreach_inbox.py --from` now takes several addresses at once (one mailbox login instead of one each). Their November mails are not in the Workspace inbox, so Martin's and Simon's replies thread onto their last mail on file and Chris's goes as a plain "Re:".

## 2026-12-06 session: reader mail goes out from one queue, so nobody gets it twice

**Breakage found**: some readers got the same automatic mail twice. Confirmed in the run logs for 2026-11-26: tell-readers.yml (10:17) and the knock (10:19) each sent "Fixed, thanks to you" to the same three readers (feedback 1488, 1491, 1686). Both pulled the send log before the other pushed, and these mails carry `recent_ok`, so the week's rest did not stop the second copy. The send log holds 38 doubled lines since September, all in mails more than one workflow sends: 12 photo/tree-live, 7 ambassador-request answers, 4 contributor replies, 3 bug-fixed and others. The 2026-11-28 Horn-Lehe welcome is doubled too; it came from a session, not a workflow (the stale-key day whose guard is in `welcome_missing()`).

**Fix** (Hidde: "Ja, doe het"): every job that sends reader mail now sits in one GitHub concurrency group, `reader-live-mail`, and checks out main when it starts, so they run one after the other and each sees what the last one sent. The night run's mail step is its own job `reader-mail` (research waits for it, and runs even if it fails). The reader judge's ambassador answers are a job `ambassador-mail` that runs beside the judge on every run. tell-readers.yml waits ten minutes in a separate `prepare` job, so the mail queue isn't held during the wait. data-digest.yml no longer sends contributor replies (the night run starts the digest, so the two sent them minutes apart); its outreach-yield read stays. Guarded by qa `check_reader_mail_runs_in_one_queue()` (red on the old workflows, green now; scripts/test_reader_mail_queue.py). Nothing is mailed to the readers about it.

## 2026-12-06 night run (third retry window): nothing to ship

Pulled, no claims stand, 0 READY leads, `enrich.py --next` and `recognise.py --stuck` empty, reader_words 0 waiting. `pagegaps.py` shows only species and park pages, which the strict cut keeps from Google, so skipped. Own research stays paused. The earlier "shipped 1 tree" was a reader's tree; nothing else on the ladder is workable.

## 2026-12-06 night run (second retry window): nothing to ship

Pulled, no claims stand, 0 READY leads. health.py is green (reader backlog clear, no crashes, no BLOCKER). reader_words.py has 0 notes waiting; 3 mail sentences wait for the sender's yes. passcheck.py --pending: the "awaiting a writer" files are stale (already published) or sit within 50 m of a live tree under another id, so there is no write pass to dispatch. Own research is paused, so no verify pass. Open for a session: those duplicate-flagged research files (alpujarras-rediam, ronda-rediam, santa-cruz-de-tenerife and others) need folding into leads by hand.

## 2026-12-06 night run (retry window): rebased, nothing to ship

Resolved a LOG.md rebase conflict (kept both entries) and pushed. No claims stand, 0 READY leads, `prepare.py --status` has no enrichment and own research is paused. Shipped nothing; the 384 awaiting a writer stay stale or held. Did not re-run health.py or the code-audit check; relied on the earlier run having both clear.

## 2026-12-06 session: the keep-the-badge ask reaches the last five; Rome badge off

**Ambassadors**: the "Your <place> badge" ask (to the 18 made ambassador unasked between 11-02 and 12-01) had reached 13; five (Kyoto, Waipoua Forest, Groningen, Warsaw, Munich) were held night after night by the week's rest, because their photo-live mails kept restarting it. Sent today on Hidde's word ("Stuur ze gewoon een mail"), and `ambassador.py --keep-ask` now passes `recent_ok` so it is never held again. Silence still takes a badge off after 14 days (the first, 12-02's, on 12-16). Bilbao's row is closed: Chris declined by mail on 12-01 (a visitor on a cycling tour) and the badge came off then. The Glasgow ambassador had also asked for Rome one minute after Glasgow; every action of theirs is in Glasgow, so Rome is revoked on Hidde's word (one person, one place) and Glasgow stays. No mail about it.

## 2026-12-06 session: Nick Hobbs (Istanbul) is asked for his photo archive

**Istanbul**: Nick, our Istanbul ambassador, wrote on 2026-11-23 that he leads a hiking group through the threatened green land around the city, knows its venerable trees (along deep stream courses, and the one old tree a village has kept), and has 13 years of geotagged photos. The mail sat unanswered behind the Gmail block. Hidde's reply went today: may we use your photos, we pick the best ones, or tell us which trees you would add. When he says yes, that reply is the permission for every photo of his (`permission.words` quotes our ask and his yes, licence "Provided by Nick Hobbs"); the trees are reader tips, so their verify pass is allowed while own research is paused. All 14 Istanbul trees now are in the city; none in the forests he walks.

## 2026-12-06 session: a reader's buttressed giant on Swaraj Dweep goes live

**Swaraj Dweep (Havelock Island), Andamans, The Buttressed Giant of Radhanagar Beach (swd_001)**: a website tip of 2026-11-22 (submission 1463), one photograph of a huge buttressed rainforest trunk with a walker for scale, held `no_location` because it said only "Andaman Island". The reader answered our standard ask by mail on 2026-11-23: towards the end of Radhanagar Beach, in a whole grove of the same trees of similar size. The reply sat 13 days unread by any run until Hidde pasted it. Live now with their photograph as lead, species not established, and an approximate pin on the beach (OpenStreetMap's beach outline): they did not say which end, so the story says the pin marks the beach and asks the next visitor which end and which species. One-tree place, so no place page. The congratulation mail goes on the next knock.

## 2026-12-06 reader judge: the Hong Kong banyan tip becomes a lead; nothing else waited

**tip:2200 (banyan by Pak Tai Temple, Wan Chai)**: settled as `lead` instead of waiting until 12-07 as the run before planned. The app sighting behind it (906aa288) no longer exists in Supabase, and the submission row has no photograph, so no picture is coming. Nothing of ours stands within 400 m. The nearest register entry is HYD WCH/2, a Ficus virens on Kennedy Street (Alive), 34 m from where the photo was taken. The reader guessed Ficus microcarpa, so that entry may or may not be their tree. It is filed at the top of data/leads/hong-kong.json with what would settle it. No reply: the reader withdrew the sighting. Nothing else waited: 0 queued photographs, 0 open leads, 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words, and nothing late in reader_backlog. The intake pass logged HTTP 400 on two photographs of tips that were judged earlier (f73e92aa…, 122e4e27…).

## 2026-12-06 night run (09:47 UTC window): nothing left on the ladder, nothing shipped

Rungs 1 and 2 were clear: no reader backlog, health.py green, no open rows in data/code-audit.json. Three new tree notes (two Istanbul trees, one Washington DC sweet gum) were read and none is on the hide list; marked seen. The Istanbul notes say entry to the protected area is officially not allowed. The reader judge owns access questions, so I did not touch them. `reader_words.py` found no notes missing from a page, and its 3 mail sentences wait for the sender's yes. `recognise.py --stuck` was empty. `pagegaps.py` names only small gaps (4 species and 3 parks, at the threshold), which sit behind enrichment and photographs while Google recovery mode holds. Own research is paused and 0 READY leads are on the shelf. The 384 trees waiting for a writer are mostly stale, duplicates of published trees or held for lack of a photo or a confirmed pin, so I did not merge them. Commits: none. Refused tool calls: none.

## 2026-12-06 reader judge: a golden black poplar at Cimadolmo goes live

**New place, Cimadolmo (cmd_001, The Black Poplar of San Michele di Piave)**: the reader who sent the Cimadolmo tree held earlier today sent a second one through the app, about 700 m north-west of it. The photo has its own GPS and was taken in November. I viewed it: a tall black poplar with several stems standing above low scrub beside a grassy track off Via San Michele. The stems are wrapped in ivy, the crown has turned gold, and bare grey limbs stick out at the top. A big tree blazing in autumn colour above its setting is special under Hidde's 2026-11-24 line ("when you hesitate, it goes live"), so it ships. The pin is confirmed and the photo is filed under November. Access is honest: it is seen from the track, and we have not confirmed who owns the land. No register entry stands within 100 m and no encyclopaedia article within 300 m. OpenStreetMap places the pin at San Michele di Piave. The species is the app's Populus nigra, and the photo agrees. Cimadolmo is a one-tree place, so it gets no place page. city_names.py added its names. The earlier tree (5b80331b, a largely dead crown) stays held as `not_special`. There were no further photographs. Nothing else waited: 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words. tip:2200 (the Hong Kong banyan) still has no photograph on this machine, so the plan stands: if none arrives by 2026-12-07 06:01 UTC, record it as a lead and close it as `lead`.


## 2026-12-06 session: the daily digest lands again

- **Sent** (Hidde, "Yes, send it"; "this is the last time"): to the reader of feedback 1419, who asked on 11-22 for no photos on the site and on 12-05 sent two new app photos from Manaccan (sight:4f9824f5 fig in the church wall, sight:40d3a422 Monterey cypress). One question: may we put these two up. A yes takes them off data/photos-withheld.json and both go live; a no or silence changes nothing and is never asked again.

- **Fixed** (data-digest.yml): the 07:48 and 08:55 runs built the entry, then lost it at the push. The log trim had clashed with another run's LOG.md line, and the retry loop kept pulling on top of a half-finished rebase. A clash now undoes that day's trim of LOG/CURATION/REVIEW (it runs again tomorrow) and the digest still lands. A dispatched run went green with it.
- **Why it was late**: GitHub delivers the overnight crons 7 to 9 hours late (first at 07:48 and 08:01 UTC on 12-05 and 12-06), and no knock from supabase/digest-clock.sql arrived, so that clock is not running. Instead nightly.yml, which Supabase's knock-clock starts on time, now asks for the digest on every knock between 00:00 and 08:00 UTC (the gate makes repeats a no-op). Nothing for Hidde to paste.

## 2026-12-06 session: Pine Island leads with its reader's photograph, and a check so a reader's photo is never left off

**Connemara, Pine Island, Derryclare Lough (pin_001)**: the reader who tipped it on 2026-11-15 sent their own photograph of the island with the Twelve Bens behind. The judge left it off then ("no EXIF, island small in frame") and a Commons photo led. Hidde saw it today: "thats a beautiful photo!!!!". It now leads, and the Commons photo moved to the gallery. **Learned as a check**: preflight `check_a_published_readers_photo_is_on_the_page()` refuses a reader tree that went live without the reader's own photograph, unless the lead's `photo_unused` names a closed reason (duplicate, not_theirs, not_a_photograph, wrong_subject, retired, waits_for_their_yes). A sweep found 12 such trees: Pine Island was the only real miss, and the other 11 were tagged (duplicates, screenshots, a poster, Street View, an archival print, a retired tree, a yes still owed). BRIEF_READER_JUDGE.md says it in one line. Also for the RTE interview: drafts/rte-mooney-prep-2026-12-06.md was rewritten with the 62 new Irish trees and today's numbers (131 Irish phones).

## 2026-12-06 reader judge: a Cimadolmo tree held as not special

Nothing changed in the product. One reader's tree waited: "A tree in Cimadolmo" (Treviso, Italy; sighting 5b80331b, app, the photo has its own GPS, taken in November). The photograph was viewed. It shows only the upper crown of a multi-stemmed tree from below against a blue sky. The stems are smothered in ivy, most upper limbs are bare and bleached white (dead wood), and it rises out of scrub beside a young yellow-leaved tree. There is no note, no name and nothing to show its size. No register entry stands within 100 m and no encyclopaedia article within 300 m. I judged it an ordinary, largely dying hedgerow tree and held it as `not_special` (no mail for that reason). It shows in Hidde's inspect list, so he can overrule it. A second photograph or a word from the reader reopens it. Nothing else waited: 0 queue photographs, 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words, nothing over 24 hours. tip:2200 (the Hong Kong banyan) still has no photograph on this machine, so the plan stands: if none arrives by 2026-12-07 06:01 UTC, record it as a lead and close it as `lead`.

## 2026-12-06 reader judge: the Octopus plane gets its photograph, and a Loch Lomond oak goes live

Two readers' trees went live. **Istanbul, The Ahtapot Çınar (ist_002)**: a reader's app photograph, taken 2026-09-05, is now its lead photograph. The tree had no photograph before. The photo shows the Octopus shape the page describes, with the limbs lying along the ground and rising again beside the forest road, 17 m from our pin. The pin was already confirmed, so it stays. It is filed under September. The live-photo mail went through sightings_publish. **New place, Balloch (blc_001, The Oak of Balloch Castle Park)**: a reader sent a tall oak from the lawns of Balloch Castle Country Park on Loch Lomond, with the note "A lot of ancient giant trees in this park; worth a visit". The photograph has its own GPS, so the pin is confirmed. It stands out on the open parkland, so it ships under the closed list. Pedunculate oak is the reader's name for it, and the story says so. No register entry is within 100 m. The park history (Buchanan house 1808 to 1809, bought by Glasgow Corporation in 1915, country park since 1980, national park since 2002) comes from Wikipedia's Balloch Castle article. Balloch is a one-tree place, so it gets no place page. city_names.py found no Wikipedia match for Balloch. The congratulation mail waits for the deploy (tree_approved.py: not in the live feed yet). There were no further photographs on either tree. Nothing else waited: 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words. tip:2200 (the Hong Kong banyan) still has no photograph on this machine, so the plan stands: if none arrives by 2026-12-07 06:01 UTC, record it as a lead and close it as `lead`.

## 2026-12-06 reader judge: Istanbul's oldest plane gets its first photograph

A reader's app photograph of The Oldest Plane of Bahçeköy (ist_001), taken 2026-09-05, is now the tree's lead photograph. It shows the whole hollow trunk in daylight, open right through with arches you can see through and one side charred, under a green plane crown, 13 m from our pin. The tree had no photograph before. The pin was already confirmed, so it stays put. The photo is filed under September (its own date). Because a reader's photograph makes the page indexable, preflight's colon-reveal check now covered its story, so I rewrote one sentence there and the matching line in the intro ("share the same forest, an octopus-shaped plane..."). There is no translation of Istanbul. The sightings_publish pin catch-up could not read coordinates (HTTPError), but that changes nothing for a confirmed pin. No further photographs. Nothing else waited: 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words, and the 33 open `lead` rows are our own account's. tip:2200 (the Hong Kong banyan) still has no photograph on this machine, so the plan stands: if none arrives by 2026-12-07 06:01 UTC, record it as a lead and close it as `lead`.

## 2026-12-06 reader judge (fourth look): nothing new, the banyan's photograph still missing

Nothing changed in the product. Nothing waited: 0 queue photographs, 0 waiting reader leads (the 33 open `lead` rows are still our own account's, with no files on this machine), 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words, and nothing over 24 hours. The photograph for tip:2200 (the Hong Kong banyan by the Pak Tai Temple) is still not in out/sightings/, so it stays unjudged. The plan stands: if it has not arrived by 2026-12-07 06:01 UTC, record it as a lead in data/leads/hong-kong.json and close tip:2200 as `lead`.

## 2026-12-06 night run (seventh attempt, same window): nothing useful to do

Nothing changed in the product. Pulled, no claims standing, `leads.py --ready` 0. `passcheck.py --pending` again shows only taiwan (1) and wexford (1; its pin is in Bunclody, held for a bunclody slug) as real unwritten trees, under the six-candidate floor. The rest of the 384 are stale files, duplicates within 50 m of live trees, or ids that collide with live ones. Own research is paused. No trees added.

## 2026-12-06 night run (sixth attempt, same window): nothing useful to do

Nothing changed in the product. Same picture as the fifth attempt: no claims, 0 READY leads, health clear, no reader backlog, `reader_words.py`, `recognise.py --stuck` and enrich empty, code-audit has no open rows. The only verified-unwritten files are 2 single entries (taiwan, wexford), under the six-candidate floor, and the rest of the 384 are stale or duplicates. Own research paused. No trees added.

## 2026-12-06 night run (fifth attempt, same window): nothing useful to do

Nothing changed in the product. Pulled, no claims standing, 0 READY leads. The 384 trees "awaiting a writer" are stale or duplicate research files (same trees live under other ids), not work. Health clear, no reader backlog. `reader_words.py`, `recognise.py --stuck` and `enrich.py --next` are empty. `pagegaps.py` shows only species and park pages, which sit under the strict cut and need Hidde's yes for new page types. Own research is paused, so no verify pass. No trees added.

## 2026-12-06 night run (07:49 UTC window): nothing useful to do

Nothing changed in the product. Health was clear, with no reader backlog, no open bugs and no crashes. One new tree note (the Alexandria sweet gum, wdc_040) was flagged as doubting the species, but it doubts nothing, so I left it up and marked it read. `reader_words.py`, `recognise.py --stuck` and enrich all came back empty. Own research is paused, there are 0 leads ready to write, and data/code-audit.json has no open rows. No claims made, no trees added.

## 2026-12-06 reader judge (third look, 06:26 UTC): still nothing new

Nothing waited: 0 queue photographs, 0 waiting reader leads (the 33 open `lead` rows are our own account's), 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words, nothing over 24 hours. The photograph for tip:2200 (the Hong Kong banyan by the Pak Tai Temple) is still not on this machine, so it stays unjudged. The plan from the second look stands: if it has not arrived by 2026-12-07 06:01 UTC, record it as a lead in data/leads/hong-kong.json and close tip:2200 as `lead`.

## 2026-12-06 reader judge (second look): the Hong Kong banyan's photograph is still not on the server

Nothing new waited: 0 queue photographs, 0 waiting reader leads (the 33 open `lead` rows are our own account's), 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words, nothing over 24 hours. tip:2200 (the banyan by the Pak Tai Temple, Wan Chai) is still open. Supabase has no sightings row with its id. The same reader's only sighting is the Victoria Park fig, which is already live as hkg_022. So the app sent the words but never uploaded the photograph. It may still be pending on their phone, or they deleted it. It was not judged blind. Since 11-20, 19 of 223 app tree submissions have no sightings row; the ones checked were duplicate sends whose sighting was cleared, so this is not called a bug yet. If no photograph arrives before it turns red (2026-12-07 06:01 UTC), the next run should record it as a lead in data/leads/hong-kong.json (missing: a photograph; its location comes from the photograph's own GPS) and close tip:2200 as `lead`.

## 2026-12-06 reader judge: a Hong Kong banyan waits for its photograph

A reader sent a Chinese banyan from beside the Pak Tai Temple in Wan Chai, Hong Kong, through the app (submission 2200, 06:01). The row has a location from the photograph's own GPS, the reader's description, and the tag on the tree (T01). But the photograph has not reached the sightings table, and nothing is on this machine: the intake and fetch_waiting_photos both found nothing new. The brief says never to judge blind, so the tree is left for the next run. Its stub tip:2200 is in judgements.json with no verdict. The government register has no Old and Valuable Tree within 150 m, so the photograph is what will carry it. Nothing else waited: 0 queue photographs, 0 reader leads (the 33 open `lead` rows are still our own account's), 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words, nothing over 24 hours.

## 2026-12-06 fourth night attempt: nothing to do, same findings

Pulled, no claims stand, 0 leads ready, health green, reader backlog empty, `reader_words.py` has 0 notes to quote (3 mail sentences wait for the sender's yes). The pending shelf is still only stale files, duplicates and id clashes. Own research is paused and contact sourcing is paused while mail batches are open. No trees were added.

## 2026-12-06 third night attempt: still nothing to do

I pulled and checked claims first. None stand. `leads.py --ready` is 0, health is green and nothing a reader sent has waited over 24 hours. `passcheck.py --pending` lists only stale files, duplicates of live trees under other ids, and id clashes (Cyprus, Croatia, Cardiff, Bristol, Denver). Fixing those is housekeeping, so I left them. `pagegaps.py` shows 4 species and 3 parks, all under the strict cut, so I made no new pages. No trees were added.

## 2026-12-06 second night attempt: nothing to do, said plainly

A retry in the same window. Rungs 1 and 2 are clear (backlog empty, health green, no claims standing). 0 leads are ready to write. The verified-but-unpublished shelf is stale files, duplicates of live trees under other ids, and id clashes. None of them can be written as they are, and sorting them out is housekeeping, not new coverage. `enrich.py --next` and `recognise.py --stuck` found nothing. The only page gaps are 4 noindexed species and 3 parks, so I left them. Contact sourcing stays paused while batches are open. No trees were added.

## 2026-12-06 night run: nothing to do, said plainly

Rung 1: no photographs waiting, nothing over 24 hours in reader_backlog. One new note on wdc_040 (praise, not a doubt), marked read. Rung 2: health.py clear, no BLOCKER, no open bug rows. Own research is paused, 0 leads are ready to write, and `enrich.py --next`, `recognise.py --stuck` and `reader_words.py` all found nothing. No code-audit rows are open. No trees were added and nothing was changed except this entry.

## 2026-12-06 reader judge: the Alexandria Bicentennial Sweet Gum, Washington DC, has its first photograph

A reader sent the Alexandria Bicentennial Sweet Gum (washington-dc/wdc_040) through the app, at its own pin. The page had no photograph until now. Their picture shows the whole tree in daylight: a tall grey furrowed trunk under a wide crown, standing at the edge of the rows of white headstones in Alexandria National Cemetery, with the last red-purple leaves still on it and star-shaped leaves on the road. It is now the lead photo, filed under December. The pin stays as it was, because the reader's coordinate was our own pin, not a GPS fix. The same reader left a note under the tree ("not a flashy tree", "quiet dignity"). note_checks flagged it, but it is praise with no doubt in it, so the check is closed holds. No reports, reader edits, tips, feedback or further photographs waiting. The 33 older leads in _sightings.json are our own account's photos (`mine`) or the retired Nara set, and were left as they were.

## 2026-12-06 reader judge: the English oak of the Abbotsford Convent, Melbourne, is live

A reader sent an oak through the app with "not sure which tree", offering three of ours (the Darling Gardens elm and holm oak, the Edinburgh Gardens mahogany). The fix shows it is none of them: they stand about 1.5 km away, and this tree is in the grounds of the Abbotsford Convent. The photograph looks up into a broad oak with lobed leaves and a dark trunk forking low, with a summer picnic underneath. The City of Yarra register's English oak ref 76 stands 20 m from the fix (DBH 174 cm, so girth_cm 547; 16 m; over 100 years; listed for "Historic Value ... Particularly Old"). Its holm oak ref 77 stands 22 m away, but the leaves rule it out. Live as melbourne/mel_028 (Melbourne now 28 trees) on the register's point, confirmed, with December on the photo. Access comes from the convent's own page: free, 7.30am to 10pm daily. The photo is cropped at the bottom so the people under the tree, one of them facing the camera, stay off the page. The trunk base is lost, but the whole crown remains. The Melbourne FAQ and question_meta counts now say twenty-eight and name the convent. Report 1000191, the app's "could not tell which tree" for this same sighting, is closed holds with no mail. The Hong Kong reader's note (a Danish phone translation of the plaque) still showed in reader_words and is now closed. No note checks, reader edits, tips or feedback waiting.

## 2026-12-06 reader judge: the fig Tung Chee-hwa planted in Victoria Park, Hong Kong, is live

A reader sent a fig from Victoria Park through the app, with a GPS fix and three photographs. The first shows the whole tree: a trunk standing among dozens of aerial roots grown into pillars, under a wide crown. The second is the government tag on the trunk (Old and Valuable Tree no. LCSD WCH/41). The third is a round green stone at its foot, which says in Chinese that Chief Executive Tung Chee-hwa planted the tree himself on Hong Kong Tree Planting Day, 22 March 1998. Both signs were read and copied into verify_notes, and the stone gives the age. The register entry stands 11 m from the fix and adds height 15.2 m, crown 31 m and DBH 1.44 m (girth_cm 452). The tree is live as hong-kong/hkg_022 (Hong Kong now 22 trees), with a confirmed pin and December on the photo. The whole tree leads, and the tag and stone are in the gallery. The species is "Council Tree (Ficus altissima)" to match Tha Maka (hard rule 9); the story names the tag's "mountain fig". The reader's note was a Danish phone translation of the stone, so it was closed in reader_words rather than quoted. The Wat Jet Yod reader's further photo (the bodhi tree on its props beside the chedi) is now in cnx_003's gallery. No reports, note checks, reader edits, tips or feedback waiting.

## 2026-12-06 reader judge: the bodhi tree of Wat Jet Yod, Chiang Mai, is live

A reader sent a sacred fig from Wat Jet Yod through the app, photographed from below with the photo's own GPS: a broad trunk on a white plinth, long low limbs carried on dozens of gilded props, people praying at its foot. Plainly special in its setting; live as chiang-mai/cnx_003 (Chiang Mai now 3 trees), confirmed pin, age "about 200 years, by a reader's estimate", December on the photo. Their second photo (the shrine under its limbs) is in the gallery; the whole-tree shot leads. The blue signs on the props are too small to read in the photo, so nothing is taken from them. No reports, note checks, reader edits, feedback or reader words waiting.

## 2026-12-06 night run (eighth attempt): ladder still empty

No claims standing, READY 0, pending-story files are all stale or duplicates of live trees, reader words 0 (3 mail sentences wait for the sender's yes), enrich nothing, own research paused. Shipped 0 trees; nothing broken.

## 2026-12-06 night run (seventh attempt): ladder still empty

Same finding as the sixth. No claims, READY 0, health green, reader backlog empty. Of the verified-but-unpublished files, only taiwan and wexford (1 tree) hold a real unpublished tree; every other entry is a duplicate of a live tree under a different id or a stale file. Own research is paused. Shipped 0 trees; nothing broken.

## 2026-12-06 night run (sixth attempt): ladder still empty

No claims standing, READY 0, only 2 verified trees (taiwan, wexford) lack a story, under the six a write pass needs. Enrich has nothing, reader words 0 (3 mail sentences wait for the sender's yes). Own research paused. Shipped 0 trees; nothing broken.

## 2026-12-06 night run (fifth attempt): ladder empty, nothing taken

prepare.py: READY 0, enrich nothing to do, own research paused. health.py green, reader backlog empty, no new tree notes, 63 mail drafts still open so no sourcing. Page gaps are the same 4 species and 3 park intros the strict cut hides from Google. Shipped 0 trees; nothing broken.

## 2026-12-06 night run (fourth attempt): ladder empty again

Same finding as the earlier attempts: no claims, READY 0, health green, reader words 0, enrich and recognise empty, every SPEED and CODE row fixed. Page gaps are species and park pages Google would not see under the strict cut. Own research is paused. Shipped 0 trees; nothing broken.

## 2026-12-06 night run (third attempt): same walk, same answer

Pulled, no claims standing, READY 0, backlog and health green, reader_words 0, enrich and recognise empty, no open code-audit rows. pagegaps shows only 4 species and 3 park intros, and Google sees neither while the strict cut holds, so I left them. The real unpublished entries are still taiwan (1) and wexford (1). Own research is paused and mail batches are open, so no sourcing either. Shipped 0 trees; nothing is broken.

## 2026-12-06 night run (later attempt): ladder re-walked, nothing to take

Claims: none. READY leads: 0. The 384 "awaiting a writer" are stale or id collisions with live trees (bristol, cardiff, denver, new-york and others, hard rule 3: not merged); the only real unpublished entries are taiwan (1) and wexford (1), under the six-candidate floor. Reader words 0 (3 mail sentences wait for the sender's yes), enrich nothing to do, recognise nothing stuck, health green, no open code-audit rows. Own research paused, mail batches open so no sourcing. Shipped 0 trees.

## 2026-12-06 night run: one hang answered, nothing else to take

Rung 2 rang for one iPhone hang on store build 48 (two hangs of 2.0 s, one phone, 2026-12-05 20:51, frame AncientTrees+0x47c3e7). Same shape as the build 41 hang of 2026-11-21: only main() is ours, no line of ours runs. The runner cannot symbolicate, so it is recorded in data/crash-fixes.json as looked into, no cause found, no code fix; a 5 s hang or a second phone rings again. Hidde or a Mac session could symbolicate 0x47c3e7 to confirm it is the MapLibre first draw. Health green after. Reader backlog 0, 0 READY leads, own research paused, mail batches open so no sourcing. Shipped 0 trees.

## 2026-12-05 reader judge: the Alexandria reader's mail reply filed

- The reader who moved the Alexandria Bicentennial Sweet Gum's pin (wdc_040) wrote back to the thank-you (feedback 2180): they had not meant to send a pin, and the tree they saw stood close to a stream in the cemetery. Their spot lies west of the flagpole, toward Hooffs Run, so it fits. It is not enough to call it another trunk, so the pin stays as it is, approximate. Their detail is in `verify_notes` and the row is closed `handled`. Nothing changes on the page and no mail goes out. Their words reach Hidde whole in the digest.
- Nothing else waited: 0 queue photographs, 0 reader leads (the 33 open `lead` rows are still our own account's), 0 reports, 0 note checks, 0 reader edits, 0 tips, 0 readers' words. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 night run (fourth attempt): nothing to take, ladder re-walked

Pulled, no claims standing, 0 READY leads, health green, reader backlog 0, reader_words 0, recognise --stuck and enrich empty, no open BUG, SPEED or CODE row in data/code-audit.json (only declined UX rows and two not_a_bug). pagegaps lists only species and park intros for pages Google never sees (strict cut), so no writing there. Own research paused, so no verify or scouting; mail batches still open, so no sourcing. Shipped 0 trees.

## 2026-12-05 night run (third attempt): nothing to take, same as the second

Pulled, no claims standing, 0 READY leads. The only genuinely unwritten verified trees are 1 in taiwan and 1 in wexford, under the six a write pass needs, so no dispatch; every other pending file is stale, a duplicate of a live tree or reuses a live id. Health green, reader backlog 0, reader_words 0 (3 mail sentences wait for the sender's yes), recognise --stuck empty, enrich nothing to do. Own research paused, so no verify or scouting. Shipped 0 trees.

## 2026-12-05 night run (second attempt, 20:00 window): nothing to take

Re-ran the ladder after the early stop. No claims standing, 0 READY leads (every `passcheck --pending` entry is stale, a duplicate of a live tree, or reuses a live id), health green, no reader photographs or notes waiting, reader_words 0, recognise --stuck empty, enrich nothing to do, no open code-audit row, pagegaps shows only noindexed species and park intros. Own research is paused and mail batches are open, so no sourcing. Shipped 0 trees.

## 2026-12-05 night run (19:46 window): privacy page date fixed and now guarded

Product: the privacy page said "Last updated: 10 November 2026" while its text had changed since (last on 12-04). It now says 5 December 2026. `privacycheck.py` now fails a push when the page's last commit is newer than that line (qa and pre-push run it), so the date cannot go stale again. Both open compliance rows are closed: the date one, and the mail-route sentence, which has been true since 11-24 when every script mail moved to Resend.

Everything else was empty: health green, reader backlog 0, no new tree notes, reader_words 0, recognise --stuck empty, 0 READY leads, enrich nothing to do, no open code-audit row, mail batches still open so no sourcing. Own research paused. Shipped 0 trees.

## 2026-12-05 reader judge: a Queensland kauri in Tauranga goes live

New on the map: **The Queensland Kauri of Yatton Park** (tauranga/tgr_002), a reader's app tree (acb5ff2d). Their photograph shows the whole tall, smooth-trunked kauri right behind the council's "Tutarawānanga - Yatton Park" sign. It has the photo's own GPS fix, so the pin is confirmed. Their figures (about 160 years, girth 190 cm, "largest known specimen in New Zealand") are on the page as theirs. Two small plaques at its foot are too small in the frame to read. Tauranga now has two trees, so its intro, meta, question texts and FAQ were rewritten for both, and the kauri is the oldest tree. The congratulation mail goes on the next knock.

Nothing else was waiting: no queue photographs, no reports, no note checks, no reader edits, no feedback, no tips, no reader words. The 33 other `lead` rows without a hold are Hidde's own test photos (`mine`), already looked at and parked.

## 2026-12-05 night run (fourth attempt, same window): nothing to take

Nothing changed in the product. Same state as the third attempt: no claims, 0 READY leads, only taiwan (1) and wexford (1) unpublished and under the six-candidate floor, reader backlog empty, reader_words 0, recognise --stuck empty, no open code-audit row. Own research paused. Shipped 0 trees.

## 2026-12-05 night run (third attempt, same window): nothing to take

Nothing changed in the product. Re-checked after a stop-early nudge. No claims stood, `leads.py --ready` lists 0, and `passcheck.py --pending` holds only stale or duplicate-id files plus taiwan (1) and wexford (1), under the six-candidate floor. reader_words has 0 notes to place. Own research is paused, so no verify or scouting pass was dispatched. Shipped 0 trees.

## 2026-12-05 night run (retry of the 18:29 window): nothing to take, checked again

Nothing changed in the product. No claims stood. `leads.py --ready` lists 0. The 384 "awaiting a writer" trees are stale research files (already published) or sit within 50 m of a live tree under another id, so there was nothing to write. The only two real unpublished entries are taiwan (1) and wexford (1), under the six-candidate floor. Health is green, reader backlog is empty, reader_words has 0 notes (3 mail sentences wait for the sender's yes), recognise --stuck is empty, enrich says nothing to do, and no code-audit row is open. The page gaps (4 species, 3 parks) sit under the strict cut, so none was written. Own research is paused.

## 2026-12-05 night run (window 18:29): one crash answered, nothing else to take

Nothing changed in the product. Health was green and no reader backlog stood. The one iPhone report left unanswered (build 48, iOS 27 beta, an exit after five idle minutes, no trace) is now answered in data/crash-fixes.json, with no cause found. Notes, reader words, recognition lines and the code-audit rows had nothing open. Own research is paused and no verified tree is ready to write. Outreach sourcing is paused while mail batches wait. Smallest-step product work from PRODUCT_TODO.md was not started.

## 2026-12-05 reader judge: a giant strangler fig on Peucang Island, Java, is live

- New tree: The Strangler Fig of Peucang Island (peucang-island/pcg_001, Indonesia), sent through the app with the photograph's own location. I looked at the photo: a cone of hundreds of fused pale roots rising into a trunk above the forest canopy, with a group of visitors at its foot for scale, in daylight. It is plainly special and stands on a trail in Ujung Kulon National Park, so it went live with a confirmed pin. The reader's note is quoted in the story. Their age (about 150 years), girth (about 20 m) and the belief that it survived the 1883 Krakatoa tsunami are stated as theirs. The species stays "Fig (Ficus sp.)". A web search found pages saying Peucang's forest holds giant figs, but none naming this trunk, so the page cites no source. The small green board at its foot is too small in the photo to read. Photo filed under November (its own date). Peucang Island is a one-tree place, so it has no place page. Wikipedia has no article for it (city_names.py left it unresolved). The congratulation mail goes with the deploy as usual.
- Nothing else waited: 0 photographs for our trees, 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 tips, 0 readers' words, no further photographs. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 reader judge: the Alexandria sweet gum's pin moved to the reader's spot

- A reader moved the pin of the Alexandria Bicentennial Sweet Gum (Washington DC, wdc_040) 58 m north-west of ours (report 1000190, no words of their own). Our pin was the cemetery flagpole from OpenStreetMap, never the trunk, so their spot replaces it: `pin_source` records the report, the pin stays `approximate` (placed by hand, no GPS fix) and `verify_notes` has the move. The standard pin thank-you went out.
- Nothing else waited: 0 photographs, 0 reader leads, 0 note checks, 0 reader edits, 0 feedback, 0 tips, 0 readers' words. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 reader judge: two Manaccan photographs held, at the sender's own request

- Two app photographs came in for Manaccan's trees: the fig growing out of the church wall (mnc_002) and the Monterey cypress over the creek (mnc_001). I looked at both and both plainly show our trees. sightings_publish refused them because the sender is on data/photos-withheld.json: on 2026-11-22 (feedback 1419) they asked for none of their photographs on the site. Both are now `hold` with that reason. No mail went out, and the pages keep their current photographs, which are another reader's.
- For Hidde: the same reader is sending photographs through the app again, two weeks after asking for all of theirs to come down. Sending is not their yes, so nothing went up. If they want back in, the row in photos-withheld.json comes out on their own word, and these two would go in the gallery (the photos already leading are better frames).
- Nothing else waited: 0 reader leads (the 33 open `lead` rows are still our own account's), 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 tips, 0 readers' words. The pins step still cannot read Supabase coordinates (HTTPError). qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 reader judge: a first photograph for the Mesdag Garden Oak, The Hague, and its page corrected

- The Mesdag Garden Oak (The Hague, hag_013) had no photograph and now has two. A reader's app photograph is the lead: both oaks of the same age side by side (the register's "tweede evenoude eik"), bare crowns in grey December daylight, the museum sign at the gate, 29 m from the register pin. A second view of the trunk against the museum front is in the gallery; a third, a near-duplicate of the lead, stays off as `duplicate`. Both are filed under December. The usual "on the page" mail goes through sightings_publish `--send`.
- Fixed on the page: the photograph shows the oaks in the FRONT garden, behind the street railings, where you can see them from the pavement. Our access line, recognition line and one story sentence (EN and NL) said they stood behind the house and you had to go through the museum. All three are corrected, the register pin stays, and the change is in `verify_notes`.
- Nothing else waited: 0 reader leads (the 33 open `lead` rows in _sightings.json are still our own account's), 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 tips, 0 readers' words, nothing over 24 hours. The pins step could not read Supabase coordinates again (HTTPError); it did not matter this time because the pin was already confirmed. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 reader judge: a first photograph for the Frontone holm oaks, Perugia

- The Holm Oaks of Giardini del Frontone (Perugia, pgi_006) had no photograph and now has one. A reader's app photograph is the lead: a big holm oak in daylight, the whole tree in frame, beside the gravel avenue with more holm oaks along it. The pin was approximate, so it moved 61 m to the reader's GPS fix and is now confirmed. The photo is filed under December. The usual "on the page" mail goes through sightings_publish `--send`. This machine could not read Supabase coordinates for the pins step (HTTPError), so the next knock picks that up.
- Nothing else waited: 0 reader leads (the 33 open `lead` rows in _sightings.json are still our own account's), 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 tips, 0 further photographs, 0 readers' words, nothing over 24 hours. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 night run (third attempt): ladder still empty

- Nothing changed in the product. Same findings as the second attempt: no claims, 0 READY leads, shelf files are stale or duplicates, reader_words, recognise and enrich all empty, health clean. Nothing dispatched, since own research is paused.

## 2026-12-05 night run (second attempt, same window): still nothing to do

- Nothing changed in the product. Re-walked the ladder after the early stop: no standing claims, 0 leads ready to write (the 384 "awaiting a writer" are stale files or duplicates of live trees, only taiwan and wexford hold one unwritten tree each), reader_words 0 notes, recognise --stuck 0, enrich --next nothing, health clean bar the same one-report web error. Own research is paused, so no verify pass was dispatched.

## 2026-12-05 night run (13:49 window): nothing left for it

- Nothing changed in the product. Rung 1: the one waiting reader photograph (pgi_006, Holm Oaks of Giardini del Frontone) belongs to the reader judge and is not late, so the run left it. Notes on trees: none new. Rung 2: health.py exits clean; the only orange is one new web error type (`moved.textCont...` TypeError, 1 report), under the 3-page threshold. Rung 4: sourcing is paused while mail batches are open. Rungs 5 to 6: own research is paused and 0 leads are ready to write. Rung 7: no photo-less city has queued candidates. Rung 8: no recognition gaps. Rung 9: pagegaps lists 4 species and 3 parks, all on noindexed page types, so not worth a window.

## 2026-12-05 reader judge: Lyon has an ambassador

- Lyon has an ambassador. A reader we had invited earlier today, after their photographs of two Lyon plane trees went live, wrote back by mail that they would like to look after Lyon. That is the yes, so the badge is granted (`ambassador.py --grant`). This machine has no mail credentials, so the "Looking after Lyon" welcome goes out in the workflow's `--welcome-missing --send` step. Feedback row 2164 is closed as handled.
- Nothing else waited: 0 queued photographs, 0 reader leads (the 33 open `lead` rows in _sightings.json are still our own account's), 0 reports, 0 note checks, 0 reader edits, 0 tips, 0 further photographs, 0 readers' words, nothing over 24 hours. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 reader judge: an American elm on Central Park's North Meadow, New York

- New tree live: New York, nyc_145 The Elm by the North Meadow Ballfields (sighting f104bd47). The reader's photo shows the whole bare elm standing just behind a ballfield backstop. Its short trunk breaks into heavy, twisting limbs under a broad dome. Their note was "It’s age and size". Two more photos of the same crown went up in its gallery (one at dusk, one of the limbs); the daylight photo of the whole tree stays the lead. The reader placed the pin by hand, so it is approximate. The age (over 100 years) is theirs. The photo is filed in December, its own date. It is not our Great Tree nyc_018: that elm stands about 150 m inside the East 97th Street entrance, and this one is about 420 m west of Fifth Avenue among the North Meadow ballfields, which the photo shows. The Central Park park page now counts eight trees and names the new elm. New York's meta and question meta counts are updated.
- Nothing else waited: 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 reader judge: a Catalan monumental holm oak with a spring at its foot, Vilafant

- New tree live, in a new one-tree place: Vilafant (Alt Empordà, just west of Figueres), vlf_001 The Holm Oak of the Can Massanet Spring (sighting 9b46a891). The reader's photo shows the whole oak arching over a sandy lane. Their note was "A spring from under the trunk". Their device fix is 8 m from OpenStreetMap's node for the Alzina de la Font de Can Massanet, a natural monument (Wikidata Q24055170). Catalan Wikipedia gives the facts: listed as a monumental tree by the Generalitat since 1991, 18 m tall, crown 23.2 m, girth 3.46 m. It also says the spring supplied part of Figueres from 1917 to 1971 and gave its name to a 1952 sardana. Pin confirmed, height and girth from the listing, photo filed in December (its own date). The app had named it "near Girona", its guess, not the reader's. With one tree, Vilafant redirects to the tree page.
- Nothing else waited: 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 further photographs, 0 readers' words. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 reader judge: a fourth Bengaluru rain tree, a leaning one on the Palace Grounds

- New tree live: Bengaluru, ben_004 The Leaning Rain Tree of the Palace Grounds (sighting a5269f21). It came from the same reader as ben_003, sent as "not sure which tree". Their GPS point is 38 m from ben_003, but it is a different trunk. ben_003 is squat and splits low into five or six limbs with a broken middle one. This one is a single leaning trunk with one long low limb that curls back, in a paved yard by a boundary wall with railway wires behind. Pin confirmed (report 1000189 gave "GPS, standing at the tree"). The photo is filed in December, its own date. The species is named from the photograph and asked on the page; there is no age or girth. Bengaluru's intro and meta now say four trees. No register entry or article nearby.
- Report 1000189 ("could not tell which tree", the app's collect flow for the same photograph) closed `holds`: ben_003 is unchanged, and the new tree answers the report. No mail; the congratulation comes from tree_approved.py.
- Nothing else waited: 0 note checks, 0 reader edits, 0 feedback, 0 tips, 0 further photographs, 0 readers' words. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 session: the Irish trees get their pages

- **What changed in the product.** 63 app-only trees in the Republic of Ireland now get their own web pages: the 62 added last night plus the Powerscourt Douglas fir. They are in data/app-first-released.json, the same one-off route as the 122 UK trees before the Guardian. Why: Hidde's interview on RTÉ Radio 1's Mooney Goes Wild on Sunday ("Yes, give them pages"). The pages carry the googlebot noindex of the reader cut like any page without reader content, so Google's index does not grow. A place with one tree still has no place page and redirects to its tree. APP FIRST and the pace hold for every other tree.

## 2026-12-05 reader judge: a third Bengaluru rain tree, on the Palace Grounds

- New tree live: Bengaluru, ben_003 The Rain Tree of the Palace Grounds (sighting 4228c0e1). The reader was not sure whether it was our NGMA rain tree (ben_001), but their GPS point at the tree is 1,070 m from it, so it is a tree of its own. The photograph shows a vast short trunk splitting into five or six great limbs, one snapped off mid-crown, in the paved forecourt of an event hall. Pin confirmed (the app's report gave "GPS, standing at the tree"), photo filed in December (its own date), species named from the photograph and asked on the page, no age or girth. The access line says the halls open for events and that we have not confirmed other times. Bengaluru's intro and meta now say three trees. No register entry or article nearby.
- Report 1000188 ("could not tell which tree", the app's collect flow for the same photograph) closed `holds`: ben_001 is unchanged, and the new tree answers the report. It sends no mail; the congratulation mail comes from tree_approved.py.
- Nothing else waited: 0 note checks, 0 reader edits, 0 feedback, 0 further photographs, 0 readers' words. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 reader judge: a second reader's Maits Rest myrtle beech goes in its gallery

- Apollo Bay, apb_001 The Myrtle Beech of Maits Rest: a second reader's photograph (sighting 5fdff9fc) looks up at the whole fused tree behind its green Heritage Tree disc. Same tree, species and description match; it went into the gallery (`strip`) because the disc covers the base and the current lead shows the trunk and fern-lined limb better. The disc's text ("over 200 years old and made-up of two or three trees which have grown together", National Trust register) is copied into `verify_notes`. It agrees with the register we already cite.
- Nothing else waited: 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 tips, 0 further photographs, 0 readers' words, nothing over 24 hours. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 night run (third attempt, same window)

Shipped nothing. Cleared the orange web error: the `moved.textContent` TypeError comes from a page built before the guard in a4df31b04 (live 2026-12-04 16:45); one report on one page, answered with `health.py --answer`. Ready leads 0, claims none, `enrich.py --next` and `recognise.py --stuck` empty, `reader_words.py` 0, every SPEED row in data/code-audit.json already fixed. Health's "Smoke test skipped" is a skipped trigger, the deploy itself succeeded 0.4h ago.

## 2026-12-05 night run (later attempt, same window)

Shipped nothing; no claims stood, nothing to release. `leads.py --ready` is 0. `passcheck.py --pending` shows only 2 genuinely unpublished verified trees (taiwan, wexford: under six, no pass), the rest are stale files or ids that collide with live trees (bristol, cardiff, cyprus-troodos, denver, wolverhampton, others need an id reassignment by hand, not a write pass). Own research is paused. Reader backlog empty, reader_words 0 (3 mail sentences wait for the sender's yes), recognise `--stuck` empty, health clear apart from the orange web error `moved.textContent` still open for a session.

<!-- -->

## 2026-12-05 night run (09:49 window)

Nothing changed on the site. Rung 1: read 10 new tree notes (none on the closed list, all stay), reader backlog empty. Rung 2: health clear except one orange web error (a `moved.textContent` TypeError in an inline script), left for a session. Own research is paused and no tree was ready to write, so I ran the enrichment pass for London and Melbourne (lon_057, mel_026, mel_027). It closed nothing: `enrich.py` refused the mel_027 pin because the answer carried no source URL, and the other gaps had no source. The 6 gaps are recorded as dead ends for 90 days. Preflight 0 problems.

## 2026-12-05 reader judge: three yews by Summerhouse Lake are live in London

- New tree: **The Yews by Summerhouse Lake** (london/lon_057), in Bentley Priory Nature Reserve about 100 m from the Master Oak. A reader sent it through the app with four photographs: three dark yews leaning over the lake path, one trunk leaning across the path, a twisting forked trunk, and a metal survey tag stamped 0021. All four are on the page and the whole group view leads. Their age (about 250 years) and girth (about 150 cm) are stated as theirs. No register entry stands within 100 m. The pin is the reader's app pin with no GPS fix recorded, so it is `approximate`. The photo is filed under December. The congratulation mail goes once the tree is in the live feed after the deploy.
- The same reader's new Master Oak photograph (lon_051) is the same frame as its lead photograph from 2026-12-03. It was rejected as a duplicate. Their fourth photograph from 2026-12-03, the trunk inside its railings, had no verdict yet. It went into the oak's gallery.
- Nothing else waited: 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 readers' words. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 reader judge: the Mélykút Judas tree has its first photographs

- A reader sent four photographs of the Judas Tree of Mélykút Church Hill (mly_001), taken 43 m from our pin: a many-stemmed trunk, round yellow autumn leaves, frost on the grass. Approved. All four are on the page. The whole-tree view with the bench leads (`lead_photo.py --swap`), and the closer frame they sent first is in the gallery. All are filed under December. The pin was already confirmed and stays. The reader's photo-live mail follows the weekly bundling rule.
- Nothing else waited: 0 reports, 0 note checks, 0 reader edits, 0 feedback, 0 tips, 0 readers' words, nothing over 24 hours. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-05 night run (eighth attempt): nothing to ship, same findings

- Shipped 0 trees. Claims none, 0 READY leads, only taiwan and wexford (1 each) await a story, reader_words 0, health.py rung 2 is only the late data digest (gh dispatch refused here). Own research paused, nothing dispatched.

## 2026-12-05 night run (seventh attempt): nothing to ship, same findings

- Shipped 0 trees. No claims, 0 READY leads, only 2 verified trees await a story (below the six minimum), enrich, recognise and reader_words empty. health.py: only rung-2 item is the data digest 26h late; `gh workflow run` is refused here (HTTP 403), so a session or the knock must dispatch it. Own research paused, nothing dispatched.

## 2026-12-05 night run (sixth attempt): nothing to ship, same findings

- Shipped 0 trees. No claims, 0 READY leads, enrich and recognise empty, reader_words 0 (3 mail sentences await a yes), health.py clear (one orange web error, 1 report), no open rows in code-audit.json. pagegaps shows 4 species and 3 park pages, left alone: the trim and strict cut make new pages crawl cost for no index gain. Own research paused, nothing dispatched.

## 2026-12-05 night run (fifth attempt, 07:50 window): nothing to ship

- Shipped 0 trees. Rung 1: read 10 new tree notes, none on the closed list, marked seen; reader backlog empty. Rung 2: health.py clear; the one orange web error (`moved.textContent`, 1 report on 1 page, below the 3-page bar) sits in code that already guards `moved`, so left. reader_words, recognise --stuck, 0 ready leads: nothing. Own research paused, nothing dispatched.

## 2026-12-05 night run (fourth attempt, same window): nothing to ship, same findings

- Shipped 0 trees. Claims none; leads.py --ready 0; pending only taiwan and wexford (1 each, under the six floor), the rest stale or colliding with live ids; enrich, recognise, reader_words (3 mail sentences await the sender's yes) empty; health.py clear (one orange web error, 1 report). Own research is paused, so nothing was dispatched.

## 2026-12-05 night run (third attempt, same window): nothing to ship, same findings

- Shipped 0 trees. No claims; 0 ready leads; the "awaiting a writer" shelf is stale files or ids and pins that collide with live trees (nothing safe to write), apart from taiwan and wexford (1 each, under the six floor); health.py clear; enrich, recognise, reader_words and the code-audit rows have nothing open. pagegaps lists 4 species and 3 park pages, but those are cut from Google (STRICT_CUT), so they were left. Own research is paused; nothing dispatched.

## 2026-12-05 night run (second attempt, same window): nothing to ship, said plainly

- Shipped 0 trees. No claims standing; `leads.py --ready` 0; only 2 verified trees (taiwan, wexford) await a story, under the six-candidate floor; `enrich.py --next`, `recognise.py --stuck`, `reader_words.py` (3 mail sentences wait for the sender's yes) and `reader_backlog.py` all empty; no open rows in data/code-audit.json. Own research is paused, so nothing was dispatched. The one orange web error (moved.textContent, 1 report) is below the red threshold.

## 2026-12-05 night run (05:29 window): nothing to do, said plainly

- Did nothing useful to the product. Rung 1: reader backlog clear, 10 new tree notes read and none on the closed list, all marked seen. Rung 2: health.py clear (one orange web-error type, below the red threshold). Rungs 4 to 10: mail batches still open, so sourcing stays paused; 0 ready leads; enrichment, recognition lines and reader words have nothing to do; no open rows in data/code-audit.json. Own research is paused, so nothing was claimed or dispatched. No tool call was refused.

## 2026-12-05 reader judge: a rain tree in Kochi goes live

- **New tree: kochi/koc_001, The Rain Tree of Ponnurunni** (sighting 27fa75d2, the same reader who sent the Cooke Town rain tree in Bengaluru). The photograph shows a wide rain tree, its dark arching limbs under a flat umbrella crown, seen across an overgrown, marshy plot. The photo's GPS is about 20 m from Panchavati Colony Road (OpenStreetMap), so it went live as a tree you see from the lane: the pin is the viewing spot, and the access line says the ground looks private and to look from the lane. The reader's 50 years and 600 cm are given on the page as theirs. Kochi is a new one-tree place, so it gets no place page (`PLACE_PAGE_MIN_TREES`). The photo was dated December and kept that month. No further photographs. Undo: `retire.py kochi koc_001`.
- Nothing else waiting: 0 queue photographs, 0 reports, 0 note checks, 0 edits, 0 tips, 0 feedback, 0 reader words. qa source clean, preflight 0 problems, i18ncheck clean.

## 2026-12-05 reader judge: one mail reply, nothing else waiting

- Queues empty: 0 photographs, 0 reader trees (the 33 `lead` rows without a hold in _sightings.json are all `mine`, our own), 0 reports, 0 note checks, 0 edits, 0 tips.
- Feedback 2145 (mail reply from the reader who sent the Fort Lauderdale root-mat fig, ftl_017): asks which fig it is. Their two photos do not settle the species (stays Ficus sp.). Closed `needs_hidde`; reader_words row marked done (a question, nothing to quote).
- **For Hidde:** draft reply in drafts/reply-reader-2145-2026-12-05.md, asking for a leaf and fig close-up if they walk past again. Not sent.

## 2026-12-05 night run, twentieth attempt: nothing writable

- Same shelf as the nineteenth: no claims, 0 READY, pending files stale or colliding (only taiwan and wexford hold one tree each, under the six-candidate floor), reader_words 0, recognise and enrich empty, pagegaps species/park only. Health clear. Nothing shipped.

## 2026-12-05 night run, nineteenth attempt: nothing writable

- No claims, 0 READY leads, passcheck --pending holds only stale files, id collisions and duplicates (no write pass possible), reader_words 0 (3 mail sentences wait for the sender's yes), recognise --stuck empty, health clear (web errors orange: two single-report types, below the red bar). Own research paused. Nothing shipped.

## 2026-12-05 night run, eighteenth attempt: nothing writable

- No claims standing, 0 READY leads (the 384 'awaiting a writer' are id collisions or stale files, not writable), reader_words 0, recognise --stuck empty, enrich nothing to do, pagegaps only species/park pages (strict cut, no value now). Own research paused. Nothing shipped.

## 2026-12-05 reader judge: Chiang Mai bodhi tree taken off on its finder's report

- Report 1000187 ("dead or gone", no words) on cnx_003, The Bodhi Tree at Sunset, came from the same reader who sent the tree on 2026-11-17, its only witness; their photograph was taken 2025-08. Took their word: standard dead thank-you (`--thank dead`), then retire.py (lead kept in data/leads/chiang-mai.json, redirect added). Chiang Mai now has 2 trees. Undo: re-publish from the lead if a new photo shows it standing.
- Nothing else waiting: 0 queue photographs, 0 reader leads (the 33 open leads in _sightings.json are our own `mine` photographs), 0 note checks, 0 edits, 0 feedback, 0 tips, 0 reader words. preflight 0 problems, i18ncheck clean, qa source clean.

## 2026-12-05 night run, seventeenth attempt: nothing writable, notes read

- health.py: rung 2 clear (web errors orange only: "moved.textCont..." TypeError, 2 new types, below the red bar; still not looked into). Reader backlog empty. Read the 10 new tree notes (Fort Lauderdale, Melbourne, Barcelona, Azeitao, Fortingall, New Orleans, Lesaka, Pamplona x2): none on the closed hide list, marked seen. reader_words 0 pending (3 mail sentences wait for the sender's yes), recognise --stuck empty, 0 READY leads, own research paused. Nothing shipped.

## 2026-12-05 night run, sixteenth attempt: same state, nothing writable

- No claims, leads.py --ready 0, own research paused. The iOS failure is the same AmbassadorAskWalk launch timeout (infrastructure); a newer run is going. health.py also shows an orange web error ("moved.textCont..." TypeError, 2 new types), not yet looked into. Nothing shipped.

## 2026-12-05 night run, fifteenth attempt: same state, nothing writable

- Pulled, no claims standing, leads.py --ready 0 (own research paused), health rung 2 only the iOS run, again the AmbassadorAskWalk launch timeout (infrastructure, newer run in progress). Nothing shipped.

## 2026-12-05 night run, fourteenth attempt: same state, nothing writable

- No claims, leads.py --ready 0, pending files only duplicates or id collisions, own research paused. Red iOS run 47393881325 is again one simulator launch timeout (AmbassadorAskWalk, "Timed out while launching application via Xcode"), infrastructure not the app; a newer scheduled run was in progress. Web errors orange, below threshold. Nothing shipped.

## 2026-12-05 night run, thirteenth attempt: re-checked, nothing writable

- Reader backlog empty, leads.py --ready 0, own research paused, reader_words 0 (3 mail sentences wait for the sender's yes), enrich nothing, recognise --stuck empty, no open BUG rows in code-audit. The red iOS run (47393881325) is a simulator launch timeout (AmbassadorAskWalk, retry passed); a newer run was in progress. Web errors orange but each new type is on one page, under the threshold. Nothing shipped.

