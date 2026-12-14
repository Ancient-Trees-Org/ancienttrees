# LOG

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

## 2026-12-12 reader judge: the Devonport sequoia's finder tells us who planted it

- **Changed**: devonport-tasmania/dvt_001, The Fenton Street Sequoia. The reader who added it sent it again (sighting 16a375a7), this time with a note: they now name it a giant sequoia, call it "one of the southernmost examples of the species", put its girth at 450 cm, and say it was planted by the nuns of Our Lady of Lourdes. The story, place context and one FAQ entry now say all this as theirs. The coast-redwood question is gone, since reader and photograph now agree.
- The main photograph is the exact file that already leads the tree, so it was rejected as a duplicate. Its further photograph, a small, blurred crop of the trunk (762 px), did not go up: reader_extras.py only reads published or added sightings, so a duplicate reject closes that route. For a session: decide whether this crop belongs in the gallery (it is plainly the same trunk and fence).
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips, feedback or uncovered readers' notes. The 33 waiting leads in _sightings.json are our own account's. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 reader judge: a street-corner sequoia in Devonport, Tasmania goes live

- **New**: devonport-tasmania/dvt_001, The Fenton Street Sequoia (sighting 1be15b17, sent through the app, no note). A big sequoia on a corner of Fenton Street in Devonport, with a bench at its foot. The whole tree is in frame, and the GPS fix comes from the photograph, so the pin is confirmed. The reader wrote "Costal Redwood (Sequoiadendron sempervirens)", which mixes two species. The photograph shows tufted foliage and a swollen, spongy trunk, so it is published as Giant Sequoia (Sequoiadendron giganteum), the genus the reader named. The story and an FAQ entry say the reader knows it as a coast redwood and ask readers to settle it. The reader's age (110 years) and girth (400 cm) are in the story as theirs. No register entry, article or web record found. The photo is filed as September (its own date) with no season_seen, since the tree is evergreen. Devonport is a new one-tree place with an intro, question texts and three FAQ entries, and its names were looked up with city_names.py.
- Nothing else was waiting: no copyright notices, queued photographs, open reports, note checks, reader edits, unjudged tips, open feedback, further photographs or uncovered readers' notes. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 night run (third restart): nothing shipped, same state

- No change on the site. Pulled, no claims, 0 READY leads, `passcheck.py --pending` stale or id-colliding only, `reader_words.py` 0 waiting, `recognise.py --stuck` empty, own research paused. Health red only for the iOS schedule failure and the one open Android app bug (needs the Mac). Dependabot branches still for a session.

## 2026-12-12 night run (second restart): nothing shipped, same state

