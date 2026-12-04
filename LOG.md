# LOG

## 2026-12-04 night run: nothing to do on any rung, no change to the product

- Rung 1: no reader photographs, reports or notes waiting. 5 new tree notes read (Fortingall, New Orleans, Lesaka, Pamplona x2), none on the closed hide list, marked seen. Backlog over 24h: none.
- Rung 2: health.py exits 1 only because the Smoke test shows "skipped". The skipped run was a LOG-only push (cancelled or skipped by concurrency). Build and deploy are green, so this is not a broken site. Web errors: one orange type (`null has no property 'textContent'`, 1 page), under the red threshold. No open BUG rows in code-audit.json, crashes all answered.
- Rungs 5 to 9: own research is paused and 0 leads are ready to write. `enrich.py --next` says nothing to do, `recognise.py --stuck` is empty, `reader_words.py` has no note to quote (3 mail sentences wait for the sender's yes). The 382 trees "awaiting a writer" are held or stale shelf files that preflight refuses without a photo or pin.
- Nothing merged. Nothing refused in the shell.
- Second attempt, same window: no claims standing, `leads.py --ready` 0, `passcheck.py --pending` holds only stale files and id or 50 m collisions with live trees (none safe to write), smoke "skipped" confirmed as concurrency cancels (deploy green). Nothing shipped.
- Third attempt: same state again. No claims, 0 READY, no open code-audit rows, enrich/recognise/reader_words empty, web error still under threshold. Nothing to dispatch while own research is paused.
- Fourth attempt: re-checked claims (none), READY (0), pending files (stale or collisions), pagegaps (3 species and 3 park gaps, all behind the strict cut, no value), recognise empty, reader_words empty. Smoke "skipped" is the same concurrency skip. Nothing shipped.

## 2026-12-03 reader judge: one indoor photo held, nothing else waiting

- Held lead:106ca84b ("A tree in Baarn") as `wrong_subject`: the photo is a living room at night with no tree in it. It's the same account and the same spot as the indoor photo held on 11-30. No mail goes out for this reason. Nothing went live.
- Reports, note checks, reader edits, tips, feedback and reader words: none open.

## 2026-12-03 session: My trees offers both ways to add a tree, signed out too (iOS and Android)

- Hidde: "Moeten we niet gewoon überhaupt, als mensen niet ingelogd zijn, die knoppen neerzetten en niet een boom in de buurt?" Then "Ja, bouw het".
- Signed out, My trees' Collected lane now shows "You can add any tree you photograph, now or from your photos." with two buttons, Take a photograph and Choose from your photos. A tap opens the sign-in sheet "Sign in to add a tree", and the chosen picker opens after sign-in. Want to visit keeps its own Sign in button.
- Signed in with no trees: "No trees yet" with the same two buttons comes first. The nearest tree ("Your first tree is X away", "You can collect it by photographing it there.", the card and Show the way) moves below it, 28 apart.
- Android carries the same, its mission line in all seven languages. I looked at both on screen: the iPhone 17 simulator and the Android emulator, signed out, signed in, and the tap into sign-in.

## 2026-12-03 session: the Android empty-species line is readable again

- Fixed CA-2026-11-29-walk1-species-empty, the open app bug every night run since 11-29 left for an emulator. Seen on the emulator (Amsterdam, species filter Moreton Bay Fig, location off): "No tree of ours within fifty kilometres." sat half under the tab bar at peek. It now sits 8 dp below "No trees in view" instead of 30, fully above the bar (MapTab.kt). Reaches phones with the next Android build.
- Not done, and why: the iPhone, in the same state in the simulator, shows the header alone, without the line at all. Which is right is not settled, so the iOS code is untouched and data/map-parity.json has an open row for it.

## 2026-12-03 night run, fourth attempt: nothing shipped, same state

- Same findings as the third attempt: no claims, 0 READY leads, own research paused, 382 "awaiting a writer" files are stale. The only rung-2 item is still the Android layout bug CA-2026-11-29-walk1-species-empty (MapTab.kt:584), which needs an emulator walk to verify; left open. No trees added, no deploy.

## 2026-12-03 night run, third attempt: nothing shipped, state re-checked

- Pulled, no claims standing, 0 READY leads, `prepare.py --status` names only stale "awaiting a writer" files (see the entry below) and paused own research. health.py: one rung-2 item, the open Android bug CA-2026-11-29-walk1-species-empty (MapTab.kt:584, empty-state text under the tab bar at peek height). Not fixed: it is a visible layout change that needs an emulator to verify, and a blind edit is not allowed. Left open for a session with an Android emulator. Web errors orange: one `textContent` of null in an inline script, not yet on 3 pages. No trees added, no deploy.

## 2026-12-03 night run, second attempt: nothing to write

- Resolved a LOG.md rebase conflict (kept both entries). No claims standing, 0 READY leads. The 382 "awaiting a writer" trees in `prepare.py --status` are stale research files: entries already live under another id (same pin, 0 to 30 m) or ids that collide with live trees (bri_013, bri_017, car_001, cdl_003, lar_001, tro_001 to 003, dnv_001). Writing them would overwrite live trees, so none were touched. Own research stays paused. No trees added, no deploy.

## 2026-12-03 session: Google Play location declaration sent; the red iOS night test was the test's tap

- Google Play wants a declaration by 2027-01-27 for apps using ACCESS_FINE_LOCATION. Sent for review from the new developer account on Hidde's word: nearby search, user location tagging and navigation; why approximate location fails (collect within 30 m, distances in metres, a new tree's pin from GPS); foreground only; targets API 36, so the location button does not apply yet. Google answers within about 7 days.
- iOS night run (ios.yml floor, iPhone SE iOS 18) failed on `SignedOutWalk.testAmbassadorSeatAsks`. Not the app: in Cadiz the ambassador box sits under the Highlights shelf (since 2026-11-06), and with two-line card titles it fell behind the tab bar at the sheet's opening height; the walk's blind tap at its middle opened Feed. The walk now scrolls a drawn-but-unreachable control into reach before tapping, as a person would. Ran locally on the SE iOS 18.6: the two ambassador tests and the camera test pass.

## 2026-12-03 session: country and place intros no longer state how many trees we map

- Hidde asked whether the country, place and park pages were ever brought up to date. Mostly not: they were written in August and September and the counts in their intros had drifted, for example the United Kingdom said "Twenty-four places are mapped so far" while it has 152, and Cyprus said "these four trees" above 15. On his "Ja, haal ze weg" the counts came out of 23 country intros and 33 place intros, plus the Spanish Tenerife and French Venon overlays. Each sentence was rewritten to say what is there instead of how many. Facts about registers and parks ("Berlin protects around 600 trees") stay.
- New preflight FAIL `check_place_and_country_intros_state_no_count()`, the twin of the species rule: a count tied to "mapped", "so far", "on this page" or "we map" in a country or place intro. Preflight 0 problems.
- Not done, and why: the intros themselves stay as written. Country and park pages carry the googlebot noindex (STRICT_CUT), so rewriting them waits until Google lets places and countries back in. Three parks have earned a page and have none (Arnold Arboretum, Royal Botanic Gardens Victoria, Jephson Gardens; `pagegaps.py`).

## 2026-12-03 night run (window from 22:29 UTC): nothing to ship

- Rung 1: no reader backlog, and five new tree notes were read and marked seen (none on the closed list). Rung 2: health is red only on one open app BUG row, `CA-2026-11-29-walk1-species-empty` (Android MapTab.kt: the "No tree of ours within fifty kilometres." line sits under the tab bar at peek height). I left it open: it is a layout fix I cannot render or verify on this runner, so it needs a session with the emulator. The web error (`null has no property 'textContent'`, one type) is orange and stays a note.
- Own research is paused, 0 READY leads, enrich says nothing to do, `reader_words.py` and `recognise.py --stuck` list nothing. No trees added, no deploy dispatched.

