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
- **Sign-in mail: the link first, the code small under it** (his word). In supabase/functions/send-email/index.ts, NOT LIVE until the function is deployed. Counted since 12-14: of 183 people who asked for a mail 176 got in, 124 with the code and 52 with the link, so both stay.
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

## 2026-12-20 night run, eighth attempt: nothing to take

- Pulled, no claims standing, 0 READY leads, own research paused, `enrich.py --next` and `recognise.py --stuck` empty. pagegaps names only unknown-species rows and one Sydney park page (strict cut keeps it out of Google). The one red in health.py is the open Perth tree-count row, which waits for the reader to confirm the fix. Shipped 0 trees.

## 2026-12-20 reader judge: one new tree held to ask who took the photo

- The Veteran Oak Tree in Eddington, Cambridge (sighting af296952): a broad veteran oak on a green among new flats, plainly worth a page. Held `doubt_photo`. The file came in at 1170 x 1157 px with no camera data, but the app sends camera photos at 1600 px, so this was a crop of a phone-width screenshot or a saved image. It also shows summer leaf in a December send. The standard mail asking whether they took it goes at the next knock (submission 2873). If they say yes, it goes live with its hand-placed pin as approximate.
- Nothing else was waiting: no queued photographs, reports, note checks, reader edits, copyright notices or unjudged feedback. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-20 night run, seventh attempt: nothing to take

- Pulled, no claims standing, 0 READY leads, own research paused, enrich has nothing to do. The pending research files are all stale, duplicates within 50 m, or id collisions with live trees; only taiwan (1) and wexford (1) are real, under the six-tree minimum for a pass. Shipped 0 trees.

## 2026-12-20 night run, sixth attempt: nothing to take

- Resolved a LOG.md rebase conflict (kept both entries). No claims, 0 READY leads, own research paused, no enrich work. Pending research files are stale or id collisions; only taiwan (1) and wexford (1) are real, under the six-tree minimum for a pass. Shipped 0 trees.

## 2026-12-20 night run, fifth attempt (23:03 UTC): nothing to take

- Same state: nothing a reader sent waits (the one photo af296952 is the reader judge's, 0 trees unjudged), 1 READY lead (that photo), own research paused, no enrich work, pending research files all stale. Health red only on the Perth count row (open BUG, waits on the reader's confirmation). Shipped 0 trees.

## 2026-12-20 night run, fourth attempt: nothing to take

- No claims, 0 READY leads, own research paused, no enrich work. Health red only on the Perth count row (waits on Hidde). Shipped 0 trees.

## 2026-12-20 night run, third attempt: nothing to take, one log repair

- Re-checked the shelf: no claims, 0 READY leads, 2 truly unpublished verified trees (Taiwan, Wexford), own research paused. Health is red only on the Perth count row, which waits on Hidde's choice about the map strip. The reader photo lon_001 stays with the reader judge. Shipped 0 trees.
- Repaired LOG.md: a merge-conflict marker pair from the last two entries was left in the file; both entries are kept.

## 2026-12-20 reader judge: one more test photo from our own account, rejected

- **Rejected**: another "Demo" upload for the Totteridge Yew (lon_001) from our own UI-test account, sent from Amsterdam. It is the same Japanese shrine camphor as the earlier test uploads, not the yew (wrong_subject). Nothing went up and no mail was sent.
- No copyright notices, reports, note checks, reader edits, tips, feedback or readers' words were waiting. `reader_backlog.py --unjudged` read 0 at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean.

## 2026-12-20 night run (22:33 UTC window): nothing useful to take

- Second attempt in the same window also found nothing: 0 READY leads, no claims standing, and passcheck --pending shows only 2 genuinely unpublished verified trees (Taiwan, Wexford, 1 each), the rest stale or id and pin clashes with live trees, so no write pass was worth dispatching. Rung 1: one reader photograph waits (Totteridge Yew, lon_001), not late, so it stays with the reader judge. Rung 2: health.py is red only on the Perth tree-count row, which has its fix and test and stays open until the reader confirms. Own research is paused, 0 READY leads, `recognise.py --stuck` is empty, pagegaps shows only generic species and one Sydney park page (outside the strict cut, so no Google value). Outreach is quiet until 2027-01-05.

## 2026-12-20 session: a tree's photograph can be pinched on its page

- **What changed (iPhone and Android, next build)**: spreading two fingers on the photograph at the top of a tree's page opens the full-screen viewer already zoomed in, as far as a double tap goes. A tap still opens it as before. A reader had asked for zoomable photographs; the viewer could zoom all along, but only behind a tap. Hidde said yes after seeing before and after ("ja, zet het inzoomen op main").
- **Checked**: PinchPhotoWalk on both phones reads the screen's pixels; unit tests on both; iOS and Android CI green on the merged branch (one Android spacing run differed on the Discover tab's live content and passed on its rerun). The reader's bug row is closed; bug_fixed_mail.py tells them it comes with the next app update.
- **For Hidde: when the next app build is on your phone, open a tree and spread two fingers on its photograph** (release.py and android_release.py print this reminder).

## 2026-12-20 reader judge: a buttressed fig in Guadeloupe goes live

- **Live**: bouillante/bou_001, The Buttressed Fig of Bouillante, a new one-tree place and our first tree in Guadeloupe. It was sent through the app with a photograph: a big fig whose roots run out in tall, wavy plank buttresses under a trunk of fused stems, in forest. The reader placed the pin by hand in the hills east of the town, so the pin is approximate. The access line says we do not know whether a path passes it or who owns the land. The species is left as Fig (Ficus sp.) for readers to name. The place has its intro, question texts and three FAQs, Guadeloupe has country names, and the tree has titles in all seven languages.
- **Rejected**: a photo sent for the Totteridge Yew (lon_001) from one of our own accounts, named "Demo" and sent from Amsterdam. It shows a big broadleaf tree on a mound with a stone lantern, not the yew. It was a test (wrong_subject).
- No copyright notices, reports, note checks, reader edits or feedback were open. `reader_backlog.py --unjudged` read 0 at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean.

## 2026-12-20 reader judge: the Bronte Creek oak gets its photograph back

- **Back on the page**: oakville/okv_001, The Heritage White Oak of Bronte Creek. Its photograph came off this morning because it had arrived as a screenshot with black bars. Its maker answered our mail that they took it themselves (mail reply 2868), so it leads the page again as the bar-trimmed copy. The bars rule is allowed for that sighting, and the lead and processed list say published.
- No copyright notices, reports, note checks, reader edits, queued photographs or waiting leads. `reader_backlog.py --unjudged` read 0 at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean. `vendor_photos.py --manifest` also made six missing -500 copies for photos from today's earlier runs.

## 2026-12-20 reader judge: a big stewartia in Amagansett goes live

