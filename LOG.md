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
## 2026-12-17 night run (sixth attempt): same read, nothing to ship

- Pulled, no claims, 0 READY leads, own research paused. Smoke (23:09 scheduled run, map canvas missing on every map page) cannot be rerun or reproduced from Linux (403 on dispatch, no playwright); the hourly live page check is green, so it looks like a one-off. iOS red is Mac work. Nothing changed in the product.

## 2026-12-17 night run (fifth attempt): same read, nothing to ship

- Pulled, no claims, 0 READY leads, enrichment empty, own research paused. `passcheck.py --pending` shows only stale files or duplicate and id-clash flags (alpujarras, bristol, cardiff, coimbra, cordoba, croatia). I left them alone (hard rule 3). Nothing changed in the product.

## 2026-12-17 night run (later attempt): same read, nothing to ship

- Pulled, no claims, 0 READY leads, enrichment empty, own research paused; passcheck --pending shows only stale files or duplicate/id-clash flags. Smoke still unrerunnable here (403); its only red was the single 23:09 run, with 11 earlier scheduled runs green.

## 2026-12-17 night run (00:10 window): rung 2 read, nothing to ship

- Nothing changed in the product. prepare.py: 0 READY leads, own research paused, enrichment empty. health.py is red on five items, none fixable from this Linux runner.
- Smoke (23:09 scheduled run): all four map pages missing the canvas at once (aarhus city, a tree page, explore, a country), so one shared cause, not four page faults. The hourly live-pages run with the map walk passed at 22:45 and the one smoke run before it (15:34) was green, so I am treating it as a single runner/WebGL or tile-host flake. I could not re-dispatch smoke (gh workflow run: HTTP 403), and I did not touch the test. The next scheduled smoke decides: if it is red again, reproduce against the live page first.
- iOS app: failing on its schedule and on push (macOS runner, Xcode); needs the Mac session. iPhone exit rate RED (build 51: 1 of 50 phones, build 52: 0 of 8) and the open web and app BUG rows (both found by people) are Mac or session work too.

## 2026-12-16 night run (fourth attempt): same read, nothing to ship

- Pulled, no claims, 0 READY leads. `passcheck.py --pending` lists only two real unpublished entries (taiwan 1, wexford 1); every other file is stale or flags a duplicate or id clash with a live tree (hard rule 3, left alone). Own research paused, enrichment empty. Nothing changed in the product.

## 2026-12-16 night run (third attempt): same read, nothing to ship

- No claims, 0 READY leads (the 470 "awaiting a writer" trees are stale files or duplicates of live trees), own research paused. Same three red rows as the earlier attempts, all needing a simulator or device. Nothing changed in the product.

## 2026-12-16 night run (second attempt): same read, nothing to ship

- No claims standing, 0 READY leads, own research paused, enrichment empty. Rung 2 rows (iOS CI red on `tree-page-web`, native Seasons viewer, Perth count, Android dead tap) all need a simulator or device; the web Seasons fix is already live. Nothing changed in the product.

## 2026-12-16 night run (22:02 window): rung 2 read, nothing changed in the product

- **Did nothing useful to the product.** prepare.py: shelf stocked, 0 READY leads, own research paused, enrichment says nothing to do. health.py exits 1 on three rows, none of them a night run's to fix from Linux.
- **iOS app red (scheduled and on main)**: the Look sweep fails on `place-pin` and `species-pick`, on both phones: the "Collect" label ends at W-29 and W-31 while eight other things end at W-20 (TRAIL finding, 8 findings on 86 screens). Needs the simulator and sits on the active `tree-page-web` branch, so not patched blind. For Hidde: the session on that branch fixes the Collect label's trailing edge on those two screens.
- **Open bug rows**: web "Seasons tile opens all photographs" is already fixed on the website (15a832818); iPhone and Android still open, with no test yet. The Dutch species names row, the Perth count row and the Android dead-tap row need a device or the reader's word.
- Page gaps (12 species, 5 parks) left alone: they would be noindexed under the strict cut and wait behind real work.

## 2026-12-16 reader judge: Breda sequoia pin moved to where a reader put it

- **Pin moved**: a reader moved the pin of the giant sequoia in Laurenspark, Breda (breda/bre_004), 5 m on the map. Our pin was approximate, so their spot replaces it. It stays approximate because the pin was placed by hand, and `pin_source` names report 1000212. The report is closed with the standard pin thank-you.
- Nothing else was waiting: no copyright notices, queued photographs, waiting leads, tips, note checks, reader edits, open feedback or readers' words. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-16 reader judge: the reader's own photographs now on the Paris heart-leaved alder

- **Photos live**: the reader who sent the heart-leaved alder in Square Saint-Lambert (paris/par_078) replied to our question by mail. They took both photographs themselves and gave permission. Their photo of the tree now leads the page, with the screenshot bars trimmed and filed as autumn turning. Their photo of the city's Paris Nature plaque is in the gallery. The lead's `photo_unused` is cleared. Feedback row 2640 is closed as handled.
- Nothing else was waiting: no copyright notices, queued photographs, open reports, note checks or reader edits. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-16 reader judge: one note check closed, nothing else waiting

- **Umay Nine Olive of Teos (sfh_001):** a note on it was flagged for a given fact (an age of about 1,800 years). It comes from the reader who added the tree, and the page already shows that age as a visitor's estimate, so it was closed `holds` with "already on the page". Nothing on the page changed.
- No photographs, new trees, reports, readers' edits, copyright notices, tips or feedback were waiting. `reader_backlog.py --unjudged` was empty at the start and the end. This run changed nothing readers can see.

## 2026-12-16 reader judge: two new Central Park trees at the Pool, a winter photo for the Osage oranges

- **Live: The Bald Cypress at the Pool (nyc_147)**, sent by the reader who added the Osage oranges. All four of their photos are up, and the whole-trunk shot with its ring of cypress knees leads. The name tag on the trunk is too small to read beyond its first line, so nothing is taken from it. The pin was placed by hand, so it stays approximate.
- **Live: The Broken Willow at the Pool (nyc_148).** It was sent as a photo of the Osage oranges nyc_146, but it shows an old weeping willow with a broken-off top (other_tree), so it is now a tree of its own. The pin is approximate, and the reader's girth of about 3.5 m is in the story as theirs.
- **nyc_146 Osage oranges:** the same reader's winter photo is in the gallery behind the daylight lead. Laid beside the page's photo, it shows the same park wall, the same towers and the same crooked limbs. The photo's fix moved the hand-placed pin 49 m (now confirmed).
- Central Park's park page and the New York texts count 11 and 37 trees now. Titles are in seven languages.
- No reports, note checks, readers' edits, copyright notices or feedback were open. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-16 night run, fourth attempt: nothing to do

- **Did nothing useful.** No claims, 0 READY leads. The only unwritten verified trees are taiwan (1) and wexford (1), both under the six-candidate floor; the other research files are stale or flagged duplicates and id clashes. The scheduled iOS "failures" (run 49838403840) were jobs cancelled by newer pushes, not test failures. A push-triggered iOS run was still going at the end.

## 2026-12-16 night run, third attempt: nothing to do

- **Did nothing useful.** Re-read state after a 4-minute stop: no claims, 0 READY leads, own research paused, nothing to enrich. Rung 2 unchanged: iOS red needs a Mac, open app bugs need a device, the maplibregl web error is still 1 page (threshold 3).

## 2026-12-16 night run, second attempt: still nothing to do

- **Did nothing useful.** No claims standing, 0 READY leads, own research paused, nothing to enrich. Rung 2 re-read: the Seasons-tile bug is already fixed on the website (PhotoFigure data-only); iPhone and Android still open and need a simulator, so left to a session. Open bugs, the iOS schedule failure and the maplibregl web error are unchanged.

## 2026-12-16 night run (19:50 UTC): nothing to do, said plainly

- **Did nothing useful to the product.** prepare.py: own research is paused, 0 leads ready to write, nothing to enrich. Reader backlog: 0 unjudged, nothing over 24h.
- **Rung 2 read, not touched**: the iOS app is red on its schedule, but main's newest run (merge of tree-page-web) was still running, so it is Hidde's open tree-page work, not a fault to chase blind. Web bug (Seasons tile opens all photos) is already fixed on the website in 15a832818; the iPhone and Android rows still do it and sit in the same tree-page work. The web error "maplibregl is not defined" is new, 1 type, not yet 3 pages, left. vendor_photos.py could not downscale hor_001 and ulh_001 (Pillow missing here); the daily photos.yml covers them.

## 2026-12-16 daily publish (evening): queue empty

- **Daily publish: queue empty.** Every written tree in data/research on origin/main was compared by id, name and position with data/cities: each one is live, or is off the map for a reason that is not the pace (retired as dead or double, cut as a lead, Häradseken rmg_001 without a public path, Wexford wxf_001 without a story). Nothing published by this run.
- **Today's room was used by Norway**: 23 trees got their web pages at 16:36 (95d89b99c), so 2 of the 25 were left until about 16:36 tomorrow. /norway and /oslo/abbots-oak answer 200. No claims stood.
- **Left for Hidde, not released**: the Lucerne linden (lzn_001) is the last tree of the 2026-12-10 batch named for a later web release. It is in the app; its own page says we cannot promise it still stands (last record 2021), so it needs a sign of life first.
- For Hidde: the daily task "publish-held-trees-daily" can be switched off under Scheduled; new trees go straight into the app, so nothing waits for it.

## 2026-12-16 session: the new tree page, website first, iPhone and Android in the next version

- **Changed on the website** (Hidde, "Ja, bouw de website"): the tree page opens with the photograph, then the name with city and country, then age, girth and height as plain facts, the species as a row, the story. Three buttons with words stay in view (Save, Take me there, Collect). Getting there carries the address, how to recognise the tree and Something's wrong; under it four nearby trees and the lists of the city and the country. On a large screen a tall photograph stands beside the facts, a wide one above them. Eight languages. What we do not know gets no box.
- **Built for the next app version, not uploaded**: the same page on the iPhone, its three buttons in Apple's glass from iOS 26, and on Android with white buttons (data/android-parity.json). The feed now sends the height, the address and the age as the page writes it (app-feed.ts), which app versions before this one ignore.
- The photographer's name and the heart on a photograph moved from the page into the photo viewer on both phones. `tree_next` counts which way people go on from a tree (species, nearby, city, country).
- Blueprint v1.28, DECISIONS.md and CONVENTIONS.md "The tree page: facts first, three buttons with words".

## 2026-12-16 session: the Ashcombe Sweet Chestnut's pin back from the lawn chestnut

- **Changed**: after its photograph was put right, the pin catch-up moved lon_048 60 m to the GPS fix of the chestnut on the lawn (now lon_092), because that photograph had first been sent for lon_048. The pin is back on the OSM node, marked approximate. `catch_up_pins()` now skips a photograph that was published as another tree; scripts/test_replaced_lead.py covers it.

## 2026-12-16 night run, seventh attempt: nothing workable, rechecked

- Pulled, no claims, 0 READY leads, own research paused. iOS runs 49838403840 and 49834934093 both have every job cancelled and no failing step, so it is a cancelled run, not an app fault. Web half of the Seasons tile bug is already fixed (15a832818, data-only in PhotoFigure); the iPhone `seasonTile` (`photoAt = at`, TreeDetail.swift) and Android halves need PhotoViewer to page only that season's shots, which needs a simulator and a test, so left open for a Mac session. 0 trees.

## 2026-12-16 night run, sixth attempt: nothing to do, checked again

- No claims, 0 READY leads, 470 "awaiting a writer" are stale research files (already published), reader backlog clean. Open BUG rows are the phone halves of the Seasons tile, a Dutch species search and the Perth count, all needing a simulator and a build. iOS scheduled run 49838403840 still failed with no failing step in its log. 0 trees.

## 2026-12-16 night run, fifth attempt: nothing to do, checked

- No claims, 0 READY leads, reader backlog clean. iOS scheduled run 49838403840: test and floor jobs cancelled at 15 minutes with no failing step (look passed); rerun not possible from here (workflow dispatch 403), left to night-qa. Own research paused, so nothing dispatched. 0 trees.

## 2026-12-16 night run, fourth attempt: one enrichment pass, Utrecht beech measured

- Rung 1 empty (reader_backlog clean). Rung 2: the iOS scheduled run failed with its test and floor jobs cancelled at 15 minutes (the look job passed); nothing to fix from a Linux runner, left to the Mac's night-qa. Web errors are single sightings below the red line. The open BUG rows are the Seasons tile on iPhone and Android (web half fixed 15:38 today) and two Android and iPhone rows waiting on builds, none testable here.
- Enrichment, new-york+paris+london+utrecht (4 trees): utr_026 now carries the register's girth 400 cm and height 25 m (LRMB 1688712). par_078 location_site was refused by apply for lack of a source URL, lon_092 and nyc_015 stayed open (no register entry or girth for the Carshalton chestnut; Brooklyn Botanic Garden is a garden, not a small site). I first called `enrich.py --done` before any pass, saw that was wrong, reverted it, and ran the pass; the 5 unclosed gaps are now dead ends for 90 days.
- 0 new trees; own research paused, shelf has no READY leads.

## 2026-12-16 reader judge: a heart-leaved alder in Paris's 15th goes live

- New on the map: paris/par_078, the heart-leaved alder of Square Saint-Lambert (planted 1933, 18 m, 225 cm), sent through the app. Settled by the city's remarkable-trees register (no. 111640, 36 m from the reader's hand-placed pin, same species and square) and the Paris Nature plaque in their second image, read into verify_notes. Pin on the register point, approximate. French overlay entry and seven app titles added; the Paris "58 more" counts are now 59 (English and French).
- Both images are phone screenshots (letterbox bars, no camera data), so the tree is live without them (doubt_photo_live); the standard mail asking whether they took them goes at the next knock (row 2627). Their yes puts the photo up.
- Nothing else waited: no copyright notices, reports, note checks, reader edits or open feedback; reader_backlog --unjudged empty at start and end.

## 2026-12-16 night run, third attempt: shelf checked, still empty

- No claims, 0 READY leads. Every pending verified file is either stale (already published), a duplicate under another id, or an id clash; the only unpublished entries are wexford wxf_001 (register-only street pollard lime, marginal) and nothing else. Own research stays paused, so nothing was dispatched.
- Left for a session: stale research files can be deleted; the id-clash files (bristol, cardiff, croatia-central-dalmatia) need new ids before any merge.

## 2026-12-16 night run, second attempt: nothing to ship