## 2026-12-03 reader judge: a reader's photograph now leads the Tree of Life in New Orleans

- A reader sent a photograph through the app for The Tree of Life (new-orleans/nol_004). It shows the whole lower tree in daylight: the huge knobbed root flare, the furrowed trunk with a person standing at its foot for scale, and limbs hung with Spanish moss. The species and the description fit. It was applied as `add`, so the reader's photograph now leads and the earlier photograph moves into the gallery. A person posing beside the tree was not a reason to hold it: Hidde disagreed with the 2026-11-28 hold on the Tsagarada plane ("this one is very cool!"). The photo-live mail went through sightings_publish. Its pin catch-up could not read coordinates (HTTPError), but nol_004 already has its pin.
- Nothing else waited: no reports, note checks, reader edits, feedback, tips, further photographs or readers' words. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-03 reader judge: a pin moved on a reader's own held beech near Bergamo, hold stands

- Report 1000184 ("pin moved", 138 m) is not about a tree of ours. The same account moved the pin on its own tree "A tree near Bergamo" (lead 91240112), which was held `not_special` on 2026-11-28. I looked at the photograph again: a beech the size of its neighbours in a beech wood beside a forest track, so the hold stands. The reader's new spot is written into the lead's `why`, to be used if the tree reopens. The report is closed `holds` with no mail: a pin a reader moves on their own unpublished tree is not a report on one of ours.
- Nothing else waited: no queued photographs, waiting reader leads, note checks, reader edits or new submissions, and nothing is late in the reader backlog. The qa source checks and preflight (0 problems) are clean.

## 2026-12-03 reader judge: one thank-you from the Humboldt ambassador, nothing else waiting

- Mail reply 2064 is a thank-you from the reader who became ambassador of Humboldt Redwoods State Park earlier today, sent in reply to the "Looking after" mail. They already have the badge, so the row is closed as `handled` with nothing more to do.
- Nothing else waited: no queued photographs, reader leads, reports, note checks, reader edits, tips or readers' words. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-03 fourth attempt in the window: nothing shipped

- Re-checked: no claims, 0 READY leads, own research paused, 382 trees await a writer only in staged batches that are not verified-ready. Health unchanged (Android empty-state BUG row, orange web error). Nothing safe to do without an emulator.

## 2026-12-03 third attempt in the window: nothing shipped

- Same state as the second attempt: no claims, 0 READY leads, own research paused, reader backlog empty, health red only on the Android empty-state BUG row (needs an emulator look, MapTab.kt line 584) and an orange web error (`null has no property 'textContent'` in an inline script). Did not touch either blind.

## 2026-12-03 second attempt in the window: nothing shipped

- Rung 2: the one open APP BUG row (CA-2026-11-29-walk1-species-empty, Android MapTab.kt) needs an emulator look. I tried 8 dp of top padding instead of 30 on the text, but the pre-push map-parity hook refuses a phones-only map change without a data/map-parity.json row and I cannot view Android here, so I reverted it. The row stays open. Nothing else to do: no claims, 0 READY leads, own research paused, reader backlog empty.

## 2026-12-03 night run (window 20:10): nothing useful shipped

- Rung 1: reader backlog empty, the reader judge ran 0.1 h ago. Rung 2: health.py exits 1 on one open APP BUG row (CA-2026-11-29-walk1-species-empty, Android MapTab.kt:584, the "No tree of ours within fifty kilometres." text sits under the tab bar at peek height). It is a layout fix that needs an emulator look and I could not build or view Android here, so I left it open. Web errors: one new type, `null has no property 'textContent'`, on 1 page, below the 3-pages-or-5-reports bar, so a note only.
- Own research is paused and prepare.py shows 0 leads ready to write, so there was no write pass. No trees, photos or data changed.

## 2026-12-03 reader judge: the Zaandam wingnut's neighbourhood corrected

- **Fixed on the page**: the reader who tipped the Wingnut of the Talmaplein (Zaanstad, zaa_006) wrote back (feedback 2059): the square is in the Talmabuurt, part of the Prins Hendrikbuurt in Zaandam-Zuid. The Rosmolenbuurt is on the other side of the Peperstraat. The address, the neighbourhood field and the story's last paragraph now follow them, and verify_notes records it. No translation of the page exists. Closed as `handled`. They also wrote that they have no iPhone right now; no reply was drafted.
- Nothing else waited: no queued photographs, reader leads, reports, note checks, reader edits, tips, further photographs or readers' words. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-03 reader judge: the Domiko reservoir redwood near Lesaka is live

- **New tree: The Redwood of the Domiko Reservoir** (lesaka/les_001, Navarre, new one-tree place, so no place page). A reader sent it through the website (tip 2058) with "Highest tree in Navarra" and directions from Lesaka. Their typed coordinate is 11 m from Navarre's Natural Monument register entry "Sequoya del embalse de Domiko" (Sequoia sempervirens, declared 2009), so the tree went live on the register's point, `approximate`. Noticias de Navarra (2020-11-29) backs the claim in a narrower form: tallest of Navarre's declared Natural Monuments. No height or girth has been published, so none is given.
- **Their photograph is held** as `doubt_photo`. It fits the tree (a big red trunk at the waterside in autumn), but it has no camera data and is a small 724x1086 exported frame. The standard `doubt_photo_live` mail asking whether they took it goes out at the next knock; their yes puts it up.
- No reports, note checks, edits of readers' own trees, feedback or readers' words were waiting.

## 2026-12-03 reader judge: the Taconera giant sequoia has its first photograph

- **Live**: a reader's photo of the Giant Sequoia of the Taconera (Pamplona, pam_023) is now its lead photo. It was sent from the tree's page on the website, and until now the tree had no photo. It is a tall phone shot looking up the red trunk, with the garden pavilion and a bench in view. Unlike the two Palacio de Navarra frames held earlier today, the file carried its own date (August 2022) and is no screenshot, so it went up. Filed under August (`taken_month` 8). Ours is the only Taconera sequoia we map, and the photo was sent for it. The reader is mailed through sightings_publish `--send`.
- The pin did not move: the row's coordinate is our own pin, not a GPS fix.
- No reports, note checks, edits of readers' own trees, feedback, tips or readers' words were waiting.

## 2026-12-03 reader judge: two Pamplona sequoia photographs held for their maker's yes

- **Nothing went live.** A first-time reader sent two photographs from the page of the Sequoia of the Palacio de Navarra (Pamplona, pam_001, which has no photograph yet). Both plainly show this tree, but neither looks like a phone photo: a 1600×900 still that looks like it came from a broadcast (the nativity scene under the trunk) and a 992×558 news-style frame of a large fallen limb at its foot. Neither file carries camera data. Under the screenshot rule (2026-11-26) both are held as `doubt_photo`.
- **No mail went out**: they were sent through the website's Add a photo, so there is no submissions row, and `hold_reply.py` has no route. A session that wants their yes would have to mail the account address by hand.
- The fallen-limb frame suggests recent storm damage to the tree. The tree is still standing in it; nothing on the page changes without a source.
- No reports, note checks, edits of readers' own trees, feedback or readers' words were waiting. The 33 open leads in _sightings.json are all owner-account test photographs (`mine`).

## 2026-12-03 reader judge: the Denver Shakespeare Elm pin follows the ambassador

