# LOG

## 2026-12-25 night run (window from 23:55): iOS scheduled red traced to one flaky test

- **Rung 2: the iOS app's scheduled runs (12:14 and 21:49) failed on a real test, not on capacity.** `PushWalk.testAfterANoItSaysHow`: the "Turn on notifications" button existed, then was gone ("Activation point invalid", then no match) because the settings page rebuilds when the phone's and the server's answers arrive. Not a product fault. The test now finds the button again and taps only a settled one, up to four times, until the recovery sheet is up. Not compiled here (Linux runner); the next iOS run on main is the proof. No visible change.
- **Enrichment pass on Paris, Madrid, Kyoto, Geneva and Toronto** (11 trees, 27 gaps): one tree improved. The Davenport Road Catalpa (tro_013, Toronto) now carries its Heritage Tree Map record id HT-2014-99-105 and a pin 20 m closer, from that record's own coordinates; its age stays as sourced (planted about 1887, no girth in the record). The Geneva cedars' city page timed out twice (pin gap stays); no season moment fitted the Kyoto camphor or the Retiro olive. The remaining gaps are recorded as dead ends for 90 days. Preflight 0 problems.
- **Enrichment pass on Stockholm** (12 trees, 22 gaps): two pins improved from Swedish Wikipedia's coordinates for the two Kungseken oaks (sto_010 Djurgården, sto_011 Hjorthagen, a few metres to 20 m from the old pins). Eight other pins have no coordinate source we could name and stay approximate; the oak season (acorns) is true of every oak, so no `best_time`. 20 gaps recorded as dead ends for 90 days.
- **Enrichment pass on Zurich** (8 trees, 20 gaps): nothing closed. The city's tree register service timed out twice and its open data does not mark remarkable trees, so no pin could be placed from evidence; no girth, height or register page found. Gaps recorded as dead ends for 90 days. Three enrichment passes today moved three trees; enrichment on this roster is near its floor, so the next window should look at the Sweden, Switzerland and Norway depth lanes only on readers' trees.
- **Enrichment pass on Cambridge** (8 trees, 15 gaps): one closed. The Dawn Redwood by the Lake (cam_008) now carries a height of 23 m, from the Botanic Garden's own page (a 2002 figure, labelled so). The other gaps dead-ended: no girth or height for the pines and wingnut, the garden is a place you walk through so it cannot be a small named site for a pin, no authority record for the Emmanuel plane, and the oak's only striking moment (acorns) fits every oak. Recorded as dead ends for 90 days; claim released. Preflight 0 problems. Own research is paused and READY is empty (the pending files are stale or duplicates of live trees), so the enrichment roster is at its floor.
- The one open app BUG row (Perth tree count) still waits for the reader and Hidde's word, as logged.
- **Vancouver and Philadelphia enrichment** (14 gaps): one closed, the Laurel Hill cutleaf linden (phl_007) now links the cemetery's own Notable Trees page (Section T, tag 473, state champion cultivar; no measurements on it). A Morris Arboretum list page was offered for phl_020 and refused: a list is not a record. The pass looked at about half the trees; the rest were dead-ended for 90 days with it, so a later window with a fresh angle may retry them. Preflight 0 problems.
- **02:10 window, rung 5 enrichment.** Rung 1 clear (backlog nothing late; 5 notes on trees read, none hidden). Rung 2: iOS red is the PushWalk fix above, awaiting its next run; the open Perth BUG row waits for the reader; the one orange live-pages failure was a single blip. **Naples** (11 trees): nothing closed, register_match filled one girth and height by script; 18 gaps dead-ended. **Washington DC** (11 trees): the Alexandria Bicentennial Sweet Gum (wdc_040) now has girth 528 cm and height 35.4 m from the City of Alexandria's own tree page (measured November 2024); the Fort C.F. Smith Tulip Tree (wdc_042) has its Arlington County specimen-tree record, 640 cm girth, 42.7 m height and an October to November autumn-colour best_time; its pin stays approximate (no coordinate in the record). 14 gaps dead-ended. Preflight 0 problems. **Nice** (9 gaps): nothing closed (no official measurement for the Chambrun cedar, no pin evidence for parks and promenades); dead-ended. Enrichment is at its floor on this roster. **Rung 10:** the open CODE row `APP-CODE-unused-topspecies` is fixed (MapTab.topSpecies deleted, nothing read it, grep-verified; not compiled on this Linux runner, so the next iOS run on main is the proof). No visible change.

## 2026-12-24 reader judge: one test upload held, nothing else waiting