- No change on the site. Pulled, no claims, 0 READY leads, `passcheck.py --pending` only stale or id-colliding files, `reader_words.py` 0 notes waiting (3 mail sentences wait for the sender's yes), reader backlog empty, health red only for the iOS schedule failure and the one open Android place-step bug (feedback 2438, test NONE YET). Both still need the Mac: the iOS run fails inside the UI test job (xcresult artifact only), and the Android route is unknown. The Dependabot branches are still for a session.

## 2026-12-12 night run (restart after a 3-minute stop): nothing shipped, nothing was workable

- No change on the site. Pulled, no claims standing, `leads.py --ready` empty (0 READY), and `passcheck.py --pending` holds only stale files or ids that collide with live trees, so no write pass exists to dispatch. Own research is paused, so no verify pass either.
- **Rung 2 still open, both need a Mac or a repro**: the iOS schedule failure is the same one logged above (failing step ends 10:27 with exit 1 after 397 passed, 0 failed; the one error line in the log is "Failed to terminate app" in testEveryPannableMapCarriesTheRecentreControl, the sweep's explore CLIPPED images remain the likely cause). The Android place-step bug (feedback 2438, a Pixel, pin ~50 km off) still has no test: the place step (CollectSheet.kt PlaceStep, followFix) was read again and shows no new cause, and nothing in it explains a 50 km miss without the reader's exact route. Left open, test NONE YET.
- Not done: Dependabot branches (astro 7.4.14, supabase-js 2.120.0) are for a session to build and merge by hand.

## 2026-12-12 reader judge: the Brook poplar's reader writes back

- No change on the site. The reader who added the Hollow Black Poplar of Brook (bko_001) replied by mail (feedback 2439). They have more veteran oaks in and around Brook to add, and they don't know the poplar's age or what its 6 m girth means for a poplar. They think they are not the right ambassador because they move away next year, so no badge was given. Their girth was already on the page. Their earlier app send gave about 300 years, which the page shows as their estimate. The draft lets them take that age off.
- For Hidde: a suggested answer is in drafts/reply-reader-2439-2026-12-12.md (mailcheck clean). Feedback 2439 is closed `needs_hidde`.
- Nothing else was waiting: no copyright notices, queued photographs, new readers' trees, reports, note checks, reader edits, tips or readers' words. The 33 `lead` rows are still our own account's. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 night run (22:30 window): two species intros, iOS sweep finding left for the Mac

- **Rung 9**: species intros written for Oregon White Oak (Portland and Victoria trees) and Bigleaf Maple (Seattle and Vancouver trees), each from that species' own trees. Preflight 0 problems, committed locally.
- **Rung 2, not fixed, needs the Mac**: the scheduled iOS run has failed three times (12-11 21:49, 12-12 08:35, and 20:31 still going). Source unchanged since 12-11, and the unit and UI tests pass (397 passed, 0 failed). Only the layout sweep fails: the `explore` screen has two CLIPPED Image elements starting at x=-21 on iPhone SE (sweep) iOS 18.6, which hangs off the left edge. I cannot build iOS on this Linux runner, so I did not guess at a fix. A session on the Mac should run `scripts/appsweep.py` on `explore` and look at what the feed or bundled catalogue (refreshed in build 51) now puts in a rail there. Also open: the Android place-step bug (test NONE YET).
- Tree notes: 3 new, none on the closed list, marked read. Reader backlog empty, enrichment, recognition lines and country intros have nothing left. Own research stays paused, so no verify pass.
- Dependabot branches (supabase-js 2.120.0, astro 7.4.14) left for a session to merge by hand, per the rule.

## 2026-12-12 reader judge: the Cobham Hall oak goes live after its reader's yes

- **New**: Cobham/cob_001, The Elizabethan Oak of Cobham Hall (sighting 297b5a3c, held `doubt_photo` earlier today because the photo is a 540 px square with no camera data). The reader replied by mail (feedback 2438) that they took it while working at Cobham Hall. That is the yes, so the tree is live with their photograph leading. It is a huge burred pedunculate oak in the hall's Pleasure Ground. The reader's age (about 500 years) and their "reputedly there when Elizabeth I visited" are on the page as theirs. Their hand-placed pin was about 50 km off, near Brook, so the tree has an approximate pin at Cobham Hall (OpenStreetMap). The access line comes from the hall's own page: a school whose house and grounds open on selected days for guided tours. A person poses at the trunk, so the photo carries `people_subject` and stays off the Feed. It is filed `green`, with no month. Cobham is a new one-tree place with an intro, question texts and three FAQ entries. city_names.py found no Wikipedia article for it.
- **Bug, now known to be Android**: the same reply says they could not put the tree on the map on their Google Pixel and deleted the post. This is filed under the open place-step bug ESC-2026-12-12-adding-a-tree-a-reader-found-it-hard-to- (summary updated), and feedback 2438 is closed `bug`. Mac/Android work.
- Nothing else was waiting: no copyright notices, queued photographs, reports, note checks, reader edits, tips or readers' words. The 33 `lead` rows are still our own account's. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-12 reader judge: one app tree in Hilversum held, not_public

- One new tree from the app (sighting 6323d9ad, Hilversum, the note was a single word). The night photo shows the tree in an enclosed back garden: a brick garden wall, string lights on the trunk and a patio pergola. Nothing shows it can be seen from a street or path, so it is held `not_public`, with the evidence recorded on the lead. It is also slim (the reader gave 30 cm girth). The standard not_public mail asks whether it can be seen from public ground; it goes at the next knock.
- Nothing else was waiting: no copyright notices, photos in the queue, reports, note checks, reader edits, unjudged tips or feedback, and no reader words to quote.

## 2026-12-12 night run (fourth attempt): nothing shipped, state unchanged

- Same picture: no claims, READY 0, only taiwan(1) and wexford(1) unwritten, reader_words and recognise empty, vendor_photos cannot make the two missing copies here (no Pillow on this runner: hor_001, ulh_001, the daily photos.yml or a Mac session will). health.py red only on the iOS schedule and the open app bug (hard to move the map when adding a tree), both Mac work. Nothing workable on Linux; no commit besides this entry.

## 2026-12-12 night run (third attempt): nothing shipped, same state

- Pulled, no claims, READY 0, `--pending` has only stale or duplicate files (taiwan 1, wexford 1 under the floor), reader_words 0. health.py red only on the iOS schedule failure and the one open app bug, both needing the Mac simulator. Own research is paused. Nothing workable on Linux.

## 2026-12-12 night run (later attempt): nothing shipped, state re-checked

- Pulled, claims none, READY 0, `passcheck --pending` still only taiwan(1) and wexford(1), both under the six-candidate floor. reader_words: 0 notes waiting (3 mail sentences wait for the sender's yes). recognise --stuck: empty. health.py still red on the iOS schedule (Discover CLIPPED at x=-21) and the one open app bug (map hard to move when adding a tree); both need the Mac simulator. Stale `*-verified.json` files left alone (deleting data is not a run's call).

## 2026-12-12 night run (20:10 window): nothing shipped, one iOS finding named

- Rung 1 empty (reader backlog: nothing over 24h). Rung 2: health.py red on the iOS app and one open app bug. Own research is paused, so no shelf work, and nothing else was on the ladder this run could do from a Linux runner.
- **iOS scheduled runs fail 3 in a row** (12-11 21:49, 12-12 08:35). The 12-12 run: 397 tests passed, 0 failed, then `appfit`/sweep failed on iPhone SE iOS 18.6, screen `explore`: two `CLIPPED Image` findings, "starts at x=-21, so it hangs off the left edge". The only iOS commit since the last green push run is b74471cd5 (map flight), so this is probably an Explore image in a horizontal shelf that `in_shelf()` in scripts/appfit.py does not catch, or a timing-dependent scroll position. It needs the simulator and a worktree, so it is a Mac session's, not a Linux night run's. No test or allowlist was changed to quiet it.
- **Open bug, no test yet** (data/code-audit.json via escaped.py, 12-12): a reader found it hard to move the map to where the tree stands when adding a tree; platform unknown. Needs the apps too.
- vendor_photos.py: the 2 photographs (hor_001, ulh_001) could not be downscaled here (Pillow missing in this runner); the daily photos.yml does them.
- Dependabot branches (supabase-js 2.120.0, astro 7.4.14) left alone by rule; a session merges by hand after CI.

## 2026-12-12 reader judge: a lone oak at Highworth, near Swindon, goes live

- **New**: Highworth/hwt_001, The Valley Oak of Highworth (sighting 59024e28, sent through the app, no note). It is a broad old oak standing alone in a meadow at the south-west edge of Highworth, photographed at sunrise in November with frost on the grass. The species is given as the genus, Oak (Quercus sp.). "Valley Oak" is the reader's own name for the tree, not the Californian species. The reader's age (about 500 years) and girth (350 cm) are in the story as theirs, not in `girth_cm`. The reader placed the pin by hand, so it is approximate and the address says it marks the area. No register entry within 100 m. Access is unknown beyond the mown path in the photograph, and the `access` line says so. The photo is filed as November and `bare`. Highworth is a new one-tree place, with an intro, question texts and three FAQ entries.
- Nothing else was waiting: no copyright notices, queued photographs, open reports, note checks, edits by readers, unjudged tips, open feedback, unplaced mailed photos or uncovered readers' notes. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 reader judge: the Freixo do Meio olive learns who dates it and when to visit

- **Foros de Vale Figueira/fvf_001, The Great Olive of Freixo do Meio**: the reader who sent it replied by mail (feedback 2431). The estate's owners told them the olive is over 1,000 years old and plan to apply for its official listing. The estate is private but open to visitors every day, and its activities are booked ahead. All of this is now in the story, access, question answer, context and FAQ, written in our own words and not quoted, because a mail gives no yes to quote. The age stays "by a reader's estimate". The context was trimmed back to 200 words.
- For Hidde: their mail also carries thanks and praise for the app. A suggested reply is in drafts/reply-reader-2431-2026-12-12.md. The row is closed `needs_hidde`.
- Nothing else was waiting: no copyright notices, queued photographs, reports, note checks, reader edits or tips. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 reader judge: the Bruce Pit Giant gets its first photographs

- Ottawa, ott_027 The Bruce Pit Giant: a reader's three summer photographs of the sugar maple on its Bruce Pit trail are live. The whole-tree view on the path leads; the trunk close-up and the sunlit side view sit in the gallery. All three are filed as July, look "green". The page had no photograph before. The pin moved 13 m to the photo's GPS fix and is now confirmed.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips, feedback or readers' words. The 33 `lead` rows without a hold in _sightings.json are still the owner account's own test photographs (`mine`), left as they are. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-12 night run (fourth attempt): nothing to ship

- Claims: none standing. READY leads: 0. `prepare.py --status`: enrich has nothing to do anywhere, own research paused. `passcheck.py --pending` shows only taiwan(1) and wexford(1) as genuinely unpublished, under the six-candidate floor. The other "awaiting a writer" files are stale or sit within 50 m of a live tree under another id.
- Open and still the Mac's: the iOS schedule failure (Discover CLIPPED at x=-21) and the "hard to move the map when adding a tree" bug. Neither reproduces on this Linux runner.

## 2026-12-12 night run (second attempt): nothing to write, nothing shipped

- Claims: none standing. READY leads: 0. Verified-unpublished: only taiwan(1) and wexford(1), under the six-candidate floor; the rest of the "awaiting a writer" count is stale research files of published trees or duplicates (alpujarras-rediam alp_001/002 sit on top of apj_001/002). Own research stays paused, so no verify pass.
- Third attempt, same finding: claims none, READY 0, passcheck --pending shows only taiwan(1) and wexford(1) genuinely unpublished. The 08:35 iOS schedule failure is the same Discover CLIPPED (two Images at x=-21, on all four phone sizes this time, so not a one-phone flake); the Mac's nacht-qa should look at the Discover shelf images.
- Rung 2 (iOS schedule red, one open app bug) both need the Mac and a simulator; not reproducible here, see the entry below. Cleaning the stale research files was not done this window.

## 2026-12-12 night run (17:50 window): Sydney enrichment, iOS red read

- **Sydney enrichment** (rung 5 depth, own research paused): three pins confirmed from independent iNaturalist GPS fixes within 15 m of ours (syd_017 Strangler Fig, syd_018 Altissima Fig, syd_019 Black Booyong). No measurement, register record or season turned up for the other ten; 19 gaps dead-ended for 90 days. Nothing was taken from Australia's National Register of Big Trees. Preflight 0 problems.
- **iOS app red, rung 2, not fixed here**: the schedule failure of 08:35 was appfit's CLIPPED on the Discover screen (two Images start at x=-21 on iPhone SE iOS 18.6; iOS 18's 397 tests and every other screen passed). The 12-11 21:49 schedule failure before it was only "job not acquired by runner", infrastructure. No app source changed since the last green push run, so it may be a flake in the sweep; I could not reproduce it on this Linux runner and `gh run rerun` was refused (Resource not accessible by integration). A session on the Mac should rerun it or look at the Discover shelf images.
- **Open app bug** (2026-12-12, "hard to move the map when adding a tree", platform unknown): no test yet; needs the Mac and a simulator.

## 2026-12-12 reader judge: the Freixo do Meio olive carries its reader's age

- **Foros de Vale Figueira/fvf_001, The Great Olive of Freixo do Meio**: a suggested edit (report 1000200) gave the age as more than 1,000 years. It is now on the page as "more than 1,000 years, by a reader's estimate" (`age_min` 1000). The story, question answer and FAQ no longer say the age is unknown; they give it as the reader's estimate, which no source confirms. Their girth of 700 cm was already in the story as theirs. Their species "Olive" keeps our canonical name, Olive (Olea europaea). There are no translations of this place. The report is closed `holds`, with no mail, because `tree_reports.py --close` refuses `changed` (the same mismatch noted earlier, still open for a session).
- Nothing else was waiting: no copyright notices, photographs, note checks, reader edits, tips or feedback. The 33 `lead` rows in _sightings.json are our own account's and old retired ones, which `sightings_inbox.py` does not count as open. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 reader judge: the Lone Oak of Zeddam moves to where its reader says it stands

- **Zeddam/zed_001, The Lone Oak of Zeddam**: the reader who added it this afternoon reported (1000199, wrong location) that it stands a good deal further west, by Bosweg and Schapenweg. The earlier pin was where their phone was when they sent it (`location_kind` device). Their photo shows the oak only some tens of metres from the camera, so that was never a fix at the tree. Because the tree is theirs, their move is taken: the pin is now on the corner of Bosweg and Schapenweg (51.90665, 6.25089, from OpenStreetMap), about 505 m west-southwest. It is approximate, with `pin_source` recorded as the reader's own placing. The address, access line and FAQ now name the corner. Their report is in their own words, so it was closed `holds` with no mail; the digest shows him their sentence.
- Nothing else was waiting: no copyright notices, photographs, note checks, edits by readers or feedback. The 33 waiting leads in _sightings.json are all our own account's (`mine`). qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 reader judge: a reader's photograph now leads the King Oak, and the Brook poplar has its reader's age

- **Jægerspris Nordskov/jae_001, Kongeegen (the King Oak)**: a reader's photograph from July 2024 (sighting a2ca4c62) shows the whole tree in summer leaf behind its viewing fence. You can see the hollow shell, the support poles and the living crown above the beech wood. It is now the lead, and the stock photo moved to the gallery (`season_seen` green, month 7).
- **Brook/bko_001**: the reader who added the poplar sent it again through the app (sighting 34dcb33a). The three photographs are the ones already on its page, so the sighting was rejected as a duplicate. This time they gave an age, about 300 years. It is now on the page as "about 300 years by a reader's estimate", and the story's line "we do not know its age" is rewritten (238 words).
- **Feedback 2423** (from the app's profile screen): a reader finds it hard to move the map to the spot of a tree they are adding. Filed as open bug ESC-2026-12-12-adding-a-tree-a-reader-found-it-hard-to- with a reader line. The platform is not known. The earlier pin bugs on iPhone and Android are both closed.
- Nothing else was waiting: no copyright notices, reports, note checks, edits by readers or readers' notes left to quote. The 33 waiting leads in _sightings.json are all our own account's (`mine`). qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean. The pin catch-up in sightings_publish could not read coordinates (HTTPError), so the next knock retries it.

## 2026-12-12 reader judge: a great hollow olive in the Alentejo goes live

- **New**: Foros de Vale Figueira/fvf_001, The Great Olive of Freixo do Meio (sighting cea1b296, sent through the app with no note). It stands in pasture on the Herdade do Freixo do Meio estate in Montemor-o-Novo municipality. The trunk is short and vast, a knot of twisted grey ribs and hollows under a wide silver-green crown, with two smaller old olives beside it. The reader sent two photographs. The whole tree in low December sun is the lead. The trunk close-up is in the gallery. The reader gives a girth of about 700 cm, which stays in the story as theirs, not in `girth_cm`. The pin is the photo's GPS fix, so it is confirmed. The photo is filed as December, with no `season_seen` because olives are evergreen. Access is unknown, and the `access` line says to ask at the farm.
  - No register entry within 100 m. ICNF KNJ1/602 is a wild olive at Monte do Zambujeiro in the same parish (8.5 m girth, 1,000 years by the register). It is registered about 1.6 km away, and register pins are approximate, so the story says we cannot tell whether it is this tree.
  - Foros de Vale Figueira is a new one-tree place, with an intro, question texts and three FAQ entries. city_names.py found no Wikipedia article for it, so the place has no translated names.
- tip:2418 was the app's own submission row for sighting bfec0562, the poplar twig held earlier today. It got the same verdict, `wrong_subject`.
- Nothing else was waiting: no copyright notices, queued photographs, open reports, note checks, edits by readers, open feedback or uncovered readers' notes. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-12 reader judge: the Velletri olive comes off, two Kent trees held, the Brook poplar gets its reader's words

- **Removed**: Velletri/vlt_001, The Twisted Olive of Velletri, which went live this morning. Report 1000198 came from the account that sent the tree, saying in Italian that the tree is no longer there. That photograph was our only evidence, so the tree was retired the same day with `retire.py` and is now in data/leads/velletri.json. Its tree URL redirects. Velletri had no other tree, so data/cities/velletri.json is removed, and `["velletri", "rome"]` in RENAMED_CITY_SLUGS sends /velletri to Rome, 37 km away (the Rambynas pattern). The report contains the reader's own words, so it was closed `holds` with no mail. A suggested Italian reply is in drafts/reply-reader-1000198-2026-12-12.md.
- **Changed**: Brook (Kent)/bko_001. The reader's own 41-word note is now quoted in the story: beside a brook, hollow, with mistletoe in it, "by far the biggest and oldest poplar in the area", and a footpath passing it, which they think may have marked an old boundary. The `access` line and FAQ now say a footpath passes it, on the reader's word. The story is 244 words.
- **Held**: two more trees from the same Kent reader.
  - Sighting bfec0562 is a cut twig of poplar leaves on a table indoors. It has the same species and the same 600 cm girth as bko_001, so it is most likely that tree's leaves again. Held `wrong_subject`, no mail.
  - Sighting 297b5a3c is a huge burred pedunculate oak in the Pleasure Ground at Cobham Hall, Kent. The reader says it is reputedly 500 years old and was there when Elizabeth I visited. It is well worth a page, but the photo is a 540 px square social-media repost with no camera data. Held `doubt_photo`, and the standard mail asks whether they took it (row 2419, goes at the next knock). On their yes it goes live under Cobham on an approximate pin in the Pleasure Ground. Their hand-placed pin is about 50 km off, near Brook. Cobham Hall is a school, so access needs checking then.
- Nothing else was waiting: no copyright notices, queued photographs, note checks, edits by readers, unjudged tips or open feedback. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-12 reader judge: a hollow black poplar at Brook, Kent goes live

- **New**: Brook (Kent)/bko_001, The Hollow Black Poplar of Brook (sighting 2c5fb43d, sent through the app with no note). It stands in a hedgerow near Troy Town Lane, east of Ashford. The reader sent three photographs. The lead is their June view from a field, showing the whole crown above the hedge (`green`). In the gallery are the April close-up of the trunk base, split open into a hollow you could stand in, and a sprig of poplar leaves that backs the reader's species. The reader gives a 600 cm girth, about 118% of the species reference. That figure stays in the story as theirs, not in `girth_cm`. The pin is the photo's GPS fix, so it is confirmed. No register entry within 100 m. Access is unknown and the `access` line says so. Brook is a new one-tree place, with an intro, question texts and three FAQ entries. Its id prefix is `bko`, because `brk` is Brecon's. city_names.py found no Wikipedia match for "Brook" (it is a disambiguation page), so the place has no translated names yet.
- Nothing else was waiting: no copyright notices, queued photographs, open reports, note checks, edits by readers, unjudged tips, open feedback or uncovered readers' notes. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 reader judge: a reader's photograph now leads the Valentino plane in Turin

- **Changed**: Turin/tor_008, The Plane of the Fontana dei Dodici Mesi, has a reader's photograph as its lead (sighting 32d3f4c3, sent from 21 m off our pin). It is a view up the forked trunk from behind the fountain's carved stone balustrade, with the crown in copper autumn colour. Species and setting match. The Commons photograph moved to the strip. The photo is filed as December and `turning`. Because it is unique to us, the page now counts as reader content. The pin was already confirmed, so it was not moved.
- Nothing else was waiting: no copyright notices, open reports, note checks, edits by readers, unjudged tips, open feedback, further photographs or uncovered readers' words. The 33 `lead` rows in _sightings.json are still our own account's photographs and September's retired Nara rows. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 reader judge: a lone field oak at Zeddam goes live

- **New**: Zeddam/zed_001, The Lone Oak of Zeddam (sighting dae1c350, sent through the app with no note). The photograph shows a broad oak standing alone at the edge of a field between a pine wood and a broadleaf wood. It is bare in December, with its whole round crown against the sky. It is somewhat special because it stands out in its setting. The pin is the reader's phone GPS fix, so it is confirmed. The species is given only as "Oak (Quercus sp.)" because the photo cannot tell pedunculate from sessile. The `access` line says we do not know whether a path passes it (Hidde, 2026-12-07: "we horen het wel"). The photo is filed as December and `bare`. Zeddam is a new one-tree place, with an intro, question texts and three FAQ entries, so its place URL goes to the tree. No register entry within 100 m.
- Nothing else was waiting: no copyright notices, open reports, note checks, edits by readers, unjudged tips, open feedback, new tree notes or uncovered readers' words. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 session: Android build 14 set up, release check tonight

- **Changed**: Android versionCode 14 (0.1.1) on main (50d7186a1). It carries the place-step fix of 12-11: a GPS fix that arrives after the reader panned the map no longer flies it back (Michèle, Réno-Valdieu, could not place the Lambonnière oak on build 13, which is the build now in the store; escaped bug closed with CollectRulesTest).
- **Tonight**: the scheduled task Releasekeuring Android runs at 22:00 (Hidde: "Ja, vannacht"), report by 07:00, heavy lock held so nacht-qa starts no emulator. It never uploads: build 14 goes to Play (Alpha, then production) in a session on his word once the report says "Klaar om te releasen: ja".
- Michèle still has not said whether her photo came from the camera or the gallery; her fix mail waits for build 14 in the store (fixed-mail order).

## 2026-12-12 reader judge: a five-star Play review filed, nothing else waiting

- Feedback 2412 is a five-star Google Play review in Italian praising the app and its contributing. It was closed `handled`. Replies there are typed by Hidde in Play Console, so the run answered nothing.
- Nothing else was waiting: no copyright notices, queued photographs, open reports, note checks, edits by readers, unjudged tips, uncovered notes, or anything late in reader_backlog. The 33 `lead` rows in _sightings.json are still our own account's test photographs and September's retired Nara rows. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-12 reader judge: the Zaandam wingnut gets its first photographs, and a duplicate check that hid readers' photos is fixed

- Zaanstad/zaa_006, The Wingnut of the Talmaplein (sighting f02bf4cd): this reader-tipped tree had no photograph until now. It now has the reader's three. The whole bare crown on its fenced island leads (`bare`, December). In the gallery are the trunk with its Boom van het Jaar sign and a second crown view from the other side of the square (`bare`). The sign's heading ("Noord-Holland, Zaandam | Vleugelnoot geeft lucht", Boom van het jaar verkiezing, SBNL Natuurfonds) is copied into verify_notes and named in verified_sources, and the recognition line now mentions the sign. The sign's body text is too small to read and stays unread. The pin was not moved: the reader's coordinate was our own pin, not a GPS fix.
- Bug fixed in scripts/reader_extras.py: to decide whether a further photograph was "already live", it compared only an 8x8 average hash. The two different crown views differed by just 5 bits, so the second one was recorded as already live and left off the page. Now `same_picture()` uses the hash only as a filter and confirms with a 32x32 grey comparison (mean difference 0.07 for the same photo re-encoded, 31 for the two shots). Test: scripts/test_reader_extras_same_picture.py. The wrong ledger row was removed and the photo is now in the gallery.
- For a session: data/reader-extras.json holds 118 earlier `already_live` verdicts made by the old check. Some of them may be readers' photographs that never reached a page. To re-check, clear those rows and run `reader_extras.py --sheet`: a real duplicate is still caught.
- Nothing else was waiting: no copyright notices, reports, note checks, edits by readers, open feedback or uncovered readers' notes. The pin catch-up again could not read coordinates (HTTPError).

## 2026-12-12 reader judge: a twin redwood in Santiago de Compostela, and Lausanne's sequoia and ginkgo get their first photos

- New on the map: santiago-de-compostela/sdc_001, The Twin Redwood of Rúa de San Clemente (app tree, sighting 69a3368c). It is a coast redwood in a small public garden on the edge of the old town, much taller than the galleried houses around it, and its trunk splits at the foot into two stems. The phone's GPS put the pin at the tree, so the pin is confirmed. All three of the reader's photographs are on the page (the whole tree leads; the needles and the twin trunk are in the gallery). The 76 years is the reader's figure and is stated as theirs. We found no register entry within 100 m. Santiago de Compostela is a new one-tree place: it has its intro, question fields and three FAQ, plus names looked up in other languages.
- Lausanne: one reader sent the first photographs of two trees in Parc de Mon Repos. Both are within 11 m of our pins. The giant sequoia (lsn_002) photo looks up its red trunk. The ginkgo (lsn_006) photo is a bare winter crown, filed as `bare`. Both were approved through sightings_publish.py. Its pin catch-up could not read coordinates (HTTPError); both pins were already within 11 m.
- Nothing else was waiting: no copyright notices, reports on our trees, note checks or edits by readers to their own trees.
## 2026-12-12 session: Play feature graphic centred

- Play crops the sides of the feature graphic, so the listing showed the icon and headline flush against the edge. Rebuilt it centred (icon and name in one row, headline below, everything between ~240 and ~785 px of 1024; out/tmp/feature_graphic.py) and replaced it in the default store listing (every language inherits it). Sent for Google's review as the only change, AI label "not labelled" (a real photograph); managed publishing is off, so it goes live once approved.

## 2026-12-12 session: Android launch mail, all 50 out; who is in is now tracked

- Wave 1 of the Android launch mail (50 waitlist addresses, Resend) went out in two runs of 25 this morning. By midday 2 of the 50 had made an account; today's other new Android phones (14 by noon, normally 4 to 12) came mostly from Play itself.
- Readers adding trees on Android works on build 13: four app trees today, all reached the reader judge (Fremantle lead photo, Velletri olive live, two Verona screenshots held).
- New: `scripts/android_waitlist.py` (Hidde: "kunnen we bijhouden wie van de mailinglist al binnen is", "Ja, nu al"). `--status` counts per wave who made an account; `--wave` and `--remind` write on-hold batches that skip anybody with an account (matched by address), anybody in an Android batch before, anybody mailed in 7 days and do-not-contact. A reminder needs a "## Reminder" text in drafts/android-launch-mail-2026-12.md, which he sees first. Tests: scripts/test_android_waitlist.py.

## 2026-12-12 reader judge: an old olive near Velletri is live

- New on the map: velletri/vlt_001, The Twisted Olive of Velletri, a reader's app tree (sighting 5448d534). The photograph shows a big, gnarled olive on mossy buttress roots, and the phone's GPS put the pin at the tree, so the pin is confirmed. Velletri is a new one-tree place: it has its intro, question fields and FAQ, but no place page.
- It seems to stand in a private yard beside a building off Via Catalini, and we cannot tell whether it can be seen from the lane. So it went live under the 2026-12-07 rule, with an access line that says this and asks visitors to look from the lane.
- Nothing else was waiting: no copyright notices, queue photographs, reports, note checks, reader edits, feedback or further photographs. The older `lead` rows in _sightings.json are our own account's test photographs from September and October (mine), so they were left alone.
- The reader's congratulation mail goes from tell-readers.yml after the deploy.

## 2026-12-12 night run, third attempt: nothing to ship, iOS red unchanged

- Claims: none standing. READY leads: 0. Pending write files are all stale or flagged duplicate/id clashes; reader_words, recognise --stuck: nothing. Own research paused, so no verify dispatch.
- iOS app: the 12-11 scheduled run's `floor` job was cancelled (look and test green), the 12-12 scheduled run is still in progress. Not a code fault from what the logs show; recheck once that run finishes.
- For the next run: if iOS 12-12 also ends red with a failing step, that is rung 2.

## 2026-12-12 night run, second attempt: nothing left to ship

- Released the stale sydney enrich claim. READY leads: 0. The awaiting-a-writer pile is stale or duplicate-flagged files (checked `passcheck.py --pending`), nothing to write; own research stays paused.
- health.py red only for iOS app: the 12-11 scheduled run again left no failed-step log (same macOS capacity pattern as the earlier answer); the 12-12 run is in progress.
- Nothing dispatched, because no verified work exists on the shelf.

## 2026-12-12 night run (GitHub): four Canadian trees written, app-only

- **Product**: Vancouver (The Totem Giant grand fir, The Wesbrook Ravine Bigleaf Maple) and Victoria (Witty's Lagoon arbutus) and Toronto (Sunnybrook Park cottonwood) are written from the five READY leads. All four are app-only (Canada is app first), no photograph, each story states its last measurement date and asks readers for a life check. The Hawk Hill black oak (Toronto) was held as a dead snag. About 95k tokens for four trees.
- **Rung 1**: nothing waiting; one new note on the Verona ginkgo ("don't miss it, especially in autumn"), harmless, marked read.
- **Rung 2**: health.py was red only for the iOS app: the scheduled run's `floor` job was never acquired by a macOS runner (GitHub capacity), look and test jobs passed. Answered in health.py, not a code fault.
- **Shelf**: the awaiting-a-writer pile is mostly stale or duplicate-flagged files; only taiwan and wexford hold one story each. Next window: the enrich lane (new-york, london, new-orleans, copenhagen, chicago).
- **Enrich pass (new-york, london, new-orleans, copenhagen, chicago)**: closed nothing. 8 trees, no per-tree register, measurement or better access line found; 22 gaps recorded as dead ends for 90 days with `enrich.py --done`. It was a quick pass (about a minute of agent time) that did not open the City Park walking-tour scan for nol_011 or the Danish inventories for Copenhagen, so those dead ends are thin and worth a deeper look with `enrich.py --brief` once the 90 days or a manual reset allow.
- For Hidde: the Vancouver and Toronto city intros and FAQs undercount their trees by one or two; left alone.

## 2026-12-12 reader judge: two screenshots of the Verona ginkgo held, nothing new live

- **Held**: a reader's app photo of the Ginkgo of Piazza Indipendenza (ver_003, Verona) in full autumn gold. It is plainly this tree, but the image is a phone screenshot: a status bar with a Facebook icon and a navigation bar are in the frame. Under the screenshot rule it waits for the maker's yes (`doubt_photo`, season_seen `turning`). The tree keeps its current reader lead and gallery. The same reader sent the same screenshot a second time, so I rejected that one as a `duplicate`.
- **No mail could go**: `hold_reply.py` says sighting f96068b7 was only added to the reader's own collection (no submissions row). If Hidde wants the question asked, a session can send the doubt_photo text to that account as a one-mail batch.
- **Nothing else open**: no copyright notices, no reports, no note checks, no edits, no tips, no feedback, no readers' words to place. The 33 `lead` rows in _sightings.json are still our own account's test photos, and reader_backlog says nothing is late.
- Pin catch-up step: "could not read coordinates (HTTPError)", as in the last run. Nothing needed to move.

## 2026-12-12 reader judge: a reader's photograph now leads the Proclamation Tree in Fremantle

- **Live**: a reader's photograph of the Proclamation Tree (per_004, Perth), taken under the crown with the tree's own plaque in front, 16 m from our pin. It leads now and the Commons photo moved to the gallery. Reader mailed by sightings_publish.py `--send`. I copied the plaque's text into `verify_notes` ("This plate was presented and erected by Fremantle Boys' School 15-12-30") and added the plaque as a source. It gives the same 1890 date as the heritage record.
- **Nothing else open**: no copyright notices, no reports, no note checks, no edits. The 33 `lead` rows without a `hold` in data/leads/_sightings.json are all our own account's test photographs (`ours.is_ours`), so none is a reader's tree.
- Pin catch-up step: "could not read coordinates (HTTPError)". The pin is already confirmed, so nothing moved.

## 2026-12-12 session: the Android app is public, the website sends Android to Play

- **Live on Play**: Google approved build 13 for production on 2026-12-11 (Play Console: "App-update gepubliceerd"); the store page opens for anyone signed out.
- **Changed**: `PLAY_LIVE = true` (Hidde: "zet de website om"). An Android phone tapping any "Get the app" goes straight to Play, /app and shared trees show a Play button instead of the waitlist, /get and /open send Android to Play, /app says "Free on iPhone and Android". open.ancienttrees.app/open (Ancient-Trees-Org/ancienttrees-open) changed the same way, live at once.
- **Not done**: the Android launch mail stays unsent (Hidde: "mail niet").
- **Downloads**: 6 phones new to the new app since 11 Dec (3 on the 11th, 3 on the 12th, PostHog, our own testing out); Play Console counts installs a day or two late.

## 2026-12-12 night shift (Mac): QA, nothing reproduced

- Evening list empty. iOS red: the newest scheduled run's iOS 18 floor job never got a GitHub Mac. The run before it flagged two Discover images at x=-21 on iOS 18; appfit on today's main on the SE under iOS 18 gives 0 findings on 43 screens, so nothing changed.
- Android red: ButtonWalk signed in found the Discover "More trees near you" tile dead on CI. The same test on the Mac emulator (discover, discover-cadiz) passed twice. No code changed, nothing uploaded. Report: out/night/2026-12-12/qa.md.

## 2026-12-12 morning package (night)

- **Changed**: Granada has a tenth tree, El Abuelo, the great chestnut on the Vereda de la Estrella above Güéjar Sierra (gra_013), live with Waste Magazine's photograph on their yes of 12-11 ("OK... sin problema"). Two sources (their report, the Sierra Nevada national park route guide), pin from their published coordinates, Spanish page too; meta now says ten.
- Digest and inspect page built; no press spike without a source. Mail: one open (Waste, a thank-you with the link drafted), Dave's Dropbox unchanged; the rest answered on 12-11.

## 2026-12-12 night run: homepage photographs sized to the shelf card

- **Changed**: the Web "Photos" light was red (photos-live.yml, 4 days running). Cause: the home page's shelf cards are 180 px wide on a phone (`.shelf-row-wide`), but their `sizes` said 72vw, so a phone fetched the 1200 copy (2.2 times the pixels shown, up to 950 KB). `sizes` is now `(max-width: 800px) 180px, 200px` on the three shelf card builders in HomePage.astro. Not rendered here (no build in this runner); the next hourly photos-live run is the proof.
- iOS red: the scheduled run 48883043927 failed only because its "floor" job never got a macOS runner (GitHub capacity); look and test jobs were green. Answered in health.py.
- The 5 READY leads (Canada) are under the six a write pass needs; own research stays paused.

## 2026-12-11 session: Android app sent to Google for production

- **Changed**: Google granted production access (the dashboard says so; requested 2026-12-10). Build 13 (0.1.0), live in the Alpha closed test since 10 Dec in 178 countries with 102 testers, was promoted to Production: full rollout, every country and "rest of the world", the same notes in 9 languages. Sent for review in Play Console on Hidde's word ("hem live gooien"). Managed publishing is off, so Play publishes it on its own once approved (usually within 7 days, often sooner).
- Only warning: the usual missing native debug symbols. The release check of 12-09 was READY 15/15; no Android crash since 13 went out.
- **Not done, on purpose**: `PLAY_LIVE` in site/src/lib/site-config.ts stays false until the store page is actually public, or Android visitors would land on a Play page that does not open yet. The Android launch mail (drafts/android-launch-mail-2026-12.md) stays unsent: it needs his yes.
- For Hidde: once Play says the app is published, a session flips `PLAY_LIVE` and checks /get and /app on an Android phone.

## 2026-12-11 session: Canada pass 2, Victoria's Garry oaks and Toronto

- **Live in the app: 4 new trees.** Victoria: vic_008, the Falkland Road Garry oak, the thickest of the 39 registry Garry oaks around the city (BC #6, 5.75 m round, confirmed pin); vic_009, the Cuthbert Holmes Park oak in Saanich (BC #19, crown 26 m, confirmed pin). Toronto: tro_010, St. Cuthbert's white oak in Leaside (about 190 years by the Ontario Heritage Tree Program's estimate; the programme's own point was 9 km off); tro_011, the grandfather white oaks of Queen's Park North (two to four centuries by expert estimate, no trunk named, approximate). All flagged, app first. Victoria now 9 trees, Toronto 11. Merged by scripts/build_bc_2026_12_11.py.
- **Why so few**: Garry oaks are street and park trees that iNaturalist barely covers. Only 2 of 39 had a dated observation at the point, so Kings Park (#16, #22, behind a city fence), the Oaklands Park group and the Oaklands Elementary oaks (school grounds) are leads. The 2014 Oak Bay News "about 400 years" for the Falkland oak could not be read (its URL now serves a listing page) and is not used. In Toronto the Silverthorn five are a woodlot with no placeable trunk, the Woodbridge, Kleinburg and Ajax trees are too far by transit, and Mount Pleasant, Spadina, Casa Loma and Allan Gardens named no single tree. The Barton Avenue elm was felled in June 2025 (recorded as dead).
- **Cost**: about 365k tokens for 4 trees (Toronto verify 189k for 2, session oak step about 45k for 2, write 130k). Far over target: both cities are thin for a pass of this kind.
- **Next for Canada**: Toronto's best lead list is the "Big Trees of Toronto" map by Eric Davies (U of T Forestry); its export is private, so it needs a browser look or a mail. The cheap wins left are in BC's export with iNaturalist (Port Renfrew, Tofino, Stanley Park #482 and #475), Quebec City's CC BY register, and Calgary's heritage-tree PDF. The Victoria and Toronto lead lists are worked out for now.

## 2026-12-11 session: own research opens in Canada, first pass in British Columbia

- **Changed**: Canada joins `RESEARCH_OPEN_COUNTRIES` (findable.py), app first like Australia: new trees go to the app at once, no web page until a reader adds to one, and they do not count against the 25-a-day pace. Hidde: "ja open canada" (318 new phones in 30 days, 71 trees, 11 photos, mostly Ottawa). Why in DECISIONS.md.
- **Live in the app: 11 new trees.** Vancouver gets its first Stanley Park trees (van_008 to van_011): the BC champion bigleaf maples on Rawlings Trail, the 60 m Lees Trail Douglas-fir, the Lovers Walk redcedar and the Pipeline Road firs near the Eagle Tree. **Victoria is a new place with 7** (vic_001 to vic_007): the Heritage Grove firs and a hollow redcedar in Francis/King Regional Park, the Twirling Tower at Royal Roads in Colwood, and four big firs along the Whittaker Trail in PKOLS / Mount Douglas Park. All flagged; 8 pins confirmed (the registry's GPS beside an iNaturalist fix at the trunk), 3 approximate. None has a photograph or a documented age except the park owner's "about 500 years" for the Heritage Grove. Merged by scripts/build_bc_2026_12_11.py.
- **The source**: the BC BigTree Registry (UBC Faculty of Forestry, 1,972 trees with verifier GPS points). It states no licence and its site sits behind a browser check we do not pass. Its own export, republished at ngottlieb.github.io/bc-bigtree-registry, is used as a finding aid like Australia's big-tree register: one point and single facts per tree beside a second source, never its notes, photos or people, and the CSV stays in out/tmp. The verify agent got only 2 trees: it would not count a hobbyist site, and most trees had nothing else. The session then checked iNaturalist (same species, with photos, within 30 m of each point, dated since 2023) and used "people are a source" for 9 more.
- **Licence verdicts** for every Canadian source are in OPEN_DATA_SURVEY.md ("Canada reopened") and data/register-scouting.json (Victoria, Calgary, Edmonton, Halifax added).
- **Cost**: about 395k tokens for 11 trees: the verify agent 177k for 2, the session's iNaturalist step about 60k for 9, the write pass 158k. The agent also overwrote data/leads/vancouver.json and dropped the 25 Heritage Register leads; they are restored, and its 7 new leads are added.
- **Next pass should take** (in this order): (1) **more BC from the same export plus iNaturalist**, scripted first and then one verify pass for what is left. Victoria's Garry oaks (Oaklands Park, North Park, the Falkland oak, BC #6) were not checked against iNaturalist yet. Also Stanley Park #482 and #475, the Totem Giant grand fir (BC #1, UBC, access unsettled), and Port Renfrew (108 points) and Tofino (15) for the old-growth giants. (2) **Toronto**: about 14 unworked Ontario Heritage Tree leads in data/leads/toronto.json (the Ajax red oak, the Woodbridge sugar maple, the Etobicoke Silverthorn five, the Toronto walnut group). (3) **Calgary**: read the City's "Calgary's Urban Forestry History" PDF, said to list 70+ heritage trees with locations. (4) Quebec City's CC BY register still has unmined public rows. Edmonton and Halifax have no register, so from-zero only.

## 2026-12-11 reader judge: a tall Hungarian oak in Vestre Kirkegård (cop_063)

- **Live**: copenhagen/cop_063, The Tall Oak of Vestre Kirkegård, from the same reader who sent the cemetery's plane, broad oak and walnut. Their own photograph leads (bare, December, the photo's own GPS, so the pin is confirmed). Species (Hungarian oak) and girth (350 cm) are stated as theirs. It is not the register red oak cop_048 104 m away: that one has a low, broad crown on a lawn, and this one stands tall among conifers beside a path.
- Two older stories from the same cemetery (cop_060, cop_061) gave tree counts that went wrong as the reader added trees. They now say "more trees we map, among them ...".
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback, further photographs or readers' words. The old own-account Japan and Baarn leads stay as they were (mine, not readers').

## 2026-12-11 session: nothing mailed is lost any more (photos per file, answered per newest mail)

- **Why**: Hidde, "ik merk dat je foto's vergeet". Mailed photos were judged per thread ("we replied"), attachments were saved only when a session asked, and Drive/iCloud links were never seen.
- **Live from the mailbox**: Steve's IMG_1287 on chicago/chi_003; Michael Roe's two Cammo ash photos on edinburgh/edi_003 (since 11-02); Ricard's winter photo and city sign on barcelona/bcn_062; new-orleans/nol_011 The Oaks on the City Park Train Line, from Bill Guion's infrared photos (his caption gave the place; held 12 days as no_location). Sources read from mailed images never opened: the 1998 Conservation Foundation certificate on warlingham/wrl_001 (2,400 years, signed Bellamy and Hardy), the Changning district page on shanghai/sha_002 (200 years, 535 Fahua Town Road).
- **The system now**: `outreach_inbox.py --read` saves every person's attachments and records photo links; `scripts/mail_photos.py` gives each file an outcome (live, declined, waiting) in data/mail-photos.json (hashes only); health.py goes red and brief.py names it after 24 hours, a `waiting` nobody chased after 14 days comes back; the digest page has a "Mailed photos" row (open, and what to ask whom). The night task nacht-ochtendpakket ends only when `mail_photos.py --open` is clean.
- **Inbox fixes**: a reply of ours now counts only when it answers their newest mail (Waste Magazine's "it is published" of 11-29 was hidden by our scheduled reminder to their older mail); an unknown charset no longer prints a mail as (unreadable) (East Hampton Star: an autoreply). qa `check_nothing_mailed_is_lost()` runs scripts/test_mail_photos.py and scripts/test_answers_newest.py.
- **Sent on his word**: Waste Magazine (thanks, asked to use their El Abuelo photo; the chestnut is a Granada lead with their coordinates), Felicity at the Brisbane Times (reminder about her questions).
- **Waiting**: Steve, on three Drive links that ask for a sign-in and whether IMG_1250 is his own (in his next reply).

## 2026-12-11 reader judge: the Vestre Kirkegård plane's girth, edited by its reader

- **Changed**: copenhagen/cop_060, The Lone Plane of Vestre Kirkegård. The reader who added it edited the girth from 150 cm to 300 cm in Edit tree. It is their tree, so their word goes: the story now says 300 cm as their figure, `girth_cm` is 300 (BRIEF_READER_JUDGE.md "Edits to a reader's own tree"), and verify_notes records the edit. The page has no translations. Marked done with `reader_edits.py --done`, so their Pending clears after the next deploy.
- Nothing else waited: no copyright notices, queued photographs, reports, note checks, tips or feedback, and no readers' words to quote. The 33 leads still marked `lead` without a hold are our own account's (`mine`) and were left as they are. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-11 reader judge: a black walnut in Vestre Kirkegård

- **Live**: copenhagen/cop_062, The Black Walnut of Vestre Kirkegård. This is the third tree today from the reader who sent cop_060 and cop_061. They sent the photograph for our Caucasian oak cop_040, 12 m away, but it shows another tree: a clean, diamond-ridged grey trunk with no grafted, burred base. So the verdict was `other_tree` and it was judged as a new tree. They named it "Black Walnut" with the note "Beautiful. large. helthy". The bark and the stout zigzag twigs fit a walnut, but the photograph alone cannot tell black walnut from common walnut, so the story gives the species as the reader's word. Their photograph leads, and the pin is confirmed from the coordinate the app sent with the photograph. There is no register entry within 150 m. Their 250 cm girth appears in the story as theirs and is not in `girth_cm`. taken_month 12, season_seen bare. cop_040 keeps its own photographs.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback, further photographs or readers' words. The 33 leads still marked `lead` without a hold are all `mine` (our own account) and were left as they are. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-11 reader judge: a broad oak in Vestre Kirkegård

- **Live**: copenhagen/cop_061, The Broad Oak of Vestre Kirkegård, from the same reader who sent the plane cop_060 (~220 m to the north) earlier today. They sent it through the app as "Pedunculate Oak in Copenhagen" with the note "Magestic large symetric full crown". Their photograph leads: the whole bare oak beside a path among graves, its broad and even crown lit copper by low sun. The pin is confirmed from the photograph's own GPS fix. There is no register entry within 100 m. Their 400 cm girth is given in the story as their figure and is not in `girth_cm`. Access comes from Københavns Kommune's cemetery page. taken_month 12, season_seen bare.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips, feedback, tree notes, further photographs or readers' words. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-11 reader judge: a lone plane in Vestre Kirkegård

- **Live**: copenhagen/cop_060, The Lone Plane of Vestre Kirkegård. A reader sent it through the app as "London Plane in Copenhagen" with the note "Large symetric fullcrowned sulitert". Their photograph leads: the whole tree, bare, alone among graves, its even crown lit orange by low December sun. The pin is confirmed because the photograph carries its own GPS fix. There is no register entry within 100 m. Their 150 cm girth is stated as theirs. Access comes from Københavns Kommune's cemetery page. taken_month 12, season_seen bare. Copenhagen's FAQ said "Forty-one of them are in or beside the city", a count already stale at 59 trees; it now says "Most of them".
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips, feedback, further photographs or readers' words. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-11 session: build 51's one exit on screen, no crash on record

- **Rung 2, app crashes**: one open report, build 51 (TestFlight), Hidde's iPhone in French at 13:54: the app ended just after the Sorèze beech (sor_001) opened from a pin. The phone's own logs, read over devicectl, hold no crash report of ours that day and no memory kill; the only memory event (13:57) shows the app alive and the largest process at 531 MB. Recorded in data/crash-fixes.json as no fault found; a second phone or a report rings again. Build 13 on Android: no crash or error since it went out.
- For Hidde: if the app closed by itself on you there, say so and it gets a closer look before submit; 531 MB is high for this app and worth a memory pass either way.

## 2026-12-11 reader judge: a second propped cedar on Hadley Common

- **Live**: london/lon_059, The Second Propped Cedar of Hadley Common, sent through the app as "Another Propped Cedar" by the same reader who sent lon_058 two days ago. All three of their photographs are on it: the whole tree from the road leads, and two more are in the gallery. It is a big cedar behind a clipped yew hedge, one heavy limb leaning low, its outer limbs on timber posts. Checked against lon_058's photographs (brick wall, looping mossy limb): a different trunk, 83 m along the road. It stands in private grounds but is plainly seen from the public path, so the access line says to look from the path. Their age (250) and girth (500 cm) are stated as theirs. The pin is approximate because the app recorded no location kind. taken_month 12; evergreen, so no season_seen.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips, feedback or readers' words. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-11 session: own research opens in Australia

- **Australian press batch drafted** (drafts/batches/press-au-2026-12-11.json, status draft, mailcheck clean, every tree link 200): 10 mails in his Guardian text, three tiers: Guardian Australia (Petra Stock, Graham Readfearn), Broadsheet, Australian Traveller, the Canberra Times' Tim the Yowie Man, Australian Geographic's Peter Solness, InReview's Walter Marsh, and the SBS, Newcastle Herald and West Australian desks. Skipped as already mailed: SMH, The Age, Brisbane Times (live thread with Felicity), Nine, Wild, Gardening Australia. ABC and News Corp titles publish no address we could read (forms, 403). Waits for his yes on the text.

- **Live in the app: 10 new Adelaide trees and 2 Perth trees** (Adelaide 3 to 13, Perth 7 to 9), stories by one Opus write pass (174,907 tokens), merged by scripts/build_au_2026_12_11.py, app first, claims released. Australia's own research ends here for now (Hidde agreed the next step is Australian press, which he cleared to find and send): about 1.3M tokens for 38 trees today, the cheap register-placed trees are used up.

- **Perth verify pass, thin**: 2 trees (per_008 Old Observatory Moreton Bay figs, per_009 Kings Park river red gum), 13 leads, 181,002 tokens. The big-tree register has only 14 points around Perth and five share one place point on Fraser Avenue, so they place nothing; the Fred Jacoby Park oak at Mundaring fell in January 2024 (blocked lead). No further Perth pass without a tree-level pin source. Also fixed the red deploy: the reader judge's cop_062 story said "a page of its own" (qa: our rule told to the reader).

- **Adelaide verify pass with the register's SA map points** (3 trees live, 54 new phones in 30 days): 10 trees on the shelf (ads_004 to ads_013): seven in the Adelaide Botanic Garden (kauri, Queensland bottle tree with a confirmed pin, entrance peppercorn, flooded gum, hoop pine, an 1868 New Caledonia pine of Araucaria Avenue, red cedar), the 1897 giant sequoia and a coast redwood in Belair National Park, and the Brownhill Creek stone pine. 24 leads, best the Moreton Bay figs, the Creswell Gardens Memorial Oak and the Willawilla Kaurna shelter red gum, all without a tree-level pin. 203,293 tokens. Claim held until the write pass merges them. trusttrees.org.au times out (blocklist).

- **Live in the app: 14 new Sydney trees** (9 to 23): the Royal Botanic Garden group (Children's Fig, Montezuma cypress, Watkin's fig, Ficus altissima, black booyong, the Palm Grove weeping lilly pilly), Centennial Park's live oak, Grand Drive Port Jackson fig and tuckeroo, the Queens Park Moreton Bay fig, the Prince Alfred Square bunya pine in Parramatta, the Double Bay kauri, and Elizabeth Farm's Macarthur olives and lacebark elm. All flagged, pins approximate except the Montezuma cypress; APP FIRST, so no web pages until a reader adds to one. Merged by scripts/build_sydney_2026_12_11.py. The verified Bland Oak (syd_010) proved to be live syd_007 and is blocked as a duplicate. The day's Sydney work in all: four passes, about 765k tokens for 14 trees, most of it spent before the register's map points were found.

- **Changed**: Australia joins `RESEARCH_OPEN_COUNTRIES` (findable.py). Verify passes for Australian trees of our own may be claimed again; app first, under the pace. Hidde: "Alleen Australië", after a country table (871 new Australian phones in 30 days, 123 trees, almost no press). The UK stays closed. Why in DECISIONS.md.
- Next for a run: Australian cities with demand first (Sydney, Melbourne, Brisbane, Perth, Adelaide by PostHog phones), register-led where a state register exists.
- **Sydney verify pass, first under the opening** (Sydney: 293 new phones in 30 days, 9 trees): 2 trees verified, flagged and approximate, in data/research/sydney-verified.json, on the shelf for the next write pass (the claim stays until they are merged): the Bland Oak (Carramar, c.1842 to 1850) and the Prince Alfred Square bunya pine (Parramatta). 7 leads in data/leads/sydney.json, best the two Parramatta Park observatory chir pines (possibly 1821, no pin yet). Notes in data/research/sydney-pass-2026-12-11.md. 191,860 tokens for 2 trees, far over target.
- **Second Sydney pass, the National Register of Big Trees as finding aid** (Hidde chose the giants register over the council registers: 78 of its 947 trees stand in Sydney): 4 more trees on the shelf (syd_012 to syd_015: the Children's Fig in the Royal Botanic Garden, the Centennial Park southern live oak, the Queens Park Moreton Bay fig, the Grand Drive Port Jackson fig), all approximate pins, 6 leads; 190,665 tokens. The wall is the pin again. Found after: the register's listing pages open in a real browser (curl gets an empty body) and give a text location ("Lawn 44") and measurements, and its Location Maps page links a Google My Map per state with a point per tree. Using those points is Hidde's call (all rights reserved).
- **The register's map points may place a tree** (Hidde, on Claude's legal reading, recorded in DECISIONS.md and CLAUDE.md "Registers"): one point per tree beside a second source, never a bulk copy. The NSW map holds 317 points, 77 in greater Sydney (KML in out/tmp only). Applied at once: syd_012 (Children's Fig) and syd_013 (Centennial Park live oak) now stand on the register's own point instead of the park centre, still approximate. The other four shelf trees are not on the map. Next Sydney pass: place the six-tree Botanic Garden cluster and the other leads from these points, with iNaturalist or the garden's pages as the second source.
- **Third Sydney pass, with the register's points as pins**: 9 trees on the shelf (syd_016 to syd_024): five in the Royal Botanic Garden (Montezuma cypress, confirmed by five iNaturalist fixes within 11 m; strangler fig, altissima fig, black booyong, the Palm Grove weeping lilly pilly), the Centennial Park tuckeroo, the Double Bay kauri on the council's tree trail, and Elizabeth Farm's Macarthur olives and Chinese elm (paid house museum). 13 leads. 211,877 tokens, the best yield of the day. Sydney's shelf now holds 15 verified trees, a full write pass; the claim stays until they are merged.
- **Why so little**: the City of Sydney Register of Significant Trees is "All rights reserved", so no import and no coordinates from it, and its individual rows are mostly 1890s to 1930s plantings. The NSW heritage app hangs (fetch-blocklist). Sydney is a weak research city; next Australian pass should go where an open register with points exists (Melbourne's exceptional tree register is the one to check first), not another Sydney web sweep.

## 2026-12-11 reader judge: the Plaza Centenar de la Ploma fig has its first photograph

- **Live**: sighting 03230d43 on The Ficus of Plaza Centenar de la Ploma (valencia/vlc_011). It is that tree: fused aerial-root trunks behind the low root fence, glossy fig leaves, the plaza's street sign on the corner wall, taken 15 m from our confirmed pin. It is the first photograph of this tree, so it leads (taken_month 12; evergreen, so no season_seen). The reader is mailed through sightings_publish --send.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips, feedback or further photographs. The 33 `lead` rows are still our own account's and September's retired Nara rows. The pin catch-up hit HTTPError again; no pin needed to move, since this one is confirmed. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2026-12-11 reader judge: the Valencia palm photo shows another palm

- **Sighting aa38fbcf**, sent for The Palm of the Palacio de Pineda (valencia/vlc_016). I looked at the photo. It shows a mid-sized date palm in a shrub bed on Plaza del Carmen, in front of the palace facade (door no. 4, the UIMP sign), taken from the square 44 m from our pin. Our palm is register no. 2366 at the centre of the inner courtyard, among the cafe tables. A guide also places "the palm tree and cafe terrace" in that courtyard. So the verdict was `other_tree`. Judged as a new tree, it is held `not_special`: a planted palm among others in a square bed, smaller than the 13.6 m register palm. No mail goes for that reason. vlc_016 still has no photograph.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips, feedback or unquoted notes. The 33 `lead` rows are still our own account's. The pin catch-up in sightings_publish could not read coordinates (HTTPError); nothing needed to move. qa source checks, preflight and i18ncheck are clean.

## 2026-12-11 session: one heavy job on the Mac, and a ButtonWalk idea that did not pay

- **Live**: `scripts/heavy_lock.py` (test: scripts/test_heavy_lock.py). The release check holds it until 07:00, or until every stage passes. nacht-qa takes it before any CI-red simulator work and skips that work when it is held (its scheduled task says so now). Last night nacht-qa started an emulator at 03:00 beside the check and knocked over its iOS test runner. A holder that dies leaves no block: the lock runs out at its time.
- **Tried and not kept**: ButtonWalk starting the app again only when a tap left the screen. Measured on the SE: 281 buttons needed 274 launches, because almost every tap opens something. The walk took 100 minutes signed out, so the change went back. The signed-in side failed on "Timed out while synthesizing event" in a swipe on the map. Last night that side passed, so this looks like the simulator under load; it is not a dead button. Still open: about 20 s per button, too long for buttonwalk.yml's 3 hours. The likely cost is the two settle reads per tap, each a full `debugDescription` of the app; that is not measured yet.
## 2026-12-11 session: the inbox's photos live before the drafts

- **The Marker Oak of Union Ridge Cemetery (chicago/chi_065)** is a new page. The cemetery trustee mailed photos of the bur oak that was bent as a sapling; his photo leads, and the pin comes from its GPS. The page counts as a tip by mail (`found_by_reader.tip`), so it has a web page and is not app-only.
- **The Bur Oak Savanna of Union Ridge (chi_003)**: two more of his photos are in the gallery, and the pin moved about 200 m from the street address to the GPS fix at the oaks. The ol' girl waits as a lead: no photo shows which trunk she is, and three of his Drive links need a sign-in. His draft asks him for one photo of her.
- **The night mail package now does the work before the draft** (Hidde: "can you do these things yourself before setting drafts in dd?"). Step 3a of the nacht-ochtendpakket task: photos are put live, trees published, pins moved and badges granted, and links are checked on the live site, all before a reply is drafted. Only his own consoles, money and calls stay as notes.
- **The inspect page and the stop hook** no longer show a hold when a later verdict put the same photograph live. The Trephina "ghost gum" was the Seville olive (sev_045), live once; the Feed shows it once.
- Drafts: Michèle's reply changed on Hidde's word (she is not added to the test; she gets mailed when the app is in the store). New: Simon's Blue Tree reply (his mail sat in Spam).

## 2026-12-11 reader judge: Valencia's First Ficus of the Glorieta gets a reader's photograph

- **The First Ficus of the Glorieta (valencia/vlc_014)** now leads with a reader's photograph: the whole fig in clear December daylight beside the Palacio de Justicia. It was taken 39 m from our pin, and this is the nearest of the three Glorieta figs. Before this the page showed no photograph, because its Commons photo was held over which of the three it showed. The confirmed pin stays where it is.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback, tips or readers' words. The 33 open leads in _sightings.json are still all our own (`mine`).

## 2026-12-11 reader judge: two Dazaifu trees get a reader's photographs

- **The Great Camphor of Dazaifu (fukuoka/fuk_006)** gets its first photograph: a stranger's view of the fluted trunk under its 1924 natural-monument board. Their whole-tree view is in the gallery.
- **The Flying Plum, Tobiume (fukuoka/fuk_003)**: the same reader's winter-bare view of the propped stems before the main hall now leads, ahead of the Commons photo. Their shot of the sacred-tree board is in the gallery. The pin moved 22 m to their fix and is now confirmed. The board's text and the "please do not tie omikuji to its branches" tag were copied into verify_notes, and the board is named as a source.
- Three more sightings of the plum were the same two files sent again. They were rejected as duplicates, since both pictures are already on the page.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or readers' words. The 33 open leads in _sightings.json are all our own (`mine`), so they are not reader work.

## 2026-12-11 06:05 release check iOS: ready to release

**26 of 26 stages passed**, including all seven languages. No app crash anywhere. The report is at out/release-check/2026-12-10-1952-ios/report.html and the notes are in notes.md beside it.

Fixed during the night, all on main:
- FlowWalk tapped English labels, so every language stage failed. Six controls got identifiers and FlowWalk now taps those.
- ButtonWalk now taps at most three of the same identifier per screen, and the stage limit is 120 min. CI's buttonwalk.yml had been cancelled at 3 h every day since 12-08 for the same reason.
- Two my-trees controls are marked quiet, each with its reason.

Still open:
- No walk taps the sheet's close chevron at full height.
- nacht-qa started Android work at 03:00 during the check. That knocked over the signed-out ButtonWalk runner; the app did not crash. The rerun at 04:30 passed.

For Hidde: build 51 (1.0.7) can be archived. Then five minutes on your phone from TestFlight, and submit with phased release.

## 2026-12-11 night shift (Mac): QA

The evening list was empty. iPhone CI is green on main; the scheduled reds of 12-10 were GitHub having no Mac runners free, and the tests that did run passed. The nightly Android button walk was cancelled at 2 h 30: the signed-in half named three dead Discover tiles, then the signed-out half hung 75 minutes. Each half now has a 65-minute limit (653eab921), so a hang fails by name and the dead-tap pictures come home. On the Mac, Discover signed in passes, and map-pin and the Feed pass signed out and signed in. The hang reproduced twice locally inside Android's own window graphics (`HardwareRenderer.nSetName`) before our code ran. A cold emulator restart cleared it, so it is the emulator, not the app. The dead tiles were seen only on CI; tonight's run brings pictures if they are real. Report: out/night/2026-12-11/qa.md.

## 2026-12-11 reader judge: Osage oranges in Central Park live

- A reader's tree went live: the two Osage oranges just inside the park wall on Central Park West near West 100th Street (new-york/nyc_146), with their photograph as the lead. The pin is approximate because the reader placed it by hand. It is the same reader who sent the North Meadow elm. The photo shows the park edge without picking out one trunk, so the recognition line describes the species' bark, thorns and fruit. I called it live under the brief's "when you hesitate, it goes live". The Central Park park page now counts nine trees and mentions them.
- Nothing else was waiting: no copyright notices, reports, note checks, readers' edits, feedback, unjudged tips or extra photographs.

## 2026-12-11 fifth late attempt, window run

Nothing to publish. No claims stand, READY is 0, health.py is green (rung 2 clear), enrich --next, recognise --stuck and reader_words have nothing, and no SPEED, CODE or BUG rows are open. pagegaps names only three park pages (Arnold Arboretum, Royal Botanic Gardens Victoria, Jephson Gardens). Parks sit under the strict cut, so I left them. Own research is paused, so I dispatched no pass.

## 2026-12-11 fourth late attempt, window run

Nothing to publish. No claims stand and READY is 0. The "awaiting a writer" list is stale files or id and 50 m collisions with live trees, which I left alone. enrich --next has nothing to do and reader_words has no note to quote. Own research is paused, so I dispatched nothing.

## 2026-12-11 late attempt, window run

Nothing to publish. No claims stand, READY is 0, and health.py is green. The reader backlog is empty and there are no new notes. The 384 trees listed as awaiting a writer are stale research files or id and 50 m collisions with live trees. Writing them would overwrite indexed trees, so I left them for a hand check. Own research is paused, so I dispatched no verify or write pass.

## 2026-12-11 01:05 UTC, window run

Nothing to publish this window. health.py is green and no reader input waits (no new notes, backlog empty). Own research is paused and READY leads are 0, so no verify or write pass was dispatched. reader_words has 0 notes to quote (3 mail sentences still wait for the sender's yes). recognise --stuck is empty. pagegaps only names three non-species species gaps and three parks (Arnold Arboretum, Royal Botanic Gardens Victoria, Jephson Gardens). All three sit under the strict Google cut, so I left them. No tool call was refused.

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

## 2026-12-11 session: press lists for Sweden, Norway, Switzerland and Luxembourg (drafted, nothing sent)

- Hidde: "ga dan maar gewoon email adressen en namen klaarzetten per land om te benaderen de komende weken". 81 mails drafted in four private batch previews (drafts/batch-press-{se,no,ch,lu}-2026-12-11-preview.md, gitignored, in the private store): Sweden 27, Switzerland 28, Norway 17, Luxembourg 9, each in the three tiers plus nature magazines, LinkedIn notes for every dream name. mailcheck clean. Row in drafts/OUTREACH.md. About 770k tokens for the four searches.
- Send in waves on his yes; dream names a week before LinkedIn. Not reachable by script: DN, Luxemburger Wort, RTL, Blick, CH Media, Tribune de Genève (a browser session could fill them).

## 2026-12-11 session: Sweden's biggest trees, first pass (3 new) and what the registers are worth

**What changed in the product:** three Swedish giants in the app: Bosjöklostereken (Höör, 9.26 m oak at the Bosjökloster park gate), Trogareds ek (Ulricehamn, a 1940 natural monument by the chapel) and Hjälmseryds lind (Nässjö, called Sweden's thickest lime). Kvilleken, Ekebyhovseken and Old Tjikko were already live.

- Why: Hidde, "kunnen we zweden niet gewoon vullen met de 100 vetste bomen ongeacht welke plek", then "Alleen Zweden" after the three-country scouting.
- Yield: 6 of 34 passed; all 18 county-inventory giants failed (farmland, manors, nothing to tell the trunk apart). ~335k tokens for 3 new trees. The county inventories (now 7 counties, 70k trees over 3 m, out/tmp/se_all/) are a finding aid for farmland, not for visits; a next Swedish pass starts from named natural monuments (naturminne) instead.
- Norway and Switzerland scouted only (Hidde chose Sweden): Switzerland has 620 candidates (Geneva, Fribourg, Jura open data plus famous chestnuts and larches), Norway 245 with almost no girths. Candidates in out/tmp/ch_scout and out/tmp/no_scout.
- **Next run (2026-12-12 or later):** add hor_001, ulh_001, nsj_001, osl_007 and lzn_001 to data/app-first-released.json (today's pace was full at 30 with yesterday's 25).
- To check: eke_001 (Ekebyhovseken) tells people how to reach it, but this pass found no source for a public path; Kvilleken (rkm_001) could take the 2016 Skogforsk grafting fact. Old Tjikko stays: the claim that keepers see visitors as a threat came from a Wikipedia paraphrase, and the park signs the way to it.

## 2026-12-11 third late attempt: same finding

- Pulled, no claims, 0 READY, health green, enrich --next, recognise --stuck, reader_words (0 notes; 3 mail sentences await the sender's yes) and pagegaps unchanged. The pending list is stale or duplicate files only. Shipped nothing.

## 2026-12-11 second late attempt: same finding

- Re-checked after the "window unspent" prompt: no claims, 0 READY, health green (the session hook's "iOS fails on schedule" is not in health.py: iOS app success 2.8h ago), enrich, recognise, reader_words, pagegaps (new page types, strict cut) and open code-audit rows all empty. Only two verified files hold unwritten trees (taiwan 1, wexford 1), under the six-candidate floor. Shipped nothing.

## 2026-12-11 late attempt: nothing left to dispatch

- Pulled, no claims standing, leads.py --ready is 0, health green, enrich --next and recognise --stuck empty, reader_words 0 notes. The 384 "awaiting a writer" are stale or duplicate research files (same trees under other ids, ids clashing with live trees), so no write pass was briefed. Page gaps (3 species, 3 parks) are new page types under the strict cut, left alone. Own research stays paused. Shipped nothing; no claims left behind.

## 2026-12-11 night run: rungs 1 and 2 clear, one enrichment pass

- Rung 1 had nothing: no photographs, tips or notes waiting. Health was green (all lights, no BLOCKER, no reader backlog), so rung 2 was clear too. prepare.py printed no 7-day visits line this run.
- **One small change to the site: Copenhagen's cop_058 (Øregårdsparken tulip tree) now has a best time, late October into November, when the tulip tree leaves turn yellow.** I took it from the species' phenology file, where autumn colour is marked "worth the trip". It is a species-level call, not something seen on this tree. Say so if you want it stricter.
- The pass covered sev_045, cop_058, cop_059 and osl_007 and found nothing else it could source: no register entry, no measured girth for the Dyrehaven oak, nothing for Seville's hospital olive, no striking season for Ris's oaks. The 9 other gaps are recorded as dead ends for 90 days. One thing stays unchecked: the Dansk Træregister entries for Raunkiærs eg and Strbeks Eg, which might match cop_059. Preflight: 0 problems. Claims released.
- **Nine more trees written from the READY leads, app-only for now: Stockholm sto_016 to sto_019, Basel bsl_006 to bsl_008, Luxembourg lux_018 and lux_019.** Zurich got none. The Stockholm stories were rewritten against the register, since the drafts had wrong distances and girths. sto_016 turned out to stand at Lindarängen on Gärdet, not Djurgården, so it was renamed. Basel ages come only from the city register, and the story for bsl_008 gives both dates (1790 and 1845) without claiming they are one trunk. lux_018 claims the thickest plane in Luxembourg (6.50 m); superlatives.py shows no clash. All nine have approximate pins and no photograph.
- Eight leads held, each with a written reason in data/leads: the Haga/Ulriksdal oak (villa district, no public view shown), the Rosendal oaks (already in sto_010), the Petersplatz lindens (replantings), both Zurich trees (life check missing, access unclear), and three Luxembourg register lines with nothing to write from.
- Open for the next session: the fr overlay of luxembourg-city lacks lux_018 and lux_019. Translation passes are paused, and both are app-only, so no page needs it yet. The trees awaiting a writer (384) are the next lane. Not pushed by me; the end-of-window step pushes local commits.

## 2026-12-10 reader judge: the Seville hospital olive goes live on its reader's yes

- **New on the site: Seville's 45th tree, The Olive of the Virgen del Rocío Hospital (seville/sev_045).** The Seville ambassador replied to our question (feedback 2386): "the photo was taken by me". Under BRIEF_READER_JUDGE.md, that yes lifts the `doubt_photo` hold this run. The tree is live with their photograph leading, at their hand-placed pin on the hospital grounds (approximate, `pin_source` "reader's hand-placed pin"). Their note ("the tree is a symbol of health") is quoted unnamed, and the age of about 100 years is given as theirs. The story is in English and Spanish (Seville keeps its es overlay). The counts went up: the English question_meta now says "forty-four more", the English and Spanish FAQs say 33 of 45 are free, and the Spanish title and meta say 45. The same image, sent earlier for the Trephina ghost gum (b7540fe6), is settled as a duplicate of this tree, and the ghost gum's page is unchanged.
- For Hidde: the photograph still has the very even, saturated finish that caused the hold. It went up because the reader says they took it, which is the rule. It is not for Instagram (no GPS fix). If it looks generated to you, take it down with `lead_photo.py` or ask us to.
- Nothing else waited: no copyright notices, queue photographs, reports, note checks, reader edits, tips or other feedback. The mail reply had nothing to quote (`reader_words.py --done 2386`). The 33 `lead` rows are still our own account's. qa source, preflight and i18ncheck are clean.

## 2026-12-10 reader judge: the same olive photograph comes back as a tree in Seville, held for a yes

- Nothing changed on the site. One tree waited: "Olivo" (app sighting e3672597), from the Seville ambassador's account. It is pinned by hand on the grounds of the Hospital Virgen del Rocío, and their note says the tree is a symbol of health there. The photograph is the same image this account sent earlier today for the Trephina ghost gum (b7540fe6). It has the same stock or generated polish: a flawless sky, even HDR sharpness, a perfectly centred crown and no camera date. Held `doubt_photo`. This time the tree came with a submissions row, so the standard mail asking whether they took it goes at the next knock (hold_reply, row 2385). If they say yes, it goes live at their pin (approximate, placed by hand), and that answer settles b7540fe6 too.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback, unjudged tips or unquoted notes.

## 2026-12-10 reader judge: a photo sent for the Trephina ghost gum is held, it shows an olive elsewhere

- Nothing changed on the site. One photograph waited (app sighting b7540fe6, from the Seville ambassador's account). It was sent for the Ghost Gum of Trephina Gorge (tgg_001), but it shows a broad olive in a planted bed of red-flowering shrubs, with a stone kerb and a road in front. That is a Mediterranean park, not the outback. So the verdict is `other_tree`: it became a lead, and the lead is held as `doubt_photo`. The image has a stock or generated polish, there is no camera date, and the account has no other photograph to compare it with. Its coordinate is our Trephina pin, not where it was taken. The ghost gum's page is unchanged.
- No mail went: the sighting was only collected, so there is no submissions row (`hold_reply.py` said so). If a session wants to ask, the question is whether they took it, and then where it stands.
- Nothing else waited: no copyright notices, no reports, no note checks, no reader edits, no feedback, no unquoted notes. The 33 leads in _sightings.json still at `lead` are our own account's test photographs (`mine`), not readers'.

## 2026-12-10 session: 27 trees in rich countries before big-name press

**What changed in the product:** Zurich 6 to 14 trees (the Enge walk: Escher's sequoia, the Belvoirpark thuja and walnut, the Rieterpark wingnut and Wesendonck beech), Basel is a new place with 5 (the Pfalz chestnuts behind the Münster, a cornelian cherry of about 250 years, the Spalentor sequoia, the Wenkenpark grove), Luxembourg City 10 to 17 (the Bridel linden now its oldest; place copy rewritten so it stays true, French overlay too), Stockholm 9 to 14 (the two Kungseken, the Karl Johan oaks with the 1821 silver spoons, Lidingö's natural monument, Blockhusudden), Oslo 7 (the Ris church oak), Lucerne 1 (the Schweizerhofquai linden, survival asked of readers). In the app at once; 25 have web pages from this deploy (data/app-first-released.json), Oslo's and Lucerne's on a later day under the pace.

- Why: Hidde, "zwitserland en noorwegen en zweden doen daar is money", "en luxemburg": rich countries were thin before big-name press there. The 11-24 research pause lifts for these four only (`RESEARCH_OPEN_COUNTRIES`, findable.py; DECISIONS.md).
- Lesson, with numbers: register-led passes delivered (Zurich 8, Basel 5, Luxembourg 7, Stockholm 9 verified), from-zero passes did not (Bern 0, Lugano 0, Oslo 1, Lucerne 1). About 1.86M tokens for 27 trees (~69k a tree, far over the 15k target, mostly the four from-zero walls). Next passes in these countries go only where a register is: Gothenburg (316 candidates, CC0), more of Stockholm.
- New register: Sweden's Länsstyrelsen "skyddsvärda träd" layers for Stockholm and Västra Götaland (OPEN_DATA_SURVEY.md), finding aids only, no dots.
- Geneva refused a verify claim (21 trees against a target of 20); not raised.
- Four Stockholm register giants (sto_015 to sto_018, 6.4 to 7.5 m) went to data/leads/stockholm.json: nothing tells a visitor which trunk; a reader photo or GPS fix ships them.
- Waiting: Luxembourg's six Commons photographs (CC BY-SA 4.0 / CC BY 4.0) need a look at the pixels before approval; Oslo and Lucerne web release; Gothenburg verify pass.

## 2026-12-10 night run (fourth attempt): same state, no trees

- No claims, 0 READY, health green, enrich/recognise/reader words empty, code-audit 0 open, pagegaps only parks (strict cut) and non-species. Own research paused. Nothing shipped; 3 mail-quote sentences wait for the senders' yes.

## 2026-12-10 night run (third attempt): nothing left on the ladder, no trees

- Pulled, no claims stood, 0 READY leads. The 384 "awaiting a writer" trees in `prepare.py --status` are phantom: `passcheck.py --pending` shows them as published under other ids (duplicates), id clashes with live trees, or stale files. Not written, to avoid overwriting live trees.
- Health green, enrich and recognise empty, reader words 0, code-audit has 0 open rows, pagegaps only strict-cut species and parks. Own research is paused, so no verify pass. Nothing shipped.

## 2026-12-10 night run (second attempt): one app SPEED row fixed, no trees

- No claims stood, 0 READY leads, enrich and recognise empty, health green. Own research is paused, so no trees.
- App: a hidden TreeDetail (built under the card when a pin is chosen) no longer fires notes, photo-authors or translation requests until the page is shown (`pageShown` gate, 24682a4e9). Code-audit row set fixed. Not built here (Linux); ios.yml on main is the check. For Hidde: next build carries it.

## 2026-12-10 night run (17:30 window): nothing to build, one note read

- Rung 2 clear (health.py: iOS app green 3.3h ago, so the scheduled-failure warning at session start was already past; no BLOCKER). Rung 1: one reader note (Mrákotín pear, kind) read and marked seen; nothing waited over 24h.
- Own research is paused and the shelf has 0 READY leads; the `passcheck.py --pending` files are stale or held duplicates. `recognise.py --stuck` empty, `reader_words.py` has 0 notes to quote (3 mail sentences wait for the sender's yes). `pagegaps.py` shows only 3 species and 3 park gaps, all under the strict cut. No tree, no code change this window.
- For Hidde: the drafts listed at session start are still unsent (Android launch mail, reader replies to Hans-Erik, Steve and Simon). Two Dependabot branches (astro 7.4.14, supabase-js 2.120.0) are open for a session to merge by hand.

## 2026-12-10 reader judge: two reader photographs on the Estrela dragon tree

- **Product**: the Dragon Tree of the Estrela Garden (Lisbon, lis_012) now leads with a reader's photograph: the whole umbrella crown in daylight, sent from the app 16 m from our pin. Their second photograph (the forking branches under the crown) and the old Commons photo sit in its gallery. Reader mailed by sightings_publish.py.
- Nothing else waited: no copyright notices, no reports, no note checks, no edits to readers' own trees, no new trees or tips, no feedback.
- Preflight 0 problems, qa source checks clean, i18ncheck clean, season check clean (evergreen, no season set).

## 2026-12-10 session: Cloudflare in front of ancienttrees.app

- **Product**: the site now runs through Cloudflare (free plan). AI crawlers and agents that ignore robots.txt are blocked there, and the app feed and data files under /api/ take at most 50 requests per 10 seconds from one address. Google, Bing and readers are not affected. The privacy page names Cloudflare. DECISIONS.md 2026-12-10.
- **How**: DNSSEC off at TransIP, zone added at Cloudflare, the 5 records its scan missed added by hand (rsend, send, open, verification, google._domainkey), every record compared with TransIP (0 differences), then the nameservers switched. Checklist CLOUDFLARE_MOVE.md.
- **Finished the same afternoon**: Cloudflare active after ~5 minutes; through its edge the site, /terms, the feed and www answer, GPTBot gets 403, Googlebot 200, mail records unchanged. DNSSEC back on (key tag 2371, alg 13), the registry's DS matches Cloudflare's and 1.1.1.1 and 8.8.8.8 resolve. Cloudflare also prepends its own AI-bot list to robots.txt; ours follows intact and theirs only refuses more.


**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-12](archive/LOG-2026-12.md)
- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.

## 2026-12-10 night run (fourth attempt, same window): nothing to do, shipped nothing

Same again: no claims, READY 0, health clear, enrich and recognise zero, pagegaps only parks. Only taiwan and wexford hold one unwritten tree each (under the pass floor). The Swift APP-SPEED row needs a Mac.

## 2026-12-10 night run (third attempt, same window): nothing to do, shipped nothing

Same finding a third time: no claims, READY 0, health clear (iOS run green again), enrich and recognise at zero, pagegaps only parks and unknown species. passcheck --pending: only taiwan and wexford (1 tree each, under the six-candidate floor) are real; the rest of the 384 are stale or duplicate files. Own research is paused, so no verify pass.

## 2026-12-10 night run (second attempt, same window): nothing to do, shipped nothing

Re-checked after the early-stop note: no claims standing, leads.py --ready 0, health.py clear, sightings queue empty, enrich and recognise at zero, reader_words 0 (3 mail sentences wait for the sender's yes). The "awaiting a writer" shelf is stale files, duplicates of live trees or id clashes, not writable. Only open audit row is the Swift APP-SPEED one, which needs a Mac.

## 2026-12-10 night run (15:10 window): nothing to do, shipped nothing

No trees, no site change. health.py was clear (rung 2). Reader notes: one new note (Mrákotín pear tree, harmless), marked seen. The ladder found nothing else for a night run:
- Own research is paused, and READY leads, enrich and recognise are all at zero.
- pagegaps shows only parks and "unknown species", which the strict cut keeps out of Google anyway.
- Outreach has 18 drafts open, so sourcing stays paused.
- The one open code-audit row (APP-SPEED hidden TreeDetail fetches, TreeDetail.swift:2485) is Swift, and this Linux runner cannot build or test it, so it waits for a Mac session.
- The "awaiting a writer" shelf (384) is stale or held files, not writable.
- The session-start note about iOS failing on its schedule is out of date: ios.yml was green 1.0h ago.

## 2026-12-10 reader judge: one mail reply, nothing else waiting

- Nothing new from readers: 0 copyright notices, 0 photographs in the sighting queue, 0 open reports, 0 note checks, 0 edits to readers' own trees, no unjudged tips, nothing late in reader_backlog. The 33 leads still at `lead` in _sightings.json are all our own account's test photographs (`mine`), never published by a run.
- Feedback 2374 (mail reply from the New Orleans ambassador): no to switching to New Mexico, he keeps posting on Louisiana live oaks. Closed `handled`; the New Orleans badge stays.

## 2026-12-10 session: Android visitors to Google Play, prepared (off)

- **Ready, not live**: `PLAY_LIVE = false` in site/src/lib/site-config.ts. On: every "Get the app" tap on an Android phone goes straight to Play (as iPhone to the App Store), the waitlist goes, /app and shared trees give Android a plain button to Play, /open and /get send Android to Play, /app says "Free on iPhone and Android". **Live now**: the laptop QR encodes ancienttrees.app/get, which sends each phone to its own store (Android to /app until the flip), so no store badges anywhere (Hidde: the QR should just be smart, as AllTrails'). Mock-up: drafts/design-2026-12-10-play-link.
- **Before the flip**: the same /open change in Ancient-Trees-Org/ancienttrees-open (open.ancienttrees.app/open still sends everyone to the App Store).

## 2026-12-10 session: mail in Spam is named to Hidde on top

- **A person's mail that lands in Hidde's Spam now opens the morning page**, with "mark as Not spam", even when the reader judge already handled it. Rebecca's reply to "Your Hiroshima badge" (12-07) sat in Spam; the scripts had read it there and the badge came off the same day, but the morning mail list only said "(It was in Spam)" among the answered mails, so to him it looked missed. Changed: the nacht-ochtendpakket and nacht-ochtendpagina task prompts, and one line in CLAUDE.md. The scripts already read INBOX and Spam (`BOXES` in outreach_inbox.py, also used by reader_mail_replies.py).

## 2026-12-10 (night run, fourth attempt, same window)

Shipped nothing; same findings as the third attempt (no claims, 0 READY, no enrich work, 0 reader notes to quote, every pending research file stale or clashing with live ids). Smoke is still red from the run before the retry fix, and I still cannot dispatch it (403), so the fix stays unproven until a push that actually runs it.

## 2026-12-10 (night run, third attempt, same window)

Shipped nothing. Own research is paused and the shelf holds nothing to write. `leads.py --ready` is 0, `enrich.py --next` has nothing, `reader_words.py` has 0 notes to quote (3 mail sentences wait for the sender's yes). The `passcheck.py --pending` files are all stale, or have id clashes or duplicates within 50 m of live trees, so a write pass would overwrite live trees or double them. No claims stood. Health rung 2: the smoke failure (signed-in save on /aarhus/black-locust-on-moesgards-mound) was run 48549665641 on 7dbac0b, before f8a884a added the one-retry-with-a-fresh-session fix. The two runs since were skipped. The fix is not yet proven. If the next smoke run that actually runs still fails on that line, treat it as the page's fault and reproduce it live first (CLAUDE.md QA 2).

## 2026-12-10 (night run, second attempt, same window)

Nothing shipped, and nothing was left to ship. No claims standing, `leads.py --ready` is 0, `enrich.py --next` has nothing, `recognise.py --stuck` is empty, `reader_words.py` has 0 notes to quote (3 mail sentences wait for the sender's yes). Own research is paused, so the verify and register lanes stay shut. The only open page gaps are 3 park pages (Arnold Arboretum, Royal Botanic Gardens Victoria, Jephson Gardens) and 3 species; both sit under the Google strict cut, so I left them. Smoke is still red on the last overlapping-push run; the newest run was skipped and the retry fix needs the two env lines from the entry below (I could not dispatch smoke.yml, 403). For Hidde: those two lines in smoke.yml.

## 2026-12-10 (night run, window from 12:51 UTC)

Rung 2: the smoke test was red on its signed-in save round trip (the real test session did not paint the page signed in). It had alternated green and red all morning, in step with overlapping pushes: Android, iOS, deploy and smoke each sign the one test account in and reset its password, which probably ends a session minted minutes earlier. I could not rerun the failed run (no permission) and could not prove the cause. Change: smoke_test.py now mints one fresh session and tries the round trip once more; two reds in a row still fail. The retry only runs when the step has SUPABASE_SERVICE_KEY: smoke.yml's "Smoke test in headless Chrome" step needs `env: SUPABASE_SERVICE_KEY: ${{ secrets.SUPABASE_SERVICE_KEY }}`, which this runner's token may not push (workflows permission refused). For Hidde: add those two lines to that step. Until then the retry does nothing. Own research is paused and the reader backlog is empty, so nothing else was taken.
## 2026-12-10 reader judge: three autumn photographs on the Villa Sciarra ginkgo in Rome

- A reader sent three photographs of the Ginkgo of Villa Sciarra (rom_001, sighting 6e1298e1, 13 m from our pin), all looking up its furrowed trunk into a gold autumn crown. Species and description match. They went into the gallery (`strip` plus reader_extras, none left off). Another reader's whole-tree shot from the lawn stays the lead because it shows more of the tree. All three are filed `season_seen` turning, month 12, and season_seen --check is clean.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips or feedback. The 33 `lead` rows are still our own account's. The pin catch-up in sightings_publish could not read coordinates (HTTPError); the pin is confirmed, so nothing moved. qa source checks, preflight and i18ncheck are clean.

## 2026-12-10 reader judge: the Trate reader's mail filed, nothing else waiting

- The Trate reader replied by mail (feedback 2369) that they had uploaded the full information board and updated the species in the app. The earlier run today had already done both: the board image (sighting 6b0de605, three languages, the 1910 postcard and Reichert's 1864 engraving) is read into `verify_notes` and the story, and the species is Large-leaved Lime. Closed `handled`, and in reader_words closed as not for quoting. No mail from a run. Splitting the board into two images is not needed.
- Nothing else waited: no copyright notices, queue photographs, reports, note checks, reader edits, tips or late items. The 33 `lead` rows are still our own account's. qa source checks, preflight and i18ncheck are clean.

## 2026-12-10 session: a stalled deploy now goes live on its own

- **What changed:** when GitHub Pages hangs on a deploy, the site now goes live on a second try. On 2026-12-09, 7 of 24 deploys hung in "syncing_files" until the ten-minute limit, and the built-in second attempt failed all seven times. It reused the commit as the deployment's name, the same name the first attempt had just cancelled.
- **How it works:** `scripts/pages_retry.py` deploys the same artifact again through the Pages API. It runs only when the first attempt fails, or when the deploy is dispatched with `-f retry_test=true`. GitHub accepts only an existing commit as the name: a made-up name returned 404 in the first real stall today (run 48519479503). So the retry is named after the commit before this one, then the one before that. The content is this run's build; only the label in the deploy history points one commit back.
- **Proved:** run 48535162695 with `retry_test`. The first deploy went live, then the retry went live as well under the name 871043422, in 92 s.
- **Breakage on the way:** a species intro added today (myrtle-beech) had a 163-character meta description. The build refuses anything over 155, so every deploy from about 10:40 failed in the build until the shorter line went in (49e555bb6). No check before the push catches this today.

## 2026-12-10 reader judge: a Dyrehaven oak live, the Cmurek linden's board read

- New tree: **The Broad Oak by Vildthusvej** (copenhagen/cop_059), a squat, furrowed veteran oak on the open grass of Jægersborg Dyrehave. The reader sent it from the app with their phone's location, and it stands 308 m from Raunkiaer's Oak, so it is a different trunk. The reader gave no species, so it is listed as Oak (Quercus sp.). Their photograph leads (December, bare).
- Trate, the Castle Linden of Cmurek (trt_001): the reader who added it sent an image of the tree's information board, put up by Slovenia's nature conservation institute (ZRSVN). It is a flat image of the board, not a photograph of the tree, so it stays off the page (rejected: no tree in frame). Its text is now the page's source: 780 cm girth measured in 2023 (`girth_cm`), "thickest castle linden in Slovenia", probably planted in the first half of the 16th century (age 475 to 525 by the board, beside the reader's 500), the viewing platform in its crown from before WWI until about 1985, the concrete filling of 1954, and its status as a natural monument. The story, question_context and age FAQ were rewritten. The board's English text is in `verify_notes`.
- No copyright notices, reports, note checks, reader edits, further photographs or open feedback. preflight 0 problems, qa source checks clean, i18ncheck clean.

## 2026-12-10 session: Brimmon Oak caption photo off; text over a photo keeps it off the page

- Hidde, on the Brimmon Oak (Newtown): "deze zou ik offline halen met tekst erop". The rainbow shot with a caption, @thetreehunter and a name in the corners came out of the gallery (`sightings_publish.py --unstrip 67095dd4...`). New rule in BRIEF_READER_JUDGE.md and CLAUDE.md "Photos": text laid over a photograph keeps it off the page, lead and gallery alike. No mail to the reader.
- Open, for Hidde: the four posed-people leads from the same reader this morning (Gresford, Mrákotín, Chirk, Brimmon) stay up as stand-ins ("mss is het prima voor nu maar als opvulling"): the first photograph with the tree as its subject takes the lead from them (BRIEF_READER_JUDGE.md, under "The best photograph leads"). Never on the feed ("dus niet op de feed zetten"): photo field `people_subject` on the five posed shots, skipped by feed_publish.py, which hides the rows already up at its next run. Guarded since: preflight check_posed_people_never_lead_over_the_tree() (a posed lead over a reader photo of the tree fails the push), sightings_publish.py takes `people_subject` from the verdict and sends an `add` to the gallery; scripts/test_posed_lead.py.

## 2026-12-10 reader judge: the Trate linden named a large-leaved lime

- **Trate (trt_001)**: the reader who added the Castle Linden of Cmurek suggested the species Large-leaved Lime (report 1000197). It is their tree, and their May photographs (large heart-shaped leaves) do not contradict it, so the species is now Large-leaved Lime (Tilia platyphyllos). The story no longer says we do not know which lime it is. Trate has no translations.
- **Script and brief disagree**: the brief says to close a suggested edit that changed the page as `changed`, but `tree_reports.py --close` refuses `changed` and only allows it through `--thank pin|dead`. Report 1000197 is closed `holds`, which still clears the reader's "pending", even though the page did change. For a session: let `--close <id> changed` through for `suggested edit` rows. contributor_reply.py already holds a `changed` correction that has no reply_text, so no mail would go.
- Nothing else waited: no copyright notices, queue photographs, note checks, reader edits, tips, feedback, readers' words or late items. The 33 `lead` rows are still our own account's. qa source, preflight and i18ncheck are clean.

## 2026-12-10 session: Android callback allowed, send list cleaned

- **Supabase**: Hidde added `app.ancienttrees.map://auth-callback` to the redirect allow-list (done 2026-12-10), so build 13's sign-in link opens the new app only. The 12-09 "For Hidde" line is answered.
- **Send list**: sent_drafts.py now drops rows for draft files that no longer exist and closes a batch file by `"status": "closed"`; 18 drafts marked sent, the rest closed with a reason. Open: Steve (Union Ridge), reader 1000195, the Android launch mail.
- Replies sent on his word: William (New Orleans, asks to switch his ambassadorship to New Mexico), Peter (Trate), Andrew (Denver), Hugo (Lisbon).

## 2026-12-10 reader judge: five Welsh and Czech trees get their first photographs

- Live: the Wales ambassador (the tree hunter, signed in since yesterday) sent eight of his own photographs from five tree pages that had none: the Brimmon Oak (newtown/brm_001, measuring the trunk in August, plus the whole tree under a rainbow in the gallery), the Oak at the Gate of the Dead (chirk/chr_001, the split bole in May with a walking group, a second shot in the gallery), Overton Yews (overton-on-dee/ovr_001, the propped hollow yew in its railings, a second side in the gallery), the Gresford Yew (gresford/gfd_001, people stretching round the trunk) and the Mrákotín pear (mrakotin/mrk_001, bare in February). People stand in most of them; our terms leave that to the sender. The rainbow photo carries his own name and handle, so it is his, but its caption keeps it out of the lead.
- Pins unchanged: the photographs were sent from the pages, so their coordinates are our own pins.
- The Mrákotín story lost a colon reveal that preflight flagged once the page had a photograph. Its verdict stub was missing (judgement.py --scan did not make one for a photo already published), so it was added by hand.
- Nothing else waited: no copyright notices, reports, note checks, readers' edits, feedback, further photographs or unquoted notes.

## 2026-12-10 session: AI search refused too; the terms say the collection is ours

- **Product**: robots.txt now refuses AI search as well as AI training (ChatGPT search, Claude, Perplexity), the AllTrails line; Google, Bing, Apple and DuckDuckGo stay welcome. Reason: 4 of 1,068 sessions since 11-24 came from ChatGPT, and an AI answer replaces the visit. /terms gets AllTrails' restrictions: personal non-commercial use, a "What is ours" section (no bulk copying, scrapers, AI use or commercial use without a written licence; search engines within robots.txt; the EU text and data mining reservation). No prices. DECISIONS.md 2026-12-10.
- **Not done, on purpose**: licence prices, an RSL line, a penalty sum, Cloudflare (only once a real scraper shows).

## 2026-12-10 night run, fourth attempt: nothing to publish

- Claims: none. READY: 0. Verified files under data/research/ are almost all stale (already published); alp_001/002 are duplicates of apj_001/002 and wait for a hand check. Own research paused, so no verify dispatch; enrich and recognise have nothing.
- Deploy red in health: the latest runs were cancelled by newer pushes, one is pending (48527275853). No build error seen. iOS red is Swift and not buildable here.

## 2026-12-10 night run, third attempt: three species intros

- Rung 9: wrote species intros for Black Alder, Algerian Oak and Myrtle Beech from our own trees (data/species/). Every figure comes from a tree page of ours. Preflight clean. No trees made; the species pages stay under the strict cut, so nothing new for Google. Left: park intros (Arnold Arboretum, Royal Botanic Gardens Victoria, Jephson Gardens) and "species not established".
- Orientation found no claims, 0 READY, nothing for enrich or recognise. Own research stays paused.

## 2026-12-10 night run (10:30 window): nothing to publish

- Rung 1: one new tree note (Trate linden, Cmurek castle), read and kept, marked seen; no note checks open, no reader backlog over 24h, 6 reader photos wait for the reader judge (it owns them).
- Rung 2: health red on Build and deploy and iOS app. The deploy failure (48519479503) was GitHub Pages' 404 on the retry step; a pages_retry fix is already on main and a newer deploy was running when checked, so nothing to add. The iOS failure was not opened. The one open code-audit row (APP-SPEED-hidden-tree-page-fetches-on-every-pin) is Swift, not buildable on this runner.
- Second attempt (same window): no claims standing, 0 READY, passcheck --pending holds only stale or duplicate/id-clash files (needs a by-hand fold, not a write pass), enrich/recognise/reader_words empty. Deploy failure predates the pages_retry fix; a deploy with the fix was pending. Still nothing to ship.
- Rungs 5 to 9: own research paused, 0 READY leads, nothing in enrich, recognise --stuck or reader_words; pagegaps shows only species and park gaps below a real need. No trees made.

## 2026-12-10 reader judge: a tulip tree in Hellerup

- Live: copenhagen/cop_058, the Twin-Stemmed Tulip Tree of Øregårdsparken, from a reader's app photo (bare in December, two tall stems from one trunk, the tallest tree in its lawn); pin is the phone's fix inside the public park, so confirmed; photo filed December, `season_seen` bare.
- Taunggyi tgy_001's second photograph (the monastery gate its story names) put in the gallery; the fig stays the lead.
- Nothing else waited: no copyright notices, reports, note checks, readers' edits, feedback or unquoted notes.

## 2026-12-10 session: iOS CI red since 12-09, two causes fixed

- **A real app crash, caught before any build shipped it:** TreeRiseLayer (12-09) builds a PinPull on every redraw, and its MainActor deinit aborts the app ("pointer being freed was not allocated", the 11-16 SheetDragClock crash). It took down a different unit test each run. PinPull and TreeRise now carry `nonisolated deinit {}`; qa's check for this missed them because `@Observable` stood on the class line, and now reads attributes.
- **appfit's map-pin red was the check:** it judged the pin card at Apple Maps' 16 against the tree page laid out under the screen (drawn ahead since 12b41ac9c). Elements below the screen no longer vote; tab-feed joined the floating bar; SweepFrames waits for the card to stop moving (the BURIED header was the sheet still rising). Test: scripts/test_appfit_below_screen.py.
- Not touched: AmbassadorAskWalk and testPanningTheMapMovesTheList failed once each in the 09:22 run; judge them by the next run.
- Also today: Steve's reply sent (Union Ridge, Chicago): photos as attachments, ambassador ask.

## 2026-12-10 session: Union Ridge trustee answered the archive ask

- Live: chi_003's pin moved 1.7 km east onto the cemetery (it stood off the grounds, as the trustee wrote); story and Chicago FAQ carry the cemetery's girths (160, 148, 146, 144 in) beside the two 2016 estimates.
- Leads: the oldest bur oak (406 cm) and the bent marker oak, waiting for the photos. His photos came as Google Drive links behind a sign-in, four never uploaded; the reply asks for attachments.
- For Hidde: drafts/reply-steve-union-ridge-2026-12-10.md waits for your yes (photos, pin check, ambassador for Chicago).

## 2026-12-10 session: Play listing checked, reviewers can sign in again

- Later the same day: a new feature graphic (the opener photograph, icon and the site heading, out/tmp/feature_graphic.py) and data safety with email and user IDs required since the sign-in wall, both sent for review with the reviewer sign-in details. Open: the five Android screenshots predate the new tab bar (Map, Discover, Feed, Profile, Collect) and one says "Autumn is here"; a new set after the iOS store set (sage ground, signed in, demo names) is still to make. A signed-out debug build past the wall showed Discover stuck on its placeholders in the emulator, not looked into.
- Then the new Play screenshots, sent for review (Hidde: "goed zo"): five panels, no opener panel, sage ground, the iPhone listing's captions, build 13's tab bar, a phone of today's 20:9 shape running off the bottom. Signed in, made-up names (`-demo-names`, new on Android), Alex with a picture, a flag and followers, and the Feed and New from visitors led by the most colourful readers' photographs (`-demo-pick=`, new, debug only: the Washington maple and the Greenwich, Formigine and Kasama ginkgos). Not a single blossom photograph in the ~900 posts yet. Discover was stuck earlier because the emulator could not resolve supabase.co; it runs with `-dns-server 8.8.8.8` now. play_frames.py refuses a screen squeezed to 9:16 (Hidde, the second squat phone).
- **Found and fixed**: Play's sign-in details for the new app said browsing needs no account (untrue since the wall) and offered only "any Google account", while Google's reviewers may not create accounts. The reviewer Gmail made on 2026-11-17 for the old Play app had never been carried over. Now: "Reviewer Google account" with that address and its password (typed by Hidde, only in Play Console > App content > Sign-in details) and new instructions (Continue with Google, then the whole app is open). The account exists on our side, email confirmed, not banned; a Google sign-in with the same address joins it.
- Store listing checked: text as approved (drafts/play-store-listing.md, play_listing_check.py clean, 8 languages), five Android screenshots and the feature graphic in place. Small: one screenshot still says "Autumn is here"; the feature graphic is the logo alone.
- Crashes: Android none in 14 days; iPhone one new SIGKILL on build 48 (2026-12-08, one phone, same main() stall as the earlier hangs, answered in crashes.py).

## 2026-12-10 session: Android build 13 in review for the closed test

- Build 13 sent to Google for review on the Alpha closed-test track, notes in nine languages. In it: the map and Discover search open at once (one index built ahead), every language reaches every phone (no language split, so Android's per-app language works), email sign-in alone with a back arrow (same as the iPhone).
- Release check on the final bundle: READY, 15 of 15 (out/release-check/2026-12-09-1940-android). Play's one warning is the usual missing native debug symbols; no devices lost.
- Still Android-side: flying to a far searched place (iPhone has it, data/map-parity.json row open).
- Production access requested 2026-12-10 10:01 (answers as sent, longer drafts in drafts/play-production-access-2026-12-10.md; installs 10k to 100k). Google mails the account owner, usually within 7 days.
- For Hidde: Once Play delivers 13, uninstall the copy installed by hand once (other signing key). Once Play has released 13 to testers, 13 goes into data/android-releases.json "released".
- The 2026-12-09 "For Hidde: add a Supabase redirect for old apps" line is void: he decided the test apps are replaced, no redirect needed.
## 2026-12-10 night run, fourth attempt: nothing shipped

Same picture: no claims, 0 READY, the "awaiting a writer" list is id collisions with live trees or stale files (not safe to write without reassigning ids by hand), reader_words 0, recognise --stuck 0, enrich nothing. iOS CI runs (schedule and push) are in progress again. Nothing left on the ladder while own research is paused.

## 2026-12-10 night run, third attempt: nothing shipped

Re-checked: no claims, 0 READY, shelf is stale or duplicate files (see the entry below). health.py rung 2 is only the iOS run, whose newest scheduled and push runs are still in progress (earlier red was the missing macOS runner). Reader words: 0 waiting, 3 mail sentences wait for the sender's yes. Own research paused, nothing else on the ladder.

## 2026-12-10 night run, second attempt: nothing shipped, state read

No claims standing, 0 READY leads. Of the "awaiting a writer" shelf only taiwan (1) and wexford (1) are real; the rest are stale files or entries that duplicate live trees under another id (alpujarras, cardiff, cyprus, croatia, granada and others; hard rule 3 forbids merging them as-is), so no write pass was dispatched (under six). Own research is paused, so no verify pass. iOS CI red (3 scheduled runs): the log says GitHub never acquired a macOS runner ("capacity constraints"), not a code failure; nothing to fix, it passes when run by hand. For Hidde: the stale `*-verified.json` files and id collisions on the research shelf want a tidy session.

## 2026-12-10 night run: Trending row retries after a failed load; iOS CI red left for a Mac

- Rung 2 only. Fixed the one open app BUG (Home.swift: a failed Trending load was remembered as loaded, so the row stayed empty for the whole session; it now asks again at the next appearance). Row marked fixed in data/code-audit.json (d8efc5ead). Not built or tested here: the runner has no Xcode, so CI is the check.
- iOS CI is still red on its schedule (3 in a row). The 12-09 push run fails in `BackKeepsPlaceWalk.swift:47`: "Failed to swipe up feed ScrollView: Timed out". The 12-10 scheduled run failed the "Does it line up" steps. A UI-test or layout problem that needs the simulator, so left for a Mac session. The open SPEED row (hidden tree page fetches on every pin) is not a night run's.
- No reader work waiting (reader judge ran 0.1h before). Own research is paused and nothing is ready to write. Page gaps are only noindexed species pages and three park pages, so skipped. The morning package and QA markers are the Mac shift's, not touched.
- For Hidde: the iOS schedule failure above, and the ios.yml run in progress may show more.

## 2026-12-10 reader judge: the Cmurek linden's note answered, its spot by the castle bridge in the recognition line

- The reader who added the Castle Linden of Cmurek (trate/trt_001) left a note under it, flagged `given`. Most of it was already on the page: the 500-year figure (theirs), the 12th-century castle and the cliff down to the Mura. One new detail was useful: the tree stands in front of the bridge to the castle entrance. That is now in the recognition line and in verify_notes. The note check is closed `fixed`, with a short answer of ours under the note. The castle museum's award is not about the tree, so it was left out.
- Nothing else waited: no copyright notices, queue photographs, reports, reader edits, tips, feedback or late items. The 33 leads at `lead` are our own account's photographs (`mine`) or old ones that already have verdicts.

## 2026-12-10 reader judge: three more photographs of the Cmurek castle linden in its gallery

- The reader who added the Castle Linden of Cmurek (trate/trt_001) sent the promised photographs: the tree in snow (January), on a frosty November morning, and in full summer leaf from the castle bridge. All three are the same tree (benches, information board, the low split of the trunk) and are now in its gallery behind the lead, which is their own bare-tree photo and still the best view. Each one is filed by what it shows (snow, bare, green). The light score called the snow shot colourless, but that's the snow, so it went up anyway. The information board can't be read in any of them, so it is still unread.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips or feedback. The 33 leads still at `lead` are old ones that already have verdicts, mostly photographs from our own account.

## 2026-12-10 reader judge: one mail reply filed, nothing on the site changed

- The reader who added the Castle Linden of Cmurek (trate/trt_001) replied by mail: more photographs and an old cypress are coming, and a friend will photograph the information board. Nothing to act on yet, so feedback 2359 is closed `handled`, and in reader_words it is marked as not a note to quote. When the board photograph arrives it gets read into the tree (BRIEF_READER_JUDGE.md "A sign in their photographs").
- Nothing else waited: no copyright notices, queue photographs, reports, note checks, reader edits or tips. The 33 leads still at `lead` are our own account's photographs.

## 2026-12-10 reader judge: a Guildford sugar gum into Perth

- **Live**: perth/per_007, The Guildford Sugar Gum, sent through the app with the photograph's own location (163 James Street, Guildford). The whole pale-barked gum in daylight; one of the James Street line on the City of Swan heritage inventory (inHerit 07097, probably planted late 1890s; Echo News ties it to the 1897 jubilee and the 1999 campaign that saved the gums). Reader's 130 years in the story. Placed in Perth (Guildford is a Perth suburb), not a new place; Perth intro and two FAQ answers now count it.
- Their second photograph, a screenshot of a printed history page, left off as `screenshot`; its facts checked against inHerit and Echo instead.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback or reader words open.

## 2026-12-10 night shift (Mac): QA, Android button walk partly fixed, iOS red was GitHub's

- **Evening item**: no bounces at all in INBOX or Spam since 2026-12-08, so send-email's example.com refusal took. Closed.
- **iOS red**: the scheduled run never got a GitHub Mac; the push run's one failure (BackKeepsPlaceWalk, a UI-query timeout in the Feed) passes on the simulator on current main, both variants. No app change.
- **Android walk and spacing red**: both passed on a fresh dispatched CI run (48454746125), and the sign-in form walk passes locally. Flakes, nothing changed.
- **Android nightly button walk** (red since at least 12-04): the which-maps-app question from Take me there stayed open into the next screens in CI's one process, so its Close and Google Maps read as dead on My trees and the Feed. Reproduced locally, fixed in the walk (1a80c5869), green. Still open: Take me there on a pin card and two Discover tree cards read dead on CI only (API 35, no Maps app); CI now keeps the dead-tap screenshots (eec17f9fd) so tonight's run shows them. Report: out/night/2026-12-10/qa.md.

## 2026-12-10 reader judge: a monastery fig in Taunggyi, Myanmar

- **New tree, Taunggyi (Myanmar), taunggyi/tgy_001 The Great Fig of Min Kyaung Monastery**: a reader sent "a giant Banyan ficus" inside Min Kyaung monastery, "one of the biggest I saw in Southern Shan State". The photograph shows a huge fig of many fused pale stems behind the monastery's low wall, seen from the street; their second photo is the gate, lettered "တောင်ကြီးမြို့ မင်းကျောင်းတိုက်" (Taunggyi Min Kyaung monastery), which names the site and is the cited source. No hanging roots and long-tipped leaves, so it is published as Fig (Ficus sp.), with their "banyan" named in the story. Their 400 years is on the page as a reader's estimate, and their 25 m girth is in the story only. The pin was placed by hand, so it is approximate. The gate photo stays off the gallery (`no_tree`). This is a new one-tree place with an intro, question texts and three FAQ, and Myanmar is a new country (its names in other languages were added by country_names.py). The congratulation mail waits for the deploy.
- Nothing else waited: no copyright notices, reports, note checks, readers' edits, feedback or unquoted words.

## 2026-12-10 reader judge: a baobab in Orchha, and a plaque gives the Alexandria sweet gum its age

- **New tree, Orchha (India), orchha/orc_001**: a reader sent an "Indian Banyan" in a field; the photograph shows a huge lone baobab (bottle trunk, no prop roots), so it is live as Baobab (Adansonia digitata) with their note quoted and their "banyan" named in the story. Hand-placed pin, approximate; seen from beyond a wire fence, so the access line says only that. A Tripoto travel account of a lone baobab in Orchha is the cited source; its "brought by the Mughals 500 years ago" is stated as local belief. New one-tree place with intro, question texts and three FAQ. Congratulation mail waits for the deploy (tree_approved.py on the next knock).
- **Washington DC, wdc_040 Alexandria Bicentennial Sweet Gum**: a reader's photograph of its plaque ("Estimated age 200 years, December 1976") is in the gallery behind their whole-tree lead. Its age is on the page now, about 250 years by the plaque (age_basis source), the story's "the paperwork gives no number" paragraph is rewritten from it, plaque text in verify_notes and the plaque in verified_sources; recognition line names the plaque.
- Nothing else waited: no copyright notices, reports, note checks, readers' edits, feedback or unquoted words. The 33 other waiting leads are our own photos (`mine`), not readers'.

## 2026-12-10 fourth attempt: shelf unchanged, nothing shipped

- Pulled, no claims, 0 READY, pending list is only stale or id-clashing research files (no clean write batch), reader_words 0, own research paused. Shipped 0 trees; left the clashing files untouched since merging them would overwrite live trees.

## 2026-12-10 third attempt: same shelf, still nothing to write

- Re-checked: no claims, 0 READY, `passcheck.py --pending` holds only stale or id-clashing files (bristol bri_013/bri_017, cardiff car_001 clash with live trees; alpujarras, cardiff, coimbra entries duplicate live ones), enrich and recognise empty, reader_words 0. Own research stays paused. Smoke still red from run 48376413173 (signed-in only, looks like a flake; live signed-in walk green); dispatch is 403 for this token. Shipped 0 trees.

## 2026-12-10 later attempt: red lights read, nothing shipped

- **Shelf**: no claims standing, 0 READY leads, enrich says nothing to do, own research paused. Nothing to write or dispatch.
- **Smoke (run 48376413173)**: one failure, signed-in checks only, on the "search opens at once" commit. Runs before it were green, the live signed-in walk (19:07) is green, and the deploy since succeeded, so it reads as a flake of the test session, not the page. I could not re-dispatch it (403 from this run's token); the next push that touches the site reruns it.
- **iOS scheduled run (48377612735)**: failed because GitHub never got a macOS runner ("job was not acquired", capacity), not a code fault. The push run 48375806033 (1h19m) was not read.
- Reader words: 0 waiting, 3 mail sentences wait for the sender's yes.

## 2026-12-10 night run: build 50 crashes answered, one enrichment pass that closed nothing

- **Rung 2, app crashes**: nine unanswered reports from one phone (30C4EDEF, build 50, 2026-12-09 17:56 to 18:02, French then Japanese, tab switches into the Feed). Read together with Hidde's fix on main, fca28c121 (the ja "Photographed %lld trees in %@" placeholder order, now guarded by a qa check). Recorded in data/crash-fixes.json against build 51; the SIGSEGV trace was not symbolicated here (no Mac), so a repeat on build 51 rings again. For Hidde: next build carries the fix for "exit on screen after tab" and "SIGSEGV @ AncientTrees+0x4a0d4".
- **Rung 2, still red, not touched**: smoke test (signed-in check on /aarhus/black-locust-on-moesgards-mound.html, run 48376413173, 2026-12-09 18:46) and the scheduled iOS app run. No site change sits between the green 18:16 smoke run and the red one (only vendored photos and iPhone/Android code), and the daily signed-in walk was green 6 hours ago, so the smoke failure looks like a flaky test session. Every later push run was skipped (LOG-only commits), so nothing has re-tested it. `gh workflow run smoke.yml` is refused here (HTTP 403), so I could not re-run it. The next scheduled smoke run decides; if it is red again it is the page's fault until proven otherwise.
- **Enrichment**: rome+london+dresden (3 trees, 6 gaps) through one verify agent, about 72k tokens. Nothing closed: no register record or measurement found for the Piazza Vittorio and Hadley Common cedars, and the Dresden beech's Wikidata pin equals ours, so it is no independent evidence. All dead-ended for 90 days. `enrich.py --next` says nothing to do anywhere.
- Other lanes empty: reader_words 0 notes, recognise --stuck 0, no open rows in data/code-audit.json, pagegaps left only species and parks under the strict cut (Arnold Arboretum, Royal Botanic Gardens Victoria, Jephson Gardens, plus unknown-species rows), own research paused, mail batches still open so no sourcing.

## 2026-12-09 reader judge: Genoa's bunya pine gets its first photograph, two more of the Donnafugata figs

- **Genoa, The Bunya Pine of Villa Groppallo (gnv_011)**: a reader's view straight up its ring-banded trunk into the crown, taken at our pin. The tree had no photograph; this one now leads until a fuller one comes. The reader is mailed.
- **Ragusa, Moreton Bay Figs of Donnafugata Castle Park (rgs_001)**: one reader sent two May photographs, one of each fig (one 3 m from our pin, the other 44 m off by the castle stair). Both are in the gallery. The other reader's whole-tree photograph stays the lead.
- Nothing else was waiting: no copyright notices, reports, note checks, edits, tips or feedback. The 33 `lead` rows in _sightings.json are all our own account's. The pin catch-up in sightings_publish could not read coordinates (HTTPError). It touches no pin here: gnv_011 was photographed at its pin and rgs_001's pin is already confirmed.
- No season_seen recorded: both species are evergreen. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-09 reader judge: one mail reply, nothing else waiting

- No copyright notices, no photographs in the queue, no open reports, no note checks, no edits by readers, no unjudged tips. The 33 leads in _sightings.json still at `lead` are all our own account's (`mine`), not readers' work.
- Feedback 2347 (mail reply from the New Orleans ambassador: he has moved to New Mexico and points to his oak blog) closed `needs_hidde`. For Hidde: whether he keeps the New Orleans badge and whether to ask about his oak photographs; two earlier replies to him are still unsent in drafts/ (reply-bill-guion-new-orleans-2026-11-28, reply-bill-guion-dreyfous-2026-12-01), so this fits in those rather than a third draft.
- data/judgements.json: one verdict reordered by an earlier scan, committed as is.

## 2026-12-09 session: iPhone, Japanese Feed crash fixed, no grey photos on a tab switch, a smoother close

- **Crash**: the Feed crashed on opening in Japanese (two reports on Hidde's phone, 19:00). The Japanese "Photographed %lld trees in %@" put the place first without position numbers; the Feed's suggested-people row always measures a sample card with that sentence, so every Japanese phone crashed there. Fixed (%2$@ / %1$lld); qa's new `check_app_translations_keep_their_placeholders` refuses the next one, every language scanned, no other case. For Hidde: next build carries fix for the FeedPeopleRow `suggestions` crash in Japanese.
- Feed and Discover photos no longer flash grey on every tab switch: a photo already in memory is drawn in the first frame, and the avatars no longer use AsyncImage.
- Closing a tree page on the map eases out and stops, with no slow creep at the end, and the tab bar comes back as the page starts down.
- A tree you added rises out of its card too, with back and Edit tree in its top row.
- fca28c121, c3c02df96; installed on Hidde's phone (1.0.7 build 50). Three escaped bugs recorded and closed.
- Later the same evening: signing in by email now shows email alone with a back arrow, AllTrails' way, iPhone and Android (Apple had stopped answering once the email field was open; not reproduced on the simulator, so Apple also waits for the keyboard and logs `signin_apple_error`). Discover's search opens faster (one shared index, built ahead). A far searched city is flown to instead of slid to, and the list holds the place during the flight. 58653f35b; map parity row open for web and Android.
- 2026-12-10: the sign-in wall's email step has its back top left of the screen (iOS chevron, Android arrow), and no "You are signed in" after the wall (the wall going away says it). 45fb625bf, installed on Hidde's phone; Android compiled, not walked on a device.
- 2026-12-10, evening: the iOS release check (releasekeuring) walks the app in every language. Hidde: "Zetten we hem dan ook gelijk in alle talen? Want daar zaten de meeste crashes". Seven new stages, ios-lang-nl to ios-lang-ja: the random walk (StressWalk) and every flow (FlowWalk) with the app started in that language (WalkLanguage.swift, TEST_RUNNER_AT_LANG). Japanese tried here: passed in 2 minutes, app seen in Japanese. The release check for iOS runs tonight from 22:00 (scheduled task releasekeuring-ios); the 03:00 night QA was told to leave the simulator alone while it runs. Its yes or no decides whether build 51 (1.0.7) is made tomorrow.
- 2026-12-10, evening: the website now flies to a far searched city the way the phones do: a city next door slides there in half a second, a far one flies in 1.1 to 2 seconds by distance (it was always 1.4 s, so a hop next door zoomed out and in). Checked on the live page against the site's own MapLibre 4.7.1 (Haarlem and Utrecht eased, Rome landed at 2.0 s); live with the next deploy. The map has nothing owed between web, iPhone and Android from the 12-09 round.
- 2026-12-10, later: everything owed to Android from the iPhone's map is built. A pin's card grows into its tree page and back (one sheet; back, pull down, its arrow); the search opens on the tapped bar with white behind it, one bar for Map and Discover; a far searched city is flown to, a near one eased; with a filter on and nothing in view, the header alone. The iPhone's own-tree pin move was already built (Edit tree); its row closed. Measured on Android: no grey photos or Trending reload on a tab switch, search opens at once. All walked on the emulator; Android only reaches people with the next Android build. Still open: the website's fly to far places.

## 2026-12-09 session: AI search welcome, AI training refused

- **Product**: robots.txt now refuses the AI training crawlers (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, Meta, Bytespider, Cohere, the IETF training token) and keeps Google, Bing and AI search (ChatGPT search, Claude, Perplexity) open; Google Search and AI Overviews are untouched. Also our EU text and data mining reservation. DECISIONS.md and CONVENTIONS.md 2026-12-09.
- **Not scraped**: GA shows no spike (down since the Guardian week); ~1,400 repository clones a day are our own 736 workflow runs.
- **For Hidde**: paste supabase/ambassadors-anon-public-only.sql (strangers saw the account id and place of "not public" ambassadors; signed-in readers keep every row).
- **Not done**: Cloudflare in front, only once a real scraper shows (reverses his 10-19 call, moves DNS and mail records).

## 2026-12-09 session: on the iPhone map a pin's card and its tree page are one sheet

- **Product**: swiping a pin's card up now pulls the tree page out of the card over the live map (Google Maps' way); its own back arrow, or a pull from its top, takes it back down into the card. No pushed page from the map tab; lists, Discover, links and My trees still push. On Hidde's phone (Release build). Android owes it (data/map-parity.json); CONVENTIONS.md "Swiping a tapped pin's card up".
- **Walks**: WayBackLook (arrow and pull), CardSwipeUpWalk, RapidTreeOpensWalk, TreeCardDragWalk, BackKeepsPlaceWalk and all unit tests green on the SE simulator.
- **Breakage, older than this change**: ScreenDepthTests crashes on TreeDetail on this simulator, origin/main included (checked on a clean main build). ButtonWalk signed in: map-recentre does nothing once location is off (map with a pin, and the city map); sheet-page-close in My trees was tapped while not on screen. The signed-out half did not launch (simulator timeout).

## 2026-12-09 reader judge: a reader's cedar over the planes of Piazza Vittorio, Rome, is live (rom_033)

- One reader's tree waited (app, GPS fix from the phone): a cedar standing flat and dark above the yellowing planes of the Giardino Nicola Calipari in Piazza Vittorio. It is not our register podocarp (rom_019) 70 m away. Live as rome/rom_033 with their photograph leading, species at genus (Cedar, Cedrus sp.; perhaps a deodar), and a story in English and Italian that asks readers for its girth and species. The Italian overlay's counts went up by one (32 trees).
- Nothing else waited: no copyright notices, no reports, no note checks, no edits by readers, no feedback without a verdict, no further photographs.

## 2026-12-09 session: Rob McBride is ambassador for Wales; the Brimmon Oak page carries his facts

- Rob McBride (tree hunter, who named the Chirk oak) wrote to Hidde on LinkedIn; Hidde told him he would be ambassador. Granted by name for Newtown, Chirk, Wrexham and Llangernyw (`--grant-named`, both his addresses linked as hashes so the badge finds his account the day he signs in). Shropshire not granted: our only Shropshire place, Stanton upon Hine Heath, has a reader invited.
- The Brimmon Oak (newtown/brm_001): the petition and Facebook group started by the farming family with Rob's help, a pull-in on the Sarn road about 100 m from the tree (the story had said nowhere to pull in), and visits to the trunk by arrangement with the owner or through Rob. His address stays off the page: qa refuses a personal mail address in the public repo, so the page names him and his address is not shown. Intro, context and FAQ follow.
- For Hidde: the call with Rob is 29 December 10:30; his questions were about importing data (CSV, Excel, databases) and whether the app stays free.

## 2026-12-09 session: iOS CI red was the layout check, not the app

- **Breakage:** ios.yml failed on the map's pin card (both phones): DRIFT and TRAIL on an Image at 9.5 against the page's 16. Cause: the card's photo turned 3:2 today (12b41ac9c), so a wide photograph is now cropped at its sides, and XCUITest reports the picture's uncropped width. The screenshot (appsweep artifact) shows it sitting exactly in the card. appfit already excused such a crop from CLIPPED since 2026-10-10; DRIFT and TRAIL now use the same `cropped_by_its_card()`. Test: scripts/test_appfit_cropped.py, which reproduces CI's finding on the old check. No app change.

## 2026-12-09 session: a wide photo inside a tall hero frame loads sharp; Peter in Trate answered

- **Product:** a photo swiped inside the tree page's hero whose shape is wider than the frame (the Cmurek linden's 16:9 summer photo in the 4:5 frame of its portrait lead) was loaded at screen width and stretched over twice its pixels. Hidde saw both options in a mock (drafts/design-2026-12-09-photo-ratio/) and picked option 2: keep the crop, load the size it needs. Web: `coverSizes()` in images.ts widens the phone `sizes` by the photo's shape over the frame's. Phones: the feed's `hero` asks for 1920 for such a photo (`WIDER_THAN_FRAME` in app-feed.ts), which for our own photographs is the 1600 original; qa's original-in-the-app check lets that through. Ruling in CONVENTIONS.md under "A portrait photograph as the lead on a phone".
- **Mail:** Peter (Trate ambassador, acting for a friend who keeps the castle) got a reply on Hidde's "stuur mail": yes to acting ambassador, more photos in the app welcome, and what the board beside the linden says.
- Not checked: no local build; CI builds it. photocheck.py does not look at swiped slides, which is why it never flagged this.

## 2026-12-09 reader judge: the propped cedar of Hadley Common is live

- **What changed in the product:** london/lon_058, "The Propped Cedar of Hadley Common", is live (app sighting f5ad3167). It is a huge cedar in High Barnet with long low limbs resting on timber props, one mossy limb looping down to the hedge. It stands in private grounds behind a hedge but is plainly seen from the road, so the pin is the photo's GPS fix on the road. The reader called it a pine, but the photographs show a cedar, so it is published as Cedar (Cedrus sp.) and the page asks readers whether it is a Lebanon or Atlas cedar. The reader's figures (250 years, 450 cm) are stated as theirs, and their note is quoted. This is the same reader who sent the Summerhouse Lake yews (lon_057).
- Photos: the reader's photo leads. One further photo is in the gallery; the other two were near-copies (one matched the lead, one left out as a duplicate). The photo is filed under December: the trees beside the cedar are bare, which fits the day it was sent.
- Nothing else waited: no copyright notices, queue photos, reports, note checks, readers' edits, feedback, tips or unquoted reader words.

## 2026-12-09 reader judge: the Bardolino magnolia is live

- **What changed in the product:** bardolino/bdl_001, "The Magnolia of Bardolino's Lakeside Park", a giant three-stemmed southern magnolia on Lake Garda's eastern shore, hung with globes of light over the Christmas market (app sighting e59f648f). The reader's photo leads, and its GPS gives a confirmed pin. The reader's age (about 150 years) is stated as theirs. Their 14 m girth is kept only in verify_notes: it was probably taken round the whole flared base. Bardolino is a new one-tree place, so it has no place page (PLACE_PAGE_MIN_TREES); its intro, question fields and three FAQ are written for when it grows. City names were resolved with city_names.py.
- The villa behind it looks like Villa Carrara Bottagisio, whose park is the town's public park, but no source names the magnolia, so the page names no villa.
- Nothing else waited: no copyright notices, queue photos, reports, note checks, readers' edits, feedback or tips. There were no further photos and no season conflicts.

## 2026-12-09 session: the Wellingtonia of Wellington, Somerset, is live; Flip answered

- **What changed in the product:** wellington-somerset/wsm_001, the giant redwood beside its oak in the field between Foxdown Hill and Rockwell Green (tip-2312). Its reader took the four photographs (feedback 2335), and the pin is the what3words square from Transition Town Wellington's Tree Tales (confirmed, `pin_source` published coordinate). The whole-tree frame leads, and the wider view with the oak and the town plus two trunk views are in the gallery. Access says honestly that no public footpath is confirmed. It is a one-tree place, so it has no place page.
- **Mail:** on Hidde's yes ("yes send the reply", "Yes, do both"), the reply in drafts/reply-reader-2335-2026-12-09.md went to the group through contributor_reply (row 2335 only). It thanks them and asks whether the group's permission covers the other four (copper beech, Simon's oak, Addy's Lucombe oak, Fiona's oak) with each photographer's name. Row 2320's older "did you take it?" mail for Fiona's oak never went out, and its reply_text is cleared because this mail asks the same.
- The four stay `doubt_photo` until they answer. Their spots are already on the leads.

## 2026-12-09 session: the photographs moved to Supabase; the deploy is 0.85 GB, was 3.2 GB

**What changed in the product:** every photograph on the website and in the app feed now loads from our Supabase storage (the public bucket `photos`, EU), no longer from ancienttrees.app/photos (Hidde, 2026-12-09: "Ja, verhuis ze"). Visitors see the same pictures; nothing else changed for them.

- Before: the GitHub Pages upload was 3.2 GB (5,265 MB on disk, 2,358 MB of it photographs) against GitHub's 1 GB limit, and four of nine deploys on 12-08 stalled. After: 848 MB, deployed in 73 seconds (run 48291212314).
- How: `scripts/photo_bucket.py --sync` fills the bucket at the start of every deploy (only main deletes what left the folder, at most 10% a run); `hosted()` in site/src/lib/images.ts turns our addresses into the bucket's (switch `PHOTOS_FROM_BUCKET`; false ships the folder again); the deploy leaves site/dist/photos out of the upload; `scripts/dist_size.py` measures the packed size and stops a deploy over 1,000 MB (warning from 800). The data still names photos as ancienttrees.app/photos/..., so no script changed.
- Guards: qa `check_photos_load_from_the_bucket()` refuses a built page that still names /photos/; photocheck weighs the bucket's files too. Privacy page names Supabase for the photographs (date moved to 9 December).
- Walked: a branch build (qa, Chrome pagecheck), then live: `photocheck.py --live` loads every photo from the bucket, map pin card included.
- Costs: Supabase Pro includes 100 GB storage and 250 GB traffic a month; we use 2.4 GB of storage.

**Not done / open:**
- Old outside links to ancienttrees.app/photos/<file> now 404. Pages and the feed never use them; an old app build might show a missing picture for a tree whose feed it cached.
- Supabase sends `X-Robots-Tag: none` with every photo, which keeps them out of Google Images (pages themselves are unaffected). Sending "all" at upload worked once on a brand-new test file but not on our photos, even deleted and created again; left as is. A custom domain on Supabase ($10 a month, his call) might be the fix; unverified.
- Pre-existing, seen 12-08 before this change: photocheck flags 8 homepage tiles on a phone as 1200-wide files in a 180 pt tile (2.2x the pixels).
- The pages themselves are 2.9 GB on disk (~300 KB of the same inline script on every tree page); moving that script into one shared file is the next saving, at 854 MB packed now.

## 2026-12-09 session: the Android sign-in wall checked end to end

- **Not broken**: on a clean install of main (the same code as build 12), a real Supabase sign-in link for the test account, opened in the emulator's browser, came back into the app. It showed "You are signed in" and the wall lifted. Google's step shows a normal "Sign in with Google" page for our client, then returns on the same route.
- **Found**: a phone that still has the old app (`app.ancienttrees.android`) gets Android's "Open with" chooser for the sign-in link, with two identical "Ancient Trees" entries, because both apps claim `ancienttrees://auth-callback`. Picking the old one signs in the old app, and the new one stays behind its wall. The fix for build 13 is a callback only the new app claims (`app.ancienttrees.map://auth-callback`), but Supabase's redirect allow-list does not have it yet: a probe fell back to https://ancienttrees.app. **For Hidde**: add it to the allow-list in the Supabase dashboard.
- Also seen: the loading screen's tree and spinner show faintly through the wall for a moment. The first three Play phones on build 12 never reached Supabase at all (no link asked, no Google sign-in completed), so they did not get stuck on our side.

## 2026-12-09 reader judge: the Cloisters fig in Perth gets its first photographs

- **What changed in the product:** per_003, the Port Jackson fig at The Cloisters in Perth, had no photograph. Now it has a reader's three, all from today. The lead is the whole tree with the CLOISTERS sign and the brick arches behind it, and the two views up the trunk are in its gallery. It stood 13 m from our confirmed pin, so the pin stays. The reader got the "on the page" mail through sightings_publish --send.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips or feedback. The 33 leads with `status: lead` in _sightings.json are on our own account (`mine`, or the Nara rows retired 2026-09-08), and the inbox doesn't count them as reader work.
- The pin step in sightings_publish printed "could not read coordinates (HTTPError)". That did no harm here because the pin is confirmed, but if it keeps happening, photos on approximate pins won't move them.

## 2026-12-09 session: the release check walks the sign-in wall, and screen readers meet only the wall

- **What changed in the product:** with the wall up, TalkBack (Android) and VoiceOver (iPhone) no longer reach the tabs and map behind it. Nothing visible changes. Found by the new walk: every walk until now launched with -no-wall, so nothing walked the first screen every new person meets.
- **Release check:** new stages ios-wall and android-wall (wall shows, nothing behind it, email through to check-your-email with the send stubbed, never shown signed in). ios-fit-small is now required, because CI's look and floor fail on the same findings and release.py refuses a build while CI is red.
- Verified locally: ios-build, ios-depth, ios-wall, ios-signed-out; android-unit, android-wall, android-rapid, android-cold-start, android-feed-tiles, android-card-swipe.
- **Still open, his word:** "Collected" in ButtonWalk's quiet list, and the iOS button walk's 40-minute limit (Android has 180). Until then the iOS verdict stays "nee". Also open: "Back to the map" on My trees still reaches VoiceOver at half height (night of 12-08 notes).
- iOS CI's red on Explore: the discover-shelf fix (b96c20e95) is running in CI; judge by that run.

## 2026-12-09 session: build 50's contents, the pin card grows into the page, the tab is Profile

- **iPhone, live on main for build 50**: a tapped pin's card follows the finger up and the tree page grows out of it (iOS's zoom transition); a pull down on the page (below the photo, whose carousel keeps the drag) returns it into the card. Hidde: "De overgang als je de pin omhoog swiped is vreselijk". CardSwipeUpWalk checks both ways. Android owes it (map-parity row).
- **Both phones**: the My trees tab is now Profile in all eight languages (Profiel, Profil, Perfil, Profilo, プロフィール). Meine Bäume and Minhas árvores did not fit the iPhone SE; Polarsteps' Ik, komoot's Profil, Strava and Google Maps' You (CONVENTIONS.md, "What the tab with your own things is called"). A Language row under Preferences opens the system's per-app language page on both phones. Android already declared its languages (generateLocaleConfig since 12-04).
- **Android map search** is quick while typing again (Hidde's report from his Samsung): fixed in c7f527b89, escaped bug closed with its test.
- **iOS CI red since 12-08** was appfit reading Discover's At their best row (three tiles, the third peeking in on purpose) as clipped; the shelf now declares itself (`discover-shelf`).
- **Release check, night of 8 to 9 December**: Android ready; iOS 15 of 16, the button walk cannot finish in its 40 minutes (Hidde's call to raise it). One real VoiceOver fault found and not yet fixed: an invisible "Back to the map" button on My trees.
- For Hidde: build 50 is made once iOS CI is green on main.

## 2026-12-09 session: Android build 12 sent to Play's closed test

- **What changed**: build 12 (the sign-in wall, hearts and our answers on notes, the sign-in link fix) is uploaded to the closed test (Alpha) and sent to Google for review as a full rollout. The session did it at Hidde's word ("doe jij het"). He dropped in the 60 MB bundle himself, because the browser upload takes 10 MB at most. Play's only warning is the missing debug symbols for native code, and no device drops out. The release notes are in en-GB. Once Play shows it to testers, 12 goes into data/android-releases.json so the "fixed" mails go out.

## 2026-12-09 session: the swipe up on a pin's card is now tested on Android

- Hidde asked whether the swipe up on a tapped pin's card was tested. On Android it was not: only its thresholds were (CardSwipeTest). `CardSwipeWalk` now opens the map with one tree's card, swipes it up and checks the tree page is on screen. It passed on the emulator, and the frames show the card before and the page after. It is a stage of the release check (`android-card-swipe`). The iPhone already had CardSwipeUpWalk. The first version passed falsely: it swiped the loading screen and counted a tree page that was not on screen. It now waits for the card by its tree's name and checks that the page is really on screen.

## 2026-12-09 session: the database backup, two bugs fixed

- **Found**: there is a fresh backup (`ancienttrees-backup-2026-12-07`, 30 MB database, 62 tables, every photo, 1.9 GB, kept to 2027-03-07). But db-backup.yml read only the newest 100 of the repository's 459 artifacts, never found an earlier backup, and made a full one almost every day (seven between 11-24 and 12-07). Each is 1.9 GB of Supabase egress, which matters for the mid-December Pro call.
- **Fixed**: both lookups in db-backup.yml now read every page, so a full backup comes once in 28 days again, a changed-files one weekly between. Checked against the live repository: it now finds the 12-07 backup.
- **Fixed**: the digest's Backup light said "Hidde's one-time setup" for any failure, because every failed log prints the workflow's script, which holds those words. It now names the setup only when the run raised that error (`backup_secrets_missing()` in quality.py, scripts/test_backup_cell.py), and otherwise says the run failed and how old the newest backup is. Yesterday's failure was a Supabase pooler timeout (`auth_query secret check timed out`); the secrets are set.
- **Not in Drive**: the database backup lives as a GitHub artifact only; the nightly Drive archive (laptop_backup.py) holds keys, private files and memory, not the database.

## 2026-12-09 reader judge: the Wellington Wellingtonia's photographs are cleared, but it still has no spot

- **What changed**: the Wellington tree group's lead replied (feedback 2335). They took the photographs of the Wellingtonia (tip 2312) themselves, so the photo doubt is settled and recorded on the lead as `photo_permission`. It still cannot go live. Its only exact spot is a what3words link, and what3words refuses this machine (403; Overpass has banned the runner too). "The field between Foxdown Hill and Rockwell Green" covers about a kilometre of farmland, too wide for an honest pin. The hold is now `no_location`.
- **The other four Wellington tips** (2316, 2317, 2319, 2320) stay `doubt_photo`. The reply says "many" of the group's photos are theirs and that the website's photos were sent with their owners' permission. That is permission for the group's site, not ours, and it does not say whose these four are.
- **For Hidde**: a reply that asks for the Wellingtonia's spot and for whose the other four photos are, in drafts/reply-reader-2335-2026-12-09.md (needs_hidde). If you count the group's permission as enough for us, say so, and the four can go live once we have their spots. Rows 2336 to 2338 were "See previous email", closed `handled`.
- A new note on the Oak at the Gate of the Dead (chr_001, Chirk) comes from the person who named it. It recalls the naming and the tree's 2014 European Tree of the Year entry, both already on the page. Marked read, nothing to hide.
- Nothing else waited: no copyright notices, queued photographs, reports, note checks or reader edits, and nothing is late. qa --source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-09 reader judge: a Play beta review filed, nothing else waiting

An Android beta tester left a review in Play (feedback 2334). It praises the app and the map, notes that more trees are needed, and asks for a "tree trail" view that shows one group or trail of trees on its own. The wish is filed under "Ideas from readers" in PRODUCT_TODO.md, and the row is closed `handled`. Replies in Play are typed by Hidde, so the run sent nothing.

Nothing else was waiting. There were no copyright notices, queued photographs, reports, note checks, reader edits, tips or readers' words. The 33 open `lead` rows are still our own account's. qa source, preflight and i18ncheck are clean.

## 2026-12-09 reader judge: the Eyüp plane stays held, as its reader confirmed

A reader replied by mail (feedback 2332) to our `not_public` hold on the Oriental plane in Eyüp, Istanbul (sighting 147f202a). They say it cannot be seen without crossing a fence. The hold stands. Their answer is noted in the lead's `why` and `not_public_evidence`, and the row is closed `handled`. No mail was sent and nothing on the site changed.

Nothing else was waiting. There were no copyright notices, queued photographs, reports, note checks, reader edits, tips or readers' words. The 33 open `lead` rows are still our own account's. qa source, preflight and i18ncheck are clean.

## 2026-12-09 release check, both (night of 8 to 9 December): Klaar om te releasen: nee

Report: out/release-check/2026-12-08-2133-both/report.html in the worktree .claude/worktrees/keuring-2026-12-08 (notes.md beside it).
- **Android: ready.** All 12 stages green after reruns. The button walk and feed-tiles failures were the emulator losing its network, not the app (no crash in any log).
- **iOS: 15 of 16 required stages green.** Left: ios-buttons, which TIMEOUTs at 40 minutes every time. The walk relaunches the app per button and takes over 2 hours (CI too), so it can never pass in this limit. Raising the limit or speeding the walk up is Hidde's call; nothing was changed. Walked in full outside the stage: every screen answers except two buttons on My trees. "Back to the map" is a real VoiceOver fault: an invisible button that does nothing at half height. Not fixed; the next step is in notes.md. "Collected" was tapped while already open, which is correct; it waits for his word to go on the walk's quiet list.
- **Fixed on main, nothing visible changed:** the iOS map no longer offers MapLibre's hidden "Compass" and "About this map" to VoiceOver (MapHiddenControlsTests). The release check no longer leaves a second emulator running after a failed boot (test_release_check_emulator.py). ButtonWalk no longer taps buttons hidden under the tab bar or the pinned search field, saves screenshots of a dead button, and can walk named screens only.
- Not required and not touched: ios-fit-small has 5 right-edge findings on Explore, probably a side-scrolling row the check doesn't recognise. Not proven.
- Nothing uploaded, archived or sent.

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

