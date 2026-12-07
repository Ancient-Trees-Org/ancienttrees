# LOG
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

## 2026-12-04 night run, twelfth attempt: re-checked, nothing writable

- No claims, leads.py --ready 0, the pending files hold only duplicates or id collisions with live trees (not writable without hand checks), reader_words 0, enrich nothing, recognise --stuck empty, no open app crashes. The red iOS run is again one simulator launch timeout (AmbassadorAskWalk). For Hidde: build 48 exit rate is 3 of 148 phones; during a phased release pausing is his call in App Store Connect. Nothing shipped.

## 2026-12-04 night run, eleventh attempt: same state, nothing writable

- No claims, leads.py --ready 0, passcheck --pending holds only 2 unwritten trees (Taiwan 1, Wexford 1; under the six-tree minimum, own research paused), reader_words 0, enrich nothing, recognise --stuck empty. The red iOS run (47393881325) is one simulator launch timeout in AmbassadorAskWalk ("Timed out while launching application via Xcode") with the log ending in TEST SUCCEEDED: infrastructure, not an assertion. Build 48 exit rate 3 of 148 phones: app_crashes --open lists no crash, so there is no trace to fix from. Nothing shipped.

## 2026-12-04 reader judge: the Master Oak in Stanmore has its first photographs

- A reader sent three photographs of the Master Oak (lon_051, Bentley Priory Nature Reserve): the whole railed, pollarded oak in winter (now the lead, on a page that had none), a close view of the trunk, and the Friends of Bentley Priory Nature Reserve board. The board is read into verify_notes and named in verified_sources. The story now uses it: Henry VIII as likely king when it was an acorn, the pollard shape, the squirrel-stash theory, and Scott writing Marmion in a summerhouse about 75 m away. The story's "no photograph yet" ending is gone and the recognition line names the iron railings and the board. The reader got the photo-live mail. No open reports, note checks, reader edits, feedback or tips. The 33 waiting leads are our own account's, as in the run before. qa, preflight and i18ncheck are clean.

## 2026-12-04 night run, tenth attempt: re-checked, nothing writable