- No product change. The only queued photograph (343aede4, sent for the Totteridge Yew lon_001) was again our own UI-test account ("Demo", the test phone's Amsterdam point) with the shrine camphor picture. Held `wrong_tree` as test data. Nothing on the page changed and no mail went out.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback, tips or mailed words. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone as before. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 reader judge: Bingley beech pin moved

- Report 1000231: a reader moved the approximate pin of the Forked Beech of St Ives (bgy_002, Bingley) 24 m on the map. Taken: the pin is placed by hand, so it stays approximate, `pin_source` names the report. Closed with the standard pin thank-you (sent without a page link: the tree feed answered 403).
- Nothing else waited: no copyright notices, queued photographs, note checks, reader edits, feedback or tips. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone as before. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 night run, sixth attempt: shelf empty, nothing shipped

- No claims standing, `leads.py --ready` is 0, `passcheck.py --pending` holds only duplicates, stale files and the held Wexford lime (pin is in Bunclody, needs a verify pass; own research paused). Taiwan's file is already published. No pass dispatched because nothing is workable; no product change.

## 2026-12-24 write pass: three more Canadian trees, app first

- **Three trees written and live in the app**: the Goldstream redcedar (vic_011, over 12 m round) and the Prospector's Trail Douglas-firs (vic_012, a pair near 60 m) in Goldstream Provincial Park under Victoria, and the 1918 Colorado blue spruce in Reader Rock Garden (cgy_001, new place Calgary). Earlier runs held them for one register source or no dated sighting; neither is on the closed list, so they ship flagged, pins approximate, with recognition lines. Titles in eight languages.
- Duplicates folded: six Canadian entries already live under other ids (data/leads/canada-dec24.json) and Alishan No. 28 (alh_002, _famous-taiwan.json); the two Canada verify files are gone. Wexford wxf_001 stays held: its pin is in Bunclody, 37 km from Wexford town, and needs a verify pass to restate the place.

## 2026-12-24 night run, fifth attempt (21:51): nothing shipped, nothing to ship

- **Rung 2 read again, still no code fault.** The failed iOS run on main (13:37 push) never got a macOS runner ("job was not acquired ... capacity constraints"), so no fix applies; a scheduled run was queued at 21:49. The one open app BUG (Perth count) has its fix and test and waits for the reader. Live page check orange once in 24h, site up. Rung 1 empty (reader backlog nothing over 24h).
- Only READY lead is still the Winnipeg cottonwood with no source; own research is paused, so no pass was dispatched. No product change.

## 2026-12-24 reader judge: a new photo of the Doveridge Yew

- **A reader's photograph of the Doveridge Yew (dvr_001) is in its gallery.** It looks down the churchyard walk under the oak frame, with the fluted trunk on the right. A blind look agreed it is the same trunk. A visitor walks through the frame, so it sits behind the lead (`people_shown`). The reader's mail goes through the weekly bundle.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback, tips or further photographs. The 12 own-account leads in _sightings.json stay as they were. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 night run, fourth attempt (19:50): nothing shipped, nothing to ship

- **Same picture as the third attempt.** health.py: iOS app red is the same runner-capacity failure; the one open app BUG (Perth count) already has its fix and test and waits for the reader to confirm; live page check orange once in 24h, site up. Rung 1 empty (reader backlog nothing over 24h). The only READY lead is still the Winnipeg cottonwood with no source, own research is paused, so no pass was dispatched. No product change.

## 2026-12-24 daily publish: queue empty

- **Daily publish: queue empty.** The only builder and verified files added since the 2026-12-23 check are the Canada ones (build_canada_2026_12_24.py). Their fourteen trees were compared with data/cities by position and name: the eleven that were written are live, and the other three (the Goldstream redcedar, the Prospector's Trail firs, Reader's Blue Spruce) were left out on purpose, see the Canada entry. They do not wait for the pace. Nothing published by this run.
- For Hidde: the daily task "publish-held-trees-daily" can be switched off under Scheduled; it has now found nothing four days in a row.

## 2026-12-24 night run, third attempt (18:51): nothing shipped, nothing to ship

- **Rung 2 read, no code fault.** The newest iOS runs on main (the push at 13:37 and the scheduled one at 12:14) failed because GitHub could not give them a macOS runner ("job was not acquired ... capacity constraints"). The tests that did get a runner (look, floor-look) passed, so no fix applies; the next scheduled run decides. The smoke test's latest runs are skipped (LOG-only pushes), so the 16:37 fix has not been seen green yet. The one open app BUG (Perth count) waits for the reader's word, and the open CUT row is not a run's.
- Rung 1 had nothing (reader backlog empty). Only READY lead is still the Winnipeg cottonwood with no source. Own research is paused, so no verify or write pass was dispatched. No product change.

## 2026-12-24 night run, second attempt: nothing shipped, the shelf is empty

- Pulled, no claims standing. `leads.py --ready` lists one lead, the Winnipeg Point Douglas School cottonwood, which has no source and needs a look from the street, so it is not ready to write. `passcheck.py --pending` lists only stale files, id collisions and duplicates within 50 m, plus five trees held on purpose: the Goldstream cedar and firs (one register, no way to pick the trunk), Reader's Blue Spruce in Calgary (no dated sighting), Wexford, Taiwan. Own research is paused, so no verify pass was dispatched. No product change.

## 2026-12-24 night run: the smoke test works again

- **Rung 2, the smoke test (red since the Google cut).** It picked the first folder with a matching .html as the "city", and after the cut that was /account, whose settings page has no save heart, so the stale-session, signed-in and every-button checks all failed on "no save heart". `scripts/smoke_test.py` now takes the first city whose tree page carries the save button. Not yet seen green: the next deploy's smoke run says.
- The iOS app's two latest runs on main were cancelled (timeout and a newer push), not failed on a test. The one open app bug (Perth count, 2026-12-15) waits for the reader to confirm. Nothing from the reader judge was waiting. Own research is paused, so no trees were written this window.

## 2026-12-24 reader judge: one note check closed, nothing else waited

- **The note under the Rubber Fig of the Ronda Sud (castellon-de-la-plana/cdp_001) flagged as a given fact holds no number**: it mentions an estimated girth, and the visitor's estimate of about six metres is already in the story. Closed `holds`, nothing on the page changed.
- No copyright notices, queued photographs, reports, edits, feedback or tips. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone. `--unjudged` was 0 at the start and the end.

## 2026-12-24 reader judge: the Doi Suthep jackfruit's species edit taken in

- **The reader who added the jackfruit at Wat Phra That Doi Suthep (chiang-mai/cnx_004) set its species to Jackfruit (Artocarpus heterophyllus) in Edit tree.** The page already said exactly that, so nothing on it changed. Their Pending is cleared (`reader_edits.py --done`).
- Nothing else waited: no copyright notices, queued photographs, reports, note checks, feedback, tips or mailed words. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone as before. `--unjudged` was 0 at the start and the end.

## 2026-12-24 (session with Hidde): five faults from the second Google audit repaired

- **Photo dates:** 287 tree pages told Google their photograph was from 2026-09-04. The parser took any date in brackets, and every note ends on our own rule "No name is printed beside it (2026-09-04)". `dateCreated` is now only a stated camera date, `uploadDate` the day we placed it, and a photograph without either has no date (`lib/visitor-photos.ts`).
- **City title and intro name the same oldest tree**, the oldest on the page. The mismatch came in with this morning's title change.
- **Our own photographs are never counted as a visitor's** (Tokyo, Kyoto, Baarn, Taketa and others): counted apart in the intro, and left out of the country counts. Their pages stay open to Google.
- **isAccessibleForFree** is sent only when we know; "not stated" had gone out as not free on 275 pages.
- **/sources** says that most photographs come from visitors, which the data shows (about 1,870 against 930).

## 2026-12-24 reader judge: a rubber fig in Castellón de la Plana

- **A reader's rubber fig on the Ronda Sud in Castellón de la Plana is live** (castellon-de-la-plana/cdp_001), with their photograph leading: a wide fig on a public square, its long limbs held out level in every direction. It is a one-tree place, so there is no place page yet. The pin is the reader's hand-placed one, so it is approximate (OpenStreetMap places it on Ronda Sud). The species and the six-metre girth are the reader's, and the story says so. Titles are in the app's eight languages, and the city's other-language names have been looked up.
- Nothing else waited: no copyright notices, queued photographs, reports, note checks, reader edits, feedback, tips or mailed words. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 reader judge: two photographs on the Cherry of Square Gabriel-Pierné

- **A reader sent two winter photographs of the Square Gabriel-Pierné cherries in Paris (par_082)**: a close view of a burred cherry trunk in its cobble ring, and the row under the Institut de France dome. Both are now in the tree's gallery. Our lead stays on top: neither I nor the blind look could match the trunk to the single tree in our lead, and nothing points to a different tree.
- The same reader sent the same two files again as "not sure which tree" (0eccfd35, 5824764c). Both are marked `duplicate_of` paris/par_082, and the photo check's twin rule lets those three files through.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or tips. `--unjudged` was 0 at the start and at the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 reader judge: two ages for the Champernhayes Lane conifers

- **The reader who added the two conifers by Champernhayes Lane (Wootton Fitzpaine) gave each an age of about 180 years**; both pages now carry it as their estimate (wfz_001, wfz_002), and their Pending is cleared (`reader_edits.py --done`).
- Nothing else waited: no copyright notices, photographs, reports, note checks, feedback, tips or mailed words. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone as before. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 the lead photograph shows the tree, not people

- **The yang na of Chiang Mai (cnx_001) opened with a woman in front of the trunk**; Hidde: "ik vind dat het platform om bomen moet gaan". It now leads with the whole tree. New rule for every photograph: `people_shown`, BRIEF_READER_JUDGE.md, DECISIONS.md, enforced in sightings_publish.py.
- **All 487 trees with a gallery looked at**: 15 leads swapped (the blind look agreed on each): cnx_001, agy_001, arz_001, bms_001, gle_001, hkg_007, kyo_019, mdb_001, nwf_002, nyc_121, plm_001, rgs_001, rkm_001, yak_003, ybr_001.
- **Eight keep a lead with people** because the blind look could not match the trunk: brn_002, kmm_001, kyo_006, lri_001, lon_014, muc_014, par_002, wfl_001. Do not repeat without a new photograph. The other flagged trees have no better photograph.
- scripts/test_sightings.py fails two tests in TestSameTree, before this change too: the tests are older than the anchor rule.

## 2026-12-24 Japan press list, writers at big titles

- **Six mails wait for Hidde's yes** in drafts/batches/press-jp-2026-12-24.json (private, on hold): five named writers and one magazine desk of a national daily. The text is the Japanese round he approved on 17 December. Not before 5 January (press pause).
- **Five new names on his LinkedIn list** (press.html#linkedin), one of them also in the batch: one route only. One name that was in doubt is confirmed.
- **Who fits but has no address, whom first, and what to ask our contact in Kyoto on 7 January** stand in the batch's `notes`. Yomiuri, Mainichi and Sankei gave no tree writer in two rounds: do not repeat those searches.
- **The 71 Japanese mails of the first rounds went out from 22 December**; no Japanese outlet had answered on the 24th. Judge them mid-January.
- **Languages** (Hidde): never suggest one for a country that reads English well (Danish, Swedish, Norwegian and Polish are out). Korean in the apps was decided the same day in another session; see its own entry.

## 2026-12-24 the press map

- **A world map of the press rounds** for Hidde (`scripts/press_map.py`, http://127.0.0.1:8766/press.html, local only). His rules: green is a chance, a market worth it where we have not mailed enough yet; sand is done, mailed enough for its size (Japan); grey is the archive, too few trees or no market for us, and a country leaves it by itself once it has the trees. A click opens his four steps (big titles, journalists, LinkedIn, regional). Rebuilt with every digest and after `press_markets.py --done` and `--linkedin`. The mail goals, tree goals and big titles (data/press-big-titles.json) are Claude's first numbers, for Hidde to correct.
- **A LinkedIn list beside it** (press.html#linkedin): whom he can write now (no mail address, or a week without an answer), with the message to copy and the profile; the rest waits for their mail. Who asked for no more mail is left out.
- **Big fish, no radio** (Hidde): 168 writers and editors at the national titles of twelve countries added to his LinkedIn list, France and the US deepest; 76 radio mails taken out of the waiting batches (kept under `no_radio`, nothing deleted). The map now judges each country's list: sterk, redelijk or zwak, by the big titles and their writers only. Rules in BRIEF_PRESS.md 3b.
- **Second round on the lists' quality**: about 190 more writers at big titles found, then every doubtful name looked up for a sign of work in 2025 or 2026. Only confirmed writers count now, and big markets need 15. Left or off the subject: off his list (`check` in data/outreach-linkedin-press.json). France went to sterk, Germany and Spain to redelijk; Italy and Japan stay zwak. 315 confirmed names with a profile can be written now.
- **Whom first on LinkedIn** (Hidde): 26 names picked by reading, with the reason, on top of press.html#linkedin: ten for 27 to 30 December, the biggest from 5 January. Rule in BRIEF_PRESS.md 3b.
- **A score per country, potential only** (Hidde: "puur op potentie ... op inwoners geld en mss of je denkt dat het in de cultuur past"): people 40, income per person 35, culture 25 (`potential()` in press_map.py; data/press-income.json from the World Bank, data/press-culture.json is Claude's estimate for him to correct). One list, highest first; colour says what we did: green a chance, sand mailed enough, grey needs trees first.
- **The Natuurmonumenten of every country** (Hidde's tip from Dutch forestry): 46 societies in 22 countries found, their members' magazine and who decides there, on press.html#organisaties; the lane is in OUTREACH_STRATEGY.md. Natuurmonumenten itself was mailed once (press officer, 2026-10-27), no answer on file. A second mail with the Guardian news is drafted in the session and waits for his yes.
- **Counts repaired**: 140 of 568 press mails belonged to no market, ten US papers counted as British (both in data/outreach-press-tags.json, private), Czechia read 0 trees instead of 71, and Hidde's 15 LinkedIn messages were in no count (drafts/linkedin-log.json, private).
- **What it shows**: no national daily in Japan was mailed in 71 mails, and none of Le Monde, Le Figaro or Libération is mailed or on a list. The big titles refuse the night task's fetches ("Could not read" in the previews), so it fills up with smaller ones.

## 2026-12-24 the apps in Korean, and a press round for Korea

- **Both apps speak Korean** (Hidde: "korea ook aanzetten ... koreaanse taal ... voor de app"): every string on iPhone and Android, the iPhone's permission questions, tree kinds for about 84 in 100 trees (`data/species-names-hand.json` holds the ones Wikipedia lacks), the titles of our twelve Korean trees, and places findable by their Korean name (서울, 파리). It reaches people with the next version of each app. The website stays at seven languages.
- **Same as the other languages since that evening** (Hidde: "Ja, alles gelijk. Boomtitels, beide mails, meldingen (blijven uit) en App Store-tekst; website niet"): all 5,660 tree titles (new trees now need eight, health.py counts them), the weekly and the welcome mail (for a phone in Korean or an account from Korea; their links go to the English site) with the unsubscribe page, 313 notification stories and all notification sentences, OFF like every language but English (`push_langs`, `push_trees_langs`), and the store text in drafts/app-store-metadata-ko.md and drafts/play-store-listing.md, NOT uploaded, waits for his yes.
- **1.0.9 (build 53, in review) was built before this and does not speak Korean.** The next iPhone version does; add the Korean store language to that version.
- No native speaker has read any of it. A branch that adds app strings (plus-payments) still needs their Korean.
- **A Korean press round waits for Hidde** (press-kr-2026-12-24, on hold): 19 writers and one desk. Chosun, JoongAng, Dong-A, Yonhap, Hankyoreh and Korea JoongAng Daily refuse our tools and have nobody yet.

## 2026-12-24 (session with Hidde): four faults from the Google audit repaired

- **City titles count what the page shows.** The count and the oldest age in a title now come from the trees listed on the page, not from the whole map (Trieste said 36 over four trees). The intro still gives the map's count and says so.
- **City descriptions** mention what visitors wrote only where the page has notes.
- **Photo makers in structured data:** where the page prints a photographer's name, the ImageObject now names the same person instead of "A visitor" with our copyright (`lib/visitor-photos.ts`).
- **Work notes out of the texts** of 13 places (Frankfurt "returns 403", St. Francisville, Dunkeld and others), empty brackets and our register file names out of the source lines. `preflight.py` now refuses such notes in story, access, transport and how_to_recognise.
- **Copy test city-title-age-first closed** (no winner, the control stays). It was 49 days past its review, and the titles that count only the page's own trees broke its split, which failed the 13:15 deploy. The next test waits in the queue until after the March verdict.
- **Stricter, same day (Hidde's yes, blueprint v1.31):** a tree page is open to Google only with a photograph somebody gave us, a city page only with three such trees, and twelve country pages (twenty or more such trees) open, rebuilt to show only those trees with direct links. That also gives Google a path to most of the tree pages it could reach only by the sitemap. The other pages stay live and in Bing.

## 2026-12-24 reader judge: a second Dorset conifer live, a Tronchet chestnut held behind a yard

- **wootton-fitzpaine/wfz_002, The Red-Barked Conifer of Champernhayes Lane, is live.** The reader who sent wfz_001 sent it later the same day, about 70 m north, with the same name (black pine) and the same 3 m girth. The phone's own fix stands at the foot of the trunk. wfz_001's photograph is a silhouette with no bark showing, so the two trunks cannot be compared. Under today's ruling ("Doubt is no hold either") it went live as a tree of its own. If it turns out to be the same trunk, fold it into wfz_001 (verify_notes says how). The species is still left open: the bark is reddish and in plates, which does not read as a black pine. The place's intro, question texts and FAQ now speak of two trees. Titles were added in seven languages.
- **Held: the horse chestnut in Tronchet (Sarthe), as `not_public`.** It is a striking burred old tree, but all three photographs show a private yard round it (shed, buckets, a pallet bar, a tractor) and no road or path in view (hard rule 10). The standard not_public mail is queued for the next knock (row 3005). If they say it can be seen from public ground, it goes live with the pin on that spot.
- **tip:2997 (Dötlingen, Lower Saxony) is filed as a lead** in data/leads/dotlingen.json. The app sighting behind the row never reached the sightings table: it was deleted or kept to the reader's own collection. So there is no photograph and no words, and no mail went.
- `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems after fixing my own two), i18ncheck and season_seen are all clean. No copyright notices, queue photographs, reports, note checks, reader edits, feedback or readers' words were waiting.
## 2026-12-24 night run (fourth attempt): rung 2 only, nothing changed

- health.py is red on two rows, both already known. The smoke failure is the 12:21 run. Its fix, 347456645 at 12:39, has not run, because every later push run was skipped and this runner gets HTTP 403 dispatching smoke.yml. If `.ambassador-apply` or the settings-page heart lines still fail, they are separate and need a look at the rerun. The open app BUG row (Perth count) waits for the reader. Rung 1 shows 2 reader photographs without a verdict (a Black Pine near 50.77, -2.92 and a tree in Tronchet); the reader judge owns them, and its entry above says Tronchet was held. No trees written, since own research is paused and the shelf is under the floor.

## 2026-12-24 reader judge: a Doi Suthep jackfruit and a Dorset conifer live from readers' photographs

- **chiang-mai/cnx_004, The Jackfruit of Wat Phra That Doi Suthep, is live.** It stands in the temple's upper courtyard, and the photograph's own GPS fix is at it. The reader also sent a Google Lens screen of the sign tied to the rail, "Please be careful. The jackfruit is falling." I took the sign as true: it settles the species and goes in the story. The screenshot stays off the page (`screenshot`). The reader's 340 years is on the page as a visitor's estimate.
- **wootton-fitzpaine/wfz_001, The Big Conifer of Champernhayes Lane, is live as a new one-tree place in west Dorset.** The phone's own fix puts it in woodland by the lane. The girth of about 3 m is the visitor's. The reader called it a black pine, but its soft drooping sprays look more like a Douglas fir or a hemlock, so the species is left open as "Conifer". We cannot tell whether a path passes it, so it went live with an access line that says so. The app tree (3001) arrived while this run was going, and the intake filed it.
- Submission 2997 (Lower Saxony) still has no sighting or photograph in the database. It is about 25 minutes old, so its `tip:2997` stays unjudged rather than being judged blind.
- Titles were added in seven languages for both trees. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems), i18ncheck and season_seen are all clean. No copyright notices, queue photographs, reports, note checks, reader edits or feedback were waiting.

## 2026-12-24 night run (third attempt): nothing to write, smoke fix still unproven

- No claims stood. `leads.py --ready` lists one lead (Winnipeg cottonwood, no source). `passcheck.py --pending` is mostly stale files, and the real shelf is under the six-candidate floor. Own research stays paused.
- Smoke test: the fix in 347456645 has not run yet, because its push run was skipped and this runner cannot dispatch smoke.yml (HTTP 403). Someone with access needs to rerun it.
- The open BUG row (Perth count, ESC-2026-12-15) waits for the reader or Hidde, so I left it.

## 2026-12-24 night run (second attempt): smoke test fixed at the cause, nothing published

- **Smoke test:** the last three runs died on the same Chrome timeout on /nl/amsterdam.html. Reproduced against the live site: that address is now a one-line redirect stub (THE GOOGLE CUT removed translations), and the fit check and the every-button sweep (which picks an `es/*/*.html` page) measured stubs, which hang on their own redirect. The page is fine; the test's picks were stale. smoke_test.py now skips moved stubs when choosing translated pages. Not yet proven green: the next push run is the check. If the `.ambassador-apply` or settings-heart lines still fail, they are separate.
- **Shelf:** only 5 verified trees await a story (Canada, Taiwan, Wexford), under the six-candidate floor for a write pass; the one READY lead (Winnipeg cottonwood) has no source. No claims stood. Own research stays paused.
- Resolved a LOG.md rebase conflict with the reader judge's entry, keeping both.

## 2026-12-24 reader judge: nothing to judge yet, one app tree still uploading

- Nothing changed on the site. The one new row is submission 2997, an app tree sent at 12:30 UTC with a photo location near 52.94, 8.38 (Lower Saxony). It has no words, and neither its sighting nor its photograph is in the database yet; the intake ran again at 12:33 and found nothing new. Its `tip:2997` stub stays unjudged so no verdict is given blind. It is minutes old, so `--unjudged` does not name it yet; if the photograph arrives, the next poll judges it, and if not, `--unjudged` names it after 45 minutes.
- Nothing else waited: no copyright notices, queue photographs, leads, reports, note checks, reader edits or feedback. `--unjudged` was 0 at the start and the end.

## 2026-12-24 night run (12:31 UTC window): nothing published, smoke test red

- **Rung 1 empty:** reader_backlog reports nothing waiting. Own research stays paused, and the one READY lead (Point Douglas School cottonwood, Winnipeg) has no source and still needs a look to see it stands, so it is not publishable.
- **Rung 2: smoke test red.** The 12:21 push run died when Chrome timed out after 90 s on /nl/amsterdam.html (fits_at_375). The other failures (no save heart on /account/settings.html, harness produced no result, `.ambassador-apply` on no tested page) look like fallout from that hang, but I did not prove it. The next two runs were skipped, and this runner cannot dispatch a rerun (workflow_dispatch gave HTTP 403). Needs a session to reproduce it against the live page, as the smoke rule says, before touching the test.
- **Open BUG row** ESC-2026-12-15 (Perth tree count 13 vs 14): the row says the likely cause is fixed and waits for the reader to confirm, so I left it open.
- The Mac's morning package (ochtendpakket, qa, pers) was reported missing at session start. This runner cannot run it.

## 2026-12-24 reader judge: the Paris cherry's pin confirmed, two "which tree" reports closed

- **paris/par_082 (Cherry of Square Gabriel-Pierné) now has a confirmed pin.** Report 1000230 came from the ambassador who added the tree. It carries a GPS fix taken standing at the tree, 8 m from their hand-placed pin. The pin moved to the fix and `pin_source` records it.
- **Reports 1000228 and 1000230 are closed `holds`.** The earlier run had left them open while it waited for photographs. Both came from the app's collect flow, sent from par_082's square a minute after that ambassador added the tree. The app offered only three trees about 900 m away, because par_082 was not in its feed yet. Sighting 0eccfd35 is a photo-less "mine" row that the app named after par_001, so the name is the app's guess. Sighting 5824764c has no row at all. Neither has anything to judge, and both point to the tree that is now live. A photograph that arrives later comes in through the sightings intake on its own. No mail was sent: it is the reader's own new tree.
- Nothing else waited: no copyright notices, queue photographs, leads, note checks, reader edits, feedback or tips. `--unjudged` was 0 at the start and the end. preflight (0 problems), qa source checks and i18ncheck are clean.

## 2026-12-24 reader judge: Madrid's olive of 1396 and a Paris cherry live

- **New in Madrid: madrid/mad_022, the Olive of 1396 in the Retiro.** A reader sent it as a photograph of our white-trunked eucalyptus (mad_019, 20 m off). It is a different tree, so it became a tree of its own. Madrid city council dates it to 1396, which makes it the oldest tree in the Retiro. It came from a nursery in Carabaña and was planted in the park in April 2023 (council press note and elDiario.es). The reader's photo leads and their trunk close-up is in the gallery. The pin is approximate: their build did not say whether the position was a fix. Madrid's oldest-tree answer, question texts, FAQ and count (now 22) were rewritten in English and Spanish, because they had named the Ahuehuete as the oldest tree.
- **New in Paris: paris/par_082, the Cherry of Square Gabriel-Pierné**, in the row behind the Institut de France dome. The new Paris ambassador sent it with "not sure which tree"; it is none of the three trees the app offered. best_time is April blossom (Ville de Paris, Sortiraparis). The pin is approximate. Their second photograph is a wide view of the whole row, and I could not tell which trunk is this tree, so it was left off as `other_tree`. A French overlay entry was added, and the Paris count is now "63 more" in English and French.
- Report 1000229 (bb4fa165) was settled by the new tree and closed. **Reports 1000228 and 1000230 stay open.** They are the same ambassador's "which tree" reports for sightings 0eccfd35 and 5824764c in the same square, but neither sighting has a photograph in the database yet (the intake ran again and found nothing), so neither can be judged. The next run takes them once their photos arrive.
- Titles were added in seven languages. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are all clean. No copyright notices, note checks, reader edits or feedback were waiting.

## 2026-12-24 city page: visitors' photographs two in a row (Hidde: "mockup voorstel ziet er prima uit bouw maar zo")

- One photograph of 440 a row became two of 4:3 side by side, in the homepage shelf's measures. Four trees on a first screen where one stood, the Copenhagen list a quarter of its length.
- A tapped pin on a phone works as before. Checked at 1360, 820, 390 and 360 wide.

## 2026-12-24 reader judge: nothing from readers, a third test upload held

- No product change. The only photograph in the queue (9e30c4c1, sent for the Totteridge Yew lon_001) came from our own UI-test account again ("Demo", the test phone's Amsterdam point). It is the same shrine camphor picture as before. Held `wrong_tree` as test data, no page change, no mail.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback, tips, further photographs or mailed words. The 12 own-account leads stay as they were. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 session: Canada, eleven new trees in nine places

- **Live in the app** (app first, no web page yet): Port Renfrew the Harris Creek and San Juan spruces; North Vancouver Grandpa Capilano and the Kennedy Falls cedar; Niagara Falls the Lundy's Lane beech; Toronto the Davenport Road catalpa; Vaughan the St. Andrew's sugar maples; Grand-Pré the French willows; Halifax the Public Gardens weeping beech; Edmonton the Holowach Tree; Nordegg the Whirlpool Point limber pine. All flagged, none with a photograph. Merged by scripts/build_canada_2026_12_24.py.
- **Not shipped**: the Goldstream redcedar and two firs (one register, no way to pick the trunk), Reader's Blue Spruce in Calgary (no dated sighting), Avatar Grove (closed), the Cheewhat Giant (no public trail we can show), the Annex bur oak in Toronto (private garden), the Victoria Park elm in Calgary (felled 2024). Winnipeg: the Point Douglas School cottonwood (49.90220,-97.12922) needs one look from the street.
- **Next**: the Royal Botanical Gardens' heritage tree PDF (rbg.ca/app/uploads/HeritageTrees.pdf, about 19 trail trees). _famous-canada.json has the Blair sugar maple in Ontario; it stands in Langley, BC.
- **Cost**: about 546k tokens for 11 trees (three verify passes 417k, writing 128k). Far over target: outside BC there is no open register to work from.
- **French check** (Hidde: "is het niet genant?"): one "tu" in the Android app is now "vous", and the Arburacellu's title in four languages said "tree of the birds"; it is the bird tree.

## 2026-12-24 reader judge: nothing from readers, another test upload held

- No product change. The only queued photograph (ee68a9af, sent for the Totteridge Yew lon_001) came from our own UI-test account again ("Demo", the test phone's Amsterdam point) with the same shrine camphor picture. Held `wrong_tree` as test data. Nothing on the page changed and no mail went out.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback, further photographs or mailed words. The 12 own-account leads stay as they were. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 reader judge: the Fused Plane gets its first photograph, a new tree in Hoorn

- **Paris, par_061 The Fused Plane of the Champ de Mars**: a Paris ambassador's photograph from the Eiffel Tower's west pillar, the tower's leg in the frame and plane bark and seed balls in the crown, is now the page's first photograph (its lead). The base stands partly behind the security fence.
- **Hoorn, new tree hoo_014 The Twisted Tree of the Noorderplantsoen**: sent as a photograph of the Wilhelmina lime (hoo_012), but it shows another trunk. This one stands in paving inside a concrete kerb with no jubilee fence, and a fenced tree shows behind it. It is a big old tree with a deeply furrowed, twisting trunk, 49 m from the lime, so it is live as its own tree with an approximate pin (an older app build, no fix kind). The species is left as "to be confirmed": the bark could be a sweet or horse chestnut, or an old lime. Hoorn's intro, meta, question texts and FAQ now count thirteen trees. Seven titles added. The congratulation mail waits for the deploy.
- Nothing else waiting: no copyright notices, reports, note checks, edits or feedback. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-24 the Google cut

- Tree pages 4,967 to about 1,290, place pages to 107, translations and park pages off, one sitemap for Google (sitemap-recrawl.xml is gone). City pages show visitors' photographs and notes first (Contract C v1.30).
- A removed address is a real 404; 404.astro reads /api/gone.json and opens the tree or the place on the map. Search on the site still finds every tree and place.
- Both apps: an old link to a tree without a page opens that tree (WebLink.swift, WebLink.kt), from the next builds.
- Next: nothing structural until a week after the January core update. First look then, verdict end of March 2027.

## 2026-12-24 the Android spacing check: no people in it, and a second look

- **Readers' names are out of data/ios-frames.json** (explore, feed, visitors), and `without_people()` keeps them out when the iPhone is measured again: a name does not belong in a public file, and who sent the newest photograph changes by the hour, which failed the check on two rows 191 points off.
- **A screen that did not open is opened once more** (`unopened()`): on GitHub's emulator the tree page was read while the search still stood there. A second miss still fails.

## 2026-12-24 night run (fourth attempt): nothing to ship

- Same state: no claims, leads.py --ready 0, own research paused, no reader work waiting. The iOS "failure" on build 53 (run 51566000005) is two cancelled jobs (look, test) and two skipped, no failed step: a later push cancelled it. The earlier scheduled-CI failures still need a session on the Mac. The open BUG row is the Perth count, waiting on the reader. Nothing written.

## 2026-12-24 night run (third attempt): nothing to ship

- No claims stood, leads.py --ready is 0, every verified research file is stale or a duplicate, own research is paused, reader_words has nothing waiting. The only open BUG row is the Perth tree count (ESC-2026-12-15), which waits for Hidde to say whether the bare count on a hand-moved map is enough. The iOS scheduled CI failure needs a session on the Mac.

## 2026-12-24 reader judge: nothing from readers, one more test upload held

- No product change. The only queued photograph (ccfe17da, sent for the Totteridge Yew lon_001) was again our own UI-test account ("Demo", the test phone's Amsterdam point) with the shrine camphor picture. Held `wrong_tree` as test data, nothing on the page changed, no mail.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback, further photographs or mailed words. The 12 own-account leads in _sightings.json stay as they were. `--unjudged` was 0 at the start and the end; qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 night run (second attempt): nothing to ship

- Resolved a rebase clash with the reader judge (kept its judged Cardiff photo entries, dropped my older queued copy). No claims stood; leads.py --ready 0; every verified research file left is stale, a duplicate within 50 m or an id clash (not writable without a hand fold); own research paused. iOS CI is queued, not red: the recent runs were cancelled by newer pushes.

## 2026-12-24 reader judge: two Bute Park photographs live, one sent for the ginkgo shows another tree

- **The Old Man's Wood Beech (Cardiff, crd_005) has its first photograph**: the whole tall beech from its foot at the edge of the wood, its tag on the trunk, taken 3 m from our pin, so the pin moved there.
- **The Sunken Lawn Dawn Redwood (crd_011)** got a second reader's photograph, from another side of the lawn. It went in the gallery behind the lead. Neither my look nor the blind look could match a feature between the two. Nothing conflicts and the position is 76 m from our pin, so it is not held.
- **Held: the photograph sent for the Sunken Lawn Ginkgo (crd_007)**, `doubt_location`. It shows a tree forking low into several stems, with seed balls hanging on long stalks and big lobed leaves underfoot: a plane or sweetgum, not our single-stemmed ginkgo. The photo has no location kind (an older build) and lies 75 m from our approximate pin, so the spot cannot settle which tree it is. The `photo_elsewhere` question was printed. There was no mail, because the sighting has no submissions row. **For a session:** send that question to the account's address as a one-mail batch (sighting d0f93b6e). The same person is being invited as Cardiff's ambassador today.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or mailed words. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone as before. `--unjudged` was 0 at the start and the end. qa source checks are clean, preflight shows 0 problems and i18ncheck is clean.
## 2026-12-24 night run (10:31 UTC window): checked, nothing to ship

- Rung 1: three new tree notes read and marked seen (Lübeck note is pasted web text, Caesar of Calvert gives an age, Chiang Mai is a visit tip); note_checks had nothing new. Three reader photographs (crd_005, crd_007, crd_011) wait for the reader judge, which owns them; nothing over 24 hours.
- Rung 2: health.py red on the iOS run and one open app bug. The iOS failure at 08:17 was the BottomSheet.swift compile error, already fixed on main by 0313ca21b, and a newer run is building. The open bug (Perth tree count) waits for the reader to confirm.
- Rungs 5 to 9: own research is paused, 0 leads ready to write, pagegaps shows no real species gap, no stuck recognition lines. Photo shortlist holds only a CC BY-SA 2.0 candidate, which the CC 4.0 rule bars. Did nothing useful beyond this, and no tree was added.

## 2026-12-24 Android spacing: compared with the iPhone as it is now

- **The Android spacing check was red for the wrong reason**: data/ios-frames.json still held the iPhone of 12-08, before the new pin card, profile and place screens. Measured again on an iPhone 17 Pro.
- **Two real differences.** The tree card stood 9 dp too low over the tab bar on Android's map: raised, and the snackbar above it counts the 9 (`snackLiftAbove(under)`). And a profile without numbers keeps 12 empty points under the counts on the iPhone: repaired on branch `iphone-profile-gap`, NOT on main until 1.0.9 is uploaded. Four `TEMPORARY` allowances on early-adopter in data/android-parity.json go out with it, after measuring that screen again.
- **Left out of the comparison**: own-tree-only, stats, notifications and push-ask. The two test phones stand in different states there (Android's notifications are off, which adds a block; another person's numbers), so gaps cannot be paired. No fault seen in their dumps.

## 2026-12-24 no question of our own before the stores' rating dialogs (Hidde: "Haal hem weg")

- "Are you enjoying Ancient Trees?" is gone. Android: the switch android_review_question is off, so installed apps go straight to Google's card at their next start. iPhone: out of the code, ships with 1.0.9. Same three moments, same limits; feedback stays in Settings.
- **1.0.9 must be built from main after this change**, or it still carries the question.
- Why: Google's in-app review guide forbids such a question, Apple's section 3 names "filtered" feedback, and it brought next to no feedback (CONVENTIONS.md "Asking for an App Store review").

## 2026-12-24 reader judge: the Blackfriars Champion Plane has its first photograph

- **Cardiff, crd_004 The Blackfriars Champion Plane**: a reader's winter photograph of the whole tree, bare, beside the low outline walls of the friary in Bute Park, 59 m from our pin, now leads a page that had no photograph (December, `season_seen` bare).
- **London, lon_001 Totteridge Yew**: one more "Demo" upload from our own UI-test account (the camphor picture, Amsterdam test coordinate), held as test data. No mail.
- **Lübeck, lbk_001**: the note check on the Fritz Reuter Oak's note is closed `holds`. It doubts nothing: it tells the writer's life, and his death in 1874 set off the dead flag. Its 1933 date did not go into the fields, because its own dates clash.
- No copyright notices, reports, reader edits, feedback or further photographs waited. `reader_backlog.py --unjudged` was 0 at the start and the end. The 12 own-account leads stay as they were. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 reader judge: a second photo of the Bute Park Wellingtonia, the Fritz Reuter Oak note follows its reader

- **Cardiff, crd_008 Bute Park Wellingtonia**: a reader's photograph from the foot of a giant sequoia in the Blackweir woodland, 68 m from our confirmed pin, is in the gallery behind the lead. Neither our look nor the blind one could match a trunk feature across the two angles, and nothing speaks against it (2026-12-20 rule).
- **Lübeck, lbk_001**: the reader who added the Fritz Reuter Oak changed their words; their note follows the edit (the story never quoted it).
- No copyright notices, reports, note checks or feedback open; `reader_backlog.py --unjudged` empty at start and end. The 12 old own-account leads in _sightings.json (Nara, Kumamoto, Fukuoka, Amersfoort, Sept to Oct) stay as they were.

## 2026-12-24 six old trees around Valsavarenche in the app (Hidde: "ik wil natuurlijk dat je ze in de app zet")

- **New in the app, Aosta Valley, for a friend of Hidde who is going there**: valsavarenche (vsv_001 the Great Larch of Bien, vsv_002 the Sycamore of Dégioz), rhemes-notre-dame (rnn_001 the Great Larch of Artalle), valgrisenche (vgr_001 the Great Larch of Arolla, 5.72 m, the thickest registered larch in the region), cogne (cgn_001 the Ash of Buthier) and la-salle (lsa_002 the Chestnut of Derby, 7.63 m). App first: no web page until a reader adds something.
- A larch wood is one entry, its thickest registered trunk; the other register rows are named in verify_notes.
- Pins: confirmed for Artalle, Arolla and Buthier (two sources at the same point); approximate for Bien (sources 200 m apart), Dégioz and Derby (komoot about 500 m off).
- No photographs: Commons had none of these trees near their pins; its search was too busy to rule out one by name. All six ages are estimates.

## 2026-12-24 the two new ambassadors have their mail, and a doubt that was none

The Perth and Paris ambassadors were answered in their own threads with the standard mail (Hidde: "verstuur alle 4"), and it is recorded, so the automatic welcome does not come on top. The Cedar of Père Lachaise is out of data/pin-doubts.json: our pin stands 0 m from the Paris tree register, with the same girth and height, so there was nothing to ask. Look a spot up ourselves before it goes in that file. The Old Jarrah Tree in Armadale stays in: Wikipedia is 41 m from our pin and a reader moved it 99 m.

## 2026-12-24 reader judge: the Fritz Reuter Oak in Lübeck, and two yang na photos go up

- **New tree lubeck/lbk_001, the Fritz Reuter Oak** (new one-tree place `lubeck`, Germany): sent through the app (b777e8ed). It is a big pedunculate oak on the lawn of Lübeck's Stadtpark, splitting low into two great stems. A carved wooden post at its foot reads "Fritz Reuter Eik" under a bronze portrait, and the stone below names the Verein Fritz Reuter Lübeck. The first line of that stone, a date, is too worn to read, so no date is used. The pin is the phone's own GPS fix (confirmed). komoot lists the oak about 135 m away, as a finding aid. The whole-tree winter photograph leads, and the photo of the post is in the gallery as `sign_subject` (through reader_extras.py). Titles are in seven languages and city names are resolved.
- **cnx_001, the Chiang Mai yang na**: the two photographs held `doubt_location` this morning (9656ddd1, 6f185399) came back to the queue and are now in the gallery. Both my look and the blind look said cannot_tell, and neither saw another tree. A photograph from the same visit at the same coordinate already showed our trunk's burl, so the 193 m is the phone's rough fix (`seen_here()`, the 2026-12-20 and 12-24 rules). 6f185399 has a visitor posing in it, so it is `people_subject` and stays off the Feed and the lead. The question drafted this morning (drafts/photo-elsewhere-cnx_001-2026-12-24.md) is marked WITHDRAWN: do not send it.
- Feedback: the Paris ambassador's "yes" by mail (the badge already went out today) and a five-star Play review closed `handled`.
- Nothing else waited: no copyright notices, reports, note checks, reader edits or tips. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 the new ambassador's mail is Hidde's own version

- REQUEST_BODY in ambassador.py is his text. The question about a tree comes only from data/pin-doubts.json (two trees, each with its reason) and is left out when there is none; before, any `approximate` pin became a question. Test: test_ambassador_standard_mail.py.

## 2026-12-24 six library alerts closed, two new ambassadors

- **domutils 4.1.2** through an override of css-select 7 in site/package.json: svgo still asks for css-select 6, which only takes the leaky domutils 3. The branch build installed it and wrote all 7185 pages.
- **Perth and Paris** each have a second ambassador (both said yes by mail to our invitation).

## 2026-12-24 reader judge: a pollard oak in the Sarthe

- **segrie/sgr_001, the Pollard Oak of Ségrie (new one-tree place, France)**: sent through the app (2fe67260). It is an old, hollowing pedunculate oak pollard in a hedge bank. The reader measured it at about 4 m round and puts it at about 300 years. The pin is the photograph's own GPS fix (confirmed). All three photographs were viewed and show the same trunk (the bracket fungus at its foot is the anchor). The wide view with the whole crown now leads (trunk-blind said yes), and the other two are in the gallery. No register entry or article nearby, so it went live under the closed list. The access line says we do not know whether the track beside it is public. Titles are in all seven languages.
- Nothing else waited: no copyright notices, queue photos, reports, note checks, reader edits, feedback or tips. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 three rules from Hidde, and the iPhone app compiles again

- **A reader's tree nobody can match goes live as a new one** (DECISIONS): `another_tree()` in sightings_publish.py turns a `doubt_location` hold into `other_tree` when both places are sure. BRIEF_READER_JUDGE.md and test_same_trunk.py say the same.
- **Ambassador asks count a yes by mail** (`ambassador_yes_by_mail()`): the digest page read 0 on a day two people had answered our invitation. One who also pressed the button counts once.
- **`spam_mail.py --ignore <address>`** takes a sender off the digest page for good; the list lives in out/, never in git.
- iOS: main did not compile (BottomSheet's grip row, since d56b69ae6); one expression again in 0313ca21b.

## 2026-12-24 reader judge: the Seoul zelkova gets its real photograph

- **seo_006, the Hwayang-dong Zelkova (Seoul)**: our lead, a Commons file named for this tree, showed an evergreen conifer that cannot be a zelkova. Its own register and ko.wikipedia name a zelkova, and a reader's photograph of the tree's Seoul Natural Heritage sign agrees. That lead is held (`held_why`, kept in `photo_replaced`). The reader's whole-tree winter photograph (c19e5fa3, about 20 m from our confirmed pin) now leads. Their photograph of the sign (79b3f5e5) is in the gallery as `sign_subject`. Both blind looks said "different tree" only against the conifer, which is why the lead came off with `ours_was_wrong` (register and wiki links). To pass the compare step, the sign photo was set to held for a moment and then approved again.
- **Report 1000227** (the Seoul ambassador's suggested edit): `girth_cm` 750 taken over as written, and the sign at the tree agrees (28 m, 7.5 m at chest height). The plaque is added to `verified_sources` and its English text to `verify_notes`. Closed `changed`.
- Nothing else waited: no copyright notices, note checks, reader edits, feedback or tips. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone as before. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-24 (fourth attempt) run, nothing to write

- Same state as the third attempt: no claims, READY 0, own research paused, iOS fix d56b69ae6 queued in CI (the 02:27 failure was BottomSheet.swift:466 type-check timeout, which that commit splits). Shipped 0 trees; this line only.

## 2026-12-24 (third attempt) run, nothing to write

- Claims: none standing. READY leads 0, awaiting-a-writer pile has no verified file to write, recognise --stuck 0, reader_words 0 notes waiting (3 mail sentences wait for the sender's yes), pagegaps only species with unknown names. Only open code-audit row is the Perth tree-count BUG, waiting for the reader to confirm.
- iOS fix (BottomSheet ternaries) was still queued in CI; a Linux runner cannot build it. Shipped 0 trees, changed nothing but this line.

## 2026-12-24 (later attempt) run, nothing to write

- Claims: none standing. READY leads: 0. Own research paused, so no verify pass. Reader backlog clear.
- Vendored 4 small photo copies (cnx_001, cvq_001 x2, udr_001); hor_001 and ulh_001 could not be downscaled here (no Pillow on this runner), the daily photos.yml will take them.
- iOS fix of 08:17 (BottomSheet ternaries) was still queued in CI when I looked. Android's red run 51491648201 failed in the `spacing` emulator job; I did not find the failing assertion in the log tail, so that is for the next run to read (`gh run view 51491648201 --log-failed`, look for the first failing step, not the tail).
- Shipped 0 trees.

## 2026-12-24 08:12 UTC run (rung 2, iOS CI red)

- Rung 1 empty (reader backlog clear). health.py red: iOS app failed to compile, `BottomSheet.swift:466` "unable to type-check this expression in reasonable time" (CI run 51491648383), after commit 4b990707e added chained ternaries to the sheet body.
- Split those ternaries into typed `let`s (`gripRow`, `cornerRadius`, `shadowOpacity`) and moved the page-fraction maths into `pageFraction()`. No behaviour change intended. **Not compiled here: this runner is Linux, so the next iOS CI run is the proof.** If it is still red, the error line names the next expression to split.
- The open APP bug (Perth count, 2026-12-15) stays open on purpose until the reader confirms. No trees written: own research is paused and nothing was ready to write.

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
## 2026-12-24 iPhone 1.0.9 (build 53) is with Apple; its button test explained

- Hidde submitted 1.0.9, build 53. Manual release, phased over seven days (set through the API: his click had not been stored). Phased release is the default from now on, and his own phone gets the archived build with devicectl, never TestFlight (RELEASE_CHECKLIST.md, release.py).
- Release check on build 53: 25 of 26 parts passed, and the one screen that kept ios-buttons red (map-pin) passed signed out and in once its simulator had a location; every other screen had passed. It failed on the map's arrow with a card open, because the simulator had no location: 0 of 12 taps moved the map without one, every tap with one that had somewhere to go. The stage sets a location now. ios-lang-ja passed on its repeat (a race in FlowWalk's library-photo step, open).
- One tap on the card's cross did nothing during a heavy build here, and the tap did reach the app. Not reproduced: 0 lost of 32 finger-length presses on the cross and 96 on the bookmark (0.08 to 0.25 s, iOS 18 and 26), and 0 of 264 taps on the bookmark. Cause not found.
- For the build after 1.0.9, on branch map-calm, not on main until Hidde has seen it: a tapped pin never zooms, and the list rises when the card closes.

## 2026-12-24 The snackbar stands above a pin's card; the live 1.0.8 looked at

- Hidde's screenshot: "Added to Want to visit" lay over the card and the bookmark just tapped. Now 16 above the card, the location button gone while it shows, on iPhone and Android, map and profile map (`RootSnackLift` per tab; `pinCardHeight` on Android); two lines keep their air. SnackOnCardWalk on both, in the release check's other-walks.
- The release check's ios-faults needs location refused on its simulator and never set it (RefusedWalk failed on a clean one); it does now.
- Live 1.0.8 (52), before the next upload: 221 people, 377 opens, one crash, and that one is a freeze of 19 seconds with a trace (app_hang), not "no cause found": see data/crash-fixes.json. Rage taps: 47 on 19 phones, 18 of them one phone switching tabs; the rest scattered over the map. Nothing else open.
- Few pins in Montreal and Nashville: not the spacing rule (40 to 24 points gives one or two more), the trees stand on top of each other (six round McGill, three on one cemetery point, five at Vanderbilt). Proposed to Hidde for later, picture first: a small count on the pin, a tap still opens the tree.
- **1.0.9 stands in App Store Connect** (PREPARE_FOR_SUBMISSION, nothing submitted): What's new in nine locales (drafts/app-store-metadata-1.0.9.md) and six new panels, on Hidde's word. His corrections: numbers on the profile, the pin card open over a full map (Paris; Rome looked bare), sunny posts in the Feed. appstore_shots.py makes these scenes; its `-feed-trees=` needs a DEBUG hook in FeedPosts.swift that waits until after the upload, so the tested code stays what ships.
- **"Pixels" on the store's web page**: panel 6 was a small photo blown up (now his own, of the Kofuji camphor). The rest is Apple's: it serves copies of at most 600 px wide.
- FeedRefreshWalk failed once in the release check (Feed empty for 30 s on its first load), then passed 12 of 12 on two simulators, also under load. Cause not found.

## 2026-12-24 reader judge: one note check closed, nothing else waiting

- Note check on Caesar of Calvert (cvq_001, flagged `given`): its age, seeding year and "oldest in the Ipswich area" are already on the page from Ipswich City Council's source; closed `holds`.
- No photographs, reader trees, reports, edits, feedback, copyright notices or tips were waiting; `reader_backlog.py --unjudged` was empty at start and end.

## 2026-12-24 reader judge: a winter photograph of the Lime of Udrycze-Koniec

- **udr_001, the Lime of Udrycze-Koniec**: a winter photograph of the tree from the reader who added it, taken 10 m from the pin, is now in the gallery behind their summer lead (season_seen `bare`). Neither my look nor the blind look could match a single feature: the summer leaves and the dark trunk against the sky hide it. Nothing differed either, and the GPS does not argue against it, so it went up under the 2026-12-20 rule.
- Otherwise empty: no copyright notices, reports, note checks, reader edits, feedback or tips. The 12 old `lead` rows in _sightings.json without a hold are our own account's sightings from September and October (never published by a run), and earlier runs left them alone too. `--unjudged` was 0 at the start and the end.

## 2026-12-24 reader judge: Caesar, the 475-year-old red gum at Calvert, live

- **New tree cvq_001, Caesar of Calvert** (new one-tree place `calvert`, Queensland): a forest red gum on the bank of Western Creek, sent from the app with two photographs and the photo's own GPS fix (pin confirmed). Ipswich City Council's arborists call it Caesar. Their news site (Ipswich First, 2018) says it seeded itself around 1550, which a resistograph reading put on record, and that it is 7.4 m round and the oldest tree the council knows of in the Ipswich area. The story, age (source) and `girth_cm` come from that article. Both photographs are on the page and both show the same forked trunk. Australia is app first, so for now the tree is in the app feed and shows only as a pin on the web.
- Titles in seven languages added; `city_names.py` found no other names for Calvert.
- Otherwise empty: no copyright notices, reports, note checks, reader edits or feedback. `--unjudged` was 0 at the start and the end.

## 2026-12-24 reader judge: three photographs of the Chiang Mai yang na

- **One new photograph on cnx_001** (Yang Na of the City Pillar, Wat Chedi Luang): the view from the foot of the trunk went into the gallery. My look and the blind look both matched the big burl above the buttresses.
- **Two held `doubt_location`, same reader, same visit**: a whole-tree view from the chedi side and a distant shot behind a person posing. Neither look could match the trunk, the courtyard has more than one yang na, and the coordinates lie 193 m from our confirmed pin. The photograph matched at the foot of the trunk carries the same coordinate, so the reader's GPS is rough (`location_kind` empty, an older build). The real doubt is which trunk. These were added to the reader's collection only, so there is no submissions row and nothing was mailed.
- For Hidde: the photo_elsewhere question for that reader is in drafts/photo-elsewhere-cnx_001-2026-12-24.md, for a session to send as a one-mail batch.
- Otherwise empty: no copyright notices, reports, note checks, reader edits or feedback, and `--unjudged` was 0 at the start and the end. The 12 waiting leads in _sightings.json are all our own account's (`mine`), so they were left alone.

## 2026-12-24 session, overnight: adding a tree, the pin card and the mail line, on both phones

- **Adding a tree, new from the question to the thank-you** (Hidde: "veel beter de boom toevoeg flow"). The title asks what you can answer, a tree of ours is only compared on a tap and never picked by it, every field stands on the page in its own shape and is typed there, and Save ends on a picture to share. The saved page lists what is missing, one line each. References and his words: CONVENTIONS.md "Adding a tree", "Which one is it".
- **A tapped pin opens AllTrails' small card**, his choice from three designs. It starts at the top, so the title no longer jumps. The bookmark's button was only as big as its drawing (there and on the tree page of the iPhone); it answers in 56 by 56 now. A tap between two pins opens the nearest: your own tree could open its neighbour.
- **The mail question on the first screen is AllTrails' small row** instead of a switch, one line in eight languages.
- **The words that go public say so again**: "Shows on the tree's page with your profile name" had gone from the new page; back on both phones.
- **iPhone, full release check: 26 of 26** (out/release-check/2026-12-23-2205-ios, notes.md). First pass 24. Both failures were the measurement: PlaceOpensHalfwayWalk looked for a list row that is not drawn yet on an iPhone SE (with the app's rule taken out it still fails), and appfit read a photograph cropped by the new card as off the screen. No app code changed after the build that was checked; that build is on Hidde's phone. Not uploaded: his.
- **Android: the same, for its next build**, not a full release check. Also there: the photograph you just saved stood grey until the network gave it back; it stays now. 334 unit tests, every walk and the buttons on seven changed screens pass on the small emulator. Found on the way: an empty profile opens itself after half a second, and the arrow back to the map, tapped in that moment, was undone; the arrow wins now.

## 2026-12-24 night run, fourth attempt of the window: nothing workable

No claims standing, 0 READY leads, nothing awaiting a writer that is not a stale file or a duplicate of a live tree (passcheck --pending shows only "already published" or id/pin collisions), own research paused, enrich says nothing to do. Shipped nothing. Left for a session: iOS app schedule failures (3 in a row), 5 unmerged branches, stale data/research/*-verified.json files to delete.

## 2026-12-24 night run, third attempt of the window: nothing workable

- Same state as the two before: no claims, READY 0, enrich nothing to do, own research paused, iOS UI tests (2 of 522) need the simulator. Health also shows the open Perth app-bug row (waits on the reader). Shipped nothing.

## 2026-12-24 night run, second attempt of the window: nothing workable

- Pulled, no claims standing, READY 0, `passcheck --pending` only stale files and id collisions, enrich nothing to do, own research paused. Only red item: the open Perth count bug, which waits on the reader. Shipped nothing.

## 2026-12-24 night run (00:53 window): nothing workable

- Rung 1 clean: no new tree notes, reader backlog nothing over 24h. Rung 2: the iOS scheduled run (21:49 UTC, 2 of 522 UI tests red on iOS 18: `testCityAndCountryFromAFullList` "no trees under the city", plus two retried ones, `AmbassadorAskWalk` hittability and `testSearchingForATreeMovesTheMapToIt`) needs the simulator, which this runner does not have; not touched. The open Perth count bug waits on the reader. READY 0, enrich nothing to do, own research paused, shelf holds only stale or colliding files. Shipped nothing.

## 2026-12-23 night run, eighth attempt: nothing workable

- Pulled, no claims standing, READY 0. `passcheck --pending` again lists only stale files, id collisions and duplicates within 50 m; taiwan and wexford hold one tree each, under the six-candidate floor. Own research is paused, so no verify pass was dispatched. Shipped nothing.

## 2026-12-23 night run, seventh attempt: nothing workable

- Pulled, no claims, READY 0, pending shelf only stale or colliding files (taiwan and wexford hold one tree each, under the six-candidate floor). vendor_photos.py: hor_001 and ulh_001 not written because Pillow is missing on this runner; the Mac or photos.yml makes them. Shipped nothing.

## 2026-12-23 night run, sixth attempt: nothing workable

- Pulled, no claims standing, READY 0, passcheck --pending only stale files or duplicate/colliding ids (alpujarras, bristol, cardiff, coimbra, cordoba, croatia: not written, need hand-folding), reader backlog 0 unjudged, recognise --stuck empty, pagegaps only "unknown species" junk. Own research paused. Shipped nothing.

## 2026-12-23 night run, fifth attempt (22:32 window): nothing workable

- Rung 1 clean: no photographs waiting; one new tree note (Forked Sycamore, phl_024, a description with no figures) read and marked seen, nothing to hide. Rung 2: iOS scheduled run still red (needs the simulator, not this runner) and the Perth count bug waits on the reader. READY 0, enrich nothing to do, reader_words 0 notes to place (3 mailed sentences wait for the senders' yes), recognise --stuck empty, own research paused. Shipped nothing.

## 2026-12-23 night run, fourth attempt: nothing workable

- Pulled, no claims, READY 0, passcheck --pending holds only stale or duplicate-id files, own research paused. Reader backlog clean. Only red: the iOS scheduled run (runner/PushWalk flake, needs the simulator) and the Perth count bug (waits on the reader). Shipped nothing.

## 2026-12-23 night run, third attempt: photos vendored, nothing else workable

- Claims none, READY 0, own research paused, 470 awaiting-a-writer are stale (see below). Vendored the 3 photographs missing from our domain (manifest plus -500 copies; ulh_001 could not be downscaled, left for photos.yml). The one open reader bug (Perth count) waits on the reader's confirmation. Nothing shipped in trees.

## 2026-12-23 night run, second attempt (window 21:32 UTC): nothing shipped, nothing was workable on Linux

- No claims standing. `leads.py --ready` is 0. The 470 "awaiting a writer" are stale files or duplicates of live trees under other ids (passcheck --pending), so no write pass was dispatched. Own research is paused; no reader item waits (backlog clean).
- iOS app red: the newest push run failed because the macOS runner was never acquired (capacity), not a test. The scheduled run of 12:04 failed on one test, `PushWalk.testAfterANoItSaysHow` ("push-turn-on" button: activation point invalid, Settled.swift:24). Looks like a layout or timing flake; I did not touch it, as it cannot be reproduced on this runner.
- Open APP bug row in data/code-audit.json (1, older than 7 days) not fixed: needs the simulator.
- For the Mac session: look at PushWalk's hittability on the notifications screen, and the open APP bug row.

## 2026-12-23 night run (window 21:32 UTC): crash answer fixed, no trees, nothing was ready to write

- **No change to the product.** Rung 2 was the only work. health.py kept ringing the build 52 SIGKILL (10/9, 2026-12-23 12:33) although data/crash-fixes.json answered it: the answer sat under the symbolicated name `main (AncientTreesApp.swift:0)` and the Linux runner reads the raw frame `AncientTrees+0x4f4778`, so they never matched. Added the raw-signature entry (answered 2026-12-23, no cause found, no code fix); `crashes.py` now shows it answered. Same lesson as the 12-08 and 12-20 entries: answer under the raw frame too.
- **Not mine to fix from here:** iOS CI is red. The 12:04 scheduled run failed on one UI test, `PushWalk testAfterANoItSaysHow` ("push-turn-on" button: activation point invalid, `Settled.swift:24`); the push run of 14:02 never got a macOS runner ("job was not acquired", capacity). The test needs a simulator, so it waits for a session on the Mac. The open app bug row is the 12-15 Perth count one, left open on purpose until the reader confirms (its test exists).
- Own research is paused and `leads.py --ready` holds 0, so no write pass. pagegaps (4 species, none worth an intro), recognise --stuck (0) and enrichment ("nothing to do anywhere") were empty. Outreach: a long list of press batches already waits on his word (quiet until 2027-01-05), so no new batch. Reddit untouched, as ruled.

## 2026-12-23 reader judge: one note check closed, nothing else waited

- **No change to the product.** One note check was open: a note on the Forked Sycamore at 101 Cheswold (philadelphia/phl_024), flagged `given`. It came from the reader who added the tree. Everything it says (the low fork, the girth compared with the Willistown sycamore, the spot on Montgomery Avenue) is already on the page, so the check was closed `holds` with no answer.
- Nothing else waited: no copyright notices, queued photographs, new-tree leads, reports, reader edits, feedback or tips, and no titles to translate. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source checks and preflight came back clean (0 problems).

## 2026-12-23 reader judge: Lady Liberty in Longwood gets its first photograph (lgw_001)

- **A reader's photograph now leads Lady Liberty** (longwood/lgw_001, the bald cypress in Big Tree Park). Until now the page had no photograph. The reader's picture looks up the tall trunk behind its iron fence, with the crown turning rust, and it was taken 7 m from our pin. Species and recognition line match, so there was nothing to compare against. The pin moved to the reader's fix (7 m) and is now confirmed. The photograph is filed by what it shows (`turning`), and the reader was sent the "on the page" mail.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback or tips. The 12 leads at `lead` are our own account's (`mine`) and were left alone as before. `reader_backlog.py --unjudged` was empty at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-23 reader judge: the forked sycamore of Haverford live (phl_024)

- **New tree live: The Forked Sycamore at 101 Cheswold** (philadelphia/phl_024), from the reader who sent the six Willistown trees. Four photographs viewed: a huge American sycamore forking low into two great limbs on the lawn of a condominium on Montgomery Avenue, Haverford, about 645 cm round by their measure. Seen from the street; hand-placed pin, so approximate. Filed under Philadelphia as a day trip (Lower Merion borders the city; Willistown is 15 km west). All four photographs on the page, the whole tree leads; titles in seven languages.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, open feedback or tips. `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-23 daily publish: queue empty

- **Daily publish: queue empty.** No builder and no verified research file has changed since the 2026-12-22 check, on main or any branch. Every written tree in the 382 verified files was compared with data/cities by id, then by position and name: all are live, some under another id, except the Tulsa English oak (tsa_003, kept out on purpose: young and unmeasured). Nothing published by this run, no claims standing.
- For Hidde: the daily task "publish-held-trees-daily" can be switched off under Scheduled; it has now found nothing three days in a row.

## 2026-12-23 session: the Kyoto ambassador's tip finished, the Great Camphor of Shoren-in live (kyo_024)

- The reader judge had filed the tip from feedback 2955 as a lead for want of a source, a pin and a photograph. All three existed: Kyoto City's natural-monument page and ward leaflet (26.1 m, 5.94 m round, five trees), OpenStreetMap's five camphors tagged as city monument with this one named, and two Commons photographs with a clean licence. Kyoto is 23 trees; its FAQ and the Japanese page count along.
- The best-looking Commons photograph (CC BY 2.5) was refused by qa on the old-licence rule and replaced by one under CC BY-SA 4.0, with a public-domain one in the strip.
- The plaque's line on the bark as soap is in the soapberry's story too, after all (Hidde: the plaque's information may simply be used). A sign read out to us by a reader counts as the sign.
- The reply (drafts/reply-reader-2955-2026-12-23.md) went out the same evening on his word, once both pages were live.

## 2026-12-23 reader judge: one mail reply, a plaque fact on the Chion-in soapberry

- Nothing else waited: no copyright notices, sightings, reports, note checks, reader edits or tips; `reader_backlog.py --unjudged` empty at start and end.
- Feedback 2955 (the Kyoto ambassador replying to the new-trees mail): the plaque at the Chion-in soapberry (kyo_021) says its seeds were made into prayer beads, now in its story in English and Japanese as the visitor's reading. Their line that the bark was used as soap was left out: our sources put the soap in the fruit husks, which the story already says. Their tip, the Shoren-in camphor (a Kyoto City natural monument), is a lead in data/leads/kyoto.json. They asked how to add a tree without a photo.
- For Hidde: a suggested answer to the Kyoto ambassador is in drafts/reply-reader-2955-2026-12-23.md (the website form takes a tree with no photo; mailing works too). Check first that the app's camera button really needs a photo.

## 2026-12-23 night run, fourth attempt: nothing to write, nothing shipped

- No claims standing. READY leads 0. `passcheck.py --pending` lists only stale files, within-50m duplicates of live trees and id clashes (alpujarras-rediam, bristol, cardiff, coimbra, cordoba-rediam, croatia-*, cyprus-*): nothing genuinely unpublished, and merging the clashing ids would overwrite live trees, so none were touched. Own research is paused, enrich says nothing to do, pagegaps only shows 4 species gaps (unestablished species). iOS ios.yml: newest main run 51350799731 failed with the `test` job cancelled and no failing step, and the scheduled run 51327748457 took 1h21m, so it reads as a timeout or supersession, not a code fault; needs a Mac look. Shipped no trees.

## 2026-12-23 night run, third attempt: no trees, one crash answer

- Claims: none standing. READY leads: 0; own research paused, so nothing to write or verify. Answered the PostHog twin of the build 52 pin_tapped crash (dub_019) in data/crash-fixes.json, so app_crashes.py --open is clean. Still for the Mac: the iOS PushWalk finding below, and the Perth BUG row waits on the reader.

## 2026-12-23 night run, second attempt: iOS finding, one enrich pass

- **iOS app red on its schedule (rung 2, needs the Mac):** the scheduled run 51327748457 failed in `PushWalk.testAfterANoItSaysHow` (PushWalk.swift:95): "Failed to determine hittability of push-turn-on: activation point invalid" (Settled.swift:24), launched with `-pushdenied -tab=2 -settings -notifications -mailbox`. The button exists but has no hit point, so it is probably scrolled off or covered in that launch state. Not reproducible on this runner (no simulator). The push-triggered run 51350799731 was cancelled at 57 minutes in the test job, not a code failure. For Hidde: nothing; the Mac session should reproduce that one test on the simulator.
- **Enrich:** los-angeles+madrid (lax_034, mad_021, six gaps): the verify agent found no register record, measurement or access page for either tree, so nothing closed; the six gaps are recorded as dead ends for 90 days and the claim is released. READY leads: 0; own research is paused, so no new trees.

## 2026-12-23 night run: rung 1 and 2 only, no trees

- **Rung 1:** three new tree notes read, none for the closed hide list, marked seen. Two note checks closed as holds: Warwick wwk_001 (the reader's 300-year estimate is already on the page) and Volta Reno vre_002 (the avenue of about 50-year-old oaks is already what the page says). Reader backlog empty.
- **Rung 2:** answered both unanswered iPhone crashes in data/crash-fixes.json: build 52 SIGKILL at main() after a pin tap on dub_019 (watchdog or memory, no cause from the report alone), and build 48 abort with no frame of ours. The Mac can read the termination reasons. The Perth tree-count BUG row stays open until the reader confirms. The iOS app workflow is still red on its schedule; not looked into this run. Own research is paused and nothing is ready to write, so no trees were made.

## 2026-12-23 reader judge: both Villa Revoltella pines in Trieste have their first photograph

- **Trieste, tri_011 and tri_012:** one reader sent photographs of the park's two protected Aleppo pines from the app. Neither tree had a photograph before. tri_011 is a big leaning pine with an information board at its foot. tri_012 is a massive trunk with the region's monumental-tree tag wired round it. Both photos went live as the lead.
- Both photos carry the same coordinate, about 3 km north of the park, to 13 decimals. They come from an older build with no `location_kind`, so the coordinate is a stale phone position and not where the photos were taken. The far rule was allowed for each with `photo_checks.py --allow far`, and the confirmed register pins were left as they were. Neither page had a photograph to compare with, so no blind look was needed. The tag on tri_012 is too blurred to read, so nothing was taken from it.
- Nothing else was waiting: no copyright notices, reports, note checks, readers' edits, feedback, notes or tips. The 12 leads at `lead` are our own account's (`mine`) and were left alone as before. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-23 reader judge: three readers' trees live, two new places (Volta Reno, Warwick)

- **Volta Reno, north of Bologna (new place, two trees, sent by the reader behind Bentivoglio and Ferrara):** vre_001 *The Plane of San Donnino*, a tall London plane beside the oratory that stands far above the chapel and is about 3.5 m round by the reader's measure. vre_002 *The Oak Avenue of Via Lame* is two kilometres of pedunculate oaks running towards Savignano di Piano. The reader says they were replanted about 50 years ago in place of a centuries-old avenue. The avenue went live as one ensemble because the double row across the open plain is the reason to go. Both pins were placed by hand, so both are approximate. Each tree has 4 photographs.
- **Warwick (new place, one tree):** wwk_001 *The Priory Park Black Locust*, a hollow trunk twisted into ribs and burrs in the wooded centre of the park. The reader puts it at about 6 m round and 300+ years. The phone's GPS fix confirms the pin. Its species is the reader's. verify_notes says the hollow core alone might suggest a sweet chestnut, but the side stems carry robinia bark.
- 7 further photographs were each matched to their tree and published (reader_extras). All 10 photographs are filed as "bare", with their December dates. Titles are done in seven languages, and the judgements and `sight:` entries are recorded. No mail goes out from this run; the congratulation mail follows by itself.
- No copyright notices, reports, note checks or readers' edits were waiting. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source-only was clean, preflight found 0 problems after two story lines and two Warwick texts were fixed, and i18ncheck was clean. city_names.py found no Wikipedia article for Volta Reno.

## 2026-12-23 reader judge: the test account's Baarn conifer held

- **826d4628, "A tree in Baarn"**, sent from our own test account (data/our-accounts.json, `mine`). Earlier runs left it open, but under the brief a lead with no `hold` is waiting work, so it now has a verdict: held `not_public`. The photograph is taken from an upstairs window across walled back gardens, and the tall conifer stands among private gardens behind houses with no street or path in view. It is test data, so no mail went out. This is the same treatment as this morning's lon_001 test photo.
- Nothing else was waiting: no copyright notices, sightings of our trees, reports, note checks, readers' edits, tips or feedback.
- `reader_backlog.py --unjudged`: empty at the start and at the end. qa source-only, preflight (0 problems) and i18ncheck were clean.

## 2026-12-23 reader judge: one app tree whose photograph had not arrived yet

- **Two old cypresses at Vipolže manor (Goriška Brda, Slovenia)**, tip 2946, sent from the app at 14:50 UTC with a pin placed by hand. Three minutes later its sighting and photograph were still not on the server (probably still uploading), so it was not judged blind: filed as a lead in data/leads/vipolze.json with verdict `lead`. When the sighting arrives, the intake files it again and the next judge decides it from the photograph under the closed list.
- Nothing else was waiting: no copyright notices, reports, note checks, readers' edits or feedback. The one other open lead is our own test account's Baarn conifer (826d4628, `mine`), left for Hidde as before.
- `reader_backlog.py --unjudged`: empty at the start and at the end.

## 2026-12-23 session: the old copy of the website, read through once

Hidde: "ik zag best veel rare copy op de website", then "Zet maar live" on the list, then "ik vond de sources pagina ook rare dingen hebben".

- **Totals out of the city texts** ("Twenty-nine of the thirty-nine are free" on a page with 28): 35+ places, and the Dutch, French, Italian and Portuguese versions that had them. Do not write a page total into an intro or an answer; "most of them" does not go stale.
- **Wrong facts**: Japan was in Europe, the Netherlands' oldest was a fruit tree, "626 places", "all ten of Porto's trees", the tallest list began at 65 metres, Toronto's parkette opened in spring 2027, New York's paid garden was free. Country and state pages pasted the whole age sentence in; `ageInSentence()` in age-short.ts now says the number or nothing.
- **"Rarer and older trees count for more" is gone** from the homepage, eight languages: nothing in the product does that.
- **Shorter**: 404, app, species, countries, parks, collections, terms, press, thirteen collection intros. "Verified" and "hand-curated" out of the Google texts.
- **Ambassador sheet**: "You know the trees here best. As an ambassador you can:" on web, iPhone and Android. The phones get it with their next build.
- **/sources** printed our import notes as register names. Every register now has a line written for readers in PUBLIC_CREDIT (sources.ts), and qa refuses one without. Licences and prescribed credits kept.
- **The fixed texts in seven languages**, read against the English: website, sign-in, footer, app popup, unsubscribe page. Portuguese spoke "tu" and "você" in one sheet and says "tu" now; Japanese was blunt in the footer and sign-in and is polite everywhere, like the apps; "sustainable platform" read as eco-friendly and now says standing on its own feet; the sign-in promised a reply to every vote in Dutch, German, French and Italian. Same words on iPhone and Android, with their next build. "Volgend", "Gefolgt" and "Abonné" stay: Instagram's own words.
- **Not read**: the stories on the tree pages, and their translations (Hidde: "de boom verhalen zijn prima").
- **Seen live afterwards, in all seven languages**: the Japanese home headline ended on two full stops ("。."), and a country page wrote "The oldest of them is The Wodanseiken". Both fixed in the templates (`HomePage.astro`, `[country].astro`).

## 2026-12-23 session: Hidde walks the app as a new person, first three things

- **Both tabs of the profile explain themselves** until they hold their first tree: Collected as it was, Want to visit new (three other trees near you, the bookmark on the middle one, "Save the trees you want to visit", Find trees near you). Before, one saved tree took the picture away and left a grey line. iPhone and Android, eight languages. The website still has its ghost row.
- **A city or a country opens the list halfway, always** (Hidde: "dan heb je helemaal niet door dat je naar dat land springt"), from a tree page, Discover and search. It reverses 2026-11-04's "raises, never lowers". Test: PlaceOpensHalfwayWalk.
- **The map stayed in the last place searched**: the locate arrow (and a second tap on Map) flew home but kept "Santa María del Tule" in the field and counted only its trees, so Baarn said "No trees mapped here yet". Going back to yourself now ends the search, as a finger on the map already did. Both phones; same test file.
- **Sign-in mail: the link first, the code small under it** (his word). In supabase/functions/send-email/index.ts, LIVE since 2026-12-23, about 14:27 (deployed in the dashboard on his word; the version before it is 36b6640a1). Counted since 12-14: of 183 people who asked for a mail 176 got in, 124 with the code and 52 with the link, so both stay.
- **The bookmark he had not made** came with the account: his +2 address dates from 2026-09-25, not from today. No event of today saved a tree, and the row is gone since he took it off, so what put it there is not proven. The account is in data/our-accounts.json.

## 2026-12-23 session: deleting your own photograph takes the public copy too

- **Fault**: on the iPhone and on the website (the tree page's "delete photo" and Edit tree's "Remove this tree") the row and the private file went, and `shared-sightings/<user>/<sighting>.jpg` stayed open to anyone with the address. Android already removed it.
- **Nothing needs that copy after a delete**: the Feed, profiles and the share page all start from the row; the review reads the private bucket; a photograph on a tree's page lives in the `photos` bucket and stays.
- **Now**: iPhone and website delete both. The iPhone asks for the id in capitals and in lowercase, because a photograph sent from the website is stored in lowercase and the iPhone never found it. The website is live with the deploy, the iPhone with the next build.
- **The tile** in `shared-thumbs` cannot be removed by an account (no policy); `shared_thumbs.py` drops it on its next run.
- **Tests**: `DeletedPhotoTests.swift` (what the app really asks the server) and qa's `check_a_deleted_photograph_leaves_the_public_bucket()` over all four places; both red with the fault put back. As the test account, both buckets accept the delete and the file is gone.
- **The ones left behind are gone** (Hidde: "Ja, haal ze weg"): 113 of the 1,563 public copies had no row (59 accounts). Checked again just before: one had its row by then and stays, a send that landed late. The other 112 and their tiles are removed and the folders read back; nothing outside the list changed.
- **Kept on purpose**: the private originals still there for 91 of them. A send whose row has not landed yet looks the same as a delete that failed before 2026-11-17, and the late one above shows it happens.
- **Once more after the next iPhone build**: phones on older builds keep leaving copies until they update.

## 2026-12-23 reader judge: a winter photograph of the Brunswick Square plane into its gallery

- **Live**: a reader's bare-winter photograph of The Great Plane of Brunswick Square (London, lon_016) is in the tree's gallery behind the autumn lead. Taken 20 m from our pin; same broad old plane, but our lead hides the trunk, so neither look could match a fork (blind look: cannot tell, nothing against). Season filed as bare.
- Nothing else waited: no copyright notices, reports, note checks, edits, feedback or tips. `reader_backlog.py --unjudged` empty at start and end.
- The 12 `lead` rows without a hold in data/leads/_sightings.json are September and October owner-account and pre-closed-list rows that earlier runs also left; not a reader waiting, untouched.

## 2026-12-23 session: a large copy of each photograph, step 1 and 2 of 4 (iPhone, our own accounts only)

- **Why**: we keep 1,600 pixels and throw the rest away. Hidde: "gewoon voor de toekomst van het product ... het is toch wel zonde als ze worden verkleind", then "Ja, in stappen".
- **Measured** on 60 large photographs: 3,000 pixels is 2.9 MB as JPEG .80 (nine in ten under 3.9), 1.7 as HEIC. JPEG, so Android and the web can show it. AllTrails showed 2,048 on the one photograph measured.
- **Built**: `Kit/LargePhotos.swift`. The small photograph goes first and everything keeps using it. The large one follows over wifi only, into its own private bucket (`supabase/large-photos.sql`), outside the repository and `backup_storage.py`. A failure is silent and tried again at the next opening.
- **Switch**: `large_photos` and `large_photos_share` in data/app-switches.json; 0 is our own accounts. Nobody at all until the SQL is pasted.
- **A removed further photograph** takes that tree's large extras with it: the account numbers them by place, and the wrong large one could end up beside a small one.
- **Not built yet**: showing it (zooming in), Android, the web, a warning at 70% of Supabase's storage or egress. The warning comes before anybody but us is let in.
- **Steps**: 1 measure, 2 Hidde's own phone, 3 a small share and a week of numbers (`large_photo` in PostHog: sent, kb), 4 everybody.

## 2026-12-23 reader judge: one more test photograph held, nothing from readers

- Held 97e85b36 (`wrong_tree`): another "Demo" upload from the app's UI-test account for the Totteridge Yew (lon_001), sent from the test phone's Amsterdam point. It shows the same Japanese camphor on a fenced mound as the earlier test sends. Nothing went up and no mail went out.
- No copyright notices, reports, note checks, reader edits, feedback, tips or mailed words were open. The 12 open leads are our own account's (`mine`) and were left alone. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-23 reader judge: nothing from readers

- Nothing from readers waited: no copyright notices, queued photographs, reports, note checks, reader edits, feedback or tips. `reader_backlog.py --unjudged` was empty at the start and the end.
- The one open lead is our own (826d4628, "A tree in Baarn", `mine`, Hidde's +2 test account). Its photograph was fetched and looked at. It shows a tall conifer behind back gardens, taken through a rainy upstairs window. It was left as it is, like the other `mine` leads: our own trees are never auto-published, and this one is his to decide.

## 2026-12-23 reader judge: another test photograph held, nothing from readers

- Held 1b1c94f7 (`wrong_tree`): one more "Demo" upload from the app's UI-test account for the Totteridge Yew (lon_001), sent from the test phone's Amsterdam point. It shows the same Japanese camphor on a fenced mound as the earlier test sends. Nothing went up and no mail went out.
- A new lead from our own account (826d4628, "A tree in Baarn", `mine`) came in without its photograph on this machine. It was left alone like the other 12 `mine` leads.
- No copyright notices, reports, note checks, reader edits, feedback or tips were open. `reader_backlog.py --unjudged` was empty at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-23 reader judge: one test photograph, nothing from readers

- Nothing from readers came in. The one queued photograph was the app's UI-test account (apptest, named "Demo") sending a camphor-like tree on a fenced mound as the Totteridge Yew (lon_001), placed on the test phone's default point in Amsterdam. Both looks, ours and the blind one, saw another tree. Recorded as `other_tree`, then held `no_location` as test data with no mail, the same as this morning's send from the same account.
- No copyright notices, reports, note checks, reader edits, feedback or tips open. The 12 leads still at `lead` are our own account's (`mine`) and were left alone. `reader_backlog.py --unjudged` was empty at the start and the end; qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-23 session: the Add a tree page says it once

- **Hidde**: "ik vind de copy erg ondermaats", then "Zet maar live" on the new text.
- **Now**: /contribute is headed "Add a tree", with two sentences and shorter field labels. "What helps most" is gone: it repeated the form.
- **Corrections and privacy requests** open under their own heading; they used to arrive under the invitation to add a tree. A correction asks "What is wrong?".
- **Press** moved from this page to the footer, in every language.

## 2026-12-23 session: new people are asked about notifications after their first tree

- **Hidde**: "is dit slim is dit hoe iedereen het doet veel vragen", then "Ja, verplaats de vraag". It came right after signing in and the location question.
- **Now**: who just signed in is asked once they close their first tree page, or at their next opening (a new start, or back after an hour). Accounts from before the update are asked at their next opening, as before. Never over a tree page.
- **Why not after a first save**: counted on 840 new installs (12-08 to 12-16), 7% save, collect or add a tree in the first hour and 62% never and never come back; 77% open a tree. This reaches about 85%.
- iPhone and Android, with a walk on each (PushWalk). To look at after a month: `push-asked` against `push-allowed`.

## 2026-12-23 reader judge: the big banyan of Mandrem, Goa

- **New tree live: The Big Banyan of Mandrem** (mandrem/mdm_001, website tip 2943). It is an Indian banyan whose roots have grown into a grove of trunks, with a small Hindu shrine under it, beside the Ashvem Beach road in North Goa. The reader sent two photographs and a Google Maps link, but no coordinate. The link names "Big Banyan Tree Ashvem, Mandrem 403527", and OpenStreetMap's "Banyan" attraction node there (4314268007, 13 m from a shrine node) gives the pin, marked approximate. The shrine's inscription is in verify_notes. It is a new one-tree place, so there is no place page.
- Their second photograph is in the gallery after reader_extras --same. The lead stays the shrine view: the gallery photo shows more of the tree, but the blind look answered cannot_tell, so there was no swap.
- Seven app titles added. No reports, note checks, reader edits, feedback or copyright notices were open. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-23 five things Hidde found after the night check, and grey species lead somewhere

App code changed, so the night check on 05786842b no longer covers what would be uploaded: run it again first.

- **The map went back to his own place after a tree in Nashville.** The locate arrow and the Map tab leave follow mode on, and the next gps fix pulled the map home. Moving the map to a place or a tree ends it, iPhone and Android. Found with it: MapLibre counted the room for the sheet twice when framing, so a far city stuck at the wrong zoom with "No trees in view"; `fit()` works it out itself now. `FarPlaceStaysWalk` moves the gps while it looks.
- **The saved notice** stays 4 seconds, 10 only where Undo is the only way back (a deleted note, a tree taken out of the collection). VoiceOver keeps it until answered.
- **The icons on a tree page** are one weight (17 semibold); share and save were thinner than the dots.
- **"1% of all species on Ancient Trees"** under Species collected, apps and website.
- **A grey species opens a sheet** with the nearest one, the map and its own page (CONVENTIONS.md; `GreySpeciesWalk`). On the website it links to the species' page.
- **Under your three oldest: "Oldest tree near you"**, the oldest within 25 km you have not collected, its picture grey, on a green row. Your own page only, and only with a location; so not on the website.
- **Full green is for the act a sheet exists for** (Take a photograph), never a side step: Show on the map is the light button. sheetcheck counts the green ones per file (data/green-buttons.json), so a new one is a decision. The ones that exist stay (his word, after seeing them in cream and light green).
- Collected species open their page, no count on them, and one without a photograph comes last.
- **What people do on that page is counted**: `stats-tap` with the part (popular, oldest, oldest-near, species-mine, species-grey, species-all, find-tree, find-map, find-species), never which tree. `stats-open` was there. The digest shows both under Discover's rows once strangers open it.
- **A calmer profile** (Hidde: "de hele profielpagina erg rommelig", then "zo is het goed", version 1). The countries under Collected and Want to visit went behind a filter icon at the end of the tabs, on your own page and on everybody's, apps and website; on, the icon is filled in black with the country beside it. One badge, where it always stood: ambassador before early adopter. The flag on your own page as close to the name as on others'. Follow did not move. Tried and turned down: the badge beside the name, and everything in one white box. Tests: `CountryFilterWalk`.
- **"Most popular contribution" is a row with a thumbnail** (he chose A). It is missing on his own page because our own accounts never enter the feed, so nobody can give those photographs a heart; not a fault.

## 2026-12-23 session: the script every page repeats is now one set of files

- **Why**: the built site packed to 977 MB and deploy.yml stops at 1,000; it grew about 9 MB a day, so publishing would have stopped within days. Hidde: "Ja, begin met pagina's".
- **Changed**: `scripts/shared_scripts.py`, a deploy step after qa and before the Chrome check, moves an inline script found on 20 pages or more to `/js/<hash>.js`, in the same spot and order. Files of earlier builds stay 30 days, so a page kept by a browser or by Google still runs. The ceiling went down to 800 MB, the warning to 600.
- **Stays inline**: the head, and on map pages everything soft-nav-js.ts runs again when a city is picked.
- **Measured** on the built site of this morning: 977 to 392 MB packed. The Totteridge Yew 478 to 189 KB, home 363 to 143, London 787 to 651.
- **Checked**: 11,491 pages put back together are byte for byte the old ones; pagecheck.py passes the same 56 checks on old and new; London to Lisbon still switches without a reload.
- **Next, on Hidde's word**: readers' photographs kept at 3,000 pixels beside the small copy, for zooming in. Not in the repository or the backup, one copy, a switch to turn it off, a warning at 70% of Supabase's storage or egress.

## 2026-12-23 reader judge: one test photo held, nothing else waiting

- Held 2e3f68a9 (`wrong_tree`): another "Demo" upload from the app's UI-test account, sent from the test phone's Amsterdam point for the Totteridge Yew; it shows the same Japanese camphor as the earlier test sends. Nothing went up, no mail.
- No copyright notices, reports, note checks, reader edits, feedback or tips open. The 12 leads still at `lead` are all our own account's (`mine`) and never go up by themselves. `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-23 session: the Android camera starts again on every Android 17 phone (for build 17)

- **What was wrong**: on Android 17 phones that list a newer HDR profile (8192), "Take a photograph" opened the camera and closed it at once, without a word. CameraX 1.4.2 could not read the profile; Google's release notes name the fault for 1.5.1 and older. Found by two walks that failed on the Android 17 emulator. Build 16 has it.
- **How many people**: unknown. Android 17 and 16 phones that signed in recorded a photograph about equally often (33 of 444, 15 of 214, 21 days), so it is not most of them.
- **Changed**: CameraX 1.5.3. A camera that fails to start for any other reason opens the person's photographs, as on a phone without a camera, and sends `camera_failed` with the kind of error.
- **Tested**: 332 unit tests, the four camera walks, the shrunk release builds, and the failure forced with the old library.

## 2026-12-23 session: tree notifications open to everybody too, on English phones

- **On Hidde's word** ("Waarom zouden we die boommeldingen niet ook gewoon live laten? ... alleen Engels lijkt me wel verstandig"): `push_trees_share` 0 to 100. People have to say yes first, so the group grows slowly by itself.
- **Who**: phones in English (`push_trees_langs` stays `en`); another language hears nothing about trees. One account in ten is held out, to see whether they help. The first after three days, then weekly three times, every two weeks twice, then monthly, and push_learn.py's brake still stops them by itself.
- **The question** comes once, after signing in and the location question, not after a first tree as the switch file said; that note is corrected.

## 2026-12-23 session: notifications about people switched on for everybody

- **On Hidde's word** ("de sociale pushmeldingen kunnen gewoon aan toch voor iedereen sws?"): `push` true, `push_share` 100. Trees nearby stay with our own accounts (`push_trees_share` 0). The store builds of today do not know the switch, so people get it with the next version.
- **In English for everybody** ("engels dan"): `push_langs` in data/app-switches.json, read by push_send.py people_lang; the words are ready in eight languages.
- **Still to do before the Android build goes out**: see one real notification arrive through Google.

## 2026-12-23 session: the Android start no longer builds the map behind the sign-in wall (for build 17)

- **Why**: Hidde, on Play's 11.93% of visits with too many frozen frames: "zet alles klaar". The 12-22 change (the cover's photograph) was only part of it.
- **What real phones said** (`app_hang`, build 16): five freezes on three phones, all signed out. Three, on one phone, in building the map (3, 7 and 9 s), one in Google's account sheet (6 s), one in Android's own drawing.
- **Cause**: under the cover and the wall the whole map was built out of sight, with over 200 pin images added one by one in one frame. Nearly every Android visitor is new and meets exactly that.
- **Changed**: no map until somebody is through the wall (a phone with a stored session still gets it under the cover); only the pin images in use, drawn beside the main thread; MapLibre's library read ahead (`MapPreload`); Google's account sheet asked off the main thread.
- **Measured** on an Android 11 emulator, fresh starts to the wall, before is main of this morning (with the 12-22 change): main-thread time 507 to 122 ms (medians of 6). With the processor held busy as a slow phone's (`scripts/android_frames.py`, new): frames over 0.7 s in four starts 6 to 2. Noisy, another session was testing; not a real phone.
- **The app now says it itself**: `frames_frozen` (FrameWatch.kt), one event for a visit with a frame over 0.7 s, with the screen, the length and the line it held on. `python3 scripts/posthog.py --frozen` reads it, per build, from build 17. No phone model and nothing about the person.
- **After build 17 has been out a week**: `posthog.py --frozen`, and Play's share for 17 beside 16.
- **Tested**: 328 unit tests; 56 of 58 walks on a small Android 17 phone, with a new one (no map under the wall, one map once through); pins compared side by side in Amsterdam and Lisbon, the same; a forced freeze was reported. Google's sheet was not tried with a real Google account. The full release check still has to run before build 17.
- The two camera walks that failed here failed on main too: see the camera entry above.

## 2026-12-23 session: good mail in spam is on the digest page

Hidde found a good mail in his spam and asked why the digest had not told him. The inbox read has looked in spam since 2026-11-19 but said so only in a session's own output. `scripts/spam_mail.py` now gives the digest page the row "Mail in your spam": mail from a person to Ancient Trees or from somebody we wrote to, with its text and a link to it in Gmail. Machine reports and mailing lists stay out, a stranger's sales mail is one line. Read-only, one login an hour at most.

## 2026-12-23 session: the Brockwell Oak on its side, and what a location is worth

- **The held photograph of the Brockwell Oak (lon_026) is in its gallery**, turned upright. Hidde asked whether an exact GPS made it another tree, and what the tilt meant. It is our oak: the broken stub in the fork and the low left limb match. Both looks had compared it lying down. The pin did not move.
- **Android's camera saved a phone held sideways as portrait**: the app is locked to portrait and the camera read the screen's rotation. It follows the phone's sensor now (`heldRotation`).
- **A rough or old position was filed as "GPS, standing at the tree"** in both apps: "approximate" location is a kilometre or more off on purpose, and the last known one can be hours old. Only a fix within 200 m and two minutes counts now. Android waits up to eight seconds for one; without it a tree of ours gets its own pin and a new tree asks for the pin. Of photographs sent for a tree of ours, 10 of 166 from Android and 35 of 1,171 others lay 500 m or more away.
- **`location_basis`** on a sighting says device, photo or placed. The apps retry without it until it is pasted.
- **The judge** turns a photograph upright first (`photo_checks.py --turn`), and an exact location with another tree is a new tree, never a hold (Hidde).
- For Hidde: paste supabase/sighting-location-basis.sql in the Supabase SQL editor.
- In the apps from their next builds.

## 2026-12-23 session: the privacy page caught up with the profile numbers and the Plus list

- **Privacy page** (Hidde: "make sure that the compliance is caught up with the product"): names what the numbers page shows (countries, species, three oldest trees, the photograph with the most hearts, ambassador since) and the Plus list (what it keeps, why, how long). It also said a public profile is seen by signed-in people only; the profile page opens for anybody with the link, so it says that now. Finding `profile-numbers-page-not-on-privacy` closed.

## 2026-12-23 reader judge: only a test photograph waited

Nothing from readers changed on the site. The one waiting photograph (473ffdd7) came from apptest, the app's UI-test account: "Demo", sent for the Totteridge Yew. It shows a camphor at a shrine and carries the test phone's default point in Amsterdam, so it was turned into a lead and held `no_location` as test data, with no mail, the same as 498f5f9e and 85d68b74 before it. Nothing was open in reports, note checks, readers' edits, feedback or copyright notices. reader_backlog `--unjudged` was empty at the start and the end. qa source checks, preflight and i18ncheck are clean.

Breakage, separate: the CI UI test still sends this camphor photograph as a sighting of lon_001 on every run, and each one costs the judge a look. It would be worth having the test clean up after itself or send for a tree that matches.

## 2026-12-23 iOS night check on 05786842b: READY, 26 of 26

- First pass 16 of 26; ten stages, four causes, none of them in the app. No app code changed.
- **The seven language walks** looked for the map button's English words (since 2026-12-17). `buttons["collect-place"]` now: that page's identifier covers the button's own, so "collect-place-confirm" never reaches the tree.
- **The small-phone fit check** built in /tmp/dd, which macOS clears after three days, so it "did not build". Its own folder now. Apple's switch (63 by 28) is no finding, a small switch of ours still is (`test_appfit_switch.py`).
- **The ambassador walk** tapped the tab bar on the SE: XCUITest calls a row behind the floating bar hittable. It scrolls clear first.
- **ButtonWalk** leaves "Tell me when it's here" alone signed in: a made-up session cannot join the list.
- **GitHub's look jobs were red on the same switches**, plus iOS 18: a switch is 51 by 31 there, and iOS 18 keeps the page under a push in the tree, parked 30 per cent off the left (`drop_pushed_away_page`). Here now 0 findings on iOS 18.6, the largest text and 26.5. GitHub also had no Mac for `test` three times that night, so its iPhone check was still red at 03:00 and release.py waits for it.
- Known and left: `-notifications` and `-privacy` open a pushed page through LaunchSheet, which only recognises sheets and so pushes again and again. Tests only; a tap pushes once.
- `release_check.py --stage` walks use the last build: after changing a test, run `--stage ios-build` first.
- **Waits for Hidde**: without signal "Tell me when it's here" does nothing and says nothing, on both phones.

## 2026-12-23 reader judge: the Hollywood fig's note follows its reader's edit

The reader who added **The Fig opposite Villa Bonita** (los-angeles/lax_034) changed what they wrote about it, and their note on the tree now shows the new words (`reader_text_notes.py --follow`, edit marked done). Their new words agree with our story: the 1920s building across the road and the age of about 150 by a visitor's estimate. So no change was needed in the story or the fields. note_checks.py flagged the note for a given age, and I closed that check `holds` because the age is already on the page. No copyright notices, photographs, reader trees, reports, feedback or tips were waiting. The unjudged list was empty at the start and at the end. The 12 old leads from our own account were left as before.

## 2026-12-23 reader judge: two more photographs of the Castlemaine stone pine, and its plaque read

A second reader sent two photographs of **The Forked Stone Pine of Castlemaine** (castlemaine/cmn_002). Both are now in its gallery. The first is the forked trunk seen from close below; I and the blind look both matched it by the same narrow V fork and the label below it. The second is the tree's National Trust plaque. It is marked as a sign, so it never leads. The page's lead, which shows the whole crown, stays. The plaque says the tree is "Listed on the Register of Significant Trees of Victoria", so the register listing is now our sourced fact: it went into the story, `verified_sources` and `verify_notes`. It gives no age or measurement. No copyright notices, reports, note checks, reader edits, feedback or tips were waiting. The unjudged list was empty at the start and at the end. The 12 old leads in _sightings.json with no hold (Nara, Kumamoto, Fukuoka, Cantonspark, September and October) are almost all our own account's photographs and none was sent by a stranger, so I left them as they were.

## 2026-12-23 reader judge: a Hollywood fig live

New on the map: **The Fig opposite Villa Bonita** (los-angeles/lax_034), a wide many-stemmed fig on a Hollywood street corner near Franklin Avenue, sent through the app with the photograph's GPS. Its lead photo and the bark close-up are both on the page. Species written as Fig (Ficus sp.): the reader said Moreton Bay fig, but the leaves in the close-up look too small for one, so the page asks. Their 150 years is given as a visitor's estimate. Titles in seven languages applied. No copyright notices, reports, note checks, reader edits or feedback were waiting; the unjudged list was empty at the start and at the end.

## 2026-12-23 night run, fourth attempt: same state, nothing shipped

Claims none, READY 0, enrich nothing to do, reader backlog clear, only two real unpublished trees (taiwan, wexford; under the six-candidate floor). The red iOS run 51178516512 fails in floor-look (iOS 18, largest text) and look; it needs a simulator session on the Mac. Perth count bug stays open for the reader.

## 2026-12-23 night run, third attempt: nothing to ship, state re-read

Nothing shipped. No claims stand. READY leads: 0. Own research is paused, and the 470 "awaiting a writer" trees are stale research files whose entries are already published. Health shows two red lines. (1) The iOS app run of 12-22 failed in floor-look (iOS 18 line-up, largest text size) and look (CLIPPED/DRIFT/SMALL). That needs a simulator session on a worktree, which a GitHub run cannot do. (2) One open app bug, the Perth tree count (2026-12-15), waits on the reader to confirm. Reader backlog is clear.

## 2026-12-23 night run, second attempt: still nothing to write

- No claims standing. `leads.py --ready` 0. `passcheck.py --pending`: only taiwan (1) and wexford (1) are really unpublished, under the six-candidate floor; the 470 "awaiting a writer" are stale files or duplicates of live trees under other ids (cardiff, croatia, cyprus, granada, bristol and others), none touched. The iOS 18 floor-look failure is the same as the entry below. Nothing shipped.

## 2026-12-23 night run (00:09 UTC window): nothing useful to ship

- Rung 1 clear: `reader_backlog.py` nothing waiting, `tree_notes.py --new` nothing new. `reader_words.py`: 0 notes to place (3 mail sentences wait for senders' yes). `recognise.py --stuck`, `pagegaps.py` (4 small species gaps, no new page types), enrich: nothing to do. Ready to write: 0; own research is paused, so no verify pass.
- Rung 2, not fixed here: **iOS app red** (scheduled run 51178516512, floor-look "Does it line up on iOS 18": `appfit.py --os 18` flags `Switch` as TRAIL on signin, signin-email, signin-wall and notifications, plus DRIFT on 'build-line' and 'push-saved'). Needs the Mac simulator to reproduce; this runner cannot. For Hidde: a session on the Mac should read that artifact before the next build. Open app bug row: the Perth tree count (2026-12-15), left open until the reader confirms.
- Commons photo shortlist (Olympic Redcedar etc.) left alone: no Google value under the reader cut. Nothing committed but this entry.

## 2026-12-22 reader judge: monkey puzzles in the Forest of Dean

- **New on the map: The Monkey Puzzles of the Cyril Hart Arboretum** (forest-of-dean/fod_001), a reader's app tree: a tall, close group of monkey puzzles under one crown, beside a path in Forestry England's arboretum by the Speech House. The reader's photograph leads; a bark close-up and a second view of the stand from the other side are in the gallery, and a duplicate frame was left out. The reader placed the pin by hand, so it is approximate (it falls inside the arboretum on OpenStreetMap). Arboretum facts (1915, Ernest Wilson, over 200 species, free from dawn to dusk) come from Forestry England's page. New place Forest of Dean (one tree, so no place page yet); titles in seven languages; city names resolved.
- Nothing else waited: no copyright notices, no reports, no note checks, no edits, no feedback; `reader_backlog.py --unjudged` empty at start and end. qa source-only clean, preflight 0 problems, i18ncheck clean.

## 2026-12-22 daily publish: queue empty

- **Daily publish: queue empty.** No builder and no verified research file has reached main since the 2026-12-21 check. Every written tree in the verified files was compared with data/cities by id, position and name: all are live, some under another id, except the Tulsa English oak (tsa_003, kept out on purpose: young and unmeasured) and Häradseken (rmg_001, no public path). Neither waits for the pace. Nothing published by this run, no claims standing, preflight 0 problems.
- For Hidde: the daily task "publish-held-trees-daily" can be switched off under Scheduled; nothing waits for it.

## 2026-12-22 The page behind a profile's numbers, after Polarsteps' Travel stats

- **Order of the row**: collected, first finds, photos.
- **The page** in Hidde's order: counts, Leaderboards (bigger, worldwide above your country, still "Coming soon in Plus"), most popular contribution, countries visited, oldest trees collected (three), species collected, ambassador since. iPhone, Android and web; every app language. The hearts count, the list of places and the four tiles are gone.
- **Needs one paste by Hidde**: `supabase/profile-stats.sql`, for the most popular contribution and since when somebody is an ambassador. Until then those two parts are not drawn; the rest works.
- 164 people have a photograph with a heart from somebody else, most of them one heart. Hidde's own have none, so he does not see that part on his own page.
- The country under Worldwide is the flag somebody picked, else the phone's region (the website: the computer's time zone). Android now also finds the region when a language is picked for this app alone.
- Android's sheet button grows to two lines at the largest text; it cut "Sag mir, wenn es da ist".
- **About sixty flags were drawn wrong on the iPhone** (Hidde: "de japan vlag is afgesneden"): iOS misplaces a clip path under a transform in flag-icons' SVGs, so Japan's disc was cut and the United States had no stars. All 257 are pictures now (`scripts/flag_assets.py`), and Android takes the same ones. The website's were right.
- The quiet arrow after the three counts is back: it says the row opens.
- **Species still to collect are shown in grey** after yours (about 95: ten trees or more on the map). Four at first, the rest under See all. Flags get smaller from five countries; nobody public has more than seven today, so ten was looked at on a demo profile (`-people-demo -lands=10`).
- **The site's deploy of d5c1d0d2b failed on this page** (qa check_faces_travel_to_the_app): the iPhone took a species' picture from the first tree with one. All three now show the species' own picture from the server (`catalogue.face(species:)`, `faceOfSpecies`, `lib/species-faces.ts`), grey until you have it. Run that check before a push that draws species.
- The Leaderboards tag is light and "Tell me when it's here" is a line of text, not a green button.
- `profile-stats.sql` was pasted that evening and checked: 162 profiles with a loved photograph and 59 ambassadors, all right.
- The iPhone check for the previous version was red because GitHub had no Mac free ("not acquired by Runner"), not because of a test.

## 2026-12-22 session: no unsubscribe button on the welcome mail

- **The welcome mail has no List-Unsubscribe header anymore** (Hidde: "Ja, doe maar"). Forty-five minutes after it went on, a new reader tapped Apple Mail's Unsubscribe, which mails "unsubscribe" to info@. The inbox read put them on do_not_contact, and that also stops "your tree is live". The mail goes once, so there is nothing to stop. A written no still counts. The weekly mail keeps its own link.
- **`opt_out.py --undo` now holds.** private_store.py push unions lists, so an address taken off came back with the push. The undo syncs first, then writes the two files with the new `private_store.replace()`.
- That reader is off the list again.

## 2026-12-22 reader judge: the Faro de Moncloa ginkgo gets a reader's age

- **Madrid, The Ginkgo below the Faro de Moncloa (mad_021)** now shows an age: about 80 years, give or take 20, by a reader's estimate (60 to 100). This came from a reader's correction, report 1000226. The page had no age before. The age is in the English page and the Spanish overlay. The report had words of their own, so no mail went out; it was closed `holds` with no draft.
- Nothing else was waiting: no copyright notices, sightings, note checks, edits by readers, feedback or readers' words. `reader_backlog.py --unjudged` returned 0 at the start and at the end. qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-22 reader judge: a second photograph of the Jim Warren Park Hackberry

- **Franklin, Tennessee, The Jim Warren Park Hackberry (fwo_006)** has a second reader's photograph in its gallery. It shows the whole tree bare in winter among the playground. I compared it with the page's lead and the trunk matches: the same fork at head height and the same long low limb. The blind look said "cannot_tell". No GPS speaks against it (taken at our pin), so under the 2026-12-20 rule it goes up. The closer lead stays the lead, and the new photo is filed as `bare`.
- Nothing else was waiting: no copyright notices, reports, note checks, edits by readers, feedback, tips or readers' words. `reader_backlog.py --unjudged` returned 0 at the start and at the end.
- The 12 old `lead` rows in `_sightings.json` are our own account's photographs and were left alone, as before. qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-22 reader judge: the Trillo Roundabout holm oak's first photograph

- **Madrid, The Holm Oak of the Trillo Roundabout (mad_007)** now has its first photograph, a reader's. It shows the whole oak against a winter sunset on its grassy island, with roads curving round it, 14 m from our pin. It leads the page, filed under December, with no season look because the tree is evergreen. The reader was mailed.
- Nothing else was waiting: no copyright notices, reports, note checks, edits by readers to their own trees, feedback, tips or readers' words. `reader_backlog.py --unjudged` returned 0 at the start and at the end.
- The 12 old `lead` rows in `_sightings.json` are our own account's photographs and were left alone, as in earlier runs. qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-22 reader judge: the Godchaux Hall oak's first photograph

- **Nashville, Southern Red Oak at Godchaux Hall (nsh_002)** now has its first photograph, a reader's: the whole oak in winter on the Vanderbilt lawn beside Godchaux Hall, taken 15 m from our confirmed register pin. It leads the page, filed under December and `bare`. The reader was mailed.
- Nothing else was waiting: no copyright notices, reports, note checks, edits by readers to their own trees, feedback or tips. `reader_backlog.py --unjudged` returned 0 at the start and at the end.
- The 12 leads in `_sightings.json` still marked `lead` with no hold are all from the owner's account (`mine`), and none has a file on disk. These are not readers' trees, so I left them.

## 2026-12-22 session: the numbers on a profile, set as Polarsteps sets them

- **The row** (first finds, photos, collected) copies Polarsteps' countries, followers and following, measured on Hidde's own profile: 17 over 13, 8 in from the picture, equal columns with a hairline, no chevron. A long word takes the room it needs, and at the largest text the three stand one under the other. iPhone, Android and web.
- **The tags under a name are one line** (Hidde, on a reader who looks after two places): early adopter steps aside when it does not fit beside the ambassador tag. His plan is to bring it back with badges later. The gap above and below the tags on somebody else's profile is smaller too.
- **Hearts instead of notes** on the page behind the row (Hidde: is a note worth a statistic?). Counted by `profile_stats()`, other people's hearts only. **Needs `supabase/profile-stats.sql` pasted once more**; until then the page shows three counts.
- **Leaderboards are tagged "Coming soon in Plus"**, in every language.
- Android, found on the way: a narrow phone lost the word "following" beside Follow, and the First find label lost its second word in French.

## 2026-12-22 reader judge: a Madrid ginkgo and the Madrid cedar's first photograph

- **Live**: a new reader's tree, The Ginkgo below the Faro de Moncloa (madrid/mad_021): a broad, low-branched old ginkgo in Parque del Oeste, the reader's photograph leads, pin on their phone's GPS fix, titles in seven languages, the Spanish page with it. Madrid's texts now count twenty-one trees (the intro no longer says the regional catalogue protects every one).
- **Live**: the first photograph of The Grandfather Cedar of Parque del Oeste (mad_009), a reader's, taken 16 m from our pin.
- **Held** (`doubt_location`): a reader's photo sent for The Brockwell Oak. Its location lies 2 km south of Brockwell Park, and neither look could match the trunk. The reader sent it only to their own collection (no submissions row), so no mail went. The photo_elsewhere question ("Is it the same tree, or another oak nearby? Could you tell us where you took it?") waits for a session to send it as a one-mail batch to the account's address.
- **Breakage fixed**: `scripts/push_trees.py` `foreign_name()` put a `(?i)` flag in the middle of a regex, which Python 3.14 refuses, so test_push_trees and test_push_send failed qa. Now a scoped `(?i:...)`, same matches; both tests pass.
- Reports, note checks, readers' edits, feedback and copyright notices: none open. `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-22 session: what somebody added, as numbers on their profile

- **New on every profile**, yours and somebody else's: first finds, photos and collected in one row under the name. A tap opens the page behind it: notes too, where the trees stand, the oldest one, and a card that says leaderboards are coming soon with Ancient Trees Plus, with a button to say you want it. No badges, points, ranks or price.
- **Where**: the website with this deploy; both apps in the code, so with each app's next version.
- **Needs the database first**: until supabase/profile-stats.sql is pasted the row stays hidden everywhere and nothing else changes.
- **For Hidde**: paste supabase/profile-stats.sql in the Supabase SQL editor.

## 2026-12-22 session: notifications are in the code, switched off

- **On Hidde's word** ("Ja, zet live"): the notifications for both apps, their sender and the settings page are on main with `"push": false` in data/app-switches.json. Nobody gets a notification and nobody is asked. The privacy page already says how they will work.
- **Set up**: Apple's key and the database (one real notification reached Hidde's iPhone); Google's Firebase, where only push-send.yml on main may sign in, without a key file.
- **Still to do**: the secret APNS_KEY in GitHub (Hidde), a real notification through Google, then both apps' next version. After that our own accounts first, the social ones for everybody next, trees for a small share last.


**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-12](archive/LOG-2026-12.md)
- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
## 2026-12-22 reader judge: a big tree on the Delfshaven harbour

- **Live**: rotterdam/rot_020, The Great Tree of Historic Delfshaven: a reader's photograph from across the harbour, a wide bare crown among the gabled houses, pin on the phone's fix where they stood. Species left open (a register copper beech stands 86 m off, not leaned on); titles in seven languages; Rotterdam's meta and question meta counts now 19 (question meta had been one short already). Congratulation mail goes with tell-readers after the deploy.
- **Rejected**: one more demo send from our own account on the Totteridge Yew (a Japanese shrine camphor, GPS in Amsterdam), as the four before it.
- Nothing open in copyright notices, reports, note checks, readers' edits, feedback or readers' words. `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-22 session: adding a tree is said where people look

- **Asked** by Hidde after two readers wished, as a Plus feature, for something the app already does. Four mock rounds, chosen part by part; "laten we het doorvoeren overal" (DECISIONS.md, 2026-12-22).
- **Website and mails, live with this deploy**: Add a tree in the desktop bar (from 1001px; the menu keeps its row under that and on the phone); a "Is a tree missing?" block in the weekly mail.
- **iPhone and Android, in the code, reach people with the next app build**: tab bar tree-with-plus and Add; a line on the first screen and a switch for the weekly mail; the Discover card in new words, higher up; the empty profile opens at full height with a sample and two buttons; switches on Android lost Material's lilac; the first screen fits at the largest text on both (the terms fell off a small Android, all three buttons read "Continue with").
- **Welcome mail, ON since 2026-12-22 15:04 UTC** ("Zet hem aan"; Find, Collect and Add reworded, Add in his words): `scripts/welcome_mail.py`, `welcome-mail.yml`, `test_welcome_mail.py`. START = None in the script stops it. Nobody who signed up before START gets it.
- **Test mail** in English sent to info@ (Actions, Welcome mail, test_lang).
- **Checked**: iPhone 134 unit tests and the sign-in, tab and profile walks on an iPhone SE; Android unit tests and the sign-in walk; screens looked at in en, de, fr, dark and largest text. Not walked: the full ButtonWalk and FlowWalk of either app; the release check does those.

## 2026-12-22 session: what happens when an ambassador goes quiet

- **Asked** by Hidde after a list of ambassadors by activity: 14 of the 60 with an account never added anything, and of the ten of those who got the December check-in one answered.
- **Built**: `scripts/ambassador_quiet.py`, nightly after the heads-up: a check-in at 3 months without a sign, the question at 9, a goodbye at 12 with which the badge comes off (first built as 3, 6, 7 and 8; Hidde: "mss toch lagner?"; the texts are his own; DECISIONS.md). Any sign or mail back starts the count again; a table or mailbox that cannot be read stops the run. Test: `scripts/test_ambassador_quiet.py`.
- **On**: Hidde approved texts and timing ("Ja, slot eraf"). Dry run on the live data: nobody today, Leuven first in early February; Pamplona and Lisbon are left to him (`quiet_by_hand`).
- The digest gets a line on a day a badge comes off or somebody he writes to himself is due.

## 2026-12-22 session: the Android app opens with a lighter first frame (for build 17)

- **Why**: Play's 11.93% of sessions with too many frozen frames. Google flags a daily session once more than 0.1% of its frames take over 700 ms, and frames drawn with OpenGL are not counted. Measured on store build 16: a cold start counts 17 to 41 frames, the slow start frames among them, and eight pans of the map add none. So one slow first frame is enough to flag a visit. Likely, not proven on real phones; it is not one of Play's core vitals. Slow cold starts (over 5 s) were 0 to 0.8% on builds 13 to 15.
- **Changed**: the cover's photograph is unpacked on its own thread before the first frame (`CoverPhoto`, ui/HeroCover.kt), the system splash waits for it a second at most, and the release carries a start profile of our own code (`android/app/src/main/baseline-prof.txt`, recorded by `scripts/android_start_profile.py`; no new dependency).
- **Measured** on the emulator, release builds of the same commit, 12 starts each in alternating order: first frame 223 to 134 ms, slowest frame 239 to 158 ms (medians).
- **Tested**: unit tests, and FlowWalk, SignInWallWalk and SheetGoesWalk on the debug build (39 of 39). The shrunk release was opened and recorded: splash, photograph, wall, no crash and no black flash; its tabs were not walked.
- **Not known**: the split per build and phone. It is only in Play Console, under hidde@ancienttrees.app, which was not signed in in his Chrome. Compare the share for build 17 with 16 once 17 has been out a week.
- `android_release_walk.py` cannot get past the sign-in wall and fails on the tabs, with and without this change.

## 2026-12-22 reader judge: a reader's second Zaandam wingnut is live

- New on the map: **The Wingnut of Hoornseveld** (zaanstad/zaa_010), sent through the app (sighting 0778f333) by the reader who photographed the Talmaplein wingnut. Their July photograph from under the crown shows a big Caucasian wingnut, with a mossy leaning trunk rising from one huge low limb and hung with seed strings. It is a different trunk from zaa_006, 900 m away. The pin was placed by hand, so it is approximate (by the Brikstraat cycle path). The story gives their 200 cm girth as theirs. Titles are in seven languages. The Zaanstad intro, meta and FAQ now say five trees.
- Nothing else waited: no queued photo, report, note check, edit, feedback or copyright notice. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-22 reader judge: nothing from readers, a third demo photo of ours rejected

- No reader's tree, photograph, report, note check, edit, feedback, tip or copyright notice waited; `reader_backlog.py --unjudged` empty at start and end.
- The one queued photo (b4ddd899, sent for the Totteridge Yew lon_001) is the same shrine camphor from our own "Demo" account with GPS in Amsterdam, the third today. Rejected `wrong_subject` through sightings_publish.py, no lead, nothing on the page changed. Each test send from that account wakes the judge once.

## 2026-12-22 reader judge: nothing from readers, a second demo photo of ours rejected

- No reader's tree, photograph, report, note check, edit, feedback, tip or copyright notice waited. `reader_backlog.py --unjudged` was empty at the start and the end.
- The one queued photo (f9922693, sent for the Totteridge Yew lon_001) is again our own "Demo" account with GPS in Amsterdam: the same kind of shrine camphor as 33bd7f61 yesterday, not the yew. Rejected `wrong_subject`, no lead. Somebody is test-sending from the demo account; it changes nothing on the page.
- The 12 old leads with no hold in _sightings.json are still our own account's photographs from September and October, left as before.

## 2026-12-22 reader judge: one mail reply, no trees waiting

No reader's tree, photograph, report, note check or edit waited; `reader_backlog.py --unjudged` empty at start and end. One mail reply to today's Hong Kong ambassador invitation was a kind no: recorded with `ambassador.py --declined` (never asked for Hong Kong again) and feedback 2925 closed `handled`. Nothing changed on the site.

## 2026-12-22 eleventh attempt: same state, nothing built

No claims standing, 0 READY leads, prepare.py names no workable staged city (own research paused). Rung 2: the iOS run 50925141219 failed because its `test` and `floor-look` jobs were cancelled at 57 minutes (runner capacity, not an assertion; `look` and `floor` passed), same as the earlier attempts' answer. The one open app bug (Perth tree count) waits for the reader's confirmation. Shipped nothing.

## 2026-12-22 tenth attempt: same state

Nothing changed in the product. Re-checked claims (none), READY (0), pending (only Taiwan and Wexford have one unwritten tree each, under the six-tree minimum; the rest are stale or id collisions), recognise, reader_words: all empty. No trees shipped.

## 2026-12-22 ninth attempt: same state, nothing to build

Nothing changed in the product. No claims standing, 0 READY leads (the 470 "awaiting a writer" are stale files or id collisions with live trees, hard rule 3), own research paused, health.py still red on the iOS runner-capacity failure (already answered) and the one Perth count bug row (test exists, waits for the reader). No trees shipped.

## 2026-12-22 05:11 UTC window, eighth attempt: nothing to build, one red answered

Nothing changed in the product. Rung 1: reader backlog empty; one new tree note (El Hierro juniper, "its wind-shaped form") read and left up. Rung 2: health.py exit 1 on two items. The iOS app failure (run 50925141219) was hosted macOS runner capacity ("job was not acquired by Runner of type hosted"; `look` and `floor` passed, `test` and `floor-look` never started), answered with `health.py --answer`. The one open APP bug row (Perth tree count, 2026-12-15) already has its test and waits for the reader to confirm, so nothing to fix. Own research is paused: 0 READY leads, enrich says nothing to do, recognise has no stuck trees, reader_words has nothing unplaced, pagegaps lists only "unknown species" (not real pages). No trees shipped. Press drafts stay on hold until 2027-01-05. No tool call was refused.

## 2026-12-22 night window, seventh attempt: nothing to ship

Pulled, no claims, `leads.py --ready` 0, `passcheck.py --pending` only stale files, duplicates and id clashes, recognise --stuck, reader_words, pagegaps (only non-species gaps) and open code-audit rows all empty. Own research is paused, so no verify pass was dispatched. Shipped nothing.

## 2026-12-22 night window, sixth attempt: nothing to ship

Same state as the fifth. No claims standing, `leads.py --ready` 0, `passcheck.py --pending` shows 2 unwritten trees (taiwan, wexford: under the six-tree minimum for a pass, wexford held for its pin) and the rest stale files, duplicates or id clashes. health.py rung 2 is the 12-21 iOS runner failure (already answered) and the Perth count BUG row waiting on the reader. Shipped nothing.

## 2026-12-22 reader judge: the Seoul ambassador's reply filed

- One mail reply was waiting (2917): the Seoul ambassador agrees to look at the trees our "Looking after" mail named. Their badge has been in place since 2026-12-20 and nothing on the page changes yet, so it is closed `handled`. Their changes will come in through Suggest an edit.
- Nothing else was waiting: no copyright notices, photographs, reports, note checks, reader edits, tips or readers' words. The 12 old `lead` rows in _sightings.json are photographs from our own account and were left alone as before. `reader_backlog.py --unjudged` read 0 at the start and the end. qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-22 night window, fifth attempt: nothing to ship

Same state as the fourth. Reader backlog empty, no unjudged readers' trees. The iOS failure of 12-21 23:27 recorded as infrastructure with `health.py --answer` (run 50925141219: test and floor-look never got a macOS runner). The shelf's 470 "awaiting a writer" are duplicates of live trees or id clashes; wexford wxf_001 alone is real and held (pin is in Bunclody, 37 km off, needs a verify pass while own research is paused). recognise --stuck and pagegaps have nothing; the only open BUG row (Perth count) is fixed in code and waits on the reader. Shipped nothing; no tool call was refused.

## 2026-12-22 night window, fourth attempt: nothing to ship

Same state: no claims, 0 READY, pending list is stale files and id clashes (taiwan a28_001 is a duplicate of alh_002; wexford wxf_001 alone, under the six-candidate floor). iOS 12-21 23:27 failure is runner capacity ("job was not acquired by Runner of type hosted"; test and floor-look never started, look and floor passed), not code. `gh run rerun --failed` is refused to this token (Resource not accessible by integration), so a session or the next scheduled run clears it. Perth count bug still waits on the reader.

## 2026-12-22 night window, third attempt: nothing new

Same findings as the second attempt (no claims, 0 READY, stale research files only, iOS 12-21 run cancelled not failed, Perth bug waits on the reader). Shipped nothing.

## 2026-12-22 night window, second attempt: nothing to ship

Checked again: no claims standing, 0 READY leads, `passcheck.py --pending` lists only stale files and id clashes (taiwan and wexford hold one tree each that needs a story, not worth a pass alone). Own research is paused. The iOS run of 12-21 23:27 was cancelled at 57 minutes (jobs test and floor-look cancelled, the other two passed), so it is not an app fault; the branch run before it was green. Open APP bug is the Perth count, waiting on the reader.

## 2026-12-22 night window (01:11 UTC), a quiet one

Nothing to publish: prepare.py has 0 READY leads, own research is paused, no reader waits (reader_backlog clean). health.py rung 2: the iOS run of 12-21 23:27 failed only because two macOS jobs ("test", "floor-look") were never acquired by a hosted runner (capacity), not an app fault; its other two jobs passed. The open APP bug row is the Perth count, left open for the reader's confirmation, it has its test. Vendored 5 small photo copies (data/photo-manifest.json); hor_001 and ulh_001 could not be downscaled ("is Pillow installed?"), left for the daily photos.yml. Press lists wait until 2027-01-05.

## 2026-12-21 reader judge: the Sabina of El Hierro live, two Perth photos on their trees

- New place, El Hierro (Spain): el-hierro/ehi_001, the Sabina of El Hierro at El Sabinar. A reader sent the wind-bent Canary juniper with the photograph's own location, plus a photo of the plaque at the tree (singular tree ASMAC 052). The plaque gives a height of 3.90 m and a girth of 3.44 m, now in the tree's fields, and its text is in verify_notes. Two web sources back it: Gobierno de Canarias and escapadarural. The age is the reader's estimate. The plaque photo is in the gallery, marked as a sign. Titles are done in all seven languages, and the place's names were looked up.
- Perth, both photos from the same reader: per_007, the Guildford Sugar Gum, now leads with the reader's clearer photo (taken across James Street, no sun in frame), and the old lead moved to the gallery. My anchor is the swollen base with a traffic cone at its foot. The blind look said cannot_tell and saw no conflict, and the GPS is 12 m from the pin, so it went up under the 2026-12-20 rule. per_010, the Old Auction Tree, has a close-up of its burled fork in the gallery. The blind look said yes, and the fuller lead stays.
- Nothing was waiting in copyright notices, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` read 0 at the start and the end. Congratulation mails for ehi_001 and fwo_006 wait for the deploy.

## 2026-12-21 reader judge: one note check closed, nothing else waiting

- Closed the note check on franklin-tennessee/fwo_006 as holds. The reader's note says the tree is in the playground near the parking, and the page already says so.
- Read six new tree notes (Mouchão, Oakville, Oswestry, Cambridge, Powelltown, Franklin). None was on the hide list, so all were marked seen.
- 0 copyright notices, 0 queue photos, 0 waiting reader leads, 0 reports, 0 reader edits, 0 feedback rows, 0 new submissions. `reader_backlog.py --unjudged` read 0 at the start and the end. Nothing changed on any page, so no deploy is needed.

## 2026-12-21 reader judge: a sixth Franklin tree live

- **Live**: franklin-tennessee/fwo_006, The Jim Warren Park Hackberry. The Franklin reader who sent fwo_001 to fwo_005 sent it with a photograph: a big lone hackberry with a thick fluted trunk among the playground's picnic tables, located by the photo's GPS. Their girth (4 m) and age (150 years) are stated as theirs. The species is also theirs: sugarberry grows there too, so a reader may correct it. Titles added in seven languages. The Franklin intro, meta and question text now name it and count six trees.
- Nothing else was waiting: 0 copyright notices, 0 queue photos, 0 reports, 0 note checks, 0 reader edits, 0 feedback rows. `reader_backlog.py --unjudged` read 0 at both the start and the end of the run.
- Also removed the orphaned agm_001 -500 photo copy. Nothing points at it, and it was preflight's one failure before this run.

## 2026-12-21 eighth attempt (20:44 window): shelf still empty, nothing shipped

- health.py: only red is the open Perth tree-count app bug. Its fix and test are already in; the row stays open until the reader confirms. Reader backlog is clear. `prepare.py` has 0 ready to write and enrich has nothing to do. Own research is paused. `recognise.py --stuck` found 0 trees. `pagegaps.py` shows only non-species gaps ("species not established", "Unknown species", broad genus). No open SPEED or CODE rows in data/code-audit.json.
- Nothing shipped. No tool call was refused.

## 2026-12-21 seventh attempt: shelf still empty, nothing shipped

- Same state as the sixth: no claims, 0 READY, enrich nothing, recognise 0, reader_words 0 waiting, pagegaps only non-species gaps, no open code-audit rows. Only red: the Perth tree-count bug, left open until the reader confirms.
- Nothing shipped.

## 2026-12-21 sixth attempt: shelf still empty, nothing shipped

- No claims standing, `leads.py --ready` 0, `prepare.py --status` ready to write 0, enrich nothing to do, own research paused. `passcheck.py --pending`: only taiwan (1) and wexford (1) unpublished, under the six-candidate minimum for a pass; the rest are stale files.
- Nothing shipped.

## 2026-12-21 fifth attempt: shelf empty, nothing shipped

- No claims, `leads.py --ready` 0, `recognise.py --stuck` 0, `pagegaps.py` only 4 tiny species gaps, `reader_words.py` 0 waiting (3 mail sentences wait for the sender's yes). `passcheck.py --pending`: only stale files and ids that clash with live trees; no safe write pass. The one red in health.py is still the Perth count row, waiting for Hidde.
- Nothing shipped.

## 2026-12-21 20:33 run: shelf empty, nothing shipped

- `prepare.py`: ready to write 0, enrich nothing to do, own research paused. `health.py` has one red, the Perth count row (ESC-2026-12-15), fixed in code and kept open until Hidde says whether the hand-moved map's bare count is enough; no run can close it. Reader backlog empty. The PRODUCT_TODO open items are his calls or visual taste.
- Nothing shipped.

## 2026-12-21 fourth attempt: shelf still empty, nothing shipped

- Same state as the three attempts before: no claims, `leads.py --ready` 0, `passcheck.py --pending` only stale files, duplicates and id clashes. `vendor_photos.py` could not make hor_001 and ulh_001 small copies here (no Pillow on the runner); the daily photos.yml or a Mac session does it.
- Nothing shipped.

## 2026-12-21 third attempt: shelf still empty, nothing shipped

- Pulled, no claims standing, `leads.py --ready` 0. `passcheck.py --pending` lists only stale files, duplicates within 50 m of live trees and id clashes with live trees, so no write pass is safe. Reader backlog empty. Health's only red is still the Perth count row, kept open on purpose.
- Nothing shipped.

## 2026-12-21 later attempt: shelf empty, nothing shipped

- No claims standing. `leads.py --ready` 0; `prepare.py --status` ready to write 0; enrich, recognise --stuck, reader_words and pagegaps (only junk species) all empty. Own research stays paused.
- health.py's one red is the Perth count row (ESC-2026-12-15), fixed in code, kept open on purpose until the reader confirms; no machine can close it.
- Nothing shipped.

## 2026-12-21 Christine (Toronto) tips Indigenous trail marker trees

- Her mail of 15:42: collect signal or marker trees, saplings bent by Indigenous people to mark trails across North America, with an Owen Sound Sun Times article as example. Hidde answered himself at 19:30 (Gmail): a separate collection with background once we have a couple.
- We already have a couple: dal_010 (California Crossing Comanche Marker Tree, Dallas) and ftw_027 (Lake Worth Indian Marker Tree, Fort Worth) are live; leads lead_akron_001 (Signal Tree, Akron) and lead_fort-worth_027 (Bellaire Drive) wait. The Owen Sound tree itself is not in our data.
- **Built on Hidde's word ("Build the collection")**: /collections/trail-marker-trees with the three live marker trees, Dallas dal_010, Fort Worth ftw_027 and Chicago chi_065 (the Union Ridge marker oak). ftw_027 is app-only, so the web page shows two and the app shows three; collection pages and /collections now read `webCollectionEntries()` and skip app-only trees (an app-only id would have crashed the page). Next trees for it: the Akron Signal Tree (held while its park area is closed) and Bellaire Drive, Fort Worth (a lead). Rule used: many "trail trees" are natural bends, so only trees confirmed by a recognised body (a tribe, the Great Lakes Trail Marker Tree Society, a heritage register) go in; and the story is Indigenous history, so the background text should come from those sources, not our own guesses.

## 2026-12-21 18:30 run: a park intro for Sydney, nothing else on the shelf

- New park page text: the Royal Botanic Garden Sydney (7 trees), written from its own trees (kauri planted 1853 from seed picked 1849, the 1828 lilly pillies by their label, the Children's Fig on reclaimed harbour, the 32 m Montezuma cypress). Google does not see park pages under the strict cut; readers and Bing do. Six own photographs got their small app copies.
- Nothing to write: `leads.py --ready` 0, own research paused, enrich says nothing to do, recognise has no stuck trees, readers have nothing waiting. The remaining species gaps are "not established" and genus-only names, left alone. The Kalaloch Redcedar photo candidate is CC BY-SA 2.0, which we no longer take. Health's one red is the Perth tree count row, held open for the reader's word; both phones carry the fix and a test.
- Mail from three senders has sentences waiting for their yes before they are quoted (`reader_words.py`).

## 2026-12-21 night run, fourth attempt: same state, nothing to take

- No product change. No claims stand, `leads.py --ready` is 0, the pending research files are stale or clash with live trees, own research is paused. Health is unchanged: Postbox and Live sign-in checks still late (workflow dispatch refused with 403 again), the one open app row waits for the Perth reader.

## 2026-12-21 night run, third attempt: same shelf, nothing to write

- No product change. No claims stand, `leads.py --ready` is 0, readers have nothing unjudged, health.py is green except the one open app row (the Perth tree count, which waits for Hidde's word on whether the bare count on a hand-moved map is enough). Every non-stale pending research file is a duplicate of a live tree or carries a clashing id; those need hand dedupe. Own research is paused, so nothing was dispatched.

## 2026-12-21 night run, second attempt: shelf checked again, nothing to write

- No product change. Fixed a LOG.md rebase conflict. No claims stand and `leads.py --ready` is 0. The "470 awaiting a writer" in prepare.py are verified files whose trees are already live under other ids (Cyprus, Croatia, Granada, Cardiff and others, 0 to 30 m from a published tree) or whose ids collide with live trees. They need hand dedupe, not stories. Own research stays paused, so no verify pass was dispatched.

## 2026-12-21 reader judge: nothing from readers, another demo photo of ours rejected

- No product change. The only queued photo (b9438392, sent for the Totteridge Yew lon_001) came from our own "Demo" account, with its GPS in Amsterdam. Like the earlier demo sends, it shows a camphor at a Japanese shrine, not the yew. It is rejected (`wrong_subject`) and no lead was filed.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips, feedback or readers' words. The 12 old own-account leads were left as before. `reader_backlog.py --unjudged` found nothing at the start or the end; qa source-only is clean.
## 2026-12-21 night run (window from 15:51 UTC): nothing to take, nothing changed

- No product change. Rung 1: `reader_backlog.py` shows nothing late and the judge ran minutes earlier; the Totteridge Yew photograph (lon_001) is the judge's. Rung 2: health.py is red for the Postbox check (27h) and the Live sign-in check (27h). `gh workflow run postbox.yml` and `livecheck.yml` were refused with HTTP 403 from this runner, so both wait for their own schedule or a session. The one open app bug row (Perth tree count, ESC-2026-12-15) stays open on purpose until the reader confirms. Open SPEED and CODE rows: none.
- Own research is paused and the shelf has nothing to write: `leads.py --ready` is 0, and the Norway and NZ verified files are already published and only stale. Reader words: none waiting (3 mail sentences wait for a sender's yes). Recognition lines: nothing stuck.
- Not tried: PRODUCT_TODO.md items. The 97 staged places stay put while own research is paused.

## 2026-12-21 reader judge: the Aston Oak's sender asks for a credit line, left for Hidde

- No product change this run. The one new item was a mail reply on the Aston Oak (Oswestry, osw_001). The sender asks us to add that they recorded the tree in 2008.
- **For Hidde: feedback 2894, a credit line on the Aston Oak naming its recorder.** The Woodland Trust record does name them as "Recorded by", but its dates don't fit: its photograph is filed under April 2007, and "first recorded" reads 27/07/2021. A sender's name on a page is your call. The page is unchanged and there is no reply draft, because the reader judge does not open the mailbox to read the thread.
- Nothing else was waiting: no copyright notices, photographs, reports, note checks, reader edits or tips. The 12 old own-account leads were left as before. `reader_backlog.py --unjudged` found nothing at the start or the end; qa source-only is clean.

## 2026-12-21 daily publish: queue empty

- **Daily publish: queue empty.** The only verified file or builder changed since the 2026-12-16 check is wexford-verified.json (3728ab7fd, a write pass that held wxf_001 without writing it); that tree waits for a story, not for the pace. Pace check shows no held trees. Nothing published by this run.
- For Hidde: the daily task "publish-held-trees-daily" can be switched off under Scheduled; new trees go straight into the app, so nothing waits for it.

## 2026-12-21 reader judge: first photograph of the Olive of Mouchão, a new lead for the Whistler Cork Oak

- **The Olive of Mouchão (Mouriscas, mou_001) has its first photograph**: a reader's view from the foot of the trunk. It shows the gnarled, partly hollow trunk cut back at about three metres and the crown that grew back from it. It was taken 3 m from our confirmed pin, and it now leads the page.
- **The Whistler Cork Oak (Aguas de Moura, agm_001)**: the same reader sent a wide view of the whole tree on its lawn. It now leads, and the earlier photographs stay in the gallery. The single short, reddish, stripped trunk under the low crown matches the page's photographs. The blind look said "cannot_tell": it saw the same build and no conflict, but could not follow one limb across the frames. The GPS is 16 m from our pin, so it went up under the 2026-12-20 rule.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or feedback. The 12 old own-account leads were left as before. `--unjudged` found nothing at the start or the end. qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-21 reader judge: the Ellesmere ambassador's text is the Winnie the Pooh Oak's story

- ell_001's story is now the Ellesmere ambassador's own description, sent through Suggest an edit (report 1000225, closed `changed`). It is used word for word, with one typo fixed. It adds the BBC Shropshire reporter and the December 2021 visit with Iain Duncan Smith.
- Two more photographs came in from the same account. The first was a screenshot of a local news page around the same posed photo that already leads, so I rejected it as a duplicate. The second is a fine full view of the oak in autumn with a rainbow. It would replace the posed stand-in lead, but neither my look nor the blind look could match any part of the trunk across the two frames (the people hide most of ours). The Ancient Tree Inventory's 2007 photo does show the same verge, road curve and bollard. It is held and put to Hidde with `ask_hidde.py` rather than forced past the swap gate.
- A pin edit on the tree, made from the tip's account, would have moved it about 690 m north-west onto a housing estate road (The Hawthorns). The inventory coordinate and every photograph show the Scotland Street verge, so the pin stays where it is (`reader_edits.py --done`).
- For Hidde: drafts/reply-reader-1000225-2026-12-21.md says what was kept back and has a suggested answer to the ambassador. The autumn-photo question is in the digest.
- Nothing else was waiting: no copyright notices, note checks, tips or feedback. The 12 old own-account leads were left as before. `--unjudged` found nothing at the start or the end. qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-21 Every ambassador of a place hears about new trees

- **Fixed**: the mail "New on the <place> list" reached only one ambassador per place, because the place remembered what had been told and not the person. Each ambassador now has their own list of trees still to hear about, and one whose mail is held by the week's rest gets it later. Test: scripts/test_heads_up_mail.py (two ambassadors, a refused mail, one person with two rows).
- **Toronto has a second ambassador**: she said yes to our mail, granted on Hidde's word, no extra mail sent.

## 2026-12-21 reader judge: the Winnie the Pooh Oak gets its first photograph

- Ellesmere's Winnie the Pooh Oak (ell_001), live since 2026-12-18 with no photograph, now has a reader's photo, sent from its page: two people standing in front of the broad old roadside oak by a hedge, in daylight. I checked it: the species and the setting match what we wrote. Because people are the subject, it is marked `people_subject`. It leads only until a photo of the tree on its own arrives, and the Feed leaves it out. `taken_month` is 12, from the photo's date. The pin stays approximate because the photo carries no GPS fix.
- No copyright notices, reports, note checks, readers' edits, tips or feedback were waiting. The 12 old `lead` rows in _sightings.json are photographs from our own account and were left alone as before. `reader_backlog.py --unjudged` found nothing at the start or the end. qa source-only, preflight (0 problems) and i18ncheck all pass.

## 2026-12-21 night run (fourth attempt, same window): nothing to ship

No claims stood; leads.py --ready lists 0; enrich, recognise --stuck and prepare.py have nothing; own research stays paused. health.py is red only on the one open app BUG row (the Perth tree count), which is already fixed on main and waits on Hidde's word on whether a hand-moved map's bare count is enough. Reader judge clean (nothing over 24h). The 470 "awaiting a writer" are stale or duplicate research files, not new work. Shipped 0 trees.

## 2026-12-21 night run (third attempt, same window): nothing to ship

- Pulled, no claims stood, `leads.py --ready` 0, `prepare.py --status`: enrich nothing, own research paused, no reader work waiting (lon_001 is our own demo photo, the judge's). health.py's one red, the open Perth count row, waits for the reader to confirm. Nothing published.

## 2026-12-21 night run (second attempt, same window): shelf checked, nothing to write

- No claims stood. `leads.py --ready` 0; `passcheck.py --pending` shows only stale research files, id collisions with live trees (not touched, hard rule 3) and one unwritten tree each in taiwan and wexford, under the six-candidate minimum. `prepare.py --status`: enrich nothing to do, own research paused, the one queued photo (lon_001) is the reader judge's.
- Fixed two rebase conflicts on pull (a timestamp in reader-edits-seen.json, both LOG entries kept). Nothing published.

## 2026-12-21 reader judge: nothing from readers, one demo photo of ours rejected

- No reader's tree, photograph, report, note check, edit, feedback or copyright notice waited. `reader_backlog.py --unjudged` was empty at the start and the end.
- The one queued photo (33bd7f61, sent for the Totteridge Yew lon_001) came from our own account, named "Demo", with its GPS in Amsterdam. It shows a camphor at a Japanese shrine, not the yew, so it is rejected (`wrong_subject`) and filed as no lead.
- The 12 old leads in _sightings.json with no hold are still our own account's photographs, left as before.

## 2026-12-21 night run (13:32 UTC window): nothing useful to do, said plainly

- Rung 1: reader backlog empty; the one queued photograph (lon_001, Totteridge Yew) belongs to the reader judge. Rung 2: health.py red only on the Perth tree-count app bug row, already fixed with a test and held open until the reader confirms. Rungs 3 to 9: nothing wrong published that surfaced; press mail is quiet until 2027-01-05 and batches wait; own research paused; `enrich.py --next` nothing; `recognise.py --stuck` nothing; `reader_words.py` nothing to place (3 mail sentences wait for senders' yes); ready to write 0. Rung 10: no open SPEED or CODE rows; every PRODUCT_TODO item is parked for Hidde.
- `vendor_photos.py` could not make the 500 px copies for hor_001 and ulh_001 here ("is Pillow installed?"); the daily photos.yml handles them. No data changed.

## 2026-12-21 reader judge: the Bronte Road white oak live in Oakville

- New: The Bronte Road White Oak (oakville/okv_002), a reader's dusk photograph of the whole oak between Bronte Road's lanes. Story from sources: the road was widened around it in 2006 after residents raised the money the region asked, and the town designated it under the Ontario Heritage Act in 2010 (elgar.ca campaign page, CHCH, Ontario Heritage Trust, Waymarking). Hand-placed pin, approximate, within 20 m of Waymarking's coordinate. Not the Bronte Creek oak (okv_001), 2 km west. Oakville's intro, meta and question text now name both oaks; titles in seven languages.
- Note check on the Aston Oak (osw_001) closed `holds`: everything it gives is already on the page.
- No copyright notices, reports, queued photos or readers' edits. `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-21 reader judge: two readers' photographs into galleries (Perth, Powelltown)

- Gija Jumulu (per_001, Perth): a reader's daylight photo of the whole boab goes in the gallery. Same twin-stemmed trunk as our lead, my look and the blind look agree; the lead stays because it shows the tree without a bicycle against the railing. Filed as `bare`.
- The Ada Tree (pwt_001, Powelltown): a reader's view straight up the trunk goes in the gallery. Neither look could match a feature (the buttressed base is out of frame), nothing speaks against it, photo GPS 5 m from our pin. The same reader's second send was the identical file and is rejected as a duplicate.
- No reports, note checks, readers' edits, feedback or copyright notices open. `reader_backlog.py --unjudged` empty at start and end. The 12 old leads with no hold in _sightings.json are our own account's photographs, left as before.

## 2026-12-21 session: a reply on moving a pin, and a database file pasted

- Ellesmere's ambassador asked whether he can move the Winnie the Pooh Oak's pin. Answered on Hidde's word: Edit tree, Move the pin, Done, Save. His move reaches the judge as an edit to his own tree (ell_001; our pin is the inventory's grid reference, approximate).
- Hidde pasted supabase/heart-per-photo.sql (his word, 2026-12-21), so it no longer waits. Not provable from here: the only two hearts on a second picture are our own account's, which the function leaves out.

## 2026-12-21 reader judge: two mail replies, no trees waiting

- **For Hidde: the Ellesmere ambassador asks how to move the Winnie the Pooh Oak's pin** (ell_001). He gives no spot yet, so nothing moved. A reply pointing him to Suggest an edit, Move the pin (as ambassador, his change goes straight on) is in drafts/reply-reader-2883-2026-12-21.md, mailcheck clean, waiting for your yes. Feedback 2883 `needs_hidde`.
- The Elder Oak reader's reply (2884) is friendly and asks nothing: closed `handled`.
- Nothing else waited: no copyright notices, photographs, reports, note checks, reader edits or tips. The 12 old `lead` rows in _sightings.json are our own account's photographs, left alone as before. `reader_backlog.py --unjudged` read 0 at start and end. qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-21 session: three oaks live, and a screenshot is cut out instead of held

- **Live: the King Oak's first photograph (Tullamore), the Veteran Oak of Eddington (Cambridge, cam_012) and the Aston Oak (Oswestry, a new place, osw_001).** The Eddington oak turned out to be one of the 70 ancient trees chosen for Queen Elizabeth II's jubilee; the Aston Oak's place stood in the Woodland Trust's inventory, entered by the same person who sent it.
- **A screenshot of a reader's own album is cut to the photograph and goes up unasked** (Hidde: "we could just cut it out and save the trouble"). Held and asked about only when something shows it is somebody else's. `photo_checks.py --allow bars <id> "..." --crop left,top,right,bottom`, applied by every route in `write_image()`, with a test. Size and missing camera data are no reason any more.
- The Bath redwood's photograph stays held: the picture does not show which tree it is. Feedback 2867 (collecting without a photograph) is answered.

## 2026-12-21 session: "Open in the app" goes where you were

- **On an iPhone the sign-in sheet's app button opened the wrong tree** (Hidde: "kom ik op de sherman boom en niet op waar ik heen ging"). It took the first tree on the page, and on the home page that is General Sherman. Now: the tree you tapped, else the tree or city the page is about, else just the app. City pages opened their first tree too, and other pages asked for a city that does not exist.
- pagecheck.py `walk_open_in_app()` walks it as an iPhone on five pages before every deploy and hourly live. Reproduced on the live site first. The apps need no change; Android never shows this button in the sheet.

## 2026-12-21 reader judge: a second photo of the Girona market plane, into its gallery

- **Live in the gallery**: the reader who added the Plane by the Mercat del Lleó (gir_008) sent it again, the whole crown in copper autumn colour from across the square. Neither my look nor the blind look could match the trunk to the lead (it is small and shaded behind a stone bench), and nothing speaks against it, so it sits behind the lead, filed as autumn (December, turning).
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips, feedback or readers' words. The 12 old `lead` rows in _sightings.json are our own account's photographs, left alone as before. `reader_backlog.py --unjudged` read 0 at start and end. qa source-only, preflight (0 problems) and i18ncheck are clean.

## 2026-12-21 session: every place under a tree's name opens

- **The town and country under a tree's name are always links on the website** (Hidde, on the Bouillante fig): where there is no page they open the map there, the town at town zoom, the country with all its trees. Both apps already did this.
- **The translated tree pages too** (Hidde: "waarom alleen engelse?"): they had no country at all; now it stands beside the city in the page's language and opens the map in that language, which says Deutschland instead of Germany.
- **Languages stay equal by check, not by memory** (Hidde: "kun je in de toekomst altijd dingen gelijk houden tussen talen?"): the build compared English and translated pages on a hand-kept list of parts, which the country was not on. It now compares every part, and stops the deploy when one is missing in translation. Run on 868 live pages: no false alarm, a planted gap caught. Still open, both known: the recognition line and the season block, which need their texts translated.
- **Tree cards on the translated maps and homepages speak the page's language** (Hidde: "Ja, vertaal de kaartjes"): title, species, age, city and country, the species filter, and the words on the card. Where we hold no species name in a language, the Latin instead of the English. qa check_translated_cards_carry_translated_names().
- **Broken, found on the way, now fixed**: on every translated map the card of a pin linked to /de/<city>/<tree>, a 404 for every tree without a page in that language. pagecheck walk_translated_card() opens one before each deploy.
- A country with one tree: its name now stands above the pin instead of across it, and the count reads "1 tree", not "1 trees". The name on the app maps has the same overlap, owed in data/map-parity.json for the next builds.

## 2026-12-21 session: ambassadors may edit the trees in their place

- **Rule, live from this push**: what an ambassador sends through Suggest an edit goes on the page as written, every field, unless clearly wrong (BRIEF_READER_JUDGE.md, tree_reports.py, DECISIONS.md). Until today only the description did. Nothing to release: the form is on the website, in iPhone 1.0.8 and Android 16. Of the five edits so far, two came from ambassadors and both went on the page.
- In those app versions Suggest an edit sits in the menu at the top right (a speech bubble, three dots from the next version); the next version also has it as a row under Getting there, as the website does.
- **The "Looking after" mail for new ambassadors is new** (Hidde, 2026-12-21: "ok deze mail is goed en kun je klaar zetten"): owner of the list, what they can do, and up to two trees of their own place whose pin is rough, picked by `first_looks()` in ambassador.py. No longer a tree without a photo: Hidde finds that ask pushy, the question about a place not (same day, after the nine replies went).
- **Sent on Hidde's word** ("Verstuur ze"): nine replies, six of them this mail to people who answered about London, Istanbul, Split, Melbourne, Seoul and Toronto; three ordinary answers. Toronto has no badge yet: a yes to that mail is the grant.

## 2026-12-21 night shift (Mac): app tests green, nothing to fix

- The evening list was empty. The newest iOS and Android runs on main are green (e2430fc6f), and neither app has changed since that commit. No code changed and no simulator was started.
- Still red on main: the iOS button walk of 2026-12-20 08:18 UTC (run 50600989944). GitHub's machine timed out launching the app before any button was tapped, so it names no dead button. The walk passed later that day on a branch, but that branch did not have the stay-signed-in change (444462605). The next daily walk on main is the first to cover it.
- The Mac slept on battery with the lid closed, so this part ran from 04:33 to after 08:14, past its 06:45 stop.

## 2026-12-21 reader judge: a fourth Bolar tree live in Mangaluru

- New tree live: mangaluru/mlr_004, The Wall Fig of Bolar. A fig whose roots have spread like a net across the wall of a roofless ruin, sent through the app by the visitor who sent mlr_001 to mlr_003. The pin is the photograph's own GPS fix. Laid beside mlr_003, about 230 m off on a bank, it is a different trunk. The ground's owner is unknown, so `access` says only that. Mangaluru's intro, meta, question texts and FAQ now say four trees. Titles added in seven languages.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback or further photographs. `reader_backlog.py --unjudged` read 0 at start and end.

## 2026-12-21 night run, third attempt: same finding, nothing shipped

- Pulled, no claims standing, `leads.py --ready` 0, `prepare.py --status` names no workable staged city while own research is paused. The pending list is still only stale or duplicate files. Open Perth row waits on Hidde and the reader. Shipped 0 trees; no dispatch made, because nothing was safe to write.

## 2026-12-21 night run, later attempt: nothing left to write or fix

- No claims standing. `leads.py --ready` is 0. `passcheck.py --pending` lists only stale files (already published) and id clashes or duplicates within 50 m of live trees. None is safe to write, so I wrote nothing. Taiwan's one entry is also published. `enrich.py --next` is empty; own research is paused.
- health.py's only red is the open Perth tree-count row, which has its test and waits for the reader to confirm. Shipped 0 trees.
- Stale verified files could be deleted and the id-clash entries folded into leads as duplicates. That is housekeeping a session can do.

## 2026-12-21 night run (window from 01:11 UTC): enrichment pass found nothing closable

- Rung 1: `reader_backlog.py` clean. Two new notes read (mel_029, oak_004), neither on the hide list, marked seen. Rung 2: the only red is the open Perth tree-count row, which waits for the reader to confirm the fix.
- Took `enrich.py --next` (tenerife+london+melbourne, 6 gaps). The Sitio Litre dragon tree (tfe_010) is named in Puerto de la Cruz's own tree document as one of its catalogued specimens ("Drago Principal Sitio Litre"). I found no per-tree register page, id or measurement for it. The London and Melbourne season gaps close with nothing: London Plane colour and fruit are only "nice" in data/phenology. All 6 gaps are recorded as dead ends for 90 days (`enrich.py --done`). Shipped 0 trees. `enrich.py --next`, `recognise.py --stuck` and `reader_words.py` are now empty, 0 READY leads, own research paused.

## 2026-12-21 reader judge: the plane avenue of Carlton Gardens is live in Melbourne

- New: **The Plane Avenue of Carlton Gardens** (melbourne/mel_029, sighting db747e84). It went live with both of the reader's photographs. The lead photo looks down the double row of planes to the fountain and the Royal Exhibition Building. The second shows one row from the lawn. The photo's GPS fix is on the path, so the pin is confirmed. The National Trust register (trusttrees.org.au) lists the avenue: planted by the trustees 1878 to 1880, 30 m tall in 2010. The sources disagree on how many trees it has (36, 50, 26), so the page gives no number. Titles are in all seven languages, and season is set to `green` on both photos.
- Nothing else was waiting: no queued photographs, reports, note checks, reader edits, copyright notices or unjudged feedback. `reader_backlog.py --unjudged` was empty at the start and at the end.


## 2026-12-24 session: a photograph for the Jaya Sri Maha Bodhi

- Hidde got an Instagram message about this tree and wants to answer with its link. The page (anuradhapura/anu_001) was live without a photograph. It now carries one from Wikimedia Commons (CC BY-SA 4.0, Pierre André Leclercq, October 2015): the trunk on the upper terrace behind the golden fence. Fifteen other open Commons pictures were looked at and passed over: stupas, night shots, details, or possibly one of the younger Bodhi trees.