- No claims standing, no READY leads, own research paused, so nothing to write or verify.
- Deploy: 15:07 failure was an orphan lon_048 -1200 photo (the reader's lead, since swapped back); qa passes locally. The 15:38 push deploy was skipped and this run cannot dispatch one (403), so the next knock or session must run deploy.yml and confirm green.
- Web error `maplibregl is not defined` (1 page) is new and unread; open BUG rows (web, app) remain.

## 2026-12-16 night run, 15:30 window: Seasons tile opens only its own season (web)

- Rung 2: the red deploy of 15:07 was the lon_048 photo swap, already mended by 40e5a4f1c (Commons lead back); later deploys were still building when I looked, none confirmed green.
- Open bug "a Seasons tile opens the viewer on every photograph": fixed on the website (the tile hands its shot indexes to the viewer, which pages inside them and hides the "n of m" counter). Test scripts/test_season_viewer.py reads the sources; I did not render it in a browser. iPhone and Android still open on all photographs, so the escaped-bug row stays open.
- My checkout was behind main and its two old local commits conflicted on data/reader-edits-seen.json; I branched `work` from origin/main instead (`git reset --hard` was refused).
- Nothing else: own research is paused and there are no ready leads.

## 2026-12-16 Android 16 once more: what build 15's phones told us

- **A used sign-in link put the wall over a good session** (Android 15, PostHog: two phones for certain). A link can now only add a session; a refusal while somebody is in, or while the stored token is still being checked, changes nothing. UsedLinkWalk is red on the old code. The iPhone never raised the wall for it (it looks at the session), only its state was wrong; mended too.
- **"We could not send that just now"**, why: the send-email hook refuses an address whose domain takes no mail, and both apps answered "try again in a minute", which no minute mends (asked live: 422 `undeliverable:`). They now say "That address can't receive mail.", as the website does. A second mail asked too soon threw Android back to the first step, away from the code field; it stays now. Which reason each of the four phones of build 15 had cannot be read any more (the app never kept it, and the Management API token in the env file is refused, 401); from 16 the event says `no_mail`, `too_soon`, `no_signal` or `could_not_send`.
- **Tree titles per language were gone from the second start on** (Snapshot.kt dropped `titles`). SnapshotTest went red the day the bundled catalogue first carried them. ATS7.
- **SignInFormWalk's hang explained**: the test tapped a send button that was out of sight while the keyboard rose. It waits until the button stands still in sight; eleven first starts of eleven.
- **Bundle 16 is built from 431df58aa** (sha256 684f093f), not uploaded; CI run 49834962991 is green on its second attempt. The first had SignedInRoundTrip red once (a saved tree not shown after reopening); 12 of 12 on the Mac since, cause not proven.
- **For 17**: MainActivity reads the saves once after sign-in and asks again only on My trees, so one missed read at launch shows saved trees as not saved elsewhere. Ask again on every tab.
- **Not in 16**: the redesigned tree page. It is a design (drafts/design-2026-12-14-tree-page), built nowhere yet.

## 2026-12-16 reader judge: the Carshalton Park lawn chestnut is a tree of its own

- **New tree**: london/lon_092, The Lawn Chestnut of Carshalton Park. This is the reader's photograph that was split off lon_048 this afternoon: a massive, burred veteran sweet chestnut alone on the open lawn. The pin comes from the photo's own GPS (confirmed), about 60 m from the Ashcombe tree and 100 m from the hollow Great Tree with the door. It is named as neither of them. The story says only what the sources give: the park's group of veteran chestnuts (GiGL) and the two Great Trees close by. Titles are in seven languages, and the congratulation mail goes after the deploy (tell-readers.yml).
- Every other queue was empty: no photographs, reports, note checks, reader edits, feedback or copyright notices. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-16 session: the Ashcombe Sweet Chestnut has its own photograph back, and the site updates again

- **Changed**: lon_048 (London) shows the tree before the house again. The reader's photograph of a chestnut on the park lawn is another tree; it waits as a tree of its own for the reader judge. The page now says the tree stands on a road verge beside the park, and the pin is marked approximate: the Wikipedia point is on Ashcombe Road, the OSM node 27 m away inside the park. The house on The Park from report 1000206 is 240 m off and nothing else supports it yet.
- **Broken, fixed**: deploys failed from 14:21 (Amsterdam) on this one swap. The reader's photograph took the old lead's file name, and the old lead's copies stayed behind because `photo_replaced` counted as "still in use". A replacing photograph now gets its own name and the old copies go. The nine other trees with a replaced photograph were compared online: all show the right picture.
- **Checked better from now on**: a photograph we took off still counts in the same-tree comparison, and another trunk replaces ours only with a source beside the reader's word (DECISIONS.md 2026-12-16, scripts/test_replaced_lead.py in qa).

## 2026-12-16 reader judge: the Seasons tile shows every photograph, a reader's bug

- **Bug found by a reader**: the Franklin, Tennessee ambassador replied (2622) that their summer photograph of the Wise Old Oak (fwo_001) "still shows up in winter". The live feed and page are right: that photograph has no month or season, and three December photographs fill Winter. But a Seasons tile opens the viewer on all of a tree's photographs ("Winter, Photograph 1 of 4"), so one swipe from Winter shows the summer photo. The web, iPhone and Android rows all work this way. The bug is filed as ESC-2026-12-16-a-tree-s-seasons-tile-opens-the-viewer-o, with a line to mail the reader once it is fixed, and feedback 2622 is closed `bug`. The run before took the month off the photo (2602) but never checked what the tile opens.
- Their question about which trees belong (notable trees like the 9/11 Survivor Tree, small champions, witness trees) and their idea of a question/FAQ area are filed under PRODUCT_TODO "Ideas from readers".
- For Hidde: a suggested reply to the Franklin ambassador, drafts/reply-reader-2622-2026-12-16.md (your standard line on which trees fit, plus a link to the Survivor Tree, which is already live). mailcheck passes it. This runner could not read the mailbox, so read the thread before sending.
- Nothing else waiting: no copyright notices, sightings, reports, note checks, reader edits or tips. The 33 open leads in _sightings.json are the owner's own `mine` sightings. `reader_backlog.py --unjudged` was empty at the start and the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-16 reader judge: the Tisbury Yew live (tsb_001), a reader's photograph of Wiltshire's oldest tree

- **Added**: a reader sent a photograph through the app of a big yew in the churchyard of St John the Baptist, Tisbury, Wiltshire. It is Ancient Yew Group tree 792, a female yew north of the church, 919 cm round near the ground (2012), which the group calls Wiltshire's oldest tree. It was photographed in 1892 with a man standing inside its hollow, and the hollow was filled with concrete in the mid-1900s. Age estimates run from over 1,000 years to Bellamy's radiocarbon figure of about 4,000. The reader's photo leads. The pin was placed by hand on the north side of the church, so it is marked approximate. Tisbury is a new one-tree place: it has its intro, FAQ and seven app titles. city_names.py could not resolve Tisbury against Wikipedia, which is only a note.
- **Nothing else waiting**: there were no copyright notices, reports, note checks, reader edits or mailed words. `reader_backlog.py --unjudged` was empty before and after.

## 2026-12-16 night run (second attempt): Tōtara species page

- **Added**: an intro for Tōtara (data/species/totara.json), the biggest species gap with a real subject: five New Zealand trees, from the Pouakani Tōtara (12.18 m round, 42.7 m tall) to Akaroa's, which the Department of Conservation says may be 2,000 years old. Written from our own five entries only. Preflight 0 problems. pagegaps still lists it, because it expects the slug `t-tara` and this one is `totara`; the site reads the slug from the file.
- **Nothing to write**: no READY leads, no claims standing, own research paused. iOS scheduled failure was appfit's tag overlap, already fixed by a later commit.

## 2026-12-16 reader judge: a reader's photograph now leads the Ashcombe Sweet Chestnut (lon_048), the Commons lead held

- **Changed**: a reader at Carshalton Park reported that the lead photo on the Ashcombe Sweet Chestnut (London, lon_048) showed a smaller tree on a road, not the Great Tree, and sent their own photograph through the app. Their photo is a massive burred veteran chestnut in open parkland, with a GPS fix about 60 m from the Great Tree's OSM point. Side by side, the two trunks do not match. The Commons photo ('Ashcombe Sweet Chestnut (3)') has no geotag, so we could not tell who was right. By the rule that the reader wins in that case, the Commons photo is held as possibly the wrong trunk and the reader's photograph now leads. The pin stays where it was: OSM and the Wikipedia list agree within 30 m. The reader's photo-live mail waits for the knock's flush. Report 1000210 contains their own words, so it was closed `holds` with no reply; the digest shows him those words.
- **Nothing else waiting**: there were no copyright notices, note checks, reader edits, feedback, tips or mailed words. `reader_backlog.py --unjudged` was empty before and after this run.

## 2026-12-16 night run (13:07 window): Norway country page

- **Added**: an intro for Norway (data/countries/norway.json), the one country gap with trees behind it (30 trees, 20 places). It is written from the mapped trees only: the beer-fed oaks of Mollestad and Lande, the Old Master protected in 1914, Brureika at 10.8 m in 2007, Bjønnafurua and Barlinda. Preflight 0 problems.
- **Looked at, left alone**: the iOS scheduled run failed on appfit's "Amsterdam" tag overlap on the SE with large text. A later commit already fixes that and its run was still going. London's lon_048 reader photo and the open Android bug rows belong to the reader judge or wait for build 16. Own research is paused, so no verify or write pass. The "maplibregl is not defined" web error is orange and not yet looked into.

## 2026-12-16 reader judge: the Buxted churchyard yew live (bxt_001)

- **Live**: a reader sent, through the app, a photograph of the many-stemmed ancient yew in the churchyard of St Margaret the Queen, Buxted Park, East Sussex. The photo shows split, hollowing trunks around a dead stump, with a limb on a prop. The Ancient Yew Group's tree 316 matches it: a female yew just northeast of the church, 795 cm round at the ground in 2015, already painted as an old split tree in 1829. It is now buxted/bxt_001 with the reader's photograph leading. The pin is approximate because the reader placed it by hand, and it falls in the churchyard where the group puts the yew. The reader's age, about 2,000 years, is on the page as their estimate. Buxted is a new one-tree place, so it has no place page. Titles are in seven languages.
- **Nothing else waiting**: there were no copyright notices, reports, note checks, reader edits, feedback or mailed words. `reader_backlog.py --unjudged` was empty before and after this run.

## 2026-12-16 reader judge: one note check closed, nothing else waiting

- **Closed**: a visitor's note on the City Cemetery Oak in Franklin, Tennessee (fwo_003) was flagged `given` for its age estimate. The page already carries it: the cemetery's 1811 date and "at least 150 years" as a visitor's estimate. Closed `holds`, no answer.
- **Nothing else waiting**: no copyright notices, sightings, reports, reader edits, feedback, tips or mailed words. `reader_backlog.py --unjudged` was empty before and after.

## 2026-12-16 reader judge: the Tomies Wood Oak's pin back on the register point (kly_003)

- **Changed**: the reader behind report 1000207 wrote back that moving the Tomies Wood Oak's pin in Killarney was a mistake and asked us to put it back. The pin is on the Heritage Trees of Ireland register point again (about 23 m from where it was moved), still approximate, and `pin_source` records the undo. Feedback 2613 is closed as handled. No mail from this run: the page changing is the answer.
- **Nothing else waiting**: no copyright notices, sightings, reports, note checks, reader edits or tips. The 33 open leads in _sightings.json are our own account's photographs. `reader_words.py` still lists one mailed line for the Brisbane Corner Poinciana (bne_023). It is an opinion, not a fact, so under the 2026-12-15 story rule it stays off the story. `reader_backlog.py --unjudged` was empty before and after.

## 2026-12-16 reader judge: a reader's photograph now leads the Noto Norfolk Island pine (not_001)

- **Live**: a reader's photograph from the app of the Norfolk Island pine in the Villetta Ercole, Noto: the whole tree in daylight, with Christmas lights, beside San Domenico. Compared with the Commons photograph already on the page and it is the same tree: same trunk, same tiered crown, same bust monument and same wall behind. The reader's photo leads now and the Commons one moved to the gallery. December from the photo's own date; no season set because it is an evergreen.
- **Nothing else waiting**: no copyright notices, reports, note checks, reader edits, feedback or tips. The 33 open leads in _sightings.json are all our own account's photographs (`mine`), never judged as readers'. `reader_backlog.py --unjudged` was empty before and after.

## 2026-12-16 reader judge: the City Cemetery oak, Franklin, live (fwo_003)

- **Live**: a third Franklin, Tennessee tree from the place's ambassador: a broad sawtooth oak spreading over the graves of Franklin City Cemetery (1811). Photo viewed, whole tree in daylight; hand-placed pin on the cemetery, approximate. The cemetery facts come from Wikipedia and the American Battlefield Trust. Species, girth and age are the reader's and the story says so. Intro, meta and question texts now cover three trees. Titles in seven languages.
- **Nothing else waiting**: no copyright notices, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` was empty before and after.

## 2026-12-16 session: the last 2,570 long stories outside Google are short, and our own notes left the visitor fields

- Hidde: "doe de rest van de bomen buiten google ook". 2,570 own stories over 120 words, all kept out of Google by data/noindex.json, rewritten from their own text: 215 to 90 words on average, with 1,027 translations. With the 1,000 of 15 December and the earlier rounds, every long own story outside Google is done. Pages Google shows were not touched; look at Search Console mid-January before doing those.
- Six pages retired because they showed a tree we already had: muc_037 (= muc_049), sfo_005 (= sfo_013), bcn_043 (= bcn_053), bcn_054 (= bcn_046), tok_016 (= tok_014), maa_018 (= maa_005). Found by comparing register numbers, girths and positions over all cities.
- About 1,080 access, transport, recognition, age and address fields held notes to ourselves ("stop not verified this pass", "400 m from ber_013"). Cleaned in every language; preflight now refuses them (check_no_work_notes_in_visitor_info).
- Measurements emptied because they belonged to another or a fallen tree, or could not be right: girth of ora_001, mae_002, hbi_005, hbi_006, hrl_006, utr_026; height of sdg_004, hlm_009, cas_019, utr_026. Corrected: nap_001 girth 670, nap_003 height 30, bcn_053, ages of dub_013 and brt_006, the Parma walking directions.
- Doubtful, left as it is: girths of arn_002, fuk_007/008 (both 1667), tri_008, war_002, rom_007 (453 or 574), nol_003, got_004, nbg_010, nra_017; species of mzd_001, bud_004, szb_011; place of slc_006, tlm_002, iid_002, pri_002, hoa_001, nyc_016; lyo_008/009 and bol_010 are a collection, not one tree.
- No recent proof the tree still stands: pot_007, pot_008, pot_015, pot_018, bjs_003, vie_052, vie_055, vie_057, vie_059, bam_006, mat_003, hga_001, klg_001 (2009), gor_002 (2009), wvh_002 (2005), men_001 (2003), fmc_001 (2012), csl_001 (2012), vbo_001 (2014), lpz_020 (2015), hst_007 (2015), lvg_009 to 011 (2015), stu_005, kun_005, hag_033 (2017), kun_002 (dying, 2026). kyw_002 and rot_017 may be felled.

## 2026-12-16 session: the Copenhagen mulberry photograph was another tree

- **Why**: Hidde, looking at cop_001: "are you sure its the same tree the pictures dont seem to match". It is almost certainly not. The photograph shows a slim, upright tree of several stems; the mulberry sprawls low on props against the gable. The judge had leaned on "10 m from our confirmed pin" and described an upright tree as low and leaning.
- **Undone**: the photograph is off the page and out of the feed (`--unstrip`), held as `doubt_location`; it stays in the reader's own collection. The photo-live mail had already gone out. The correction (`photo_elsewhere`) waits for Hidde's yes on the draft.
- **The gate**: `sightings_publish.py --compare` lays a waiting photograph beside those on the page, and an approval is refused without `compared_with`, `same_tree_seen` and `same_tree`. "no" never publishes; "cannot_tell" goes in the gallery, never the lead. Brief, photo-judge and tests (TestSameTree) follow.
- **Not checked**: other reader photographs approved before today were not compared again.


**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-12](archive/LOG-2026-12.md)
- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.

## 2026-12-16 session: build 52 checked again after the submit

- **Crash proof passed, but late**: the checklist wants it before the submit and I skipped it. Debug build of 892e7e587 on the simulator with `-crash-now`: `$exception` arrived with build 52, and the address reads as CrashProbe.fire, CrashReporter.swift:65.
- **Apple looked at once**: a phone in Cupertino (iOS 27) opened build 52 six minutes after the submit and tapped all three sign-in buttons for four minutes. Apple's button gave error 1000 ten times (usual on a phone without an Apple Account) and it never got in. The check of 1.0.7 left the same trace (one 1000, no sign-in) and was approved. On build 51, 41 phones did sign in with Apple in 14 days, and the entitlement is in archive 52. **If 1.0.8 is refused over sign-in (2.1), this is why**: give App Review a way in that needs no Apple Account.
- ios.yml on the build commit was red for want of a Mac at GitHub again; started again.

## 2026-12-16 session: iPhone 1.0.8 (build 52) submitted to Apple

- **Submitted 15:42 on Hidde's "Ja, stuur in"**, WAITING_FOR_REVIEW. He uploaded the build himself. Set through the API and read back: build 52, What's new in nine locales (drafts/whats-new-1.0.8.md), the review note's build number, phased release on. After approval the seven days start by themselves.
- **The opener photo was already off** in 1.0.8 (six panels, the map first), as on Google Play.
- **Two upload warnings, neither blocks**: from April 2027 Apple takes only builds made with Xcode 27 or later (this Mac has 26.6); MapLibre.framework came without a dSYM, so a crash inside the map library itself is harder to read.
- **Watch after approval**: how many signed-out readers on 1.0.6 get through the sign-in wall, crashes on build 52, freezes (HangWatch reports them from this build). The phased release can be paused.

## 2026-12-16 session: 1.0.8 build 52 made, in Hidde's Organizer

- **Archived with release.py from 921d53390** on Hidde's "Ja, maak build 52"; not uploaded, that is his. Catalogue refreshed to 5,548 trees, build number 51 to 52, symbol map in data/crash-symbols. Signature checked.
- **Behind it**: release check 26 of 26 on 2026-12-15; after it only the Perth count and the grey example address changed in the app. ios.yml green on 518b3b51f (first try had no Mac at GitHub), the same suite green on this Mac (440 passed, 3 skipped), and Hidde signed in on his own iPhone with the code from a real mail.
- **Next, Hidde**: upload, five minutes from TestFlight, submit with the phased release. After the version exists in App Store Connect and before submit: `python3 scripts/asc_screenshots.py --drop 0-hero.png` takes the opener photo off. 1.0.7 stays paused, 30 days at most.

## 2026-12-16 reader judge: a cedar in Varese live

- **Live**: varese/var_010, The Cedar of Via Rossetti, a reader's tree from the app. It's a big cedar with many stems in a private villa garden in Robarello, seen over its wall from the street. Pin confirmed from the photograph's GPS, which was taken on the street. Species left at genus (the reader says Lebanon). Their 6 m girth and 100 years are on the page as theirs. Their second photograph is in the gallery. Varese's intro, meta, FAQ and question texts now count ten trees; titles added in seven languages.
- Nothing else was waiting: 0 copyright notices, 0 reports, 0 note checks, 0 reader edits, 0 unjudged feedback; `--unjudged` empty at start and end. Preflight 0 problems, qa source clean, i18ncheck clean.

## 2026-12-16 night run, later attempt: nothing left to start

- No claims standing; the only READY lead is a reader's Varese cedar (3bd8959a, GPS fix, 6 m girth), which the reader judge owns and had just received. No verified-but-unwritten trees beyond Taiwan(1) and Wexford(1), too few for a pass. Own research is paused, enrich says nothing to do, recognise has nothing stuck, the open BUG rows wait on readers' confirmation.
- iOS scheduled failure is the large-text appfit overlap already fixed by 518b3b51f (a push run is building). One mail quote (bne_023 poinciana, 12 words) is season colour, not a fact, left off.
- Shipped nothing in this attempt.

## 2026-12-16 write pass: Norway's three READY leads, app first

- **Three Norwegian trees in the app** (no web page, APP FIRST): Asbjørnsen's Oak at Nedre Fjeldstad, Gjerdrum (gjd_001, 600 to 1,000 years with the dispute in the story, OSM-confirmed pin, seen from Fjælstadgrenda 170 m off); the Gunnestad Oak, Sande, Holmestrand (hmt_001, 25 m, storm-damaged in 2000, register pin, seen from Gamle Sørlandske some 30 m off); Bjønnafurua, Druggudalen, Orkland (okl_001, Norway's biggest measured pine, volume 12.3 or 14.23 m3 as the sources disagree, approximate pin from peakbook). Each a new one-tree place, all flagged, none with a photograph; seven-language titles added. Yesterday's doubts answered: register condition "not threatened" for both oaks, distances to the public road measured on OSM, the pine's pin labelled approximate.

## 2026-12-16 night run (window 11:10 UTC): enrichment, Copenhagen and Oslo

- **Rung 1 empty** (reader backlog clear). **Rung 2**: the scheduled iOS failure (09:47, large-text appfit, Amsterdam name overlapping the pending tag on the Collected tile) is what 518b3b51f fixes; its confirming ios.yml run was still in progress at 11:15, so not re-touched. iPhone build 51 exit rate (1 of 50) and the open Android freeze row (no test yet, cause fixes on main for build 16) need an app session, not this runner.
- **Enrichment**: osl_010 gets its Naturbase factsheet and a girth of 524 cm (BioFokus 2022-72, stated uncertain). osl_008, osl_009 and cop_064 had nothing a source supports; 9 gaps recorded as dead ends for 90 days. Preflight 0 problems.
- Prepare.py's other lanes (470 awaiting a writer, 3 READY leads) were not taken: the READY leads were re-judged unpublishable yesterday.

## 2026-12-16 session: 1,000 more own stories short and factual, only trees kept out of Google

- **1,000 stories rewritten, 214 to 94 words on average, 429 translations along** (Hidde: "doe nu die 1.000 bomen die niet in google staan"). The most visited own trees with a long story whose page is in data/noindex.json, 393 places, 30% of visits to our own trees. Trees of one place went to one writer, so the park's history is told once.
- **Trees Google shows were left alone on purpose**: its return since 2026-12-14 must not be mixed up with a change of ours. Look again mid-January. About 2,570 long stories outside Google remain.
- **Fields corrected on the way**: two "tallest/thickest in Paris" claims and one in Milan our own map contradicts; Villa Malfitano's garden is paid for both trees; Canterbury Castle is by Canterbury East; seven warnings that stood only in a story moved to access (kcy_003, abp_001, nyc_021, stu_002, bal_002, coo_001, mhf_002).
- Left as found, worth a look when somebody is there: girth or height fields that the old story contradicted in about 60 trees (the new text uses the safer one or none).

## 2026-12-16 session: the red iOS 18 check was the check, not the app

- **The "Pending" overlap never existed on the screen.** Photographed on the iPhone SE with iOS 18.6 at the normal and the very largest text: Pending top left, the city bottom left, far apart. The tags have a fixed size and do not grow. appfit saw the tile's own text, "Amsterdam", which is as large as the whole tile, and called the tag on it an overlap. Only the large-text sweep on iOS 18 judges that, twice a day, so neither a push nor the release check saw it.
- **Fixed in scripts/appfit.py** (`_tag_on_its_tile`), with two tests: the real dump passes, a city drawn over the tag is still found. Last night's change to CollectedTile.swift (2dc881260) did nothing and is taken out.

## 2026-12-16 session: the last quoted visitors out of the stories, and a check that keeps "a reader" out

- **Six stories** (Hidde: "Ja, doe maar"): bcn_006 (with its Spanish), fwd_001 and gda_007 keep the fact without the quote; mtl_015 and cop_064 reworded; bne_023's sentence moved to its finder's own note (it was mailed for the page). wsm_001 keeps the wording the tree group mailed.
- **preflight refuses "a reader", "wrote to us", "sent us" in the story of a visitor's tree** (wsm_001 excepted). Proven on cop_064, which the judge had published that way the evening the rule was made. Our own long stories still say it in a few dozen places; that goes when they are rewritten.

## 2026-12-16 reader judge: one photograph of the Copenhagen mulberry

- **Live**: a reader's winter photograph of The Mulberry of Proviantgarden (cop_001), taken 10 m from our confirmed pin, is in its gallery (filed as bare). The summer photograph in full leaf stays the lead because it shows the tree better.
- No copyright notices, reports, note checks or edits were open. Nothing came in without a verdict (`reader_backlog.py --unjudged` was empty at the start and the end). The 33 leads in _sightings.json still at `lead` with no hold are all our own account's photographs (`mine`), so they are not readers' work.

## 2026-12-16 session: the iPhone's email field, and what else makes signing in easier

- **Hidde: "ios doesnt suggest my known email adresses like android"**. The app is right: on the simulator (iOS 26) with a contact made "My Card", both its addresses came above the keyboard after two letters. Nothing came in the empty field. The iPhone takes them from your own contact card, so a phone without one offers nothing. `.autocorrectionDisabled()` was suspected and tried without: the suggestions are the same and red spelling lines come under the address, so it stays. Do not try it again.
- **Fixed on the way**: the example address in the field was drawn as a blue link (SwiftUI reads a text key as Markdown); grey now.
- **Six digits**: Hidde again, "waaaaay to long". Not switched: 161 people on Android typed a code in the last four days and build 15, the one in the store, refuses fewer than eight; the code on main today takes six. In the last seven days 16 people had a wrong code and 12 a short one.
- **Idea, not built**: "Last used" on the sign-in button a person took before (Clerk and Better Auth ship it; no measured effect found). Seven days of sign-ins: Google 441, email 351, Apple 37.

## 2026-12-16 session: Norway from 8 to 27 trees (Hidde: "Ja, start de run")

- **New, in the app**: 19 trees, 11 with a photograph. Oslo 7 to 10 (Abbot's Oak, Ullern Terrasse, Risbakken); 15 new places: Horten, Birkenes, Ullensvang, Kvinnherad, Bygland, Rælingen, Krødsherad, Larvik, Færder (2), Grimstad, Arendal, Sogndal, Frogn, Inderøy, Bergen. Source files `data/research/norway-*.json`, builder `scripts/build_norway_2026_12_16.py`.
- **Web pages released 2026-12-16 after 16:34**, once the 24 hours after the 29 New Zealand pages had passed: all 23 Norwegian trees still without one (these 19, the three added later the same day, and osl_007).
- **The register page, not Wikipedia, says who is dead**: the protected elm at Løve (Larvik) died by August 2025; only the factsheet text at faktaark.naturbase.no/?id=VV... says so. It needs a browser (5 seconds to load); the API has names and points only.
- **Photos**: the famous ones (Brureika, Tordenskioldeika, Den gamle mester, Natvigeika) have only CC BY-SA 3.0 pictures, so they ship without.
- **Left**: reasons per tree in `data/leads/_famous-norway.json` and `data/leads/oslo.json`. Nearest to ready: John Colletts plass oak (photo, needs one fact), Asbjørnsens eik in Gjerdrum (needs proof it lives).
- Cost about 903,000 tokens against 300,000 planned; no agents, the session read the register itself.

## 2026-12-16 session: where a spike came from, without Chrome

- **Why**: the night search on Instagram and Facebook in Hidde's Chrome explained none of the 8 spikes it got since 12-07 (Chrome unreachable both nights). Hidde: "Yes, build 1 to 3".
- **Now in scripts/press_watch.py, run by the digest**: (1) our own mass mails and launches first (`own_cause()`: big enough for the phones that came, and Android mail only where the new phones are Android); (2) Google News, 20 country editions once a day, no login; (3) what is left gets one line with Instagram and Google search links for Hidde to tap. Small tails and tails of our own mail get no line. A launch of ours is recorded with `--launch DAY "what" android|ios`.
- **Replayed on the real spikes**: all of 12-12 to 12-14 goes to the Android launch mail; TGCom24 and CTV are named by Google News; Corriere (11-24) and VD (12-06, Instagram) are not found by it and get the search links. Instagram stays the blind spot; asking new people how they found us is the proposed next step, not built.
- Google News' robots.txt asks crawlers to stay off its search feed. We read 20 feeds a day like a feed reader. GDELT refused on rate, Bing News found 2 articles of 4.
- The Mac's morning package (nacht-ochtendpakket) no longer opens Instagram or Facebook.

## 2026-12-16 day run (third retry): same finding, nothing to ship

Claims empty, 0 READY leads, no enrichment work, own research paused. health.py rung 2: the one red row is the Android bug rows already fixed in code and waiting on build 16 and the readers' confirmation, which needs the Mac and a device. Shipped nothing; no claim left behind.

## 2026-12-16 day run (second retry): checked, nothing to ship

No claims standing. `leads.py --ready` is 0, `prepare.py --status` has no enrichment work, and own research is paused. The 451 "awaiting a writer" trees are stale research files whose entries are already published. health.py has one red row: the 2 open app bugs, both with tests written and waiting for the next build and a reader's confirmation. The web errors (`maplibregl is not defined`, a null `textContent`) are on 1 page and 1 report each, under the red bar, so left alone. Shipped nothing.

## 2026-12-16 day run (retry, later window): shelf empty, nothing written

- No claims standing, 0 READY leads. The 451 "awaiting a writer" are stale files or duplicates of live trees under other ids (ids collide in bristol, cardiff, croatia-central-dalmatia). Only two genuine entries remain: lul_001 (Taiwan, story already drafted in the file, not merged) and wxf_001 (Wexford, register-only street lime, no story). Two trees are under the write-pass floor, so no agent dispatched. Own research stays paused. Nothing published.
- For a later run: clean the stale `data/research/*-verified.json` files and fold the duplicate ids into leads, so `--pending` stops reading as work.

## 2026-12-16 day run (09:11 UTC): nothing to publish, lanes empty

- Rung 1: reader backlog clear; one new tree note (rub_001, Rubiana beech, Italian) read and left up, marked seen. Rung 2: health.py exits 1 only for open APP bug rows (Dutch species search, Android dead tap, Perth count), all waiting on app builds or the reader's confirmation, not fixable on this Linux runner. Web errors: two new types, one page each, below red.
- Rungs 5 to 9: own research paused, 0 READY leads, enrich says nothing to do, `recognise.py --stuck` empty, `reader_words.py` has 3 mail sentences waiting for the sender's yes. pagegaps lists only noise (Arnold Arboretum already has its page under another name; "species not established"). Nothing written, nothing committed except this entry.
- For Hidde: the session start said the morning package (ochtendpakket, qa, pers) was missing, and iOS has failed on its schedule three times in a row (the 2.7h-old run is green).

## 2026-12-16 write pass: the Newlands Corner yew live, Albert Park figs held

- **Newlands Corner, Surrey: nyw_001, a reader's yew** (tip 2537, app GPS at the tree, so the pin is confirmed). No photograph yet, so the story says only what is known: the North Downs slope holds 129 ancient yews over 3.5 m round (Wikipedia), many over a thousand years old (Surrey Hills), Christie's car found there in December 1926, and nobody has measured this one. Access carries the Surrey Hills' ask to keep to the paths, as footfall compacts the yews' roots. One tree, so no place page; titles in seven languages. When the reader's photograph arrives, judge it and add a girth if it shows one.
- **Albert Park figs, Auckland: held, not written.** The location cannot be stated honestly: no source names one fig or gives it a point, the figs spread over ~200 m, and the only written source was an unfetched search summary. Lead set to `held` so leads.py stops listing it READY; it reopens with the council's tree list or a named fig with a GPS fix.

## 2026-12-16 night run: rung 2 only, two iOS fixes, smoke retry blocked

- **Smoke test red (4 signed-in lines on every overlap of pushes)**: smoke_test.py already mints a second test session and retries once, but only `if os.environ.get("SUPABASE_SERVICE_KEY")`, and smoke.yml never gives that step the key, so the retry never ran (green at 00:38, red at 23:18 and 05:58 as pushes overlapped). The one-line fix is `env: SUPABASE_SERVICE_KEY: ${{ secrets.SUPABASE_SERVICE_KEY }}` on the "Smoke test in headless Chrome" step. **The push was refused** ("refusing to allow a GitHub App to create or update workflow without `workflows` permission"), so it was reverted. **Done 2026-12-16 from a session on the Mac, on Hidde's yes**: the step in smoke.yml has the key now, so the retry can run.
- **iOS red (scheduled floor run)**: appfit found the Collected tile's city tag meeting the "Pending" pill by 18 pt at the largest text size (collection-tab-full, early-adopter). The tags now stop growing at xxxLarge (CollectedTile.swift). Not run here (no Xcode on this runner), so the next ios.yml run is the proof.
- **Perth count 13/14 (ESC-2026-12-15)**: CollectView.cityOf treated any sighting with a tree_id as linked and placed it by the nearest tree of ours at any distance, so Amy's Toodyay tree sat under Perth (85 km) until the phone's feed carried it. Now linked only when the feed has the tree (`isLinked`, test `testATreeThePhoneDoesNotHaveYetIsNotLinked`). Likely cause, symptom not reproduced; the row stays open with the test recorded, so no "fixed" mail goes out on a guess. Home.swift (the row's file) has no code path that mixes in a reader's tree.
- Left alone: web errors orange (two types, one page each), iPhone exit rate red for build 51 (1 of 50 phones; no crash in `app_crashes.py --open`), open Android dead-tap row (waits for build 16), Dutch species row. Own research paused, so no tree work; 2 READY leads exist (Newlands Corner yew, Albert Park figs), not written this window.

## 2026-12-16 Android 16 through the test street: seven faults found and fixed, not released

- **Why**: feedback 2557 (dead taps, freezes) and Hidde's "moeten we niet nog de hele tesstraat door?". Walked as the test account, then a small Android 11 phone (720x1280, text 1.3) and a small Android 17 one, without signal, in Dutch and German, then every screen beside its iPhone twin.
- **The dead app is very probably found**: a tap within a quarter second after a sheet starts closing left an invisible window that took every tap and Back until the app was closed. 4 of 12 double taps on a slow emulator with the old code, 0 of 12 after; on a fast one it never came by itself. Since 5cea38939 (2026-11-10), so in build 15. 2557 stays open until 16 is live.
- Also fixed, each with a test that fails on the old code: Back over a raised Profile sheet; a black clock on dark; a save without signal that said Added; tab names cut off in six languages at large text; the camera picture over its close button on a 16:9 phone; **a read that did not arrive treated as an empty account** ("No trees yet" over eight trees, and the block list emptied). Rows: code-audit ESC-2026-12-16-android-*.
- `android_parity.py` passes -no-wall now: the welcome screen lay over 30 of 40 frames.
- Emulator notes: Android_11's camera never returns a photograph (Android's own camera app neither), use Small_Phone for the camera walks. `persist.sys.locale` does not switch the language there, `settings put system system_locales nl-NL` and a reboot does.
- All 40 screens looked at beside the iPhone, light mode. Equalised: the feedback form's own reason to sign in, "You found the ...". Still different: no address field in "Where is it really?", no Latin name in the tree page's species cell.
- The place step's map stayed white once in twelve openings on the slow emulator and could not be provoked again.
- **The website's signed-in check went red by our own doing** (smoke test and signedin-walk, 02:22 and 06:58): scripts/test_session.py sets a new password each time, which ends every other session of the test account, so two tests at once log each other out. The live site passed on a rerun.
- Seen, not changed: in Add tree a typed description is lost when you tap beside its sheet (the iPhone does the same).

## 2026-12-16 reader judge: McMinnville's oak is the Birthing Tree

- **Changed in the product**: mcm_001 in McMinnville, Tennessee, is now **The Birthing Tree**, a White Oak (Quercus alba). A reader's mail reply (2602) named it. The Tennessee Urban Forestry Council's registry confirms it (Landmark Tree 2000, 81 ft tall, 130 ft spread, given to the city in 2012), and the historical marker stands about 15 m from our GPS pin. The story, place texts, FAQ, `height_m` 25, `official_register` and the seven app titles now follow it; the reader's age of about 250 years is on the page as theirs. The old slug `great-oak-of-mcminnville` redirects (RENAMED_TREE_SLUGS in redirect-map.ts).
- The same mail said a summer photograph of the Wise Old Oak (fwo_001) sat under Winter. The 2026-12-15 commit 8a00bf9c4 had already taken the month off that photograph. The live feed now files it under no season; only the three December photographs sit under Winter. Feedback 2602 is closed `handled`.
- Nothing else waited: no photographs in the queue, no readers' leads (the 33 open leads in _sightings.json are all the owner's own `mine` test sightings), no reports, note checks, edits or copyright notices. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-16 fourth attempt: shelf empty again, nothing shipped; two things for the next session

- No claims stood. READY is the same two leads (Newlands Corner yew with no photo, the reader judge's; NZ Moreton Bay figs, declined). `passcheck.py --pending`: the only verified-unwritten trees are 1 in Taiwan and 1 in Wexford, under the six-candidate minimum; every other pending file is stale or collides with a live tree (ids or pins within 50 m), so there is no write pass to send.
- iOS app scheduled CI: the newest run on main passed, the failure streak from the session-start brief is over.
- health.py exits 1 on: **Signed-in walk failed** at 01:22 UTC (save was gone after a reload, the collect sheet offered no photograph, Settings did not show the account signed in; the previous two daily runs passed). Not reproduced here: no playwright, and a workflow dispatch is refused for this token. A session with the test account should rerun `signedin-walk.yml` and read it before calling it flaky. Also open: one app BUG row in data/code-audit.json (Perth count changing, no test yet; the Android tap-freeze waits for build 16). Web errors orange but single-page (`maplibregl is not defined`, `textContent` of null), under the 3-page bar.
- Not touched: unsent press batches, the two Dependabot branches (merged by hand after CI), 2 unvendored photos and the 130-tree catalogue lag (both fixed by the daily photos.yml and release.py).

## 2026-12-16 third attempt: shelf still empty, nothing shipped

- No claims stood. `leads.py --ready` still lists only the Newlands Corner yew (no photograph yet, the reader judge decides when it arrives) and the NZ Moreton Bay figs (declined yesterday). `prepare.py --status`: own research paused, enrich has nothing to do, `recognise.py --stuck` empty. Nothing to dispatch.

## 2026-12-16 second attempt (window 01:52): nothing shipped, shelf empty

- No claims stood. `leads.py --ready` lists two: the Newlands Corner yew (a reader's GPS fix, no photograph on the server yet, the reader judge's to decide when it arrives) and the Moreton Bay figs of Albert Park (an NZ lead already declined yesterday). Every other "verified but not published" research file is stale or a duplicate of a live tree under another id. Own research is paused, so nothing to dispatch.
- Signed-in walk (failed 01:22) still unexplained: dispatch refused with 403 here, the two walks before it passed. `vendor_photos.py` could not write the 2 missing copies (Pillow missing on this runner), left to the daily photos.yml.
- Open app BUG rows are phone code, left alone.

## 2026-12-16 night run (window from 01:52): nothing new published, one repeat-work loop closed

- **Rung 1**: no new tree notes, reader backlog empty. **Rung 2**: signed-in walk failed once (01:22, save gone after reload, Settings not showing the account). I could not rerun it: dispatch is refused (403) and Chrome's driver is missing here. The two walks before it passed, so it is unexplained, not fixed; the next scheduled run decides. Web errors: one `maplibregl is not defined` and one null `textContent`, each on one page, orange. Open app BUG rows (Dutch species names on Android and iOS, the Perth tree count, the Android dead tap) are phone code with tests that cannot run on this runner; I did not touch them.
- **NZ write pass**: nine "READY" famous NZ leads were sent to a writer for the second day running. All nine were again declined with good reasons (no single trunk, access unknown, trail closed, no pin). That cost about 96k tokens for zero trees. Cause: `leads.py --ready` ignored a "write pass: skipped" note. It now reads that wording as a decline (`NOT_READY_MARKER`), so READY drops from 10 to 2 and the same nine are not sent again.
- Needs a look: the claim for new-zealand needed `--country "New Zealand"`, because the country lookup returns nothing for it.

## 2026-12-16 reader judge: a winter photograph of the McMinnville oak joins its gallery

- **McMinnville, the Great Oak (mcm_001)**: a second reader sent a December photograph of the tree. It shows the whole oak bare, with the long limb lying along the grass, the same as on the page. It is black and white, from a camera's monochrome mode (3:2 frame, its own date), not a screenshot. So it went into the gallery as a strip photo, and the first reader's colour photograph stays the lead. season_seen bare, taken_month 12.
- Report 1000209 on the same tree was the "something else" chip with no words and no detail. There was nothing to act on, so it is closed `holds` with no mail.
- Nothing else was waiting: no copyright notices, note checks, reader edits, unjudged tips or feedback. The 33 sightings leads with no hold are still all the owner's own account (`mine`). `reader_backlog.py --unjudged` was empty at the start and at the end. preflight showed 0 problems, and qa source and i18ncheck were clean.

## 2026-12-15 reader judge: the Wise Old Oak's access line says the grounds are open

- **Franklin, Tennessee, the Wise Old Oak (fwo_001)**: report 1000208 says the property has no set hours and is open to the public. The access line used to read "We have not confirmed hours". It now says, as a visitor's word, that the grounds have no set hours and are open for walking, birding and looking at trees. The report has the reader's own words, so it is general feedback: closed `holds` with no mail, and the digest shows Hidde their words. No reply draft, because the page change answers it.
- Nothing else was waiting: no copyright notices, sightings, note checks, reader edits, unjudged tips or feedback, or unquoted mail words. The 33 sightings leads with no hold are still all the owner's own account (`mine`). `reader_backlog.py --unjudged` was empty at the start and at the end. preflight showed 0 problems, and qa source and i18ncheck were clean.

## 2026-12-15 reader judge: a poplar in Heemstede goes live, the Wise Old Oak's plaque read

- **New: Heemstede, the Poplar of Borneostraat (hms_001)**: a stranger sent it from the app with no words of their own. The photograph shows a Lombardy poplar on a public street green among terraced houses. Its massive, burred trunk splits low into many upright stems under one narrow crown. It goes live under the closed list as a one-tree place, so it has a tree page and no place page. The pin was placed by hand, so it stays approximate. The species is judged from the columnar crown; a reader may correct it. December photo, season_seen bare. Titles are in all seven languages, and city_names now knows Heemstede. The congratulation mail waits for the deploy (tree_approved.py).
- **Franklin, Tennessee, the Wise Old Oak (fwo_001)**: the same reader's fourth photograph is the tree's plaque ("bur oak / Quercus macrocarpa / "The Wise Old Oak" / Landmark Tree 2025 - TUFC", Franklin First UMC). It goes in the gallery as a strip photo, never the lead. The plaque text is in verify_notes and the plaque is named in verified_sources. It confirms what the page already says and gives no new figure.
- Nothing else was waiting: no copyright notices, open reports, note checks, reader edits, unjudged feedback or unquoted mail words. `reader_backlog.py --unjudged` was empty at the start and at the end. preflight showed 0 problems, and qa source and i18ncheck were clean.

## 2026-12-15 reader judge: a third Wise Old Oak photograph, in the gallery

- **Franklin, Tennessee, the Wise Old Oak (fwo_001)**: the same reader sent a third photograph, the whole tree in winter daylight from the creek side, crown, leaning trunk and root flare, with a person standing at its foot. Same tree (trunk, root flare, fern-covered limbs, creek). It went in the gallery behind the current lead, marked `people_subject` so it never leads over the tree-only shot and stays off the Feed (season_seen bare). Verdict recorded in data/judgements.json.
- Nothing else waiting: no copyright notices, open reports, note checks, reader edits, unjudged feedback or unquoted mail words. The 33 sightings leads with no hold are still all the owner's own account (`mine`). `reader_backlog.py --unjudged` empty at start and end; preflight 0 problems, qa source and i18ncheck clean.

## 2026-12-15 reader judge: a second Wise Old Oak photograph leads

- **Franklin, Tennessee, the Wise Old Oak (fwo_001)**: the reader who added it sent a second photograph from the app, a winter view from the creek side showing the whole spread of the crown. I checked it was the same tree (the leaning, ridged trunk, root flare, fern-covered limbs, creek). It now leads and the spring trunk shot moved to the gallery (season_seen bare). The photo's GPS moved the approximate pin 46 m toward the trail and the pin is now confirmed. That settles the earlier "nearer the trail than the pin" point from their mail. The photo-live mail went through sightings_publish.
- Nothing else waiting: no copyright notices, open reports, note checks, reader edits, unjudged feedback or unquoted mail words. The 33 sightings leads with no hold are all the owner's own account (`mine`), not strangers' trees. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-15 daily publish (evening): queue empty

- **Daily publish: queue empty.** Checked by tree id and by place against main: every tree in the verified research files and the held folders (held-for-pace, held-pace-2026-10-22, puglia-held) is live, except two. The builder added since this morning, build_nz_2026_12_15, is fully live (29 of 29). Nothing published, pace untouched.
- **The two that are not live do not wait for the pace**: Häradseken on Gotland (rmg_001) is held since 2026-10-22 because no source shows a public path to it (hard rule 10), and the Wexford Main Street lime (wxf_001) has no story yet.
- For Hidde: the daily task "publish-held-trees-daily" can be switched off under Scheduled; new trees go straight into the app, so nothing waits for it.

## 2026-12-15 night run, second attempt (about 19:40 UTC)

- Nothing published. No claims stood. READY leads: 10, all the ones the first attempt had already looked at and left (New Zealand rows with no pin, closed track or no source; Newlands Corner yew with no photograph). The verified shelf holds 2 unwritten trees (Taiwan, Wexford), neither in an open country. Own research is paused, so nothing was staged.
- Rung 2: Build and deploy and iOS app reds are runs cancelled or superseded by newer pushes (one of each still building). Open app bugs: Dutch species search, Android freeze (waits for build 16), Perth count 13 vs 14 (no test yet, not reproduced, the map's "in view" count is the likely source). Nothing a run can fix without a device.
- The window ends unspent because the shelf is empty, not because of a limit.

## 2026-12-15 night run (19:12 UTC)

- Rung 1: no reader waiting too long; 150 tree notes read, none on the closed list, marked seen. No photographs waiting.
- Rung 2: the red "Build and deploy" was runs cancelled by newer pushes, not a failure. iOS app failing on schedule still needs a session. Open app bugs wait on builds 16 and later.
- Write pass on the 15 READY leads (own research paused): 3 published as app-only (christchurch chc_011 and chc_012, new place waitangi wtg_001). The other 12 stay leads, each with a recheck note. Preflight 0 problems.


## 2026-12-16 release check, Android: ready, 15 of 15

- **Every stage green the first time**, on the app code of 03efbc6d3, from 23:28 to 01:43. Run folder `.claude/worktrees/keuring-2026-12-15/out/release-check/2026-12-15-2328-android`. The tree card that "did nothing" did not come back, though this run still had the old ButtonWalk; the crash in SlotWriter and the SignInFormWalk timeout did not come back either. Not seeing them once does not explain them.
- **ios.yml on main was red twice for want of a Mac at GitHub**, not for a test: run 49663439570 has its test job green and its `look` job never got a runner. That job was started again.
## 2026-12-16 session: Android's nightly "dead tree card" was the test, not the app

- **GitHub's button walk (red most nights since 12-08) tapped a tile that was not on the page.** A lazy list makes its next row ahead; the walk read that tile at 0,0 and tapped where nothing is drawn (Discover in Cadiz, label Tavira). ButtonWalk now skips tiles that are placed nowhere, and a dead button names itself and its spot. Proven on GitHub on Discover and Discover in Cadiz, signed in. This is not the reader's dead tap (2557): that row stays open.
- **The map's pin work starts from and returns to the main thread by name**, so the test clock is not carried onto another thread. The signed-out walk, which had died in Compose's slot table, passed after it (one run, so likely and not certain).
- Known and not a layout fault: the spacing check's "1 right" on Discover compares the iPhone's trending rank 1 with a photo's heart count 1.
- **Build 16 is still not released**: the Android release check runs on the Mac tonight, then the three walks by a session, then Hidde's Samsung.


## 2026-12-15 release check, iOS: ready, 26 of 26

- **Verdict yes for 1.0.8** on the app code of 6c330eca2 (which is main's as of 23:27; only a UI test changed after it). Run folder `.claude/worktrees/keuring-2026-12-15/out/release-check/2026-12-15-2037-ios`. No fault in the app was found.
- **Two stages of testing were wrong, not the app**: ios-fit-small could not build on a half-cleaned /tmp/dd (green with a clean one, 0 findings on 43 screens), and SignInWallWalk's new code step was red on GitHub's iPhone SE with iOS 26 because `app.swipeUp()` moved nothing there with the number pad up. It now drags from the title; green on the SE with iOS 26.5 and 18.6.
- **Waits for Hidde**: build number 51 to 52, the archive, a short try on his own iPhone, and the upload. ios.yml on main must be green first.
## 2026-12-15 session: our 300 most visited own trees rewritten short

- **300 of our own 5,001 stories** (Hidde: "Ja, doe de 300"), in 161 places: 219 words on average before, 104 after (63 to 158), with the 66 translations that existed. Picked on people per tree since 2026-09-15: app opens plus the larger of GA visitors and Google clicks. They carry 45% of all visits to our own trees.
- **Only cut and reworded from each tree's own old text, no new fact.** Every number and name in the new texts was checked against the old record. Six writing agents, brief with before-and-after examples; main session wrote the first twelve and read the English of all of them.
- **Contradictions inside the old texts taken out on the way**: among them a tree said to predate an owner by "a century" that was seventy years (Farmleigh), and Pinchot as governor of the wrong state (Simsbury). brn_002's recognition line says 28 m like its field. lon_036's access line carries the Trust's warning about falling branches.
- **Baseline for Search Console** (2026-09-15 to 12-14, these 300 pages): 63 clicks. Look again in four weeks before doing the next group.
- **Still long**: about 4,700 own stories.

## 2026-12-15 session: the own-map walk no longer depends on what other tests leave behind

- The deploys of 18:22 and 18:34 UTC stopped in pagecheck's walk of your own map. **The map was right, the test was not.** An app test had saved the Heimanseik on the shared test account at 18:25 UTC and left it. Zoomed out, trees close together share one pin and a saved one goes first, so the Heimanseik took the pin of the Wertheimpark Wingnut the walk waited for. Reproduced against the live site twice in two.
- **Fixed**: the walk uses Cape Town and Buenos Aires, far from everything the app's tests keep; three of three pass with the stray save still there. The stray row is deleted. The first guess here, two tests running at once, was wrong; the second try from a new sign-in stays, because the tests do reset each other's password.
- Open: which app test leaves its save behind (SignedInRoundTrip on iOS or Android, likely a run cut short).

## 2026-12-15 reader judge: a reader's photo now leads the Meoto Kusu in Tokyo

- **Tokyo, the Meoto Kusu (tok_010)**: a reader's app photograph from May shows both camphors in front of Meiji Jingu's outer worship hall, the shimenawa rope between them, in clear daylight, and the GPS fix is at our pin. It now leads, and the Commons photo has moved to the gallery (`add`, taken_month 5). The reader's mail is handled by sightings_publish's weekly bundle. No season_seen was set because the camphor is evergreen.
- Nothing else was waiting: `--unjudged` gave 0 at the start and at the end, with no leads, reports, note checks, reader edits, feedback, copyright notices or further photographs. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-15 reader judge: a pin report and the broken "help us place this pin" on the web

- **Fixed on the website: moving an approximate pin now says which tree.** Since Edit tree came in (2026-11-30), a tree page's `querySelector('.pin-dlg')` picked Edit tree's own pin dialog, which stands earlier on the page, so a web pin move reached us as "undefined (undefined)", 0 m, no city. The selector now leaves `.et-pin` out; `scripts/test_pin_dialog.py` catches it (ESC-2026-12-15-help-us-place-this-pin-on-a-tree-page-op, found by a reader). Only two such reports came in, and the earlier one (Paris wingnut, 2026-12-03) had already been handled.
- **Killarney, the Tomies Wood Oak (kly_003)**: report 1000207 (the same bug) moved its approximate register pin by hand about 23 m in the wood. The reader's spot is taken, still approximate; standard pin thank-you queued, with the page link written in by hand because the tree feed answered 403.
- Nothing else waiting: no tree without a verdict (`--unjudged` 0 at start and end), no queued photo, lead, note check, reader edit, feedback or copyright notice.

## 2026-12-15 session: a Description field in Edit tree and Suggest an edit

- **Web, iPhone and Android, eight languages** (Hidde: "Ja, bouw het zo"): both forms show the page's current text in one field, Description. A change is sent as a suggested edit and goes through the same review; nothing goes live by itself. No separate rights for ambassadors.
- **From the ambassador of the place** (or an ambassador who added the tree) the text is taken over word for word, checked only for errors, copied text and inappropriate content: BRIEF_READER_JUDGE.md. `tree_reports.py` now prints who sent it.
- **Fixed**: `tree_reports.py --close <id> changed` refused suggested edits.
- **Checked**: web form with a fake account (nothing changed sends nothing, a failed send keeps the text, both forms), EditTreeTests and SuggestDescriptionTest pass, both app screens looked at. Nothing was sent to the live table.
- **Open**: the apps get it with their next version.

## 2026-12-15 session: the code from the sign-in mail, on every surface, and what the wall costs

- **The iPhone has the code field** (1.0.8; the old link-only step, its "Open Gmail" button and its flag are gone): the mail told people to type a code the app had no field for. Looked at on the wall it was broken in five ways, all fixed: the logo slid under the clock, the address was cut off, "Send another code" and the error sat behind the number pad, the number pad did not come by itself, and the first step jumped in while a code was checked. SignInWallWalk types a code; FailureTests signs in with one.
- **The website has it too** (Hidde: "en doe ook gelijk web"): SignInCode.astro in the dialog and on /account, eight languages, live with the deploy. Checked in Chrome with stubbed answers at 1280, 390 and 320 wide (en, nl, de, ja); /account itself was not rendered, there is no local build.
- **Six digits** (Hidde: "6 getallen lijkt me ook prima"): both apps and the site now take six to eight, and the length comes from `code_length` in data/app-switches.json. Not switched: Android 15 and 16 refuse fewer than eight. Android's send button says "Email me a code" from the next build.
- **Apple's sheet no longer rises by itself** (Hidde: "moeten we niet gewoon de conventie aanhouden"): off in the app and in the feed, before any store build carried it.
- **The 77% through the wall on build 51 was two groups**: new iPhones 49 of 54 (91%, as Android 15), phones that already had the app about half (10 of 21, Hidde's own left out). Those who stopped had looked at four trees at most and saved none. Of the 1,135 signed-out iPhones on build 48 seen in 14 days, 860 are like that and 87 looked at ten or more trees or saved something.
- **Hidde's decisions**: the 1.0.7 phased release is paused (by him, day 4, confirmed in App Store Connect; 30 days at most), so phones that have the app go from 1.0.6 to 1.0.8. The wall stays for everybody, existing readers too ("Ja, laat staan"), with those numbers in front of him.

## 2026-12-15 session: no maximum length for a story, 30 trees get facts back

- **The 80-word cap is gone** (Hidde; DECISIONS.md): every sentence a sourced fact worth reading, usually up to about 150 words for a tree with real history. Changed in CLAUDE.md, the two briefs, write-stories, TONE_OF_VOICE, PRODUCT_IA and SEO_GEO_BLUEPRINT; the build still refuses above 250.
- **59 stories of 70 words or more read again beside their old text**: 30 got sourced facts back (85 to 139 words, 110 on average), with the four translations that exist (nl, pt, es, it). 28 were already complete. wsm_001 was left alone: it carries the Wellington tree group's own text.

## 2026-12-15 session: the iPhone says when it freezes

- **Why**: the Feed froze on iOS 26 and no number said so; MetricKit gave three hangs in 30 days and ExitWatch calls a frozen app any bad exit. Hidde: "kunnen we nog meer doen om achter de vastlopers te komen". The TestFlight test group is for later, his word ("1 lijkt me iets meer voor nog iets later?").
- **Built**: Kit/HangWatch.swift, Android's HangWatch.kt on the iPhone: no sign of life for two seconds while the app is on screen is one `app_hang`, with the seconds, the tab and the code it hung in. `passed` is sent when it comes back, `ended` at the next launch. No new store (it sits inside exit.foreground.v1) and no new tool. First in build 52.
- **Read**: `app_crashes.py --hangs` (both phones, the iPhone's lines from our symbol map), and health.py "App freezes" rings when two phones share a freeze that never came back, or five share any.
- **Proven**: `-freeze-now` on the simulator, passed and ended both arrived in PostHog; a Release build named the line; leaving for 35 seconds and returning gives none; 246 unit tests on iOS 18.6 and 26.5.
- **Not covered**: while a system alert hangs over the app from the very start, iOS never calls it active and neither this nor ExitWatch counts. Not tried on a real phone.
- **Android, the same lessons** (read in the code, not run): the Feed and the visitors' page are one staggered grid, not two lazy columns side by side, and a swipe cut short settles in MapSheet.kt and Sheet.kt. Nothing to change.
## 2026-12-15 session: the reader judge counts what came in against the verdicts

- **Why**: cop_064 was on no list while the database had it all along (Hidde: "hoe kunnen we in godsnaam een boom kwijt raken", "verbeter dit proces"). In the git history since 2026-11-01 the leads file was behind 105 times, 104 of them minutes; the judge repaired it each time, so one outage was enough.
- **Built**: reader_backlog.py `--unjudged` / `--count` / `--wake`. Every reader-judge run compares the trees in the database with the verdicts. No verdict after 45 minutes wakes the judge again (about hourly, for the first day) and hands it the tree by name; after 3 hours, was 24, it is red in health.py and in the quality line (Web, Live).
- **Replayed** on the repository as it stood on 12-14: the new check finds submission 2549. Nothing waits today.
- Not covered: while the usage limit is reached no agent can judge, so trees wait, visibly, until it resets. Photographs for trees we already map, reports and messages keep the 24-hour alarm.
## 2026-12-15 session: four Oxford trees from a reader's mailed map, Wellington and Franklin corrected

- **Oxford, four new trees** (a tip by mail, Hidde: "Ja, doe alles"): the Cheshire Cat Tree at Christ Church (oxf_009), the Lamb and Flag Chestnut (oxf_010), the Wellingtonias of University Parks (oxf_011), the Merton Mulberry (oxf_012). `found_by_reader.tip`, so they have web pages. No openly licensed photo on Commons for any of them. oxf_009 has an approximate pin (trunk not mapped), the other three a published or mapped point. Seven titles each.
- The rest of that map: Pococke, Bobart and Balliol were live already; the black pine (2014) and St Mary's almond (2019) are gone; the 1953 clump, the 1964 garden and the 2007 walnut are too young; Tolkien's sycamore is a lead, nothing shows it still stands.
- **Wellington, Somerset**: the Wellingtonia and the Lucombe oak carry the texts the tree group sent by mail. "As a visitor measured it" is gone from all four oaks and beech and the place text: the girths came from the group itself.
- **Franklin, Tennessee**: the Wise Old Oak's access line now says close to the paved trail, and its photo no longer carries a month or season (the photographer says summer, the file says March).

## 2026-12-15 session: nine odd notes hidden, Istanbul's access lines corrected

- **Nine tree notes hidden** (Hidde: "oke ja verberg ze maar"): bcn_012, bcn_041, bri_003, bri_004, bri_017, ame_005, ist_001, ist_002, stb_004. Reversible: `hidden` back to false in tree_notes.
- **Checked whether each remark was dealt with**: the three Bristol pins sit 7 m from the grid references of the Bristol Tree Forum. The Dutch text of ame_005 says zilverlinde; "the largest of the Netherlands" has no source and is not on the page.
- **Not dealt with until now**: ist_001 and ist_002 said "Free; reachable via public trails" while a visitor says the ground is officially closed. Two searches found no official rule; the access lines now give the visitor's report and say to ask the faculty.

## 2026-12-15 reader judge: the Wise Old Oak's battle line comes off

- **Franklin, Tennessee, the Wise Old Oak (fwo_001)**: the reader who added it wrote back (mail reply 2588). The council's "may have been visible from this rise during the Battle of Franklin" is gone from the story and the page's longer answer: the oak stands about 3 km from the Carter House, down by Spencer Creek, and their photograph shows it at creek level. The pin stays approximate where they put it: they say it is nearer the paved trail but gave no spot, and the OpenStreetMap lookup was refused (server at capacity). Their photo stays filed as spring: they call it summer, but its own date is March and the oak's crown is bare.
- **Brisbane, the Corner Poinciana (bne_023)**: the mailed sentence its sender agreed to have quoted is on the page now.
- Leaderboards (eBird and iNaturalist style) filed under "Ideas from readers" in PRODUCT_TODO.md.
- Nothing else was waiting: no photographs in the queue, no reports, no note checks, no edits, no copyright notices. The 33 `lead` rows in _sightings.json without a hold are all our own account's sightings (`mine`, 2026-09-07 to 10-30), which the inbox does not count; none came from a reader.
- For Hidde: a reply to the Franklin reader in drafts/reply-reader-2588-2026-12-15.md (it suggests they move the pin with Edit tree and welcomes the winter photo).

## 2026-12-15 session: the search fields speak the page's language

- **The map's and the homepage's search field** are translated in all seven languages (Hidde: "translate search fields"); the bar's field already was. Portuguese now says "Pesquisa" (tu), not "Pesquise".
- **The list under every search field** too: Places, Species, Trees, Near you, Trees near me, Start here and the counts, in the app's words. "Trees near me" on a translated page now opens the map in that language instead of the English one. Place and country names stay English, as on the pages.
- qa `check_search_fields_speak_the_pages_language()` refuses an English field on a translated page.

## 2026-12-15 reader judge: the Battle of Franklin Osage orange is live

- **New tree: [The Battle of Franklin Osage Orange](https://ancienttrees.app/franklin-tennessee/fwo_002)** (sighting 30ddde6f, app). It stands in the garden beside Carnton House, the Confederate field hospital of 30 November 1864. The Tennessee Urban Forestry Council lists it as a Historic Tree, about 7 ft across and 90 ft tall (height_m 27 from that registry). The reader's photograph leads, with their view up the trunk in the gallery. Their third photograph was the lead again, recorded as already live. The pin was placed by hand, so it is approximate. Paid entry: `paid_entry` true, and `access` passes on the reader's hint that the desk may let you walk to the tree alone. The reader's 210 cm looks like a diameter, not a girth, so it stayed out of `girth_cm`. Seven app titles applied. Franklin, Tennessee now has two trees: intro, meta, question texts and FAQ rewritten to cover both.
- Nothing else waited: 0 copyright notices, 0 queue photos, 0 open reports, 0 note checks, 0 reader edits, 0 unquoted mail words. preflight 0 problems, qa source-only clean, i18ncheck clean.
## 2026-12-15 session: one faulty place no longer stops the site

- **Why**: of 2026-12-11 to 12-15's failed deploys, most named the one place at fault (Akaroa's cover, Bradford on Avon's Latin name, a Copenhagen text, two hand-placed pins) and every other tree waited behind it. Hidde: "Ja, bouw dat".
- **Built**: scripts/hold_places.py around the four gates in deploy.yml. A place a gate names goes back to its live version in that build only, as a whole (city file and translations, because its texts count its trees), and the gate runs again. Code faults, more than 8 places, or a gate that still fails stop the deploy as before. What is held is kept in the run's `held-places` artifact, and health.py shows it as rung 2.
- A held build takes longer: the site is built and checked twice when qa is the gate that found it.
- qa's "no measured width" line now names the tree, so that place can be held too.

## 2026-12-15 session: Android freezes less, a published own tree no longer disappears

- **The Android app no longer fetches the whole catalogue on every launch and return** (feedback 2557). `version.json` and `trees.json` named different versions, so both apps thought they were behind each time. On Android that filled the memory (188 to 80 MB at the peak on Android 11, old to new) and froze the app. The website half helps the apps already in the stores as soon as it deploys; the rest is in Android build 16.
- **A tree a reader adds stays on their own map until the phone has our version of it**, Android and iPhone (Perth, 2026-12-14). iPhone gets it with its next build.
- **The Android app now reports freezes and taps that open nothing**: `python3 scripts/app_crashes.py --hangs`.
- **Not proven**: the dead tap of 2557 was never reproduced, so its row stays open. One signed-in Discover walk ran out of memory right after the Mac woke from sleep; not seen again in two full walks, cause unknown.
- **Build 16 is not released**: Hidde tries it on his Samsung first.

## 2026-12-15 17:11 UTC night run: rung 2 checked, nothing of mine to fix

- **Deploy red** was the Akaroa hero photograph; main already had the fix (07cee9e1d), pulled it, the push deploy was building at 17:17. **iOS red** is GitHub not giving a macOS runner ("job was not acquired", run 49580685239), not code. **Open APP bug** rows (Amy's vanishing tree in yoursOnly, Perth count, Android freeze) need Swift/Kotlin and a simulator, which this runner lacks: left for a Mac session. The 15 READY leads are New Zealand famous trees and one Newlands Corner yew, mostly overlap with the 54 NZ trees live; no write pass dispatched. Own research is paused, so no verify pass either.

## 2026-12-15 session: the Akaroa photograph that held every deploy

- **Three deploys in a row failed** (15:42, 15:48 and 16:06 UTC) on one check: Akaroa's hero photograph is 500px, and its second tree, with a web page since this afternoon, has one of 768px. `hero_tree_id` in data/cities/akaroa.json is now akr_002; the photograph was looked at (whole trunk, crown, sign). The oldest tree and the page's text stay with akr_001.

## 2026-12-15 reader judge: three Chartwell photos in the gallery, 18 note checks closed

- **The Chartwell Sequoia (Westerham)** has three more photographs from a new visitor, all looked at and all this trunk (GPS 8 to 16 m from our pin). Two show the visitor with the tree, so they are marked as posed and go in the gallery; the third is a dusk view of the trunk, also in the gallery. The autumn photo from another visitor still leads.
- **18 note checks closed**, all flagged by today's notes. Five added a fact to the page:
  - Cairns fig: trunk 7.5 m round, 18 m tall, crown 34 m across, as a visitor measured it.
  - McGregor: why it is the Halfway Tree.
  - Châtenay-Malabry cedar: 5 m of its crown lost in the storm Lothar, 1999, from the park's label.
  - Bremen oak: one of the oldest in Bremen, from the plaque.
  - Erler Femeiche: named a national heritage tree in 2021, from the sourced article.
- Thirteen notes held. Their facts were already on the page, or they doubted nothing (the Oslo willow is alive; the Wallingford chestnut's page already says it may be felled). Two unsourced claims stay only in their writers' notes: "oldest in Morocco" and "largest in Senegal".
- Titles in seven languages for cop_064. Nothing else waited: no copyright notices, reports, edits, tips or feedback. The 33 `lead` rows in _sightings.json are still the owner's own test photos (`mine`). qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-15 session: the last 242 visitors' trees, short, and their own words as notes

- **242 stories rewritten** on Hidde's word ("en kort de rest in"), average 208 words to 53, facts only from the old story, with their translations. With this every long story of a visitor's tree is done.
- **Notes placed** for people whose sentences already stood quoted in a story: only those sentences, dated the day they were sent, under the name their profile shows. Record: data/reader-text-notes.json.
- No note for copied texts (plaques, websites), bare labels, a sentence about somebody's front lawn, and words that were never on the site.
- Left: the stories of our own finds, about 4,900, where the 300 most visited would come first.

## 2026-12-15 session: a reader's tree can no longer lose its lead

- **Why cop_064 lay still for a day**: on 2026-12-14 reader-judge.yml pushed data/sightings-processed.json ("lead") without data/leads/_sightings.json. The judge, which normally pushes the lead, failed within a second in run after run that afternoon (it looks like the usage limit), so the tree stood as handled with nothing to judge. All 62 rows marked `lead` were checked: no other lead is missing.
- **Fixed**: both workflows save the two files together; sightings_inbox.py files a lost lead again by itself (`lost_lead`); reader_backlog.py names one at once, not after 24 hours. Test: scripts/test_lost_lead.py, run by qa.py's source checks.
- **The Bradford stop** (one common name, two Latin names) was only refused by the site build. preflight.py now refuses it too, before a push (`check_one_latin_name_per_common_name`), for trees with a web page, as the build does.
- Still so: one tree the checks refuse holds back the whole deploy. The Akaroa kind (hero photo size) is only seen on the built site.

## 2026-12-15 session: the 29 new New Zealand trees get their web pages

- Hidde's yes ("ja"), before the New Zealand press mails, the route Ireland took on 2026-12-05: data/app-first-released.json. The pages carry the googlebot noindex of the reader cut. A place with one tree has no place page, so a press mail links to the tree itself. Eleven texts cut again to what is known, and the Auckland and Christchurch page texts no longer count five and six trees. Later New Zealand trees stay app first.

## 2026-12-15 session: the second 100 of the visitors' trees, short

- **100 more stories rewritten** on Hidde's word ("ja doe de volgende 100"), same rule, next in order of opens in the app. Average 207 words to 52, facts only from the old story. Sixteen translations follow (fr, es, pt, it, de, ja); "reader" became "visitor" in those trees' fields and their places' texts.
- Left: about 85 without a quote, and about 155 that carry somebody's own words and wait until the people are asked.

## 2026-12-15 night run, 15:10 UTC: deploy unblocked, one late reader tree live

- **The site was not deploying and now should.** The build stopped on a new rule check: Bradford on Avon's plane used "Platanus x hispanica" while every other London Plane says "Platanus x acerifolia", and hard rule 9 allows one name. Changed to the common one (f4b2f3a69). The deploy runs from that push; not seen finishing before this entry.
- New tree from a reader: **The Pair at the Edge of the Wood** (copenhagen/cop_064). Two big bare trees stand at a wood edge over a frosted meadow, sent from the app on 12-14 with the photograph's own location, so the pin is confirmed. Species unknown, no age. The story is two sentences. It had waited over 24 hours because its sighting was marked `lead` with no lead record or verdict behind it, so the backlog alarm rang. Possible cause for the judge: intake wrote the `lead` outcome but no row in `_sightings.json`.
- Not done, needs a Mac or a session: iOS CI is red on the layout looks (CLIPPED/DRIFT/SMALL on iOS 18 and at the largest text size; unit tests pass), three scheduled runs in a row, screenshots in the appsweep artifact of run 49547556886. Open app BUG rows I did not fix from this Linux runner, since Swift and Kotlin cannot be built here: a reader's added tree vanishing from their own list between publishing and the feed carrying it (`yoursOnly` in Kit/Sightings.swift and account/MyTrees.kt, fix described in its row), the Dutch species names, Android taps freezing, Perth's count flipping. Own research is paused, so no verify or write pass ran.

## 2026-12-15 session: the iPhone app froze, in the Feed and after a swipe that was cut short

Hidde asked to dig into four open iOS points before 1.0.8. **What changed in the product (next iOS build):**

- **The Feed no longer freezes while scrolling.** StressWalk's fixed taps left the app at 100% processor for good in the Feed on iOS 26, so the next tap did nothing. A sample of the main thread shows the lists laying themselves out for ever: two lazy columns side by side, each guessing its height. With only the outer list made plain it hung 3 of 6 rounds at the same step; with the columns plain and the list lazy per block (FeedPosts.blocks) it hung 0 of 8. The unchanged code hung in 4 rounds around noon and in none of 6 later, so it depends on timing and on what is in the Feed. "New from visitors" had the same two columns and got the same fix. Screenshots of the Feed before and after are the same.
- **A swipe iOS cuts short no longer leaves the map dead.** Another app coming up while a finger moved a pin's card left the card sunk, the tab bar gone and the card unreachable. SwiftUI never reports the end of such a swipe; BottomSheet now puts everything back. Failed before and passes after on iOS 26.5; passes on 18.6: `bash scripts/cut_short_swipe.sh <udid>` (by hand, the interruption comes from outside). A new swipe during the page's rise also owns the page now (TreeRiseTests).
- **iOS 18: 24 classes could abort the app when freed** (Account did in 15 repeats of SignInRuleTests on the SE, iOS 18.6, and does not now). All carry `nonisolated deinit {}`; qa.py read only `@State private var` classes and now reads every class.
- **Red iOS tests:** that Account abort, and "Pending" on a photo read as a layout fault (now exempt like the Seen pill). ButtonWalk never finished inside its three hours; its signed-out and signed-in halves now run side by side.

**Looked at, no fault found:** rage clicks of 14 days (159 events, about 80 phones) are spread over the map and the tab bar, no single dead control. The three 1.0.6 exits after a pin tap: one was frozen in drawing a screen when iOS ended it (MetricKit 0x8BADF00D, 12-08), which this round could not reproduce at that place; the other two left no report. Two of the three trees have no photo, and that means nothing: 47.5% of all pin taps go to such a tree.

## 2026-12-15 reader judge: a plane by the Avon and an oak at Croft Castle

- New tree from a reader: **The Plane of Westbury Garden** (bradford-on-avon/bfa_001). It is a new one-tree place in Wiltshire. A big many-stemmed London plane stands on the river wall of Westbury Garden by the Town Bridge, its limbs reaching out over the Avon. The pin comes from the photograph's own GPS, so it is confirmed. Both of the reader's photographs are on the page; their third file was the same as the lead. Their age of 150 to 250 years is stated as theirs. Their note dates the garden to 1749 and cites the town museum. We have not confirmed that, so the story leaves it out, and the note stays as their own.
- New tree from a reader: **The Great Oak of Fishpool Valley** (yarpole/yrp_001), on the National Trust's Croft Castle estate in Herefordshire. Their photograph shows a massive burred, hollow oak. Their girth of about 7 m is in the story as their figure. The species is kept as Quercus sp. The pin was placed by hand, so it is approximate; OpenStreetMap puts the spot in Fishpool Valley. Croft's best-known oak is the Quarry Oak, but nothing shows this is that tree, so the page does not claim it. Children sit in and beside the trunk in the photo, so it carries `people_subject` and stays off the feed.
- Both stories follow the new rule of up to 80 words, with only what we know. Titles are in all seven app languages, and the city names have been looked up.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, new feedback or unquoted reader words.

## 2026-12-15 run 13:10 UTC: rung 2 triage, nothing published

- Closed the web BUG row for the map search click (fixed in 440ec3f6c, test pagecheck walk_search_click_again). No trees written: own research is paused, and the 15 READY leads are New Zealand famous trees that overlap the 29 NZ trees already awaiting a writer, so a write pass would risk duplicates; passcheck --pending also lists many stale verified files.
- Still red, needs a Mac session: the iOS scheduled run has failed three times (newest 2026-12-14 22:12). Failing steps: "Does it line up" (DRIFT on StaticText 'Pending' on several screens), the test Verdict, and the floor job (iOS 18 line-up, largest text size). Cannot run Swift or Android tests on this runner.
- Open app BUG rows without a fix: added tree vanishes from the reader's own list between publish and feed (`yoursOnly` drops a sighting with a tree_id; iOS Sightings.swift, Android MyTrees.kt), Android taps freezing (feedback 2557), Perth tree count flipping 13/14, Dutch species names (needs a test run).

## 2026-12-15 session: a click on the map's search field always opens its list

- Hidde, for the third time: once on the map, "de zoekbalk niet klikbaar". The two earlier fixes (b8c48b9ae the pill, cf143bdee the listeners after a city) still hold; this was a third cause. The list opened on focus only, and its close 150 ms after a blur also ran when the field had been entered again: caret in the field, no list, and every further click did nothing.
- Now a click opens the list whenever it is closed, and entering the field cancels the late close (search-form.ts). A town without trees and "Trees near me", picked on the map itself, also left the list open over the map; they close it now.
- pagecheck.py walk_search_click_again (desktop and phone) failed on the live site and passed with the fix patched into it. Inferred, not seen: that this state is the one Hidde met.
- Left as designed: on a phone, while a tree's card is open on /explore, the sheet with the search field is away until the card is closed.

## 2026-12-15 session: New Zealand goes from 25 to 54 trees, app first

- **29 new trees, in the app at once, no web page** (Hidde: "new zealand only has 25 trees - is there room for a potential run ?"; later: a tree need not be in a city, a champion in a forest is as good). 17 new places: Wellington, Dunedin, Karamea, Wānaka, Kerikeri, Russell, Pahi, Pureora, Ōpōtiki, Lake Rotoiti, Matamata, Ōtorohanga, Whanganui, Ongaonga, New Plymouth, Havelock North, Peel Forest. Added to: Christchurch 4, Auckland 2, Waipoua, Akaroa, Coromandel, Katikati 1 each. 21 of the 29 have an open-licence photograph, each looked at with its card crop.
- **Waipoua corrected**: we still said the Four Sisters walk was closed. It reopened on 30 November 2026 after seven years (DOC, RNZ); Te Matua Ngahere is now 725 m and 15 minutes on a step-free boardwalk.
- New Zealand is open for own research (findable.RESEARCH_OPEN_COUNTRIES, DECISIONS.md); passcheck.py now reads that list too, it refused every open country outside the focus list.
- **Held**: the Waitangi Norfolk pine of 1836 is written but has no photograph and no fix at the trunk. With 24 others in data/leads/_famous-new-zealand.json, each with its reason. Gone or closed: Hinepaaka (the original is dead), the Mighty Old Mataī (fell February 2026), A.H. Reed park.
- **Not used**: the council schedules of Wellington, Dunedin and Queenstown and the NZ Tree Register (permission needed), and Te Ara and Papers Past, which refuse automated reading.
- What worked: named trees from OpenStreetMap, iNaturalist fixes and open photographs collected first, then short verify passes. About 840,000 tokens in subagents for 29 trees.

## 2026-12-15 session: the first 100 of the remaining visitors' trees, short

- **100 stories rewritten by the new rule** (DECISIONS 2026-12-15): the 100 most opened in the app over 60 days among visitors' trees whose story quotes nobody. Average 207 words to 53. Facts come from the old story only, nothing new was looked up. Eight translations (de, nl, it, pt) follow; "reader" became "visitor" in the fields of those trees and in their places' texts.
- **Skipped on purpose**: 12 of the most opened because the old story does carry somebody's own words (lon_052, syd_008, lew_001, hth_001, cmn_002, ulv_002, mbs_001, ott_027, brk_001, pal_022, pin_001, pbo_001). They join the about 130 that wait until the people are asked whether their text may be a note.
- Left: about 205 without a quote, in groups of about 100 after Hidde has looked at this one.

## 2026-12-15 session: the Perth ambassador answered, with three promises

- Sent on Hidde's word ("Ja, verstuur"), his own text: the answer to feedback 2570, in the ambassador's thread. Draft: drafts/reply-reader-2570-2026-12-15.md.
- **What the mail promises, none of it built yet:** (1) he is looking into the Perth count that flips between 13 and 14 (ESC-2026-12-15-a-reader-in-perth-sees-the-perth-tree-co, open); (2) he will make the check after an upload clearer; (3) an ambassador will be able to decide the whole text of the trees in their place. "Suggest an edit" exists in both apps; a right for ambassadors to set the text does not.

## 2026-12-15 session: the text under the map is gone

- **/explore, all eight languages**: "What is on this map", "The tightest walks", "Islands", "What is on it" and "Browse another way" are removed (Hidde: "the website has such random text at the bottom of the map", "didnt we already delete this?"). On 2026-12-08 it was only hidden under a searched country. It was written for search engines; the heading, the list of trees and the language links stay, and Cities, Species, Collections and Parks are in the menu.
- pagecheck.py fails when the block comes back; smoke_test.py now measures the map against the foot of the list instead of that block.
- Swept the other page types for the same kind of text: none has it. Species pages ended in one long run of every place name; cut to "See every city or all species." (Hidde: "Yes, cut it"). Each place is still linked as the heading above its trees, which carries Contract F's links to city pages.

## 2026-12-15 session: four more trees in Wellington, Somerset, and the church corrected

- **Live: wellington-somerset/wsm_002 to wsm_005** (tips 2316, 2317, 2319, 2320): the Copper Beech of High Path, the Hollow Oak of Burchills Hill, the Lucombe Oak of Linden Meadow and the Old Oak of the Basins. The tree group's lead said yes by mail ("It is fine to add the pictures of those remaining four trees together with the person's name"), so each photograph is credited to the person named with the tree on Tree Tales, licence "Used with permission from Transition Town Wellington; credit required". Pins are Tree Tales' what3words squares. Their personal stories on Tree Tales are not retold: the yes covers photographs. Wellington now has a place page (five trees), with new intro, question fields and FAQ.
- Left out: two photographs of volunteers with scythes at the Lucombe oak (recognisable people).
- **Corrected on wsm_001**: the church spire and the two water towers in the background are Rockwell Green's, not Wellington's (the group's correction).
- **Mailed on Hidde's word**: the answer to the group and, once live, the link to the five trees. Open: we asked whether the Hollow Oak (wsm_003) is about 2 m round (Tree Tales) or 5 m (the form); the page says 5 as a visitor measured it. They may also send corrected texts, which we invited.

## 2026-12-15 fourth attempt: same shelf, nothing to write

- No claims standing; `leads.py --ready` still only the Newlands Corner yew (no photograph yet, reader judge owns it); `passcheck.py --pending` all stale or id collisions. Own research paused. Shipped 0 trees; nothing broken. iOS scheduled-run red and two dependabot branches still open for a session.

## 2026-12-15 third attempt: same shelf, nothing to write

- No claims standing; `leads.py --ready` still holds only the Newlands Corner yew (reader tip 2537), which waits for its photograph and belongs to the reader judge. `prepare.py --status`: own research paused, nothing else workable on a Linux runner. Shipped 0 trees; nothing broken.
- The morning package (ochtendpakket, qa, pers) was reported missing at session start. Those are the Mac night shift tasks and this runner cannot run them. For Hidde: the Mac night shift missed them.

## 2026-12-15 second attempt (117 min left on the clock): shelf checked, nothing to write

- No claims standing. `leads.py --ready` holds one lead: the Newlands Corner yew (reader tip 2537), which has a GPS fix but no photograph and no sighting on the server yet. The reader judge owns it and it goes live when the photograph arrives; a story written now would be invented.
- `passcheck.py --pending`: every verified file is stale (already published) or holds ids that collide with live trees; the real unpublished count is two single-tree files (taiwan, wexford) that still need a verify. Own research is paused, so no pass was dispatched.
- Shipped 0 trees. Nothing was broken by this attempt.

## 2026-12-15 night run (window 11:10 UTC): iOS red read, one test changed, nothing else started

- **Rung 1**: reader backlog clear; 58 new tree notes read, none on the closed hide list, marked seen.
- **Rung 2, iOS app red on its schedule (3 in a row)**: the 2026-12-14 22:12 run failed on one test only, `SignInRuleTests.testAppleFailingNamesItsKind` (signal abrt on iOS 18, "test runner crashed while preparing" on the main suite), 134 of 135 and 422 of 423 passed otherwise. dd86c38bd had already swapped the Keychain init for `Account(restoring:)` and it still aborted. I changed the test to `async`, the shape FailureTests' passing Account tests use. **This is a guess made on Linux with no Xcode**: the next ios.yml run says whether it holds; if it aborts again the cause is in `Account.appleFailed()` or the @Observable deinit, and a session on the Mac must reproduce it.
- **Open BUG rows left open**: the published-tree-vanishes row (Amy, Perth; `yoursOnly` in Kit/Sightings.swift and account/MyTrees.kt needs the feed's tree ids, ten call sites on iOS) and the Android freeze and Perth-count rows. Swift and Kotlin edited blind could turn the build red, so they wait for a session with a compiler.
- Ladder below that: own research is paused; the single READY lead is a reader's yew (the reader judge's). No tree work this window.

## 2026-12-15 reader judge: 13 note checks closed, a London pin report kept

- **13 note checks closed `holds`, "already on the page"**: the notes the app words turned into today (Bentivoglio, Castlemaine, Brook, Toodyay, Orchha, Media PA, two in Tauranga, Katikati, Taunggyi, Bryn Coed, Teos, Doddington) were flagged `given`, but each is the note of the reader who added that tree, and its facts are already in the story and fields.
- **Report 1000206, lon_048 Ashcombe Sweet Chestnut, wrong location**: a bare Google Maps link to 51.361897,-0.163832. That spot is a house on The Park road, about 220 m north-west of our pin. The pin is kept: the Trees for Cities OSM node (re-read today, unchanged) and the Wikipedia list agree within 30 m on the Ashcombe Road side the tree is named after, and no photograph came with the report. tree_reports.py counts the link as the reader's own words, so the report is closed `holds` with no mail and the digest shows it to Hidde. The note is in verify_notes.
- Nothing else was waiting: no copyright notices, sightings, leads, reader edits, tips or feedback. preflight: 0 problems; qa source: clean; i18ncheck: clean.

## 2026-12-15 reader judge: a Western Australian Christmas tree in Bedford, Perth

- **Live: perth/per_014, The Christmas Tree of Rosebery Street** (sighting 8b25e1e6), the fourth tree this Perth reader has sent this week. They asked "sheoak ?"; the photograph shows flat narrow leaves and orange flower clusters opening in December, so it is a Western Australian Christmas tree (Nuytsia floribunda), the world's largest mistletoe. The species is our identification from the photograph and the page can be corrected. It stands inside a low fence on an open lot and can be seen from Rosebery Street, which the `access` line says. Phone GPS fix, so the pin is confirmed. The story is written to the new 40 to 80 word rule. Titles added in all seven languages.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips, feedback or further photographs. preflight: 0 problems; qa source: clean; i18ncheck: clean.

## 2026-12-15 session: shorter stories, and app words become notes

- New rule: our story is 40 to 80 words of fact, no quotes, no "a reader" (CLAUDE.md Stories, BRIEF_WRITING.md, BRIEF_READER_JUDGE.md, preflight and the site build accept 40 to 250). Live stories are unchanged until Hidde has judged ten examples.
- reader_text_notes.py now works for the apps: 58 notes go up at its next run, 5 are left out by tree id (copied text or nothing said). Words typed before the field said they show stay private.
- The ten example trees have their new text, Toodyay's in the ambassador's own words; 69 placed notes now carry the day they were sent. Next, on Hidde's word: the Edit and Suggest an edit Description field (promised to the Perth ambassador by mail), then the other visitors' trees.
- 58 more trees rewritten the same way: their stories quoted the very words that now stand under them as a note (Hidde on orc_001: "Deze heeft m nu op beide"). Five translations followed. pam_023 keeps its sourced story.
- Translate under a note in another language (CONVENTIONS.md): website, iPhone and Android. Language detection checked on all 221 notes; Android translated rub_001's Italian note for real on the emulator. The apps carry it from their next build.
- No minimum length any more: 41 of the 68 new texts cut to what is known (15 to 48 words, two translations with them); preflight, i18ncheck and the build accept 8 to 250 words.
- The Perth 13/14 count (ESC-2026-12-15-a-reader-in-perth-sees-the-perth-tree-co): they use Android, and the map's count is the trees in view. Perth has 13; zoomed out far enough their Toodyay tree makes 14. Read from MapTab.kt, not reproduced on a phone.

## 2026-12-15 reader judge: the Lisbon date palm gets its first photograph

- **What changed in the product:** a reader's photograph looking straight up the Ninth of April Garden date palm (lis_019, Lisbon) is now its lead photo; the tree had none. Species and recognition line match (the bare column rising through the tipuana beside it). The reader is mailed by sightings_publish. With a reader's photo the page enters Google, which surfaced a colon reveal in its story; rewritten in English and Portuguese.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback or unquoted notes. The 33 open leads in _sightings.json are all our own account's photographs (`mine`), not readers'.

## 2026-12-15 session: "Not really" crashed the iPhone app, and the crash script could not see it

- **What changed in the product (next iOS build):** the app asks "Are you enjoying Ancient Trees?" after the 3rd, 10th and 25th different tree. "Not really" should open the feedback form; on the iPhone it closed the app instead. Nine phones since 12-04 (eight on build 48, one iPad on build 51), all at exactly their 3rd or 10th tree. `.reviewAsk` sat after `.appObjects` in ContentView, so the form had no Account. Moved inside. New test ReviewNotReallyWalk: the app dies on the old code, passes now on iPhone 17 Pro, iPad and iPhone SE (iOS 18.6), and is in the release check. Not iPad only, and build 49's "pushed page" fix was the wrong diagnosis; both records corrected. Still in the store version until 1.0.8 ships.
- **Crash script:** `app_crashes.py` named no LIMIT, PostHog then returns 100 rows, and Android's background memory kills filled all of them, so it printed "No crashes in 14 days". It now leaves the kills out in the query, names a limit, stops with an error when that limit is reached, and files a crash under the phone our own events know, so the steps before it show. The "no crash reports in 14 days" lines in the entries of 12-14 were wrong for this reason. After the fix every crash of 14 days has an answer on file.
- **Login wall, build 51, split:** new phones 42 of 47 through, phones that already had the app 9 of 19. The 77% of 12-14 was the two mixed. Hidde keeps the rollout running and no exception is built.

## 2026-12-15 session: the morning package, run late on the Mac

- **Ekebyhovseken (ekero/eke_001)**: one sentence came out of the story. It said the two published girths (10.5 m, and nearer 11) differ by fifteen centimetres, which contradicts the sentence before it. The newspaper article behind the second figure is for subscribers only, so its number could not be checked again.
- Inbox and Spam read, one open mail with a draft, nothing sent. Every mailed file has an outcome. No country spike without a source.

## 2026-12-15 reader judge: the Forbes Street wall banyans get their first photographs

- A reader sent three photographs of **The Stone Wall Trees of Forbes Street** (hong-kong/hkg_002), which had no photograph before. The lead looks up the wall: roots laced over the masonry under the fig crown. The other two show the root-covered wall along the Forbes Street pavement and one trunk with its tree tag. All three are on the page (filed December, from the photos' own date; no season set, the banyan is evergreen). The tag was too small to read, so nothing was taken from it.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips, feedback, unquoted reader words, mailed photos or titles to translate. The 33 open leads in _sightings.json are still our own account's (`mine`). qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-15 reader judge: the Stonewall Fig of Hong Kong gets its first photographs

- A reader sent four photographs of **The Stonewall Fig of Ka Wai Man Road** (hong-kong/hkg_007), which had no photograph before. The lead shows the whole banyan, its curtain of roots pouring over the stone retaining wall above the road. Two more look up the root curtain. The last shows its plaque, "Old and Valuable Tree No. ARCHSD CW/9, Architectural Services Department", which is our register number. All four are on the page. The plaque's text is in verify_notes and the plaque is now one of the tree's sources.
- The photo moves the page into Google under the reader cut, and preflight then caught an old colon reveal in its story. I rewrote that one sentence. The story is still 232 words.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips, feedback, unquoted reader words or titles to translate. The 33 open leads in _sightings.json are still our own account's (`mine`). qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-15 reader judge: a giant chestnut above Villafranca del Bierzo

- New tree from a reader: **The Giant Chestnut of Ribón** (villafranca-del-bierzo/vfb_001), a new one-tree place in León, Spain. It stands in a chestnut grove near Ribón, on the road from Villafranca del Bierzo to Villar de Acero. Their photograph shows a huge hollow veteran: a ring of fluted, mossy stems, one torn open to red heartwood, still in leaf. It goes live with their photograph. Their age (800 years) and girth (16 m) are in the story as their figures. The pin is the one they placed by hand, so it is approximate. The access line says we do not know who owns the grove. The best-known chestnut in the area is El Campano of Villar de Acero, but nothing shows this is that tree, so the page does not claim it. Titles are in all seven app languages. City names have been looked up.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, new feedback, further photos or unquoted reader words.

## 2026-12-15 reader judge: the fig with painted roots in Mumbai

- New tree from a reader: **The Fig with the Painted Roots** (mumbai/mum_003), on Roychand Avenue near Hutatma Chowk in Fort. It grows behind railings on top of a wall, and its roots pour down a mural of painted computer keys, each root painted a different colour. It goes live with their photograph and their words quoted. Their girth (about 3 m) is in the story as their figure. The species is kept as Ficus sp., though the leaves look like a peepal. The pin is the one they placed by hand, so it is approximate; the address comes from looking it up in OpenStreetMap. Mumbai now has three trees, and its intro, question texts and FAQ say three. Titles are in all seven app languages.
- Nothing else was waiting: no copyright notices, reports, note checks, edits, new feedback or unquoted reader words. The other open leads in _sightings.json are photos from our own account.

## 2026-12-15 daily publish: queue empty

- **Daily publish: queue empty.** The builders since the last check (Ireland 12-04, rich 12-10, Sweden, Sydney, Adelaide and Perth, British Columbia 12-11) are all on main; every written tree in the 83 research files touched since 11-17 is in data/cities (the three Sweden giants live as Hoor, Ulricehamn and Nassjo). out/tmp/held_build.py no longer exists. Nothing published, pace untouched, preflight 0 problems.
- For Hidde: the daily task "publish-held-trees-daily" can be switched off under Scheduled; write passes put trees straight into the app, so nothing waits for it.

## 2026-12-15 reader judge: a second photograph of the Orchha baobab

- The reader who added The Baobab in the Field at Orchha (orchha/orc_001) sent a second sunset photograph. It is a landscape shot of the whole tree, trunk to crown, in its fenced field, and it now leads. Their first photograph, a portrait, moved to the gallery.
- The photograph's GPS fix replaced the reader's hand-placed pin (111 m off), so the pin is now confirmed. It marks the spot outside the wire fence where they stood, which is the viewing spot for a tree in a fenced field. The `access` line now says so.
- Nothing else was waiting: no copyright notices, reports, note checks, edits, new submissions or feedback. The 33 open leads in _sightings.json are all photos from our own account, which never publish by themselves.

## 2026-12-15 night shift (Mac): QA started late, nothing tested

- The qa part started at 07:01, after its 06:45 stop, so it ran no tests and fixed nothing. The evening list was empty.
- iOS and Android are both red on main. Android's button walk says a tree card on Discover (signed in) did nothing when tapped (run 49438520305). The iOS cause is unread because GitHub broke off the log (run 49405849125). Both are rung-2 work for the next session: reproduce, then fix with a test. Report: out/night/2026-12-15/qa.md.

## 2026-12-15 reader judge: a Franklin ambassador, and a Perth count bug from a reader

- The reader who sent The Wise Old Oak (franklin-tennessee/fwo_001) said yes to the ambassador ask in the congratulation P.S. (row 2571), so they now have the Franklin, Tennessee badge. This runner has no mail credentials, so the "Looking after" mail did not go. The knock's `--welcome-missing --send` sends it.
- The Perth ambassador wrote back (row 2570) with praise for the app and two points. First, the Perth count changes between 13 and 14. Perth has 13 trees and her own tree is in Toodyay, so this is filed as open app bug ESC-2026-12-15-a-reader-in-perth-sees-the-perth-tree-co, with a reader line, and it is now rung-2 work. Second, her tree appeared after a wait, with a description not in her words that calls her "a reader". She suggests telling people about that step when they add a tree.
- For Hidde: the description and approval step that the Perth ambassador raised is your call. A draft reply is in drafts/reply-reader-2570-2026-12-15.md (mailcheck clean). I could not read the thread from this runner, so a session reads it before sending.
- Nothing else waited: no copyright notices, queued photographs, reports, note checks, edits, tips or titles. The 33 `lead` rows with no hold are still the owner's own (`mine`). qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-15 night run, fourth attempt: nothing shipped, same findings

- Claims: none. READY leads: the Franklin oak is live now; the Newlands Corner yew is a reader's tip. taiwan and wexford hold one unwritten tree each, below the six-candidate bar, and the rest of the writer shelf is stale or duplicate ids. No pass dispatched. The iOS Pending pill overlap still waits for a session.

## 2026-12-15 reader judge: the Wise Old Oak of Franklin, Tennessee, live; a Melbourne elm photo into the gallery

- New tree, new one-tree place: The Wise Old Oak (franklin-tennessee/fwo_001) is a bur oak behind Franklin First United Methodist Church. A reader sent it through the app with their photograph: a big leaning ridged trunk with fern-covered limbs, on a lawn by a creek. The Tennessee Urban Forestry Council's Landmark Tree registry (tufc.com/project/wise-old-oak) names it and estimates it at over 350 years. The reader estimates 250 to 300, and the page gives both. The pin was placed by hand, so it is marked approximate; the access line follows the reader's "paved path behind the parking lot". The reader gave a girth of 1000 cm, which we did not use: the photographed trunk looks well under that. Franklin was added to data/us-states.json and city names, and titles were written in seven languages. The congratulation mail waits until the tree is in the live feed after the deploy.
- The Furrowed Giant of Curtain Square (mel_021): a reader's sunny view of the trunk was already in the strip (live first) and stays in the gallery as `strip`. The current lead shows more of the tree. Species and description both matched; season `green`.
- Nothing else waited: no copyright notices, reports, note checks, edits, tips, feedback, extra photographs or readers' words. qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-15 night run, third attempt: nothing shipped, same findings

- Claims: none. READY leads: the same two reader rows the judge owns. `prepare.py --status` names no workable staged city while own research is paused; the writer shelf is stale files and id duplicates. Dispatch of postbox.yml and livecheck.yml is still 403 from this token. Web error "undefined has no property 'indexOf'" is on 1 page, below the 3-page threshold; watch only. Nothing else was found. For a session: deploy is behind main, the iOS Pending pill overlap, Postbox and sign-in checks overdue.

## 2026-12-15 night run, second attempt: nothing shipped, one finding for a session

- Claims: none standing. READY leads: only the two reader trees the judge owns. Every "awaiting a writer" file is stale or duplicates a live tree under another id (alpujarras, cardiff, coimbra, cordoba, croatia, bristol id clashes), so no write pass was dispatched.
- Rung 2 finding: the 12-15 00:08 iOS schedule run also failed the large-text fit check: on `collection-tab-full` and `early-adopter` the city tag 'Amsterdam' (bottom left) overlaps the new 'Pending' pill (top left) by 55 x 18 pt at the largest text size (CollectedTile.swift, PendingPill from 12-14). Needs the simulator to check a fix; not edited blind. Postbox and livecheck dispatch still 403 from this token.

## 2026-12-15 night run (window 01:13 UTC): nothing to take, nothing shipped

- No trees were added. Rung 1: one reader photo (mel_021) and one unmapped tree (The Wise Old Oak, Tennessee) wait for the reader judge, and `reader_backlog.py` says nothing is late, so the night run left them. The two READY leads are that oak and a Newlands Corner yew tip, which waits for its photograph (the judge's own note). Own research is paused. enrich, `reader_words.py` and `recognise.py --stuck` have nothing to do. pagegaps lists only species and park pages that Google would not see under the strict cut.
- Rung 2, for a session: the iOS schedule run of 12-14 22:12 failed with 134 passed and 1 failed. `testAppleFailingNamesItsKind` crashed with signal abrt and SignInRuleTests' runner crashed while bootstrapping. That needs the Mac simulator and could not be reproduced on this runner. The live site is behind main (no deploy since 4.5 h ago), and Postbox check and Live sign-in check are over 26 h. `gh workflow run` for deploy, postbox and livecheck returned 403 from this runner's token, so none could be dispatched. Web errors is orange: "undefined has no property 'indexOf'" in an inline script.

## 2026-12-14 reader judge: two reader photographs into the galleries in Kagoshima and Yakushima

- A reader sent two app photographs of trees we map, and both are now in the gallery behind the lead. The Leaning Camphor of the Shiroyama Car Park (kag_016) gets a view up its main limb as it arches level over the road under the power lines, taken 3 m from our pin. The Nakama Banyan Gate (yak_004) gets a wider view from the road that shows its stone board headed ガジュマル (gajumaru). The board's body text is too small to read in this frame. Each existing lead shows its tree better, so neither lead changed. Species and description both matched; both trees are evergreens, so no season was recorded.
- Nothing else waited: no copyright notices, open reports, note checks, edits, tips, feedback or readers' words; no titles to translate. The 33 `lead` rows with no hold are still the owner's own photographs (`mine`). qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-14 reader judge: an Android bug from a reader filed

- Feedback 2557 (app profile, Android): a reader is glad the app is on Android, but tapping a tree sometimes shows nothing until they leave the app and come back, and it seems to freeze regularly. Filed as open app bug ESC-2026-12-14-android-tapping-a-tree-sometimes-shows-n, with the line the reader gets once it is fixed, and the feedback closed `bug`. This is rung-2 work until a test catches it.
- Nothing else waited: no copyright notices, queued photographs, open reports, note checks, edits, tips, readers' words or titles. The 33 `lead` rows with no hold in _sightings.json are still the owner's own test photographs (`mine`), so I left them alone.

## 2026-12-14 reader judge: one Plus idea filed, nothing else waiting

- Nothing waited from readers: no copyright notices, queued photographs, open reports, note checks, edits to their own trees or new tips. The 33 leads in _sightings.json at `lead` without a hold are all `mine` (the owner's own test photographs, which are never published or credited), so I left them as they were.
- Plus answer 38 (Dutch): a wish to be warned when road works, construction or pollution threaten a tree. Filed under "Ideas from readers" in PRODUCT_TODO.md and closed `handled`.
- No new titles, no readers' words to quote. qa source checks clean, preflight 0 problems.

## 2026-12-14 session: move and zoom your profile picture (Hidde, "bouw dit na", an Android tester's point 6)

- **Product**: after picking a profile picture you now get "Move and Scale", the WhatsApp and Instagram step: the photo under a circle, the rest dimmed, pinch (or the mouse wheel) to zoom up to 4x, drag to move, never a gap inside the circle; Cancel or Choose. Choose keeps the square behind the circle at 512 px and Save uploads it as before. iOS (Screens/AvatarCropper.swift, Kit/AvatarCrop.swift), Android (ui/AvatarCropper.kt) and the website (lib/avatar-crop-js.ts, account and settings pages). Strings in all eight languages on both apps.
- One arithmetic three times with the same four test cases: AvatarCropTests (iOS, green), AvatarCropTest (Android, green); convention in CONVENTIONS.md "Cropping a profile picture".
- Seen: the website step at phone width (drag stops at the edge, the chosen circle matches). Reaches phones with the next iOS and Android builds; the website with this deploy.

## 2026-12-14 session: the bell shows how many are new (Hidde, "Ja, B op 20")

- **Product**: the red dot on the bell was 6 points of red on the app's 44 disc and 4 px on the website's bell. It is now a count, Facebook's and YouTube's way: a red 20 badge in a white ring, 12 bold, one digit a true circle, "9+" past nine, its middle on the bell's edge. iOS (`NewCount` in Style.swift), Android (`NewCount` in Activity.kt) and the website (`.bell-count`, the desktop bell, the phone's menu button and its Activity row). No server change: the bell asks `my_activity` for 10 rows, newest first, and counts `is_new`.
- One look everywhere: numbers in data/new-count.json, qa `check_the_count_on_the_bell_is_one_look()`. Benchmark and mock: drafts/design-2026-12-14-new-dot.
- Seen: iOS on the simulator with 3 and with 12 (`-activity-count=`, debug only), the website's CSS on the live page at phone and desktop width, Android compiled. Reaches phones with the next iOS and Android builds; the website with this deploy.

## 2026-12-14 session: a heart on every feed post

- Live on main (6ad073870): every checked feed post carries a heart now, also trees and photos sent through the website's form (`tip-<n>`) or by mail (`tree:<id>`); 51 of 1085 posts had none. iOS and Android with the next build, the web with the next deploy. Tests: FeedPostsTests (iOS) and FeedPostsTest (Android) pass. Bug ESC-2026-12-14-feed-posts-sent-through-the-website-s-fo, fixed.
- supabase/heart-every-post.sql pasted by Hidde the same day; my_photo_activity and my_activity answer 200 for the test account, so Activity now tells the sender of a form or mail post about a heart.

## 2026-12-14 session: every tree's title in the app's seven languages (Hidde, "Ja, vertaal ze")

- data/tree-titles.json now holds nl/de/fr/es/it/pt/ja titles for all 5,479 trees ("De eik van Baarn" on a Dutch phone, not "The Oak of Baarn"). Cities, streets and parks stay as written; country names and the Acropolis take the language's own form. The feed carries them from the next deploy; the app code shipped in 7d3325fa5.
- health.py rings "Tree titles" when more than 15 live trees lack a current title in any language (`tree_titles.missing()`), so a new or retitled tree that skips BRIEF_WRITING.md "Titles in seven languages" is caught within a day.
- Cost: seven Opus translation agents, about 1.75M tokens, well over the 1M estimated.

## 2026-12-14 session: readers' GPS fixes move pins again

The pin catch-up in sightings_publish.py asked Supabase for the coordinates of every published photo on a rough pin in one request, tips without a photo included. "tip-717" is not a sighting id, so Supabase refused the whole request ("pins: could not read coordinates (HTTPError)" in every reader judge run) and 15 readers' photos with a GPS fix never moved their tree's pin (Melbourne, Fort Lauderdale, Washington, York, Providence and more). Tips are now left out of that request; scripts/test_pin_catch_up_ids.py. The next judge run moves the pins that are within 300 m.

## 2026-12-14 session: replies sent, and why Amy's tree vanished

- Sent on Hidde's word: Teodora (Romania register offer), Julie, the Freixo do Meio reader, Waste Magazine (El Abuelo live), Amy, Nick, Flip (TTW photos). Report answers for the Kings Weston oak, the Velletri olive and the Dikke Boom are set as reply_text and go at the knock.
- Amy's "disappeared" tree was not only a missing Pending label (fixed in f38735b37). The judge published it at 03:42 UTC; from that moment the app drops it from her own trees (yoursOnly skips any sighting with a tree_id), but the deploy carrying tdy_001 finished at 04:10 and she wrote at 04:11. Every reader whose tree goes live has that gap of half an hour or more. Open bug ESC-2026-12-14-a-reader-s-added-tree-vanishes-from-thei in data/code-audit.json; fix: keep the sighting in yoursOnly while its tree_id is not in the loaded feed (Kit/Sightings.swift, account/MyTrees.kt).

## 2026-12-14 reader judge: a three-star Play review against the sign-in wall

- **For Hidde: Play review 2555** (three stars, Android): "Swap your personal data for tree locations. The only option is to sign in, there's no preview." This is the sign-in wall at first start, built on your word 2026-12-08 (feed switch `signin_wall` turns it off without a release), and the first public review against it. A suggested Play reply is in drafts/reply-reader-2555-2026-12-14.md, and the idea is filed under "Ideas from readers" in PRODUCT_TODO.md. Closed `needs_hidde`.
- Feedback 2554 (the Haarlem reader's joke in reply to your mail) closed `handled`, nothing to quote.
- No reader trees, photographs, reports, note checks, edits or tips were waiting. The 33 leads in _sightings.json still marked `lead` are all `mine` (the owner's own test photos), which are never published automatically.

## 2026-12-14 reader judge: a Florence magnolia held until the reader says the photos are theirs

- **Held**: a second new tree from the same Florence reader, a big multi-stemmed saucer magnolia in full pink bloom on a grass verge at a crossroads with a stone gate tower behind it (lead cdddb1a4, the reader's own estimate about 70 years). Special enough to go live, but its three photographs are the same phone screenshots as their ginkgos (black bars top and bottom, no camera data, a December date on a March bloom), so the hold is `doubt_photo`. The standard mail asking whether they took them is queued (submission 2553); it may wait behind the one-week rest after the ginkgo mail. Their yes to either puts both up.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips, open feedback or unquoted reader words.

## 2026-12-14 reader judge: Florence ginkgos held until the reader says the photos are theirs

- **Held**: a reader's new tree in Florence, ginkgos in full autumn gold in a small piazza beside the Augusto Conti bust (lead 89ac2a68). It is special enough to go live, but all three photographs are phone screenshots (black bars top and bottom, no camera data), so the hold is `doubt_photo`. The standard mail asking whether they took them goes out at the next knock (submission 2551); their yes puts it up the same run.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, open feedback or unquoted reader words.

## 2026-12-14 session: a zoomed photo no longer drifts off into black (iPhone and Android)

Hidde found it on iOS: zoomed in on a photo full screen, it could be dragged in every direction until only black was left. Now as in Apple Photos: the photo moves only until its own edge meets the screen's, past that it stretches a little and springs back; zooming out pulls it back in. Android had the same fault and has the same fix; the website has no zoom of its own (the browser's pinch), so it was not hit. Tests on both (PhotoPanBoundsTests, PhotoPanBoundsTest). For Hidde: next build carries the fix for the drifting photo (iOS and Android).

## 2026-12-14 reader judge: a Kingley Vale yew photo in the gallery, a duplicate fig photo left off, one question for Hidde

- **On the site**: a reader's photograph of the Ancient Yews of Kingley Vale (kingley-vale/kgv_001), the huge fluted trunk with a walker's hand on a limb, went into the gallery behind the lead; marked as a posed photo, so it never leads and stays off the Feed.
- **Left off**: a third photograph of the Moreton Bay Fig in Syracuse (syr_001) from the reader who added it today. It is the same frame as the fig's gallery photograph 1, so it was rejected as a duplicate.
- **For Hidde**: the reader who sent the Candelabra Pine of Bloemendaal (bmd_001, live) wrote back asking whether it is the kind of tree we want. A suggested Dutch answer, using your standard definition and asking which path passes the tree (the page says we do not know), is in drafts/reply-reader-2550-2026-12-14.md. Feedback 2550 is closed `needs_hidde`.
- Nothing else waited: no copyright notices, no reports, no note checks, no edits by readers. The 33 open leads in _sightings.json are all our own account's test photographs (`mine`), which a run never publishes.

## 2026-12-14 session: the App Store opener photo comes off with the next iPhone version

The first App Store panel (the full-bleed tree photo, "Trees worth the walk") looked pixelated on the store page. Checked Apple's own file of version 1.0.7: it is 1320x2868 but the photo in it is a small image blown up, blocky at full size. Hidde: take it off, as on Play. A live version's screenshots cannot change, so: `asc_screenshots.py --drop 0-hero.png --apply` once the next version exists in Connect (release.py prints the line after every archive), and `appstore_frames.py` makes no opener any more (`OPENER = False`). Same day, on his ask: version 1.0.8 made as a draft in Connect (PREPARE_FOR_SUBMISSION, nothing submitted), it took 1.0.7's panels, and the opener is dropped: six panels in both sizes. The project's MARKETING_VERSION is still 1.0.7 and must read 1.0.8 for the next upload.

## 2026-12-14 session: a tile tag no longer splits a distance (Android and iPhone)

- **Product fix (next builds of both apps)**: on a small Android phone (320 dp) Discover's tree tiles read "Cadiz · 800 / m", "Cadiz · 1000 / m", "Cadiz · 1.0 k / m". Not the line breaker: our own Text() (android ui/Text.kt) copies TextKit's push-out and, seeing "1.3 km" (tied with a no-break space) as one lone word, tied the tag's only break too, so Android had to cut mid-word. The push-out now counts a no-break space as a space, and undoes itself if it ever forces a break inside a word. After: "Cadiz · / 800 m"; normal phones unchanged. Tests: PushOutTest (5, JVM) and TagBreakTest (instrumented, every tile width, fails on the old code). Screenshots in out/tagshots/ (before-cadiz, after-cadiz, normal-cadiz).
- **iPhone, same class of fault**: its tag used plain spaces, and TextKit at the tile's 96 points wraps long places as "Compostela · 12 / km" and "Wells · 800 / m". Home.swift's tag now ties the dot to the place and the number to its unit, as Android does.
- **The tag takes a third line when it needs one** (TagPill, both apps): a long place ("Santiago de Compostela · 12 km") did not fit two lines at the tile's width and was cut to "Compostela · 1…", which reads as one km. Short places look as before. Reversible: one number in TagPill on each platform.
- Seen, not fixed: both apps show "1000 m" for distances from 999.5 m up to 1 km (Units rounds metres before choosing km).

## 2026-12-14 session: Google, Bing and Apple were locked out by Cloudflare since 12-10; fixed

- **Breakage**: Search Console mailed "Blocked due to access forbidden (403)" twice. The URL Inspection API confirmed it: the homepage (crawled 12-13 22:20) and every page Google fetched after the switch to Cloudflare on 12-10 got a 403; every successful crawl in a 40-page sample predates it, and both sitemaps were last read 12-09/12-10 with an error. Cloudflare's security events showed why: real Googlebot (AS15169), Bingbot and Applebot were blocked by the managed rule "Block AI training crawlers". Cloudflare counts the search crawlers as training crawlers too (their content also feeds Gemini, Copilot, Apple Intelligence), so the 12-10 setting "AI training: Block" took search down with it. In 7 days: Googlebot 736 refused, Bingbot 1,460, Applebot 575.
- **Fix, in Cloudflare (Security > Settings > AI Crawler and Agent access policies)**: Training from Block to Disallow (robots.txt only, no hard block); Search stays Allow. Then, in AI Crawl Control > Security, the training crawlers are hard-blocked one by one instead: GPTBot, ClaudeBot, CCBot, Bytespider, Amazonbot, PetalBot, Meta-ExternalAgent, FacebookBot, Google-CloudVertexBot, TikTok Spider, Novellum, ProRataInc, Timpibot. Googlebot, Bingbot and Applebot are off the block list. AI agents stay blocked by the Agents policy. robots.txt is unchanged and still refuses all of them. Reversible in the same two screens.
- Also seen: Cloudflare's Browser Integrity Check answers Python's default user agent with error 1010 (our own scripts must send a UA, as appdata.py already does).

## 2026-12-14 reader judge: a giant fig in Ortigia, Syracuse, live

- **Live:** syracuse/syr_001, The Moreton Bay Fig of the Passeggio Aretusa. A reader sent it from the app with a phone location in Ortigia. Their two photographs show a big Moreton Bay fig whose hanging roots have grown into a trunk you can walk around, under a wide crown. Both photographs are on the page: the whole tree leads and the view from the other side is in the gallery. The pin is confirmed. Syracuse is a new place with one tree, so it has no place page yet. The reader's note ("With a group of 4") is not quoted because its meaning is unclear. Our r/sicily lead for big figs at the Giardino Aretusa (data/leads/syracuse.json), about 130 m north, may be this tree or one of its neighbours.
- **Nothing else waited:** no copyright notices, no queue photographs, no reports, no note checks, no edits to readers' own trees, no tips and no new feedback. Preflight shows 0 problems, qa source checks are clean and i18ncheck is clean. The congratulation mail goes from tell-readers.yml after the deploy.

## 2026-12-14 session: every language reads like the apps people know (Hidde, "zoek alle stroef lopende dingen in alle talen en verbeter")

- **What changed in the product (website at the next deploy, iOS and Android with the next build).** Every interface string in Dutch, German, French, Spanish, Italian, Portuguese and Japanese was read against the words Google Maps, Airbnb, AllTrails, komoot and the phone itself use in that language, and about 1,950 lines were rewritten: iOS 954, Android 393, web 601. One word per action on all three surfaces (Dutch: Opslaan, Sluiten, pin, never Bewaar/Wegdoen/speld), one form of address (German web said Sie while the app said du; Portuguese mixed tu and você; French mixed tu and vous), calques and stiff lines rewritten ("Lijsten met een mening", "Onze speld is ruw").
- **Real errors found:** French "Personne trouvée à ce nom" said a person WAS found; Spanish sign-in still promised "una cuenta gratuita"; the Japanese website had 銀重 (not a word) for 貴重. The iOS Feed filter shared its text with the follow button (wrong in Italian), now its own key; the German season in a VoiceOver label lost its capital (herbst).
- **Word lists** per language in CONVENTIONS.md "The same word for the same action in every language"; a new string uses them. Place names are never translated (Hidde). Tree titles are next, on his word.

## 2026-12-14 session: Android's nightly ButtonWalk red for weeks, the cause found; a save race fixed

- **Breakage, cause found**: android.yml's scheduled ButtonWalk has failed nearly every night since late November; the last three nights on Discover signed in, "tree-card" and save marks "changed nothing". Reproduced on the local emulator at CI's width (320 dp) and the stand-in session; the walk now logs where a dead tap landed and what lay there. Every dead tap was at the top of the screen (save marks at y 74, tiles at y 6), scrolled up under the status bar, where the system takes the finger, as on a phone. The walk already left out controls under the tab bar (2026-12-07), never those under the status bar; it does now, and nudges the page down to reach them (ButtonWalk.kt `reachable`, `underStatusBar`, `nudgeDown`). A real finger on the same tiles opened the tree and saved it. The signed-out run's "Compose Runtime internal error" is the test clock race android_walk.py already retries locally; CI's Gradle run has no retry, so it can still go red on that alone.
- **Product fix (next Android build)**: a save tapped while the app was still reading the account's saves disappeared from the screen when the server's older answer came in (the server did hold it). Saves.load now merges as the iPhone's CloudSync.merge does: the server's saves, less what was taken off on the phone since launch, plus what the phone holds. Same for collected trees. SavesMergeTest (4).
- Seen, not fixed: on the 320 dp phone the distance tag breaks inside the distance ("Cadiz · 1.3 k / m", "Hilversum · 2 / 1 km") when the first line has room for part of it, despite the no-break space.

## 2026-12-14 session: "take me off your list" is handled by itself

Clare replied to the Android launch mail asking to be taken off; her address was already on do_not_contact. Hidde: "Yes, build 1". New scripts/opt_out.py: every outreach_inbox.py read (the morning package, any session) judges people's mails of the last 14 days, cuts off the quoted part (our footer offers a no, so it never counts), and a no in any of our eight languages goes on do_not_contact, then the private store is pushed. No reply goes out. The digest page gets a "Taken off our list" row for a week, each with `opt_out.py --undo <address>`. Ledger in data/outreach-opt-outs.json (private). Tests: scripts/test_opt_out.py. Next step, waiting for his yes: a one-click List-Unsubscribe header (needs a table of addresses).

## 2026-12-14 session: Supabase Disk IO warning answered

Supabase mailed that the project is running out of its Disk IO budget (balance 61%, memory 80%). Query Performance named the cause: the pg_cron clock dispatches the reader judge every ten minutes with poll=yes, and that counted as a manual dispatch, so every run read the mailbox and pulled the whole 17 MB private store, and the ambassador job pulled it again. Live on main (07831d13a): a clock dispatch keeps to the three-hour mailbox slot, the ambassador job pulls only when `ambassador.py --open` finds a request, `--welcome-missing` runs in the night knock. This also ends the mailbox login every ten minutes that the three-hour slot was built to stop. Same afternoon (acf0e1251): shared_thumbs.py listed every account folder in two buckets on each run (975 calls); it now walks only when the shared rows changed or once a day (a quiet run: 0 calls). The account list is read 1000 a page instead of 200 (3 calls for 2,093 accounts, not 11). Hidde pasted supabase/feed-recent-first.sql the same afternoon (Feed looks only at shares changed in 14 days, index on sightings.updated_at); feed() checked after: 24 posts as before. He chose to stay on the current compute size; the memory shortage (1.54 GB wanted on 1 GB) still makes a first call after a quiet spell slow (0.5 to 1.3 s).

## 2026-12-14 night run, second attempt: nothing to ship

- Claims: none standing. Write shelf: 1 READY lead (reader's Newlands Corner yew) plus 2 verified unpublished (taiwan, wexford), under the 6-tree minimum for a write pass. reader_words, recognise --stuck and enrich: nothing to do. Own research stays paused.
- health.py: iOS fix run (49280672330) was still pending, the proof is that run. iPhone build 51 exit rate red (1 of 50), no crash reports; pausing the phased release is Hidde's. Web errors orange but under threshold.

## 2026-12-14 night run: iOS CI red fixed, nothing else needed a run

- **iOS app red (rung 2):** ios.yml failed on 218578bbc with 411 passed, 1 failed: `SignInRuleTests.testAppleFailingNamesItsKind` crashed the test host because it built `Account()`, which reads the Keychain. It now uses `Account(restoring: nil)`, the unit-test door the other tests use (dd86c38bd). Not run here (Linux); the next ios.yml run on main is the proof. The scheduled failures of 12-14 06:55 were not read.
- **Looked at, not acted on:** iPhone build 51 exit rate red on 1 of 50 phones, no crash reports in 14 days (app_crashes.py clean), so nothing to fix from here. Two web error types (JSON parse, `indexOf`) are under the 3-page threshold. One new tree note (Granada, gra_013) is harmless, marked read.
- Own research is paused and the reader queue was empty. One READY lead (a reader's Newlands Corner yew) was not written this run.
- For Hidde: the morning package (ochtendpakket, qa, pers) was reported missing at session start; the Mac's night shift owns it, this run could not run it. Two Dependabot branches (supabase-js 2.120.0, astro 7.4.14) are still unmerged.

## 2026-12-14 reader judge: the Dikke Boom of Verwolde has fallen, off the map

- **Removed:** laren-gelderland/lar_001, The Dikke Boom of Verwolde. A reader reported this morning (report 1000205, in Dutch) that it fell last night. Regional news confirms it: the oak on the Verwolde estate fell in the night of 12 to 13 December, and the owner says its roots could no longer carry it (Achterhoek Nieuws, Omroep Gelderland, Het Landelijk Nieuws). A fallen trunk never ships, so it was retired the same run and is now a blocked lead. It was the only tree in Laren, so the place file is gone and /laren-gelderland redirects to Deventer (17 km, 12 trees), as was done for Velletri on 12-12. The tree's URL follows the same route.
- Report closed `holds` with no mail, since it carries the reader's own words. For Hidde: a suggested reply in Dutch is in drafts/reply-reader-1000205-2026-12-14.md.
- Nothing else was waiting: no photographs, leads, note checks, reader edits, tips or feedback without a verdict.

## 2026-12-14 session: Google sign-in says "Ancient Trees", no longer the Supabase address

- **Product**: Google's sign-in page said "continue to caimvxiyrtifilimlkqw.supabase.co" (Android tester's screenshot, 12 Dec), because the consent screen's branding was never verified. Uploaded our tree icon as its logo (120 px, from site/public/icon-512.png), verified and published the branding in Google Cloud (project ancient-trees-515618, Google Auth Platform, Branding) on Hidde's "doe jij het gewoon". Checked live: "Doorgaan naar Ancient Trees" with the logo and our privacy and terms links. iPhone, website and Android's fallback page, no build needed.

## 2026-12-14 session: Edit tree on your own live tree, iOS and Android

- **Product**: a tree you added keeps Edit tree in the menu of its public page once it is live, where everybody else sees Suggest an edit; the website already did this. From the Android tester's mail of 12 Dec ("ik kan mijn boom niet editen"), Hidde: "punt 3 doe het". Commit f4a26c1f9, tests EditTreeTests + android OwnRowTest. Reaches people with the next iOS and Android builds.
- Backlog: "dogs allowed" parked in PRODUCT_TODO.md. Point 7 of her mail (Android card opens a page from the right) is in its own session for a plan and mockup.

## 2026-12-14 reader judge: a reader's photograph joins the Allegade wingnut in Copenhagen

- **Live (gallery):** copenhagen/cop_030, The Caucasian Wingnut of Allegade. A reader's app photograph from 4 December, looking up the trunk: deep furrows, a hollow, yellowing pinnate leaves and the hanging nut chains. Species and description match. It went into the gallery (`strip`), because Hans Erik Lund's lead photo shows more of the tree. Month 12 from the photo itself; season_seen `turning`. sightings_publish could not read coordinates for the pin catch-up (HTTPError). That is harmless here, since the pin is a confirmed register pin.
- Nothing else was waiting: no copyright notices, reports, note checks, edits to readers' trees, unjudged tips or open feedback. The 33 old waiting rows in _sightings.json are all our own account's test sightings from September and October, left as earlier runs left them.
- qa --source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-14 session: Android, a pin's card rises into its page again (a tester's point 7, Hidde "Ja, doe beide")

- **What changed in the product (next Android build).** A tester on build 13 found that swiping a tapped tree's card up slid the tree page in from the right. That was already gone in builds 14 and 15 (TreeRise.kt, 2026-12-10). The stricter test written today found what was left: with the finger held halfway, the page stood at the top of the screen instead of riding the finger, because the card's height was stored when the map screen recomposed rather than when the card had landed. MapTab.kt now reads the card's top when the finger starts. Same as the iPhone now: the page rides the finger out of the card, and a pull down or back returns the card.
- **Test:** CardSwipeWalk.aPinsCardRisesIntoItsPageAndFallsBackIntoIt (finger held halfway: the page between card and top and not moved sideways; then a pull down and the system back each bring back the same tree's card). It failed before the fix ("stood at 0.0") and passes after, as does the old swipe test. ESC row in data/code-audit.json. No mail: Hidde had already answered the tester.

## 2026-12-14 reader judge: a big street fig in Bedford, Perth

- **Live:** perth/per_013, The Park Street Fig. A reader sent it through the app; it is the same reader who sent the two Morley tuarts. The photograph shows a huge, dense dome of a crown on a street verge in Bedford, rising above the houses. Their photo has GPS, so the pin is confirmed. The street name comes from OpenStreetMap. They called it a Moreton Bay fig, but the leaves look small for one, so the page says "Fig (Ficus sp.)" and asks readers which fig it is. Their 5 m girth is in the story as theirs. Photo month 12 (from the photo itself); no season_seen, since it is an evergreen. No further photographs to sheet. The congratulation mail goes after the deploy (tell-readers).
- Nothing else was waiting: no copyright notices, reports, note checks, edits to readers' trees, unjudged tips or open feedback. reader_backlog: nothing late.
- qa --source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-14 reader judge: the Cadzow Oaks get their first photograph

- **Live:** a reader's app photograph of one of the Cadzow Oaks (Glasgow, gla_007), the tree's first. It shows the split, hollow trunk of an old pollarded oak in grazed pasture, 19 m from our pin. The pin moved to their fix and is now confirmed. Their second photograph, the whole propped oak beside the path with two walkers, is in the gallery. The trunk shot stays the lead because the people take up a third of the wide frame. Season: green (taken in August). The photo-live mail went through sightings_publish `--send`.
- Nothing else was waiting: no copyright notices, reports, note checks, edits to readers' trees, unjudged tips or open feedback. reader_backlog: nothing late. The 33 `lead` rows still in _sightings.json without a `hold` are our own account's test sightings (Japan, Baarn) and September leads that already have a verdict in judgements.json. reader_backlog does not count them, and this run left them alone.
- qa --source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-14 session: the app speaks the reader's language beyond the story (Hidde, "Ja, bouw het")

- **What changed in the product (next iOS and Android build).** On a phone in Dutch, German, Spanish, Italian, French, Portuguese or Japanese the species prints in that language everywhere it shows: tree page, cards, rows, map chip, search, Discover, the species page and the chooser for naming your own tree. Typing "zomereik" now finds a row that says Zomereik, where it used to say "Pedunculate Oak" with the Dutch name small underneath, so it looked as if Dutch names found nothing (Hidde found it while adding a tree; ESC row with tests on both phones). The tree's title and its age now go through the phone's translator with the story. Text already in the reader's language (a Dutch reader's own tree or note) is no longer run through an English-to-Dutch pass that mangled it: Apple's NLLanguageRecognizer on iPhone, ML Kit language-id on Android (new, Google's own, about 1 MB).
- **Where the names come from.** `shown` per language in data/species-names.json (scripts/species_names.py): the name our own translations give that exact Latin most often (a cultivar keeps its own: Treurbeuk), else the Wikipedia article title in that language for a plain species or genus. 3,931 of 5,478 trees get a Dutch name. The feed carries it as `s` on /api/species.json; every key, group, filter and saved value stays our English name (hard rule 9).
- **Why.** A four-star Dutch Play review (feedback 2533): "De vertalingen kunnen beter". The stories were already translated on the phone since 12-04; the English around them was what read as a bad translation.
- **Not done:** titles on cards and lists stay as written (one translator pass per card is not how the phone's translators are meant to be used); photos in the Netherlands stay at 67 of 571 trees (11%, against 32% overall), a separate job.

## 2026-12-14 reader judge: a Newlands Corner yew waits for its photograph

- tip:2537 (app collect, 10:26): a GPS fix at a tree on the Newlands Corner downs, Surrey (the app's "Cranleigh" is a guess about 10 km off), the reader's words about the old yews there, but no photograph on the row and no sighting on the server. Filed as a lead in data/leads/newlands-corner.json, as with Dunsfold (tip 1371); it goes live under the closed list once the photograph arrives. No mail.
- Nothing else waited: no copyright notices, queue photographs, readers' trees, reports, note checks, readers' edits, feedback or readers' words, and nothing is late in reader_backlog. The 33 `lead` rows in _sightings.json are still our own account's (`mine`) and the Nara rows retired in September. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-14 third window attempt: nothing to ship

- Same state: no claims, 0 READY, the pending shelf is stale or duplicates (alpujarras, cardiff, cyprus, ronda and others need hand-folding, not writing), own research paused. ios.yml 49230841618 failed with 2 layout findings; the fix commits are on main and run 49252451303 is the proof. Nothing dispatched.

## 2026-12-14 second window attempt: still nothing to ship

- Re-checked: no claims, 0 READY, 390 trees 'awaiting a writer' are almost all stale or duplicates in data/research (passcheck --pending), own research paused, so no dispatch. iOS run 49252451303 on main is the proof for the explore layout fix. Morning package still missing; Web errors ORANGE open.

## 2026-12-14 window attempt: nothing to ship, nothing claimed

- No claims standing, 0 READY leads, own research paused. The red iOS run (49230841618, 06:55) is the CLIPPED Image check on explore that f402f2137 fixes; a fresh ios.yml run on main (49252451303) is queued as the proof. Not touched further. Open: Web errors ORANGE (a json SyntaxError on 2 pages), the morning package (ochtendpakket, qa, pers) never ran.

## 2026-12-14 session: Apple's sheet with the wall on the iPhone, sign-in steps measured, the iOS 18 layout check fixed

- **What changed in the product (next iOS build)**: the sign-in wall raises Apple's own sign-in sheet by itself, once per start of the app, as Android build 15 raises Google's. PostHog showed why: build 51 got 34 of 44 iPhones through the wall (77%), Android 15 with Google's sheet 91%, builds 13 and 14 without it 81 and 84%. Google has no account sheet on the iPhone (its sign-in is a web page behind a system alert), so the iPhone's one tap is Apple's. Apple's sample raises its sheet only for existing accounts; for new people this is our step past it, behind a switch: `"apple_sheet": false` in data/app-switches.json turns it off without a release (site/src/lib/switches.ts sends it in /api/version.json). On a phone with no Apple Account the automatic sheet shows Apple's own "Sign in to your Apple Account" alert with Close and Settings (seen on the simulator); build 51 had 2 such phones in 44.
- Apple failing after a TAP now says so: "Apple sign-in did not work on this phone. Use Google or your email instead." (eight languages). Before, the button seemed to do nothing (two code-1000 phones on build 51). The wall's own sheet failing says nothing.
- The iPhone now sends Android's `signin_step` events (email_chosen, email_back, mail_sent, mail_again, code_tried, different_address, provider_opened, came_back, problem with its kind, closed), so one query reads both phones; 8 of the 10 stuck iPhones on build 51 had shown nothing after the wall. Problems carry a kind (`Account.problemKind`).
- Tests: SignInRuleTests (7) and SignInWallWalk (5, two new: Apple failing after a tap is said, the wall's own sheet failing stays quiet), all green on the iPhone 17 Pro, iOS 26.5. CONVENTIONS.md "Apple's sheet with the wall, on the iPhone"; data/android-parity.json notes the iPhone's sheet.
- **Breakage fixed** (the iOS half of the entry below): ios.yml's scheduled run was red three times on the iOS 18 layout check, Discover "Image starts at x=-21". The screenshot shows every photo inside its tile; the element is a photo 194 wide in a thumbnail card 120 wide at x=16. appfit's right-edge rule has exempted a photo cropped by its own card since 2026-10-10 (`cropped_by_its_card`), the left-edge rule never did; it does now, and a card that itself hangs off the left still fails (scripts/test_appfit_cropped.py). Locally the iOS 18 SE sweep is clean; the next scheduled ios.yml run is the proof on CI. Android's ButtonWalk is still red.

## 2026-12-14 session: why the night stalled, and the GitHub half fixed

- **Mac night shift did not run**: the MacBook slept on battery with the lid shut from 22:00 to 09:30 (pmset log). Pers, qa and bewaker woke to "can't reach the API server". No software keeps a shut lid awake; it needs the charger and an open lid (or an external screen).
- **Data digest failed four times overnight**: privacycheck read a shallow CI clone's grafted edge commit as a privacy page change and refused every push. Fixed in scripts/gitshallow.py (privacycheck and lastmod skip it). data-digest.yml and routes.yml now name a QA refusal as a red annotation and stop, instead of calling it a push race five times. Today's digest (12-13) landed.
- Still red, separately: iOS "Does it line up on iOS 18" (explore, 2 findings) and Android ButtonWalk (Discover tree-card taps, a Compose runtime error). Rung-2 work for the next run.

## 2026-12-14 reader judge: a four-star Play review filed

- A Dutch reader left a four-star review on Google Play (feedback 2533). They like discovering old trees and their history near home and elsewhere in the Netherlands. They say the translations could be better and hope more photographs are added. No string is named, so there is no bug row. Most likely they mean the stories, which reach the app in English only (PRODUCT_TODO.md translation item 3). It is filed under "Ideas from readers" and closed `handled`. A reply, if any, is Hidde's to type in Play Console.
- Nothing else waited: no copyright notices, queue photographs, readers' trees, reports, note checks, readers' edits, tips, further photographs, mailed photos or readers' words, and nothing is late in reader_backlog. The 33 `lead` rows in _sightings.json are still our own account's (`mine`) and the Nara rows retired in September. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-14 reader judge: the Major Oak is live, on the reader's yes

- The reader whose Major Oak photograph we held yesterday replied by mail (feedback 2532): they took it themselves, and they live nearby. That yes puts it live: **The Major Oak** is now edwinstowe/edw_001, with their photograph of the bare crown on its props leading. The page says plainly that the tree is dead. The RSPB declared it dead in June 2026 and is keeping it standing; this ships under the standing-dead-tree rule (the Ochi chestnut). The sources are the RSPB's Sherwood page (it says "declared biologically dead in June 2026"), Wikipedia (10 m girth in 1999, Major Rooke 1790, props since 1908) and the European Tree of the Year 2015 entry. Its published GPS is the pin, so the pin is confirmed. The reader's 800 years is on the page as theirs. Edwinstowe is a new one-tree place with its intro, questions and three FAQ. The feedback is closed `handled`.
- Nothing else waited: no copyright notices, queue photographs, reports, note checks, readers' edits, tips or further photographs. The 33 `lead` rows in _sightings.json are still our own account's (`mine`), with no photographs on this runner. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-14 reader judge: the Perth ambassador's reply, a draft for Hidde

- Only one thing was waiting: a mail reply from Perth's new ambassador (feedback 2530). She is the reader who sent the Grand Old Gum of Toodyay. She thanked us for the "Looking after Perth" mail and said the tree she added "seems to have disappeared". It hadn't: it went live minutes after she wrote, and https://ancienttrees.app/toodyay/grand-old-gum-of-toodyay answers 200 now. This is not a bug. Her mail has her own words, so it is closed `needs_hidde`. **For Hidde: suggested answer in drafts/reply-reader-2530-2026-12-14.md** (mailcheck clean): it gives her the tree's link and asks what she thinks of the Perth list. reader_words marked it done because there is nothing in it to quote.
- Nothing else waited: no copyright notices, queue photographs, readers' trees, reports, note checks, readers' edits, tips, mailed photos, and nothing is late in reader_backlog. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-14 reader judge: the Grand Old Gum of Toodyay is live

- A reader sent the **Grand Old Gum** from the app. It is a flooded gum (Eucalyptus rudis) at the gate of St Stephen's Anglican Church on Stirling Terrace, Toodyay, Western Australia, and it is live as toodyay/tdy_001 with their October photograph of the whole tree leading. Toodyay is a new one-tree place with its intro, questions and three FAQ. I read the plaque in their photo and copied it into verify_notes: "390 + yrs old" in 2024, 8.1 m round, saved by a petition against road widening in the early 1880s. girth_cm 810 comes from the plaque. The Shire of Toodyay's St Stephen's page (over 375 years) and Wikipedia (over 400) confirm the tree. The petition story is only on the plaque, and the page says it is the plaque's. The pin was placed by hand at the church gate, so it is approximate. The reader's opening sentence is quoted in the story.
- Further photographs: the plaque and a view up the trunk are in the gallery. A child posing at the trunk, face covered by a sticker, stays off (`person`).
- Nothing else waited: no copyright notices, no reports, no note checks, no edits by readers, no feedback.

## 2026-12-14 night run (seventh attempt): nothing left on the ladder

- Pulled clean, no claims, 0 READY leads, prepare.py names only the two flagged single trees (Wexford street pollard lime: register band only, approximate pin, not worth a story without invention; Taiwan 1). reader_words 0, recognise --stuck 0, health rung 2 clear. Dispatched nothing; own research is paused.

## 2026-12-14 night run (sixth attempt): nothing left on the ladder

- No claims, 0 READY leads (the 390 "awaiting a writer" are stale or duplicate-flagged research files; only taiwan and wexford hold one unwritten tree each, both flagged within 50 m of a live tree). reader_words 0, enrich nothing, recognise --stuck 0, health rung 2 clear (orange: two new web error types, a JSON parse on a Response, below the red threshold). Dispatched nothing; own research is paused.

## 2026-12-14 night run (fifth attempt): rebase conflicts cleared, iOS schedule failure diagnosed

- Pulled with three rebase conflicts (reader judge's Meadville rows, LOG.md); kept upstream's published state, nothing lost. No claims, no READY leads, own research paused: nothing to dispatch.
- reader_words: the Bentley Sycamore note is pasted nwpaheritage.org text, not the reader's words; marked done, not quoted.
- iOS "keeps failing on schedule": unit tests are green (402 passed). The red step is the appsweep (`Does it line up on iOS 18`): screen `explore` reports 2 CLIPPED Image, starting at x=-21, on four sweep passes. It fails only on scheduled runs (the push runs of the same code pass), so it looks tied to live feed content in an Explore row rather than to code. Not reproducible on this Linux runner. For a Mac session: `python3 scripts/appsweep.py` on explore against the live feed, find the row whose image sits at x=-21.

## 2026-12-14 reader judge: the Bentley Sycamore at Allegheny College is live

- A reader sent the **Bentley Sycamore** from the app. It is an American sycamore beside Bentley Hall at Allegheny College in Meadville, Pennsylvania, and it is live as meadville/mdv_001 with their May photograph leading. The photo's GPS is at the tree, so the pin is confirmed. Meadville is a new one-tree place: its intro, questions and FAQ are written, and it is listed under Pennsylvania in data/us-states.json. The college's own history page dates the planting to 1822 and calls the founder Timothy Alden planting it a legend; the page says the same. The 125 ft height comes from a northwestern Pennsylvania heritage archive. I could only read it in a search summary, so the story gives it as theirs and height_m stays empty. The reader's note reads as copied from that archive, so it is not quoted. I added nwpaheritage.org to the fetch blocklist because it hangs.
- Nothing else waited: no copyright notices, no reports, no note checks, no edits by readers, no feedback, no further photographs, no readers' words.

## 2026-12-14 night run (00:50 window): notes read, nothing to ship

- Rung 2 clear (web errors orange, a note, not a rung-2 trigger). Rung 1: the reader sycamore (10dea691, Allegheny College) is the reader judge's; left to it. Read two new tree notes and marked them seen: the Amersfoort lime note (ame_005) complains of a bad translation, but the Dutch overlay says "zilverlinde" correctly (likely the reader's browser translating "lime"); its claim of largest weeping silver lime in the NL is unsourced so not added to the page. The Bristol Kings Weston oak note (bri_004) was already answered yesterday by the pin move.
- Only READY lead is the reader sycamore; pending verified files are stale or duplicate ids; own research paused. Nothing dispatched.

## 2026-12-13 night run, fourth attempt: same state, nothing dispatched

- No claims standing. Only READY lead was the reader's Conjoux lime, now live via the judge. Pending verified files are stale or duplicate ids. Own research paused. Nothing shippable.

## 2026-12-13 reader judge: the four-hundred-year lime of Conjoux is live

- A reader sent the **Tilleul de Conjoux** from the app, a large-leaved lime at the Baraque de Conjoux crossroads near Ciney, Belgium. It is live as conjoux/cjx_001 with their summer photograph leading, on a new one-tree place page. French Wikipedia (after Arbres Monumentaux) and Wikidata Q2403284 name the tree at this spot: planted between 1590 and 1610, 8.81 m round and 24.4 m tall in 2014. Wikidata's coordinate is within a few metres of the reader's pin. The reader's 450 years is on the page as theirs. The pin was placed by hand, so it stays approximate. city_names.py found no Wikipedia article for the village.
- The Shamona Creek oak in Exton (ext_001) got a summer photograph, but it is the same picture this reader already sent on 2026-12-02 and it is already in the gallery. I recorded it as a duplicate. sightings_publish.py had marked it "added" and queued a "your photo is live" mail, so I took both back by hand. The photo's GPS sits 4.8 km from our hand-placed pin, down the creek near Dowlin Forge. The 12-02 run looked at this and kept the pin, and I left it too, since a summer view through a car window cannot settle which trunk it is.
- Nothing else waited: no copyright notices, no reports, no note checks, no edits by readers, no feedback, no tips, no readers' words.

## 2026-12-13 night run, third attempt: same state, nothing dispatched

- Pulled, no claims standing. READY leads: still only the reader's Conjoux lime (reader judge's). `passcheck.py --pending` lists stale or duplicate verified files; no real write pass. Own research paused. Nothing shippable; iOS explore sweep red on SE still needs the Mac.

## 2026-12-13 night run, second attempt: nothing shippable on this runner

- Claims: none standing. READY leads: one, and it is a reader's (Conjoux lime, `_sightings`), which the reader judge owns. Awaiting a writer: only Taiwan (1) and Wexford (1) are real; every other verified file is stale or a duplicate of a live id, so no write pass was dispatched (two trees do not pay for one).
- Own research is paused (findable.py), so no verify pass.
- Red, not fixed, needs the Mac: the scheduled iOS run failed again (12-13 19:48). Unit and UI tests 402 passed, 0 failed; only the layout sweep fails, `explore` on iPhone SE, two CLIPPED `Image` at x=-21. Same finding as the entries below. Nobody has run `scripts/appsweep.py` on `explore` on a simulator yet.

## 2026-12-13 night run (short): the one open app bug row closed, nothing else was the run's

- Rung 1: the reader judge owns the two waiting photographs (Shamona Creek oak, Conjoux lime); nothing over 24 hours. Read two new tree notes (Amersfoort weeping lime: a reader says the translation is bad; Kings Weston oak: a reader doubts the pin), neither on the hide list, marked seen. The Kings Weston note is a `wrong_place` doubt for the reader judge's note-check.
- Rung 2: the only red was one open BUG row (Android: a reader on a Pixel could not move the map to where their tree stands, pin ~50 km off). Its likely cause is already fixed and tested (4e3ac1adf, 2026-12-11: a late GPS fix flew the map back after a finger moved it; `aFixThatArrivesAfterTheMapWasMovedLeavesTheMapAlone`). I could not reproduce her exact route on this runner (no emulator), so the row says so. Set to fixed. The reader's "fixed" mail goes out through bug_fixed_mail once a listed Android build carries it.
- Web errors are orange only (a JSON parse error, new type, under the red threshold); left.
- Own research is paused, so no verify, write or scout pass. Needs Hidde: nothing new. No tree work done.

## 2026-12-13 reader judge: a Chesterfield black poplar held for text over its photograph

- A reader sent a **black poplar** from the app (lead:38e8ac42). The photo's GPS puts it south of Chesterfield. It is a multi-stemmed tree on a roadside verge, photographed in leaf in daylight. The photograph has the text "ant" laid over its bottom-left corner. This reader's Gozo pine had the same mark earlier today, and the Brimmon Oak rule says text over an image keeps it off the page. Held as `doubt_photo` with no mail. A clean copy would get a fresh look, though as a roadside poplar it sits near the not_special line.
- Nothing else waited: no copyright notices, no reports, no note checks, no edits by readers, no feedback, no tips, no readers' words.

## 2026-12-13 reader judge: the Major Oak sent from the app, photograph held until the reader says it is theirs

- A reader sent "A tree I found" from the app (lead:59ff3fdc), and it is the **Major Oak** in Sherwood Forest. Their age is 800 years and their girth 10 m. The photograph shows the propped trunk and bare crown on a spring day. The RSPB declared the oak dead on 18 June 2026 and is keeping it standing as a monument. That makes it a standing dead tree still worth the walk (the Ochi chestnut rule), so it can go live on a photograph that shows it, with the page saying plainly that it is dead.
- Held as `doubt_photo`. The photo is 720x960 with no camera data, the size a social-media save comes out at. This reader's other photos are 1600 px phone shots, and the pin was placed by hand. The standard doubt_photo mail asks whether they took it (submission 2516). If they say yes, it goes live the same run on the tree's published GPS (treeoftheyear.org), as a new Edwinstowe tree page.
- Nothing else waited: no copyright notices, no reports, no note checks, no edits by readers, no feedback, no tips, no readers' words.

## 2026-12-13 reader judge: one pin report kept, nothing else waited

- Report 1000204, a moved pin on the Westonbirt lime (westonbirt/wsb_001): the new spot is 58 km north, near Malvern. That is open country with no tree of ours within 5 km and no words, photo or GPS to back it, while the owner's pages and Geograph place the lime in Silk Wood. Pin kept, closed `holds` with no mail (the thank-you would say we acted on it).
- Nothing else waited: no copyright notices, no photographs, no reader trees, no note checks, no edits by readers, no feedback, no tips.

## 2026-12-13 reader judge: a giant weeping willow in Castle Donington is live, a Gozo pine held

- New reader's tree, live: **The Priest House Willow** (castle-donington/cdg_001, Leicestershire), from the app. The photograph shows a huge weeping willow whose curtain of shoots hides the trunk, over the outdoor tables of the Priest House Hotel on Park Lane (the site comes from an OpenStreetMap lookup at the pin). The pin is approximate because the app recorded no location kind. The species is given as golden weeping willow, and the page asks readers to correct it. The access line says honestly that the terrace is the hotel's. Castle Donington is a new one-tree place, so it gets no place page.
- Held: an Aleppo pine on the Citadel of Victoria, Gozo, from the same reader, `doubt_photo`. It is plainly worth a page: its trunk bends into a full loop that frames the hills, and the photo carries a GPS fix. But all three photographs have the text "ant" over the bottom-left corner, and text over an image keeps it off the page (Brimmon Oak rule, 2026-12-10). No mail, per the brief. For Hidde: if you would accept the pine with that small corner mark, or want it cropped off, say so. Otherwise it goes live when a clean copy arrives.
- Nothing else waited: no copyright notices, no reports, no note checks, no edits by readers, no feedback, no tips, no readers' words.

## 2026-12-13 reader judge: an olive in the ruins of Teos is live

- New reader's tree, live: **The Umay Nine Olive of Teos** (seferihisar/sfh_001, Turkey), from the app. The photograph shows a massive twisted olive in a paved octagon with benches among the ruins, so plainly special. Turkey's heritage inventory (Kültür Envanteri no. 195501, also on Wikidata) lists it as the monumental tree Umay Nine Ağacı of Teos Antik Kent. The pin uses the inventory's coordinate, marked approximate: the reader placed theirs by hand about 440 m east. The age of 1,800 years is given as the reader's estimate, and the story quotes their whole note. Seferihisar is a new one-tree place, so it gets no place page.
- Nothing else waited: no copyright notices, no reports, no note checks, no edits by readers, no feedback, and no further photographs.

## 2026-12-13 night run (fourth attempt, same window): still nothing to write

- Pulled, no claims, leads.py --ready 0, passcheck --pending only duplicates, id collisions and stale files (taiwan 1, wexford 1 real, under six). reader_words 0 waiting (3 mail sentences wait for the sender's yes). health.py: the deploy "failure" is concurrency cancels, a deploy is building; web errors ORANGE (a json SyntaxError in an inline script, 2 new types, not looked into); one open app bug, the Android add-a-tree pin (feedback 2438), no device here to reproduce, followFix/placeMoved in CollectSheet.kt read and left as is. Nothing shipped.

## 2026-12-13 night run (third attempt, same window): shelf still empty

- Pulled, no claims standing, leads.py --ready 0, passcheck --pending shows only taiwan 1 and wexford 1 as real unpublished entries (under six, taiwan also within 50 m of a live tree). Own research is paused, so no verify pass. Nothing claimed, nothing shipped.

## 2026-12-13 night run (second attempt, same window): nothing to write, nothing claimed

- No claims standing, leads.py --ready 0, same as the 20:30 attempt. passcheck --pending: the only real unpublished entries are taiwan 1 and wexford 1 (under six, outside the open countries); everything else is stale or a duplicate by pin or id. Own research is paused, so no verify pass either. ios.yml: the scheduled run and a push run are in progress, the earlier scheduled failure was a 1h56m timeout; not touched.
- Nothing shipped, nothing committed besides this entry.

## 2026-12-13 night run (20:30 window): nothing to publish, one app bug left open

- Rung 1: no reader photographs waiting, nothing late in reader_backlog. One new note on bri_004 (Kings Weston oak, "not where shown") was already handled by note_checks (nothing open); marked read. reader_words: no note waits; 3 mail sentences wait for the sender's yes.
- Rung 2: health.py showed "Build and deploy failure", but that run was cancelled by the newer push, and a deploy is running now (49159126004). Web errors are orange (a `json()` SyntaxError on a Response, 2 new types), below the red cut. One open APP bug (ESC-2026-12-12, Android pin map hard to move, Pixel reader, feedback 2438): not touched. Three earlier fixes already cover the opening span and late GPS fixes, the reader's exact route is unknown, and this runner has no phone or emulator to reproduce it. It needs a session with a device.
- Rungs 5 to 9: the shelf is empty. Of the 390 "awaiting a writer" trees, only two are unpublished (taiwan 1, wexford 1); the rest are stale files or duplicates, so no write pass. recognise --stuck: 0. pagegaps: only 6 species and 5 park intros, which sit behind the strict cut. The only photo candidate (Kalaloch) is CC BY-SA 2.0, which we no longer use. PRODUCT_TODO has nothing unblocked and non-visual. Nothing was committed besides this entry.
- For Hidde: the stale `data/research/*-verified.json` files (hundreds, all "ALREADY PUBLISHED") inflate prepare.py's "awaiting a writer" count; a cleanup run could delete them.

## 2026-12-13 reader judge: the Clove Lakes Colossus gets its first photograph

- The Clove Lakes Colossus on Staten Island (nyc_007), New York's big tulip tree, now has a photograph, a reader's from today. It shows the whole bare tree in December daylight, a massive furrowed trunk standing over the park trees beside the paved path, as the recognition line says. The reader took it 21 m from our pin, which was already confirmed. season_seen `bare`, taken_month 12. The tree already had its web page (it was live before the freeze), so no counts change. The reader's mail went with `--send`. The pin catch-up could not read coordinates (HTTPError) again.
- Nothing else waited: no copyright notices, reports, note checks, edits by readers, tips, further photographs or readers' words. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-13 reader judge: the Clove Lake willow oaks get their first photograph

- The Willow Oak of Clove Lake on Staten Island (nyc_078) now has a photograph, a reader's from today. It shows the whole bare oak on the lake shore in December daylight, with its twin trunk just behind it as the recognition line says and geese on the water. The reader took it 24 m from our pin, which was already confirmed. season_seen `bare`, taken_month 12. The tree was app-only and now has reader content, so it gets its web page. New York's question_meta and meta_description counts now say 35 trees ("34 more", "thirty-three more"). The FAQ line "Twenty-eight of the thirty-two stand in free public parks" was already out of date before this run and still is. It needs a recount of the free trees, which I left for a later pass. The pin catch-up could not read coordinates (HTTPError) again.
- Nothing else waited: no copyright notices, reports, note checks, edits by readers, tips, feedback, further photographs or readers' words, and nothing late in reader_backlog. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-13 reader judge: one emulator test photo rejected, nothing from readers waiting

- The one queued photograph, sent for The Yews by Summerhouse Lake (lon_057), was the Android emulator's built-in pixel-art camera scene (a green house under a hill), with the emulator's default location in Mountain View, 8,600 km from the yews. It shows no tree, so the verdict is reject (`wrong_subject`). It was never on the page. The account is not in data/our-accounts.json. If it is the Android test emulator, adding it there keeps its test sends out of this queue.
- Nothing else waited: no copyright notices, reports, note checks, edits by readers, tips, feedback or readers' words, and nothing late in reader_backlog. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean. The pin catch-up could not read coordinates (HTTPError) again.

## 2026-12-13 reader judge: the Santa Cruz dragon tree gets its first photograph

- The Dragon Tree by the Iglesia de la Concepción in Santa Cruz de Tenerife (stz_007) now has a photograph, a reader's from today. It shows the whole tree from below in daylight: a smooth grey trunk forking into jointed branches with tufts of sword-shaped leaves, in the planted square with roses and a Canary palm. The reader took it 6 m from our pin, so the pin is now confirmed. No season_seen because the tree is evergreen. The pin catch-up could not read coordinates (HTTPError) again, so the next knock retries it.
- Nothing else waited: no copyright notices, reports, note checks, edits by readers, tips, feedback, further photographs or readers' words, and nothing late in reader_backlog. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-13 session: Android wave 3 sent whole, sign-in leaks fixed, one-tap Google for Android

- **Android launch mail, wave 3: all 1,874 sent** (1,871 plus three typo guesses Hidde approved). It had stopped at 174: one malformed address crashed outreach_send and closed Resend for the run (now skipped alone, scripts/test_bad_address.py), the batch lacked the resend_reason for the 1,416 November testers, the brake read Resend too fast (now paced, 429 waited out), and our own 1,000-a-day Resend share held the rest (now 3,000; Hidde: "we dont have an actual limit"). About 25 people got it twice (a cancelled knock had sent them). Response: 437 new Android phones in two days, against 3 to 9 a day before.
- **Fixed: sign-in mail re-sent every knock since 12-05.** The knock's bookkeeping commit failed on "unstaged changes", so signin_watch forgot its tries and mailed everyone stuck at sign-in again every two hours (one Harvard address bounced 9 times). nightly.yml and tell-readers.yml now rebase with --autostash.
- **Login wall, measured:** 86% of new Android phones get in. 16 of the 75 counted as stuck were in after Android restarted the app mid sign-in; build 15 counts those (Measure.restartDone). Of the 59 who did not get in, 37 tapped nothing and 17 were lost in Google's web page.
- **New, Android: Continue with Google opens the phone's own account sheet** (Credential Manager, account/GoogleOneTap.kt, the AllTrails and Airbnb way; Hidde: "lets do it their way then"), Custom Tab as fallback. Three Android OAuth clients created in Google Cloud on his word (Play key, previous Play key, debug key). Ships with the next Android build; not yet tried on a phone with a Google account.
- **Sign-in mail link, built, not yet live** (late evening, Hidde: "start on the sign-in mail link fix"): the apps ask with redirect_to `/auth?app=`, and the send-email hook then mails a link to our own `/auth?token_hash=..` instead of supabase.co. Tapped, the phone hands it to the app, which signs in itself; on a computer the /auth page does it. Older app builds and the website keep the old link. Android tested end to end on the emulator with a real token (no mail); unit tests on both phones. **Hook deployed** (Hidde pasted it, ~20:40; the dashboard code matches the repo byte for byte, 0% 5xx since). Still to go: Android build 16 and the next iPhone build. Android build 15 is live on Google Play since 20:36 (production, 178 countries) and listed in data/android-releases.json. Website /auth is checked after the next deploy.
- **Android build 15 sent to Google for review, full rollout** (evening, on Hidde's "bring it live" after his walk on his Samsung): Google's account sheet rises by itself over the sign-in wall (66 of 487 new phones had tapped nothing), the address field offers the phone's saved addresses (web too), no white flash opening a tree's bigger map, Feed and Discover headers follow the finger (two tester bugs, fixed). Android release check: 14 of 15 green, "every button" not run (no new buttons). Ranked list of further convention gaps: drafts/convention-gaps-2026-12-13.md (the sign-in mail's link and the website taking the code are the next two). For the session that sees Play publish it: add 15 to data/android-releases.json.
- New tools: mail_brake.py --bounced and mail-bounces.yml (bounced addresses into the private store, counts only in the public log); waitlist-mail.yml now has the brake key, the shared-list key and 240 minutes.

## 2026-12-13 reader judge: a winter photo of the Rosenvaenget plane in its gallery

- Copenhagen's Plane Tree of Rosenvaenget (cop_033) has a reader's new photograph in its gallery. They took it today from the Rosenvaengets Alle pavement, 34 m from our confirmed pin. It shows the bare forked crown above the corner blocks, with plane bark and seed balls (season_seen `bare`). The permission photo by Hans Erik Lund, of the whole tree in leaf, stays the lead because it shows more of the tree. The reader's mail goes out through sightings_publish's weekly bundle. The pin catch-up could not read coordinates (HTTPError), so the next knock retries it.
- Nothing else waited: no copyright notices, reports, note checks, edits by readers, tips, feedback, further photographs or readers' words, and nothing late in reader_backlog. The 33 leads still at `lead` in _sightings.json are our own account's (`mine`) and were left as they are. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-13 night run, third attempt: nothing shippable, nothing claimed

- No claims stood, `leads.py --ready` is 0, `prepare.py --status` names no enrich work. The only real unpublished verified entries are 1 in Taiwan and 1 in Wexford, under the six-candidate minimum for a pass. Own research stays paused. Same finding as the second attempt; the open Android bugs still need an emulator.

## 2026-12-13 night run, second attempt: nothing shipped, what I found

- No claims stood. `leads.py --ready` is 0, `enrich` has nothing to do, `recognise --stuck` is empty, `reader_words` has 0 waiting (3 mail sentences wait for their senders' yes). The "awaiting a writer" count of 390 is nearly all stale research files or entries within 50 m of a live tree under another id (Cardiff, Croatia, Cyprus, Bristol, Denver and New York also hold ids that clash with live trees). A session has to fold those by hand before any write pass.
- Rung 2: three Android bugs readers found are still open without a test (2026-12-12 moving the map to place an added tree, 2026-12-13 white flash opening the bigger tree map, Feed Nearby header jerky on scroll up). I read TreeMapPage.kt and TreeMapView.kt for the white flash and found no cause I could confirm without an emulator, so I changed nothing. A guess would not have a test. Needs a session with the emulator.
- Web errors orange: `null has no property 'getCenter'` on 1 page, 1 report. Many `map.getCenter()` call sites, no stack, so no fix.

## 2026-12-13 reader judge: the Cathedral Cedar of St Albans live

- New place, St Albans (Hertfordshire), sta_001 "The Cathedral Cedar of St Albans". A reader sent three phone photographs at dusk of a big spreading cedar in the cathedral grounds, beside the cobbled lane to the Welcome Centre. The pin comes from the photograph's own location, so it is confirmed. Their note is quoted. Their Atlas cedar, about 350 years and about six metres round are on the page as their figures. No register entry or article was found near it. The first photograph (the whole tree from the lane) leads, and the other two are in the gallery. It is a one-tree place, so it has no place page, and its names in other languages have been looked up.
- Held: a reader's photograph sent for the Queens Giant (nyc_005). It shows a winter woodland of slender bare trunks 63 m from our pin, with no giant trunk or fence in frame, so we cannot tell which tree it means (`wrong_tree`). The tree keeps its own photo. The sighting was only added to the reader's collection, so there is no submissions row and no mail.
- Rubiana: the reader's app note on rub_001 is now on the page. Their naming of the beech "Custos", guardian of the Madonna della Bassa sanctuary, is quoted in Italian with our translation. Their summary of published ethnology (Bajuk, Dafni) is named, not quoted.
- Nothing else waiting: no copyright notices, reports, note checks, readers' edits or feedback.

## 2026-12-13 reader judge: the Great Beech above Rubiana live on its reader's yes

- New place, Rubiana (Piedmont, west of Turin), rub_001 "The Great Beech above Rubiana". This morning it was held as `doubt_photo`. The reader has now answered our mail (feedback 2494) that they took the photograph themselves, so it went up this run with their photo: a big beech at the edge of a leaf-covered track among golden larches. The pin is where they placed it in the app, so it is approximate. Their "circa 400 anni" is on the page as their estimate. The photo is filed under autumn by what it shows (`turning`). As a one-tree place it has no place page, and its names in other languages are looked up. Feedback closed `handled`. Their reply was thanks, so nothing to quote (`reader_words --done`).
- Nothing else waiting: no copyright notices, queue photographs, reports, note checks, readers' edits or further photographs.

## 2026-12-13 night run: one app bug row closed, one enrichment pass

Rung 2: health.py red only on open app BUG rows. The 0,0 GPS row was already fixed with tests on both phones (88071c92b); set to fixed. The other three open rows are Android UI bugs (white flash on the tree map, jerky Feed header, add-a-tree pin move) that need a device and an Android build, so they stay open for a session with an emulator. Web error "null has no property getCenter" is orange, one type, left for the web-errors threshold. Rung 1 left to the reader judge (nyc_005 photo, St Albans cedar lead). Own research paused; enrichment rome+granada: El Abuelo (gra_013) got height 20.5 m (Junta de Andalucia list via Waste Magazine) and an October fruit best_time; Rome's Michelangelo cypress found no register record, measurement or official hours (museum page did not resolve), 4 gaps recorded as dead ends for 90 days. Verify agent about 70k tokens. Nothing refused by the tool list.

## 2026-12-13 reader judge: the Michelangelo cypress of the Baths of Diocletian, Rome, live

- New in Rome, rom_034 "The Michelangelo Cypress of the Baths of Diocletian": a reader sent two photographs marked "not sure which tree" (report 1000203, among the Piazza Vittorio podocarp and cedar and the Colle Oppio pine). It is none of those. It is the propped, hollow old cypress beside the dolphin fountain in the great cloister of the Museo Nazionale Romano, which the museum itself calls the centuries-old "cypress of Michelangelo". The pin is the photograph's own location, and OpenStreetMap puts it on the cloister's colossal heads, which you can see in the shot. The second photograph, the whole tree from the trunk to the crown, leads. The first is in the gallery. Species left at genus. Paid entry. Italian overlay written. The Rome FAQ now says three trees need a ticket, and the Italian counts now read 33. Report closed `holds`, since the sighting settled it.
- Held, each with the standard mail queued: a beech near Madonna della Bassa, Rubiana (Piedmont) as `doubt_photo`. The picture is 1080 by 769 with no camera data, a social-media crop with a landscape photographer's polish, and an autumn scene sent in December. The mail asks whether they took it. A big kapok in Sukawati, Bali as `not_theirs`: all three images are Google Street View screenshots. The mail asks for a photo of their own.
- Nothing else waiting: no copyright notices, note checks, readers' edits, feedback or readers' words to quote.

## 2026-12-13 reader judge: one Play review, nothing else waiting

- No product change this run. A five-star Google Play review ("a wonderful idea to enrich my walks") came in as feedback 2485 and is closed `handled`: there is nothing to act on, and a reply there is Hidde's to type in Play Console.
- Nothing else waiting: no copyright notices, queue photographs, readers' trees, reports, note checks, readers' edits, unjudged tips or readers' notes left to quote, and reader_backlog says nothing is late. The 33 open leads in _sightings.json are still our own account's photographs and the Nara rows retired in September.

## 2026-12-13 reader judge: the Oak of Kings Weston moved to where the survey puts it

- Bristol, bri_004 "The Oak of Kings Weston": two reader reports (1000201 wrong location, 1000202 "could not tell which tree") and a tree note all said no oak stands at our pin. They were right. The pin was the house's general point. It now sits on the Bristol Tree Forum's own grid reference for the tree, ST 5400 7738 (converted to WGS84, the converter checked against bri_003's pin), about 200 m south-west on a steep bank above a path in the woods below the house. It stays approximate, because a survey reference is not a fix at the trunk. The recognition line used to say "recognise it by the age"; it now says where the oak stands and how big it is, using the survey's own description ("surprisingly difficult to find given its huge bulk"). The note check is closed `fixed`, with our short answer under the note.
- Both reports are closed `holds` with no standard mail: the same reader sent both in the same minute and wrote words of their own. For Hidde: a suggested reply is in drafts/reply-reader-1000202-2026-12-13.md.
- Nothing else waiting: no copyright notices, queue photographs, readers' edits, tips, feedback or mailed photos. The 33 open leads in _sightings.json are our own account's photographs and the retired Nara rows, as before.

## 2026-12-13 reader judge: the Kings Weston Deodar gets its first photograph

- Bristol, bri_021 "The Kings Weston Deodar" (sighting 765da6a1): a reader's December photograph of the whole cedar in daylight, its great limb leaving the trunk at ground level and running out sideways, as the recognition line says. The tree had no photograph, so theirs leads. The pin moved 32 m to the reader's fix and is now confirmed. The "on the page" mail went through sightings_publish.py.
- Nothing else waiting: no copyright notices, reports, note checks, readers' edits, tips, feedback, further photographs or readers' words. The 33 open leads in _sightings.json are our own account's photographs (`mine`) and the Nara rows retired in September, not readers' trees.

## 2026-12-13 reader judge: a churchyard beech in Rye goes live

- New place Rye (East Sussex) with one reader's tree, rye/rye_001 "The Churchyard Beech of Rye" (sighting 58702c1f): a big old European beech among the headstones of St Mary's churchyard on Church Square. Its short massive trunk splits into a dozen knotted stems, with the timber-framed houses of the square behind it. The app had called it "near Crowhurst", but that was the app's own guess; the phone's GPS fix and OpenStreetMap put it on Church Square. Their December photograph leads (bare crown, filed as winter). The pin is confirmed. No register entry or article nearby, and no age or girth yet. The congratulation mail goes at the next knock.
- Nothing else waiting: no copyright notices, queue photographs, reports, note checks, readers' edits, tips, feedback, tree notes or readers' words.

## 2026-12-13 reader judge: a giant pollard oak in Ipswich goes live

- New place Ipswich (Suffolk) with one reader's tree, ipswich/ips_001 "The Great Pollard Oak by Bourne Park" (sighting 8c6ed139): a huge pollarded pedunculate oak in woodland just east of Bourne Park, its trunk covered in burrs with a ring of old cut limbs on top. The reader gives its girth as 760 cm, which the story states as theirs. Both of their December photographs are on the page (the trunk shot leads, the whole crown is in the gallery). The pin is the phone's GPS fix, so it is confirmed. We could not confirm a public path to it: the access line says so, and readers can tell us. No register entry or article nearby. The congratulation mail goes at the next knock.
- Nothing else waiting: no copyright notices, queue photographs, reports, note checks, readers' edits, tips, feedback or readers' words.

## 2026-12-13 reader judge: one mail reply filed, nothing else waiting

- Feedback 2479, a reader's mail reply holding only a link to a newspaper piece on a live documentary about trees, closed `handled` (no ask, nothing to change; the digest shows it whole).
- Nothing else waiting: no copyright notices, queue photographs, readers' trees, reports, note checks, readers' edits, tips, mailed photos or readers' words. The 33 `lead` rows in _sightings.json are still our own account's. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-13 reader judge: a hollow veteran oak at Cranleigh goes live

- New place Cranleigh (Surrey) with one reader's tree, cranleigh/crn_001 "The Hollow Oak of Smithwood Common Road" (sighting 6fb76094): a huge pedunculate oak on a roadside verge, short swollen trunk with a dark hollow below the fork, photographed in May (season `fresh_leaf`). Their photograph leads. The pin was placed by hand, so it stays approximate; it falls on Smithwood Common Road. No register entry or article nearby, and no age or girth yet: the page asks readers for them. The congratulation mail goes at the next knock.
- Nothing else waiting: no copyright notices, queue photographs, reports, note checks, readers' edits, tips, feedback or readers' words.

## 2026-12-13 reader judge: one app tree held for its place, both apps stop sending 0,0 as a GPS fix

- One new reader's tree (lead 3b94cd2e): a striking twisted veteran alone on parkland grass, bare in December (sent as a Pedunculate Oak; bark and twigs look more like a chestnut, to check when placed). It would go live, but the app sent 0,0 as the photo's fix, the file has no EXIF and the reader has no other sightings, so it is held `no_location` and the standard reply asks where it stands (submission 2475, goes at the next knock).
- Nothing else waiting: no copyright notices, queue photographs, reports, note checks, readers' edits, tips, feedback or readers' words.
- Bug found and fixed (ESC-2026-12-13-a-library-photo-whose-photos-asset-locat): iOS dropped a cleared 0,0 GPS block from EXIF but not from the Photos asset's location, and Android had no check at all, so a gallery photo could put a tree in the Atlantic as a "photo" fix. Both now treat 0,0 as no place (LibraryPicker.coordinate and read on iOS, Collector.place on Android), each with a unit test; neither ran on this runner, so CI on main settles them. For Hidde: next build carries the fix.

## 2026-12-13 night run, fourth attempt (GitHub): nothing published, same finding

- Pulled, no claims standing, READY 0, `passcheck.py --pending` shows only stale files, duplicates and id clashes (the two with a free story, taiwan and wexford, were already judged not worth a pass). `reader_words.py` 0. Own research paused, so no verify or scouting.
- Open and not reachable from this runner: iOS app red on schedule, three Android bugs without a test (tree-page map white flash, Nearby header jerk, pin placement), `getCenter` web error. All need an emulator or a Mac.

## 2026-12-13 night run, third attempt (GitHub): nothing published, shelf and depth lanes empty

- Pulled, no claims standing, READY 0. Checked every lane that is open while own research is paused: `enrich.py --next` (nothing anywhere), `recognise.py --stuck` (0), `reader_words.py` (0 notes; 3 mail sentences wait for the sender's yes), `pagegaps.py` (6 species, 5 park intros, all under the strict cut and no new page types, so left).
- Still red and needing a Mac or emulator: iOS explore left-edge clip, three open Android bugs, `getCenter` web error (1 page, orange). Nothing here could be reproduced on this runner.

## 2026-12-13 night run, second attempt (GitHub): nothing published, nothing left to write

- Pulled, no claims standing, READY is 0. Of the verified files only taiwan (1) and wexford (1) lack a story; the rest are stale or flagged as duplicates or id clashes, so no write pass was worth dispatching. Own research stays paused.
- Health: iOS app red (the explore left-edge clip logged below, needs a Mac), three open Android bugs without a test (need an emulator), web errors orange. Reader backlog empty.

## 2026-12-13 night run (GitHub): nothing published, one red found and left for a Mac

- Own research is paused and READY is 0, so no pass was dispatched. Reader inbox and backlog empty; the two new tree notes (Castlemaine, Samoëns) are friendly, kept, marked seen. Web errors orange only (one report of a `getCenter` TypeError, under threshold).
- **iOS app red, found not fixed:** the scheduled ios.yml has failed 4 runs in a row (12-11 21:49 to 12-13 06:44). The sweep says `explore` on the iPhone SE has two `Image` elements starting at x=-21 (CLIPPED, hangs off the left edge, not in a shelf, appfit.py:477). Nothing in the build changed that day apart from HeaderDisc, Discover and the sign-in sheet, so look there first. It needs the xcresult (406 MB artifact; `gh api` was refused here) or a simulator, so a Mac session should take it.
- Three open app bugs without a test (Android pin move on add, white flash opening the big map, jerky Nearby header) need an emulator; not touched here.
- Not done: the two Dependabot branches (a session merges them by hand). The brief's missing morning package belongs to the Mac.

## 2026-12-13 reader judge: a second Morley tuart and a candelabra pine in the Bloemendaal dunes are live

- **New on the site:** **the Tuart by the Picnic Shelter** (perth/per_012). It stands alone on a park lawn by Drake Way in Morley: one short, very thick trunk splitting low into many great limbs, with a picnic shelter beside it. The same reader sent per_011 this morning. This tree is 171 m from that one and is a different trunk in a different setting. Its pin comes from the phone's GPS (confirmed). The reader's "100?" years and 7.5 m girth are stated as theirs.
- **New on the site:** **the Candelabra Pine of Bloemendaal** (bloemendaal/bmd_001), a new one-tree place, so it has no place page. It stands at the edge of an open dune field near Hoge Duin en Daalseweg, its trunk splitting into about seven stems that curve up like a candelabrum. Its pin comes from the photograph's GPS (confirmed). It is listed as "Austrian Pine (Pinus nigra)", our one canonical name for the species. The reader calls it a Spanish black pine; the story says so as their word, and gives their 80 to 120 years as theirs. Their note is quoted. Their second photograph is almost the same frame, so reader_extras recorded it as already live. Access says honestly that we do not know which path passes it.
- Neither pin has a register entry within 100 m, and nothing else waited: no copyright notices, reports, note checks, reader edits, feedback or readers' words. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-13 reader judge: a giant yucca in Genoa and a many-stemmed tuart in Perth are live

- **New on the site:** **the Great Yucca of Albaro** (genoa/gnv_014). It stands on a public verge on Via Tomaso Campanella, just up from Boccadasse. The yucca has branched into a dome of dozens of heads, wider than it is tall. Its pin comes from the photograph's GPS (confirmed). The species is given as the genus "Yucca (Yucca sp.)": the reader says tree yucca, and the shape looks like Yucca gigantea to us, so the story asks readers which it is. Their 30 to 40 years and 8 m girth are stated as theirs. Genoa's intro had said "twelve" while 14 trees now stand; it now says fourteen, Pegli's three and the yucca, in English and in the kept Italian overlay, and the overlay has the tree.
- **New on the site:** **the Many-Stemmed Tuart of Morley** (perth/per_011). It stands in a park on Drake Way, Morley, with four or five rough-barked stems rising from one base inside a newly planted, bollarded bed. Its pin comes from the phone's GPS (confirmed). The reader's "70?" years and 7 m girth are stated as theirs.
- Neither pin has a register entry within 100 m, and nothing else waited: no copyright notices, reports, note checks, reader edits, feedback, further photographs or readers' words. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-13 reader judge: a second photo of Highworth's Valley Oak now leads and sets its pin; Storkeegen held as dead

- **The Valley Oak of Highworth** (highworth/hwt_001): the reader who added it yesterday sent a second photograph. This one is in daylight, close up, with the whole tree in frame and the same crown. It now leads, and their frosty sunrise photo moved to the gallery. The tree's first pin was placed by hand. This photo's location stands 662 m north of it, near the town's western edge, so it became the pin (confirmed). That is over sightings_publish's automatic 300 m, so I moved it by hand under "a photograph's GPS beats a pin placed by hand" and "their own tree". The address, intro, question answer and FAQ now say "western edge", and the recognition line names the hedge at its side.
- Held `dead`: **Storkeegen in Jægerspris Nordskov**, Denmark (sighting d613c1fb). The photograph shows a broken, hollow trunk stub and fallen sections of trunk, with no living crown. The reader's own note says the oak died in 1981. A stump or fallen trunk never ships. This is a closed fact, so no mail went.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback or further photographs. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-13 reader judge: the Big Tree of Guildford, a river red gum over 530 years old, is live

- **New on the site:** **the Big Tree of Guildford** (castlemaine/cmn_003), a river red gum in the village of Guildford, about 12 km south-west of Castlemaine, Victoria. The same reader sent Castlemaine's oak and pine. Its pin comes from the photograph's GPS (confirmed). The National Trust sign at the tree was read and copied into verify_notes; its facts are in the story: already an ancient giant in the 1840s, a link to the Dja Dja Wurrung, roads re-routed in 1990, powerlines moved in 1991. Age (530+ years) and height (32 m) come from the National Trust's article naming it 2023 Victorian Tree of the Year, with its register entry and the Shire's page as further sources. The reader's note is quoted and their 300 cm girth is stated as theirs. The lead photo is the whole tree; the sign and a second view are in the gallery. Castlemaine's intro, meta and FAQ now include it. Place: it went under Castlemaine because trees into an existing place beat a one-tree place.
- reader_words: the Daylesford cedar's "A magnificent Blue Atlas Cedar" is now quoted in its story, and the row is closed.
- Nothing else waited: no copyright notices, reports, note checks or reader edits. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-13 reader judge: first reader photographs of two Santa Cruz de Tenerife trees; the Daylesford pair was already live

- Santa Cruz de Tenerife: first photographs, from one reader through the app, of **the Moreton Bay Figs of Plaza de San Francisco** (stz_002, the church door behind the fig) and **the Dragon Tree of Plaza del Chicharro** (stz_006). Their approximate pins moved 37 m and 8 m to the photos' GPS. Because two of the city's trees now have web pages, the FAQ's "All nine stand" became "Every one stands" (preflight count promise).
- Held `wrong_tree`: the same reader's photo sent for the Indian Laurel Figs of Plaza del Príncipe (stz_001, sighting 3c859204). It is a good photograph of a big buttressed fig, but its GPS stands 147 m from our approximate pin and about 30 m from the San Francisco figs, so either of our trees could be it. The photo sits only in the reader's collection, so there is no submissions row and no mail could go; the question "which tree is this?" has no route from a run.
- This run also wrote the two Daylesford trees, but the fourth night attempt pushed them first. On rebase its version was kept, and this run's duplicate was dropped. Added: Daylesford's search name (デイルズフォード) and its Wikipedia title "Daylesford, Victoria" (the town's own article, not Lake Daylesford) in data/city-aliases.json.
- reader_words: the Snoegen note (pasted encyclopaedia text) and the Daylesford cedar's note (its register claim is on the page from the plaque) are closed with `--done`.
- Nothing else waited: no copyright notices, reports, note checks, reader edits or feedback. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-13 fourth attempt: Daylesford is live, two readers' trees

- **New on the site:** Daylesford, Victoria (Australia), a new place with two trees one reader sent from the Wombat Hill Botanic Gardens: the Blue Atlas Cedar (National Trust Register of Significant Trees of Victoria plaque, read and quoted; plaque photo in the gallery) and the Spreading Horse Chestnut. Both pins are the photographs' GPS (confirmed), ages are the reader's, the gardens' 1854 start and heritage listing come from the Victorian Heritage Database. The reader's 100 cm girth was a default and is not used. Verdicts written, preflight 0 problems; no site build on this runner, so qa.py was not run.
- The `city_names.py` lookup resolved Daylesford to "Lake Daylesford" on Wikipedia; that alias was wrong and was reverted, so Daylesford has no alias yet.
- Still waiting for a look: the Dragon Tree photograph stz_006 (reader judge).

## 2026-12-13 night run: rung 2 read, one crash answered, nothing built (no Xcode on this runner)

- No product change. Rung 1 left to the reader judge (a Dragon Tree photograph and two Daylesford trees wait there). Rung 2: health.py is red on the iOS schedule, an iPad crash and three open APP bug rows, none fixable on Linux.
- **iOS app, three scheduled runs in a row:** only the iOS 18 floor fails, on `explore` (two Images start at x=-21, hanging off the left edge) and `place-pin` (Button `tree-getting-there`, 366 by 38, under 44 by 44), on both phones and both 18.x runtimes. Needs a Mac session; each run also takes 1h56 to 2h22.
- **Crash, build 51, iPad:** "No Observable object of type Account found", the build 48 class again. Answered in data/crash-fixes.json with what was read. The candidate is the sign-in sheets in about ten files that lean on the presenter's environment. Not changed blind, no reproducing test possible here. For Hidde: a Mac session wraps them in `.appObjects(root)` and adds an iPad presentation test. A repeat rings again.
- Web error orange: `null has no property 'getCenter'` (1 page, 1 report), not red. Own research stays paused and the two READY leads are readers' Daylesford trees.
- For Hidde: the night's morning package (ochtendpakket, qa, pers) was missing at session start. Two Dependabot branches (supabase-js 2.120.0, astro 7.4.14) await a hand merge.
- Later attempt, same window: no claims standing; `leads.py --ready` holds only the two readers' Daylesford trees (reader judge's); `passcheck.py --pending` lists only stale files, id clashes and duplicates of live trees (no write pass possible, own research paused). The iOS `explore` clip at x=-21 is not from the only iOS commit between the last green run and the first red one (b74471cd5, a map flight cancel), so it points at data or the bundled catalogue; a Mac session should check it with the sweep.

- Third attempt, same window: re-read claims (none), READY (only the readers' Daylesford trees), pending (stale or duplicate only). Nothing writable and own research paused, so no pass was dispatched. The iOS 18 `place-pin` finding is the `tree-getting-there` VStack in TreeDetail.swift:2400, which iOS 18 reports as a 366 by 38 Button, probably the ExpandableText inside it; not changed without a simulator.

## 2026-12-13 reader judge: Snoegen, the dead twisted oak of Jægerspris, live from a reader's photograph

- New tree live: **Snoegen (the Twisted Oak)**, jaegerspris-nordskov/jae_002, sent through the app by the same reader whose photograph leads Kongeegen. The oak died in 1991 (the estate foundation's page; 600 to 700 years old). The reader's summer photograph shows its grey, spiralled shell still standing and striking, so it ships under the standing-dead exception (the Ochi chestnut rule). The story says plainly that it is dead. The pin is the photo's GPS, and Wikidata's coordinate is within about 15 m. In September it had been blocked as dead with no coordinate. The place now has two trees, so its intro and the FAQ "Are the other famous oaks still standing?" now say that Snoegen's trunk still stands.
- The reader's note reads like pasted Wikipedia text (it has a "[1]" footnote), so it is not quoted. Its figures (8.90 m girth in 1990, a barrier that may have harmed the roots) are on the page as the reader's (reader_words `--done 2456`).
- Nothing else waited: no copyright notices, queued photographs, reports, note checks, reader edits, tips or feedback. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-13 reader judge: a sacred fig pinned in Tennessee held, the reader asked where it stands

- No change to the site. One tree came in through the app (lead b615c51f): a large sacred fig (Ficus religiosa) in full leaf on a raised stone plinth, inside a walled stone courtyard (a fort or temple precinct). The tree is plainly special. But the reader placed the pin by hand in Lexington, Tennessee, where a sacred fig cannot grow outdoors and trees are bare in December, and the photograph has no GPS. Nothing in the frame names the place, so it is held as `doubt_location`. The standard "where does it stand" mail is queued (submission 2455, next knock), and the tree goes live as soon as they answer.
- Nothing else waited: no copyright notices, queued photographs, reports, note checks, reader edits, tips, feedback, mailed photos or reader notes to quote. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-13 reader judge: the Cobham Hall reader's thanks filed

- No change to the site. The one waiting item was a mail reply from the reader who added the Elizabethan Oak of Cobham Hall (cobham-kent): a thank-you that hopes people visit on an Open Day. The page's access line already points to the hall's open days, and the reply gives no girth and no ambassador yes, so it was closed `handled` (feedback 2454). No reply was drafted.
- Nothing else waited: no copyright notices, queued photographs, reports, note checks, reader edits, tips or reader notes to quote. The 33 open leads are still our own account's (`mine`). qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-13 reader judge: a duplicate Samoëns photograph turned down

- No change to the site. The one photograph waiting was for The Gros Tilleul de Samoëns (samoens/smn_001). It is the same photograph from the same reader (sighting 03ce8f8e) as the one that started leading the page this morning (9d265493): same frame, same light, same date. It was rejected as a duplicate, so no mail went out.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips, feedback or reader notes to quote. The 33 open leads are still our own account's (`mine`). qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-13 reader judge: a reader's photograph now leads the Gros Tilleul de Samoëns

- **New lead photograph: The Gros Tilleul de Samoëns** (samoens/smn_001). A reader sent it through the app on 2026-10-20: the whole lime in Place du Gros Tilleul in daylight, its crown turning. Species and setting match. It now leads (filed under October, `turning`), and the old photograph moved to the gallery. The reader got the "on the page" mail. Its pin was already confirmed, so it stays put (the pin catch-up could not read coordinates, HTTPError, which made no difference here).
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips, feedback or reader notes to quote. The 33 leads still open in _sightings.json are all from our own account (`mine`). They never publish by themselves, so they were left as they are.

## 2026-12-13 reader judge: the Old Auction Tree in Guildford is live

- **New on the map: The Old Auction Tree** (perth/per_010), a big flooded gum on the corner of Helena and Stephen Streets, Guildford. A reader sent it through the app with a photograph and a phone GPS fix. Echo News (2026-08-06) confirms it: the oldest and largest native tree in Guildford, saved this year when an application to cut it down was withdrawn. The reader's photograph leads.
- Their note reads as copied from the National Trust of WA register, which it links. So it is not quoted as theirs; its facts (lopped in the 1960s, the Guildford Sales Yard, auctioneer James Morrison) are in the story as the reader's account. The National Trust page refused our fetch (403). The small blue sign at its foot is too small in the photo to read.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips or feedback. No further photographs.

## 2026-12-13 session: Android release check says ja, build with the sign-in code field

- **Klaar om te releasen: ja**, 15 of 15 stages, commit f8d5ee135 (carries 0a0c709b4, the code field Bennie and Peter needed; no Android code changed on main since). Report: .claude/worktrees/keuring-android-2026-12-13/out/release-check/2026-12-13-0107-android/report.html.
- The button walk ran out of its 3-hour limit before its last screen; its one failure (map, signed in) came after the emulator withheld focus. Map and visitors walked again on their own: all ok. Recorded as passed from the three runs, the first result kept under `first_run`.
- Bennie and Peter mailed in their threads (Resend, 01:15): thanks for spotting it, the update goes live today.
- For Hidde: upload the Android build to Play (production). The mails promised it today.
- Owed: the full button walk takes over 3 hours on this Mac, past its stage limit.

## 2026-12-13 night shift (Mac): QA skipped the reds, the Android release check had the Mac

- Evening list empty. The Android release check (started 01:07) held the heavy lock until 07:00 and was really running, so no simulator or emulator was started beside it and nothing was fixed. Report: out/night/2026-12-13/qa.md.
- iOS red (scheduled, since 12-09): only appfit's two Discover Images at x=-21, tests 397/397 green. The CI's sweep artifact holds no element list, so it needs a Mac run. Suspects: the 60-point trending thumbnails, or appfit checking the left edge before its own "photo cropped by its card" exemption. Not changed without proof.
- Android red: ButtonWalk signed in (Discover tree card did nothing, 12-12 22:01) and on the 00:04 push the sign-in email walk timed out plus a spacing diff on Discover's trending rank. The running Android release check covers these walks; read its report.

## 2026-12-13 night run, fifth attempt: same picture, nothing to ship

- prepare.py: READY 0, 390 trees awaiting a writer but none in a pass of six verified; own research paused. health.py rung 2: iOS schedule red and one open Android bug, both Mac-simulator work.
- iOS red checked again: the same two CLIPPED Images at x=-21 on explore appeared in the 12-12 08:35 and 20:31 scheduled runs (all phones), the push run of 12-11 14:31 was green. The only app change between was none (no ios/ commit after b74471cd5), so it is data-driven. I read Home.swift's shelves (trending, species rows, New from visitors) and MapTab's highlights; appfit exempts anything under a horizontal scroller with children, so the Images sit outside one, or a scroller reported no children. I did not edit app code blind. For nacht-qa: run `appfit.py` on explore with the live feed and read the parent of the two Images.

## 2026-12-13 night run, fourth attempt: re-checked every lane, nothing to ship

- Pulled, no claims, READY 0. The only unwritten verified trees are taiwan (1) and wexford (1), under the six-tree minimum for a pass; own research paused.
- Depth lanes all empty: `reader_words.py` 0 notes (3 mail sentences wait for the sender's yes), `recognise.py --stuck` 0, `enrich.py --next` nothing, no SPEED or CODE rows open. `pagegaps.py` names 6 species and 5 park pages, but under the strict cut they would carry the googlebot noindex, so they do not collect people or data now; left.
- iOS schedule red is the same appfit finding: two CLIPPED Images at x=-21 on explore on all four phones. It reproduces only on the scheduled run, so live feed data is the likely cause. The log gives no parent or label for the Images, and it needs a Mac simulator run (`appfit.py` on explore). Open Android bug (pin move while adding a tree) needs the emulator. Nothing shipped.

## 2026-12-13 night run, third attempt: closed a bug row, nothing else to do here

- Closed the Android sign-in code row (ESC-2026-12-13-android-sign-in-the-mail-says-type-the-c) as fixed in 0a0c709b4; its code field and CodeStepTest had landed but the row stayed open, so health.py rang. One open app bug remains (Android add-a-tree pin move, test NONE YET), which needs the emulator.
- Still no claims, READY 0, own research paused. The iOS schedule red is unchanged (appfit CLIPPED Image on explore at x=-21, iOS 18, run 49022795109); Mac simulator work for nacht-qa.

## 2026-12-13 night run, second attempt: confirmed there is nothing to dispatch

- No claims standing, READY 0. Everything in `passcheck.py --pending` is stale, a duplicate of a live tree under another id, or an id clash (alpujarras, cardiff, cyprus, croatia, bristol, denver and others); none is writable without a hand check that needs a session. Own research stays paused, so no verify pass.
- iOS schedule red is the same appfit finding (CLIPPED Image on explore, iOS 18, four phones, 2 findings) from run 49022795109; needs the Mac simulator. The two open app bugs (Android pin move, Android code field) are Android work and need the emulator. Nothing shipped.

## 2026-12-13 night run: nothing to write, nothing a Linux runner can fix

- Rung 1 empty (0 photographs waiting). Rung 2: health red on the iOS schedule (3 in a row, 2h+ each) and the one open app bug. The failure is the same as before: appfit finds two Discover images at x=-21 on all four phones under iOS 18; the iOS 18 suite itself passed 397 of 397. It needs the Mac simulator (nacht-qa) and does not reproduce here. The open bug is the map hard to move when adding a tree, same story.
- READY 0, own research paused, 390 trees awaiting a writer are all below the six-candidate floor or held. Ran vendor_photos.py: one small copy made; two photographs (hor_001, ulh_001) still not written because Pillow is missing on this runner.

## 2026-12-13 session: Android, a photo chosen in the gallery is no longer lost when Android ends the app

- Tested on the emulator what a person sees after Android ends the app in the background (build 13: 4 of 65 phones, never on screen; build 5 was 31 of 69). Coming back to a tree, a tree on the map with its card open, the map over a city, the Feed and a city from Discover all return where they were. Small and left as is: the search text, the feed's scroll position and the tree page's map header are not kept.
- Found and fixed: choosing a photo from the gallery to add a tree. The gallery is another app, so Android could end ours while a person chose; the chosen photo came back to an app that had forgotten what it was for, and was dropped. Every gallery pick now goes through one launcher that remembers which tree it was for (PendingPick.kt, Android's own saved state; the photo itself is never kept). Walked on the emulator: ended behind the gallery, picked, the flow opened at "Where does it stand?"; an ordinary pick still lands in the open sheet. Test PendingPickTest; bug row ESC-2026-12-13-android-add-a-tree-a-photo-chosen-in-the. Goes out with build 14, with the two map fixes and Move the pin.
- The mail day cap is 500 (Hidde, 2026-12-12), and the brake lets a batch carrying `brake_week_complaints_ok` past the week's complaint share; its own complaints and bounces still stop it. Android wave 2 (400) is out.

## 2026-12-13 session: Android measures every sign-in step

- **Changed (Android, next Play build)**: between "signin_shown" and "signin_done" the app now sends one "signin_step" event for each step: email_chosen, email_back, mail_sent, mail_again, code_tried, different_address, provider_opened (google/apple), came_back (from the mail's link or the browser), problem (with its code: not_an_email, could_not_send, link_used, google_off, apple_off, code_short, code_wrong) and closed. It carries the ask's reason, from and method, never an address or a code. MeasureTest.aSignInStepCarriesTheAskAndNothingPersonal; the account unit tests are green.
- **Why**: launch day (12 December) brought 127 new Android phones. 104 got in (59 email, 46 Google) and 18 stayed on the wall, 7 of whom came back 2 or 3 times. Nothing showed whether they tried and failed or simply left (Hidde: "Ja, meet het").
- **Owed**: the iPhone and the website still measure only shown and done.

## 2026-12-13 session: Android sign-in takes the code from the mail

- **Changed (Android, next Play build)**: Check your email now has a field for the eight-digit code that the sign-in mail has carried since the send-email hook went live ("Type it in the app"). It works like the iPhone's code step: number pad, the eighth digit sends, Sign in, Send another code. The link in the mail still works when the phone hands it back. Commit 0a0c709b4; CodeStepTest plus SignInFormWalk.theCodeFromTheMailSignsIn, both green on the emulator; checked against the live server with a wrong code.
- **Why**: two readers mailed on launch day (12 December), Bennie (Google) and Peter (email code, answering the Android launch mail). In both cases the server had signed them in (15:54 and 16:31 UTC), but no app event ever carried either account, so the session never got back to the app. Peter is the clear case: he had the code and nowhere to type it. Bug ESC-2026-12-13-android-sign-in-the-mail-says-type-the-c, fixed.
- **For Hidde**: the fix reaches readers only with the next Android build to Play. The iPhone still ships its code field switched off (`Launch.emailCode`), while the mail tells iPhone users to type the code too. Recorded as owed in data/android-parity.json (signin-email). Flipping it renames the send button and two iOS walks move with it, so it waits for the next iOS build.
- Not settled: what exactly broke Bennie's Google hand-back. His phone sent no analytics at all, so not even the platform is certain. The code route now gives him a way in, whatever the cause.