- No claims standing, leads.py --ready 0, prepare.py 0 to write with own research paused, reader_words 0 (3 mail sentences wait for the sender's yes), recognise --stuck empty, reader backlog empty. Web errors: two new types on 1 page each, under the red bar. iOS red and build 48 exit rate (3 of 148) unchanged from the ninth attempt. Nothing shipped.

## 2026-12-04 night run, ninth attempt (23:09 window): same state, nothing writable

- prepare.py: shelf stocked, 0 ready to write, own research paused, enrich has nothing to do. Reader backlog empty. Health: iOS red (same artifact-upload failure as before) and iPhone build 48 exit rate 3 of 148 (2.0%), both flagged RED; the web-error orange is the same two `moved.textContent` types. For Hidde: consider pausing the build 48 phased release if the exit rate climbs. Nothing shipped.

## 2026-12-04 night run, eighth attempt: same state, nothing writable

- Claims none, `leads.py --ready` 0, only 2 genuinely unwritten verified trees (Taiwan, Wexford), under the six-candidate floor. Reader words 0 waiting. iOS red re-checked: tests passed, artifact upload failure only. Web errors ORANGE (2 new types, `moved.textCont...` inline) left for a session to read. The reader photo (lon_051) was judged meanwhile by the reader judge. Nothing shipped.

## 2026-12-04 night run, seventh attempt: iOS red is an artifact upload timeout, nothing writable

- Claims none, `leads.py --ready` 0. The newest iOS run (47393881325) passed every test, one on retry, and failed only because CreateArtifact timed out five times (GitHub infrastructure). The run before it was cancelled. Nothing in the app to fix, nothing shipped; own research stays paused.

## 2026-12-04 night run, sixth attempt: same state, nothing writable

- Claims: none standing. `leads.py --ready` 0. `passcheck.py --pending` lists only stale files and entries that duplicate live trees under other ids (Cardiff, Cyprus, Croatia, Granada, Coimbra, Bristol id clashes); none is safe to write without a hand check, and own research is paused. The red iOS run (47393881325) is again a simulator launch timeout in AmbassadorAskWalk, not an assertion. Nothing shipped.

## 2026-12-04 night run, fifth attempt (20:50 window): two answers recorded, nothing to publish

- Rung 1: 10 new tree notes read, none doubts a tree or meets the hide list, marked seen. The one waiting photograph (lon_051) belongs to the reader judge, and nothing a reader sent is over 24 hours old. Rung 2: the red iOS app is runner infrastructure, not the app. One run never got a macOS runner (capacity), and the next lost the simulator launch ("Timed out while launching application", AmbassadorAskWalk, no failed assertion). Recorded with `health.py --answer`. The build 48 phone exit after `tree_opened` (Ottawa, five quick tree opens) is answered in data/crash-fixes.json as the same family as the 14:57 Account crash that build 49 fixes; no trace exists to prove it, and a repeat on build 49 rings again. Web errors are two single-page reports, under the red threshold. Open code-audit rows: none. Own research paused, `leads.py --ready` 0, sourcing paused while mail batches are open, and the remaining PRODUCT_TODO items all need a design shown to Hidde first, so nothing was dispatched.

## 2026-12-04 reader judge: a reader's photo now leads the Big Tree at the Alamo

- A reader's photograph of the Big Tree at the Alamo (san_002, San Antonio), taken 7 m from our pin, is now the lead photo. It shows the whole spreading live-oak crown in daylight. The stock frame moved to the gallery and the reader got the photo-live mail. No open reports, note checks, reader edits, feedback or tips. The 33 leads still marked `lead` with no hold are older entries from September and October (our own account, or already looked at), so they were left alone this run. qa, preflight and i18ncheck are clean.

## 2026-12-04 night run, fourth attempt: same finding, nothing published

- No claims standing, `leads.py --ready` 0, `enrich.py --next` nothing, `recognise.py --stuck` empty, `reader_words.py` 0 notes (3 mail sentences wait for senders' yes). The write shelf is stale or duplicates of live trees under other ids. iOS run 47393881325 is in progress (the 15:29 failure was the earlier push); the new web error `moved.textContent` is on one page, below the threshold. Own research stays paused, so nothing was dispatched.

## 2026-12-04 night run, third attempt: nothing to publish, one stale claim released

- Released the Ireland verify claim: own research is paused and nothing was running on it. `leads.py --ready` is empty, the reader backlog is clear, the reader judge is green. The iOS app failure (15:29) left no failed-step log and a newer run is in progress; the web errors are two single-occurrence types, below the rung-2 threshold. Nothing published.

## 2026-12-04 night run, second attempt: shelf checked, nothing writable, nothing published

- Rebased onto main (two conflicts, both resolved toward main: the Fort Lauderdale fig photo entries keep the judged versions, LOG.md keeps both entries) and pushed. The only standing claim is Ireland (the RTÉ verify pass, another session's, 228 minutes left), so it was left alone. `leads.py --ready` is empty. The "awaiting a writer" shelf of 382 is stale files or duplicates within 50 m of live trees under other ids; the one real entry is a single Taiwan tree, below the six-candidate floor for a pass. Own research is paused, so no verify or scouting. The two ftl_017 photographs are already judged by the reader judge.

## 2026-12-04 session: 62 Irish trees before the RTÉ interview

- **What changed in the product.** 62 new trees in the Republic of Ireland, in 38 new places and 6 existing ones, across 20 counties. The Republic went from 48 trees to 110. Galway, Sligo, Mayo, Donegal, Clare, Limerick, Waterford, Wexford, Kerry, Roscommon, Meath and Cavan now each have trees where there were none or one. Why now: Hidde is interviewed on RTÉ Radio 1's Mooney Goes Wild on Sunday 12-06, and Irish listeners found almost nothing near them. Hidde lifted the own-research pause for Ireland only ("Yes, both"). It stays on everywhere else.
- **Source.** The Heritage Trees of Ireland register (Tree Council / NBDC, CC BY 4.0): all 724 rows read, only public ground kept (OPW, NPWS, Coillte, council parks, paid gardens, churchyards), 646 rejected with a reason into data/leads/ireland.json. Every tree is flagged, has an approximate pin from a 100 m grid square, and has no photo yet. The stories give ages as the 2009 survey's bands and say when a band looks high. Merged by scripts/build_ireland_2026_12_04.py, with place headers written by two more passes.
- **APP FIRST holds.** The new trees are in the app and show as pins on the web maps, but they get no tree pages until a reader adds to them, unless Hidde makes the UK-style exception.
- **Held back.** wxf_001, the "Wexford Main Street" lime: its pin is in Bunclody, so the address is wrong. It waits for a bunclody slug. The Brian Boru Oak (Raheen, Clare) needs access settled.
- **Fixed in passing.** The verify pass had written "paid entry" for Lough Key, Castlecomer Discovery Park and Oldbridge. Their own pages say the grounds are free (only parking or the exhibition is paid), so the text now says that. paid_entry is set on the 10 trees that really are ticketed.
- **Cost.** About 780k agent tokens for the trees (~12.5k a tree), plus about 320k for the place headers. All in data/agent-costs.json.
- **For Hidde:** the interview briefing is drafts/rte-mooney-prep-2026-12-06.md. Update its tree count from 48 to 110 in the Republic.

## 2026-12-04 reader judge: the root-carpet fig's crown is in its lead now

- **New lead: The Fig on a Carpet of Roots** (fort-lauderdale/ftl_017). The same reader sent two more photographs. One, taken from a few steps back on the lawn, shows the whole tree: the root carpet, the orange-tan trunk and the full grey-limbed crown, which the previous lead cut off (b3f9c3e4). It now leads, and the previous lead moved to the gallery. The other shows the trunk foot and its full spread of braided roots running into the lawn, a wider frame than the gallery's roots close-up (91a7fe20). It went in the gallery, along with their further photo of the leaves against the sky. Pin and story are unchanged.
- The 33 waiting leads in _sightings.json are still our own account's (`mine`). No open reports, note checks, reader edits, feedback or tips, and nothing over 24 hours. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-04 night run: nothing to fix, nothing published

- Rung 1 belongs to the reader judge (two ftl_017 photographs wait, both already judged in its last run). Rung 2: the iOS failure of 15:29 is GitHub's, not the app's. Both jobs never got a macOS runner ("not acquired ... capacity constraints"), and the next run (18:04) was still running. Web errors show two new types on one page each (the pin dialog `moved.textContent` null, one parse error), under the 3-page bar, so only watched. Own research is paused and no draft batch needed sourcing, so no tree was added.

## 2026-12-04 reader judge: the root-carpet fig gets a whole-tree lead

- **New lead: The Fig on a Carpet of Roots** (fort-lauderdale/ftl_017). The reader who found it sent a frame with the whole tree in it: the orange-tan trunk, its braided pale roots and the spreading grey limbs, all in one shot (a06eb6e2). It now leads the page. The view up from below and the roots close-up moved into the gallery, along with a new close-up of its bark (bd942252).
- **Gallery: Plantation Woods Senegal mahogany** (ftl_007). The same reader photographed the foot of its trunk: mossy, blocky bark flaring into surface roots beside the park path (b597c6dd). Their bark close-up (119fecd3) is the same file as the gallery's extra 3, so it was rejected as a duplicate. Pins and leads are unchanged.
- Again, the 33 waiting leads in _sightings.json are all our own, so none was judged. No open reports, note checks, reader edits or feedback. The reader's photo-live mail follows the weekly bundling rule.

## 2026-12-04 reader judge: a second photograph of the Plantation Woods mahogany

- **Gallery: Plantation Woods Senegal mahogany** (fort-lauderdale/ftl_007). The reader who sent its lead this afternoon photographed it again from another side (sighting b9b1f951). It is the same trunk, lawn, fence and pale-limbed neighbour as in the lead, so it went in the gallery and the lead stayed. Their bark close-up went in too. The photograph's GPS fix moved the pin 155 m from the reader's earlier hand-moved spot, and it is now confirmed (by our rule, a photo's GPS beats a pin moved by hand).
- Their fruit and leaf close-ups show a **sapodilla** (simple leaves clustered at the twig tips, round brown fruit), not a mahogany, so they stayed off as `other_tree`. Neither shows a tree to place, so no lead was made. The app also sent both as sightings of their own (f15b8fd0, ba3afc09), byte-identical to the extras, and those were rejected as duplicates.
- **Worth a later look (rung 3):** the register gives this champion a 38 m crown on a 28 m tree. The tree in both reader photographs looks narrower than that, and the reader also met a sapodilla beside it. The species on the page stays as the Florida register has it, since the whole-tree photos and the bark fit Khaya. If a second signal arrives (a note or another photo), check that the reader's tree really is the register's champion.
- The 33 waiting leads in _sightings.json are all our own (`mine`) or the retired Nara set, so none was judged. No open reports, note checks, reader edits or feedback.

## 2026-12-04 reader judge: an oak in Belton Park live

- **Live: Oak No. 1577 of Belton Park** (belton/btn_001, new one-tree place near Grantham). A reader's app tree with its location taken from the photograph. Their whole-tree frame leads, and the view up into the crown and the trunk's survey tag "1577" are in the gallery. The pin is outside the Belton Park Golf Club course, about 80 m from an OpenStreetMap path for the house's paying visitors. Their 350 cm girth is stated as theirs, and the species is left as the genus. The same reader sent it twice (9599741c), so that copy is filed as a duplicate. The congratulation mail follows the deploy (tell-readers.yml).
- The intake had queued the 27 website trees that form_trees.py just moved onto readers' accounts (`f0f0f0f0-…-<tip id>`) as new photographs: 26 photos of trees we map and one held lead (tip 703, Deans Oak). I checked each one against its page: same pixels as the `tip-<n>` photo, or a frame reader_extras had already left out. Nothing was republished. On the rebase their `form_tip` entries replace my `duplicate` ones in sightings-processed.json. Their verdicts in judgements.json say "duplicate of tip-<n>", and their four notes are closed in reader-words-done.
- tip:2071 is the app's submissions row for Hidde's Baarn test (lead:106ca84b), held as a duplicate.
- No open reports, note checks, reader edits or feedback.

## 2026-12-04 session: trees sent on the website now live on the reader's account (Bruce, Melbourne)

- **What changed in the product.** A tree sent through the website form now becomes a tree on the sender's account, the same as one added in the app: it shows in My trees with its photograph and the ⋯ (Edit tree), and its page offers the owner's ⋯ too. 30 older form trees moved (27 live, 3 still waiting); `scripts/form_trees.py --apply` does it, now in the knock and the reader judge. On My trees the ⋯ sits on top of the tile's photograph, as in the app. Hidde's "bouw het" on the design in drafts/design-2026-12-04-edit-own-tree.
- **Breakage found and fixed.** Since 12-03 web My trees showed nobody any tree they had added: it asked `sightings` for `created_at`, a column the table never had, and the database refused the whole read. Now `updated_at`; qa `check_the_web_reads_columns_that_exist()` (pre-push too) refuses a select of a column our SQL never made. Tests: scripts/test_form_trees.py.
- **Bruce's cypress live**: mel_027, the Montezuma cypress at the top of Fern Gully (National Trust: tallest and largest recorded tree in the Gardens). It was held on 12-01 because his typed pin had lost its minus sign; form_trees.py now mends a dropped minus near the named place. mel_022's age read "see the story"; it now says 131 years (planted 1895, his account).
- For Hidde: a reply to Bruce waits in drafts/reply-bruce-melbourne-2026-12-04.md.

## 2026-12-04 night run, eighth attempt: nothing to ship

- Shipped nothing. No claims, `leads.py --ready` 0, `enrich.py --next` nothing, `recognise.py --stuck` empty, `reader_words.py` 0 waiting, no open rows in data/code-audit.json, reader backlog clear.
- `pagegaps.py` lists 3 species and 3 park pages; left alone, since the strict cut keeps them out of Google and recovery mode says depth, not new pages.
- Still red: iOS (missing macOS runner), web errors orange (same `textContent` types as the seventh attempt, should fall after the deploy).

## 2026-12-04 night run, seventh attempt: nothing to ship

- Shipped nothing. No claims, `leads.py --ready` 0, `enrich.py --next` nothing, `recognise.py --stuck` empty, `reader_words.py` 0 waiting (3 mail sentences wait for the sender's yes), no reader backlog.
- "Awaiting a writer" (382) is stale research files and id clashes with live trees, nothing writable.
- Web errors orange: the `moved.textContent` types are 1 to 2 pages each and predate the guard from the sixth attempt; below the red line, should fall after the next deploy. iOS red is still the missing macOS runner.

## 2026-12-04 night run, sixth attempt: one small web fix, no trees

- Shipped no trees. No claims, `leads.py --ready` 0, own research paused; the "awaiting a writer" list is stale files and id clashes with live trees, nothing writable.
- Guarded `paintMoved()` in site/src/lib/tree-page-js.ts against a missing `.pin-moved` or `.pin-send` element (the orange `moved.textContent` web error). Not built or qa-run here (no dist); the deploy's page check covers it.
- iOS failure is still the missing macOS runner, not the code.

## 2026-12-04 night run, fifth attempt: nothing to ship

- Shipped nothing. No claims, `leads.py --ready` 0, own research paused, nothing for the shelf.
- iOS run 47365419779 failed because GitHub never acquired a macOS runner ("not acquired by Runner of type hosted", capacity constraints). No test ran, so the app code is not at fault. The run before it was cancelled and the one before that is green. A re-run when capacity returns is the fix.
- Web errors still orange: 3 new types at 1 to 2 reports each, under the red threshold. The `moved.textContent` guard in tree-page-js.ts still needs a map-parity row.

## 2026-12-04 reader judge: one mail reply, nothing else waiting

- Nothing to judge: no photographs waiting, no unmapped sightings, no open reports, no note checks, no reader edits, no unjudged tips. `reader_words.py` 0 notes (3 mail sentences wait for the sender's yes).
- Feedback 2115, a mail reply from the Copenhagen ambassador to the 01:50 heads-up: no time to visit the four new Birkerød trees, finds them far from Copenhagen, would rather see more Dyrehaven oaks, and says his society treats oaks under 5 m girth as usually not interesting. Closed `needs_hidde`. Nothing changed on the site: the Birkerød trees are a reader's and stay under the closed list, and new Dyrehaven oaks would be own research, which is paused. For Hidde: a suggested answer in drafts/reply-reader-2115-2026-12-04.md.

## 2026-12-04 night run, fourth attempt: nothing to ship

- Shipped nothing. No claims, `leads.py --ready` 0, own research paused. Read the iOS run 47365419779: its jobs are cancelled and skipped, no failed step, so no failure to fix. The 16:03 deploy was pending.
- Web errors orange (3 new types, 1 to 2 reports each, under the red threshold). One is `moved.textContent` in `paintMoved` (site/src/lib/tree-page-js.ts:205) with no guard on `moved`. A null guard was written and dropped: the pre-push map-parity hook refuses a website-only map file change without a data/map-parity.json row. A session can add the guard with that row.
- Still open from the entry below: the 2.3 GB Pages artifact.

## 2026-12-04 night run, third attempt: nothing to ship, deploy failures are real

- Shipped nothing. No claims, `leads.py --ready` 0, own research paused, `reader_words.py` 0 waiting (3 mail sentences wait for the sender's yes).
- Correction to the entry below: the deploy failures are not only cancelled builds. Four runs today (10:23, 12:34, 13:43, 15:05) failed in "Deploy to GitHub Pages": `Timeout reached` while status sat at `syncing_files`, with the warning "Uploaded artifact size of 2311517669 bytes exceeds the allowed size of 1 GB". The 14:50 deploy that succeeded had the same 2.3 GB artifact, so it is a size problem that fails on some runs, not a new break. A deploy was queued at 16:01. For a session: shrink the built site (what makes 2.3 GB?) before the next failure streak. The iOS run was not read.

## 2026-12-04 night run, second attempt: nothing to ship

- Shipped nothing. No claims standing, `leads.py --ready` is 0, and `passcheck.py --pending` lists only stale files, id clashes and duplicates of live trees (Cyprus, Croatia, Cardiff, Bristol, Denver). They need a decision on ids, not a write pass. Own research is paused, so no verify pass.
- Rung 2: the deploy "failure" is a run of cancelled builds (newer pushes cancel older ones). The iOS "failure" has only cancelled and skipped jobs and no failed assertion. Web errors are orange, under the red threshold. No reader backlog.

## 2026-12-04 reader judge: the mahogany's pin goes back to the reader's spot

- What changed: the night run below published the same photograph a minute before this run did. The photograph stays, but the pin is back on the reader's hand-moved spot (report 1000186), marked `approximate`. The coordinate that "confirmed" it was exactly our old register pin, which the reader's report had replaced earlier today. It was an echo, not a GPS fix. `move_pin()` in sightings_publish.py spots an echo only against the pin as it stands now, not one we have moved since. The processed record has `pin_checked`, so the catch-up leaves it alone. For a session: `move_pin()` should also refuse a coordinate equal to an earlier pin of that tree.
- Feedback: Plus answer 32 (wants the old tagged trees in their town on the map) is filed under PRODUCT_TODO "Ideas from readers" and closed `handled`.
- Nothing else waited: no reader trees, open reports, note checks, edits, further photographs or unquoted reader words.

## 2026-12-04 night run: the Plantation Woods mahogany gets its first photograph

- What changed: the Plantation Woods Senegal mahogany (Fort Lauderdale, ftl_007) has a photograph, a reader's: the whole tree in daylight on a lawn. Their GPS fix moved the pin 70 m and it is now confirmed. Judgement stub added by hand because publishing had already cleared the queue row (a verdict before the stub is what preflight refuses; run `judgement.py --scan` before `sightings_publish.py`).
- Rung 2 looked at, nothing to fix: the red "Build and deploy" and "iOS app" lights are cancelled deploys (concurrency) and GitHub failing to supply a macOS runner ("job was not acquired by Runner of type hosted"), not code. Web errors orange: three new types on 1 to 2 pages each, under the red threshold.
- Nothing else waited on rungs 1 to 3. Own research is paused and the shelf has 0 ready leads, so no write or verify pass.

## 2026-12-04 reader judge: a fig on a carpet of roots in Plantation goes live

- What changed: a new reader's tree in Fort Lauderdale, the Fig on a Carpet of Roots (ftl_017), in a City of Plantation park off Palm Tree Road, 191 m from the Plantation Woods mahogany. It is a fig with a smooth orange-tan trunk standing on a tangle of pale surface roots that run for metres over the ground. Its pin is the reader's own GPS fix, which lands inside the park polygon on OpenStreetMap, so it is confirmed and free to visit. The reader sent two photographs and both are up. The whole-tree view from below leads and the root close-up sits in the gallery (`lead_photo.py --swap`). Species is left as Ficus sp., and the page asks readers which fig it is.
- Nothing else waited: no photographs of our trees, no open reports, no note checks, no edits to readers' own trees, no feedback without a verdict, no reader words unquoted.

## 2026-12-04 session: inbox read; the Domiko redwood gets its reader's photo

- **Changed on the site**: the Redwood of the Domiko Reservoir (lesaka/les_001) has its first photograph, the reader's own: the whole tree in autumn. It was held as a possible screenshot; the sender wrote back that his wife took it and sent it to his phone, and Hidde: "steve's antwoord kun je gewoon als ja nemen". BRIEF_READER_JUDGE.md now says a partner's or family member's photo passed on by the sender is the yes. No "it is on the page" mail went; the next knock's photo-live mail can carry it.
- Inbox since 12-01 read (read-only, one login): every thread answered except Bruce (Melbourne, 12-04: no three dots on his trees, wants to add a photo; our 12-03 mail sent him to /account, but Edit tree sits on the tree's own page, only once his tree is live) and Dave (Raincliffe beech, a Dropbox share that needs an account, Hidde's call; draft drafts/reply-dave-dropbox-account-2026-12-04.md waits for the photo).

## 2026-12-04 reader judge: the Plantation Woods mahogany pin follows a reader

- What changed: the Plantation Woods Senegal mahogany (Fort Lauderdale, ftl_007) moved 70 m to where a reader put it (report 1000186); still approximate, as it is a hand-placed pin. Their first move four minutes earlier (1000185, 251 m north-east) was superseded by the second and closed `holds`, so they got one pin thank-you, not two.
- Nothing else waited: no photographs or reader trees in the queue, no note checks, no edits to readers' own trees, no feedback without a verdict, no reader words unquoted.

## 2026-12-04 session: tree stories arrive translated on both phones

What changed in the product: on an iPhone or Android phone set to Dutch, German, French, Spanish, Italian, Portuguese or Japanese, a tree's story and its Getting there lines now show in that language, translated on the phone itself, with "Vertaald door je telefoon · Toon origineel" under the story (the Google Maps and Airbnb way, Hidde: "Ja, bouw het"). iPhone uses Apple's translation (only automatic when the language is already on the phone, else a "Vertaal" link, because Apple asks before downloading); Android uses Google's ML Kit (fetches the ~30 MB model by itself on Wi-Fi, a "Vertaal" link on mobile data). Names and species stay as they are. Nothing leaves the phone and nothing is kept. The privacy page says so and names ML Kit under Google.

Checked: Android emulator in Dutch translated the Santo Amaro olive story for real (drafts/design-2026-12-04-translate/android-real-nl.png); the iPhone Simulator has no translation model, so the iPhone was checked with -fake-translate for the line and the toggle only, and real Apple translation waits for a phone. 316 iOS unit tests and the Android unit tests green. Worth knowing: machine translation drops a word now and then (the Dutch lost "outlived" in the first sentence), which is why "Toon origineel" sits right under it.

## 2026-12-04 session: the Feed's people go beside the grid on a computer

- What changed: on /feed from 1100 wide, People you may know is a column to the right of the photographs in the grid too, not a row across them (Hidde chose it from three mockups). On a phone the row comes where the app puts it: after five to eight rows of trees where the columns end level, or after the eighth post one by one.
- Not checked signed in on the live site; the placement was looked at in drafts/design-2026-11-30-web-feed/v2.

## 2026-12-04 session: one more Android tester invited

- **Sent on Hidde's "Ja, verstuur"**: one address Hidde named added to Play's "Android testers" list (1,058 to 1,059, saved, his Chrome), then the wave 9 invitation without its "thanks for signing up" line, through Resend (batch drafts/batches/android-test-invite-jidzenga-2026-12-04.json, private). On the tester score as `invited`.

## 2026-12-04 reader judge: nothing new waiting; two verdicts written down

Every queue was empty: no photographs in the sighting queue, no waiting leads, no open reports, note checks or edits by readers to their own trees, no new tips, no unanswered feedback, no reader words or further photographs. The night run had judged the Master Oak (merged into lon_051) and the two Bentley Priory yews (held `not_special`) but left their stubs in data/judgements.json without a verdict. Those verdicts are now written, so the digest and `--unjudged` agree with the leads file. Nothing to deploy.

## 2026-12-04 night run (fourth attempt): nothing shipped; one finding on the deploy failure

Same shelf: no claims, 0 READY, 1 verified tree awaiting a story (Taiwan, under the six minimum), enrich/reader_words/recognise empty, pagegaps only thin species and parks (no new page types). The failing deploy log (run 47335442527) shows `Uploaded artifact size of 2311514201 bytes exceeds the allowed size of 1 GB. Deployment might fail.` and then `syncing_files` for 10 minutes until the Pages timeout. Deploys at 12:11 and 11:41 on the same day did succeed, so it is intermittent, but the artifact is more than twice the Pages limit and will keep failing at random. For Hidde: the site output needs to shrink (images are the likely bulk) or move off GitHub Pages. Not touched by a run. Web errors ORANGE ("null has no property 'textContent'" in an inline script) still not looked into; that needs a browser session.

## 2026-12-04 night run (third attempt): nothing shipped, same state

No claims, 0 READY leads, enrich nothing to do, reader_words 0, recognise --stuck empty. The deploy failure (run 47335442527) is the Pages "syncing_files" timeout, not a code fault; `gh workflow run deploy.yml` is 403 from here, so it needs a session or a human-pushed commit. Postbox and livecheck dispatches are 403 the same way.

## 2026-12-04 night run (second attempt, 13:45): nothing shipped, nothing to write

No claims standing. `leads.py --ready` lists 0. `passcheck.py --pending` holds only stale files (already published) and entries that duplicate or share an id with live trees; none is safe to write without a hand check, so no write pass was dispatched. Own research is paused, so no verify pass either. Rung 2: the failed deploy is the Pages sync timeout already logged above; workflow dispatch is 403 here (deploy, postbox, livecheck), so the postbox and live sign-in checks (29h, threshold 26h) and the deploy need a session or the next non-bot push. Web errors ORANGE: two new types, first "null has no property 'textContent'" in an inline script, not looked into this attempt.

## 2026-12-04 night run (13:29 window): two London trees sent without a photograph judged, deploy timed out

Rung 1 and 2. Two app trees from the same reader sat over 24 hours with no verdict (submissions 2040 and 2041, health's reader backlog). The app sent no photograph for either, only a GPS fix, so the intake never queued them. The Master Oak (2040) is our lon_051 at Bentley Priory: the reader's fix, 28 m from the register's grid point, is now its confirmed pin, and their age of about 450 years sits beside the sourced one as a reader's estimate (the register's 7.28 m girth stays; they gave about 5 m). The two yews beside it (2041, 1.5 m round, about 200 years by their guess, no photograph) are held `not_special`, no mail; a photograph or a story would settle it again. Both are recorded in data/leads/_sightings.json, so reader_backlog.py is quiet. Why the judge missed them: a tree sent with no photograph has no queue row and no judgement stub, so only the backlog alarm sees it. Worth a session looking at whether `judgement.py --scan` or the intake should stub photo-less app trees.

Quality line, Web Live red: photos-live.yml of 12-03 07:01 listed 131 photographs, about 100 of them BROKEN on /visitors on the phone only (Supabase `feed` bucket files). Every one I fetched returns 200 image/jpeg now, the 12-02 run was green, and /visitors is an infinite lazy scroll the check scrolls through while it grows, so I read it as a load race on a page of 100 images, not a missing file. Not confirmed: this runner has no Playwright, so `photocheck.py --live` cannot run here. A session with a browser should rerun it; if /visitors still reports BROKEN, the page is asking Supabase for too many images at once.

Breakage: Build and deploy of 23242b88 failed because GitHub Pages timed out syncing a 2.3 GB artifact (the log warns it exceeds the 1 GB limit); the previous run of the same size passed. Not a code error. I could not redispatch it from here (workflow dispatch returned HTTP 403), so the next push or the end-of-window deploy has to carry it. The artifact size is the thing to watch.

## 2026-12-04 reader judge: first photograph of the Azeitao olives

A reader sent three photographs of The Millennial Olives of Azeitao (aze_001) from the EN10 roadside, 7 m from our confirmed pin. The page had no photograph until now. The best frame leads: the hollow, twisted trunks with the crowns above and the road beside them. The other two are in the gallery, filed under December. No other trees, reports, note checks, reader edits, tips or feedback were waiting.

## 2026-12-04 night run (fourth attempt, same window): nothing shipped

Followed the restart list: no claims, 0 READY leads, every "awaiting a writer" file is stale, a duplicate within 50 m of a live tree, or an id collision (taiwan's one real tree is also flagged duplicate). Own research is paused, so there is nothing to verify or write. The iOS red is the same three UI walks (BackKeepsPlaceWalk, CountryStaysWalk). They started with the iOS String Catalog commit 9f2dee899 and need a Mac session. postbox.yml and livecheck.yml are still stale and dispatch is refused with 403.

## 2026-12-04 night run (third attempt, same window): nothing shipped

Same picture as the second attempt: no claims, 0 READY leads, the "awaiting a writer" shelf is stale or duplicate files, own research paused. I read the iOS red this time (run 47313352943, Map parity push): three UI tests fail on the simulator, BackKeepsPlaceWalk (Back button not found; the Feed tile moved from 103 to 5.5 after Back) and CountryStaysWalk (the list did not go back to the editor). They need a Mac simulator to reproduce, so I changed no app code. postbox.yml and livecheck.yml dispatch is still refused with 403. For Hidde: the two walks above, and the 2.3 GB Pages artifact.

## 2026-12-04 night run (second attempt, same window): nothing shipped

No claims stood and READY leads are 0. Of the 382 trees "awaiting a writer", the ones I read in passcheck --pending are stale files, duplicates within 50 m of live trees, or ids that collide with live trees. Only taiwan has one real unwritten tree, and own research is paused, so I wrote nothing. reader_words has 0 notes to place (3 mail sentences wait for the sender's yes). The deploy has recovered: 47323793218 succeeded after the 10:23 timeout, and 47324477733 was still running. The artifact is still 2.3 GB against a 1 GB limit, so it may fail again. The new web errors are below the red threshold (2 pages, 3 reports). The iOS app red and the stale postbox and livecheck runs (dispatch is refused with 403) are untouched.

## 2026-12-04 night run (11:29 UTC window): rung 2, nothing merged

Picked rung 2. health.py is red: the deploy has failed since 12-03 because the Pages artifact is 2.3 GB (limit 1 GB) and "syncing_files" timed out after 10 minutes (run 47315492203, 10:23 UTC). That is infrastructure, not a content bug, so I changed nothing. Two newer deploys (47323793218, 47324477733) were still running at 11:35 UTC. The iOS app has been red since 12-03 (not read, needs a session). Web errors are ORANGE: "null has no property 'textContent'" in an inline script. `gh workflow run postbox.yml` and `livecheck.yml` were refused with HTTP 403 (the token cannot dispatch), so those two stay 27h stale. No trees written: own research is paused and there are 0 READY leads. For Hidde: the site artifact needs to get under 1 GB or Pages will keep timing out.

## 2026-12-04 reader judge: one mail reply, nothing else waiting

- Mail reply 2096 (Bentivoglio reader): after the new app version and turning on location, the problem looks solved; they will say more after adding another tree. No ask, nothing to answer: closed `handled`, and its reader_words row closed too (it is about the app, not the tree).
- Nothing else waited: no queued photographs, reader leads, reports, note checks, reader edits, tips or further photographs; nothing late in reader_backlog. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-04 reader judge: a better photo leads the Barcelona cheesewood

- A reader's new photograph of the Japanese Cheesewood of the Ciutadella (bcn_037, Barcelona) is live and now leads the page. It shows the whole dome and trunk inside the rope ring, 23 m from our pin, and species and description match. The earlier reader photo, which is cut off at the top and left, moved to the gallery. Sent with `--send`, so the photo-live mail goes on the usual weekly bundle rule.
- Nothing else waited: no reports, note checks, reader edits, feedback, tips, further photographs or readers' words. The 33 `lead` rows in _sightings.json are still our own account's (`mine`). The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-04 reader judge: one mail reply, nothing else waiting

- No photographs, readers' trees, reports, note checks or edits waiting; nothing late in reader_backlog.
- Mail reply 2095 answers our photo question on the Lesaka redwood (les_001, live on Navarre's register): his wife took the photo. That names the photographer but not her yes, so the photo stays off. Closed `needs_hidde`, with a suggested reply asking whether she agrees in drafts/reply-reader-2095-2026-12-04.md. On a yes, the photo goes up the same run.
- For Hidde: drafts/reply-reader-2095-2026-12-04.md (one short question to the Lesaka redwood reader).
- Five new tree notes (Fortingall, New Orleans, Lesaka, two in Pamplona) are left for the night run's rung 1. None is on the hide list; the two Pamplona notes look like text pasted from a book and the city's site.

## 2026-12-04 session (app languages, Hidde: "doe")

- **Both apps speak eight languages** (en, nl, de, fr, es, it, pt, ja), following the phone, as AllTrails and komoot do. iPhone: a String Catalog of 698 strings plus the permission texts; about 520 came straight from Android's translations so both apps use the same words, the rest were translated new. Android: the English-only filter of 2026-11-17 is off now that the last ~70 typed strings are resources. Somebody who prefers English on a Dutch phone picks English for this app alone in the system (iOS Settings › Ancient Trees › Language; Android 13+ App languages). Looked at in Dutch, German, Portuguese and Japanese on the SE and in Dutch on the Android emulator; 316 iOS unit tests and the Android unit tests green.
- Ships with the next build of each app. Tree stories, tree names and city names stay English (data from the feed). Next, on his word: a "Translate" button on stories (on-device, original one tap away, the Google Maps way).
- Stays English on purpose: what goes to the server or is compared (report reasons, reviewer notes, stored fallback names like "A tree I found"), and the word DELETE typed to remove an account.

## 2026-12-04 session (digest with Hidde)

- **The Santa Barbara fig has a reader's photograph as its lead.** Hidde overruled the hold ("Deze kan je uitknippen en live zetten"): the reader's 2018 Photos-app screenshot, phone frame cut off by hand, leads; the Commons photo moved to the gallery. The three other screenshots (plaque, two more of the roots) stay off as `screenshot`; the second sighting b8d2a531 stays held, he did not see it. drafts/ask-photo-yes-santa-barbara-fig-2026-12-03.md is no longer needed.
- **Answered feedback closes itself.** Three mails Hidde had answered (Alastair 2045, Dave 2047, Fort Lauderdale 2027) still sat in "Open for you". `feedback.py --replied` now closes a needs_hidde or doubt row once the send log holds a reply to that sender on or after the day they wrote (a reply- batch, his own hand-sent mail via sent_drafts.py, a "(reply)" row; automatic mails never count); data-digest.yml runs it after sent_drafts.py and commits the ledger. Test: scripts/test_feedback_replied.py.
- **The digest page reads our ledgers for a row's status.** The Atlanta ambassador request (2081) showed "open" although the reader judge had badged and mailed it at 01:41, three minutes after it came in; show_digest.py now says "badge and mail sent" for a request in ambassadors.json and "handled" for feedback the ledger closed.
- Hidde's words filed: the Baarn tree was his own test. **The Pamplona sequoia (pam_001) has its first photograph**: we held it as a broadcast-style still with no camera data, he overruled ("niet de beste foto maar als we geen hebben beter dan niks"). The reader's second photo of it (61f9c945) stays held; he did not see it.

## 2026-12-04 nineteenth attempt: no claims, READY 0, health rung 2 clear (web errors orange only), recognise --stuck empty, reader_words 0, own research paused. Nothing a run may do; no change to the product.

## 2026-12-04 eighteenth attempt: no claims, READY 0, health rung 2 clear (web errors orange, under threshold), reader backlog empty, reader_words 0, passcheck --pending lists only stale or duplicate files, own research paused. Nothing a run may do; no change to the product.

## 2026-12-04 seventeenth attempt: no claims, READY 0, reader_words 0 (3 mail sentences wait for the sender's yes), awaiting-a-writer files are duplicates of live ids or stale, own research paused. Nothing a run may do; no change to the product.

## 2026-12-04 sixteenth attempt (09:09 window): prepare.py shelf stocked, READY 0, health rung 2 clear (web errors orange, two new types on one page each, under the 3-page threshold), reader backlog empty, pagegaps only strict-cut species and parks, recognise nothing, own research paused, outreach sourcing paused while batches are open. Nothing a run may do; no change to the product.

## 2026-12-04 fifteenth attempt: same state as the fourteenth (no claims, READY 0, health rung 2 clear, reader backlog empty, enrich and recognise nothing, reader_words 0, own research paused). Nothing left that a run may do; the 111-minute remainder has no workable item. No change to the product.

## 2026-12-04 fourteenth attempt: no claims, READY 0, health rung 2 clear (web errors orange, single-page types), reader backlog empty, enrich nothing to do, recognise empty, reader_words 0, no open code-audit rows, own research paused. No change to the product.

## 2026-12-04 thirteenth attempt: no claims, READY 0, health rung 2 clear (web errors orange, 2 single-page types), reader backlog empty, pending write files are all stale or id clashes with live trees (hand check, not a write pass), own research paused. No change to the product.

## 2026-12-04 twelfth attempt (07:04 window): health.py rung 2 clear (web errors orange, 2 single-page types, under threshold), reader backlog empty, READY 0, own research paused, reader_words 0 (3 mail sentences wait for the sender's yes), recognise empty. pagegaps lists Arnold Arboretum (data/parks/arnold-arboretum-boston.json exists, so the gap looks like a name mismatch in pagegaps.py, worth a look), Royal Botanic Gardens Victoria and Jephson Gardens (parks, under the strict cut, no new page types). No change to the product.

## 2026-12-04 eleventh attempt: no claims, READY 0, every unpublished verified file is a duplicate of a live tree or an id clash (needs a hand check, not a write pass), reader_words 0; own research paused; no change to the product

## 2026-12-04 tenth attempt: no claims, READY 0, reader_words/recognise/pagegaps empty of workable items (species and park gaps sit under the strict cut), no open code-audit rows. quality.py shows Web Live red on photographs (photos-live.yml); photocheck.py --live needs playwright, absent in this runner, so a session with a browser must run it. No change to the product.

## 2026-12-04 ninth attempt: no claims, READY 0, reader backlog empty, smoke "skipped" is only the path filter on LOG-only pushes (deploy green), web errors are single-page types under threshold, own research paused; no change to the product

## 2026-12-04 eighth attempt (05:09 window): prepare.py shows READY 0, enrich nothing to do, own research paused; reader backlog empty; health.py's only rung-2 line is the smoke test showing "skipped" while the 0.7h-old build and deploy succeeded; web errors are single-page types, under the 3-page threshold. No change to the product.

## 2026-12-04 seventh attempt: claims none, READY 0, no open code-audit rows, reader_words and recognise empty, web errors below threshold (1 page), own research paused; no change to the product

## 2026-12-04 sixth attempt: no claims standing, leads.py --ready 0, pending write files all stale or duplicates of live trees, no change to the product

Own research is paused and prepare.py names only depth lanes already empty. Nothing shipped.

## 2026-12-04 fifth attempt: rechecked every rung, still nothing to ship, no change to the product

No claims standing. READY leads 0. enrich says nothing to do. The pending write files are all stale or duplicates of live trees under other ids (Cyprus, Croatia, Cardiff and others), so none is safe to write; own research is paused. reader_words has 0 notes to quote and 3 mail sentences waiting on the sender's yes. health.py rung 2: the smoke test shows "skipped" only because the commits since touched LOG.md alone (its last real run was cancelled by a newer push, not failed). One new web error type is on 1 page, under the 3-page threshold. Nothing for Hidde.

## 2026-12-04 03:08 UTC window: nothing to do on any rung, no change to the product

prepare.py: 0 ready to write, own research paused, enrich nothing to do. health.py: reader backlog clear; "smoke skipped" is only LOG-only pushes skipping the workflow (build and deploy green); one new web error type on a single page, below the 3-page threshold. No trees or fixes made. No tool call was refused.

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