- **Live**: east-hampton/ehp_007, The Stewartia on Windmill Lane. It was sent through the app by the visitor who sent the six Dayton Arboretum trees. The photograph shows a broad, bare, many-stemmed stewartia with mottled stems in a front garden, taken from the road with the phone's GPS at the tree, so the pin is confirmed. The access line says it is seen from the road and the garden is private. The reader's age (about 70) and girth (about 2 m) are given as theirs. The photo is filed as bare, December. The East Hampton intro, meta, question texts and first FAQ now count seven trees, with titles in all seven languages.
- **For Hidde**: feedback 2867. A reader cannot find a way to mark a tree visited without a photograph. That is your 2026-10-14 rule ("for now", revisit if collecting stalls), so it is closed `needs_hidde` and a suggested reply is in drafts/reply-reader-2867-2026-12-20.md.
- No copyright notices, reports, note checks, reader edits or further photographs were waiting. `reader_backlog.py --unjudged` read 0 at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean.

## 2026-12-20 reader judge: the Wedgwood Scarlet Oak gets its first photograph

- **Live**: seattle/sea_012, the Wedgwood Scarlet Oak, now has a photograph. A reader sent a daylight app photo taken at our pin. It shows the big many-limbed street oak with its last red-brown leaves, and the NE 77th St / 38th Ave NE street sign is in the frame. The tree had no photograph before, so this one leads. It is filed as bare, December. The pin was already confirmed.
- **Held**: another "Demo" upload from our own UI-test account for the Totteridge Yew (lon_001), the same Japanese shrine camphor as before, held `wrong_tree`. Nothing went up and no mail was sent.
- No copyright notices, reports, note checks, reader edits, tips or feedback were waiting. The 12 old `lead` rows in _sightings.json are our own account's photographs, left alone as before. `reader_backlog.py --unjudged` read 0 at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean.

## 2026-12-20 night run (fourth attempt): nothing to ship, checked again

- Pulled, no claims standing, `leads.py --ready` 0, `prepare.py --status` has no enrich work and own research is paused. `passcheck.py --pending` lists only stale files (already published) and entries that clash with live ids or sit within 50 m of live trees (alp, bristol, cardiff, coimbra, cordoba, croatia); those need a by-hand duplicate fold, not a story. health.py: only "Open app bugs" red, both rows wait on a reader or on Hidde (Perth count, photo pinch discoverability; branch claude/photo-pinch exists). Nothing published.

## 2026-12-20 night run (third attempt): the crash answer never matched, now does