- **Shakespeare Elm (Denver, dnv_001) moved**: the Denver ambassador wrote in a mail reply (feedback 2057) that it stands closer to the corner of 17th Avenue and Colorado Boulevard, just south of the park's loop path. The pin went from 39.7475,-104.9407 to 39.7440,-104.9418, set by hand from their description and still `approximate`. The story's finding paragraph, the recognition line, the first FAQ answer and question_context now point there. There are no translations of Denver.
- **Two tips filed as Denver leads**: a bur oak in Civic Center Park ("the best tree in Denver", planted 1914 by their word), and big street cottonwoods and sycamores. They say they will post photos in the app.
- No photographs, reports, note checks or edits of their own trees were waiting. Mail-reply 2057 is closed `handled`.

## 2026-12-03 night window, third attempt

Shipped 0 trees. Same state as the second attempt: no claims, READY 0, own research paused, reader backlog empty. `preflight.py` at HEAD is clean (the `feedNav` line no longer fails); the deploy red in health.py is the older 18:03 run, and newer deploys were still building. Android CA-2026-11-29-walk1-species-empty stays open (needs a device).

## 2026-12-03 night window, second attempt

Shipped 0 trees. No claims standing, `leads.py --ready` is 0, and `passcheck.py --pending` shows only stale or id-colliding research files (nothing to write). Own research is paused. Reader backlog is empty and no reader words are waiting. Health: the deploy red is the old `feedNav` line, already fixed on main (`t.feed` exists in all eight languages) and a newer deploy was building. The one open app bug (Android species-filter empty text under the tab bar, CA-2026-11-29-walk1-species-empty) is a visible layout change that needs a device, so I left it open. The photos-live red could not be inspected here (no playwright); the next session with a browser should run `python3 scripts/photocheck.py --live`.

## 2026-12-03 night window (18:09 UTC), short run

Rung 1: no reader backlog; one tree note (Santa Barbara fig, harmless) read and marked seen. Rung 2: health.py showed a red deploy (Base.astro typed `{u.feedNav}`) and one open app bug, but a concurrent session had already fixed both on main (a04711ef5, and the iPhone photo-upload bug with its test); a new deploy was building when I checked. Own research is paused and no write pass is ready, so I changed no data this window.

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
## 2026-12-03 session: the Feed's People you may know looks like the app's, and its link says Find people

- What changed: on /feed the suggested people are no longer in a beige box with full-width green buttons. They are the app's cards (muted grey, no shadow, black Follow sized to its word), and the link beside the head reads "Find people" with a magnifier in all eight languages, where it said "See all" (Hidde: it opens a search). In the grid the row now leads the list, so no lone tile stands above it.
- Not checked signed in: rendered with sample people on the live page at 1280 and 375; the real row needs a signed-in account.

## 2026-12-03 session: iPhone shows each photo being sent; one tap saves one photo

- What changed (iOS, on main, next build): after Save, the sheet shows the photos you added, each marked with a spinner, a moss tick or a clock, above one line: "Sending…", "Sent" or "Waiting for a connection. We'll send them automatically." (Hidde's words on the mockup). With several photos the title reads "N photos added to …". Photos that have not gone yet are sent again by themselves when the connection comes back or the app reopens, so that line is true. The same photo of the same tree is now saved only once.
- Why: Dave in Scarborough tapped Save once and got two copies 0.12 s apart, then a third when he tried again. His second beech photo never left his phone. Bug ESC-2026-12-03 is fixed in e0234057f with OnePhotoOnceTests. He gets the "fixed, next update" mail by himself (bug_fixed_mail.py).
- Android is owed this before its next release (android-parity.json, collect-ticked and collect-send-waiting).
- Checked: new tests plus SyncOnlyChanged and MyTrees pass on the iPhone 17 Pro. All three states were screenshotted in dark mode, which caught a clock you could not see on its white disc (fixed). netcheck is clean.

## 2026-12-03 session: adding a tree names the camera and your photos, on iPhone and Android

On Hidde's yes ("Ja, bouw het"), after he asked whether competitors really use a tooltip (they do not: Google Maps, AllTrails, iNaturalist and komoot name both ways in, camera and the photos you already have; CONVENTIONS.md "Teaching a feature people miss").
- The sign-in sheet you meet from the add button now says "Sign in to add a tree" / "You can use your camera or your photos." (was "Keep your trees on every device"). iOS SignInReason.addTree, Android SignInReason.AddTree; events carry reason add_tree.
- My trees, signed out: "Sign in to add trees with your camera or from your photos." The duplicate line under "Your trees" is gone.
- My trees, first tree nearby: "You can collect it by photographing it there, or later from your photos."
- My trees, no tree near: Take a photograph / Choose from your photos, each opening its picker straight away.
- Android in all seven languages; the iPhone app is English only. Ships with the next builds of both. Effect readable from signin_shown/signin_done (from add_tree) and camera vs library on each added tree.
- Known gap, not new: Android's My trees always finds a "first tree" however far away (2,167 mi from the test spot), so its "No trees yet" state with the two buttons almost never shows; iOS shows it when nothing is near.
- Design page: drafts/design-2026-12-03-add-tree-hint/ (before/after screens, iPhone and Android).

## 2026-12-03 session: the Feed is on the website (/feed), and the header marks the page you are on

What changed in the product:
- **/feed** in all eight languages: the app's Feed on the web. Everyone / Following / Near you (100 km), the app's grid and one-by-one glyphs, First find with the gold seal, People you may know (signed in), the save and the photo heart. Hidde on the v2 mockup: "it looks great build it". Feed sits beside Map in the desktop header and under Map in the phone menu.
- **/visitors redirects to /feed** (and the seven language twins); the home row's See all opens /feed. /account#people opens Find people.
- **The header keeps the soft pill behind the page you are on** (Map on the map, Explore on the pages its menu opens, Feed on the Feed). Hidde: "i like the circle behind the menu item you are at".
- Signed out, Following opens the general sign-in sheet, as the app's chip does. The line "Sign in and Following shows the trees they put on the map." never shipped (Hidde: "this is weird text"; rule in PRODUCT_COPY.md).

Not done: the app does not open /feed links yet (excluded in the association file until WebLink knows the Feed). Noindexed while recovery mode holds. CONVENTIONS.md "The Feed on the website".

## 2026-12-03 reader judge: the Santa Barbara fig gets its plaque; a reader's screenshots wait for their yes

- Two app photographs of the Moreton Bay Fig of Santa Barbara (sbr_001), four pictures each, from one reader's 2018 visit. They show the fig itself, but as screenshots of the phone's Photos app (date header and controls in frame), so both are held `doubt_photo` until the photographer says yes.
- One picture shows the bronze plaque at the tree's foot: "The Children's Peace, Love and Understanding Tree", in English and Spanish, for John Lennon's birthday as an International Day of Peace. Its text is in verify_notes, the plaque is a source, and the story now names it (250 words; English only, no overlays).
- For a session: these were photos of a tree we map, so there is no submissions row and hold_reply.py could not queue the ask. The standard `doubt_photo` text, ready to send as a one-mail batch through Resend, is in drafts/ask-photo-yes-santa-barbara-fig-2026-12-03.md.
- No open reports, note checks, reader edits, feedback or tips. The 33 "waiting" leads in _sightings.json are the owner account's own test photographs and retired Nara rows, as before.

## 2026-12-03 reader judge: a sweet chestnut in autumn colour above Cortine, Nave (Brescia), goes live

Product: a new tree and a new one-tree place. **nave/nav_001, The Chestnut above Cortine** is live. A reader sent it through the app as "Sweet Chestnut near Gavardo", but that name was the app's guess. Their hand-placed pin is on a grassy slope above Via Ronchi Alti in Cortine, Nave, about 13 km west of Gavardo. The photograph shows the whole tree: a broad crown in copper autumn leaf, a furrowed trunk that splits low, other chestnuts and a bench around it. It counts as special under the 2026-11-24 rule ("a big tree blazing in autumn colour"). The pin is approximate (`reader's hand-placed pin`). There is no register entry within 100 m, and no girth or age, so the story asks readers for them.
- Public access is not confirmed. Overpass was down, and the photo shows open ground with a bench. The `access` line says we have not confirmed who owns the ground, as the Tilarán trees do.
- `city_names.py` matched "Nave" to the church-architecture article. I took out those aliases and set the title to "Nave, Lombardy".
- Nothing else was waiting: no reports, note checks, reader edits, feedback, further photographs or readers' words. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-03 reader judge: a second copy of the Ranelagh wingnut photo, turned down as a duplicate

Product: no change. The same reader sent the wingnut photograph again from the tree's web page (sighting 19b56826). It is the same frame as the lead that went up an hour earlier (b98afdc9), so it was rejected as a duplicate through `sightings_publish.py`. No mail went out, and the verdict is in judgements.json.
- Nothing else waited: no open reports, note checks, reader edits, feedback, tips, further photographs or readers' words, and nothing is over 24 hours. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-03 reader judge: the Ranelagh wingnut has its first photograph, and it still stands

Product: The Wingnut of the Ranelagh Garden (paris/par_071) now has a lead photograph. A reader sent it from the tree's page on the website, and it shows the whole wingnut on the lawn in December sun. Their second photograph is the Paris Nature plaque at the tree's foot, and it is in the gallery. Before this, the page's story said nobody had confirmed the tree was still standing and asked for a photograph. That paragraph is rewritten in English and French: a reader confirmed it in December 2026, and the story now quotes the plaque, "classé remarquable pour son ampleur et son empreinte dans le paysage". The plaque's text is copied into `verify_notes`, the plaque is listed in `verified_sources`, and the recognition line no longer says "if it stands". Both photos are filed under December (`taken_month_basis` is the photo's own date). The reader got the photo-live mail through `--send`.
- Report 1000183 is the same reader's pin moved by hand, 2 m, on an approximate pin. The pin moved to their spot and stays approximate, and the report was closed with the standard pin thank-you.
- Nothing else waited: no note checks, reader edits, feedback, tips, further photographs or readers' words. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-03 reader judge: Dave's photo upload filed as an app bug

- **Feedback 2047 (Dave, Scarborough, mail reply)**: he wrote that adding the full-size beech photos through the iPhone app "doesn't seem to work", and that he is sharing two beech photos by Dropbox instead. One did arrive (three identical copies at 13:30 UTC) and has led sca_001 since then. The second never came, and he could not tell the upload had worked. Filed as bug ESC-2026-12-03-adding-photos-to-a-tree-we-map-on-iphone (ios Kit/SightingSync.swift, with a reader line so he gets the fix mail). The feedback is closed `bug`.
- For Hidde: a suggested reply in drafts/reply-reader-2047-2026-12-03.md (mailcheck clean). His Dropbox invitation goes to your inbox. Accepting it and adding the second beech photo needs a session. His photos were sent in answer to our ask, so the permission is already there.
- Nothing else waited: no queued photographs, reader leads, reports, note checks, reader edits, tips or quotable notes. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-03 third retry: nothing to ship, checked again

Nothing changed for readers. No claims stood. `leads.py --ready` is 0. The 382 "awaiting a writer" trees in `prepare.py --status` are stale research files or duplicates of live trees under other ids (`passcheck.py --pending`), so they are not writable. `reader_words.py` has 0 notes (3 mail sentences wait for the sender's yes), `recognise.py --stuck` is empty, `enrich.py --next` has nothing, and `pagegaps.py` shows only 3 species and 3 park intros, which stay out of Google under the strict cut. Own research is paused, so no verify pass was dispatched.

## 2026-12-03 second retry: still nothing to ship

Re-checked after the earlier retry: no claims, 0 READY leads, the only unpublished verified tree (taiwan) sits within 50 m of a live one, reader_words has 0 notes (3 mail sentences wait for the sender's yes), recognise --stuck is empty, no reader backlog. Own research is paused, so no verify pass. The Android species-empty BUG row stays open (visible layout, needs an emulator). Nothing changed in the product.

## 2026-12-03 retry run: nothing shipped, and why

No claims standing, 0 READY leads, own research paused, no enrichment to do. health.py is red on the iPhone build 47 exit rate (app_crashes.py shows no crashes in 14 days, so nothing to dive into) and on one open APP BUG row (CA-2026-11-29-walk1-species-empty, Android MapTab.kt:584: the "No tree of ours within fifty kilometres." text sits under the tab bar at peek height). iOS has the same text and layout (MapTab.swift:1344). The fix is a visible layout change that cannot be checked on a render here, so the row stays open for a session with an emulator. No product change.

## 2026-12-03 reader judge: one question for Hidde, nothing else waiting

No reader's tree or photograph was waiting, and there were no open reports, note checks or edits. The 33 rows in _sightings.json still marked `lead` are all `mine` (our own account), so they are not reader work. One mail reply asked how the map differs from the Woodland Trust's Ancient Tree Inventory. It is general feedback, so it is closed `needs_hidde` with a suggested answer in drafts/reply-reader-2045-2026-12-03.md (mailcheck clean). The thread did not match any of our sends, so check which mail he answered before replying.

## 2026-12-03 night run: build 47 tree-page crash gets its test

Rung 2. Reader backlog empty, no unanswered crashes, nothing staged to write (own research paused, 0 ready leads). The open BUG row for the build 47 stack overflow in TreeDetail.body (fixed in build 48 by b52273926) had no test. Added scripts/test_treedetail_depth.py, which reads TreeDetail.swift and fails if any page section stands outside AnyView (green now, red with one wrapper removed, verified). Row set fixed with the test and a reader line, so the fix mail goes. For Hidde: nothing. Still red in health.py: "iPhone build 47 exit rate" and "build 48: 0 of 83" are the rolling window of the already-fixed crash. The other open BUG row is Android's species-filter message under the tab bar, which waits for an Android build.

## 2026-12-03 reader judge: Dave's beech at full size

- **Scarborough, The Raincliffe Woods Beech (sca_001)**: Dave sent his beech photo through the app as the 12-02 reply suggested, and it arrived full size. Same frame as the 240 x 320 copy his iPhone Mail had shrunk; it is now the lead at 1200 x 1600 (filed November, the frame's own date 11-15). The wider mailed shot stays in the gallery. The pin stays: the app sent our own pin, not a GPS fix. His photo-live mail went through `--send`.
- The app sent the same file three times (byte for byte): two copies rejected as duplicates. They are recorded as `hold` in judgements.json because the script only has publish, lead or hold, so they may show in his inspect list as duplicates.
- Nothing else was waiting: 0 reports, 0 note checks, 0 edits to readers' own trees, 0 feedback rows, 0 tips, 0 further photos on the sheet, 0 readers' words to quote. The 33 rows at `lead` in data/leads/_sightings.json are still Hidde's own photographs (`mine`).
- Breakage: `sightings_publish.py` pin catch-up got an HTTPError again (harmless, no pin to move).

## 2026-12-03 session: Android test wave 9 sent

- **Wave 9** (Hidde: "Yes, send all 27"): the 22 Gmail waitlist sign-ups of wave 9 plus 5 that came in since, all 27 on Play's Android testers list first (1,030 to 1,058, saved, his Chrome; 81 active testers), then wave 8's text through Resend only. 25 sent; the mail brake held 2 (blind without RESEND_READ_KEY, at most 25 first mails a run). The batch stays approved, so the next run sends those 2. Batch drafts/batches/android-test-invite-newapp-wave9-2026-12-02.json (private). 915 non-Gmail waitlist addresses still uninvited, his call.

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
## 2026-12-03 session: Bruce asked to try Edit tree; web My trees newest first

- **Product, web:** My trees on /account is now one newest-first timeline over what you collected (visited_at), added (the upload's created_at, no longer the photograph's taken_at) and sent through the form, as Collect.swift's timeline has done since 11-26 (Hidde: "die hadden we andersom chronologisch gezet op app en web"). Collected used to come first, then your own trees, then what you sent. The three lists are one grid already (display: contents), so each tile carries a grid `order` from its date (`atCollection.timeOrder`, `visitedWhen`) and the order holds whichever request lands first. Visual order only: a keyboard still tabs list by list.
- **Sent** on Hidde's "Verstuur": the second reply to Bruce (Melbourne), who asked how to get into his own tree posts: Edit tree on /account behind the three dots, Suggest an edit on our trees, and whether it was easy to find and what would make it better. His answer is product feedback for the edit form.

## 2026-12-03 session: inbox walked, the Ngargee Tree live, Bruce answered

- **Product:** melbourne/mel_026, the Ngargee Tree (Corroboree Tree) in Albert Park, live from a reader's mail tip (feedback 1991): National Trust register (about 300 years, 15 m, 2 m across in 1982) and the 2024 TWiSK report of the storm it survived; pin from the Trust's map marker, approximate.
- **Sent** on Hidde's "Ja, verstuur": the reply to Bruce (Android, Melbourne Botanic Gardens, mail of 12-01 found in Spam): the Android test if he has a Gmail account, otherwise the Play Store by the end of next week (his words). On the tester score as `asked`.
- **Backlog:** PRODUCT_TODO.md item 23, adding a tree on the website while standing at it (no "use my location" on the form), on Hidde's word.
- **Dave's beech photos failed a third time:** the 12-01 attachments are byte for byte the 240 x 320 files of 11-29; his iPhone Mail shrinks them. Draft points him to the app's Add a photo (drafts/reply-reader-1985-2026-12-02.md).
- **Sent later the same session, each on his yes:** Dave (1985: the contribute link, iPhone or Android, what a generated profile name is); Chris (1991: Bilbao badge taken off at his word, the Ngargee page link); the standard "Looking after <place>" mail to the Dresden and Tauranga ambassadors, who had said yes but never had it (Tauranga with all three points on his word, though it has one tree), now recorded as `requested` rows so the welcome step knows.
- **Breakage:** every site deploy since 10:35 was refused by preflight: the best-photo pass (87af42356) took three gallery photos out of the data (prf_002 x1, thl_001 x2 and x3) but left their files and manifest rows uncommitted. Removed in b347531ab. The iOS run of 09:40 failed because GitHub never found a Mac runner for its test job (no code fault; the 04:45 run was green); rerun.
- **Waiting for his word:** Pauline (read the page draft first), Menno (his own to write). Everyone else since 11-23 is answered or needs no reply.

## 2026-12-03 reader judge: a night photo of the Eagle Street figs

- **Brisbane, The Eagle Street Fig Trees (bne_006)**: a reader's app photograph of the three figs at night under the island's lamps (the banyan's curtain of aerial roots, a white fig's buttress, the CBD towers around) is on the page, in the gallery behind the lead: it is this tree, whole, but a night frame does not lead under the Cadiz standard. The lead stays the Commons picture for now; a daylight reader photo would replace it. Photo GPS 87 m from our confirmed pin, which stays.
- Nothing else waited: 0 reports, 0 note checks, 0 edits to readers' own trees, 0 tips, 0 feedback rows, no further photographs on the sheet. The 33 rows at `lead` in data/leads/_sightings.json are all Hidde's own photographs (`mine`), never a run's to publish.
- Breakage: Supabase timed out once on `reader_extras.py --sheet` (fine on the retry); `sightings_publish.py` could not read coordinates for its pin catch-up (HTTPError), harmless here since the pin is confirmed.

## 2026-12-03 session: measuring the sign-in wall and camera versus photos

Hidde asked about onboarding, adding trees and 10% of phones signed in ("Ja, doe beide": measure, then design). PostHog, 30 days: about 8,800 phones opened the app signed out, 1,615 of them tapped My trees, and nothing could say how many met the sign-in sheet or went through it. Both apps now send `signin_shown` and `signin_done` (reason, where it was asked from: the tab or `add_tree`, and on done Apple, Google or email) and `sighting_recorded` carries `photo` (camera, library, none). No name, tree or place. iOS and Android compiled; reaches people with the next build of each. A rough read from the 56 sightings with a real photo time: about half were sent hours or days after the photo was taken, so the camera roll matters. The design for the add-tree tip, the sign-in line and the empty My trees is in drafts/design-2026-12-03-add-tree-hint/ and waits for his look.

## 2026-12-03 session: CI lights back to green (deploy on its clock, iOS, web errors)

- **The scheduled deploy was never failing because of its clock.** Every red deploy of 12-02 and 12-03 (scheduled or by hand) stopped in preflight on a reader's input still waiting for the reader judge: the knock puts a reader's photo live first (rule of 2026-10-24) and files a new reader lead, and preflight called both a FAIL until the judge had written a verdict. The judge answered within hours, so the hand-started runs after it went green and the clock's runs, landing in the gap at night, stayed red. Now `check_every_submission_got_a_verdict()` and `check_a_reader_lead_names_a_closed_reason()` print a NOTE for input that arrived at most `READER_QUEUE_GRACE_DAYS` (2) ago and was never judged, and FAIL past it as before; a judged lead without a closed reason still fails at once, and reader_backlog.py still rings red after 24 hours. Test: `scripts/test_preflight_reader_queue.py`.
- **iOS on main was red from a GitHub queue, not our code**: the 12-02 14:18 scheduled run never got a macOS runner ("not acquired by Runner ... capacity constraints"). The next run (12-03 04:45) is green; nothing changed in the app.
- **Nine "new" web error types were one script that is not ours**: "self.<random name> is not a function", Chrome 156, line 1, 14 pages in 3 days, a fresh name every load; nothing in site/src names a property at random. Added to `FOREIGN` in web_errors.py beside the wallet and reader-mode scripts; the web errors light is green.
- Seen, left alone: photos-live.yml is red on **/visitors** (780 photographs on one phone page, 131 "did not load" in the check; fetched alone they load), the iPhone exit-rate light (build 47 at 18.7%), 2 open app BUG rows, 2 compliance rows.

## 2026-12-03 session: best-photo pass over every tree with more than one photograph

Hidde: "do the same check for all trees with multiple photos". All 416 live trees with a lead and a gallery were looked at as side-by-side sheets (338 from our own files, 78 stock-led ones from small copies fetched from Wikimedia and others; five photo-judge passes, ~720k agent tokens). 47 leads swapped with `lead_photo.py --swap`, every one checked by eye in the session first: 34 where one reader photo of the tree beats another (a sign board led Borrowdale, a car the Derby boab, a church tower the Manaccan fig, grey bars Tilarán), 13 where a reader's whole-tree photo replaces a stock lead (Athens olive, Barney and two more London planes, Palma olive, Old Knobbley, Warsaw's Mieszko oak and others), which also gives those pages a lead unique to us. A reader photo never gave way to a stock one. Two galleries held other trees: the Préfargier cedar (prf_002) showed a broadleaf, the Trollskogen beech (thl_001) a furrowed trunk and a weeping tree; those three were left out as `other_tree` in data/reader-extras.json and their public files removed. Not looked at: seven trees whose photos could not be fetched at all (cbt_001, kpn_001, mob_002, pal_022, prs_001, vrn_001, mar_001). Open, no better photo on file: Gdańsk gda_010 is led by a reader's photo of its protection plaque, and both New Orleans nol_008 photos are black-and-white infrared.

## 2026-12-03 session: the best photograph leads, not the first one sent

Hidde, on the Mainau sequoia (https://ancienttrees.app/mainau/younger-giant-sequoia), which led with a bark-and-label close-up while the reader's whole-tree shot sat second in its gallery: "can we make a rule that the best pictures of trees are chosen as main?" Now the rule (CLAUDE.md Photos, BRIEF_READER_JUDGE.md): of a tree's photos, the one that best meets the Cadiz standard leads; close-ups of bark, plaques or leaves go in the gallery; a reader's photo is never swapped out for a stock one (only a unique lead keeps a page in Google). New `scripts/lead_photo.py --swap <city> <id> <n> "why"` (keeps the old lead first in the gallery, records `lead_since`) and `--list` (live trees whose lead reads as a close-up). Applied today: Mainau mnu_003 (whole tree), Castlemaine cmn_002 (the whole forked crown), Lisbon lis_026 (the whole paperbark in its square). The other 11 the list named were looked at and already lead with their best frame.

## 2026-12-03 reader judge: a second tree at Ise, the hinoki by the Outer Shrine sanctuary

- New on the site: **ise/ise_002, The Hinoki by the Outer Shrine Sanctuary**, from the reader who sent the Kiyomori Camphor this morning. Photograph viewed: a straight red-barked trunk with mossy boulders at its foot beside the sanctuary's plank fences, overcast, colour. Photo GPS in the precinct (confirmed pin), their girth of 6 m kept in the story as theirs, photo filed under December. Ise now has two trees, so its place page appears; intro and meta widened to both.
- Nothing else waited: no queued photographs, reports, note checks, reader edits, unjudged feedback, tips, further photographs or readers' words. Supabase timed out once on the first scans; they passed on retry.

## 2026-12-03 reader judge: Dresden ambassador keeps the badge

- A reader answered the 2026-12-01 "Your Dresden badge" mail glad to stay ambassador: `ambassador.py --keep` for Dresden, feedback 2037 closed `handled`.
- Nothing else waited: no queued photographs, reports, note checks, reader edits, tips, further photographs or readers' words. The 33 `lead` rows without a hold in data/leads/_sightings.json are Hidde's own account (`mine`), left as before.

## 2026-12-03 night run, fourth attempt: nothing shipped

No claims standing, 0 READY leads, own research paused, no reader work waiting. Build 47's TreeDetail crash is already answered (build 48 fix); its bug row waits for a phone-sized-stack test that needs Xcode. Web errors orange: eight one-page "self.<random> is not a function" errors, extension-shaped, not ours. Dispatching postbox.yml, livecheck.yml and review.yml from the run failed with HTTP 403 (token cannot dispatch): a session with access should run them. iOS app red 16h ago needs a Mac to read its xcresult.
## 2026-12-03 night run, third attempt: nothing shipped, why

Nothing changed in the product. Checked: no claims standing; leads.py --ready is 0; every verified-but-unpublished research file is either stale or a duplicate of a live tree under another id, so there is nothing to write; own research is paused; reader_words has 0 waiting (4 mail sentences wait for the sender's yes); recognise --stuck is empty; app_crashes has none open. The one open app bug (build 47 TreeDetail stack overflow) is already fixed in build 48 and needs a Mac build to get a test, so not a Linux run's. Workflow dispatch (postbox, livecheck, review) returned 403 from this runner, so those three stale schedules still need a session: `gh workflow run postbox.yml livecheck.yml review.yml`.

## 2026-12-03 night run, second attempt: nothing shipped, why

No claims standing. leads.py --ready is 0, and own research is paused (OWN_RESEARCH_PAUSED), so there was no write or verify pass to dispatch. The 382 "awaiting a writer" trees in prepare.py are mostly stale research files (already published, or duplicates under another id), not READY leads. This runner cannot dispatch workflows (HTTP 403 on postbox.yml, livecheck.yml, review.yml), so those three stale-schedule alarms in health.py need a session to run `gh workflow run`. The one open escaped bug (build 47 TreeDetail stack overflow) already has its fix in build 48; it stays open until a phone-sized-stack test exists, which needs Xcode (not on this Linux runner). iPhone exit-rate RED on build 48 and the iOS app CI failure need a Mac session.
<!-- keep -->

## 2026-12-03 night run 06:31 UTC: Melbourne gardens trees got opening hours

Rung 1 clear (no reader backlog; one Sydney fig note, positive, marked read). Rung 2: health.py lists iOS app, review, postbox and livecheck; the runner got a 403 dispatching those workflows (not allowed from here), so they still need a dispatch. The build 47 crash is already answered (build 48). Rung 5: enrichment pass on Vienna and Melbourne closed the access line (Gardens' published hours, with source) on mel_022 to mel_025; no register page or measurement exists online for them or for vie_063, so 12 gaps recorded as dead ends. Preflight 0 problems. Nothing else visible changed.

## 2026-12-03 reader judge: one Ise tip kept as a lead, nothing else waiting

Product: no change. Tip 2032 (the same app, an hour after the Kiyomori camphor) carries only its photograph's coordinate inside the Outer Shrine at Ise, 260 m from ise_001; the photograph (sighting 6A06D1A7) has not reached the server and there are no words, so it is a lead in data/leads/ise.json, judged when the photo arrives. No app photographs, open reports, note checks, reader edits, feedback without a verdict, further photographs or unquoted notes; nothing late. The 33 unheld leads in _sightings.json are our own account's (`mine`) or old retired Nara rows. data/judgements.json was only reordered by the scan. qa (source), preflight (0 problems) and i18ncheck are clean.

## 2026-12-03 reader judge: the Kiyomori Camphor at Ise goes live, five Sydney fig photos judged, a Humboldt ambassador

- **New tree, new place**: ise/ise_001, the Kiyomori Camphor on the Outer Shrine's main approach at Ise. A reader sent it through the app as "Camphor Tree near Toba", which was the app's guess of a place; the photograph's GPS is 20 m from Rurubu's coordinate for Kiyomori-kusu. Rurubu and Kintetsu give the legend and "over 1,000 years", which the page calls tradition. Its lead photograph and the reader's three further photographs are live; the new place has an intro, question texts and three FAQ.
- **Sydney, syd_008**: five photographs from one reader (trunk, crown, whole tree), all of this fig. They were already live first in the strip and stay there. The current lead, another reader's whole-tree frame, is better, so it keeps the lead.
- **Mail reply 2030**: the reader we invited today for Humboldt Redwoods State Park said yes (they live in Berkeley and offered to act until someone closer turns up). The badge is granted. This run had no mail credentials, so the "Looking after" mail was not sent; `--welcome-missing` on a run with credentials sends it.
- **Left open**: tip 2032 (Toba, app:collect, 34.48622, 136.70323, 280 m from the camphor inside the same shrine). Its sighting row is not in the database yet, so there is no photograph to judge; the next run takes it once it arrives.
- Reader words: the Ruvo cedar note is already quoted in translation, and the Tauranga text was an ambassador reply, so both are marked done. There were no reports, note checks or reader edits.

## 2026-12-03 - Night run 2026-12-03 02:29 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 2 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets 5am (UTC)

## 2026-12-03 - Night run 2026-12-03 00:09 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 2 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets 5am (UTC)

## 2026-12-02 reader judge (by hand, evening): a Christmas cedar in Ruvo di Puglia, a Denver ambassador

- **New on the site: ruvo-di-puglia/rdp_001, The Christmas Cedar of Piazza Bovio**, a reader's tree from the app. Photograph viewed: looking up into a big cedar crown with cones, strung with Christmas lights; GPS fix in Piazza Giovanni Bovio, a public square in the old town. The reader says it was crowned the tallest Christmas tree in Puglia (no print source found, so stated as theirs), about 60 years and 280 cm round by their figures. Named Cedar (Cedrus sp.): the reader says cedar of Lebanon, the drooping shoot tips look more like a deodar, so the page asks. New one-tree place (no place page under the two-tree rule). `city_names.py` not yet run for it.
- **Denver has an ambassador**: a reader declined Salt Lake City by mail and asked for Denver, where they live; granted on their yes (feedback 2028 handled). **The standard "Looking after Denver" mail did not go**: this machine has no mail credentials. A session with them runs `python3 scripts/ambassador.py --welcome-missing --send`.
- **For Hidde:** the Fort Lauderdale ambassador writes that people around them ask whether there will be an Android app (feedback 2027, needs_hidde; no draft written).

## 2026-12-02 - Night run 2026-12-02 19:29 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 1 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets 5am (UTC)

## 2026-12-02 - Android tester David Rowley gets the new test link

- **Sent on Hidde's "ja verstuur"** (batch reply-david-rowley-android-2026-12-02): David joined the old tester group from the wave 3 invite of 11-24 and Play would not install. Hidde checked: he is on the new Alpha list. He got only the new link (app.ancienttrees.map), nothing about the old account. On the tester score as `yes`.
- Found on the way (PostHog, Android): the old app still has a steady ~9 phones a day, but no new phone has started on it since 11-25 (8 on 11-24). Likely the old listing no longer takes new installs; not seen directly. So anyone who joined only the old group and writes in gets the new link, as David did.

## 2026-12-02 - Night run 2026-12-02 15:09 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 1 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets 5am (UTC)

## 2026-12-02 reader judge (by hand, 15:30): a Himalayan cedar in a Bologna university courtyard

- **New tree, Bologna**: bologna/bol_016, The Himalayan Cedar of the Languages Courtyard, from the same reader who sent the Via de Rolandis ginkgo (bol_015) earlier today. Photograph viewed: a tall straight deodar filling an enclosed courtyard of ochre university buildings, crown above the roofs. Not one of ours (nearest 377 m, a plane). The pin is the LILEC department library of the University of Bologna, which the university lists as open to walk-in users, so it ships with an honest access line (university hours, not a park). GPS fix, confirmed pin. Italian overlay entry added; Bologna now 16 trees in question_meta and the Italian title, meta and question_meta.
- Nothing else waited: no queue photos, reports, feedback, doubting notes, edits, further photographs or unquoted words. reader_text_notes wrote 0.
- No mail sent by this run; the congratulation goes through tree_approved.py on the knock.

## 2026-12-02 session: every deploy failed from 09:40 to 15:00, fixed

- **Breakage**: the New from visitors change of 09:37 (34b8ebc39) added a `feedImg()` with regexes full of backslashes inside a TypeScript template literal, which eats them; the browser got a broken regex, the page script stopped parsing ("Unexpected keyword 'if'"), and qa's inline-script check failed every deploy for over five hours. The live site stayed on the 08:32 build, so the trees the reader judge put live since (Chicago's photo, Trowutta, Bologna, the King White Oak, the Mainau photos, the Willistown corrections) were not on the site or in the app feed. Found when Hidde asked why the new trees were missing from New from visitors.
- **Fixed**: feedImg() rewritten with plain string methods, no backslashes, and a comment saying why. Checked both ways with JavaScriptCore (osascript): main's version fails with the same error, the new one parses.

## 2026-12-02 - Night run 2026-12-02 13:09 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 120 minute window, 1 turns, ended clean (success). 2 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your weekly limit · resets 5am (UTC)

## 2026-12-02 reader judge (by hand, 13:00): the King White Oak joins the Queen, a Bologna ginkgo and a Tasmanian myrtle beech

Run by hand from a session (the reader-judge workflow's agent fails on Claude's weekly limit). Every photograph viewed.

- **New trees, all live**: glenmoore/gle_003 the King White Oak of Springton Manor (the Queen's partner by the pond, limbs that sweep to the grass and climb back; reader's hand-placed pin, approximate; same written sources as the Queen; three gallery photos), bologna/bol_015 the Golden Ginkgo of Via de Rolandis (private courtyard, seen over the wall from the street, pin on the street; Italian overlay entry and counts 14 to 15), trowutta/trw_001 the Giant Myrtle Beech of Trowutta (rainforest near Trowutta Arch, north-west Tasmania, photo GPS fix; new one-tree place, no place page). Glenmoore texts and FAQ now name three trees. Congratulation mails wait for the deploy (tree_approved.py on the next knock).
- **Photos on our trees**: two night photos of Mainau's Christmas Garden lights (mnu_006 ginkgo, mnu_005 Victoria Lime) into the galleries behind the daylight leads (`strip`); the reader's photo mail is bundled for their weekly mail.
- **Reports**: 1000180 (wtn_006 is in Malvern, on Malvern Retreat land open at certain times) and 1000182 (wtn_005 is in Tredyffrin Township): address, access, story and Willistown texts fixed; wtn_006 keeps "of Willistown" in its name so its page address stays. 1000181 (the Queen sent twice, the King to follow): answered by gle_003. All three in the reader's own words, closed `holds`, one draft for Hidde: drafts/reply-reader-1000180-2026-12-02.md.
- **Readers' words**: the Queen's and the Tauranga bald cypress's notes now quoted on their pages.
- **Nothing waiting**: 0 unjudged, 0 feedback, 0 doubting notes, 0 reader edits, reader_text_notes 0. `sightings_publish.py --pins` still fails with HTTPError (all day).

## 2026-12-02 session: Android takes photographs inside the app

- **What changed in the product**: Android's camera now runs inside the app (Google's CameraX), as the iPhone's always has. Until now every photograph opened the phone's camera app, Android ended ours behind it when memory ran short (106 background memory kills on 47 phones in 30 days, none on screen), and a tree being added was lost with its name, story and photographs. All five camera paths use it. Hidde: "Ja, bouw het", after choosing it over a draft on the account (that needs signal at the tree and puts unsent photos on the server).
- **Looks like**: the system camera's shape: viewfinder on black, white ring shutter, front/back switch, ✕; then Retake and Use photo. Camera asked at the first tap; refused for good, the iPhone's sheet with Choose a photo instead. Seen on the emulator end to end.
- **Closed**: the open bug of 11-26 (a tree being added lived in memory only). Reaches readers with Android build 10; build 9 and older still use the phone's camera app.
- **Also read**: iOS 1.0.6 (build 48), less than a day in: 25 phones, 44 tree pages opened, no crash or abnormal exit (1.0.5: 29 on 104 phones). MetricKit reports a day late.

## 2026-12-02 reader judge (by hand, 11:20): the Union Ridge bur oaks get their first photograph

- **Live**: chicago/chi_003, the Bur Oak Savanna of Union Ridge Cemetery, now leads with a reader's summer photograph of the old oaks among the gravestones (sent from the tree's page on the website; the pin stays, the row carried our own coordinate).
- **Bookkeeping**: the stub for the Vienna photo already placed this morning on vie_063 got its verdict.
- **Breakage**: the judge agent started at the 10:47 tick stopped on Claude's 5-hour limit (resets 12:50 CET), so this tick was judged by the session itself. `sightings_publish.py --pins` still fails with an HTTPError reading coordinates.

## 2026-12-02 session: report 1686 wrote back, "still can't add a tree"

- **Cause**: PostHog shows the reader's phone still on Android build 5, the old app under the blocked Play account. Build 9 (both fixes) can never reach it, so our automatic "The fix is in the app now, update the app" mail of 11-29 was wrong. Report 1813 got the same mail and is also on build 5.
- **Fixed (a775d1fda)**: bug_fixed_mail.py asks PostHog which Android build the reader's account last ran; an old-app reader is skipped and printed "For Hidde", and the mail waits when PostHog cannot be read. nightly.yml and tell-readers.yml carry POSTHOG_READ_KEY. Escaped bug row with test.
- **Sent on Hidde's "yes"** (his own text, batch reply-android-new-build-2026-12-02): Andrea and Genziana (1813) are told the fix needs the new build, with the new test link. Hidde checked the Alpha list in Play: Andrea was on it, he added Genziana. Feedback 2013 handled.
- **Scale** (PostHog, 30 days): 158 phones on the old app, 36 active in the last week, 21 sent a tree through it; at most ~22 were killed by Android and never sent anything. Only the two who wrote are mailed; the rest stay alone.

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
## 2026-12-02, session: New from visitors loads without a jump, and sharp on a standard monitor

- The homepage row stood hidden until the server answered and then pushed the page down. It now stands from the first frame as five pulsing placeholders of the tile's exact size (the app's Airbnb pulse, CONVENTIONS.md), and the tiles fade in where they stood.
- Its photographs looked grainy on Hidde's external monitor and fine on his laptop: an 800 px picture shrunk four times into a ~190 px tile on a 1x screen, against 1.3 times on retina. scripts/feed_publish.py now writes a 400 px copy under feed/s/ beside every feed picture (`--small` backfilled 883; 6 got a 429 and fall back to the large one), and the tile offers both through srcset.

## 2026-12-02 reader judge: a red run's work no longer goes missing

- **Fixed (Hidde: "go")**: the reader judge's poll looked back only to the last green run, and a green run that found nothing counts too. Last night the judge agent failed from 02:40 to 05:50 UTC (Claude's weekly limit), the 06:00 run was green with nothing new, and after that every poll said "nothing new" while 20 submissions and 15 photographs waited unseen until Hidde asked. Now `scripts/judge_gap.py` (tests: scripts/test_judge_gap.py) also opens the run when a failure came after the last run whose judge step succeeded; "Is anything waiting" still decides whether an agent starts. On an error it says "no gap", so the poll behaves as before.
- **Still broken**: the judge agent in GitHub fails in 0.4 s (weekly limit). Until it runs again, this session judges by hand twice an hour (:17 and :47, 08:00 to 23:00), and stops when a GitHub run judges again.

## 2026-12-02 session: the Queen white oak gets its written sources (the Willistown ambassador's mail)

- **Changed**: glenmoore/gle_001, the Queen White Oak, now names America250 Chester County (April 2026: two massive Penn Charter Oaks by the children's fishing pond) and the 1932 Penn Charter Oak recognition, and its story says so instead of "we have not seen the park's own record". Prompted by the ambassador's mail placing the King and Queen in Wallace Township.
- **Nothing else from this session ships**: it judged the same backlog in parallel with the session below and found it already published on origin. Its duplicate commits are kept on the local branch `backup/joey-duplicate-2026-12-02` (never pushed); delete it once nobody wants it. A standard no_location mail it had queued on submission 1994 (the Melbourne Algerian oak, live as mel_022) was cleared before any knock sent it.
- **Lesson**: the judge brief has no claim step. Two sessions judged the same 15 readers' trees within the hour; `passcheck.py --claim` covers research passes only.
## 2026-12-02 reader judge (by hand, the workflow's agent failed): twelve readers' trees live, three new places, the Leamington pine placed

The reader-judge workflow's agent has failed instantly since 02:40 UTC, so a session ran the judge by hand.

- **New trees (12)**, every photograph viewed:
  - Vienna: vie_063, a two-stemmed plane 110 m from the black pine. The reader sent it twice, once as its own tree and once for vie_030. Species left at the genus.
  - Tauranga (new place): tgr_001, the bald cypress of Faulkner Park. The pin is the photo's own location.
  - Melbourne, in the Royal Botanic Gardens: mel_022 Algerian oak (planted 1895 by the reader's account), mel_023 and mel_025 bunya pines, mel_024 the Moreton Bay fig hung with roots. The pins come from coordinates the reader typed, so they are approximate. Intro and FAQ now say 25 trees, seven of them in the botanic gardens.
  - Glenmoore, PA (new place, Springton Manor Farm Park): gle_001 the Queen White Oak (a Penn Charter tree by park staff's word; sent twice, folded into one) and gle_002 the manor-lawn lime.
  - Exton, PA (new place): ext_001, the Shamona Creek white oak.
  - Willistown: wtn_005, the burled sycamore on Circular Avenue, and wtn_006, a knobbly chestnut oak. The place texts now say six trees.
  - Leamington: lsp_007, the pine held on 11-29. The ambassador's mail reply placed it just left of the Japanese oak, so the pin is approximate at lsp_003.
- **Photos on our trees**: vie_030, the Black Pine of Ebner-Eschenbach-Park, has its first photograph (the lead) and a second one in the gallery. The photo-live mail went through sightings_publish.py --send (data/photo-live-mailed.json).
- **Held**: three Hangzhou night photographs as `not_special` (a young cherry, a young sweetgum, young roadside trees). No mail.
- **Tip without a photo**: tip 2000, a Montezuma cypress in the Botanic Gardens, is a lead in data/leads/melbourne.json.
- **Reports**: 1000177 and 1000178 on Ulverston are closed `holds`, no mail (their words go to Hidde). Acted on: the access lines now say the Priory Woods are free to walk. The "Woodland Trust wood beside them" wording is gone, because Sea Wood is two miles away.
- **Feedback**:
  - Closed `handled`: 1982, 1993 (Fort Lauderdale ambassador; the West Palm Beach kapok is a lead) and 1996 (the Leamington pine).
  - For Hidde: 1985 (Scarborough beech photos by mail plus a profile question; draft in drafts/reply-reader-1985-2026-12-02.md). 1991 (declines the Bilbao badge, gives Melbourne tips; the Ngargee Tree is a lead, the Burnley Oval stump is blocked). The Bilbao badge is still on: revoke it by hand if you agree. Draft in drafts/reply-reader-1991-2026-12-02.md.
- **Other runs**: note checks and reader edits had nothing waiting. reader_extras put 13 further photos up. reader_text_notes wrote 4 notes. reader_words closed two rows as not quotable.
- **Breakage**: `sightings_publish.py --pins` could not read coordinates (HTTPError), both times it ran. The pin catch-up did not run this round.
- **For Hidde**: the reader-judge workflow's agent still needs looking at. Until it works, readers' trees wait for a session.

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

## 2026-11-30 session: lighter tree pages

- The website's menu and footer link to /contribute now says "Add a tree" (was "Suggest a tree"), the app's own words, in all eight languages (site/src/lib/ui-strings.ts). Hidde's yes after three readers this month asked how to add one; 338 reader trees went live in November, so nothing else moves.

- Your own map with trees on it is now checked before every deploy. The check signs in the test account (scripts/test_session.py, now with `sign_in()`), collects one tree and saves another for the length of the walk, and checks that /account draws the collected one on Collected and the saved one on Want to visit, then deletes both rows (pagecheck.py walk_mine; deploy.yml hands it SUPABASE_SERVICE_KEY). Run live: green, rows gone.
- The small map on every tree page no longer downloads every pin in the world (about 80 KB compressed plus the species list) to draw three or four trees. The build writes the trees within 3 km into the page itself (at most 120, site/src/lib/pins-around.ts), a couple of kilobytes. Same pins, same tap.