- The build 48 crash answer written earlier was keyed on the symbolicated name, but `crashes.py` matches the raw frame (`AncientTrees+0x18b020`) and the file's `build`, so health.py kept ringing after the answer. Signature fixed in data/crash-fixes.json and data/crash-replays.json; `crashes.py` now reads `builds` as well as `build`. health.py no longer rings the crash; `crash_ledger.py --check` green.
- Shelf empty (no READY leads, 2 verified trees awaiting a writer in taiwan and wexford sit within 50 m of live trees or need no pass), own research paused. Open app bug rows unchanged (Perth count waits on the reader, pinch discoverability is Hidde's UX call). Nothing published.

## 2026-12-20 night run (second attempt, same window): nothing left to do

- Pulled, no claims standing, `leads.py --ready` 0, `prepare.py --status` has no enrich work and own research is paused, `recognise.py --stuck` empty, `reader_words.py` 0 notes, reader backlog empty, no app crash open in 14 days (the build 48 SIGKILL was answered in the earlier attempt; health.py still shows it until the push lands).
- Open app bug rows unchanged: Perth count waits on the reader, pinch-zoom discoverability is UX and Hidde's. Nothing published, nothing dispatched.

## 2026-12-20 night run (19:47 window): crash answered, nothing to publish

- Rung 2: the build 48 crash in `BottomSheet.homeIndicatorDepth` (2026-12-20 19:40) is a SIGKILL (10/9), the OS ending the process, same shape as the 12-08 kill on this build. The getter only reads the window's safe-area inset, so no code fix; answered in data/crash-fixes.json (no cause found, a repeat rings again; a Mac session can read the termination reason). No server cause.
- The two open app bug rows stay held: Perth count waits on the reader, pinch-zoom discoverability is UX and Hidde's.
- Rung 1: one new tree note (Faculty Glade Buckeye, "Chill secluded peaceful spot"), nothing for the closed list, marked read. Reader backlog empty.
- Rungs 5 to 9: `leads.py --ready` 0, enrich nothing to do, `recognise.py --stuck` empty, `reader_words.py` 0 notes (3 mail sentences wait for the sender's yes), pagegaps shows 4 species and 1 park intro but no new page types are due while recovery holds. Own research is paused, so nothing was dispatched.

## 2026-12-20 session: where Android stutters, measured, nothing changed yet

- **Why**: Play Console says 11.93% of Android sessions have too many frozen frames, against 1.95% at similar apps (Hidde: "Zoek het uit").
- **Measured** on build 16's source, shrunk as for Play, Android 17 emulator: panning the map, scrolling a tree page and Discover never held the screen for 100 ms. Every cold start did: the first frame held it 240 to 490 ms, often followed by one or two frames of 100 to 180. Opening a tree page: two of about 105 ms. A cheap phone is several times slower, so the start is the likely place for a frame over 700 ms. Not proven on a real phone.
- **Ours in it**: HeroCover unpacks its photograph (1.3 MB, 1320 x 2868) on the main thread in the first frame; on a background thread the median first frame fell about 15% (390 to 334 ms, and 329 to 274 with code prepared ahead; six starts each, noisy). The app ships only the libraries' baseline profile, none for its own code; preparing it ahead took the median from 390 to 329. About half of the first frame is Android's own drawing start-up.
- **Also seen, once, one phone**: 6 s freeze at the sign-in wall inside Google's account sheet call (GoogleOneTap.offer runs on the main thread).

## 2026-12-20 reader judge: the Faculty Glade Buckeye gets its first photographs

- **What changed**: a reader's four photographs of the Faculty Glade Buckeye (Oakland/Berkeley, oak_004) are on its page. Until now the tree had no photograph. The lead shows the whole gnarled, hollowed trunk on the lawn by the path. Three more from the path side went to the gallery, each recorded as the same trunk. All four are filed as bare (December, `season_seen` bare).
- **Pin**: the photograph's GPS stands on Faculty Glade, while our approximate pin lay 475 m west of it, past the 300 m automatic limit. I looked at the photos (glade lawn, path, lamp posts, as in the recognition line) and moved the pin by hand to the fix. It is now confirmed, with a `pin_source` note saying why.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or feedback. The 12 `_sightings.json` leads without a hold are still our own account's photographs from September and October. `--unjudged` read 0 at the start and at the end. qa, preflight (0 problems) and i18ncheck are clean.

## 2026-12-20 session: Google Play's crash numbers are read directly

- **Now**: `app_crashes.py --rate` prints Google's crash and freeze share per Android build beside Apple's and ours (scripts/play_vitals.py, Play Developer Reporting API, read-only, Mac only; Hidde enabled it and signed in). Hidde: "moet jij niet direct aan die api zitten?", "Ja, zet maar op".
- **What it says**: 0.00% crashed and froze on builds 13, 14 and 15; no problem listed on any build. Build 16 has no numbers from Google yet (too few phones a day that share data), which is not zero.
- **Found in Play Console**: 11.93% of sessions have too many frozen frames, against 1.95% at similar apps. No split by version or phone yet; the numbers seem to date from before build 16. Not in the API, cause unknown, nothing changed.

## 2026-12-20 night run (third retry): nothing to publish

- Pulled, no claims, `leads.py --ready` 0, `--pending` only stale files, duplicates and id clashes. `recognise.py --stuck` empty, `reader_words.py` 0 notes (3 mail sentences wait for the sender's yes), no open BUG/SPEED/CODE rows in data/code-audit.json, enrich nothing to do. Nothing dispatched: nothing workable while own research is paused.

## 2026-12-20 night run (second retry): nothing to publish

- Pulled, no claims, `leads.py --ready` 0, `passcheck.py --pending` only stale files, 50 m duplicates and id clashes. `prepare.py --status` enrich: nothing to do; own research paused. Reader backlog empty, health red only on the two held app bug rows (Perth count waits on the reader; zoom discoverability is UX, Hidde's). Nothing dispatched, because nothing was workable.

## 2026-12-20 night run (retry attempt, 117 min left): nothing to publish

- Pulled, no claims standing, `leads.py --ready` is 0, `passcheck.py --pending` lists only stale files, 50 m duplicates and id clashes (not safe to merge), plus taiwan (1) and wexford (1), both blocked as in the entry below. No write pass dispatched: nothing to write.
- `health.py` still red only for the two deliberate bug holds (Perth count waits on the reader; zoom discoverability is UX, Hidde's). Nothing else on the ladder is open while own research is paused.

## 2026-12-20 night run (15:34 window): nothing to publish, small photo copies made

- Rung 1: six new tree notes read (Greenbank beech, Barnes oak, Sitio Litre dragon tree, Rotterdam wingnut, Chadds Ford red oak, Seoul ginkgo), none for the closed hide list, marked read. Note checks and the reader backlog were empty.
- Rung 2: `health.py` is red only for two open app bugs, both deliberate holds. The Perth tree count waits for the reader to confirm the fix. The "pinch to zoom is hard to find" row is a visible UX change and waits for Hidde (it has no test yet). No SPEED, CODE or web rows are open.
- Nothing else on the ladder had work. The shelf holds no READY lead and no enrichment, and own research is paused. The only unpublished verified trees are taiwan (1) and wexford (1). The Wexford lime's pin is in Bunclody, 37 km north of the town its name says, and it needs a verify pass that the research pause does not allow. Recognition lines, page gaps (a Sydney park page, generic species) and PRODUCT_TODO.md hold only parked items.
- Done: `vendor_photos.py` made 33 small copies for readers' new photographs (the app's images start failing without them) and committed them. `hor_001` and `ulh_001` could not be downscaled ("is Pillow installed?"); the daily photos.yml will retry them.
- No tool calls were refused.

## 2026-12-20 reader judge: a big beech in Greenbank Cemetery, Bristol, live; the Barnes Common woodland oak's pin moved

- **Live**: bristol/bri_027, The Greenbank Cemetery Beech. It comes from one app photograph with a GPS fix from the phone, so the pin is confirmed. The photo shows a wide European beech standing alone among the graves, bare in winter, its short trunk dividing low into a great fan of limbs. There is no register entry within 100 m and no article within 300 m. The story is one sentence, with the reader's 4.5 m girth given as theirs. Their note becomes their own note on the page. Bristol now has 27 trees, and its intro and meta say so. Seven titles added, and the photo filed as bare winter in December.
- **Pin moved**: london/lon_093, The Woodland Oak of Barnes Common. Report 1000224 came from the account that added the tree: it stands about 50 m north-east of the Elder Oak, not about 475 m east. Since it is their own tree, their move is taken. The pin is approximate, because the Elder Oak's pin is hand-placed too, and the story's distance now matches. The report had their own words, so no standard mail went; it was closed `holds`. The tree had gone live today without a `verified_sources` line, which failed preflight. It now names the reader's app submission, as Ivy Hatch does.
- No note checks, reader edits, feedback or copyright notices were waiting. `reader_backlog.py --unjudged` was empty at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean.

## 2026-12-20 reader judge: an old sweet chestnut at Ivy Hatch, Kent, live

- **Live**: ivy-hatch/ivh_001, The Gnarled Chestnut of Ivy Hatch, a new one-tree place in Kent. It comes from one app photograph, which carries its own GPS, so the pin is confirmed. The photo looks up a veteran sweet chestnut: spiral-ridged bark, big burrs and a stag-headed top putting out new shoots, with a yew hedge and lawn behind. There is no register entry within 100 m and no source names the tree. The spot is about 200 m from Ightham Mote, but no source places the tree there, so the page does not claim it. The story is short, and the access line says we do not know whether the ground is open (Hidde, 2026-12-07: unsure goes live). Seven titles added, the photo filed as bare winter, and city names resolved (Ightham). With one tree, the place gets no page of its own.
- No reports, note checks, reader edits, feedback or copyright notices were waiting. `reader_backlog.py --unjudged` was empty at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean. The congratulation mail waits for the deploy.

## 2026-12-20 reader judge: one note check closed, nothing else waiting

- A note under london/lon_093 (Woodland Oak of Barnes Common) was flagged `given`. It gives an age of about 200 years, and the page already shows that as the reader's estimate. The rest of the note describes the tree, so the check was closed `holds` ("already on the page"). The note stays on the page as it is.
- Nothing else waited: no copyright notices, photographs, reports, reader edits, tips, feedback or readers' words. The 12 old `lead` rows in _sightings.json are our own account's photographs, left alone as before. `reader_backlog.py --unjudged` read 0 at start and end. qa source-only is clean.

## 2026-12-20 reader judge: a second Barnes Common oak live

- **Live**: london/lon_093, The Woodland Oak of Barnes Common, from four app photographs by the reader who sent the Elder Oak (lon_060) two days ago. It is a broad old oak beside a woodland path, about 475 m from the Elder Oak. Its ivy-wrapped trunk opens low into a wide V of great limbs, with a broken limb standing up in the fork. The reader placed the pin by hand, so it is approximate. The age, around 200 years, is the reader's estimate. Their girth of 130 cm stays off the page: it does not fit the trunk and may be a diameter, as with the Elder Oak (recorded in verify_notes). The story is short and keeps to what we know. All three further photographs went in the gallery as the same trunk (the broken limb in the fork). The whole-tree view was not swapped in as lead, because the blind look said "cannot tell". The first frame leads and shows most of the tree. Seven titles added, every photo filed as bare winter.
- No reports, note checks, reader edits, feedback or copyright notices were waiting. `reader_backlog.py --unjudged` was empty at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean. The congratulation mail waits for the deploy (the knock sends it).

## 2026-12-20 reader judge: the Coopers Field Turkey Oak gets its first photograph

- **Live**: cardiff/crd_006, the Coopers Field Turkey Oak in Bute Park, now has a photograph. A reader sent a daylight app photo from the north end of Coopers Field. It shows a massive, deeply fissured oak trunk with bare crowns above it and fallen oak leaves underfoot. The tree had no photograph before, so this one leads. The pin moved 35 m to the reader's GPS fix and is now confirmed. The tree already had a web page, so the Bute Park count stays at 7.
- **Held**: another "Demo" upload from our own UI-test account for the Totteridge Yew, sent from Amsterdam. It shows a Japanese camphor at a shrine. It is test data, so nothing went up and no mail was sent.
- No reports, note checks, reader edits, feedback, copyright notices or new reader trees were waiting. `reader_backlog.py --unjudged` was empty at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean.

## 2026-12-20 reader judge: a Bute Park dawn redwood photographed, a Taormina stone pine live

- **Live**: cardiff/crd_011, the Sunken Lawn Dawn Redwood in Bute Park, has its first photograph: a reader's daylight app photo of the whole tree, with its buttressed trunk and the last rust-coloured needles of December. The pin moved 26 m to the reader's GPS fix and is now confirmed. The photo brings the tree onto the web, so the Bute Park page now says "7 to Find".
- **Live, new place**: taormina/tao_001, The Stone Pine over the Taormina Terrace, from a reader's app photograph. It shows a big umbrella pine leaning over a cobbled garden terrace with a balustrade above the sea. The reader placed the pin by hand, so it is approximate. OpenStreetMap puts the pin on the Scesa Bastione steps, about 150 m west of the public Villa Comunale park. We cannot tell whether this garden is open, so the access line says so (rule of 2026-12-07: when unsure, it goes live). The reader gave a girth of 15 m, far beyond what the photo shows, so it stays off the page and is recorded in verify_notes. The short story keeps to what we know. The tree has its seven titles. It is a one-tree place, so it gets no place page.
- No reports, note checks, reader edits, feedback or copyright notices were waiting. `reader_backlog.py --unjudged` was empty at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean. The congratulation mail for Taormina waits for the deploy (the knock sends it).

## 2026-12-20 reader judge: the Totteridge Yew gets a whole-tree lead

- **Live**: london/lon_001, the Totteridge Yew, has a reader's daylight app photograph of the whole yew in St Andrew's churchyard, taken 32 m from our pin. It now leads; the earlier lead, a person posing under the tree, moves to the gallery. Their second photo, from closer, is in the gallery too. I matched it as the same trunk by the hollow, many-stemmed trunk and the two scalloped headstones at its foot. The blind look could not see the trunk in the wide frame and said "cannot tell"; nothing spoke against the match, so it went up.
- **Note check closed**: the note on tenerife/tfe_010, Sitio Litre, closed `holds`. The entry fee and "oldest and largest dragon tree of Puerto de la Cruz" are already on the page. The note's island-wide claim stays the reader's own, since Icod's dragon tree is larger.
- No reports, reader edits, feedback, copyright notices or new reader trees were waiting. `reader_backlog.py --unjudged` was empty at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean.

## 2026-12-20 reader judge: the Bute Park Wellingtonia gets its first photograph

- **Live**: cardiff/crd_008, the Bute Park Wellingtonia, now has a photograph: a reader's daylight app photo of its red-barked trunk in the Blackweir woodland, 11 m from our pin. The tree had no photograph before, so this one leads, and the pin moved to the reader's GPS fix (now confirmed). The photo brings the tree onto the web, so the Bute Park page now counts six trees and its title says "6 to Find".
- No other photographs, reader trees, reports, note checks, reader edits, feedback or copyright notices were waiting. `reader_backlog.py --unjudged` was empty at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean.

## 2026-12-20 reader judge: a Tenerife dragon tree live, a Seoul ambassador

- **Live**: tenerife/tfe_010, The Dragon Tree of Sitio Litre in Puerto de la Cruz, from a reader's app photograph. The pin is the photo's GPS fix, which agrees with the garden's coordinate. Its plaque, photographed too and now in the gallery as a sign, gives 320 years. Spanish Wikipedia calls it the town's largest and oldest dragon tree. The Tenerife texts (English and the kept Spanish overlay) now count five trees, and the tree has its Spanish entry and seven titles.
- **Held**: another "Demo" upload from our own UI-test account for the Totteridge Yew (lon_001), the same camphor picture as before. Nothing went up and no mail was sent.
- **Ambassador**: the Seoul reader who added the Olympic Park ginkgo said yes by mail, so the Seoul badge is granted. The welcome mail could not go from this runner (no mail credentials); `ambassador.py --welcome-missing --send` on the knock sends it.
- For Hidde: two mail replies have draft answers. drafts/reply-reader-2845-2026-12-20.md answers the new Seoul ambassador's question about what the role lets them do. drafts/reply-reader-2846-2026-12-20.md is for the London arborist, who offers to measure a second oak. An earlier unsent draft to the same person exists (reply-mike-elder-oak-2026-12-19.md), so send only one of the two.
- No open reports, note checks or reader edits. `reader_backlog.py --unjudged` was empty at start and end. Preflight 0 problems, i18ncheck clean, qa source-only clean.

## 2026-12-20 (session with Hidde): no breadcrumb above a tree's name

- **Changed**: the line "Home › Italy › Trieste" is gone from tree pages, every language, phone and desktop. City and country stand as links under the name. The breadcrumb in the code for Google stays, and city and country pages keep the visible one. Blueprint v1.29, CONVENTIONS.md "Under the title".

## 2026-12-20 (session with Hidde): you stay signed in until you sign out

- **Why**: Hidde had to sign in often. We never sign anybody out after a time, but three faults of ours asked again. Which of them he met is read from the code, not from his account.
- **Changed, website, iPhone and Android**: signing out ends this device's session only; it ended every session of the account, so one sign-out on a test phone signed out the rest.
- **Changed, website**: an open tab renews its session by itself, every minute in view and on coming back to it. It did so on load only, so after an hour the next tap asked to sign in. Two tabs no longer spend the same refresh token.
- **Changed, Android**: only Supabase's own refusal signs the phone out, as on the iPhone since 2026-10-08; a busy server or a hotel's wifi page no longer does.
- **When**: the website with this deploy; the apps with their next build.
- **Tests**: `walk_stays_signed_in()` in pagecheck.py (before every deploy; it failed on the live pages and passed with these scripts in their place), AccountTest.kt, FailureTests.swift, qa `check_sign_out_is_for_this_device()`.
- **Not checked**: whether Supabase has a maximum session length switched on; the management token no longer works.

## 2026-12-20 (session with Hidde): the share button shows again for people with an ad blocker

- **Changed**: Hidde saw no share button on a tree page in his Chrome, which runs Adblock Plus. The button was on the page, but its class, `share-btn`, is on Fanboy's Social and Annoyance lists, which hide social buttons on every website. It is `send-btn` now, on tree, city and map pages. Looks and behaviour are the same.
- **Check**: `check_no_control_wears_a_name_ad_blockers_hide()` in qa.py. All our other class names were compared with EasyList, Fanboy's Social and Annoyance and the Dutch list: only the cookie bar is on one, left as it is.

## 2026-12-20 night run (fourth attempt): Seoul ginkgo enriched

- Enrichment pass rome+madrid+seoul (verify agent, 7 gaps in 3 trees): seo_009 (Olympic Park Ginkgo) gets its register entry (protected tree 서24-2, list no. 209, read through the Korean Wikipedia copy of Seoul's list) and a November best_time (ginkgo.json: worth the trip). mad_020 not closed (no evidence it is the registered Retiro eucalyptus, which stands elsewhere in the park); rom_035 not searched. Remaining gaps recorded as dead ends for 90 days. Preflight 0 problems. Open app BUG rows unchanged (need a device or Hidde).

## 2026-12-20 night run (third attempt): nothing to publish

- No claims standing. leads.py --ready: 0. passcheck --pending: only two unpublished verified trees without a duplicate or id clash (taiwan 1, wexford 1), too few for a write pass; every other file is stale or flagged duplicate. Own research paused. health.py: the deploy "failure" is the older run, the head run is pending (the rest cancelled by newer pushes). Open app BUG rows: Perth count (waits for the reader) and pinch-zoom discoverability (UX, waits for Hidde). Nothing shipped.
## 2026-12-20 (session with Hidde): a place with one tree opens the map from the search

- Searching Etoy on the website opened its tree's page, because a place with one tree has no page and its address redirects to the tree. The row now opens the map on the place with that tree on it, from every search field, recent searches included. The phones already did this.
- Links and Google keep the redirect. qa fails a search row that points at such a redirect.

## 2026-12-20 night run (second attempt): nothing to publish

- Resolved a LOG.md rebase conflict, pushed. No claims standing. leads.py --ready: 0, own research paused, so no write or verify pass to dispatch. Deploy on head was building (the 11:07 failure predates later commits). The two open app BUG rows need a device or Hidde's word on discoverability, so left open.

## 2026-12-20 (session with Hidde): the ambassador mail about new trees asks one question

- **Changed**: the mail an ambassador gets when their list grew is now in Hidde's words: "since you're Baarn ambassador", and "What do you think of the new trees, are they worth the detour?" in place of the three tasks. One new tree gets the same question in the singular. `heads_up_body()` in ambassador.py, scripts/test_heads_up_mail.py.

## 2026-12-20 (session): a screenshot is asked about while somebody adds it

- **The website asks "Did you take this photo yourself?" when a chosen picture looks like a screenshot** (Hidde: "Ja, doe het"). Yes trims the black bars and the photo goes on as usual; no leaves it out. Both apps carry the same in their next build.
- The photographs of Reelig Glen and the Heritage White Oak of Bronte Creek came off until their makers say yes. Oakville's reader gets the standard question at the next knock. Reelig Glen's has not been asked: they had mail from us on 18 and 19 December, and the week's rest holds.
- The server's own check now also sees a screenshot with a home bar or album buttons at the edge; it had missed the Fortingall one.

## 2026-12-20 session: the stores' own crash numbers belong to every answer about a build

- **Why**: Hidde doubted "0 crashes" on iPhone build 52 and Android 16, rightly. Our own count only hears from a phone that opens the app again: 17 of 69 on 52 and 43 of 135 on 16 had. 19 phones sent one "app opened" and nothing more; that share is about what earlier builds had, and none of them has come back yet. Updating store build 6 to store build 16 on an Android 17 emulator and starting it five times went fine (signed out).
- **Now**: `app_crashes.py --rate` prints Apple's own crash count under ours (App Crashes report, `asc_downloads.store_crashes()`) and the Play Console vitals link. Apple shows none after 2026-12-01 (1.0.5, 14 crashes on 7 devices). Rule in CLAUDE.md, rung 2.
- **Not read**: Play Console's Android vitals; Claude in Chrome was not connected.
- **Rule**: every proposal first answers whether it is needed and whether it is the convention (CLAUDE.md, Design-time checks).

## 2026-12-20 (session with Hidde): fifteen held photographs went up, and an unmatched trunk is no longer a reason to wait

- **On their pages now**: five trees of the Royal Botanic Garden in Sydney (nine photographs), the weeping beech of Helfenberg (two, the whole tree in autumn), the Marylebone Elm, and as the new lead the Abbotsford Convent oak, the Lichtensteinallee plane and the ahuehuete of the Retiro. The elm in Central Park, the Redford redwood and the hollow yew of La Lande-Patry stay as they were.
- **The rule** (Hidde: "if there is no real reason for doubt i would say put it up", "unless the gps data says something contradictory"): a trunk neither judge can match goes up; only a look that sees two different trees, or a GPS fix further from our pin than one tree explains, holds it. `against()` in sightings_publish.py, scripts/test_same_trunk.py.
- The digest's photo questions now say who sent it, how long after the lead and how far from our pin (ask_hidde.py).
- **A photograph that was not the reader's came off the Fortingall Yew**: it came in as a phone screenshot, and TinEye found the same picture on bbc.com from October 2023. The tree keeps its seven others.
- Open: two more photographs that came in as phone screenshots (Oakville, Reelig Glen). TinEye knows neither, which proves nothing.
## 2026-12-20 night run (11:35 UTC): checked, nothing to publish

- Rung 1: reader backlog clear. Rung 2: health.py flagged the 11:07 deploy failure and 2 open app BUG rows. The log of the failed run was gone (`gh run view --log-failed`: log not found). The deploy on the newest head (50620267701) passed preflight, build, qa and the feed check; the Chrome step was still running when I stopped. The failure was most likely superseded. The open bug rows are the Perth count (waiting on the reader) and photo pinch (UX, waits on Hidde).
- Own research is paused and prepare.py shows 0 READY leads, so no tree work. No pass dispatched, no tree added.

## 2026-12-20 session: the quality line worked through

- **Website photos**: the visitors row on the home page told the browser its 191 px tile was 320 px wide, so a laptop fetched the 800 px file (kns_001, 489 KB). It now names the tile's own size, and qa refuses the old one. In the Feed a file too small for a tile gives way to a sharp frame of the same send (`best_frame`, test added): the Daintree fig shows the reader's 1200 px photograph instead of their 194 px one. That frame has a man standing beside the tree; it carries no `people_subject`. The tree's page is unchanged.
- **Library alerts**: all three were `css-what` 7, which svgo (through astro) still asks for, and no astro release or open Dependabot branch changes that. An npm override takes 8.1.0, the same code as an ES module. The astro and supabase-js branches fix no alert and stay open.
- **Perth 13/14**: cause found. The reader is on Android, the map's strip counts the trees in view, and their own tree in Toodyay was the only other tree within 200 km. A searched place reads "14 trees in Perth" from the next app builds; a map moved by hand still shows the bare count. The row stays open, so no "fixed" mail goes out.
- **Zoom on photographs**: built on both phones on the branch `claude/photo-pinch` (pinch the photograph on the tree's page), with a real-gesture test on each. Not on main.
- For Hidde: yes or no to pinching the photograph on the tree's page (branch `claude/photo-pinch`).
## 2026-12-20 Taps in the weekly mail are counted (session)

- Hidde: "hoezo kunnen we niet beter meten of mensen bv app opende", then "Ja, bouw het". The website counts every visit from the mail without cookies (`mail_arrived`, day and part of the mail, never who), live with the next deploy. iPhone and Android record `mail_open` with the same two facts and reach people with the next build of each; `weekly_mail.py --report` shows both, plus what those phones did in the half hour after. Mail opens stay unmeasured: that needs a tracking pixel.

## 2026-12-20 reader judge: a second, bigger eucalyptus in the Retiro live

- New in the product: The Broad Eucalyptus of the Retiro (madrid/mad_020), with the reader's photograph as the lead. They sent it as a photo of the White-Trunked Eucalyptus (mad_019), but the picture shows a different tree: a broad, heavy crown and a roped-off base, where ours is one slim stem. The blind second look also said it is not the same tree. Pin approximate: the send carries no GPS kind. Madrid now has 20 trees and the Retiro 11; the FAQ, the park title, meta and intro and the Spanish overlay say so. Titles in seven languages.
- A photo from our own UI-test account (a camphor sent as the Totteridge Yew, from the test phone's Amsterdam point) is held `no_location`, test data, no mail.
- Nothing else waited: no copyright notices, reports, note checks, edits or feedback. `--unjudged` was empty at the start and the end.

## 2026-12-20 First weekly tree mail: numbers, and two repairs (session)

- The first issue went on Friday 18 December between 17:14 and 17:20 to 75 accounts, 73 of them strangers. After two days: nobody unsubscribed, nobody did anything with a tree from their mail, two taps seen on the website (cookie bar accepted only).
- Broken and fixed: the six favourites were not picked by the eye. The knock starts the run as a bot and the picking step refused it, so the six most hearted went (the fallback). `allowed_bots` in weekly-mail.yml, with a test.
- `--report` no longer counts our own accounts; Hidde's agency account joined data/our-accounts.json. `mail_brake.py --bounced` also stores what Resend held back (suppressed).

## 2026-12-20 reader judge: a leaning pine in Etoy live

- Live: **The Leaning Pine of Etoy** (etoy/ety_001), a new one-tree place in Vaud, Switzerland. It is a tall pine leaning out over a street corner by the village church, with its crown above the roofs. The reader's device GPS fix gives a confirmed pin. Both of their photographs are up and show the same tree (my look and the blind look both say yes). The front-lit one leads and the backlit one is in the gallery. The reader called it a Scots pine, but the upper bark is grey, not orange, so the species stays "Pine (Pinus sp.)" and the page asks. The age, 80 to 130 years, is the reader's estimate. Titles are in seven languages.
- No copyright notices, reports, note checks, reader edits or feedback were open. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-20 reader judge: a Rotterdam wingnut live, two photographs of mapped trees asked of Hidde

- Live: **The Wingnut on the Statensingel** (rotterdam/rot_019), a big low-limbed Caucasian wingnut by the water at the east end of the Statensingel in Blijdorp. It is the reader's photograph, with a hand-placed pin marked approximate. Titles are in all seven languages, and the meta now says 18 locations.
- Held: two app photographs, one for the Madrid ahuehuete (mad_001; the trunk is hidden behind topiary) and one for the Marylebone Elm (lon_014; bare winter crown from another angle). Neither my look nor the blind look could match a part of the tree, so both are in the digest via `ask_hidde.py` and stay held until he answers.
- For Hidde: two side-by-side photo questions in the digest (Madrid ahuehuete, Marylebone Elm).
- No copyright notices, reports, note checks, reader edits or feedback were open. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-20 night run, fifth attempt (window from 10:08 UTC): nothing shipped

- `prepare.py`: enrich nothing to do, 0 READY leads, own research paused. `health.py` is red only on the same two open app BUG rows: Perth count (fix and test in, waits for the reader to confirm) and photo-viewer discoverability (a visible UX change, Hidde's call). Reader backlog empty. Press stays quiet until 2027-01-05. Nothing dispatched; did nothing useful to the product.
- For Hidde: the Mac's morning package (ochtendpakket, qa, pers) shows as missing at session start. This runner cannot run those tasks.

## 2026-12-20 night run, fourth attempt: same finding, nothing shipped

- Pulled, no claims, 0 READY leads, `--pending` still only stale, duplicate or id-clash files (wexford and taiwan under the floor or duplicate). Also checked recognise --stuck (0), reader_words (0 notes waiting; 3 mail sentences wait for the sender's yes), pagegaps (species pages stay noindex under the strict cut; one park page, Sydney, is a new-page call for Hidde). Open app BUG rows unchanged: Perth count waits on the reader, the photo-viewer discoverability is a visible UX change for Hidde. Nothing dispatched; did nothing useful to the product.

## 2026-12-20 night run, third attempt: same finding, nothing shipped

- Pulled, no claims, 0 READY leads, every `--pending` file stale or duplicate, enrich nothing to do, reader backlog empty, health's only red is the two open app BUG rows (one fixed and waiting on the Perth reader, one a visible UX change that waits for Hidde). Own research is paused, so nothing was dispatched. Did nothing useful to the product this attempt.

## 2026-12-20 night run, second attempt: still nothing to ship

- Rechecked as asked: no claims standing, 0 READY leads. Every file in `passcheck.py --pending` is either stale (already published) or flagged as a duplicate of a live tree or an id clash. The only real unpublished entries are wexford (wxf_001, one tree, under the six-candidate floor) and taiwan (a28_001, a duplicate of alh_002). Own research is paused, so nothing was dispatched.
- Open app bug rows are the same two as in the earlier entry. Neither can be fixed by a run.

## 2026-12-20 night run (window from 09:52 UTC): nothing to ship, no content lane had work

- Did nothing useful to the product this window, and I say so plainly. `prepare.py`: enrich says nothing to do, 0 READY leads, own research paused. The 470 "awaiting a writer" trees are the held ones with no photograph or confirmed pin, so I did not merge them.
- Rung 1: nothing waiting for the night run (reader judge ran 0.3 h ago, backlog empty). Rung 2: health.py is red only on two open app BUG rows. The Perth tree-count row has its fix and test and waits for the reader to confirm. The "pinch to zoom is hard to find" row is a visible UX change that waits for Hidde's word. Rung 4: press stays quiet until 2027-01-05 and batches wait. Rung 7: the one photo candidate is CC BY-SA 2.0, which `licence_ok()` refuses. The `recognise --stuck` and `reader_words` lists are empty.
- `vendor_photos.py` could not make the two missing small copies (hor_001, ulh_001): "could not downscale (is Pillow installed?)". It is a runner gap, and the daily photos.yml covers it.
- The session-start hook says the Mac's morning package (ochtendpakket, qa, pers) did not run. This GitHub runner cannot run those scheduled tasks.
- For Hidde: the morning package is missing from the Mac's night shift.

## 2026-12-20 reader judge: the Lichtensteinallee plane's winter photograph waits for Hidde (berlin/ber_058)

- A reader sent a winter photograph of the Plane Tree of Lichtensteinallee from the app. It shows the whole bare tree, and their GPS fix is 7 m from the register point. Our lead is a Commons shot straight up into the canopy, so there was no trunk to compare against. I added a CC0 Commons snow photograph from the same photographer's series of this Naturdenkmal to the gallery; it shows the whole tree in winter. I read the reader's photo, our lead and the snow photo as the same trunk: a long low limb with an elbow and a pale villa behind. The blind look said "cannot tell" twice, the second time with the snow photo on its sheet. So the photo is held as `doubt_photo` and the question is in the digest (`ask_hidde.py`). If he says yes, it goes up as the lead.
- For Hidde: one photograph question in the digest, the Berlin Lichtensteinallee plane.
- Later, for a session: swap our upward canopy lead for the Commons snow photo (`lead_photo.py --compare`/`--swap` with the blind look). This run left it alone.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-20 reader judge: first photograph of the Tiergarten giant sequoia (berlin/ber_010)

- The Giant Sequoia of the Tiergarten in Berlin has its first photograph. A reader sent it from the app on an overcast December day: the whole tree, its fibrous red bark and flared base, with the register tag on the trunk. Their GPS fix is 1 m from our confirmed pin. The page had no photograph to compare it with, so it is now the lead. It is an evergreen, so it is not filed under a season. The tag is too small to read in the photograph.
- Nothing else was waiting: no copyright notices, no reports, no note checks, no reader edits, no feedback and no further photographs. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-20 reader judge: the Olympic Park ginkgo in Seoul live (seoul/seo_009)

- A reader's ginkgo on the Mongchon Fortress path in Seoul's Olympic Park is live, pinned by the photo's GPS. The Songpa-gu protected-tree board in the photograph is read into the page: it was 530 years old when it was protected in 1968, and it is 17.5 m tall and 600 cm round. Seoul Mediahub is the second source for the protected ginkgo on that path. The reader's whole-tree photograph leads, after the blind trunk check said yes. Their first photograph is in the gallery, and two identical files were left out as duplicates. Titles are done in seven languages.
- Nothing else was waiting: no copyright notices, no reports, no note checks, no reader edits and no feedback. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-20 night run, fourth attempt: same result

- Pulled, no claims, 0 READY, prepare.py status: enrich nothing, own research paused, stale research files only. Health red only on the two open app BUG rows (Perth count unreproduced, photo viewer discoverability a visible change), neither doable from this runner. Shipped nothing.

## 2026-12-20 night run, third attempt: same result

- Re-ran the ladder: no claims, 0 READY, enrich nothing, recognise and pagegaps empty, own research paused. Health red only on the same two app BUG rows (Perth count, photo viewer discoverability), both waiting on someone else. Shipped nothing, dispatched nothing.

## 2026-12-20 night run, second attempt: still nothing on the ladder

- Pulled, no claims standing, 0 READY leads, `recognise.py --stuck`, `reader_words.py` (3 mailed sentences wait for the sender's yes) and `pagegaps.py` (species gaps are unknown species, the one park gap is a noindexed page type) all empty. Own research is paused. Health is red only on the two open app BUG rows, neither a run's (Perth count waits for the reader, photo viewer discoverability waits for Hidde). The photos-live red (kennett-square/kns_001, 489 KB card; daintree/dtr_001 blurry) is still open for a session; `feedImg()` in visitors-row-js.ts looks right, so check whether feed/s/ holds the small copy for that tree.

## 2026-12-20 night run (GitHub): nothing left on the ladder to do, nothing changed

- No product change. Rung 1: one new tree note (Old Kennett red oak), harmless, marked seen; the reader judge's backlog was empty. Rung 2: health.py red only on two open app BUG rows. One (Perth tree count) waits for the reader to confirm; the other (making the full-screen photo viewer easier to find) changes what people see, so it waits for Hidde. Rung 4: press mail is paused until 2027-01-05 and about 100 batches wait, so no sourcing or drafts. Rungs 5 to 9: `prepare.py` shows 470 "awaiting a writer", but all but two are stale files of trees already live (Taiwan 1, Wexford 1, both under six, so no pass). 0 READY leads, enrich nothing to do, `recognise.py --stuck` and `reader_words.py` empty.
- Own research is paused, so I did not scout or refill. No agent dispatched, no tokens spent beyond orientation. The stale `data/research/*-verified.json` files could be deleted in a tidy-up.

## 2026-12-20 reader judge: a Melbourne oak photograph held for Hidde's eye

- Nothing went live. A reader sent a fine whole-tree photograph of an English oak for The English Oak of the Abbotsford Convent (melbourne/mel_028), 38 m from the register point and matching the recognition line. Our only photograph of that tree looks straight up into the canopy and shows no single tree to compare with, and the blind second look could not tell whether they are the same tree. So it is held, and the question is in the digest (`ask_hidde.py`): if it is the same oak, it should become the main photograph.
- For Hidde: the oak question in the digest. Our current mel_028 main photograph probably needs replacing whatever the answer, since it does not show the tree.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` was empty at the start and the end. The 12 old `lead` rows in _sightings.json are our own account's and September leads, untouched as before.

## 2026-12-20 night shift (Mac): app tests green, the website's red photo check traced to two photographs

- Nothing changed in the product. The evening list was empty and the newest iOS and Android test runs on main are green, with no app code changed since, so no simulator was started. The part began at 05:47 instead of 03:00 and stopped at its time limit.
- **Still broken: photos-live.yml, red on 12-18 and 12-19.** In the 12-19 run two photographs fail. daintree/dtr_001 is blurry in the Feed: its lead is a reader's 194 by 260 pixel file, lead since 12-03 because a posing man dominates the other photo. It needs the reader's original or the 1200 by 1600 photo back in the Feed. kennett-square/kns_001 loads a 489 KB file in a small home page card on desktop; the cause is not found, start at site/src/lib/visitors-row-js.ts line 54 (the 400 px copy under feed/s/).
- The same check skipped the London pin card on phone and desktop (not there within 10 seconds), so that photograph goes unmeasured. Not looked into.

## 2026-12-20 reader judge: a red oak at Old Kennett Meetinghouse

- **New tree live: The Red Oak of Old Kennett Meetinghouse** (chadds-ford/cdf_006). The reader who sent the hemlock, tulip tree, cedars and buckeye there sent this one through the app as a photo of the hemlock (cdf_002). The photo shows a different tree: a bare oak with a "Red Oak, Quercus rubra" tag on its trunk. So the hemlock keeps its page, and the oak is now a tree of its own. The lead photo shows the whole tree in winter. The trunk-with-tag photo is in the gallery, marked as a sign. The view of the base is in the gallery too, after a check that it shows the same trunk. The 4.9 m girth is the reader's own measurement and the story says so. The pin is approximate because the app did not say how its point was taken; it is 21 m from the hemlock. The Chadds Ford intro now names the oak (99 words). The app title is done in all seven languages.
- Nothing else was waiting: no copyright notices, open reports, note checks, reader edits or feedback. The 12 `lead` rows with no hold in _sightings.json are our own account's photos (`mine`), so they were left alone. `reader_backlog.py --unjudged` read 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-20 night run, eighth attempt: nothing to ship

- No claims, 0 READY leads, prepare.py shows only stale published files plus Taiwan and Wexford (1 each, not worth a pass). Own research paused. Quality line: Web red on "photographs look soft, oversized or broken" (photos-live.yml); `photocheck.py --live` cannot run here (no playwright), so it needs a session on the Mac or the daily photos workflow to name the files. iOS orange: the same two open app bug rows. Nothing published.

## 2026-12-20 night run, seventh attempt: nothing to ship

- Same shelf as the sixth attempt: no claims, 0 READY leads, `enrich.py --next` and `recognise.py --stuck` empty, no mailed words to place, health red only on the two known open app bugs (Perth count, photo-zoom). Own research is paused, so nothing to dispatch. Nothing published.

## 2026-12-20 night run, sixth attempt: nothing to ship

- No claims standing, 0 READY leads (only 2 verified-unpublished trees, Taiwan and Wexford; the rest of the 470 "awaiting a writer" are stale already-published files), `recognise.py --stuck` empty, the two open app bugs unchanged (Perth count waits on the reader, photo-zoom is a UX row). Resolved a rebase conflict in data/reader-edits-seen.json (kept the newer seen_at). Nothing published.

## 2026-12-20 night run, fifth attempt: nothing to ship

- Rung 1: reader backlog empty; two new tree notes (nsh_009, cdf_005) read, both harmless, marked seen. Rung 2: the "skipped" smoke runs are push-triggered LOG commits, not a broken build; the two open app bugs are the Perth count (waits on the reader) and photo-zoom discoverability (a UX row, Hidde's). Own research is paused, 0 READY leads, `enrich.py --next` empty, `recognise.py --stuck` empty, no mailed words to place. `pagegaps.py` shows only unknown-species groups and one park page (Royal Botanic Garden Sydney), neither worth an intro. Nothing published, no commands refused.

## 2026-12-20 reader judge: the Harpeth Hills oak, Nashville

- **Live: nashville/nsh_009, The Harpeth Hills Oak** (sighting 68968c05, through the app): a wide Shumard oak standing alone by the clubhouse of the public Harpeth Hills Golf Course in the Warner Parks. It has a colour lead photo of the forked, ivy-covered trunk and its five great limbs, plus the reader's black-and-white photo of the whole tree in the gallery (same tree, checked side by side). The pin was placed by hand, so it is approximate. The reader's 550 cm girth and 150-year age are on the page as theirs. Nashville's intro now says nine trees, eight of them free. Titles added in seven languages.
- No copyright notices, reports, note checks, readers' edits, feedback or mail words were open. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-20 fourth attempt (same window): small photo copies only

- Pulled, no claims, 0 READY, `enrich.py --next` empty, own research paused. Only work found: `vendor_photos.py` made 48 small copies of our own photographs (so the app's images load at the size shown) and updated the manifest. hor_001 and ulh_001 could not be downscaled (Pillow missing here); the daily photos.yml will take them. Nothing else changed. The two open app bugs are as before (Perth count waits on the reader; photo zoom is a UX row for Hidde).

## 2026-12-20 third attempt (same window): still nothing to ship

- Re-checked in order: pull, no claims, 0 READY, `passcheck.py --pending` shows only taiwan (1) and wexford (1) unpublished (under six, not a pass), the rest stale or id clashes with live trees. Health red only on the two open app bugs (Perth count: fixed, waits on the reader; photo zoom discoverability: UX row, waits for Hidde). Own research paused. No change made.

## 2026-12-20 second attempt (same window): nothing to ship

- Pulled, no claims standing, 0 READY leads, `enrich.py --next` empty, `recognise.py --stuck` empty, `reader_words.py` has 0 notes waiting. Verified-not-published files are stale or duplicates of live trees (hard rule 3 blocks merging). The two open app bugs are the same as the first attempt's. Own research stays paused, so no verify pass.

## 2026-12-20 night run (window from 00:51 UTC): nothing to ship, nothing published

- No product change. `prepare.py` stocked nothing new. `health.py` was red only on two open app bugs, and neither is a run's:
  - The Perth tree count is fixed and tested, and stays open until the reader confirms.
  - The request for easier pinch-to-zoom on photographs is a visible UX change, which waits for Hidde.
- Rung 1: nothing waited, backlog empty. Rung 5: own research is paused, 0 READY leads. Of 470 trees "awaiting a writer", 2 are really unpublished and both are held. `wxf_001` has a pin in Bunclody, 37 km from Wexford, and needs a verify pass to restate the place, which the pause forbids. The Taiwan entry is also held. The rest are stale files of trees already live.
- `pagegaps.py` shows only non-species gaps ("not established", "Pine sp.") and a Royal Botanic Garden Sydney park intro, a Google-cut page type. `recognise.py --stuck` is empty. All SPEED and CODE rows in code-audit.json are fixed.
- Nothing refused by the tool list.
- For Hidde: none.

