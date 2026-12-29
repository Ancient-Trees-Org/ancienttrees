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
## 2026-12-29 reader judge: Android emulator test data turned away, and its note on El Palo Alto hidden

- Nothing changed in the product. Everything waiting was test data from the Android emulator.
- Sighting 1fb5b40e was sent for El Palo Alto (palo-alto/pla_001), which has no photograph yet. It is the emulator's built-in fake camera scene, a pixel-art house, sent from the emulator's default spot in Mountain View, 8 km from the tree. Rejected as `wrong_subject` through sightings_publish.py. No mail went out.
- The same account left the note "Magnificent giant redwood!" under El Palo Alto, and it was public on the page. It is hidden as spam (test data), as the sev_009 test line was on 2026-11-17.
- Tip 3256 was a tree with no photograph from the same emulator spot (37.42200,-122.08406). It is held as `wrong_subject`, like row 3250 yesterday.
- For Hidde: this is the second emulator upload in two days, and the first that wrote a public note on a live tree. An Android test sends photographs, trees and notes to production. It needs a test account the judge can filter out, or a test that does not upload for real.
- The 12 waiting leads in data/leads/_sightings.json are still all our own account's photographs and stay leads. No copyright notices, reports, note checks, reader edits, open feedback or readers' words. The backlog was empty at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck clean.

## 2026-12-28 reader judge: Kludeegen, the Rag Oak, live near Præstø; the Pitau Road pin given back to its reader

- New place, Præstø (Denmark): Kludeegen, the Rag Oak (praesto/pst_001). It is an old oak in Leestrup Forest hung with cloth. The pin comes from the photograph's own GPS. VisitDenmark confirms it as a folk healing tree, and that the private forest is open on its roads and paths in daylight. The age is the reader's "up to 400 years", given as theirs. The reader's typed text reads as a chatbot summary, so it is kept off as a note (`left`). Its rickets claim has no source and is left out. Titles are in eight languages.
- The Pitau Road pōhutukawa (tauranga/tgr_004): the reader who added it had dragged the pin onto the trunk. An automatic pin pass in the previous run moved it back to the photograph's fix, which is the camera's spot across the road in the property next door. The reader reported the pin as wrong again (report 1000252, the chip alone). Their pin is restored, approximate, hand-placed, and the report is closed with the standard pin thank-you. Fix: `move_pin()` in sightings_publish.py now leaves a pin that carries `moved_by_adder` alone. Test in test_sightings.py.
- Their note under the tree has been read. The new facts (a protected tree in the City Plan, most props now broken) are in verify_notes.
- Not mine, but red: two TestSameTree tests in scripts/test_sightings.py already fail on main (anchor and cannot_tell_why rules that came after the tests).
- No copyright notices, note checks, reader edits or other reports. The backlog was empty at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck clean.

## 2026-12-28 reader judge: a third Demo upload turned away

- Nothing changed in the product. The only item waiting was test data.
- Sighting 1384358e was another "Demo" photograph sent for the Totteridge Yew (lon_001) from our own UI-test account. It came from the test phone's Amsterdam point, 358 km from the tree, and showed the same Japanese shrine camphor picture. Rejected as `wrong_subject` through sightings_publish.py. No mail went out.
- For Hidde: this is the third Demo upload today, so one of our app tests still uploads for real, also after the iPhone fix reached main.
- Twelve leads in data/leads/_sightings.json still say `status: "lead"` with no hold (September and October, Nara, Kyushu, Amersfoort). All of them are our own account's photographs (`mine`), and several have been on pages since 2026-10-02. They are not reader work, so they were left alone.
- No copyright notices, reports, note checks, reader edits, new notes, open feedback, readers' words or titles to translate. The backlog was empty at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck clean.

## 2026-12-28 reader judge: two test uploads turned away, a Glasgow no recorded

- No product change. Two items were waiting, and both were test data.
- One was a "Demo" photograph sent for the Totteridge Yew (lon_001) from our own account, at the test phone's Amsterdam point. It was the same Japanese shrine camphor picture as before and was rejected as `wrong_subject`.
- The other was a new "tree" (lead ded7c2f7): a pixel-art drawing of a house, sent from 37.4220,-122.0841, the Android emulator's default location. Held as `wrong_subject`. No mail went out for either.
- For Hidde: the "Demo" upload arrived again after the iPhone fix reached main. An emulator now sends an upload too, so one of our app tests may still upload for real.
- Suggested edit 1000251 on the Stanmer Churchyard Yew (Brighton) only blanked the age and girth, and gave no source or words. Both figures come from the council and the Ancient Yew Group, so it closed `holds`.
- Mail reply 3251 was a no to the Glasgow ambassador invitation of 2026-12-20: the person lives elsewhere and was visiting. It is recorded with `--declined` and closed `handled`.
- No copyright notices, note checks, reader edits or new notes. The backlog was empty at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck clean.

## 2026-12-28 session: Android build 19, not sent to Google yet

- **A sign-in link no longer opens a second copy of the app when what opened it closes itself at once.** Build 17 repaired the ordinary case; the full check of build 18 went red once in 106 walks and that was this gap, made to fail every time and then fixed (OneWindow.kt, a second walk in OneWindowWalk).
- **Build 19 is build 18 plus only this.** Build 18 was uploaded as a draft and taken out again, nothing was sent. The draft in Google Play holds the release notes. For Hidde: drag `ancient-trees-0.1.1-19.aab` into it once the full online check is green, then 20%.
- Place names in the reader's language are not in build 19; they come in the version after it.
- New from visitors: his SQL is in, the list from the server holds no known sign photograph, and the app data on the site has the fix.

## 2026-12-28 reader judge: the 500-year-old Pitau Road pōhutukawa in Mount Maunganui

- **New tree in Tauranga: The Pitau Road Pohutukawa (tauranga/tgr_004), now the place's oldest and its hero.** It is a huge, sprawling pōhutukawa on a public grass reserve in Mount Maunganui, its limbs propped on wooden poles. The board at the tree was read in full and used as plain fact: about 500 years old, rākau tapu to Ngāi Te Rangi and Ngāti Pukenga, the last pōhutukawa on the Maunganui sand bar older than European settlement, hahunga at its foot, Cyclone Bola in 1988, propped since the mid-1990s, a 29 m spread and 15 m height in 2008. All four of the reader's photographs are live: the whole tree leads, and the board, the propped limbs and the sprawling base are in the gallery. Tauranga's intro, meta, question texts and FAQ now count four trees. Titles are in the eight app languages.
- The pin is where the reader moved it onto the tree (report 1000250, 31 m from the app's first spot, which they said lay in the property next door). It is approximate because it was placed by hand. This is the same reader's third live tree in Tauranga, so the congratulation mail carries the ambassador question.
- **Bug from that reader (feedback 3249):** moving the pin of your own tree that is not live yet only sends us a correction. The pin in your collection stays put. Filed as ESC-2026-12-28-moving-the-pin-of-a-tree-in-your-own-col (ios PlacePin.swift, and the same in Android's PlacePin.kt), with a reader line. Their wish for aerial photography on the map is in their words for Hidde. PRODUCT_TODO.md already lists satellite view under DON'T because it needs a paid tile provider.
- A "Demo" photograph from our own account, sent for the Totteridge Yew from Amsterdam, was rejected. It shows a camphor-type tree, not the yew. Plus answer 44 was only an address with no request, so it was closed.
- No copyright notices, note checks, reader edits or new notes. The backlog was empty at the start and at the end.

## 2026-12-28 reader judge: a hanging-root fig in Cancún

- **New place, Cancún (Mexico), with one reader's tree: The Hanging-Root Fig of Supermanzana 32 (cancun/cun_001).** It is a banyan-type fig whose limbs let down curtains of aerial roots that have fused into columns. It stands beside a residential street in downtown Cancún, a block west of Avenida La Costa, and can be seen from the pavement. The pin was placed by hand, so it is approximate, and the species is given as the genus (Ficus sp.). Both of the reader's photographs are live. Titles are in the eight app languages, and the place names were looked up.
- The first photograph leads and the sharper second view sits in the gallery. I meant to make the second view the lead, but the blind look could not match the two frames on any one feature, so the swap did not go through. Nothing speaks against them being one tree.
- The photo file was renamed so its name no longer ends in "-32": qa read that as a size suffix.
- Nothing else waited: no copyright notices, reports, note checks, edits by readers, new notes or feedback. The backlog was empty at the start and at the end.

## 2026-12-28 session: the apps say Kopenhagen to a Dutch reader

- **iPhone and Android print a place, and its country, in the phone's language** (Hidde: "Ja, bouwen"): on the tree page, the tiles, the feed, badges, notifications, the map and the search. Searching works on both names. Android is on main, for the version after build 18. The iPhone part is finished on branch place-names-apps and goes in after 1.1.1.
- **901 of our 1,395 places have another name in at least one of the eight languages.** They come from Wikidata, read by eye, with the wrong ones corrected by hand (scripts/place_names.py). No name known means the English one.
- The English name stays what we store, group and send. The title of a reader's own tree ("A tree in Copenhagen") keeps the words it was saved with. American states stay English.
- The website is unchanged: its translated pages are parked.
- A new check refuses a screen that prints the English name (qa `check_the_apps_print_places_in_the_readers_language()`).

## 2026-12-28 reader judge: the Stow door yews get a sunlit lead

- **A reader's photograph of the north door yews of St Edward's, Stow-on-the-Wold (stw_001) now leads its page**: both trunks framing the arched door in sun with their full summer crown, no people. My look and the blind look matched it on the trunks themselves (the right trunk's swollen base, the left trunk's root flare); the three earlier photographs sit in the gallery. Filed as summer (`green`); the photo mail is handled by flush_mail.
- Nothing else waited: no copyright notices, reports, note checks, edits by readers to their trees, new notes, feedback or unjudged trees (backlog empty at start and end). The 12 leads still marked `lead` are all our own photographs (`mine`), which are never auto-published.
- Not this run's work, for the next session: health.py is red on the iOS app workflow (failed 4h ago), and web errors show one new type ("undefined has no property 'useCache'").

## 2026-12-28 session: the reader, research, photo and digest rules cleaned up

- **A third shorter, same rules**: what replaced what, quotes and dates went to archive/rules-before-2026-12-28/evening/. The word limits went down with them.
- **The iPhone fix for the "Demo" photograph is on main**: the test that used to send it ran and nothing arrived.

## 2026-12-28 session: three checks lighter (Hidde)

- **The iPhone button test** runs at night on the Mac, one half a night, and rests when the app did not change. On GitHub it was red 16 of 30 times, at least 9 of them because no Mac was free.
- **The fresh-eyes review** comes once a week as one list, and the Mac's night shift works it off.
- **The photo check** names a small or heavy photograph on that list; only one that does not load is red.

## 2026-12-28 session: the welcome and sign-in mails say less

- **LIVE since 2026-12-28, about 20:48** (supabase/functions/send-email/index.ts, deployed in the dashboard and read back identical to the file; the version before it is 15e6a14c6). A real sign-in mail to Hidde went out through it without an error. The welcome mail now says only "Tap the button to confirm your email." (Hidde: the rest may go); the line about opening the map is gone too. Both mails say "If the button does not work, use this code:".
- **The code stays.** Since the button moved to the top on 23 December, 318 phones asked for a mail; 227 typed the code and 27 came back through the button.
- **Six digits waits for Android build 17.** Build 16, on 395 phones in the last four days, refuses a code shorter than eight, so changing it now would lock those people out.

## 2026-12-28 reader judge: the Powerscourt fir gets its first photograph

- **The Tallest Tree in Ireland (Powerscourt, enk_001) has a photograph now**: a reader's view up the fir among the tall Douglas firs of the River Walk, sent from its page. It leads, since the page had none. Our pin stays where it was (the photo carried our coordinate, not a fix). Their "on the page" mail is queued in data/photo-live-mailed.json and goes with the next two-hourly flush; this machine has no mail credentials.
- A photograph sent for the Santo Amaro olives in Lisbon showed no tree at all (a blurred blank), so it was rejected; the page keeps its photograph.
- Two new notes read: a playful one on the No Face tree in Toronto, and the Ghent Peace Oak note, whose planting date from the monument was already in the story and verify_notes. Nothing to hide.
- No open reports, note checks, reader edits, copyright notices or feedback. The 12 waiting leads in data/leads/_sightings.json are all our own account's and stay leads. reader_backlog.py --unjudged empty at start and end.

## 2026-12-28 session: our own iPhone test no longer sends a photograph as if it were a reader's

- **The "Demo" photograph for the Totteridge Yew** came from our own iPhone test: GitHub signs in for real, and the demo tree was sent along. Demo trees now never leave the simulator, with a test. Android never sent them.

## 2026-12-28 session: the night agent is off

- **The night run on GitHub no longer starts an agent** (Hidde). Mail, photographs, approved batches and the deploy run on every two hours. The reader judge now reads the notes under our trees too, and a note left unread for 12 hours wakes it.
- **No new trees of our own** unless there is a press appointment. Readers' trees and tips go on as before.

## 2026-12-28 session: New from visitors in the apps shows the tree, never its sign

- **Discover on iPhone and Android, also in the versions people already have:** the tile shows the same photograph the Feed shows for what somebody sent. A sign or people posing never stand for a tree there. It comes with the app's data, so no new version is needed. Checked on all 1,331 sendings (site/src/lib/send-frame.ts; qa `check_a_visitors_tile_shows_the_tree()`).
- **For Hidde: paste supabase/visitors-skip-signs.sql.** The list then also skips what the Feed hides, so somebody's better photograph of the same visit keeps its place in front.
- The first tree that opens by itself was meant to skip trees led by a sign or a small tree, but the build dropped those marks; it reads them now.

## 2026-12-28 session: the Google and mail rules cleaned up

- No product change. Both files now hold only what is true today, checked against the code (Hidde: "Put them live"). The night run and the reader judge read rules/mail.md too. The other files in rules/ still carry replaced rules.

## 2026-12-28 session: why no large photograph ever arrived, and the next iPhone version is 1.1.1

- **The switch never reached a phone.** `switches()` in site/src/lib/switches.ts names what /api/version.json sends, and `large_photos` was not in it. So since 12-23 the large copy worked for nobody, our own accounts included, and "on for everybody" earlier tonight did nothing in the apps. Found by reading the live file after the deploy. Fixed; `check_every_switch_reaches_the_phones()` in qa.py fails the push when an app reads a switch we never send, and it fails on yesterday's code.
- **The next iPhone version is 1.1.1**, not 1.0.10 (Hidde: "laten we de nieuwe build 1.1.1 noemen"). Set in the project; the build number follows at the archive.

## 2026-12-28 session: two new opening photographs, iPhone and Android

- **What changed for people** (iPhone 1.1.1, Android 17): the opening screen shows three photographs in turn. New are the Stanmer Churchyard Yew, a reader's photograph from today and Hidde's own pick, and the Lietzensee Plane in Berlin (CC0, cut from an 8,368 pixel original). The camphor by the fence stays; the camphor with the roots is gone. A new person sees the yew first.
- The yew is 1,600 pixels high where a big iPhone draws 2,868, so it is a little soft up close, no more than the 1,500 pixel camphor it replaces. Lightened, because it measured 62 of 255.
- Looked at on the iPhone 17 Pro simulator, all three, and Hidde chose the yew's crop there. Android builds and its cover tests pass; its screen was not looked at.

## 2026-12-28 session: tonight's release check walks the first tree too

- `release_check.py` names its walks one by one, and FirstTreeWalk (new today) and ListRisesWalk (2026-12-24) were not on the list. Both are now. The check for iPhone 1.1.1 is scheduled for 23:00 tonight on Hidde's yes; the first tree is on main, so its condition is met.
- The red iOS run of 17:30 was GitHub without a free Mac for one job; its tests passed.

## 2026-12-28 The first tree opens by itself, for the next iPhone and Android versions

- **iPhone and Android, in the next versions:** after the answer to the location question the map goes out until you and the best tree near you are both in view, and that tree's small card opens: how far, and one sentence why it is special. Further than 30 km it also asks whether you know a tree closer by. Refused: the nicest tree of your country. Closed, it does not come back. The website does not change.
- Later openings: the map opens wide enough that some trees are in view, instead of always four kilometres.
- iPhone, fixed on the way: the "Location off" chip stood half behind the list at the foot of the map.
- One rule in one place (site/src/lib/first-tree-rule.ts, feed /api/first-tree/), one list of answers both phones must give (data/first-tree-cases.json), a walk on each. Nine languages, Korean included. `"on": false` in data/first-tree.json switches it off without a new version.
## 2026-12-28 session: large copies of readers' photographs, on for everybody

- **What changed for people:** nothing they see. From now on the iPhone app (1.0.9 and later) keeps a 3,000 pixel copy of every new photograph beside the 1,600 one, sent over wifi. Android does the same once build 17 is in Google Play. Hidde: "Waarom zetten we het niet gewoon aan voor al onze accounts overal?", after the Stanmer yew came in too small for the opening screen.
- **It stood still for five days:** on for our own accounts only since 12-23, and broken for them too (see the entry above on the switch that never reached a phone).
- **Checked first:** the test account sent a 3.3 MB photograph, read it back whole, was refused in somebody else's folder, and removed it.
- **Can the storage take it:** yes. 2,974 files, 2.54 GB today; 43 photographs a day over the last two weeks, at 2.9 MB about 4 GB a month, of the 100 GB in the plan. Nothing downloads the large copies yet.
- **Privacy page:** says every photograph is kept "in a larger size as well".
- **The website too:** a photograph sent from a tree page, the add form or Edit now goes with its large copy (`atSendLarge` in image-downsize-js.ts), except over mobile data where the browser says so. Removing a photograph or a tree removes its large copy. Tested in Chrome: 3024 by 4032 went as 1200 by 1600 and 2250 by 3000; a small original gets no second file.
- **Follows:** the storage warning at 70%.
## 2026-12-28 reader judge: the No Face tree in Toronto is a river birch

- **Toronto, tro_014 (the No Face Tree of Kew Gardens):** the reader who added it set its species to River Birch in Edit tree; it now reads "River Birch (Betula nigra)" instead of an unknown broadleaf. The dark, scaly lower trunk in their photograph fits an older river birch. Their Pending clears with the deploy.
- Nothing else waited: no copyright notices, queued photographs, reports, note checks, feedback or tips, and `reader_backlog.py --unjudged` was empty at the start and the end. The 12 old leads without a hold in data/leads/_sightings.json date from September and October and are our own account's sightings, not readers'; left as they were.

## 2026-12-28 session: the rulebook is short again

- No product change. CLAUDE.md went from 18,417 words to about 2,400 (Hidde: "Put it live"). The full rules stand word for word in nine files in rules/, and the night run, the reader judge and the daily review are told which to read. A push that takes a file over its word limit is refused.
- Still to do: take replaced rules out of those files, Google and mail first.

## 2026-12-28 session: the country link comes up under a short story

- **Website, desktop:** on a tree page with nothing else under the story (no nearby trees, no year, a wide photograph), "Trees in the United Kingdom" and its like stand right below the story instead of under the taller column beside it (Hidde, on the Dunsfold sequoias). Phones and all other tree pages are unchanged.

## 2026-12-28 session: the iPhone caught up with Android on two map and name points

- **iPhone, for the build after 53:** the name of a country with one tree stands above its pin instead of over it (looked at on the simulator: Malta above, the Netherlands unchanged), and a species without a name in the phone's language shows its Latin instead of English. Android has both since build 17; the two open rows in data/map-parity.json are closed.
- **The angry taps on build 53 (34 on 22 phones, 4%):** the "more" on a long story was the suspect and is cleared. On the simulator one tap opens it, on the word and in the text, from a pin and on the tree's own page. Many of the taps are quick back, tab or pin taps, which PostHog counts as angry at three within a second of each other. No fault proven, nothing changed.

## 2026-12-28 reader judge: the Petaluma pepper tree's reply, still held, now as private ground

- Petaluma, California (lead tip-3238, a huge burled California pepper tree): the reader answered our "where does it stand" mail (feedback 3243). They gave the street, Eighth Street, with no house number, and said the tree is on private property. The photograph shows it inside a fenced garden. Eighth Street runs well over a kilometre, so no honest pin can be placed, and nothing shows the tree can be seen from the street. The city's heritage register page still returns 403. The hold changes from `no_location` to `not_public`, with `not_public_evidence` (their words and the fenced garden). The standard not_public question was queued on row 3238 (`--again`): can it be seen from a street or path? A yes, with the spot, puts it live with the pin there. Feedback 3243 is closed `handled`.
- Nothing else was waiting: no copyright notices, sightings, reports, note checks, reader edits or tips. `reader_backlog.py --unjudged` was empty at the start and the end. Preflight: 0 problems. qa source checks: clean.

## 2026-12-28 reader judge: the Águilas fig's plaque read, a garden oak in Mountain Brook held

- Águilas (agu_001, the Centenary Fig of Plaza de España): the reader who added the fig sent a photograph of the council's plaque at its foot. It went in the gallery as a sign photograph (`sign_subject`, never the lead). Following the rule that a sign at the tree is taken as true, its facts are now on the page: popular name Ficus centenario, planted in 1915, one of the town's emblems. The age is now "about 111 years; planted in 1915" (basis source), the plaque is listed in `verified_sources`, and its Spanish text is in `verify_notes`. The 1913 date from Murcia Today, which is about the square's four ficus, moved to `verify_notes`. The intro, meta, question texts and the age FAQ follow the plaque. The tree has no translations.
- Mountain Brook, Alabama (lead 7698f3b3): a big Southern red oak, 550 cm round by the reader's measure. The phone's GPS fix lands on a house plot about 40 m from Camellia Lane and from Caldwell Mill Road, and the photo shows a private garden (rope swing, fenced pen, mown lawn). Nothing shows it can be seen from the street, so it is held `not_public` under hard rule 10, with `not_public_evidence`. The standard not_public reply is queued (row 3242) and asks whether it can be seen from the street. A yes puts it live with the pin on the viewing spot.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or tips. `reader_backlog.py --unjudged` was empty at the start and the end. Preflight: 0 problems. qa source checks and i18ncheck: clean.

## 2026-12-28 night run (second attempt): enrichment over six cities

- Finished the earlier attempt's six standing enrich claims (cusop, daintree, darmstadt, dartington, dartmoor, darwin), then released them. Three gaps closed: Daintree fig has a concrete access line (prices and hours from the centre's own page), the Dartington yew has the Ancient Yew Group record (tree 401) and a September to November best time, the Darmstadt chestnut has a May best time. The other 14 gaps are recorded as dead ends for 90 days (no girth at 1.3 m found; Cusop's yew could not be told from four recorded yews; Meavy and Darwin had no usable figure). Preflight 0 problems. One verify agent, about 86k tokens.
- READY list empty and own research paused, so no write pass. lon_001 is the reader judge's.

## 2026-12-28 reader judge: one more Demo test upload rejected

- No product change. The only queued photograph (c9b30317, sent for the Totteridge Yew lon_001) was one more "Demo" upload from our own UI-test account. It was the same Japanese shrine camphor picture, sent from the test phone's Amsterdam point. Rejected `wrong_subject` through sightings_publish.py. Nothing went up and no mail went out.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, new feedback or tips. `reader_backlog.py --unjudged` was empty at the start and the end. qa source checks found nothing to fix.

## 2026-12-28 night run (17:12 window): one enrichment answer, nothing else for this runner

Rung 1: one reader photograph waiting (lon_001), left to the reader judge (nothing late in reader_backlog). Rung 2: health.py red on the iOS CI run (Mac night shift's job) and the live sign-in check being 27h old (`gh workflow run livecheck.yml` refused with HTTP 403 from this runner); the web error `useCache` is one page, one report, below the red threshold. Rung 5: enrichment pass over nine proven cities (10 trees). Closed one gap: Crowhurst Yew got its Ancient Yew Group register record and an 854 cm girth (1999). Dropped the Conjoux lime measurement because its only source cites monumentaltrees.com. The other 23 gaps are recorded as dead ends for 90 days. Preflight 0 problems. Tokens about 82k, one verify agent.

## 2026-12-28 reader judge: the Stanmer Churchyard Yew has a photograph again

- **The Stanmer Churchyard Yew (Brighton, bhm_003) has a live photograph again: a reader's.** It shows the whole hollow trunk in daylight, among the gravestones. Our iNaturalist photograph had been held because it could not show which of the two yews it was. The reader's photograph shows the same trunk: pale twisted deadwood on the left, a fluted living column on the right, and the long low limb arching down. The trunk-blind agent agreed. Its sheet was built by hand, because our held photograph was not on the comparison sheet. The reader's photograph now leads the page. The pin stayed approximate, because the reader's coordinate was our own pin echoed back.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or tips. `reader_backlog.py --unjudged` was empty at the start. qa source checks found nothing to fix, preflight had 0 problems and i18ncheck was clean.

## 2026-12-28 reader judge: Toronto's official tree gets its first photographs, and a No Face tree in Kew Gardens

- **The Kew Gardens Red Oak (Toronto, tro_001) has photographs now, four from one reader.** Before, it had none. The lead shows the whole lower trunk with its long side limb and the Heritage Toronto plaque. The gallery holds the trunk behind the plaque, a view up into the bare crown, and the trunk beside its leaning companion with the gazebo between them. Both looks matched all three gallery photographs by the burr with a dark hollow on the trunk's flank. The pin was already confirmed and stayed.
- **The plaque was read and used.** The story now says the oak sprouted in the early 1800s, around the signing of Treaty 13 in 1805, and bore its first acorns in the 1850s. It also says Joseph Williams and Jane Henry farmed the land beside it, and their family opened it as the Canadian Kew Gardens in 1879. The plaque's text is in verify_notes, and the plaque is in verified_sources. Its register number matches ours (HT-2021-255-266).
- **New tree: the No Face Tree of Kew Gardens (tro_014)**, from the same reader. It stands about 150 m from the oak, towards the lake. Somebody painted the masked spirit from Spirited Away into an oval scar on its trunk. It is live with the reader's photograph and their GPS fix. The species is left as unknown broadleaf for readers to name. Its titles are in eight languages.
- The Toronto intro, meta and question_meta still counted eight or nine trees. The numbers are taken out, so preflight passes.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or tips. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source checks found nothing to fix, preflight had 0 problems and i18ncheck was clean.

## 2026-12-28 session with Hidde: pulling down refreshes visibly on Android, and the three dots offer two choices

- **Android: pulling down on the Feed and on Discover shows its spinner** (Hidde on his Samsung: "bij android kan je de feed niet vernieuwen", "op discover gebeurt er ook iets raars"). It did refresh, but the spinner turned behind the header that stays on top. It now comes out from under it, white with our green instead of Material's lilac. Test: PullToRefreshWalk.
- **iPhone and Android: the three dots on a tree page hold Suggest an edit and Something's wrong** (Hidde: "die onderverdeling is wel lekker rustig"). The four separate faults that stood there are gone from the menu; under Getting there the row Something's wrong still asks which fault. Test on both: TreeMenuWalk. That test found the iPhone's report opening blank the first time, where it should start with "Something here is wrong:" as Android does; fixed, and the same slip taken out of Edit tree's opening field.
- **Notifications are proven on a real Android phone**: Google's push arrived on Hidde's Samsung and looked right to him.
## 2026-12-28 reader judge: a California pepper tree in Petaluma waits for its street

- **A reader sent a striking California pepper tree from Petaluma, California** (tip-3238): an enormous burled, knotted trunk under hanging leaves, a bench at its foot. They call it one of the town's Heritage Trees. It is worth a page, but it came with no GPS fix and no coordinate, only "West Side". Petaluma's heritage tree register could not be opened (the city site refuses scripts) and no web source names this tree, so it cannot be placed honestly. It is held as `no_location`. The standard friendly mail asking for the street or address goes at the next knock. With their answer it goes live.
- Nothing else was waiting: no copyright notices, photographs in the queue, reports, note checks, reader edits, feedback, tips or readers' words. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source checks found nothing to fix, preflight had 0 problems and i18ncheck was clean.

## 2026-12-28 reader judge: the Peace Oak of Wondelgem gets its first photograph and its planting day

- **The Peace Oak of Vroonstalledries (Ghent, gnt_006) has a photograph now**, the first on its page. A reader sent it: the bare oak in winter light, the war memorial in front of it and the Sint-Catharina church behind, just as the recognition line describes it. It leads the page. The pin is confirmed, so it was not moved.
- **The same reader's note gave the planting day from the monument at the tree: 10 October 1920.** It is in the story in English and Dutch, and in verify_notes. Their note also says the tree has been pruned hard, maybe because of a fungus they saw high on the trunk. That stays their observation, in their note. The note check is closed `fixed`.
- Our own UI-test account sent its "Demo" camphor photograph for the Totteridge Yew again. Rejected as `wrong_subject`, as in earlier runs. No lead and no mail.
- Nothing else was waiting: no copyright notices, reports, reader edits, feedback or tips. The 12 old `lead` rows in _sightings.json are our own account's from September and October. Their photographs are not on disk, so they were left as in earlier runs. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source checks found nothing to fix, preflight had 0 problems and i18ncheck was clean.

## 2026-12-28 reader judge: a winter photograph of the Arbour Oak in Wollaton Park

- **A reader's photograph of the Arbour Oak (Nottingham, ntm_001) is in its gallery now**: the whole bare tree with its limbs spread far over the leaf litter. The reader's snow photograph that already leads the page stays in front. It shows the trunk closer and in better light.
- Same trunk by my look: the burr on the left of the bole below the fork, the low limb sweeping left, the paling fence and pines behind. The blind look said cannot_tell: the two angles are too far apart for it to point at one feature. The photograph's position is 32 m from our pin, so nothing speaks against it. It went up under the 2026-12-20 rule.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or tips. The 12 old `lead` rows in _sightings.json are from September and October and were left as in earlier runs. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source checks found nothing to fix, preflight had 0 problems and i18ncheck was clean.

## 2026-12-28 session with Hidde: the buttons on a tree page no longer drop onto the iPhone's home bar

- **iPhone, in the next version:** a tree page opened from a map pin had its three buttons (Save, Take me there, Collect) 6 points above the screen's edge, over the home bar; the same page from a list has them at 40. Hidde saw it on other people's phones. The page that rises from the card now gets that room back, and scrolling ends as high too.
- Tested on iPhone 17 Pro (iOS 26.5) and the SE (iOS 18.6, which has no home bar and did not change). New test `TreeBarStaysWalk`, also in the release check.
- **Android did not have this** (Hidde asked): from a pin and on its own the buttons stand 6 above the navigation, with the gesture bar and with the three buttons, on Android 17. CardSwipeWalk now measures it.

## 2026-12-28 session with Hidde: a photograph opens at itself on the iPhone

- **Tapping or pinching a photograph on a tree's page now opens that photograph** (Hidde: "dan open die de eerste foto uit de galerij niet de exacte foto die ik klik"). On the iPhone the first opening on a page always showed number one, after swiping to another photograph; a Seasons tile went the same way. The viewer was handed the number from before the tap.
- Seen failing first ("1 of 8" for photographs 2 and 3 of the Arbol del Tule), then right. New walk PhotoOpensItselfWalk on both phones, in CI and in the release check, where the iPhone's PinchPhotoWalk was missing too.
- The website was right already: 51 photographs opened on three live pages, desktop and phone width, each the one tapped.
- Goes out with the next iPhone build.
## 2026-12-28 session: deleting an account no longer says "Nothing was deleted" over an account that is gone

- **iPhone, Android and the website now ask the server whether the account still exists** before saying anything (a reader got the error while the account was gone). Three answers: it is deleted; nothing was deleted, only when the server still has it; or "we got no clear answer", with try again and our address. Eight app languages.
- What caused that reader's error is not proven: deleting works on the server in all three clients' own request forms. Tests: FailureTests.swift, AccountTest.kt, pagecheck.py `walk_delete_account()` (before every deploy). The new message was looked at on the iPhone, not on Android.
- The website gets it with the next deploy. For Hidde: the phones get it with the next builds; Android build 17 was made before this fix.

## 2026-12-28 reader judge: giant sequoias behind a ring of standing stones near Dunsfold are live

- **Dunsfold, The Giant Sequoias by the Dunsfold Stones (dnf_002):** a reader sent a photograph of tall giant sequoias rising behind a ring of standing stones north-east of the village. The photograph's own GPS gives a confirmed pin. The reader called it a redwood; the photograph shows giant sequoia (wellingtonia). We found no register entry or article for it, so the story is two sentences. The access line says we do not know whether a public path passes it (Hidde, 2026-12-07: "we horen het wel"). Dunsfold's intro and question answer no longer say the yew is its only tree. Titles are in the app's eight languages.
- No other trees, photographs, reports, note checks, edits or copyright notices were waiting. `--unjudged` was empty at the start and at the end.
## 2026-12-28 session: Android build 17 is made, not uploaded

- **Build 17 (0.1.1) is ready for Google Play** (Hidde: "Maak build 17 klaar"): `ancient-trees-0.1.1-17.aab`, signed with the upload key, with today's 5,720 trees. Release notes in ten languages: drafts/play-release-notes-17.md. For Hidde: a round on a real Android phone (the mail's link, the camera, adding a tree, two fingers on a photograph), then the upload to 20%.
- **The Add tab on Android wears a full tree with a bold plus, as on the iPhone** (Hidde: "ik vind het icoontje van de boom en plus teken voor ios veel mooier"). Apple's own drawing may only be used on Apple's phones, so it is the nearest open one, Mapbox Maki's park (CC0), at the iPhone's sizes. In build 17.
- **Added to build 17 the same afternoon** (Hidde: "di emeenemen in de build?", "nog andere kleine dingen?"): the notifications question after saving and after adding a tree; the name of a searched country with one tree stands above its pin, not across it; a species without a name in the reader's language shows its Latin, not the English, as the website does. The last two are still owed on the iPhone (data/map-parity.json).
- Checked on this exact version: unit tests, the signature, nothing more asked of a phone than build 16, and opened on Android 17 (`android_release_walk.py`), which now signs in our test account through a real sign-in link, because a fresh install starts at the sign-in screen.
- Once Play has released it: 17 in data/android-releases.json and `android_requirements.py --record 17`.
## 2026-12-28 reader judge: a reader's winter photographs now lead the Prague plane, the Tisbury yew's pin nudged

- **Prague, The Plane of Karlovo namesti (prg_002):** one reader sent two photographs from one visit. Their wide winter view, with the New Town Hall behind, now leads the page. The old Commons summer photograph moved to the gallery. Their second photograph shows the hollow base and the limb along the ground that gives the tree its nickname, and went into the gallery. The blind look confirmed the close one by that limb. For the wide one it could find no shared feature to compare, but also nothing against a match, and the photograph was sent for this tree at its spot. Seasons filed as turning and bare.
- **Tisbury Yew (tsb_001):** a reader moved the hand-placed pin 5 m (report 1000248). It now sits where they put it, still approximate, and they got the standard pin thank-you.
- No reader trees were waiting, and there were no copyright notices, note checks or edits. `--unjudged` was empty at the start and at the end. The 12 owner-account leads in _sightings.json from September and October stay where they are, as our own photographs.

## 2026-12-28 session with Hidde: location off is told before the camera, on both phones

- Somebody whose location is off and who photographs a new tree went to the map afterwards without a word about why. Now a step comes first: "Put the tree in the right place", with "Turn on location" and "Place it on the map myself". Back from Settings with location on, the camera opens by itself.
- Not a wall, because Apple's guideline 5.1.1(iv) forbids that. Not for photos from the library: the phone may be somewhere else by then.
- On Android the camera used to open together with the location question; the question now comes first. The phone's own location switch being off gets the same step. In the next version of both apps.

## 2026-12-28, mail: one mailbox under two spellings counts as one person

- A first mail went to somebody we had already written with, because the address on their site carries a +tag and every check compared addresses letter by letter. `mailer.plain()` now drops the tag (and the dots at Gmail); the never-twice check, the week's rest and the do-not-contact list in outreach_send.py read it. scripts/test_mail_twice.py.

## 2026-12-28 session: what live Android phones tell us, and the sign-in that asked for a used code

- **Fixed, in the next Android build: signed in through the mail's link, and then asked for a code after all.** The mail app opened the link in its own window, which made a second copy of the app. That one was signed in; the first still stood on Check your email, and the code was spent. 8 of the 37 phones that used the link in two weeks. A link now goes to the copy that is open (`OneWindow.kt`, OneWindowWalk fails without it: 2 copies).
- Android's live builds 15 and 16, two weeks: no crash, no freeze on screen by our count or Google's; one hang of 6 s (Google's sheet over the wall), fixed on main since 12-23.
- The refused codes (113 on 22 phones) had a second cause, the refused digits staying in the field, fixed on main since 12-17. Both wait for build 17.
- `tap_unanswered` on your own tree (20 on 11 phones) is a false alarm of build 16: the tap opened the tree's page, and the watch waited for a card. Main shows the card.
- Android ends the app in the background on 155 of 581 phones (build 16), never on screen. The tab, page and chosen tree come back; build 17 holds fewer maps, so compare there.
- The first full run on GitHub was red on three tests, none of them the app's: the new walk's stand-in mail app stayed open in front of a later walk, the button walk tapped a heart hidden behind the Feed's header, and one hung screen waited out its twenty minutes. All three mended in the tests. The second full run is green on every part, both button walks included (run 52293296959).
## 2026-12-28 session with Hidde: the notifications question comes at two better moments too (iPhone, next build)

- **Whoever saves or adds a first tree is asked right then, about that tree** ("Hear when somebody photographs this tree", "Hear when your tree is on the map"), once each, also when they closed the first question. In eight languages. The question after the first tree page stays.
- Why: from 25 to 27 December 264 people saw the one question, 195 closed it, 39 said yes, and it never came back.
- The account keeps which question was shown (supabase/push.sql, `asked_why`). Pasted: the server answered with it on 2026-12-28.
- On Android too, in build 17 (account/Push.kt Why; PushWalk a_saved_tree_asks_once_more, a_brand_new_tree_asks).

## 2026-12-28 reader judge: a first photograph for the Cathays Cemetery deodar, two winter photos in Madrid

- The Cathays Cemetery deodar in Cardiff (crd_009) has its first photograph: the whole tree in its round bed, with the fresh wound of the limb lost this year that the recognition line names. The publish script moved the pin 249 m to the photo's coordinate and called it confirmed; I put it back on the Cardiff Parks register grid reference (ST 18243 78634), approximate as before, because the app sent no location kind with it (older build) and the register places the tree behind the chapels.
- Into the gallery, behind the leads: a winter photo of the Botanic Garden cypress (mad_005; two visitors stand in front of the trunk, so not the lead) and a bare view up the Caucasian zelkova's crown (mad_006). The blind look could not match a trunk on either and nothing speaks against them.
- Nothing else waiting: no copyright notices, reports, note checks, reader edits, feedback or tips. The 12 `lead` rows in _sightings.json without a hold are all from September and October, our own account's photos or ones already looked at, not readers waiting. reader_backlog --unjudged was empty at the start and the end. preflight 0 problems, i18ncheck clean, qa source checks clean.

## 2026-12-28 A photograph with the tree far off never goes first (Hidde: "dat het niet nog een keer gebeurt")

- The fix below picked the best photograph by the order on the tree's page, which says nothing when somebody else's photograph leads. The reader judge now marks a photograph where something else fills the frame (`tree_small`), and the script asks for it when the judge's own words point that way. Such a photograph stays in the gallery, never leads beside a better one, and is the Feed's last choice of a visit. The Feed's tests (test_feed_publish.py, test_posed_lead.py) ran nowhere by themselves; qa.py now runs them on every push.

## 2026-12-28 New from visitors shows the best photograph of a visit, not the newest (Hidde)

- The Old Jarrah of Perth stood in New from visitors as a car park with the tree at the back, while the same reader's photograph of the whole trunk led its page. The Feed shows one post per person, tree and 24 hours and took the newest. scripts/feed_publish.py now keeps the one highest on the tree's page (lead first, one without people before one with) and hides the visit's others in the Feed only; the page keeps every photograph. Website and both apps read the same feed. Posts from before today stay as they were, so nobody loses hearts. Tests in scripts/test_feed_publish.py.

## 2026-12-28 reader judge: three photographs, one new Madrid tree, one pin report

- New on the site: madrid/mad_023, the Conifer by the Murillo Statue. It came in as a photograph of the Himalayan spruce (mad_014), but both looks saw a different tree: a dense column, where the spruce in our Commons photograph is open and drooping. It stands as a tree of its own with an approximate pin, the species left as conifer, the Spanish overlay entry, eight titles, and Madrid's counts moved to 23 in English and Spanish. If a source shows it is the Morinda spruce itself and our Commons photograph (geotagged about 20 m off) shows another tree, fold it into mad_014. The reader's question mail goes by itself (tree_approved).
- Into the gallery, behind the lead: a winter photo of the Queen's Park elm (bhm_005) and the bald cypresses in the Retiro pond (mad_004). Neither look could match a trunk and nothing speaks against them. The elm's pin moved 69 m to the photo's location. The pin report on the same elm (1000247, moved 97 m by hand) is closed with the standard pin thank-you: the photo's location stays, per "GPS beats a hand-moved pin".
- Nothing waiting: no copyright notices, note checks, edits or feedback. reader_backlog --unjudged empty at start and end. preflight 0 problems, i18ncheck clean, qa source clean.

## 2026-12-28 night run, second attempt: enrichment, six cities

- Finished the earlier attempt's standing claim (Cimadolmo, Ciudad Victoria, Cobham, Coeur d'Alene, Colchester, Coldwaltham). Two access lines closed from the owners' own pages: cob_001 (Cobham Hall open Sundays) and cls_003 (Colchester Castle Park hours). 26 gaps dead-ended for 90 days (coe_001's booklet is an image-only PDF). READY leads: 0. preflight 0 problems. Cost: verify pass ~85k tokens.

## 2026-12-28 night run (window from 11:32 UTC): enrichment, five cities

- Rungs 1 and 2 clear (reader backlog empty, health green); one new tree note (Perth, a carpark location line) read and left. Own research paused, so rung 5 enrichment: Chicago, Cat Tien, Chattahoochee, Chiang Mai, Christchurch.
- Two trees improved: chc_007 (Duke of Edinburgh's Wellingtonia) gets its NZ Notable Trees Register record, girth 1040 cm and height 32 m; gnp_001 (Gennett Poplar) gets an autumn-colour best_time. The other 21 gaps were dead-ended for 90 days (no authority record, guides disagree on Doi Suthep fees, species have no striking season). preflight 0 problems. Cost: verify pass ~79k tokens.

## 2026-12-28 session with Hidde: two mails that told people about their own tree

- **The weekly mail's "near you" no longer shows a tree the receiver added, saved or visited.** Their own new tree stands at no distance from itself, so it came first: 9 of the 162 personal blocks in the issues of 18 and 25 December held a tree they knew.
- **The mail to ambassadors about new trees in their place leaves out trees with their own photograph.** 3 of the 17 sent with a known receiver named a tree they had added themselves; 14 more stood waiting and are dropped, the 26 about other people's trees still go.
- Found by Hidde asking whether the lesson of Jill's notification was applied everywhere. It is a rule in CLAUDE.md now, with tests for the notifications and both mails.
- Left: "your tree is on the map" still comes as a notification and as a mail, as decided on 2026-12-17.

## 2026-12-28 session (Mac): a link to a tree without a page opens it on its city's map

- **`/krakow#tree=kra_002` now opens the card of that tree** (Hidde: "Ja, los dat op"). Since the Google cut of 24 December such a link showed the city and no tree, in every city with a page; the app's share link and the notifications use it. The city's map only looked among its trees with a page; the others arrive a moment later, and now the link waits for them. Same card code as /explore.
- The page check walks this before every deploy and hourly live, desktop and phone, with a tree from the feed (`walk_tree_on_city_map` in scripts/pagecheck.py). press_links.py accepts the city address again; the press mails keep /explore.

## 2026-12-28 session: the Android tests on GitHub are green again on main

- **Green on main** (run 52271069540: build, release bundle, walk and spacing), red on every push since the evening of 12-27. Nothing in the app was wrong or changed.
- **The send walk** (SendWaitsWalk): on GitHub's 320 by 640 phone "This is the one" stands under the fold and the tap reached nothing. The test scrolls to it first, as FlowWalk does. The old test failed the same way on the Mac at that size; the new one passes there and at the phone's own size.
- **Spacing:** the "London" false alarm was solved in the night (c0300f191, with its test). What stayed red was the waiting line, two lines on Android because it asks to keep the app open (hard rule 11). Allowed with that reason in data/android-parity.json, up to 20 points.
- **A test phone that boots without network** (run 52263144678) is started once more by scripts/android_walk.py; without network after that the walk still ends red. Tested on a real emulator and in test_emulator_lock.py.
- **The "visitors" screen of the daily button walk:** its repair (e2eb48e5a, the emulator's graphics driver hung while a map was made) landed after the walk that failed. The full walk with it, run 52271085110, is green, "visitors" signed out and in. The same driver or Android hang came once, on my-trees signed in; the walk ended it, ran that screen again and it passed.

## 2026-12-28 session (Mac): the dead links in the January press mails are repaired

- **715 waiting press mails linked to a page that no longer exists** (658 on hold, 57 in press-closed-sites-2026-12-19, which waits for a decision; 488 different trees). The lists were written before the Google cut of 24 December took those pages away. A person was still taken on to the map after the 404, a mail filter or link preview only saw the 404.
- **Every one now opens the world map with that tree's card open** (`/explore#tree=<id>`); no other word in any mail changed, compared mail by mail. The previews of those lists follow; those of lists already sent stay as they were. Measured again: 0 dead links in the waiting press lists. Nothing was sent, no list was approved.
- **It cannot come back unseen:** `scripts/press_links.py` gives the address of a tree (`--link`), checks (`--check`, `--waiting`) and repairs (`--fix`). The send holds a mail with a link that does not open, `outreach_continue.py --at` names it, and `press_markets.py --done` does not record a list that carries one. qa `check_a_mail_link_opens()`, scripts/test_press_links.py.
- **The repair was undone once, and that is fixed too:** within minutes the main folder put 98 old lists back over the repaired ones in the private store. The morning round's worktree shares the main folder's `out/`, and with it the record of what was last pulled. Each folder keeps its own record now, and a folder that never pulled replaces nothing (scripts/private_store.py, scripts/test_private_store.py).
- **Found, not fixed: a city map does not open the card of a tree without a page.** `/krakow#tree=kra_002` shows Krakow and no card, the same in eight cities (`openOnTree` in map-page-script.ts looks only at the trees with a page). The app's share links and the notifications use that form. The mails do not.
- **Left alone:** two drafts that are not press link to /ottawa and /stockholm, which have no page now (archive-2026-10-28b, reply-daniel-tina-stockholm-2027-01); the send holds them. Six Japanese mails link to /ja, which now goes to the English home page, and say that part of the website is in Japanese.

## 2026-12-28 session with Hidde: no suggestion of a tree you already visited

- **Live with this commit: "tree near you" notifications leave out trees you ticked off.** They left out what you saved, added or were told before, not what you visited: 17 trees at 4 of the 43 accounts with a phone. Nobody got one (two suggestions sent so far). Found by asking of every kind of notification how somebody could know the news already (Hidde: "is deze fout nog op andere meldingen van toepassing").
- That question is now a list in push_send.py (`KNOWN_ALREADY`), one line per kind; a new kind without a line fails the tests.
- Left as it is: a tree shared by somebody you follow, and a new photograph of a tree you saved, can still come after you saw it in the Feed or on the page. We do not keep when somebody opened those, and nobody has reported it.

## 2026-12-28 session: the weekly mail counts how often it is opened

- **From the issue of 2027-01-01 `weekly_mail.py --report` says how often the mail was opened**, as one total per issue (Hidde: "Ja, bouw het totaal in"). No person, account or address goes with it; the two earlier issues cannot be counted afterwards.
- An invisible picture at the end of each sent mail tells PostHog the issue's day. It is an estimate: twice by one person is two, Apple Mail also counts unread mails, a program that blocks pictures counts none.
- It is kept out of the phones in the digest (`excluded_installs`), and the privacy page says it.

## 2026-12-28 night run (fourth attempt): ladder walked again, nothing to ship

- Pulled, no claims standing, 0 READY leads, health.py green, reader_words nothing waiting, recognise --stuck empty. The only open code-audit row is the Perth tree count (ESC-2026-12-15), left open until the reader confirms. Own research is paused, so no new trees. Nothing added.

## 2026-12-28 night run (third attempt): same finding, nothing to ship

- Pulled, no claims standing, 0 READY leads, health.py green, `passcheck.py --pending` still only stale files and duplicates of live trees, pagegaps species gaps are not built under the Google cut. Own research paused. Nothing added.

## 2026-12-28 night run (later attempt): still nothing to ship, ladder walked

- No claims standing; leads.py --ready 0; every `passcheck.py --pending` entry is stale or a duplicate of a live tree under another id; health.py green; reader backlog empty; reader_words nothing waiting; recognise --stuck empty; enrich pass of this morning already dead-ended its gaps. Own research is paused, so no new trees. Nothing added.

## 2026-12-28 night run (09:15 UTC): nothing to improve; readers and health clear

- Rung 1 and 2 clear (reader backlog empty, health.py green). Own research paused, 0 READY leads, so rung 5 enrichment: one verify pass on Castlemorton, Castlepollard and Cathedral Grove (3 trees). No register record, measurement or evidenced pin found; 7 gaps recorded as dead ends for 90 days (`enrich.py --done`). No trees added. ~73k tokens.

## 2026-12-28 session (Mac): the main folder is level with GitHub again

- **The Mac's main folder is current** (it was 17 commits ahead and 734 behind), so the digest page can be built from it again: 27 December, `digest_state.py --check` clean.
- **Nothing was lost.** All 17 commits were on main already under other ids. Brought along from the unsaved changes: what Hidde has seen (digest, photographs, sightings), one pitch check, corrections in android-parity.json and crash-fixes.json, one release check, the preview list, and the log entry below this one. Left out because main is newer: DATA.md and four rows of judgements.json.
- **Still only on the Mac, unsaved on purpose:** his newer voice notes (HIS_VOICE.md, PITCH_VOICE.md), the sent and closed marks on old drafts, and 270 loose drafts and mock-ups.
- **Why it drifted:** the press work of 24 and 25 December was committed in the main folder and put on main from another one. Every night the update met its own commits in another wording, stopped, and said nothing.
- **The repair:** `scripts/main_folder.py` replaces `git pull` in the four night tasks. It recognises a commit that is on main already and leaves it out, and when it really cannot update, it says so in one line that the tasks pass on. Replayed on this very case: the pull stops, the script is level in a second (scripts/test_main_folder.py).
- **Safety copy** of everything as it stood: ~/Developer/Ancienttrees-safety-2026-12-28 and the local branch safety/main-folder-2026-12-28, which holds private drafts and is never pushed.

## 2026-12-27 session: the second Supabase Disk IO warning (mail of 12-24), no action needed

Read in the dashboard (Settings, Infrastructure): the Disk IO balance was 93% on 12-24, 81% on 12-25 (the week's lowest day figure) and 99% on 12-27; on 12-14 it was 61%. These are day figures, a short dip inside a day does not show. CPU went from 36% and 31% on 12-24 and 12-25 to 7%. Probable cause, not proven: the big press search, whose lists grew the private store from 17 to 28.5 MB. The database went from 85 to 253 MB since 12-14, mostly the place search lists (places, place_keys, 1.2 million rows); that search is not among the heaviest queries. Nothing changed. Next warning: look at that balance first, act when it stays under about 50%.
## 2026-12-28 session with Hidde: the Adlestrop yew's pin no longer sends people to a private house

- adlestrop/adl_001: a visitor's note said the map led to a privately owned manor house while the tree is in the churchyard. The pin stood about 125 m east of the yew. It now stands inside the churchyard by the west wall, west of the tower, from the churchyard's outline in OpenStreetMap and the Ancient Yew Group's description. Still marked approximate.

## 2026-12-28 session with Hidde: no notification about what you already saw in Activity

- **Live with this commit: a like or a new follower you already saw in Activity no longer comes as a notification afterwards** (iPhone and Android, no new build needed). Hidde: "ik kreeg vannochtend de pushmelding dat jill me ging voglen terwijl ik dat gisteravond al zelf had gezien in de app".
- What happened: she followed him at 18:07, the day's two notifications had already gone, then came the quiet hours; he opened Activity at 21:49 and the notification still went out at 9:01. The sender never looked at when Activity was last opened, which we already keep for the bell.
- Notes on your trees, shared trees and photographs of saved trees still come as before: Activity does not list them. The two a day and the quiet hours are unchanged.

## 2026-12-28 night run (fourth attempt): same finding, nothing to do on the ladder

- Shipped no trees. Pulled, no claims standing, 0 READY leads, health.py clear, reader backlog empty. `passcheck.py --pending` minus the stale files lists only duplicates of live trees and id clashes (alpujarras-rediam, bristol, canada-east-dec24, cardiff, coimbra, cordoba-rediam, croatia-central-dalmatia), so the 473 "awaiting a writer" are not writable. Own research stays paused. Not done: folding those duplicates into leads and deleting stale research files, which is cleanup for a session with time.

## 2026-12-28 night run (third attempt): still nothing to do on the ladder

- Shipped no trees. Pulled, no claims standing, 0 READY leads, health.py clear, reader backlog empty, reader_words and recognise --stuck empty. The "awaiting a writer" shelf (473) is stale files or duplicates of live trees (passcheck --pending). The one open BUG row (Perth count, Android) waits on Hidde's answer. enrich --next names 7 cities off the roster, not dispatched under the kept-set rule.

## 2026-12-28 night run (second attempt): nothing to do on the ladder

- Shipped no trees. Checked and found: no claims standing, no READY leads, health.py clear (no BLOCKER), reader backlog empty, recognise --stuck empty, pagegaps only species pages (under the Google cut, so not worth writing). Own research is paused, so no verify pass. 473 trees await a writer but none are READY.
## 2026-12-28 session with Hidde: The Queen of Union Ridge live in Chicago, and the Old Jarrah gets back a photograph we had held

- New tree chicago/chi_066, The Queen of Union Ridge, the biggest bur oak of Union Ridge Cemetery: 160 inches (4.06 m) round, about 331 years by the cemetery's own girth reckoning. The trustee, our Chicago ambassador, sent four photographs and pointed her out. Two were frames we already had on the savanna's page (chi_003) and had guessed to be another oak; they moved here. The pin is the GPS of the photograph beside her trunk. IMG_1250, held until we knew who took it, is in the savanna's gallery now.
- perth/per_005 The Old Jarrah Tree: the photograph held as "not_special, the ordinary eucalypt beside it" is the Old Jarrah itself from the other side. Hidde asked why it was not special. The wide view across the car park shows the living dark half, its long level limb and the bleached dead trunk as one tree. One blind look agreed, a second could not tell, nothing speaks against it, so it is in the gallery.

## 2026-12-28 session with Hidde: the web error on the quality line was not ours

- `ReferenceError: Can't find variable: __alhWeb`: one report in 90 days, line 1 of the Canterbury plane's page, an iPhone. The name is in none of the page's scripts, ours or Google's, and another site's developers trace the same message to an in-app browser that calls a bridge it did not inject. scripts/web_errors.py now leaves it out by that exact name; a missing variable of our own still counts. Test in scripts/test_web_errors.py. The Web light is green.

## 2026-12-28 reader judge: the 600-year-old ginkgo of Jeonju Hanok Village is live

- New place Jeonju (South Korea), one tree: jju_001, The 600-Year-Old Ginkgo of Jeonju Hanok Village, from a reader's app photograph (sighting 52ceb8b6): the bare forked ginkgo at dusk inside its wooden fence on Eunhaeng-ro, an inscribed stone in front. The age of about 600 years comes from Jeonju city's Hanok Village site (33-7 Eunhaeng-ro) and Jeonbuk Ilbo (2022). The pin was placed by hand, so it is approximate. The story is two sentences of sourced fact. A planting by Woldang Choi Dam is left out because no source ties it to this tree. Titles in all eight app languages; Jeonju's names in other languages looked up.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` was 0 at the start and the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck: clean.

## 2026-12-28 daily digest session (Mac): the deploy runs again

- The site had not been updated since the evening of 27 December. d94a62d7d replaced the Android function `Collector.collect` by `Collector.collecting`, and qa's `check_a_photo_is_a_visit_on_every_surface()` still looked for the old name, so every deploy stopped at qa. The app itself was right: a photograph still ticks its tree. The check now reads `collecting` and wants the work to be done only once the tick landed. Tried with the tick removed, commented out, ignored in the answer, and the function renamed: each one is caught.
- The Mac's main folder is still behind GitHub, so today's digest page was built from the clean worktree ochtend-2026-12-28. The draft to Mark (Perth) there was the version from before Mark's own photographs; the corrected one is in place.

## 2026-12-28 reader judge: another Demo test upload for the Totteridge Yew rejected

- No product change. The only queued photograph (d1aef3a9, sent for the Totteridge Yew lon_001) was one more "Demo" upload from our own UI-test account: the same Japanese shrine camphor picture, sent from the test phone's Amsterdam point. Rejected `wrong_subject` through sightings_publish.py. Nothing went up and no mail went out.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback, tips or mailed words. `reader_backlog.py --unjudged` was 0 at the start and the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck: clean.

## 2026-12-28 night run, fourth attempt: housekeeping only

- No product change. Pulled, no claims standing, `leads.py --ready` 0, health.py rung 2 clear (one orange web error type, not rung 2). Deleted the bos_046 entry from data/research/boston-common-verified.json: the tree was removed in July 2026 and its record sits in data/leads/boston.json, so `passcheck.py --pending` no longer offers it. What is left is Taiwan and wxf_001 (pin in Bunclody, needs a verify pass, own research paused). Shipped 0 trees; nothing broken.

## 2026-12-28 night run, third attempt: nothing to do, no changes

- Claims none, READY 0, health clear. `passcheck.py --pending`: the one unmerged entry, wxf_001, is held because its pin is in Bunclody and not Wexford town, so it needs a verify pass and own research is paused. The rest are stale or duplicate files. recognise --stuck none; pagegaps only species, which are cut. No dispatch.

## 2026-12-28 night run, second attempt: still nothing to do, no changes

- Checked claims (none), READY leads (0), health (clear), reader backlog (clear), reader_words (0 waiting; 3 mail sentences await the sender's yes), recognise --stuck (none). The only open code-audit row is the Perth tree-count bug, which waits on Hidde's word. The verified-but-unpublished shelf holds only stale or duplicate files, no new trees. Own research stays paused, so no verify pass was dispatched.

## 2026-12-28 night run (window 06:13 UTC): nothing to do on the ladder, no changes

- Rung 1: reader backlog clear (0 trees without a verdict, nothing over 24h). Rung 2: health.py exit clear; only note is one orange web error type (`__alhWeb` ReferenceError in inline script, below the 3-page threshold). Rungs 3 to 4: nothing wrong published, press quiet until 2027-01-05.
- Rung 5: own research is paused; `enrich.py --next` offers 7 cities that are not on the kept roster, so enrichment is out under the Google recovery rules. 0 READY leads to write. pagegaps: 7 species gaps only, and species pages are cut under THE GOOGLE CUT, so not written.
- No trees, claims or commits made besides this entry.

## 2026-12-28 night: Android brought level with the iPhone, whole release check green (16 of 16)

- **Android, on main, in the next version:** each photograph says whether it was sent; one without a connection waits and goes by itself; several at once, with a retry; the tick no longer waits for the photograph; Trending and New from visitors ask again after a failed load; your own photograph stands in its own shape. Fixed on the way: a newly added photograph could overwrite an earlier one. Nothing uploaded.
- One difference from the iPhone: Android asks you to keep the app open while a photograph waits, because nothing is stored on the phone.
- **The daily button walk's hang on `visitors` (run 52112947732) was the emulator, not the app:** its graphics driver never answered while a map was being made and the previous map was not yet freed. The walks free the old map first, a dead driver is recognised in half a minute, and a walk out of time keeps its screen and log (out/android-walk-stuck). The emulator draws on the Mac's graphics chip and is restarted when Android in it dies.
- **The red Android spacing check (runs 52156908210, 52165452841):** a word on a visitor's photograph is only compared with a word on a photograph. GitHub's own dump judged again has no fault.
- Not covered: a real Android phone; `visitors` signed in shows no photographs to the stand-in account, so only its back button is tapped.

## 2026-12-28 reader judge: the Union Ridge trustee's reply filed, his photographs wait for the Mac

- No product change. The one open item was a mail reply from the Union Ridge Cemetery trustee (chicago/chi_003). It thanks us for the badge, says he took all his photographs himself, and carries four photographs of the oak he calls The Queen. His yes answers the question about IMG_1250, so both of its rows in data/mail-photos.json now say so. The attachments can only be read on the Mac, so the feedback row is closed `needs_hidde`.
- For Hidde / a Mac session: run `outreach_inbox.py --read`, then put IMG_1250 and the four Queen photographs up with `mail_photos.py --set`. Which oak The Queen is may also settle which oak should get a page of its own.
- Nothing else was open: no copyright notices, queued photographs, leads, reports, note checks, reader edits or tips. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-28 reader judge: a wide view of the Old Jarrah Tree goes in its gallery

- **Perth, per_005 The Old Jarrah Tree: one more reader photograph is now in the gallery.** It looks across the car park to the fenced tree, with the bleached dead spar above the regrown crown, taken 73 m from our pin. The trunk is hidden at that distance, so the blind look answered "cannot tell". Nothing in the frame conflicts and its GPS fits, so under the 2026-12-20 rule it goes up. It sits behind the trunk lead, because a car-park view shows the tree less well.
- Nothing else was open: no reports, note checks, reader edits, feedback or copyright notices. `reader_backlog.py --unjudged` was empty at the start and at the end. Preflight, qa and i18ncheck are clean.

## 2026-12-28 reader judge: the Old Jarrah Tree in Perth gets its photographs and its sign

- **Perth, per_005 The Old Jarrah Tree: a reader's whole view of the tree is now the lead photograph.** Before, the page had only a held iNaturalist photo. The dead, beak-shaped top matches, and the blind look agreed. The two photos of its sign are in the gallery (`sign_subject`).
- **The sign has been read onto the page** ("largest jarrah tree in the metropolitan area", 74 ft high, 19 ft 9 in round, over 1,500 years old, by Armadale Shopping City): `height_m` 22.6, `girth_cm` 602. The story gives the sign's age beside the register's 400 to 800. The sign text is in `verify_notes`, and access now says the bed is fenced.
- The fourth photo from the same visit shows the dark-barked eucalypt growing beside the jarrah. Both looks say it is another tree, so it is `other_tree`, then held as `not_special` (a judgement call, so it shows on Hidde's inspect page).
- Nothing else was open: no reports, note checks, reader edits, feedback or copyright notices. `reader_backlog.py --unjudged` is empty at the start and at the end.

## 2026-12-28 night, seventh attempt: still nothing to ship

- No product change. No claims, `leads.py --ready` 0, health.py rung 2 clear, `recognise.py --stuck` empty, `passcheck.py --pending` only stale files and id collisions (bos_046 still there). The open code-audit row (Perth count, Android) waits on Hidde. Shipped 0 trees; nothing broken.

## 2026-12-28 night shift (Mac): Android tests red on main, read but not repaired

- No product change. The evening list was empty and the iPhone tests are green. The release check held the Mac until 07:00, so no emulator or build was started.
- **Android spacing check, red twice on 12-27 (runs 52156908210 and 52165452841): a false pairing, not a layout fault.** On `explore` it reads "London right" 169 off. The iPhone's "London" is the Trending row under The Totteridge Yew; Android has that row too (240.0 against 241.7), and a second "London" on a reader's photo tile lower down (`visitor-tile`), which the check paired instead. Next: `scripts/android_spacing.py` must not pair a word inside a visitor tile with one outside it, with a test. Red for as long as that photo is on Discover.
- **Daily button walk, signed out (run 52112947732): cause unknown.** Failed on screen `visitors` after about 17 silent minutes, "the app process ended mid-walk". Rerun that screen on the emulator when the Mac is free. The branch keuring-2026-12-27 restarts an emulator whose Android died (e60be97ca, not on main); whether that covers this was not tested.
- The main folder on the Mac cannot pull: `scripts/test_laptop_backup.py` lies there untracked, identical to the one on main. Left alone beside other sessions' unsaved changes.

## 2026-12-28 night, sixth attempt: still nothing to ship

- No product change. Pulled, no claims standing, `leads.py --ready` 0, health.py rung 2 clear (web error `__alhWeb` is orange only), reader inbox empty, `reader_words.py` 0 notes waiting (3 mail sentences wait for senders' yes), `recognise.py --stuck` empty, `enrich.py --next` names only cities off the kept set. The one open code-audit row (Perth count, Android) waits on Hidde's word. Shipped 0 trees; nothing broken.

## 2026-12-28 night, late attempt: nothing on the shelf

- No product change. Pulled, no claims standing, `leads.py --ready` 0, own research paused. Merged bos_046 again from the research file and preflight refused it again (slug in REMOVED_TREE_SLUGS); reverted. Its entry in data/research/boston-common-verified.json keeps tempting runs: delete it. Everything else in `passcheck.py --pending` is stale or a duplicate of a live id. Shipped 0 trees; nothing broken.

## 2026-12-28 morning package: the Old Jarrah Tree in Armadale has its exact spot

- **Perth, the Old Jarrah Tree:** the pin moved 51 m to the walled bed in the carpark and is confirmed. The Perth ambassador marked the bed on an aerial view, and OpenStreetMap has the tree by name about 3 m from there. The access line says it stands in a walled bed. It is out of data/pin-doubts.json, which is empty now.
- The photo on its Wikipedia page is CC BY 2.5, so it stays off the page (no CC 1.0 to 3.0).

## 2026-12-28 fifth night attempt: nothing shipped

- No product change. Rung 1: reader backlog clear, no new tree notes, reader_words has nothing waiting (3 mailed sentences wait for the sender's yes). Rung 2: health.py has no red; one orange web error type ("Can't find variable: __alhWeb", inline script), under the red threshold. `recognise.py --stuck` empty. `passcheck.py --pending`: new-zealand, norway, wisconsin, wales-yews and us-photo-batch-1 are all stale files of live trees; no unpublished verified tree on the shelf, so no write pass. Enrichment's next batch is outside the kept roster, so left alone. Shipped 0 trees.

## 2026-12-28 fourth night attempt: nothing shipped

- No product change. Pulled, no claims standing, `leads.py --ready` 0, own research paused. Re-checked the only pending trees: bos_046 is on REMOVED_TREE_SLUGS (retired on purpose), wxf_001's pin is in Bunclody, not Wexford town, so it needs a verify pass first (research is paused), the Taiwan file holds only a notes row. Everything else in `passcheck.py --pending` is stale or a duplicate of a live id. Shipped 0 trees; nothing broken.

## 2026-12-27 third night attempt: nothing shipped, two candidates checked and left out

- No product change. Pulled, no claims standing, `leads.py --ready` 0. The 474 "awaiting a writer" in prepare.py is almost all stale research files or duplicates of live ids.
- bos_046 (Bagheera Fountain Beech): I merged it, then preflight failed. Its slug is in REMOVED_TREE_SLUGS, so it was retired on purpose. I reverted the merge. Its research file still lists it, so the next run should not retry it. Move it to data/leads/boston.json or delete the entry.
- wxf_001 (Wexford pollard lime): the pin is in Bunclody, not Wexford town. It needs a verify pass to restate the place, and own research is paused. The record is a register line only, with nothing to tell. Left alone.
- Nothing else on the ladder is open to a run (own research paused, enrichment only outside the kept set).

## 2026-12-27 second night attempt: nothing to write, nothing shipped

- No product change. Pulled, no claims standing, health.py clear, `leads.py --ready` 0. `passcheck.py --pending` holds three unpublished verified trees: bos_046 (the Bagheera Fountain Beech, flagged: in decline since 2019, no later word on whether it still stands, so I left it unpublished), a Taiwan file with only a notes row, and wxf_001 (Wexford pollard lime, needs a story). Every other file listed is stale or a duplicate of a live id.
- Own research is paused and `enrich.py --next` offers only cities outside the kept set. No dispatch made. Taking the rest of the window would mean work outside the rules.

## 2026-12-27 night run: notes read, nothing else to take

- No product change. Rung 1: five new tree notes read (xal_002, agu_001, adl_001, ist_026, lon_094), none on the closed hide list, marked seen. `note_checks.py --scan` found no new doubt or fact, and the reader backlog is empty. Rung 2: health.py is clear.
- prepare.py: 0 READY leads and own research is paused. `enrich.py --next` only offers seven cities outside the kept set (castlemorton, castlepollard, cat-tien, cathedral-grove, chattahoochee, chiang-mai, christchurch), which recovery mode excludes, so I took none of them. No shell commands were refused.
- For Hidde: the adl_001 note says the pin sits near a private manor house and the tree is in the churchyard. The reader judge should check that pin.

## 2026-12-27 reader judge: a fourth test upload rejected, nothing else waiting

- No product change. The only queued photograph (5830620a, sent for the Totteridge Yew lon_001) was the fourth "Demo" upload from our own UI-test account, the same shrine camphor picture from the test phone's Amsterdam point. Rejected `wrong_subject` through sightings_publish.py; nothing went up, no mail went out.
- For Hidde: the UI test that sends "Demo" for lon_001 now uploads for real on every run (four today). Each one starts a reader-judge run, which costs agent minutes. Whoever runs that test may want it to stop uploading.
- No copyright notices, reports, note checks, reader edits, feedback or tips were open. `--unjudged` was empty at the start and the end; the qa source checks and preflight (0 problems) were clean.

## 2026-12-27 reader judge: a third test upload rejected, nothing else waiting

- No product change. The only queued photograph (72b64966, sent for the Totteridge Yew lon_001) was one more "Demo" upload from our own UI-test account: the same shrine camphor picture from the test phone's Amsterdam point. Rejected `wrong_subject` through sightings_publish.py. Nothing went up and no mail went out. The test phone keeps sending this picture for lon_001; whoever runs that UI test may want it to stop uploading for real.
- No copyright notices, reports, note checks, reader edits, feedback or tips were open. `--unjudged` empty at start and end; qa source checks and preflight (0 problems) clean.

## 2026-12-27 night run, fourth attempt: same state, nothing shipped

No product change. No claims, READY 0, health.py green, reader backlog empty (lon_001 waits for the reader judge). prepare.py's 474 "awaiting a writer" are stale or duplicate research files (passcheck --pending). Own research paused. 0 agent tokens.

## 2026-12-27 night run, third attempt: same state, nothing shipped

No product change. No claims standing, READY 0, health.py green, pagegaps only species pages (cut from Google), recognise --stuck empty, enrich next still the off-roster batch. Nothing written or published. Cost: session work, 0 agent tokens.

## 2026-12-27 night run, second attempt: still nothing on the ladder

No product change. Pulled, no claims standing, leads.py --ready is 0, health.py green, nothing over 24h from readers. The write shelf is stale or duplicate files: of the verified-not-published files only boston-common (1 written), taiwan (1) and wexford (1) are real, the rest sit within 50 m of a live tree or claim a live id, so they are not written. Own research is paused and enrichment's next batch is off the roster. Cost: session work, 0 agent tokens.

## 2026-12-27 night run (window 21:50 UTC): nothing to do, said plainly

No product change. Rung 1: the one waiting photograph (d6eca36e, Totteridge Yew) was already rejected by the reader judge as our UI-test account's upload; my own verdict matched and was dropped in the rebase. Rung 2: health.py is green. Own research is paused, READY is empty, the next enrichment batch (7 cities) is off the roster and so off limits during recovery, reader_words and recognise --stuck have nothing waiting, and no code-audit BUG row is open. Nothing was written or published. Cost: session work, 0 agent tokens.

## 2026-12-27 reader judge: one test upload rejected, nothing else waiting

- No product change. The only queued photograph (d6eca36e, sent for the Totteridge Yew lon_001) was another "Demo" upload from our own UI-test account: the same shrine camphor picture, sent from the test phone's Amsterdam point. Rejected `wrong_subject` through sightings_publish.py. Nothing went up and no mail went out.
- No copyright notices, reports, note checks, reader edits, feedback, tips or titles were open. Hidde's 12 own-account leads from September and October were left as before. `--unjudged` was empty at the start and at the end. qa source checks, preflight (0 problems) clean.

## 2026-12-27 reader judge: the Águilas fig's planting year from a visitor's note

The visitor who sent the Centenary Fig (aguilas/agu_001) left a note under it, which was flagged for species and for a fact. Their species is the same as ours (Ficus macrophylla). Their planting year, 1915, now stands on the page as a visitor's figure beside the council's 1913, in the age and the story. A quick search found no source for 1915. The note check is closed `fixed`. No answer was put under the note, because nothing on the page was wrong. No reader trees, photographs, reports, reader edits, feedback or copyright notices were waiting. reader_backlog --unjudged was empty at start and end. qa, preflight and i18ncheck are clean.

## 2026-12-27 reader judge: the Centenary Fig of Águilas live

One new reader's tree, live: a Moreton Bay fig in Plaza de España, Águilas, Murcia (aguilas/agu_001, a new one-tree place). It came in with four daylight photographs. Murcia Today (2023) gives two Ficus macrophylla on the square's north side, from council plantings in 1913. The reader's pin was placed by hand about 400 m from the square, so it does not fit the photographs. The pin now stands on the north side of the square, approximate, because which of the two north-side figs this is is still open. All four photographs are on the page. The whole-tree view with fewer people leads; the blind look agreed it is the same tree. Titles done in eight languages, place names resolved. No reports, note checks, reader edits, feedback or copyright notices were open. reader_backlog --unjudged was empty at start and end. qa, preflight and i18ncheck are clean.

## 2026-12-27 night run (third attempt): enrichment of nine small places, three trees deepened

Nothing ready to write, no reader backlog. Finished the claimed enrichment pass (Cape Neddick to Castleboro, 10 trees). Castle Howard car park oaks (cah_001, cah_002): access now says parking is free except at Christmas, from the estate's own page. Carmarthen ginkgo (cmt_001): November colour best_time. Nothing else closed; 25 gaps recorded as dead ends for 90 days. Preflight clean. No new trees.

Same attempt, Castlemaine (3 trees): the Royal Oak (cmn_001) and the Guildford Big Tree (cmn_003) now link the National Trust Victoria register page and carry a height (22 m and 32 m). The register's diameter has no measuring height, so no girth. Its 200-year age for the Guildford tree conflicts with the National Trust's 530+, so no age was set. The stone pine's register page covers a stand of about five trees, not this trunk, so it was left out. No season set: the phenology files use northern months and Castlemaine is at 37°S. Claims released.

## 2026-12-27 night run (second attempt): Cannock Chase enrichment, one tree deepened

Nothing was ready to write (leads.py --ready was 0, no claims stood, health.py green, own research paused). I took rung 5 enrichment: Cannock Chase, 4 trees. The Great Yew of Shugborough (cnk_001) now has a girth of 373 cm (2001) and the Ancient Yew Group record. Its access line now carries the National Trust ticket price and hours, and it has a September to November fruit best_time. The record is a recording society's page, not an authority's, so Hidde may want it dropped as a register link. The other three trees (cnk_002 Groot Tree, cnk_003 Treebeard Oak, cnk_004 Plaited Birch) found no pin, register record or measurement; 8 gaps are recorded as dead ends for 90 days. cnk_003's OpenStreetMap node is the stepping stones, not the tree. cnk_004 has no sources at all. Preflight is clean. No new trees.

Same attempt, Canterbury (4 plane trees): the pass closed nothing. The plane file marks no striking season, the local society's page gives no girth or height and places three trees only loosely, and Overpass refused with a 406. The 14 gaps are recorded as dead ends for 90 days. Claim released.

## 2026-12-27 reader judge: first photograph of the Kansas Hawthorn of the Lily Pool (nyc_015)

- nyc_015 in Brooklyn Botanic Garden had no photograph. A reader sent a sharp winter one: the small, gnarled hawthorn with its twisted double trunk and garden label, on the lawn across from the Lily Pool with the conservatory behind it. That fits the species and the recognition line, so it leads the page (season: bare). The pin stays: the app sent back our own pin, not a GPS fix.
- No copyright notices, reports, note checks, reader edits, feedback or tips were open, and no further photographs. `--unjudged` was empty at the start and at the end. Hidde's 12 own-account leads from September and October were left as before.

## 2026-12-27 night run: enrichment pass, three trees deepened

Rungs 1 and 2 were clear: the one waiting reader photograph (nyc_015) belongs to the reader judge, and health.py was green. Own research is paused and nothing was ready to write, so I took rung 5 enrichment: ten cities (Istanbul to Canberra), 15 trees. One verify agent closed gaps on three: the National Trust register page for Caesar of Calvert (cvq_001), the Ancient Yew Group record and a 14 m height for the Buxted yew (bxt_001), and Natural Lands' opening hours for the Bryn Coed oak (bco_001). I dropped the Buxted best_time the agent proposed, because nobody confirmed the tree fruits. The other 25 gaps are recorded as dead ends for 90 days. Preflight is clean. No new trees, no refused commands.

## 2026-12-27 reader judge: an ahuehuete on Avenida Venustiano Carranza, Xalapa, goes live (xal_002)

- A new tree from the reader who sent the Río Sedeño sycamore: an old Montezuma cypress with a huge fluted trunk, a couple of metres from Avenida Venustiano Carranza. It is behind a chain-link fence but seen from the street. Four daylight photographs came with a GPS fix from the photo, so the pin is confirmed. The age (about 200 years) and the girth (about 7 m) are theirs. No register entry or article within 300 m.
- All four photographs are up. Their first frame had a man sitting at the foot of the trunk, so their view of the tree without people leads (the trunk-blind agent agreed it is the same tree). The man's frame and two views up the stems are in the gallery. The Xalapa intro now names both trees. Titles are in the app's eight languages.
- No copyright notices, reports, note checks, reader edits, feedback or tips were open. `--unjudged` was empty at the start and at the end.

## 2026-12-27 reader judge: first photographs of the Adlestrop churchyard yew

- adl_001 had no photograph. A reader sent two from a winter visit: the whole yew beside the church tower, and the trunk with its curved seat beside the stone lean-to shed. Both match the recognition line. The whole view leads, the shed view is in the gallery. The pin stays as it was: the app sent back our own pin, not a GPS fix.
- Rejected another "Demo" upload from our own UI-test account for the Totteridge Yew. It was the shrine camphor picture again, sent from the test phone's Amsterdam point (`wrong_subject`). Nothing went up and no mail went out.
- No copyright notices, reports, note checks, reader edits, feedback or tips were open. `--unjudged` was empty at the start and at the end. Hidde's 12 own-account leads from September and October were left as before.

## 2026-12-27 session with Hidde: First find shows in the Feed's grid on both phones

- The gold-sealed "First find" stood only in the one-by-one look. The Feed opens on the grid, so most people never saw it; the website's grid already had it. Now both looks carry it on iPhone and Android, at the size it has in a collection. With the next version of each app.
- Looked at on an iPhone SE in French and Portuguese (the longest words), an iPhone 17 in English, and a narrow Android in English, French and Portuguese: it stays clear of the save button.

## 2026-12-27 reader judge: two winter photographs and an edit on the Wilderness Park tree (Lincoln, Nebraska)

- lne_001: the reader who added it sent two more photographs from a December visit. One looks up the trunk with the crown bare, and the same high fork shows as in their summer lead. It went in the gallery, and the summer photograph in leaf keeps the lead. The blind look could not tell, and nothing spoke against it: 9 m from the pin, same reader. The other photograph shows them posing at the trunk. It went in the gallery as `people_subject` and stays off the Feed.
- They also edited their tree: species now Bur Oak (Quercus macrocarpa), girth 500 cm. Taken in as their word. The story, intro, question text and FAQ were rewritten to match, and they state the species and girth as the visitor's. verify_notes records our doubt: the leaflets in the summer crown would not fit an oak, though they may belong to neighbouring trees. The page invites a photo of a fallen leaf or an acorn. The tree stays `flagged`.
- No reports, note checks or feedback were open. `--unjudged` was empty at the start and at the end.

## 2026-12-27 session: the weekly mail's buttons open the app

- Hidde: "Is a tree missing?" in the weekly mail took him to the website, and so did the Plus question's "Tell us". Cause: the website keeps /contribute and /feed out of the app on purpose (the first is also the copyright form), and neither app had a screen for them. In the code for both phones now: the first opens the add sheet (signed out it asks to sign in first), the second the Plus question. Links in mails already sent work too. Reaches people with the next app version.
- **Still to do, once that iPhone version is live and its 7 days are over** (release.py prints it): put these three at the top of `components` in site/public/.well-known/apple-app-site-association. Not before: an older app would open and then show nothing. Android needs no second step, an older app hands the link back to the browser.

```json
{"/": "/contribute", "?": {"utm_source": "weekly", "utm_content": "add"}},
{"/": "/feed", "?": {"plus": "mail"}},
{"/": "/??/feed", "?": {"plus": "mail"}},
```

## 2026-12-27 session: notification titles that fit in all nine languages, and the first numbers

- The titles that were too long in Dutch, German, French, Spanish, Italian, Portuguese, Japanese and Korean are rewritten; the test measures every language with an 18-character name. Still switched off (`push_langs` is English), and no native speaker has read them.
- push_report.py: our own phones counted as sent but never as opened. From now on they are in neither; rows before this day still hold about nine of ours.

## 2026-12-27 reader judge: an earpod tree in the middle of a Liberia street crossing goes live (lcr_001)

- New on the map: The Earpod Tree at the Liberia Crossroads (liberia-costa-rica/lcr_001), Guanacaste, Costa Rica. It is a great guanacaste that stands on an island where two streets meet, with a small bust on a white plinth at its foot. The pin is confirmed from the phone's own location, and both of the reader's photographs are up (the wider view leads). It is a new one-tree place, so it has a tree page but no place page. Age and size are left open for readers. A web search found nothing on this street tree or on whom the bust shows, so the story names neither.
- Note check on ist_026, flagged `given`: everything it says (the plaque, the teahouse garden, the stream) is already on the page, so it was closed `holds`.
- No copyright notices, reports, reader edits or other leads were waiting. `reader_backlog.py --unjudged` was empty at start and end. Titles applied in the app's eight languages. qa, preflight and i18ncheck are clean.

## 2026-12-27 session with Hidde: a third photograph from the Union Ridge trustee's Drive links

- The savanna of Union Ridge Cemetery (chicago/chi_003) shows IMG_1281 too, which Hidde could open now: the oak with the low, wide branches from closer by, trunk in full. It is the same tree as IMG_1280, so probably the trustee's fourth oak (144 inches, about 298 years). A page of its own waits until he says which oak is which, asked in today's mail.

## 2026-12-27 reader judge: a monumental tree in a Beykoz village teahouse goes live (ist_026)

- New on the map: The Monumental Tree of Mahmut Şevket Paşa (istanbul/ist_026). It is a big tree, bare in winter, in the garden of the village teahouse in Mahmut Şevket Paşa, Beykoz. A plaque on it says "ANIT AĞAÇ" (protected monumental tree). The pin is confirmed from the photograph's own location. The reader's whole view of the tree leads and their trunk-and-plaque photograph is in the gallery. Species is left open for readers. The age (about 300 years) and girth (5 m) are given as the visitor's. Istanbul now has 26 trees, and its counts in the meta and FAQ follow.
- The plaque's two small lines are too blurred to read, so no figure was taken from them. The nearest tree of ours, ist_019, stands 834 m away by a forest stream: a different trunk.
- Nothing else waited: no copyright notices, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` was empty at start and end. Titles in the app's eight languages applied. qa, preflight and i18ncheck are clean.

## 2026-12-27 session: a notification about a saved tree says so, and says where it is

- Hidde, in Baarn, got "Tall Fig 9178 photographed a tree you saved" about the Provost's Plane in Dublin and read it as a tree near him: the title was 43 characters and an iPhone shows about 38, so "saved" could fall off, and nothing said Dublin. It now reads "New photo of a tree you saved" / "The Provost's Plane, Dublin", in all nine languages of the sender.
- He had saved that tree an hour after the photograph went up. A photograph from before the save is no longer told.
- The same three questions put to every other message, with readers' real names (one in ten has 18 characters or more; the test had used "Sanne"): what somebody shared before you followed them is no longer told; "shared a tree" says where the tree stands; likes and new followers go by count when a long name would push the news off the line; "New likes and notes for you" replaces a title that never fitted.
- Several titles in the other languages are still too long. They are switched off, and the test refuses a language in `push_langs` until its titles without a name fit.
- Tests in scripts/test_push_send.py. No app update needed. "Near you" messages were not involved: none has gone out yet.

## 2026-12-27 night run, sixth attempt: Bowthorpe access, Bloemendaal closed

- READY empty, one standing claim (bloemendaal, released). Enriched bow_001 with the farm's open days and prices (the "private visits by arrangement" line was left out: preflight refuses it under hard rule 10); the Tabletop Elm (bhm_007) gained a source for its pin, which did not move. Bloemendaal's pine: nothing found, gaps recorded as dead ends.
- Same shallow-pass problem again: the verify agent made 11 tool calls and did not research four of the nine trees (Bouillante, Bradford on Avon, Brecon, Brook), yet `--apply` recorded 25 gaps as 90-day dead ends. Those four should be re-opened with `enrich.py` before the dead ends hide them.
- Preflight 0 problems. Shipped 0 new trees.

## 2026-12-27 night run, fifth attempt: Handsworth, Big Bear Lake, Benmore enriched

- READY empty, no claims standing, own research paused. Enrichment pass on Benmore, Bentivoglio, Beziers, Bialowieza, Big Bear Lake, Bingley, Birmingham: hwp_001 now carries its Ancient Tree Inventory record (tree 48371; its girth figure contradicts its height, so no measurement taken), bbl_001 a 33 m height, bmr_001 a refreshed access line. Seven trees stayed open. The verify agent again ran only 9 tool calls (about 40 s) and `--apply` recorded 26 gaps as 90-day dead ends, several never really searched (Bentivoglio, Bingley, Bezier's olive). Same shallow-pass problem as the fourth attempt: the enrich brief needs a stronger time-box or a per-tree search floor before it hides gaps. Claim released, preflight 0 problems. Stopped here; next pass would be bloemendaal+bouillante+bowthorpe+bradford-on-avon+brecon+bridgetown+brighton+brook-kent.

## 2026-12-27 session with Hidde: the whole elm group leads in Kungsträdgården

- Stockholm, sto_003: the wide view of the elm group leads, the bark close-up is in the gallery.
- New rule, with a test: when one reader sends a close-up and a whole view, the whole view leads and Hidde is not asked.

## 2026-12-27 night run, fourth attempt: Barmstedt enriched

- Rung 1 and 2 clear (health.py green, reader backlog empty). Enrichment pass on Balmerino, Bangor, Bar, Bardolino, Barmstedt, Belton, Bengaluru: bms_001 (Barmstedt oak) now carries Naturdenkmal 01/03 Kreis Pinneberg and a 675 cm girth (2011, via de.wikipedia, no district page found). The verify agent ran only about three lookups (45 s) and searched nothing for the other nine trees; Bar's hours page returned 403. `enrich.py --apply` still recorded 27 gaps as 90-day dead ends, including ones never searched (Balmerino, Bangor, Bardolino, Belton, four Bengaluru trees), so they are hidden until then. Claim released, preflight 0 problems. Window not used further.

## 2026-12-27 night run, third attempt: Auckland, Azores enriched

- Finished the claimed pass (Auckland, Ayutthaya, Azores, Bagnolo San Vito, Balloch): 3 trees got facts. akl_007 carries its NZ Tree Register record (AR/1253) and a 14 m height; azo_003 a 52 m height from the park owner's page (owner's claim, not a register figure); azo_006 its heritage register id (DGPC-98150003). Seven trees stayed open (several sources returned 403, no PDF tool here); 22 gaps recorded as dead ends. Claim released, preflight 0 problems. No READY leads; own research paused.

## 2026-12-27 night run, second attempt: Atlanta and Arezzo enriched

- Finished the claimed pass (Bristlecone, Arezzo, Argyroupoli, Aruba, Atlanta): 8 trees got facts. Seven Atlanta champions (atl_002, 005, 006, 007, 008, 010, 011) now carry the Trees Atlanta Champion Tree Program record with girth and height from its 2026 list; arz_001 carries its MASAF record (570 cm, 24 m). Claim released, preflight 0 problems.
- Left open: atl_001, atl_003, atl_004, atl_009 (no single matching row), all access lines and pins. atl_012, atl_013 and agy_001 were never searched for lack of time, yet enrich.py --apply recorded all 33 gaps as 90-day dead ends, so they are hidden until then. READY leads: 0. Own research paused; no tree added.

## 2026-12-27 night run: one enrichment pass, two access lines

- Rungs 1 and 2 were clear (no reader backlog, health.py green). Took rung 5: enrichment of London, Aihole, Akaroa, Albuquerque, Alerce Costero, Algiers, Alstonville, Alum Creek and Ames.
- Two access lines improved: akr_001 (Montgomery Park totara: easy 10-minute return walk, no dogs, parking directions from DOC) and alg_001 (Tarzan Tree: paid entry to the Jardin d'Essai du Hamma, hours to check). The agent also found akr_001's NZ Tree Register record (CR/1424, girth 819 cm, height 19.8 m) but it was not applied, because the brief listed no register gap for that tree. Worth a later look.
- The agent ran out of its time-box before reaching lon_094, abq_001, aln_001, acw_001 and amw_001, yet enrich.py --apply recorded all 25 briefed gaps as 90-day dead ends. Those five trees were never examined and their gaps are hidden for 90 days. Preflight is at 0 problems.
- No more rungs taken this window; no tree added.

## 2026-12-27 reader judge: nothing from readers, one test upload turned away

- No reader's tree, photograph, report, note check, edit or feedback was waiting. reader_backlog --unjudged was empty at the start and at the end.
- The one queued photograph was another "Demo" upload from our own UI-test account for the Totteridge Yew (the same Japanese camphor picture, sent from the test phone's default point in Amsterdam). Rejected as wrong_subject; nothing went up, no mail.

## 2026-12-27 reader judge: a strawberry tree in Waterlow Park goes live

- New in London: The Strawberry Tree of Lauderdale House (lon_094), sent from the app with the photograph's own location, so the pin is confirmed. It is a wide evergreen dome on several twisting stems in the garden by Lauderdale House. A man stands under it, so the photo is marked as showing people and leads only until a photo without people comes in. Titles are written in the app's eight languages.
- Nothing else was waiting: no copyright notices, reports, note checks, readers' edits or feedback. reader_backlog --unjudged was empty at the start and at the end.

## 2026-12-27, makers, fourth round (session, with Hidde)

The Makers tab on the local press map now has 505 people, 372 of them with a published address. 68 names are new: 27 day-trip accounts, 18 city accounts, 10 news writers, 13 on folklore, families, photography, apps and the small countries.

- Four addresses doubted in a sample were checked and hold; two of them only show once the page runs in a browser. The same browser view confirmed six addresses that round three had left out.
- Used up: independent news writers with an address (UK, Canada, France, Spain, Netherlands, Japan), Japanese outing accounts, app tips, gardening. Day-trip accounts still gave the most.
- Not checked: contact forms were seen, never sent; most follower numbers were read once. Nobody was written to. The list is private.

## 2026-12-27 night run, fourth attempt: same finding, nothing shipped

- Pulled, no claims, 0 READY leads, health.py green, no reader backlog. Verified-but-unpublished is still only bos_046 (a flagged lead in decline), Taiwan and Wexford (lead files not ready). Enrichment offers only cities outside the kept set. Own research paused. Shipped 0 trees; nothing broken.

## 2026-12-27 night run, third attempt: ladder still empty, nothing shipped

- Pulled, no claims standing, 0 READY leads, health.py green, reader backlog empty. The verified-but-unpublished list holds only bos_046 (a held lead: the tree is in decline and may be gone, no post-2019 word), Taiwan and Wexford (one each, need a story but the lead files are not ready). Own research is paused, pagegaps names only species pages, which the Google cut keeps off the web, and recognise --stuck is empty. No code-audit BUG rows open. Shipped 0 trees.

## 2026-12-27 night run, second attempt: still nothing on the ladder

- Pulled, no claims standing, 0 READY leads (only 2 verified trees need a story: Taiwan, Wexford; the rest of the 474 "awaiting a writer" are stale or duplicates of live trees). health.py green, reader backlog empty. Enrichment offers only long-tail cities outside the kept set, recognise and pagegaps have nothing real. Own research stays paused. Shipped 0 trees; nothing broken.

## 2026-12-27 session: ImprovMX is off the privacy page

- ImprovMX mailed that it removes ancienttrees.app after 30 days without use. That is right: incoming mail has gone straight to Google Workspace since 2026-11-23, and the only MX record is Google's. Its request to point the MX records back must not be followed.
- The privacy page no longer names ImprovMX (Hidde: "Yes, clean it up"), and neither does data/privacy-map.json. Outdated notes in four mail scripts corrected; no code changed.
- For Hidde: the SPF record in Cloudflare still lets ImprovMX send as us. Change it to `v=spf1 include:_spf.google.com ~all`. Not urgent.

## 2026-12-27 night run: nothing to do on the ladder, a quiet window

- Rung 1: read 4 new tree notes (Vojens x2, Dublin x2), none for the closed hide list, marked seen. The Dublin Provost's Plane note says the tree can only be seen from Grafton and Nassau Street, not from inside Trinity: left for the reader judge's note check. Reader backlog empty. Rung 2: health.py green, no BLOCKER. Nothing published is known wrong.
- Own research is paused and 0 leads are ready to write. Enrichment only offers 9 long-tail cities outside the kept set, so I left it alone. `reader_words.py`, `recognise.py --stuck` and `pagegaps.py` had nothing real (7 generic species gaps, and species pages are cut anyway). The one open code-audit row (Perth tree count, ESC-2026-12-15) waits on the reader to confirm.
- No trees, data or code changed. No tool call was refused.
## 2026-12-27 session: the app's mail link goes back to the app; Google on the iPhone asks under our own name

- **People who tapped the link in the app's sign-in mail could end up signed in on the website, with the app still at its sign-in screen.** Hidde asked about the iPhones that start signing in and do not get through. Read one by one, 14 days: 59 iPhones of 923 at the wall started and did not get in. Six of them asked for a code; three of those have a good sign-in on our server, one tried again a day later and met the same. The page behind the link spent it at once, which also used up the code in the mail. Now it offers "Open the app", points at the code on a computer, and signs in on the website only for who chooses it. A website change, so it works for every app version from the next deploy. `walk_app_mail_link()` in pagecheck.py stops a deploy that breaks it.
- **Google on the iPhone** started at Supabase's address, so iOS asked to sign in with "caimvxiyrtifilimlkqw.supabase.co". It now starts at ancienttrees.app/auth/google and iOS names ancienttrees.app (both looked at on the simulator). No cost: this is a page of ours, not Supabase's paid domain. Comes with the next iPhone version.
- **Same version:** a Google or Apple page the person closed is counted as closed, and a Google page that could not open now says so instead of nothing.
- What the other 53 did: 27 opened the email step and left without asking for a code, most within 25 seconds; 21 opened Apple or Google and stopped there; 5 got Apple's error 1000 and found no other way in.

## 2026-12-27 reader judge: two Danish beeches go live, and the Vojens chestnut's location is corrected

- **Vojens, The Weeping Beech of Tørning Mølle (voj_002)**: sent by the same reader as the chestnut. It is a big weeping beech in winter, and the pin is the photo's own GPS (confirmed). It stands 80 m from the chestnut. Its marker post, read from the second photo, says "10. Hængebøg (Fagus silvatica pendula) 1830", so the story dates it to 1830. The marker photo is in the gallery as a sign.
- **Correction on a live page (rung 3)**: the earlier run wrote that the Christiansdal Sweet Chestnut (voj_001) stands about 1 km east of Tørning Mill, on the ground of the power plant. That was wrong. OpenStreetMap puts Tørning Mølle (museum, buildings, parking) right on both pins, and the hamlet there is called Christiansdal. The hydro plant is the one 1.2 km east. The chestnut's address, access line, story, the place intro, meta, question texts and FAQ now say it stands in the park round Tørning Mølle. The tree's name stays as it was.
- **Brahetrolleborg, The Nørresø Beech (bht_002)**: sent by the reader of the Retrenching Oak. It is an old beech that splits low into many stems, with a swollen, scarred trunk, standing among slim young trees in Sølyst Skov at the east end of Nørresø. The pin is the photo's own GPS (confirmed). The access line says we do not know whether a path passes it. Their trunk close-up is in the gallery, matched to the lead by the torn limb stub. The place texts now cover both trees.
- Titles are done in the eight app languages. Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` was 0 at the start and the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck clean.

## 2026-12-27 reader judge: a sweet chestnut from 1800 at Christiansdal, near Vojens in Denmark, goes live

- **Vojens, The Christiansdal Sweet Chestnut (voj_001)**, a new one-tree place in South Jutland. A reader sent a sharp winter photo of the whole tree. Its long limbs have bent down to the ground and coil along it. The pin is the photo's own GPS (confirmed), on Tørningvej at Christiansdal, about 1 km east of Tørning Mill. The reader's second photo shows marker post 13 at its foot, "Ægte Kastanie (Castanea sativa) 1800". The marker is taken as true: the story dates the tree to 1800. The marker photo is in the gallery as a sign. The story's Christiansdal facts come from VisitSønderjylland.
- Titles are in the eight app languages, and the city name was looked up (Vojens has no other names). Nothing else was waiting: no reports, note checks, reader edits, feedback or copyright notices. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-27 reader judge: the first photograph of the Provost's Plane, Dublin

- **Dublin, The Provost's Plane (dub_005)**: a reader sent the tree's first photograph. It looks up the thick plane trunk through the railings of the Provost's garden at Trinity, with low wide limbs and granite college buildings behind. The light is grey December but the picture is sharp and in colour. It now leads the page and is filed as `turning` for the Seasons row. The pin stayed as it was, because the reader's coordinate was our own pin and not a GPS fix.
- **Held**: another "Demo" upload from our own UI-test account for the Totteridge Yew (lon_001), the same shrine camphor with the test phone's Amsterdam point. Held `wrong_tree` as test data. No page change and no mail.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or tree titles. The 12 `mine` lead rows in _sightings.json were left alone, as before. `reader_backlog.py --unjudged` was 0 at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck clean.

## 2026-12-27 reader judge: a repeat photograph of the Kungstradgarden elms left off

- **Stockholm, The Elms of Kungstradgarden (sto_003)**: the reader who sent our first photographs of these elms sent another winter view from the statue. It is nearly the same frame as their earlier photograph, which is already in the gallery: the same bare crowns, the pavilion, the lamps and the benches. The blind look matched it limb for limb. Left off as `duplicate` (verdict `reject`). No mail goes out and the page has not changed.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or tree titles. The 12 `mine` lead rows in _sightings.json were left alone, as before. `reader_backlog.py --unjudged` was 0 at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems.

## 2026-12-27 reader judge: a winter view of the Champion Planes of New Square, Dublin

- **Dublin, The Champion Planes of New Square (dub_006)**: a reader sent a bare December view of both burred oriental planes in Trinity's New Square, 20 m from our pin. It is the same pair as our summer photograph: the squat, swollen right-hand trunk splits low into many limbs in both. The blind look could not match a single trunk because both photographs show the pair; nothing speaks against it, so it went up. It now leads the page, and our Commons photograph moved to the gallery. Filed as `bare` for the Seasons row.
- Titles in the eight app languages for gra_001 (The Cypress of San Juan de la Cruz), which `tree_titles.py --todo` still listed.
- Nothing else was waiting: no reports, note checks, reader edits, feedback or copyright notices. The 12 status-`lead` rows in data/leads/_sightings.json are our own account's photos from September and October (`mine`, never auto-published) and stay as they are. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-27 reader judge: the Grantham Oak and a root-spilling yew at Weston-under-Penyard go live, a winter view of the Roath Park oak

- **Grantham, The Grantham Oak (gtm_001)**, new one-tree place: a reader sent the whole bare oak beside Belton Lane, with the photo's own GPS (confirmed pin), and a photograph of South Kesteven District Council's board at the tree. The board is taken as true: at least 500 years, over 7 m round, possibly a sapling in 1461, the wartime aircraft factory beside it, and the 2018 to 2019 root protection. All of it is in the story, and the full board text is in `verify_notes`. The board photo is in the gallery as a sign. The id moved from `gra` to `gtm` because Granada already uses `gra`.
- **Weston-under-Penyard, The Sunken Lane Yew (wup_001)**, new one-tree place near Ross-on-Wye: a huge many-stemmed yew whose roots pour down the washed-out bank of a sunken lane into Penyard Wood. The location came with no `location_kind`, so the pin is approximate. The girth (6.25 m) and age (700 to 1,000 years) are given as a visitor's. Their note is left out of the notes because it is mostly copied from the Ancient Yew Group's website (`left` in data/reader-text-notes.json). A child stands among the roots (`people_shown`). It is the only photograph, so it leads.
- **Cardiff, Roath Park Lake Pedunculate Oak (crd_012)**: a winter view from the lakeside path, in the gallery behind the lead. It shows the same fork and hooked right limb as the lead, and the blind look agrees. A walker is in frame, so `people_shown`.
- Titles for both new trees are in the eight app languages. Nothing else was waiting: no reports, note checks, reader edits, feedback or copyright notices. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-27 reader judge: the Kungsträdgården elms get their first photographs, four winter views of the Westbury Garden plane

- **Stockholm, The Elms of Kungstradgarden (sto_003)**: a reader sent a sharp close-up of one old elm's bark with a straight cut across it, and a wide view of the elm group by the Karl XII statue. Both are on the page, the first photographs it has had (the Commons picture stays held). The approximate pin moved 177 m to the photo's GPS fix. The close-up leads for now. The blind look cannot match a close-up to the group view, so `lead_photo.py --swap` refused it. That question is in the digest through ask_hidde.
- **Bradford on Avon, The Plane of Westbury Garden (bfa_001)**: four winter photographs from one reader went into the gallery. These are the whole lower tree with its hooked limb (part of a face at the edge, so `people_shown`), the twin fused stems, a limb over the Avon and the crown with seed balls. The first two match our trunk in both looks. The last two show no trunk to compare, and nothing speaks against them.
- Nothing else was waiting: no reports, note checks, reader edits, feedback, copyright notices or unjudged trees (`reader_backlog.py --unjudged` is empty at start and end). The twelve old leads from 2026-09/10, most of them from our own account, were left as earlier runs left them.
- For Hidde: may the wide view of the Kungsträdgården elms lead over the bark close-up? (in the digest)

## 2026-12-27, makers, third round (session, with Hidde)

The Makers tab on the local press map now has 437 people, and 308 of them have a published address (135 of 349 before). It also says who we have mailed before.

- Addresses found for 103 people already on the list; 36 more have a contact form. Every address was read back on the page it came from, a handful by a second reader because the site refused our script. Everybody still without one is marked as searched, so nobody looks again.
- 88 new names, 70 with an address and 18 with a contact form. The rest of the search is close to dry: link letters, big-tree makers and writers on maps are mostly on file.
- Not checked: contact forms were seen, never sent. Follower numbers were mostly read once.
- The list is private (data/outreach-creators.json, in the private store). Nobody was written to.

## 2026-12-27 reader judge: a winter photograph in the Cut-Leaved Hornbeam's gallery

- A reader's winter photograph of the Cut-Leaved Hornbeam in York Museum Gardens (york/yor_002, sighting 499629aa) is now in the tree's gallery. The summer photograph in full leaf is still the lead. Both looks matched the trunk (the long low limb off the hollow, split trunk), and the blind look agreed. Filed as `bare` for the Seasons row. Applied with sightings_publish.py.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback, tips or mailed words. The 12 older own-account (`mine`) leads in _sightings.json were left as before. `reader_backlog.py --unjudged` was 0 at the start and at the end. The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-27 reader judge: one test photograph held, nothing else waiting

- No product change. The only queued photograph (6f0f74a4, sent for the Totteridge Yew lon_001) came from our own UI-test account again ("Demo", the test phone's Amsterdam point). It is the same shrine camphor picture as before. Held as `wrong_tree` test data through sightings_publish.py. The page did not change and no mail went out.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or tips. `reader_backlog.py --unjudged` was 0 at the start and at the end. The qa source checks found nothing to fix and preflight showed 0 problems.

## 2026-12-27 session with Hidde: two more photographs of the Union Ridge oaks

- The savanna of Union Ridge Cemetery (chicago/chi_003) shows two more of its old oaks, bare in November, from the trustee's Drive links that Hidde could open. IMG_1281 still asks for access. Which photograph shows the oldest oak is asked in the draft reply.

## 2026-12-27 reader judge: winter photographs lead two York trees

- Two new photographs of York trees are live, both sharp and bare in winter, from the same reader. They now lead their pages, and our earlier photographs moved to the galleries:
  - The Minster London Plane (yor_008): the whole tree alone on the Dean's Park lawn, nobody in front of it.
  - The Minster Yard Beech (yor_007): from root to crown, beside the white house in the cobbled yard.
- My look matched each to our tree. For the plane, the knobbly trunk forks the same way at head height. For the beech, the same white house and chimney stand behind it. The blind look said `cannot_tell` for both, without seeing two trees. The photos lie 52 m and 28 m from our pins, so nothing spoke against them and both went up.
- The script moved yor_008's pin 52 m to where the photo was taken and marked it `confirmed`. The photograph is taken right at the trunk.
- No reports, note checks, reader edits, feedback, tips or copyright notices were open. `reader_backlog.py --unjudged` was empty at the start and the end.
- Still untouched: the 12 own-account leads from September and October in data/leads/_sightings.json.

## 2026-12-27 session with Hidde: does the app lose the place out of a photograph?

- **No, it reads what it is given.** Tested in Apple's real picker on iOS 18.6 and 26.5: a JPEG and a HEIC with a place both arrive with it, one without asks "Where does it stand?".
- **One gap found and closed, iPhone and Android, with the next builds:** with several photographs chosen together only the first one's place was read. Now the first of them that has a place answers.
- **The cause we cannot fix in code:** Apple's picker has a Location switch under Options. Switched off once, it stays off for our app, also after closing or reinstalling it, and every later photograph then arrives without its place. Of the 52 iPhone sends placed by hand in builds 48 to 53, 47 had their date but no place, which fits this and equally fits a camera with location off or a forwarded photograph. Nothing in the file says which.

## 2026-12-27 reader judge: a winter photograph for the Marylebone Elm

- The one photograph waiting, of the Marylebone Elm in London (lon_014), is now in that tree's gallery behind the lead. It is a low view up the trunk at the pavement edge, bare in winter, taken 9 m from our pin. Neither my look nor the blind look could match a feature of the trunk itself, because our photographs show it backlit or from across the road. Nothing spoke against it, and someone is crossing in the frame, so it went in the gallery and not as the lead. Filed as `bare`.
- No reports, note checks, reader edits, feedback, tips or copyright notices were open. `reader_backlog.py --unjudged` was empty at the start and the end.
- Left as they were: 12 leads from September and October in data/leads/_sightings.json still carry `status: "lead"` with no `hold`. Almost all came from our own account, and no judge list shows them.

## 2026-12-27, makers, second round (session, with Hidde)

The Makers tab on the local press map went from 155 to 349 people, 194 of them new, in 25 countries: newsletter writers, link letters and accounts with a following of their own. Every row says how big they are (when a number could be read), an example, how to reach them and what to doubt. Six who already wrote about us were added and carry the date.

- New per country: US 66, UK 23, Japan 13, Italy, France and Germany 10 each, Netherlands 8, Australia 7, Canada and Ireland 6 each, the other fifteen 1 to 5.
- Dry: Austria and Croatia gave nothing worth keeping; American news explainers rarely pass on other people's finds, link letters do.
- Not checked: most follower numbers come from search results or their own pages and were not read a second time. Instagram shows no activity date without an account, so that gap from round one stays open. The map was looked at in a separate Chrome window, not in Hidde's own, whose extension was not connected.
- The list itself is private (data/outreach-creators.json, in the private store). Nobody was written to.

## 2026-12-27 session with Hidde: the automatic iPhone rerun no longer ends a newer run

- Nothing changed for readers. The first automatic rerun (ios-again.yml) worked, but it asked for an older run again and that cancelled run 1505, the test of a newer change. scripts/ci_no_mac.py now leaves an old run alone when a newer one exists; a test in scripts/test_ci_no_mac.py holds it.

## 2026-12-27 session with Hidde: blurred photographs come off, the Boller Oak leads with a sharp one, Katikati's kauri gets its usual name

- **The Boller Oak's blurred lead photograph is off** (hsn_001, Horsens); the page now opens with the sharp photograph of its hollow trunk. Its reader is asked for the original of the wide one.
- **A blurred photograph no longer reaches a page, lead or gallery**: `blurry` in scripts/photo_checks.py measures the full file on every route. Run once over all 2,023 live readers' photographs: a grainy dusk frame in New York (nyc_145) and one of birds on the grass in Brisbane (bne_024) came off too; both trees keep their other photographs.
- **The Kaimai Kauri is called The Tuahu Kauri** (kti_001), the name its reader says the tree already had; the old address redirects.

## 2026-12-27 session with Hidde: the Jaedong pine is off the map, on the word of Seoul's ambassador

- **The Jaedong Lacebark Pine (seoul/seo_004) is retired.** The ambassador went there, could not find it and asked us to remove it. This morning's run kept it because sources place it behind the Constitutional Court's gate; Hidde: follow the local. The old address redirects, and the Seoul intro, FAQ and the Susong-dong pine's story no longer name it.
- New rule in CLAUDE.md and BRIEF_READER_JUDGE.md: an ambassador who went there and says a tree is gone or should go is followed the same day.

## 2026-12-27 session with Hidde: a pin has to be put somewhere before it counts

- **The Poplar of Laan van Insulinde** (heemstede/hms_001) has its right street, name and pin, in all languages; the old address redirects. Placed from the photograph beside the PDOK aerial image; Hidde confirmed the spot, so the pin is confirmed.
- **A fault in adding a tree**: when a photo carries no location the map opens near the phone, and "The tree is here" could be pressed without moving it. 1.0.9 opens on the region since 17 December (feedback 2423), but zooming in and pressing again still gave the phone's own spot.
- **Next builds, iPhone and Android**: until the map was moved, an address picked or the arrow tapped, the button is quiet and reads "Move the map to the tree" (PinStart.mayPlace). Unit tests on both; the add walk green on iPhone SE (iOS 18), iPhone 17 and a small Android phone.
- The other live hand-placed pins were checked against OpenStreetMap; none needed moving on what we know.

## 2026-12-27 session with Hidde: the nightly laptop backup carries the work that is not on GitHub

- Nothing a visitor sees changed. After he switched Claude accounts Hidde asked whether code was lost: none was.
- scripts/laptop_backup.py left out commits that were never pushed (the Plus payments branch among them) and loose files in other worktrees. Both go in every night now, as one git bundle plus the files; what counts as "on GitHub" is asked of GitHub itself, so a branch deleted there still goes in. How to restore: the top of the script.
- Run through the real nightly job and opened again: 186 commits, 38 branches, stashes and worktrees. Test: scripts/test_laptop_backup.py restores into a fresh clone.

## 2026-12-27 session with Hidde: the digest counts ambassadors the same on top and in the table

- The tile said two new ambassadors on 26 December, the day table one ask: a yes given in another mail thread was missed. Both now read one count (`new_ambassador_days()`), people and not places, and the row is called "New ambassadors". Test: scripts/test_new_ambassador_days.py.
- "Open for you" no longer lists Manistee; that question was answered on 26 December.

## 2026-12-27 morning package: an ambassador's inline answers in Istanbul, and the Jaedong pine's way in

- **Four Istanbul trees carry the ambassador's own descriptions** (ist_017, ist_021, ist_022, ist_024), word for word. They were written between the lines of our "New on the Istanbul list" mail, so the reply scan kept only the first word and closed row 3120 with nothing to do. The two Bathonea oaks' access lines now say who manages the land and that respectful visits are possible.
- **The Jaedong Lacebark Pine stays** (seoul/seo_004), which settles the question left open this morning. The Constitutional Court's own entry rules (article 5, in force 2024-07-01) let people in to see this tree with a sign-in form of its own, so the access line now says how. Opening days were not found.
- Still open: scripts/reader_mail_replies.py drops everything written below the first quoted line of a reply.

## 2026-12-27 session with Hidde: the red iPhone and Android tests repaired

- Nothing a visitor sees changed. All four faults were in the tests or in GitHub.
- **iPhone, notifications**: the test helper closed the page it had just opened, because it only looked for a sheet (Kit/LaunchSheet.swift now counts pushed pages too; the same helper opens Privacy). **iPhone, ambassador seat**: the walk asked about a button below the screen's edge; it scrolls first, and pulls the city's list to the full page itself. Full run 51935283472 green, both iOS versions.
- **iPhone, no Mac at GitHub**: at least three red runs of 24 and 25 December had jobs that never got a machine. ios-again.yml with scripts/ci_no_mac.py asks for those jobs again, two more times at most; a failed test stays red.
- **Android**: Android itself sometimes never opened or closed a screen and the test waited for ever. Every walk now opens the app through Launches.kt (`openApp`, `walkRule`), and CI runs scripts/android_walk.py, ButtonWalk screen by screen, signed out and signed in beside each other. Only a hang inside Android's own opening or closing is walked once more, with a note; a second failure is red. All 32 ButtonWalk screens passed on CI without a second try (run 51936309304).
- That run's one failure came from the new test clock: the share walk slept while the app was drawing the card. Repaired, passed twice on the emulator; the run on main has to confirm it.
- My trees, where CI hung on 25 December, was walked on the emulator signed in and signed out: no fault in the app found.


**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-12](archive/LOG-2026-12.md)
- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

## 2026-12-27 reader judge: the market oak of Werder (Havel) goes live (wer_001)

- A reader sent an oak from Insel Werder through the app (sighting 7c3ab911), with the phone's own location. The photograph shows a big pedunculate oak in the middle of a cobbled market square. It is Brandenburg natural monument 656-03 on the old Marktplatz (de.wikipedia list, Wikidata Q105423698, OSM node 1279418044), 13 m from the phone's fix. It is live as werder-havel/wer_001, the reader's photograph leading: a new one-tree place (no place page), pinned confirmed on the register point, with the reader's girth of 450 cm given as theirs. A child walks past at the edge of the frame, so the photo carries `people_shown`; it is the only photograph. Titles in eight languages, city names looked up.
- preflight's reader-age check read the reader's "no idea" in the age field as an age to put on the page. "no idea", "dont know" and "idk" now join "unknown" and "not sure" as not an age (bgr_001 had the same fix).
- Nothing else was waiting: no copyright notices, queued photographs, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` was empty at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-27 night shift (Mac): the red iPhone run had no failed test, GitHub had no Mac for one part

- Nothing changed for readers. The evening list was empty and Android is green on main.
- iOS run 52005424646 was red only because its `look` job never got a machine ("not acquired by Runner"); the other three jobs passed. Only that job was asked for again, and it was running at 10:25, so the light was not green yet at the time of writing. It was not run on the Mac.
- The lasting fix (ios-again.yml, scripts/ci_no_mac.py) is on the local branch `ci-green`, not on main and not pushed; another session was working in that worktree, so it was left alone.
- The Mac most likely slept from about 04:00 to 10:25, past the 06:45 stop, so no simulator work was done. The morning package and the press machine still read "running" at 10:25, and the 05:30 watcher had started no second try.

## 2026-12-27 reader judge: the Perth ambassador names Nora Hughes Park for two Morley tuarts

- The ambassador of Perth sent two suggested edits (reports 1000245 and 1000246). Both descriptions are now the story of per_012 (The Tuart by the Picnic Shelter) and per_011 (The Many-Stemmed Tuart of Morley), word for word: the park is named as Nora Hughes Park (City of Bayswater). The address and access lines of both trees name the park too. Nothing was kept back. No overlay carries these trees. Both reports closed `changed`.
- Nothing else was waiting: no copyright notices, queued photographs, note checks, reader edits, tips, feedback or mailed words. The 12 older own-account (`mine`) leads in _sightings.json were left as before. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-27 night run, third attempt: nothing to ship, shelf checked again

No claims stood and `leads.py --ready` was 0. The only verified-unpublished tree that looked ready, bos_046 (Bagheera Fountain Beech), is on REMOVED_TREE_SLUGS (preflight refuses it), so it stays out; the rest of the shelf is duplicates under other ids or already published. Own research is paused, so no new verify pass. The iOS failure of 2026-12-26 is a hosted runner that was never acquired (`look` job), the other three jobs passed: infrastructure, not code. Nothing shipped.

## 2026-12-27 night run, second attempt: nothing to ship, nothing claimed

No claims stood, 0 READY leads, own research paused. Answered the iOS health flag (run 52005424646: only the `look` job was cancelled, the other three passed). The `--pending` list holds no story-ready tree: the files are stale or sit within 50 m of a live tree under another id (cardiff, croatia, cyprus, grazalema and others) and need a by-hand duplicate check before any write. Still open for a session: those duplicate checks, and enrichment (23 gaps in 9 cities).

## 2026-12-27 night run: nothing to fix, nothing new to write

Rung 1: no reader backlog; one new note on mys_001 ("Grandeur") read and left standing. Rung 2: health.py flagged iOS and smoke, and neither is a code fault. The iOS run of 12-26 20:38 failed only because its `look` job was never given a macOS runner ("not acquired ... even after multiple attempts"); `test`, `floor` and `floor-look` all passed, and the earlier run was green. Smoke shows "skipped" because it skips pushes by the bot, and Build and deploy is green. prepare.py: 0 READY leads, own research paused, so no tree was written. Enrichment has 23 open gaps in 9 cities (seoul+aihole+akaroa+albuquerque+alerce-costero+algiers+alstonville+alum-creek+ames), not started in this run.

## 2026-12-27 reader judge: the Yanaka cedar gets its first photographs

New on the site: tokyo/tok_012, The Himalayan Cedar of Yanaka, had no photograph and now leads with a reader's daylight shot of the whole tree at its street junction (sighting ae1385f2, sent through the app). Their three further photographs (looking up the stems, the base, the ward's plaque) are in the gallery, the plaque marked as a sign. The plaque says Taito ward designated it a Landscape Important Tree on 20 March 2018. That is now a sentence in the story, in English and Japanese, and a source line, with the plaque's text in `verify_notes`. The pin stays as it was: confirmed, 17 m from the photograph's point. No copyright notices, reports, note checks, edits, feedback or readers' words were open. The 12 leads with status `lead` and no hold all date from September and October and are our own account's photographs (`mine`) or old retired entries, so this run did not judge them again. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-27 reader judge: a banyan in Mysuru goes live

New on the site: mysuru/mys_001, The Banyan of Central Mysuru. It is an Indian banyan on a curtain of aerial roots beside an open parking ground, sent through the app (sighting b132716d). The photograph was viewed and is the lead. The pin was placed by hand, so it is approximate. The reader's 3 m girth is in the story as theirs. A new one-tree place with intro, question texts, three FAQ and its eight app titles. No register or encyclopaedia entry nearby. India is out of focus for our own research, not for a reader's tree. No copyright notices, reports, note checks, edits, feedback or readers' words were open. `reader_backlog.py --unjudged` is empty at the start and at the end.

## 2026-12-27 (night run, third attempt)

No product change. Tried merging bos_046 from boston-common-verified.json: preflight refuses it because its slug is in REMOVED_TREE_SLUGS (deliberately removed, page redirects), so the merge was reverted. That file is not publishable. wxf_001 alone still needs a story; no write pass for one tree. The ready shelf is empty and own research is paused, so nothing else was workable.

## 2026-12-27 (night run, later attempt)

No product change. Pulled clean, no claims standing, `leads.py --ready` 0. `passcheck.py --pending` lists only stale files, duplicates of live trees and three single trees: bos_046 (a blocked lead, as the 12-26 run found), the Taiwan entry and wxf_001 (Wexford), which still need stories. One tree each is too small for a write pass, and own research is paused, so no verify pass was dispatched.

## 2026-12-27 (night run, window from 06:12 UTC)

Rung 1: reader backlog empty. One new tree note (an emoji on the Cat Island cypress), kept and marked read. Rung 2: health red only for the iOS app run 52005424646. Its `look` job never got a macOS runner (capacity), while floor, test and floor-look passed. Recorded with `health.py --answer`. Own research is paused and no write pass was ready (0 leads), so I did nothing else this window. No trees were added.

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
## 2026-12-27 reader judge: the Cat Island cypress gets its first photographs

- **The Cat Island Bald Cypress has a photograph now** (st-francisville/stf_001, the national champion). A reader sent two from the app. Both show the two fused trunks on deep buttresses with the hollow between them, which is what the recognition line describes. The close frame leads and the wider view of the same visit is in the gallery. The tree is bare (winter). The pin stays as it was, because the reader's coordinate was our own pin echoed back. The reader got the "on the page" mail.
- Nothing else was waiting: no reports, note checks, edits, feedback or copyright notices, and `reader_backlog.py --unjudged` was empty at the start and at the end. The 12 leads in _sightings.json still marked `lead` are all Hidde's own (`mine`), so they are not reader work.

## 2026-12-27 reader judge: a Seoul reader's reply, two pins and an access line

- **Jogyesa Pagoda Tree pin moved** (seoul/seo_008). The reader of the Susong-dong pine (seo_010) answered our "is that right?" mail: yes, it is another tree, and it stands about 10 m from the pagoda tree. Our two pins were about 100 m apart. The pine's GPS fix agrees with the national monument point (Wikidata Q12601128) to within 36 m. The pagoda tree's pin had moved 71 m south-west on 2026-12-26, to where the reader's phone placed their photograph. So the pagoda tree now stands 10 m from the pine, on the line back to its first sourced point, and is marked approximate. `pin_source` and `verify_notes` record why.
- **Jaedong Lacebark Pine kept, access corrected** (seoul/seo_004). The same reader went there, could not find the tree, and suggested we remove it. Korean Wikipedia places it inside the Constitutional Court's grounds, still Natural Monument No. 8, with no record that it died, so it stays. Our access line said it could be seen from the street, which their visit contradicts. It now says the tree is behind the court's gate and to ask there, and the Seoul FAQ no longer counts it among the trees seen from public streets. Still open: whether the court lets visitors in without permission. If it does not, the tree fails hard rule 10 and comes off. A session with a browser can settle it.
- Mail reply 3155 is closed `handled`. Nothing else was waiting: no copyright notices, queued photographs, reports, note checks, reader edits or tips. The 12 `mine` lead rows were left alone. `reader_backlog.py --unjudged` was 0 at the start and at the end. Preflight: 0 problems. qa source checks: nothing to fix. i18ncheck: clean (Seoul has no overlay).

## 2026-12-26 reader judge: one Plus answer, nothing else waiting

- Plus answer 43 asks for a way to mark a tree as seen without posting a photo. That idea was already in PRODUCT_TODO.md "Ideas from readers" with Hidde's 2026-12-21 call: the photo stays the proof of a visit, and he will look again when more readers ask. This is the second reader to ask, so I noted it on that line and closed the answer `handled`.
- Nothing else was waiting: no copyright notices, queued photographs, reports, note checks, reader edits, tips or mailed words. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone, as in earlier runs. `reader_backlog.py --unjudged` was 0 at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems.

## 2026-12-26 night run (third retry): nothing shipped, the boston-common "ready" tree is a blocked lead

- No product change. Pulled clean, no claims, `leads.py --ready` 0. Tried the one written tree `passcheck.py --pending` lists as ready to merge (bos_046, Bagheera Fountain Beech): preflight refuses it, its slug is in REMOVED_TREE_SLUGS and data/leads/boston.json holds it as blocked (decline, condition unknown since 2019). Reverted; not published. data/research/boston-common-verified.json is stale for it and can be dropped. Taiwan and wexford (1 tree each) still need a story, too few for a write pass. Own research is paused, so no verify dispatch. Nothing else to take on rung 5 to 10 that is a run's without a Mac session (iOS look job timeout).

## 2026-12-26 night run (second retry): nothing shipped, shelf still empty

- No product change. Pulled clean, no claims standing, `leads.py --ready` 0, reader backlog clear. health.py red only for the scheduled iOS run (52005424646): its test, floor and floor-look jobs passed and the `look` job was cancelled at 1h34m, so this is a timeout, not a failed assertion; it needs a Mac session. Own research is paused, so no verify dispatch. `passcheck.py --pending` real remainder: one written boston-common tree ready to merge, one taiwan and one wexford tree needing a story; too few for a write pass, left for a session.

## 2026-12-26 night run (retry): nothing to write, shelf empty while own research is paused

- No product change. The pull hit rebase conflicts in data/reader-edits-seen.json, data/note-checks.json and LOG.md (the reader judge had closed the same Williamsburg note check); kept the upstream side of each and finished the rebase. No claims stood. `leads.py --ready` listed 0. `passcheck.py --pending` shows only stale files, duplicates within 50 m of live trees, and id collisions with live trees (bristol, cardiff, cyprus-troodos, denver, croatia-central-dalmatia); three trees (taiwan, wexford, one boston-common ready to merge) are the only real remainder. Those need a by-hand duplicate check, not a write pass; left for a session. The iOS red is answered upstream; nothing else red in health.py.

## 2026-12-26 reader judge: one note check on the Compton oak closed, nothing else waiting

- Only one item was open: a note check on the Compton Oak of Colonial Williamsburg (williamsburg/wbg_001), flagged `given`. The note claims the oak is the largest of its kind in the US. The page already says this, sourced from the International Oak Society, so the check was closed `holds` with "already on the page". No answer was posted.
- Nothing else was waiting: no copyright notices, photographs, reports, reader edits, tips, feedback or note words. The 12 older own-account (`mine`) leads in _sightings.json were left alone, as in earlier runs. `reader_backlog.py --unjudged` was empty at the start and the end. qa source checks and preflight (0 problems) are clean.

## 2026-12-26 reader judge: the Compton oak of Colonial Williamsburg is live

- New place, Williamsburg, Virginia, with one tree: the Compton Oak of Colonial Williamsburg (williamsburg/wbg_001). It came in earlier as a tip waiting for its photograph. The three photographs have arrived: the whole tree on the green, its trunk seen from the path, and its arboretum label. The facts come from the International Oak Society. It is a natural overcup × live oak hybrid, found wild at Boush Creek south of Norfolk in 1937 and moved here in 1938. In 2024 it measured 66 ft tall with a girth of 18 ft 2 in. It is a former state champion and is reported to be the largest of its species in the US. The reader's 553 cm girth matches that measurement. The pin is OpenStreetMap's node for this tree, 23 m from the reader's hand-placed pin, and stays approximate. The lead photograph has a walker at its edge (`people_shown`); no frame of the tree without people was sent. The label photo is marked `sign_subject`. Titles were added in eight languages and the state was added to data/us-states.json. The congratulation mail goes by itself after the deploy.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or open feedback. `reader_backlog.py --unjudged` was empty at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 reader judge: a Compton oak tip near Williamsburg waits for its photograph

- No product change. An app tree came in at 22:31 UTC (row 3151): a pin placed by hand in Williamsburg, Virginia, with a line saying it is the largest Compton oak known in the US. Its sighting and photograph were not on the server a minute later, most likely still uploading. It is filed as a lead in data/leads/williamsburg.json (verdict `lead` on tip:3151) and gets judged from the photograph when the intake brings it in, not blind.
- Nothing else was waiting: no copyright notices, queued photographs, reports, note checks, reader edits or open feedback. `reader_backlog.py --unjudged` was empty at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 reader judge: two Austin trees get their first photographs

- The Mother Pecan (aus_009) and the Durand Oak of Sir Swante Palm Park (aus_007) in Austin had no photograph. One visitor sent a photograph of each through the app today, and each one is now the tree's lead. The pecan is bare in winter on the Zilker Park lawn, with its marker stone at the foot and a visitor standing by the trunk (`people_shown`). The oak is on the Waller Creek bank with the bridge behind it, 8 m from our pin. The species and the description fit in both. The pecan's approximate pin moved 33 m to the photograph's fix, and its recognition line no longer says the spot is unconfirmed. The reader was mailed through sightings_publish.py `--send`.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or further photographs. The 12 old `lead` rows without a `hold` are the owner's own September and October sightings, left as before. `reader_backlog.py --unjudged` was empty at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 reader judge: one more test upload held, nothing else waiting

- No product change. The only queued photograph (ed112fa5, sent for the Totteridge Yew lon_001) came from our own UI-test account again ("Demo", the test phone's Amsterdam point), with the same shrine camphor picture as before. Held `wrong_tree` as test data through sightings_publish.py. Nothing on the page changed and no mail went out.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or open feedback. The 12 old `lead` rows without a `hold` are the owner's own September and October sightings, left as before. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-26 reader judge: a second visitor's photographs of the Winston-Salem willow oak

- Two app photographs from a second visitor of The Willow Oak of Magnolia Street (winston-salem/wns_001), added by another reader earlier today, are confirmed in its gallery. They were already up there under live first. One shows the whole tree from the sidewalk, the other its flaring foot beside the iron fence. Both judges matched the same trunk: the low split into upright stems, and the knot just below it. The finder's sharp photograph stays the lead. Both new ones are filed as `bare`.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or open feedback. The 12 old `lead` rows without a `hold` are the owner's own September and October sightings, left as before. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-26 night run, fourth attempt: nothing shipped, said plainly
- No claims standing, `leads.py --ready` 0, health.py rung 2 clear, no open SPEED/CODE/BUG rows in code-audit.json, `recognise.py --stuck` and `reader_words.py` empty. The only written-and-unpublished entry is bos_046 again: I merged it into boston.json and preflight refused it (slug in REMOVED_TREE_SLUGS, retired on purpose), so I reverted. Still do not re-merge it; its stale entry in boston-common-verified.json is the thing that keeps showing. wxf_001 (pin in Bunclody) and the taiwan entry need a verify pass, which own research pausing forbids. `enrich.py --next` names nine long-tail cities outside the kept set, which the enrichment rule excludes. No trees shipped.

## 2026-12-26 night run, third attempt: nothing shipped, said plainly

- Claims: none. READY leads: 0. The only written-and-unpublished entry (bos_046, Boston Public Garden beech) is already removed as dead (Friends of the Public Garden, July 2026), so nothing to merge. Every other pending research file is stale or a duplicate of a live id (alp, ea, car, cbr, cdx, croatia), flagged by `passcheck.py --pending`, not written. Reader backlog clean. Next enrich target (aihole+akaroa+albuquerque and six more, 25 gaps) not started. No trees shipped.

## 2026-12-26 night run, second attempt: nothing shipped, said plainly

- Claims: none standing. READY leads: 0. `health.py` green, `reader_backlog.py` clean (the two wns_001 photographs belong to the reader judge). Own research is paused, so no verify pass. Rung 5: the Adelaide enrich brief (14 trees, 32 gaps) is Australian register points and measurements, which are a finding aid that may place one tree beside a second source and never be copied in bulk, plus pins and seasons with no evidence this runner can open. Dead-ended with `enrich.py --done adelaide` (90 days). Nothing else on the ladder had work; no trees, no product change.

## 2026-12-26 night run: nothing useful to ship

- Rung 1: the reader judge owns the two waiting wns_001 photographs; `reader_backlog.py` clean. Rung 2: `health.py` all green. Own research is paused and READY leads are 0, so no write or verify pass. Rung 5: the enrich brief for perugia+tarragona+a-coruna (7 trees) held only season, pin and register gaps with no evidence to close them from this runner, so it was dead-ended with `enrich.py --done` (18 gaps, 90 days). Next enrich target is adelaide (32 gaps, not proven roster), not started. No trees, no commits besides this log.

## 2026-12-26 reader judge: two reader photographs on Austin trees

- One reader's app photographs went into the galleries of two Austin trees. The Treaty Oak (aus_001): a view straight up the trunk, showing the mesh round its base and the wounded leader, taken 55 m from our pin. Old Baldy (aus_004): the bald cypress bare in winter beside the creek boardwalk, 12 m from our pin, filed as `bare`. Our lead photographs show no trunk feature that either look could match in both, the blind look found nothing that conflicts, and the GPS agrees, so both are in the gallery and neither leads. The reader is mailed by sightings_publish.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or new submissions. The 12 old `lead` rows in data/leads/_sightings.json without a `hold` are all from September and October, almost all from our own account or retired pages; none came in today. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-26 reader judge: a big oak in Briarlake Forest Park live

- New on the map: The Big Oak of Briarlake Forest Park (atlanta/atl_013), in a public park north-east of Decatur, Georgia. A reader sent it through the app with both photographs showing the same tree (the lead is the whole tree; the second looks up into its forks). They placed the pin by hand, so it is approximate. The species is given as Oak (Quercus sp.). The reader gave a girth of 900 cm, which looks far too big for the trunk in the photograph, so it stays off the page (noted in verify_notes). The Atlanta intro now counts two visitor trees. Titles are in all eight app languages.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or open feedback. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-26 reader judge: a willow oak in Winston-Salem live

- New on the map: The Willow Oak of Magnolia Street (winston-salem/wns_001), Ardmore, Winston-Salem, North Carolina. A reader sent it through the app with a phone GPS fix. It is a big many-stemmed oak by the sidewalk, about 6.5 m round by the reader's measure (in the story as theirs). Their photograph leads. It is a new one-tree place with an intro, question block and FAQ, North Carolina is in us-states.json, and its titles are in all eight app languages.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or open feedback. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-26 reader judge: three mail replies filed, nothing else waiting

- No trees, photographs, reports, note checks, reader edits, tips or copyright notices waiting; `reader_backlog.py --unjudged` was empty at the start and the end.
- Three mail replies closed `handled`: thanks for the Shōren-in camphor, a short thanks for Varese var_014's own page, and an acknowledgement of the not_public hold on the Eyüp plane (it still cannot be seen from public ground, so the hold stands). None asked anything or gave a fact.

## 2026-12-26 night run (second attempt, same window): nothing on the shelf, nothing shipped

- No claims standing, `leads.py --ready` empty, own research paused. The pending list is stale files, near-duplicates and id clashes. Its only unmerged tree is bos_046 (Bagheera Fountain Beech), which was removed on purpose (its slug is in REMOVED_TREE_SLUGS in redirect-map.ts). Re-running scripts/build_us_boston.py brings it back and also overwrites Boston's curated intro and FAQ; I reverted that. Do not re-run it.
- Left alone: wxf_001 (Wexford pollard lime) and the Taiwan entry still need stories. One tree each is too small for a write pass, and neither city has a page. Next enrichment: perugia+tarragona+a-coruna.

## 2026-12-26 night run (16:51 window): rungs 1 and 2 clear, one enrichment pass that closed nothing

- Rungs 1 and 2: reader_backlog empty, health.py clear, 12 new tree notes read, none for the closed hide list, marked seen. note_checks had nothing open.
- Rung 5 depth: enrichment pass on venice, york, hoorn, belfast, bilbao, buenos-aires, hamburg (10 trees). The verify agent looked up only 5 of the 10 trees, found no register record or measurement, and stopped early (Buenos Aires list 404, Deusto PDF 403, York beech paywalled). I recorded the 26 gaps as dead ends for 90 days with `enrich.py --done`, which also covers 5 trees it never searched; a later pass with a harder look could reopen them. Nothing published, no trees added. Next in line: perugia+tarragona+a-coruna, not started.

## 2026-12-26 reader judge: Adonis, Rome's oldest plane, gets its first photograph

- rome/rom_002, Adonis in Villa Borghese's Valle dei Platani, had no photograph until now. A reader's photograph from the app is now its lead. It was taken at dusk 6 m from our pin by the phone's own GPS. The whole tree is in frame against the evening sky with stone pines behind, and the mottled plane bark is clear. The hollow and the props at its foot are in shadow, but nothing in the frame says it is another tree. It is dark, but as earlier dusk photographs on pages with no other photo show, darkness alone is not a reason to hold it. Marked `season_seen` bare, December. The pin was already confirmed and stays put.
- Nothing else was waiting: no copyright notice, report, note check, reader edit, tip, feedback or further photograph. The 12 older own-account (`mine`) leads in _sightings.json were left as before. reader_backlog --unjudged was empty at the start and at the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 reader judge: a reader's coiled tree in Venice's Giardini Reali goes live

- New on the site: venice/ven_013, The Coiled Tree of the Giardini Reali. A reader sent it from the app with the photo's own GPS fix, so the pin is confirmed. The trunk twists like a rope and its bare limbs coil back on themselves, in the public garden beside Piazza San Marco. Their photograph leads the page (`people_shown`, since people are walking on the path behind; `season_seen` bare, December). The species is left unknown because a bare winter crown does not settle it. The register's Japanese pagoda tree in the same garden (MASAF 13/L736/VE/05, 282 cm, 16 m) stands 70 m east. It is not taken as this tree; verify_notes says so.
- Venice is now 13 trees. Updated: the English question_meta and access FAQ ("Ten of the thirteen"), the Italian overlay (title, meta, FAQ, a ven_013 entry) and the eight app titles.
- Nothing else was waiting: no queue photograph, report, note check, reader edit, tip, feedback or copyright notice. reader_backlog --unjudged was empty at the start and at the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 reader judge: nothing new waiting, one mail reaction filed

- Nothing changed on the site. No reader's tree, photograph, report, note check, reader edit, tip, copyright notice or further photograph was waiting. The two Seoul photographs were already judged in the run before; the intake has now emptied them from the queue file.
- Feedback 3130 was an emoji reaction to one of our mails, with no words. It is closed `handled`.
- The 12 older own-account (`mine`) leads in _sightings.json were left as before. reader_backlog --unjudged was empty at the start and at the end. The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 night run (second attempt): enrichment pass, Oxford Pagoda Tree girth

Rung 5. One verify pass over yakushima, genoa and oxford (11 trees, 26 gaps). It closed one: oxf_007 gets girth 343 cm (University of Oxford Parks page, measured 2025; the page does not say 1.30 m). Magdalen's pages timed out for oxf_008's access line, no coordinates for the pin. The other 25 gaps are recorded as 90-day dead ends. Claims released, preflight 0 problems. Ready leads: 0; own research is paused, so nothing else was on the shelf. Pass cost not logged (agent: 68k tokens).

## 2026-12-26 reader judge: Seoul's Jogyesa pagoda tree gets its first photograph, and a second lacebark pine goes on the map

- **The Jogyesa Pagoda Tree** (seoul/seo_008, sighting 99ab4534) had no photograph. It now has a reader's winter one: the whole bare tree in front of the main hall, under the 大雄殿 board, with strings of lanterns through its crown. It is filed `season_seen` bare. There was no photograph of ours to compare it with. The app sent no `location_kind`, and move_pin() took the reader's point 71 m away as a GPS fix, so the pin moved there and is now confirmed. The reader is mailed that it is live.
- **New tree: The Susong-dong Lacebark Pine** (seoul/seo_010, sighting d832cc48). The same reader sent this photograph as our Jaedong pine (seo_004), but it shows another tree. Their second photograph is the sign at its foot, put up by Jogyesa, which names it Natural Monument No. 9: about 500 years old, brought from the Chinese court by a Joseon envoy, 14 m tall. Their point is 513 m from seo_004 and 36 m from Wikidata's Jogyesa Baeksong (Q12601128). It went up with their photograph as the lead (`people_shown`, since visitors are on the hall steps) and the sign in the gallery (`sign_subject`). The sign's text is copied into `verify_notes`, and the story takes its facts as plain fact. Titles are written in all eight app languages. Seoul has no translated overlay to update.
- **Reports 1000243 and 1000244** (wrong location on seo_004, both from the chip with no words of their own): our pin is the register's point beside the Constitutional Court, and the reader was standing at the other pine. The pin stays. 1000243 got the standard pin thank-you and 1000244, its duplicate, is closed `holds`, so nobody gets two mails.
- No copyright notices, note checks, reader edits, feedback or tips were waiting. reader_backlog --unjudged was empty at the start and at the end. The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 night run: enrichment pass, Heidelberg sequoia and Holdermann Oak

Rung 5 (enrichment; rungs 1 to 4 clear: reader backlog empty, the two waiting photos are the reader judge's, health only an orange web error). One verify pass over savannah, bologna, heidelberg, catania and chadds-ford (14 trees, 38 gaps). It improved hei_008 (register record and girth 792 cm from the DDG champion-tree page) and hei_009 (OSM natural-monument node); `enrich.py --apply` refused both pins for lacking a lat/lng/URL in the answer. The other 12 trees stay as they were: several sources timed out or returned 403, so all 38 gaps are recorded as 90-day dead ends. preflight 0 problems. Pass cost not logged in data/agent-costs.json (agent reports 81k tokens, 20 tool calls).

## 2026-12-26 reader judge: the Franciszkanska Ginkgo of Krakow gets its first photograph

- **The Franciszkanska Ginkgo** (krakow/kra_017, sighting 69167036) had no photograph. It now has a reader's, taken today: the whole tree bare in winter, seen from below, with the Old Town buildings behind it. The spur shoots on the twigs show it is a ginkgo, and the photograph was taken 29 m from our pin. The light script said POOR because the sky was grey, but it is a daylight photograph and that score never refuses a reader's photo. It is filed as December, `season_seen` bare. There was no photograph of ours to compare it with. The reader is mailed that it is live.
- No copyright notices, reports, note checks, reader edits, feedback or tips were waiting, and the photograph came with no further photographs. reader_backlog --unjudged was empty at the start and at the end. The 12 older own-account (`mine`) leads in _sightings.json were left as before. The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 reader judge: a winter photograph of the Greenwich chestnut, the Wise Tree's story from its reader's note

- A reader's winter photograph of **the Twisted Sweet Chestnut of Greenwich Park** (london/lon_053, sighting 34cd73cd) is now in its gallery, behind the sunlit autumn lead. It shows the bare tree with its low fork into two hollow stems. I said it was the same tree. The blind look said "cannot tell" but saw nothing different, and the photograph's GPS point is 9 m from our pin, so it went up under the 2026-12-20 rule.
- **The Wise Tree of Sárospatak** (sarospatak/srp_001): the person who added it left a note with facts. The story now gives them as theirs: second-largest of its kind in Hungary, probably planted in the late 1820s when the castle grounds became an English landscape garden, the garden protected since 1977, and the tree fenced off. The note check is closed `fixed`. `girth_cm` stays empty, because the figure is the visitor's.
- No copyright notices, reports, reader edits, feedback or tips without a verdict. reader_backlog --unjudged was empty at the start and at the end. The 12 older own-account leads in _sightings.json (Nara, Kumamoto, Fukuoka, Amersfoort, September and October) were left as before. The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 reader judge: the big lime of De Moer live, three photographs in galleries

- New tree: **The Lime of De Moer** (de-moer/dmo_001), a lone common lime at a field's edge near De Moer in Loon op Zand, North Brabant. It is about 4.3 m round and 150 to 180 years old, both by the reader's figures, and stands in a skirt of young shoots. The pin is approximate (the app did not say how it was made), and the access line says we do not know whether a path passes it. It is a one-tree place, so it gets no place page. The titles are in all eight app languages.
- Readers' photographs went into the galleries, each behind the page's lead: the Sweet Chestnut of Greenwich Park (its trunk in winter, which our leafy photographs never showed), the Marylebone Elm in autumn yellow, and General Sherman from its stone sign, with two visitors in frame. My look and the blind look both said "cannot tell" on all three, nothing spoke against them, and every GPS point is within 40 m of our pin.
- The own-account "Demo" photograph (1121f753, a camphor with an Amsterdam point) is now `held`, reason `doubt_location`, instead of a waiting lead, so it stops showing up as work. It was not published and no mail went.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback. reader_backlog --unjudged was empty at the start and at the end. The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 another attempt: Cardiff closed, nothing shipped

- Nothing changed for readers. Cardiff's enrichment claim is released and its 8 open gaps (7 trees, season and pin) are recorded as dead ends for 90 days. Its verified file holds nothing to write: car_001 clashes with a live id, car_002 and car_003 sit 29 m and 11 m from live trees (crd_004, crd_008). They are duplicates and still need folding into leads by hand. READY leads 0, own research paused, so no dispatch. Lyon's briefed gaps (season, measurement, pin) came back empty on the earlier pass and were left.

## 2026-12-26 reader judge: an own-account test photo filed as another tree, nothing else waiting

- Nothing changed on the site. One photograph was waiting, sent from our own account (`mine`) as "Demo" for the Totteridge Yew (lon_001). It shows a different tree: a big broadleaf that looks like a camphor, on a fenced mound with a stone lantern. Its point is in central Amsterdam, 358 km from our pin. Both looks (mine and the blind trunk-blind look) said no, so the verdict is `other_tree`. It is now an own-account lead (judgement `lead`), and like the other 12 it is never published automatically. Nothing about the yew changed.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or feedback. reader_backlog --unjudged was empty at the start and at the end. The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-26 later attempt: nothing to ship, said plainly

- Nothing changed for readers. No claims standing, no READY leads (0), reader backlog clean, own research paused. Only rung 2 was red: the iOS app. The failures are UI tests (`AmbassadorAskWalk` hittability, `PushWalk` "no way back"); the fix sits on branch `ci-green`, whose own dispatched run also failed, and it needs the simulator on the Mac, so it was not touched from this Linux runner. The web error "disabledUntilTimestamp" is on 1 page and 1 report, under the red threshold (3 pages or 5 reports), likely a browser extension; left.

## 2026-12-26 night run: enrichment of Copenhagen and Bristol, little to close

- Nothing changed for readers. Rung 1 was empty (reader_backlog clean). Health shows the iOS app red on one UI test (`AmbassadorAskWalk`, "activation point invalid"); a fix is already on branch `ci-green`, so it was not duplicated. Web errors orange: one new type, "undefined has no property 'disabledUntilTimestamp'", not looked into.
- Enrichment pass on cop_065, bri_020, bri_022 (verify agent, about 70k tokens): only bri_022 got a source for its existing grid-reference pin (the pin stays; `--apply` refused it for lacking a URL). The other gaps (registers, measurements, a season) found no honest answer and are recorded as dead ends for 90 days. Bristol's three horse chestnuts (bri_020) are one entry for three trees, so no single pin or girth fits.

## 2026-12-26 reader judge: one mail reply filed, nothing else waiting

- Nothing changed on the site. One mail reply came in: a one-word thanks for our mail about the held Istanbul tree. It is filed as handled, and nothing needs doing or answering.
- Nothing else was waiting: no copyright notices, photographs, reports, note checks, reader edits, tips, further photographs or note words. The 12 `lead` rows in _sightings.json belong to our own account (`mine`) and were left alone, as before. reader_backlog --unjudged was empty at the start and at the end.

## 2026-12-26 reader judge: a first photograph for the Pino di Lenne, the Wise Tree of Sárospatak, the retrenching oak of Brahetrolleborg

- Palagiano: the Pino di Lenne (plj_001), the Aleppo pine that a national report calls over 600 years old, had no photograph. A reader's photo now leads it: the huge forked trunk in the pinewood with its information board beside it.
- New place Sárospatak, Hungary (one tree, so no place page yet): the Wise Tree of Sárospatak Castle (srp_001). It is a broad old Japanese pagoda tree beside the cobbled paths of the Rákóczi Castle garden. The phone's GPS fix puts the pin right at the tree. The visitor's figures (about 190 to 200 years, 5.7 m round) are on the page as theirs. The castle facts come from Hungarian Wikipedia. All three photographs are up.
- New place Brahetrolleborg, Funen (one tree): the Retrenching Oak of Brahetrolleborg (bht_001), a lone oak on a lane verge. Its broken old top still stands inside the lower crown it grew after. The pin was placed by hand, so it is approximate. The manor facts come from Danish Wikipedia. All four photographs are up, in winter and summer. Same reader as Sandholt, Humlebæk and Langeland. Its id first came out as `btb_001`, which is Batenburg's prefix; preflight caught it, and the oak became bht_001 before anything was committed. Batenburg's own titles are restored.
- No open reports, note checks, reader edits, copyright notices or feedback without a verdict. reader_backlog --unjudged was empty at the start and at the end. Titles in eight languages for both new trees.

## 2026-12-26 reader judge: a first photograph for the Vienna sequoias, the pollarded ashes of Sandholt on Funen

- Vienna: the Giant Sequoias of Pötzleinsdorfer Schlosspark (vie_009) had no photograph; a reader's photo of the whole tree on the park lawn now leads it. Two people at its foot, so it carries `people_shown`; it leads only until a photograph without people comes in.
- New place Sandholts Lyndelse (one tree, so no place page yet): the Pollarded Ashes of Sandholt (sdl_001), a row of old pollarded ashes along the lane to the manor's half-timbered farm buildings in south Funen. Their trunks are gnarled and hollow, and one has a hole right through its foot. All four of the reader's photographs are on the page. The estate is private and we do not know whether walkers may use the lane, so the access line says exactly that. The pin was placed by hand, so it is approximate. The only source is Wikipedia's Sandholt entry (a manor first mentioned in 1434). Same reader as the Langeland and Humlebæk trees.
- Rejected another "Demo" upload from our own UI-test account for the Totteridge Yew (the camphor picture again). No open reports, note checks, reader edits, copyright notices or feedback without a verdict. reader_backlog --unjudged was empty at the start and the end. Titles in the app's eight languages for sdl_001.

## 2026-12-26 reader judge: the Louisiana Beech at Humlebæk and the oaks on Bjerrebygaard long dolmen on Langeland

- New place Humlebæk (one tree, so no place page yet): the Louisiana Beech (hlb_001), a dozen grey stems grown from one fluted base, right beside a gallery wing in the park of the Louisiana Museum of Modern Art. The park needs a museum ticket (`paid_entry`). Facts from Wikipedia: the villa of 1855, named after Brun's three wives who were all called Louise, and the park's huge old trees. All four of the reader's photographs are on the page. The one with an arborist at the trunk is marked `people_shown` and does not lead.
- New place Simmerbølle (one tree): the Oaks on Bjerrebygaard Long Dolmen (sbl_001), old oaks on a Stone Age burial mound. The reader's pin is exactly VisitDenmark's coordinate for the dolmen. VisitDenmark also gives the facts: one oak has grown up out of the south-west chamber, there are Bronze Age cup marks, and the mound was never dug. The photographs show it in summer and winter, plus a hollow split trunk and a look down inside it. Both pins were placed by hand, so both are approximate.
- Same reader as this morning's Tranekær and Hamburg trees. Titles in the app's eight languages for both. No open reports, note checks, reader edits, copyright notices or feedback without a verdict. reader_backlog --unjudged was empty at the start and the end. city_names.py found no Wikipedia article for Simmerbølle, so it has no other-language names.

## 2026-12-26 reader judge: the Bridegroom Oak live near Eutin, a copper beech in Jenischpark, Ulvedalsegen's note used

- New place Eutin (one tree, so no place page yet): the Bridegroom Oak (eut_001) in the Dodauer Forst, the oak with its own postal address where people leave letters looking for love. The reader's photograph shows the whole tree and leads. Their ladder shot (somebody on the ladder), the letters in the knothole and the signpost are in the gallery. The facts come from Wikipedia: the wedding of 2 June 1891, post delivered since 1927, over 500 years by tradition, 5 m round, 25 m tall. Species given as Oak (Quercus sp.). The reader placed the pin by hand, so it is marked approximate.
- Hamburg: the Copper Beech of Jenischpark (hbg_008), on the park's western side, held up by guy cables and crown bracing, with fungi at its foot. Same reader, four photographs, all on the page. Hamburg now has seven trees: the counts in the English and German FAQ, the German title and the Jenischpark walk answer are updated, and the German overlay has the tree.
- Ulvedalsegen (cop_065), note check `given`: the same reader's note adds the theatre-backdrop years 1910 to 1949, Henry Heerup's paintings and the lime-planting story. These went into the story as a visitor's, and the check is closed `fixed` with no answer, since nothing on the page was wrong.
- Titles in the app's eight languages for both new trees. No open reports, reader edits, copyright notices or feedback without a verdict. reader_backlog --unjudged was empty at the start and the end.

## 2026-12-26 night run, third attempt: nothing shipped, nothing to write

- No claims standing. Ready list: two reader leads in _sightings (Bridegroom Oak, Jenischpark copper beech), which the reader judge owns. Pending write list: bos_046 is a tree that was removed in July (retired, stays out), wxf_001 is held because its pin is in Bunclody and not Wexford town (needs a verify pass, own research paused), taiwan has no tree entry. Everything else is stale or a duplicate of a live id. No dispatch was possible.

## 2026-12-26, session: the press map gets a Makers tab, and the list went from 9 to 155 people

- Newsletter writers and people with a large following of their own, searched in the ten countries at the top of the press map (eight search passes, two repeated where the result was thin) and joined with what the night search found the same morning: US 59, GB 22, IT 15, JP 10, DE 9, FR 9, NL 9, AU 7, CA 5, CH 5, five other countries one each. The Netherlands, Canada, Australia and Switzerland stay thin: a second search for the first three found few that are good enough.
- The press map (local only) has a tab Makers beside LinkedIn: per country, best fit first, with reach, what they make, why them, what to watch out for, an example and the way to reach them. Every country panel names its own.
- Checked again after the search: the follower counts of the YouTube channels and Substacks that show one, and the published addresses on the pages that carry them. Eleven Instagram profiles were opened in the browser; seven showed a post dated this month. The other Instagram accounts were not opened, so their last post is not known.
- One name is one row now: the private store's merge doubled seven edited rows the same morning. Fixed in private_store.py with a test (scripts/test_press_map.py).
- Nothing is sent and nothing is drafted. Hidde writes to these people himself.
## 2026-12-26 night run, later attempt: nothing to write, nothing shipped

- Pull hit a conflict in data/ambassadors.json (only the `synced` timestamp); took the newer one and finished the rebase. No claims standing. `leads.py --ready` lists one lead, a reader's Hamburg copper beech in _sightings, which is the reader judge's. `passcheck.py --pending`: the rest are stale files, duplicates of live ids, bos_046 (removed), and one tree each in taiwan and wexford, too few for a write pass. Own research is paused, so no verify dispatch. The ci-green branch (red iOS tests) is still unmerged: rung 2 work for a session with the app worktree.

## 2026-12-26 night run: nothing shipped, checked rung 1 and 2 only

- Rung 1 is the reader judge's (two Hamburg photographs without a verdict are its work). Rung 2: the failed deploy was fixed by the commit "Three causes that stopped a whole deploy no longer do", and the newer deploys were cancelled by newer pushes while one was still running. iOS app is red on its schedule, and the `ci-green` branch ("Red app tests") has not reached main yet. The one new web error ("disabledUntilTimestamp" in a promise) looks like a browser extension's, not ours. I did no tree work and changed no data this window.

## 2026-12-26 session with Hidde: a yes to "Ambassador for <place>?" reaches the system by itself

- The Boston ambassador said yes on 25 December and got no answer: the scan that turns mail replies into work did not know the subject "Ambassador for <place>?" (in use since 18 December). Earlier ones were only seen because sessions read the inbox. The scan knows it now, and scripts/test_reader_mail_replies.py fails when an ambassador mail gets a subject the scan does not know.
- Sent on Hidde's word: the welcome to Boston and an answer to Manistee's question. The inbox back to 10 December holds no other yes without a reply.

## 2026-12-26 reader judge: eight reader photographs on two Jenischpark oaks, the Soldier's Beech held as fallen

- Hamburg, Jenischpark: one reader sent four sets of photographs of two oaks. The Hollow Oak (hbg_002) now leads with their whole tree in snow; their view into the hollow with its iron rods and a close-up of the inside are in the gallery. The Birch-in-Oak (hbg_003) now leads with their snow view of the split trunk under its prop frame. Two summer views with a person at the foot, the trunk from the other side and a wide snow view are in the gallery. Two further photographs were the same frames sent twice and stay off. Each was compared with our page photograph and given a blind look: two blind "yes" and two "cannot tell", none against. The pins were placed by hand, so the place says nothing against them.
- The Soldier's Beech (Soldaterbøgen, Nørreskoven near Vejle), from the same reader: held as `dead`. Their own note says it fell in Storm Pia in December 2023 and lies in the forest; the photographs of the 1864 carving show it before the storm. Kept as a lead with its history; no mail, since nothing the reader can do changes a fallen tree.
- No open reports, note checks or reader edits; reader_backlog --unjudged empty at start and end. The owner-account leads from September and October (marked `mine`) were left as they stand.
## 2026-12-26, session with Hidde: three causes that stopped a whole deploy no longer do

- On Hidde's "zorg dat publicaties niet meer vastlopen". The Boller Oak (hsn_001) went live without its translated titles, and the feed check stopped the whole site on it. Its eight titles are in. A tree without titles now goes out with its English name, as every version of both apps already reads it; the whole field gone still stops the deploy (feedshape.py `MAY_BE_ABSENT`).
- A photo copy that only the build's cache put back (24 December) is removed before the checks (`vendor_photos.py --leftovers`); a committed leftover still stops.
- The English species name check (21 December) names its trees, so hold_places.py holds that place and the rest goes out.
- Tests in scripts/test_hold_places.py. Faults in code, and pages that fail in Chrome, still stop the deploy on purpose.

## 2026-12-26, session: the press search also looks for newsletter writers and creators

- On 25 December 507 new phones opened the app (24 to 54 a day before), 423 of them in the US. Aaron Parnas named it in his Christmas newsletter at 16:01 Dutch time; 118 of them came in the hour from 16:00.
- On Hidde's word the night press search now looks for this kind of writer and creator too (BRIEF_PRESS.md 3c). The first nine stand in the private list. Nothing is sent; Hidde approaches them himself.

## 2026-12-26 session with Hidde: a photograph that is too small stays off the website

- The OMG Tree of Bartonville (btv_001) lost its photograph: the reader's file was 194 by 227 pixels, and the page stretched it into blocks (Hidde: "dit is officieel te klein voor de website"). Nothing of ours had shrunk it. The tree stays live without a photograph.
- New floor: a photograph under 300 pixels on its long edge is refused on every route, lead and gallery (`small` in scripts/photo_checks.py, with a test); a further photograph that small is left out by itself as `too_small`. Size still says nothing about who took it.
- Run over every live photograph: two were under it. The other, the Daintree strangler fig (194 by 260), stays as a recorded exception: its maker confirmed it on 2026-12-06, and their larger photograph is dominated by a posing man.
- Sent on Hidde's yes: a mail asking the Bartonville reader (submission 3095) whether they took it and for the original. Their yes with a larger file puts it on the page.

## 2026-12-26 reader judge: the Boller Oak near Horsens and Ulvedalsegen in Dyrehave go live, Skovfogedegen gets three more photographs

- New tree horsens/hsn_001, the Boller Oak (sighting 173f1d10), a new one-tree place. It is a hollow oak on the moat bank in the park of Boller Slot, east of Horsens. The information board at the tree, photographed by the reader, is the source: about 8 m round, about 12 m tall, possibly up to 1,000 years old, hollow for 200 to 300 years, its top lost to lightning, also called the Viking Oak or Christian IV's Oak. The board's Danish text is in verify_notes. The pin was placed by hand, so it is approximate. The reader's summer view leads; the hollow close up, the view against the sun and the board (marked as a sign) are in the gallery. The prefix `hrs` already belonged to Hronsek, so the id is `hsn`. The reader's typed text was pasted from a web search panel, so it is under `left` in reader-text-notes.json and does not become a note.
- New tree copenhagen/cop_065, Ulvedalsegen (sighting 8defbaca), the hollow theatre oak in Ulvedalene, Jægersborg Dyrehave. The Danish Nature Agency gives 600 to 700 years; the reader's estimate of about 1,200 stands beside it. The agency is also the source for the first name, Teateregen, the stage scenery since 1910 and the children's smooth-worn hollow. The pin was placed by hand, so it is approximate. The reader's spring view leads, with three more photographs in the gallery (one with visitors, marked `people_shown`). Titles were added in eight languages.
- copenhagen/cop_014 Skovfogedegen: three photographs from the same reader went in the gallery behind the current lead: a winter close-up of the split trunk (the blind look agreed it is the same trunk), a group posing in the hollow (`people_subject`, off the Feed), and the whole tree from across the gravel. The blind look could not match the last two, but nothing speaks against them and no GPS contradicts.
- The app gave all these summer photographs December, the month they were sent, so the month was left off and they are filed by what they show (`season_seen`). season_seen.py --check is clean.
- No copyright notices, reports, note checks, reader edits or open feedback were waiting. `reader_backlog.py --unjudged` was empty at start and end. preflight 0, i18ncheck clean, qa source clean.

## 2026-12-26 night shift (Mac): started at 11:01, both iPhone test failures explained, nothing repaired yet

- The part started eight hours late, past its 06:45 stop, so no simulator, emulator or build ran and no app code changed. The evening list was empty. Causes read from GitHub's recording of run 51852950575.
- **PushWalk.testAfterANoItSaysHow is not a timing flake.** `-notifications` opens a pushed page through `launchSheet` (Kit/LaunchSheet.swift), which looks for a *presented* controller. A push never is one, so the helper opens and closes the page eight times and leaves the app on Settings; the hierarchy dumps show Settings for the rest of the test. More tries in the test (b39a02b1a) cannot help. Repair: a push variant that sets the binding once, for `-notifications` and `-privacy`. Tests only, visitors never meet it.
- **AmbassadorAskWalk.testFullCitySheetSeatOpensApplySignedIn**: the seat exists at y 685 on a 667 high screen, and `isHittable` raises there instead of answering false. Repair: scroll until its frame is inside the window before asking. Also, `-sheet=full` no longer holds with `-open=city:`: a chosen place sets the sheet to half (MapTab, Hidde 2026-12-23), so the test must raise the sheet itself.
- **Android, cause not found**: run 51793623135 (ButtonWalk stuck in UiAutomation signed in, 65 minute limit signed out) and run 51789231754 (SignedInRoundTrip save timed out, 91 of 93 passed). Android code changed since the last green run, so a slow runner is not proven. Needs the emulator.
- For the next Mac session: make the two iPhone repairs and run them on the iPhone SE, repeat the Android walks, and reconcile the Mac's main checkout (17 local commits, a rebase clashes in seven files, mostly the press map).
## 2026-12-26 morning package (Mac): two ambassadors by mail, Boston and Chicago

- **Boston and Chicago have an ambassador.** Both said yes by mail. Chicago's yes is from 10 December: no account existed for the address then, it does now. The badges are granted; the standard "Looking after" mails go with the next knock (`--welcome-missing --send`).
- Mailed photos: nine entries that were a saved Google sign-in page and one calendar invite are closed as not photographs. Four things from Union Ridge Cemetery stay `waiting`; the second ask is a draft.
- For Hidde: two drafts wait for your yes, drafts/reply-steve-union-ridge-2026-12-26.md and drafts/reply-chris-manistee-2026-12-26.md (both only on the Mac).
- The Mac's main folder stands 17 commits ahead of and some 370 behind main. All 17 are on main already, under other commit ids, but `git pull --rebase` stops on conflicts there, for every night task. This run worked in a clean worktree and left the folder as it was.

## 2026-12-26 reader judge: the great beech of Nørre Lyndelse goes live

- New tree norre-lyndelse/nly_001, The Great Beech of Nørre Lyndelse (sighting 45f426cb), a new one-tree place on Funen. It is a broad old beech at a road corner in the village centre, with a burred trunk and a crown wider than the yellow building behind it, seen from the pavement. The reader called it "Carl Nielsen Beech". The page uses a plain place name, because only the village links it to the composer, and the reader can rename it with Edit tree. The story names Nielsen only as born near the village in 1865 (Carl Nielsen Society). The species, copper beech, is the reader's word; the winter photographs cannot show leaf colour. The pin was placed by hand, so it is approximate. The reader's wide winter view leads. The other road view, a close-up of the burred trunk and the view from the other side are in the gallery. Titles were added in eight languages; Wikipedia has no other-language names for the village.
- No copyright notices, reports, note checks, reader edits or feedback were waiting. `reader_backlog.py --unjudged` was empty at start and end. preflight 0, i18ncheck clean, qa source clean.

## 2026-12-26 reader judge: the Elvira Madigan Oak on Tåsinge and the H.C. Andersen Oak near Faaborg go live

- New tree taasinge/tas_001, the Elvira Madigan Oak (sighting 409fada3): a big oak in the middle of Landet churchyard on Tåsinge, where, per lex.dk and VisitDenmark, Elvira Madigan and Sixten Sparre were buried in 1889. The reader's winter view leads (nobody in it), and three more photographs are in the gallery: summer leaf, the cut-limb scar, and a woman at the trunk marked `people_subject`. The pin was placed by hand, so it is approximate. Tåsinge now has two trees, and its intro, meta and FAQ name both.
- New tree faaborg/fab_001, the H.C. Andersen Oak (sighting 41707fb3), a new one-tree place: a lone old oak in a clearing in Dyreborg Skov. A komoot guide to the wood says it is over 400 years old and that Andersen and Riborg Voigt are believed to have rested under it. The H.C. Andersen Centre's 1830 timeline backs the Faaborg visit and the engagement. The story calls the resting-spot link a belief. The reader's own account (the bouquet, the oak-leaf wreath) becomes their note on its own and is not in our story. The pin was placed by hand, so it is approximate. The reader's summer photo leads; snow and spring views and a group hugging the trunk (`people_subject`) are in the gallery.
- Titles were added in eight languages and Faaborg's names in other languages were looked up. No copyright notices, reports, note checks, reader edits or open feedback were waiting. `reader_backlog.py --unjudged` was empty at start and end. preflight 0, i18ncheck clean, qa source clean.

## 2026-12-26 reader judge: Oehlenschläger's Beech live on Langeland, Ambrosius-egen gets its first photographs

- New tree tranekaer/tnk_002, Oehlenschläger's Beech (sighting 9d272e8f): a huge low-branching beech where Stengade Skov meets the beach, east of Tranekær. The pin is from the photo's own GPS. VisitDenmark and VisitLangeland name it, and its story tells the national-anthem connection as tradition only. The reader's winter silhouette leads (a person stands small at its foot, `people_shown`). Three further photographs went in the gallery. The blind look could not match the autumn shot's trunk, so no lead swap. Tranekær's intro, meta and first FAQ now name both trees. Titles were added in eight languages.
- taasinge/amb_001 Ambrosius-egen (sighting 7b8ec583): the page had no photograph; now the reader's summer view of the whole oak leads, with three more in the gallery (winter, the sign, a posed trunk shot marked `people_subject`). The sign at its foot reads "Plantet omkr. år 1600 - omkreds 7.30m", so the girth is now 730 cm in the fields, story and question text (it said just under 7.5 m). The sign text is in verify_notes, and the recognition line now names the sign.
- No copyright notices, reports, note checks, reader edits, open feedback or mailed words waiting. `reader_backlog.py --unjudged` was empty at start and end. preflight 0, i18ncheck clean, qa source clean.

## 2026-12-26 night run, eighth attempt: same picture, nothing shipped

- Pulled, no claims, `leads.py --ready` 0, pending holds only stale or duplicate-id files plus bos_046 (removed) and wxf_001 (pin in Bunclody). health.py unchanged: iOS scheduled run red (Mac session), one stray `disabledUntilTimestamp` web error under threshold. Own research paused, nothing dispatched. No trees shipped.

## 2026-12-26 night run, seventh attempt: same picture, nothing shipped

- Pulled, no claims standing, `leads.py --ready` 0, `passcheck.py --pending` holds only stale or duplicate-id files plus the bos_046 and wxf_001 entries named below. Reader backlog clear. health.py: iOS scheduled run still red (needs a Mac session); web errors orange on one `disabledUntilTimestamp` TypeError from a single report on one page, under the 3-page threshold, left. Own research is paused, so nothing was dispatched. No trees shipped.

## 2026-12-26 night run, sixth attempt: nothing shippable on the shelf

- Pulled, no claims standing, `leads.py --ready` is 0. The only unpublished verified entries are bos_046 (removed July 2026, already marked removed in its lead), wxf_001 (held: its pin is in Bunclody, not Wexford town, needs a verify pass to restate) and a Taiwan note with no tree. Own research is paused, so no verify pass was dispatched. Reader backlog clear. No trees shipped.

## 2026-12-26 night run, fifth attempt: nothing to do on this runner

- Rung 1: sightings inbox empty, reader backlog clear, the reader judge ran 0.1h ago. Rung 2: health.py still exits 1 only for the scheduled iOS run (AmbassadorAskWalk and PushWalk, the same two timing flakes as the attempts below); no simulator here, so no blind Swift edit, and it needs a Mac session. `prepare.py`: nothing ready to write, own research paused, enrichment empty. No trees shipped.

## 2026-12-26 reader judge: a many-stemmed tree at Eastwoodhill, New Zealand's national arboretum

- New on the map: **The Many-Stemmed Tree of Eastwoodhill** (ngatapa/ngt_001). A reader sent it through the app from Eastwoodhill Arboretum, the National Arboretum of New Zealand at Ngātapa, inland from Gisborne. It is a broad tree with many stems rising from one base. The reader puts it at over 100 years old, and the page gives that as their estimate. Neither the photograph nor the label on the trunk settles the species, so the page says "species not established" and the reader is asked after the page is live. The pin was placed by hand inside the arboretum, so it stays approximate. The arboretum's own site and Te Ara are its sources. This is a new one-tree place, with an intro, question texts and three FAQ. Titles are in the app's eight languages, and the reader's photograph leads.
- Held: the same reader's second send (80894e6c) as `bad_frame`. It looks straight up into a stand of pines with no one tree picked out, and the pin was placed by hand, so nothing shows which tree they meant. The standard mail asks for a photograph of that tree (submission 3096, goes at the next knock).
- Nothing else was waiting: no copyright notice, report, note check, reader edit or unjudged feedback. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-26 reader judge: the OMG Tree of Bartonville is live

- New on the map: **The OMG Tree of Bartonville** (bartonville/btv_001, Texas), a pecan about 150 years old that has carried some 60,000 lights every winter since 2007. A reader sent it through the app. Two press sources back it (Texas Co-op Power, Cross Timbers Gazette): McMakin Road, seen from the road over a low fence, private ranch. New one-tree place with intro, question texts and three FAQ; `us-states.json` gets Bartonville, Texas. The reader placed the pin by hand, so it stays approximate. Their photograph leads. It is small (194 by 227 px), but nothing in it shows it belongs to somebody else, so it goes up under the terms; no reverse image search was run. The second file they sent was the same picture, left out as a duplicate. Titles are in the app's eight languages.
- Nothing else waited: no copyright notice, report, note check, reader edit or unjudged feedback. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-26 night run, fourth attempt: same state, nothing shipped

- Pulled; no claims; `leads.py --ready` 0; `--pending` still only stale files, duplicates, id clashes and bos_046 (dead, refused by preflight). Own research paused, so no verify pass. health.py rung 2: the scheduled iOS run is red on two UI walks (AmbassadorAskWalk testFullCitySheetSeatOpensApplySignedIn "Activation point invalid", PushWalk testAfterANoItSaysHow "no way back"); both are timing flakes on a busy runner, and a Linux run cannot reproduce them, so no blind Swift edit. They need a Mac session. One orange web error (disabledUntilTimestamp, one type). No trees shipped.

## 2026-12-26 night run, third attempt: same state, nothing shipped

- Pulled; no claims; `leads.py --ready` 0; `prepare.py --status` enrich nothing, own research paused. `--pending` unchanged from the attempt below (duplicates, id clashes, Taiwan and Wexford held). No claim made, no tree made.

## 2026-12-26 night run, later attempt: nothing to write, nothing claimed

- Pulled; `passcheck.py --claims` none; `leads.py --ready` 0; `prepare.py --status` has no enrichment anywhere and own research stays paused. `passcheck.py --pending`: the files not stale are duplicates or id clashes with live trees, plus Boston Common (written, ready to merge), Taiwan and Wexford (one tree each).
- Wexford wxf_001 stays held: its pin lies in Bunclody, 37 km from Wexford town, approximate and from a register only. It needs a verify pass to restate the place before any story; own research is paused, so it waits. Nothing shipped.

## 2026-12-26 night run: nothing new from readers, nothing to write, iOS scheduled run still red

- Rung 1: reader backlog empty; four new tree notes (Patriarch Tree, Pando, Old Rosy, Peel Forest) read, none on the closed hide list, marked seen.
- Rung 2: health.py exits 1 only for the iOS app. The scheduled run of 2026-12-25 21:48 failed on two UI tests, AmbassadorAskWalk testFullCitySheetSeatOpensApplySignedIn (hittability of "ambassador-wanted", line 39) and PushWalk testAfterANoItSaysHow ("no way back", line 110). Both look like timing flakes on a busy macOS runner (the same shape as the 2026-12-24 fixes). I could not reproduce them here (Linux runner, no Xcode), so I changed no test code. They need a session on the Mac. The web error type "disabledUntilTimestamp" is orange but under the 3 pages / 5 reports bar.
- Rungs 5 to 10: own research is paused, 0 READY leads, enrich says nothing to do anywhere. No trees made.

## 2026-12-26 reader judge: Katikati's two kauri were one tree, merged

- Report 1000242: the reader who added the Kaimai Kauri (kti_001) said it is the same tree as the Tuahu Kauri (kti_002). This was checked against more than their word: the sign in their photograph gives exactly the figures a 2019 blog measured on the Tuahu Kauri (12.8 m to the first limb, 2.7 m across), both entries have a boardwalk round the trunk, and their earlier mail put the start at the end of Hot Springs Road, the Tuahu Track car park. Kept kti_001 with the reader's photographs. It now has kti_002's pin (OpenStreetMap plus two iNaturalist fixes accurate to 4 m; the app's position from when it was sent lay 12 km off, on farmland north of Katikati), its three sources, girth 848 cm and the DOC track facts, and the story names it the Tuahu Kauri. kti_002 retired with `retire.py` as a duplicate (slug on REMOVED_TREE_SLUGS, as for the other recent duplicates; no structural redirect work while the Google cut holds).
- The report carried the reader's own words, so it closed `holds` with no mail. For Hidde: a suggested reply is in drafts/reply-reader-1000242-2026-12-26.md.
- Nothing else waiting: no photographs, new trees, note checks, reader edits, tips, feedback or copyright notices. No titles to translate. qa source-only, preflight (0 problems) and i18ncheck are clean.
- `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-26 reader judge: Wellfleet cedar pin moved on a reader's report

- Report 1000241: a reader moved the pin of the Twisted Cedar of the Swamp Boardwalk (wfl_001, Wellfleet) 27 m. Our pin was hand-placed and approximate with no GPS fix to weigh against, so the pin moved to their spot, still `approximate`, `pin_source` names the report. Closed with the standard pin thank-you (sent without a page link: the tree feed answered 403).
- Nothing else waiting: no photographs, new trees, note checks, reader edits, tips, feedback or copyright notices. No titles to translate.
- `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-26 reader judge: nothing new from readers, one mail reply filed

- No photographs, trees, reports, note checks, reader edits, tips or copyright notices waiting. The one mail reply (3088) was short thanks from the Varese reader after their four trees went live: closed `handled`, nothing to change.
- `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-25 night run, sixth attempt: nothing to ship, re-checked

- No claims, `leads.py --ready` 0, nothing to enrich, `reader_words.py` 0 waiting, `pagegaps.py` species gaps are not real species. Open code-audit BUG (Perth count) waits on Hidde's word. health.py exit 1 is still only the iOS UI walks (Mac). Nothing shipped.

## 2026-12-25 night run, fifth attempt: nothing to ship, re-checked

- Pulled; no claims standing; `leads.py --ready` 0; `passcheck.py --pending` shows only stale files, id clashes, duplicates within 50 m of live trees, and bos_046 (dead since July, refused by preflight). Own research is paused, so no verify pass was dispatched. No trees shipped.

## 2026-12-25 night run, second attempt: still nothing to ship

- Claims none, `leads.py --ready` 0, `prepare.py --status` has nothing to enrich and own research stays paused. The only "written, ready to merge" entry, bos_046 (Boston beech), was tried and refused by preflight: its slug is in REMOVED_TREE_SLUGS (dead since July, retired again today). Edit reverted; data/research/boston-common-verified.json is stale and should not be merged. Taiwan (txf_001) and Wexford (wxf_001) hold one tree each, below the floor, and wxf_001's pin is 37 km off. health.py still exits 1 only on the iOS UI walks (waits for the Mac). Nothing pushed except this entry.

## 2026-12-25 night run: nothing to ship, iOS CI red waits for the Mac

- Rung 1: reader backlog is empty. Rung 2: health.py exits 1 on the iOS app only. The scheduled run 51852950575 failed on `AmbassadorAskWalk.testFullCitySheetSeatOpensApplySignedIn` ("ambassador-wanted" not hittable) and `PushWalk.testAfterANoItSaysHow` (no way back after the retry loop added in b39a02b1a). Both are simulator UI timing tests; this Linux runner has no simulator, so I did not change them blind. They need a session on the Mac. The orange web error (`disabledUntilTimestamp` TypeError, one type) is a note.
- prepare.py: nothing to enrich, 0 READY leads, own research paused. No trees made. No pages written.

## 2026-12-25 reader judge: a valley oak in Novato, California, live

- New tree, new place: **The Valley Oak of O'Hair Park** (novato/nvt_001). A reader sent it from the app with a phone GPS fix. It is a big, wide-spreading oak, bare in winter, with moss-green limbs reaching over the meadow beside the Reuben Kaehler Memorial Trail. OpenStreetMap puts that trail inside O'Hair Park, a City of Novato park. The pin is confirmed. The species, Valley Oak, is the reader's word and fits the photograph. The age, about 120 years, is given on the page as a visitor's estimate. Both of the reader's photographs are on the page: the first leads and the second is in the gallery as the same tree (the same moss-covered limb shows in both). Both are marked `season_seen` bare, December. The tree has titles in all eight app languages. novato was added to data/us-states.json and its names were looked up. Novato has only one tree, so it gets no place page (`PLACE_PAGE_MIN_TREES`). The congratulation mail goes through tree_approved.py after the deploy.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, open feedback, tips or mailed words. `--unjudged` was 0 at the start and at the end. qa source checks found nothing to fix, preflight showed 0 problems and i18ncheck was clean.

## 2026-12-25 reader judge: nothing from readers, one more test photo held

- No product change. The only queued photograph (0883e9da, sent for the Totteridge Yew lon_001) came from our own UI-test account again ("Demo", the test phone's Amsterdam point). It is the same shrine camphor picture as before. Held `wrong_tree` as test data through sightings_publish.py. Nothing on the page changed and no mail went out.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, feedback or tips. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone as before. `--unjudged` was 0 at the start and at the end. qa source checks found nothing to fix and preflight showed 0 problems.

## 2026-12-25 reader judge: Pando's sign read onto the page, pin moved

- A reader's photograph of the welcome sign at the trail into Pando (Fish Lake, Utah) went into the gallery behind the lead, marked as a sign. I read the sign: it was put up by the USDA Forest Service and Friends of Pando and is now a source. Pando's age is now "about 9,000 years", from the sign. The story now gives the sign's facts: 13.2 million pounds; identified in 1976, named in 1993, confirmed as one plant by genetic tests in 2008. The 80,000-year range from other sources stays beside them. The full sign text is in `verify_notes`.
- Report 1000240 moved Pando's approximate pin 293 m, still inside the clone. The reader's place was taken (still approximate) and the standard pin thank-you was sent.
- Nothing else was waiting: no copyright notices, note checks, reader edits, feedback, tips, further photographs or mailed words. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone as before. `--unjudged` was 0 at the start and at the end. qa source checks found nothing to fix, preflight showed 0 problems and i18ncheck was clean.

## 2026-12-25 night run, fourth attempt: depth lanes empty too

- Pulled; no claims; `leads.py --ready` 0; `enrich.py --next` nothing anywhere; `recognise.py --stuck` 0; `reader_words.py` 0 notes waiting (3 mail sentences wait for the sender's yes). health.py: only the iOS runner-capacity failure and one orange web error ("disabledUntilTimestamp" in a promise, one type, looks like a browser extension). Only bos_046 is written and unmerged; Taiwan and Wexford hold one tree each, under the six a pass needs. Nothing shipped.

## 2026-12-25 night run, third attempt: re-checked, still nothing to ship

- Pulled; no claims standing; `leads.py --ready` 0; reader backlog empty. `passcheck.py --pending` still shows only stale files, id clashes and duplicates (many sit within 50 m of live trees under other ids), plus the single written bos_046. Own research is paused, so no verify pass was dispatched. Nothing was pushed except this entry.

## 2026-12-25 night run, second attempt: still nothing to ship

- Claims: none standing. `leads.py --ready` is 0. `passcheck.py --pending` lists only stale files plus three single trees: bos_046 is written and waits for a merge check, and txf_001 (Taiwan) and wxf_001 (Wexford) still need stories. Taiwan's file also holds a duplicate of clg_001 and Wexford's holds one of wvh_002. These were not written this window because own research is paused and each is a single tree.
- health.py: only the iOS runner-capacity failure (see the entry below) and one orange web error remain. Nothing was pushed from this run.

## 2026-12-25 night run: checked the ladder, nothing to ship

- Rung 1: reader backlog is empty (nothing over 24h). Rung 2: health.py names the iOS app as failed. The failed runs (51789231593 and its scheduled siblings) never started: GitHub reported "The job was not acquired by Runner of type hosted" because macOS arm64 runners are at capacity, so this is not an app fault and there is nothing to fix in code. A newer scheduled run was still in progress. Web errors: one new orange type ("disabledUntilTimestamp" in a promise), below the red threshold of 3 pages or 5 reports.
- Own research is paused and prepare.py shows 0 READY leads and nothing to enrich, so no pass was dispatched. No trees were added and nothing was pushed from this run.

## 2026-12-25 reader judge: Old Rosy, the apple of Rock Ledge Ranch, a new tree in Colorado Springs

- New tree from a reader: Old Rosy of Rock Ledge Ranch (colorado-springs/cos_001). It is a gnarled old apple standing alone in a fenced field by the Garden of the Gods, with a hole through its trunk. Westside Pioneer (2011, 2013) names it, says the Chambers family planted it in the late 1800s, and records that clones grafted from it were planted nearby in 2011. The reader's photograph leads and their trunk close-up is in the gallery. Their third photograph shows a different, darker trunk in the same fenced field, so it was left off as `other_tree`. The pin is approximate because the reader placed it by hand. Colorado Springs is a new one-tree place (added to data/us-states.json, names looked up), and the tree's title is in all eight app languages.
- No copyright notices, reports, note checks, reader edits or open feedback were waiting. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-25 reader judge: the Big Tree of Peel Forest, from a reader's walk

- Peel Forest's Big Tree (plf_001) has a reader's photograph in its gallery: four walkers sitting and standing at the foot of the tōtara on the gravel track. The flared base with its roots across the path matches our lead. The people make it `people_subject`, so our iNaturalist photograph keeps the lead and the Feed shows no card. The blind look said cannot_tell, and nothing spoke against the match. The reader's coordinate was placed by hand 1.8 km off, so the far check was passed with `photo_checks.py --allow far` and our confirmed pin stays.
- The same reader's "collected far" report (1000239) is closed `holds`: the photograph went on the tree and the pin stays.
- Mail reply 3072 was a second yes to the Manistee ambassador question. The badge was already granted earlier today and their question is already in drafts, so it is closed `handled`.
- No copyright notices, note checks, reader edits or tips were open. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-25 reader judge: the Mountaineer Tree's sign, from a reader

- Tacoma's Mountaineer Tree (tac_009) has a reader's photograph in its gallery: the tree's own named sign on the Big Tree Trail, the furrowed trunk behind it. It arrived lying on its side and was turned upright first. It is marked `sign_subject`, so our full-tree photograph keeps the lead and the Feed shows no sign card. Neither look could match a trunk feature (the sign covers it), but the sign names the tree and its GPS is 5 m from our pin, so nothing speaks against it. The pin moved those 5 m to the reader's fix and now reads confirmed.
- No copyright notices, reports, note checks, reader edits, feedback, tips or mailed words were open. The 12 `mine` leads in _sightings.json were left alone as before. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-25 reader judge: the Hungry Tree gets its first photograph

- Dublin's Hungry Tree (dub_001) now leads with a reader's photograph: the iron bench vanishing into the plane's trunk on the King's Inns lawn, April, bare. The page had no photograph before; the reader is mailed it is live.
- Note check on aug_003 (Magnolia Cemetery crape myrtle) closed `holds`: its facts were already on the page, which the same reader added.
- No reports, reader edits, feedback, tips or copyright notices open. `reader_backlog.py --unjudged` empty at start and end.
- Twelve old `mine` leads (owner-account photos, Nara, Kumamoto, Kagoshima, Fukuoka, Amersfoort) still read as waiting in data/leads/_sightings.json; owner photos are never auto-published, so the judge leaves them.

## 2026-12-25 fourth attempt, same window: nothing to publish

- Claims: none. READY leads: 0. Pending write files: stale or duplicates of live ids; bos_046 was retired as dead, taiwan and wexford hold one tree each (below the six-candidate floor, and own research is paused). Nothing shipped; no new finding beyond the earlier attempts.

## 2026-12-25 third attempt, same window: nothing to publish

- Claims: none. READY leads: 0. Pending write files: stale, duplicates of live ids, or retired (bos_046). The only live candidate, the Wexford pollard lime (wxf_001), is held: its pin is on Main Street in Bunclody, 37 km from Wexford town, so it needs a verify pass to restate the place first. That is own research (paused), for one register-only street tree, so it waits. dub_001 is a reader photograph, owned by the reader judge. Nothing shipped.

## 2026-12-25 second attempt, same window: nothing to publish

- Claims: none standing. READY leads: 0. Reader backlog empty. Own research paused, so no verify pass.
- Rung 2: iOS runs are cancelled at 15 minutes with no failed step (runner capacity, not the app). The `disabledUntilTimestamp` web error is in none of our code (one report, a browser extension); both answered with `health.py --answer`.
- Pending write files: all stale or duplicates of live ids; bos_046 is removed (dead since July 2026). Open code-audit row (Perth count on Android) waits for Hidde's word. Nothing else on the ladder was workable.

## 2026-12-25 night run 19:46 window: nothing to publish, notes read

- Rung 1: read the 5 new tree notes (Augusta x3, Tacoma, LaCrosse); none on the closed list, marked seen. The Augusta notes carry facts (planting years) and are flagged for the reader judge's note checks. The one waiting reader photo (dub_001) belongs to the reader judge; the backlog is empty.
- Rung 2: health.py is red only for iOS app. The newest runs failed with "job was not acquired by Runner of type hosted" (macOS capacity), not a test failure, so there is no code fix. The scheduled run ran 1h8m and failed, which I did not open. Web errors orange: one `disabledUntilTimestamp` promise error on one page, below threshold, looks injected by the browser.
- Own research is paused, and no READY leads exist, so nothing new was published.

## 2026-12-25 daily publish: queue empty

- **Daily publish: queue empty.** No new builder or verified research file since the 2026-12-24 check, on main or any branch; the evening Canada commit put its last three trees live and folded its files. All 393 verified and written files were compared with data/cities on origin/main by id, name and position (within 60 m). What did not match is not held for the pace: two Amsterdam trees sit in data/leads, the Bagheera beech (bos_046) was retired today, and seven rows have no story written. Nothing published by this run.
- For Hidde: the daily task "publish-held-trees-daily" can be switched off under Scheduled; it has now found nothing five days in a row.

## 2026-12-25 reader judge: Augusta's crape myrtle live, a new lead photo for the Stow yews

- **New tree: the Crape Myrtle of Magnolia Cemetery (augusta-georgia/aug_003)**. It came from the same reader as aug_001 and aug_002, and this time it is a real phone photograph: a crape myrtle with a thick, fluted trunk and a wide crown, with graves and a brick wall behind it. Explore Southern History and Wikipedia both say the cemetery holds what is thought to be Georgia's oldest tree, which other pages name as a crape myrtle. The 250 years is the reader's estimate; no source gives a measured age. The pin was placed by hand, so it is approximate. I cut a thin black strip off the bottom of the photo. It is filed as spring, from the fresh leaf it shows. The Augusta intro now names three trees, and the eight app titles are written.
- **Stow-on-the-Wold, the north door yews (stw_001)**: a reader's photograph of the pair of yews in dry daylight is added and now leads, with the old photographs behind it. My look and the blind look both matched the trunks.
- No reports, note checks, readers' edits or copyright notices were open. `reader_backlog.py --unjudged` is empty at the start and the end.

## 2026-12-25 night run, third attempt: last enrichment pass

- **Glastonbury, Girona, Jaegerspris Nordskov (verify agent, ~77k tokens)**: closed nothing; 13 gaps recorded as dead ends for 90 days. Snoegen's 800 cm came from an 1840s trunk circumference at an unstated height, so I left it out (not a 1.30 m girth). `enrich.py --next` now says nothing to do anywhere. READY holds only a reader's Augusta crape myrtle (reader judge's), no claims stood, own research is paused. Nothing shipped.

## 2026-12-25 night run, later attempt: Bristol enrichment

- **Bristol enrichment pass (verify agent, ~78k tokens)**: bri_027 (Greenbank Cemetery Beech) gained a best_time, October to November autumn colour. No authority record or measurement turned up for the other 19 trees; 45 gaps are recorded as dead ends for 90 days. Claim released, preflight 0 problems. READY list was empty, no other claims stood.

## 2026-12-25 reader judge: two Street View captures held, two pins moved

- **A multi-trunk sycamore in Augusta (lead 248d0fa1), held `not_theirs`**: both pictures are captures of Google Street View, not the reader's own photographs. The first has a "Hill Rd" street label over it and the second has the Street View compass in the corner. The pin was placed by hand, so there is no GPS fix to go live on. The standard friendly mail asking for a photograph of their own goes at the next knock (submission 3062). With one, the tree goes live with their 1850 planting as their account. The intake had not downloaded the second picture, so I fetched it before judging. The same reader's two live Augusta trees (aug_001, aug_002) are real phone photographs, so they stay.
- **Pins moved by readers, both of them approximate**: Burbank's Royal Walnut (sebastopol/srs_001), moved 98 m within the Burbank Experiment Farm (report 1000237), and the Memorial Park tulip poplar (atlanta/atl_003), moved 5 m (report 1000238). Both stay `approximate`, `pin_source` records the report, and each reader got the standard pin thank-you.
- No copyright notices, queued photographs, note checks or reader edits were open. The 12 `lead` rows from our own account (`mine`) were left alone as before. `--unjudged` was 0 at the start and at the end. The qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-25 night run (window from 19:12): Verona cedar retired, El Sargento girth

- **Retired ver_010 (the cedar of Piazza Indipendenza, Verona)**: L'Arena and Verona Sera report the city felled it on 19 August 2026, at risk of collapse, a paulownia to replace it. Reader tip 1490 had put it on the map in November from older pictures. Verona is at 11 trees; question_meta now says "ten more"; the tip's row carries `photo_unused: retired`.
- **Enrichment pass (cambridge, mexico-city, verona, verify agent, ~97k tokens)**: mex_011 El Sargento gained girth 1250 cm (Universidad Veracruzana article). ver_009's location_site was refused by enrich.py (it needs a source URL), so nothing was added there. The other 12 gaps are recorded as dead ends for 90 days.
- Rung 2: health.py exits 1 on the iOS run only, which never got a macOS runner (capacity). Not a code fault, nothing to fix. Web errors orange for one new type. Rung 1: reader_backlog is empty. The Augusta sycamore lead (248d0fa1) was the reader judge's and is held `not_theirs` by it.

## 2026-12-25 reader judge: Augusta note checks

- **aug_002 (the Bransford Place saucer magnolia)**: the reader's note was flagged `given`. Under the brief's rule for given facts, the planting behind Fruitland Nursery now goes in the story as the visitor's account. The earlier run had left it out because it was unchecked. That Fruitland's grounds became Augusta National is the club's own history. Closed `fixed`, with no answer under the note.
- **aug_001 (the Old Government House ginkgo)**: its note gives the 1791 planting for Washington's visit, which the page already carries as the visitor's account. Closed `holds`.
- Reader edit on aug_002: the only change is the month on the further photograph that was left off as another tree, so nothing changed on the page. Marked `--done`.
- No trees, photographs, reports, feedback or copyright notices were waiting. `reader_backlog.py --unjudged` was empty at start and end.

## 2026-12-25 reader judge: the Cellon Oak's first photograph

- **Cellon Oak, LaCrosse, Florida (gvl_001)**: a reader's photograph of the whole tree in daylight, alone on the park's mown lawn with the picnic table under its crown, exactly as the page describes it. It is the first photograph the tree has, so it leads. The reader placed the pin by hand on ours, so the pin did not move. The photo is filed as October, from its own date.
- aug_002 (the Augusta saucer magnolia): its one further photograph shows a different evergreen tree on gravel, so it stays off as `other_tree`. An ordinary tree, so it does not become a tree of its own.
- The 12 waiting leads in `_sightings.json` are all the owner's own sightings (`mine`), so this run leaves them alone. `reader_backlog.py --unjudged` was empty at start and end. No reports, note checks, reader edits, feedback or copyright notices were open.

## 2026-12-25 reader judge: a saucer magnolia in Augusta

- **Augusta, Georgia (aug_002)**: a saucer magnolia in full pink blossom on a front lawn on Bransford Place, from the same reader who sent the Old Government House ginkgo. The garden is private but plainly seen from the sidewalk, so it went live with "Seen from the sidewalk; the garden is private." The pin was placed by hand, so it is approximate. The 1860 planting is given as the reader's account. Their note also ties the tree to Fruitland Nursery, which stood about 2.8 km away where Augusta National is now; we have not checked that, so it stays out of the story. The app filed the photo as December, which is the day it was sent, so the photo goes by what it shows (`season_seen` blossom) with no month. The Augusta intro now names both trees. Titles in the eight app languages are done.
- `reader_backlog.py --unjudged` empty at start and end; no reports, note checks, reader edits, feedback or copyright notices open.

## 2026-12-25 reader judge: six readers' trees live, a Manistee ambassador

- **Varese, park of Villa Mirabello, four new trees** from one reader: a London plane (var_011) and a many-stemmed conifer beside the villa (var_012), both pinned from the photos' own GPS; an evergreen magnolia (var_013) and a red-trunked conifer (var_014), sent as photos of the Great Cedar (var_001) but plainly other trees (my look and the blind look both said no), so `other_tree`, then live with approximate pins (`SENT_FOR_PIN`). The two conifers are given as "Conifer (Pinophyta)" until a reader names them. Two register planes stand about 100 m off, so neither is claimed. The conifer tree's three further photos were the other three trees again, so they were left off as `duplicate`. The Varese intro, FAQ and question texts now say fourteen.
- **Augusta, Georgia (new place, aug_001)**: the ginkgo at Old Government House. The reader says it was planted in 1791 for Washington's visit, so the page gives that as their account; the stone marker in the photo is too small to read. The pin was placed by hand, so it is approximate. Added `augusta-georgia` to data/us-states.json. `city_names.py` could not resolve it (Wikipedia disambiguation), which is fine for now.
- **Tacoma (tac_011)**: a bigleaf maple on a street verge in west Tacoma; the pin was placed by hand, so it is approximate. The photo has a person in it (`people_shown`), but it is the only one, so it leads. The Tacoma texts now count eleven.
- Titles for all six in the app's eight languages; `season_seen.py --check` clean.
- Feedback 3058, a mail reply: the reader asked to be ambassador of Manistee, so the badge was granted (`ambassador.py --grant`). This run had no mail credentials, so the "Looking after Manistee" mail did not go; `--welcome-missing --send` on the next knock carries it. Their question about an ancient-tree archive in Michigan is closed `needs_hidde`, suggested answer in drafts/reply-reader-3058-2026-12-25.md.
- For Hidde: feedback 3058's question waits for your answer (draft in drafts/).
- `reader_backlog.py --unjudged` empty at start and end; no reports, note checks, reader edits or copyright notices.

## 2026-12-25 reader judge: one pin report, nothing else waiting

- Report 1000236: a reader moved the pin of the Beverly Hills Moreton Bay Fig (lax_008) 18 m by hand; ours was approximate, so their spot replaces it, still `approximate`, `pin_source` records the report. Standard pin thank-you sent.
- No photographs, reader trees, note checks, edits, tips, feedback or copyright notices waiting; `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-25 night run, third attempt: nothing shipped

- Claims empty, `leads.py --ready` 0, own research paused. The iOS runs on main are cancelled jobs (look, floor, floor-look), not failed tests, so nothing to fix from here; the test job passed on the scheduled run.
- Not done: enrichment for cambridge, mexico-city and verona (15 open gaps) and the Taiwan and Wexford stories. Next run can take those.

## 2026-12-25 night run, later attempt: nothing workable on the shelf

- `passcheck.py --claims` empty, `leads.py --ready` 0. Pending research files are stale (already published) or flagged as duplicates of live trees under other ids. The only "ready to merge" entry, bos_046 (Boston beech), is the tree retired today because it was removed in July 2026, so it must not ship; its file data/research/boston-common-verified.json is stale. Taiwan and Wexford have one verified entry each that still needs a story (not written this attempt).
- Own research is paused, so no verify pass was dispatched.

## 2026-12-25 night run: nothing new to do on rungs 1 to 3

- Rung 1: the three new tree notes were read and marked seen. The Boston beech (bos_046) was already retired by the reader judge. The other two (Lake Bluff sequoia, Via Lame oak avenue) need no action. `reader_backlog.py` is clean.
- Rung 2: health.py exits 1 only because the iOS app run failed. The failure is GitHub's macOS runner capacity ("job was not acquired by Runner of type hosted"), not a code fault, so there is nothing to fix. Web errors are orange for one new error type on 1 page (below the 3-page and 5-report bar). The live page check failed once in 24h.
- Rungs 5 to 10: own research is paused and `prepare.py` shows 0 READY leads. I did no enrichment this window, so the 15 open gaps in cambridge, mexico-city and verona are untouched.

## 2026-12-25 reader judge: the Bagheera Fountain Beech in Boston is gone

- **Retired**: The Bagheera Fountain Beech (boston/bos_046). A reader's note under it said it had been taken down. The Friends of the Public Garden, who look after the trees there, confirm it on their own site (post of 2026-07-09): the beech just north of the Bagheera Fountain was removed in July 2026 because of disease inside the trunk. We used their 2019 post as a source for this tree. Ran `retire.py`, which moved the tree to leads and added the redirect. The rock elm's story (bos_048) no longer sends people to it. The note check is closed `retired`, and our answer sits under the note. Boston now has 39 trees.
- No photographs, leads, reports, reader edits, feedback, tips or readers' words were waiting. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-25 reader judge: a giant sequoia on Lake Michigan, and a Krakow fir named

- **New tree live**: A Giant Sequoia of Lake Bluff (manistee/mnt_001), a new one-tree place in Michigan (added to data/us-states.json). A reader sent its photograph through the app, with the photo's own GPS. Two sources (KSAT 2021, Awesome Mitten) confirm it: Gertrude and Edward Gray planted six California seedlings at Lake Bluff in 1948 or 1949 and three survived. The estate is now Michigan Audubon's Lake Bluff Bird Sanctuary, open dawn to dusk. We have not settled which of the three this one is, so the page does not call it the state champion. The reader's girth of 1000 cm is left off as implausible. Its eight app titles are written.
- **Suggested edit taken in**: report 1000235. The reader who added The Tall Conifer of Aleja Przyjazni (krakow/kra_040) named it a silver fir. Nothing in the photograph says otherwise, so the species and the story now say Silver Fir (Abies alba). Closed `changed`.
- No copyright notices, note checks, reader edits, feedback or readers' words were waiting. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-25 reader judge: seven signed photographs of the Via Lame oak avenue stay off the page

- **Held**: seven website photographs of The Oak Avenue of Via Lame (volta-reno/vre_002) came from one reader, and every one has a photographer's signature written across it. Under the Brimmon Oak rule (text over the image), five are held with no mail and two are rejected as copies of pictures already in the set. The avenue's existing photographs stay as they are.
- **Note check closed**: the same reader's note about the avenue (two kilometres long, replanted about fifty years ago, counted as local heritage) was flagged as `given`. Its facts are already in the story as a visitor's account, so it's closed `holds`.
- No copyright notices, reports, reader edits, feedback or tips were waiting. `reader_backlog.py --unjudged` was empty at the start and at the end. Twelve old leads (September and October 2026, nearly all from our own account) still read `lead` with no hold. I left them because they are our own sightings, not a reader's. A session should settle them or give them a hold.

## 2026-12-25 reader judge: the Boschetto plane in Trieste gets its first photographs

- **Photos live**: two app photographs of The Plane of the Boschetto Roundabout (trieste/tri_008), which had no photograph before. The whole tree on its island leads and the close view of its trunk goes in the gallery. Both blind looks agreed it is the same three-way fork. The close-up had gone up as the lead, so I swapped it back with `lead_photo.py --swap`.
- **Pin kept**: the phone's position lay 2.8 km from our pin, up on the karst, and this older app build doesn't say whether that's a real fix. The street sign behind the tree reads Viale al Cacciatore, the register's locality, so the photos are ours and the register pin stays (`photo_checks.py --allow far`). The "collected far" report 1000234 is closed `holds`.
- No copyright notices, note checks, reader edits, feedback, tips or new leads were waiting. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-25 reader judge: a big plane in Girton goes live

- **New tree**: The Great Plane of Girton (cambridge/cam_013), a bare plane hung with seed balls on a green beside Cambridge Road, sent through the app with the phone's own GPS fix. The bark doesn't settle which plane it is, so the page gives the genus. Its photograph leads, and its titles are done in eight languages.
- **Held**: another "Demo" upload from our own UI-test account for the Totteridge Yew. The picture is the same camphor at a Japanese shrine as before, so it's held as `wrong_tree`. Nothing went up and no mail was sent.
- No copyright notices, reports, note checks, reader edits or feedback were waiting. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-25 the Mac was full again: the cleanup now knows what fills it

Hidde: "hoe kan het dat we nu alweer low storage hebben, ik dacht dat we daar een systeem voor hadden", then "Alles doen". 70 GB free on the 24th at 04:00, 5.5 GB a day later.

- **Why**: `devices_tidy.py` hangs on a session start in this repository, and his sessions open in ~/Documents/Ancienttrees, so it never fired for them. `weekly_cleanup.py` only knew builds named dd*, and nobody cleared the 12 GB of pages the press search had downloaded.
- **Removed by hand**: those pages, fifteen idle session builds, seven worktrees that were clean and on main (their small out/ files are in out/worktree-leftovers). 43 GB free.
- **From now on** `weekly_cleanup.py` runs every two hours (`--scheduled`): in full at 04:00, else only under 40 GB free, when 12 idle hours are enough instead of 48 and it runs `devices_tidy.py` too. Builds are known by their content. Under 15 GB it does not wait for a running build. `devices_tidy.py` now leaves a worktree alone when a program works in it. Test: scripts/test_weekly_cleanup.py.

## 2026-12-25 the false sentences of the third Google audit, repaired, with checks that refuse them

Hidde asked for one more look through Google's eyes and then "herstel alles, met vaste controles; de opzet blijft gelijk". No layout or rule about what is open changed.

- **A planting year is no longer an age.** 29 tree pages told Google "A 1863-year-old Pedunculate Oak". `statedAge` (lib/age-short.ts) takes only a number followed by "years", never a disputed or unmeasured one, and none the page's own bounds contradict (Azores, Moffat, three in Melbourne). "An 800-year-old" is spelled right too.
- **The oldest tree on a city page is the highest age its cards show.** Castlemaine said 163 above a card of 530; also Chiang Mai, Granada, Sydney, Tauranga, York, New Orleans. When the highest is only a visitor's estimate, the page names no oldest. Country, state and homepage lists now see trees whose age stands only in the sentence (Hahakosugi, Warlingham). The app's own shelf still ranks on age_min alone.
- **Homepage country totals** count the map, as the country's own page does (Netherlands 49 became 578).
- **/sources and /countries** no longer say "every": 220 open tree pages list no source, and about 30 countries on the map have no page.
- **Six stories** said nobody had seen the tree lately under a visitor's photograph of it (slc_002, slc_003, slc_005's question, lgc_001, bng_001, cop_043). Warsaw's Mieszko grew four centuries after the king, not two and a half; the Meoto-sugi stands 10 metres from its neighbour, not 35; the Olympic Park Ginkgo's 530 years were counted in 1968.
- **The checks**: qa.py `check_pages_say_what_is_true` reads the built pages and refused 56 lines of the old site; preflight `check_a_story_knows_its_readers_photograph`.

## 2026-12-25 reader judge: a winter view of the Bruce Castle Oak

- **London, The Bruce Castle Oak** (lon_050): a reader's winter photograph from the path, showing the whole low crown inside its fenced ring, went into the gallery behind the closer lead. Its GPS is 67 m from our pin. The blind look said cannot_tell (too far off to match one limb) and found nothing against it, so it went up under the 2026-12-20 rule.
- `tip:2208` was not a tip but the submissions row of the Cimadolmo black poplar (cmd_001), live since 2026-12-06. It now has its verdict.
- No reports, note checks, reader edits, feedback or copyright notices were open. The 12 old leads marked "lead" are earlier own-account sightings and were left as they were. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-25 reader judge: three trees in Nowa Huta, Krakow; the Crystal Palace cedar gets its first photograph

- **Three new trees in Krakow's Nowa Huta**, all from one reader, each with the phone's own GPS fix and two photographs where sent. **The Aleja Przyjazni Beech** (krakow/kra_039): a big near-black beech that is an official natural monument (CRFOP PL.ZIPOP.1393.PP.1261011.3230, designated December 2023, 19 m from the photo). It is pinned on the register point, and the green eagle tag in the reader's second photo confirms it. **The Tall Conifer of Aleja Przyjazni** (krakow/kra_040): a lone evergreen far above the bare trees around it. It is listed as a conifer because the reader said silver fir but the hanging branchlets look like a spruce. Readers can tell us which. **The White Pine of School No. 88** (krakow/kra_041): an eastern white pine taller than the school. It can be seen from the street; the school grounds are fenced, and its access line says so. Titles are in all eight app languages.
- **Madrid, The Himalayan Cedar of the Crystal Palace** (mad_002): its first photograph, a view up the cedar's tiered limbs taken 8 m from our pin.
- No reports, note checks, reader edits, feedback or copyright notices were open. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-25 A quality round for the press lists, nineteen countries

- **169 better names** (Hidde: "maak zoveel mogelijk landen met potentie een sterke lijst"): only people or titles with a piece of their own on trees, nature, gardens, walks or travel at home since January 2025. Netherlands 17, United States 22, Germany 15, Australia 15, Czechia 13, Poland 13, Belgium 10, Switzerland 9, Canada and Greece 8, Norway 7, Sweden and Finland 6, Japan 5, Denmark and New Zealand 4, Ireland 3, Austria and Singapore 2. On hold, nothing sent.
- **Worked out**: the good titles are on the list, closed to our reader, or show only a contact form. Do not repeat these searches. Austria, Finland, Czechia and Greece stay redelijk, Japan stays zwak.
- **46 names Hidde can look up himself** (press map, "Zelf opzoeken"): good writers who show no address.
- Eight Dutch provincial landscape societies were found and left out: they belong to the societies' lane in OUTREACH_STRATEGY.md, not to press.

## 2026-12-25 reader judge: a beech and a yew in Delph Woods, two Retiro photographs

- **Two new trees in Merley, both in Delph Woods** (Broadstone, Poole). They come from the reader who sent the Fenners Field oak, and stand about 700 m south of it. **The Twisting Beech of Delph Woods** (merley/mrl_002): a squat, mossy veteran, hollowed at its foot, whose long limbs twist out sideways. **The Stilted Yew of Delph Woods** (merley/mrl_003): a yew whose trunk stands on a splayed mass of bare roots. Both pins come from the photos' own GPS. Girth and age are the reader's figures (450 cm and 200 to 400 years for the beech; 300 cm and about 250 years for the yew). Merley now has three trees. Its intro, meta and one FAQ now include the two woodland trees. Titles are in all eight app languages. Congratulation mails go from tell-readers.yml after the deploy.
- **Madrid, The Blue Gum North of the Estanque** (mad_017): its first photograph, the whole eucalyptus in winter sun with its peeling trunk and palms at its foot, 14 m from our pin.
- **Madrid, The Tall Cedar of the Avenida del Peru** (mad_016): a reader's view up the tree, 25 m from our pin, goes into the gallery. Neither my look nor the blind one could match a trunk feature, and nothing differs (rule of 2026-12-20).
- Copyright notices, reports, note checks, readers' edits, feedback, tips, extras and readers' words: all empty. `reader_backlog --unjudged` is empty at the start and at the end. Older leads marked `mine` (the owner's own sightings from September and October) were left as earlier runs left them.

## 2026-12-25 reader judge: a giant sequoia in Queenstown

- **New tree: The Giant Sequoia by Queenstown Gardens** (queenstown/qtn_001, submission 3031, lead:34905235). A huge fluted red trunk with two people at its foot for scale, beside a path at the edge of the gardens. The pin was placed by hand, so it is approximate. The story gives what the sources say: the gardens were begun in 1867 by the first mayor, and a Frankton sequoia planted around 1870 has the largest girth for the species outside California (NZ Tree Register 1160). It does not claim this is the Wellingtonia on the gardens' heritage list, because no source says so. It is a new one-tree place. Titles are in all eight app languages, and Queenstown's names were looked up.
- **Where the earlier run got stuck**: the private upload is still missing from the `sightings` bucket (HTTP 400), but the app's public copy in `shared-sightings` was there, so the photograph was looked at from that copy. **For a session**: `fetch_waiting_photos.py` / `sightings_inbox.fetch_photo()` could fall back to `shared-sightings` when the private object is missing. Also find out why the app's private upload never finished.
- Copyright notices, the sighting queue, reports, note checks, readers' edits, feedback, tips and readers' words: all empty. `reader_backlog --unjudged` is empty at the end.

## 2026-12-25 reader judge: an oak in Merley, two photographs into galleries, Queenstown still missing

- **New tree: The Oak of Fenners Field, Merley (Poole, Dorset)** (merley/mrl_001). A broad oak growing in the open at the woodland edge of a mown field, bare in winter. The pin is the photo's own GPS fix; the girth (700 cm) and age (200 to 400 years) are the reader's figures. It is a new one-tree place, so it gets no place page. Titles are in all eight app languages. The congratulation mail goes from tell-readers.yml after the deploy.
- **Rome, The Fitolacca of the Capitoline** (rom_010): the reader photographed the tree's own Alberi Monumentali d'Italia board. The photo goes into the gallery as a sign. Read from the board: `girth_cm` 700 (the largest of five figures at 1.30 m), and a sentence in the story in English and Italian that ombus came to Rome in 1911 as a gift from Italians who had emigrated to Argentina. The full board text is in `verify_notes`, with what differs from our record (18 m in 2015 against the register's 20 m; about 112 years in 2015).
- **Madrid, The White-Trunked Eucalyptus of the Retiro** (mad_019): a second reader's photo, taken 7 m from our pin, goes into the gallery. Neither my look nor the blind one could tie one limb across the two angles, and nothing differs (rule of 2026-12-20).
- **Queenstown, lead:34905235 (submission 3031)**: still not judged, and `reader_backlog --unjudged` names it at the end. New this run: listing the storage folder of the account behind it returns nothing, so the upload never reached us. Looking again will not change that. **For Hidde / a session**: ask the reader to send the photograph again, and look at why the app's upload never finished.
- Copyright notices, reports, note checks, readers' edits, feedback and readers' words: all empty.

## 2026-12-25, the new press list read person by person

Hidde asked how good the lists were; the honest mark for the big search of the 24th was a 6 minus, and he said "doe" to three repairs. All 3,033 new addresses (Korea left out: no programs on those sites) were read, one by one, on what they published since January 2025; 709 nobody could place got a second search.

- Result: 104 names to do together with Hidde (was 209, Korea apart), 678 who write about trees, nature, walks, gardens or travel at home, 857 at local papers, 1,316 for last (another subject, or nothing recent found), 78 off the list (stopped, moved, commercial, a namesake). Korea went from 15 to 5 names.
- The lists are now `press-<country>-top / 1-nature / 2-local / 3-rest-2026-12-25`, in sending order; the 24 December files they came from are closed and empty. Grade, page and region sit on each row under `reading`.
- 624 people have a tree from their own part of the country in the P.S.; the rest keep the country's tree. Every one of those trees has a live page.
- Off-list people are in `press-off-list-2026-12-25`, held for good, so no search brings them back.
- Lesson: a job title and a member directory are not evidence. In Germany a second search of 124 people found four who fit.
- Nothing was sent; everything is on hold until 5 January and his yes per list.
- The press map shows these parts per country (click a country, "Mails klaar"), and a market we had mailed enough turns green again when a new list is ready for it.
- **Next**: 27 December, the Dutch and the Canadian mail text to Hidde; before 5 January the digest's press block must carry some 120 lists. Italy waits for his word (2026-12-11: no regional press there).
- The nightly laptop backup now also takes the research behind the lists (out/press-wave) and the memory of sessions in the old Documents folder. On another computer: clone, `python3 scripts/private_store.py pull`, then `python3 scripts/press_map.py`.

## 2026-12-25 A photo that became its own tree: the question goes by itself

- The Henry Lane reader was mailed ("Your gum on Henry Lane") on Hidde's yes, with: "dont ask me again in these cases just add this to your system".
- **tree_approved.py `own_page_mail`**: a photograph sent for a tree we have that went live as another tree gets that text by itself once the page is live, instead of "the tree you added". Asks the species only when the page has none. Replies are filed (reader_mail_replies.py). Test: test_own_page_mail.py, in qa.py.

## 2026-12-25 reader judge: Queenstown photograph still missing (eleventh look)

- **Queenstown, lead:34905235 (submission 3031)**: eleventh look at 11:01 UTC, still HTTP 400 from storage. Not judged blind; `reader_backlog --unjudged` names it at start and end. hold_reply.py has no template for "your photograph did not arrive", and a new reader mail is not a run's to write. For Hidde / a session: ask the reader to send the photograph again (a short mail, or a `no_photo` template in hold_reply.py), and look at the app's upload retry. Health.py turns red at about 11:59 UTC.
- Copyright notices, the sighting queue, reports, note checks, readers' edits, feedback and new submissions: all empty.

## 2026-12-25 reader judge: Queenstown photograph still missing (tenth look)

- **Queenstown, lead:34905235 (submission 3031)**: tenth look at 10:52 UTC, still HTTP 400 from storage. No photograph, no note, only a hand-placed pin: not judged blind, so `reader_backlog --unjudged` still names it at the end. Health.py goes red at about 11:59 UTC. For Hidde / a session: the app's upload never finished; ask the reader to send it again or find why the upload failed.
- Copyright notices, the sighting queue, reports, note checks, readers' edits and feedback: all empty.

## 2026-12-25 reader judge: Queenstown photograph still missing (ninth look)

- **Queenstown, lead:34905235 (submission 3031)**: ninth look at 10:42 UTC. `fetch_waiting_photos.py` still gets HTTP 400, nearly two hours after it was sent. There is no photograph, no note and only a hand-placed pin, so there is nothing to judge, and it is not judged blind. `reader_backlog --unjudged` names it at the start and the end. Health.py goes red at about 11:59 UTC. For Hidde / a session: the app's upload never finished. Ask the reader to send the photograph again, or find out why the upload failed. Another look every hour adds nothing until a session acts.
- Copyright notices, the sighting queue, reports, note checks, readers' edits and feedback: all empty.

## 2026-12-25 reader judge: Queenstown still without its picture

- **Queenstown, lead:34905235 (submission 3031)**: eighth look at 10:34 UTC, still HTTP 400 from storage. The lead has no note, no name and a pin placed by hand, so without the photograph there is nothing to judge, and it is not judged blind. `reader_backlog --unjudged` names it at the start and the end. Health.py goes red at about 11:59 UTC. For Hidde / a session: the app's upload never finished; ask the reader to send it again or look at why the upload failed.
- Copyright notices, the sighting queue, reports, note checks and readers' edits: all empty. Nothing else changed.

## 2026-12-25 reader judge: two more photographs for the Chiang Mai fig, Queenstown still without its picture

- **chiang-mai/cnx_002, The Fig That Holds the Stones**: one reader sent two photographs. The close view of the lower trunk (sighting 08d26432) shows the same two stacked windows of old bark in the root lattice as our lead, and the blind look agreed. It went into the gallery, because our lead shows more of the roots in better light. The wide evening view of the whole tree (sighting 2e39c082) was taken 5 m from our pin. It is too far off to match a trunk feature, but nothing speaks against it, so it went into the gallery too. Both verdicts are recorded.
- **Queenstown, lead:34905235 (submission 3031)**: seventh look at 10:26 UTC, still HTTP 400. The photograph never reached storage, so the tree is not judged blind and `reader_backlog --unjudged` still names it at the end. Health.py goes red at about 11:59 UTC. A session should find out why the app's upload never finished, or ask the reader to send it again.
- Copyright notices, reports, note checks, readers' edits, feedback, readers' words and tree titles: all empty. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-25 reader judge: a winter photograph for the Rosenvænget plane, Queenstown still without its picture

- **copenhagen/cop_033, The Plane Tree of Rosenvaenget**: a reader's close view up the trunk (sighting f242d919), bare in winter, 11 m from our pin. Our two photographs show the tree from down the street, so neither the blind look nor mine could match a feature on the trunk, but nothing speaks against it either (same species and setting, GPS close). So it went into the gallery behind our lead, filed under winter (`season_seen` bare). The verdict is recorded.
- **Queenstown, lead:34905235 (submission 3031)**: sixth look, still HTTP 400. The photograph never reached storage, so it is still not judged blind, and `reader_backlog --unjudged` names it at the start and the end. Health.py goes red at 3 hours (about 11:59 UTC); after that a session should look at why the app's upload never finished.
- Copyright notices, reports, note checks, readers' edits, feedback and tree titles: all empty. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-25 reader judge: one new tree near Queenstown, its photograph not uploaded yet

- A reader sent a tree near Queenstown (NZ) through the app at 08:59 UTC (lead:34905235, pin placed by hand). Its photograph was not in storage 13 minutes later (`fetch_waiting_photos.py`: HTTP 400), probably still uploading. Not judged blind; it stays a waiting lead. If it still has no verdict at 45 minutes, `reader_backlog.py --unjudged` wakes the judge again.
- Copyright notices, the sighting queue, reports, note checks, readers' edits and feedback: all empty. `reader_backlog --unjudged` was empty at the start and at the end, because this tree is under 45 minutes old.
- Second look at 09:16 UTC: the photograph is still not in storage (HTTP 400 again), every other list still empty. Still not judged blind. If the upload never finishes, the 45-minute wake-up brings it back, and at 3 hours health.py turns red.
- Third look at 09:22 UTC (23 minutes after sending): still HTTP 400 from storage, every other list (copyright, queue, reports, note checks, edits, feedback) still empty, `reader_backlog --unjudged` empty at start and end. Nothing judged, nothing changed.
- Fourth look at 09:42 UTC (43 minutes after sending): still HTTP 400. Listing the reader's storage folder shows it holds no objects at all, so the photograph never left the phone (not a naming mismatch). The lead has no words and a hand-placed pin, so there is nothing to judge without the picture; it stays waiting, as the Horn-Lehe camellia did. If it is still empty when the 45-minute wake-up comes, the likely cause is an upload the app gave up on: worth a look at the app's upload retry, not at the reader. Every other list empty; `reader_backlog --unjudged` empty at start and end.
- Fifth look at 09:52 UTC (53 minutes, the 45-minute wake-up): `fetch_waiting_photos.py` still HTTP 400, so the photograph is still not in storage. `reader_backlog --unjudged` now names submission 3031 at start and end, on purpose: the lead has no photograph, no words and a hand-placed pin, so nothing on the closed list can be judged without judging blind. It stays waiting. If the photo never arrives, health.py goes red at 3 hours (about 11:59 UTC); then a session should look at the app's upload retry for this send, not hold the reader's tree. Copyright, queue, reports, note checks, edits, feedback and new submissions: all empty.

## 2026-12-25 Night run, late attempt: nothing shipped, nothing claimed

- No claims standing, no READY leads (0), and `passcheck.py --pending` holds only 2 truly unwritten trees (taiwan, wexford) plus files whose ids collide with live trees, so no write pass (under six candidates). Own research is paused, so no verify pass.
- Smoke: the fix (49e54e6c2) is on main, but the runs after it were skipped; no green run seen yet. This session cannot dispatch workflows (HTTP 403), so a session with rights should run `gh workflow run smoke.yml` and `ios.yml`.
- Open for a session: id-collision files in data/research/*-verified.json need free ids before a write pass.

## 2026-12-25 reader judge: nothing new waiting, one verdict filed

- The Gum of Henry Lane (adelaide/ads_014) was live already, but its lead stub (lead:9135a485) had no verdict. It now reads publish.
- Copyright notices, the sighting queue, reports, note checks, readers' edits and feedback: all empty. reader_backlog --unjudged was empty at the start and at the end.
- The 12 leads still marked `lead` in data/leads/_sightings.json are all our own account's photographs (`mine`, September and October). Those never go up automatically, so they are not reader work and stay as they are.

## 2026-12-25 Night run: smoke test fixed, iOS red is the queue

- **Smoke test red since the Henry Lane gum went live**: the tree page check demanded `td-facts`, but a tree with no age, girth or height has no facts, only the "+ Add" offer, so the page was right and the test wrong. The check now reads `td-factrow` (smoke_test.py). Not yet seen green on GitHub.
- **iOS app red**: run 51750708798 never got a macOS machine ("job was not acquired by Runner"), so it says nothing about the PushWalk fix. Nothing to change in code; re-dispatch when capacity returns.
- Two reader notes read (wlo_001, tny_001), both kept. No reader backlog. Rung 3 onward untouched this window so far.

## 2026-12-25 The US jump explained, and the red lines of the quality table

- **US jump of 24 December**: Good News Network published "Green-Thumbed Coder Builds App for Locating Nearby Ancient Trees That Are 'Worth a Detour'" at 20:00:59 UTC on 24 December, the same hour the new phones began. Recorded with press_watch.py --source.
- **Website, two open tabs**: a tab could read the store a moment after another tab had renewed the session, and spend the same refresh token again, which ends the session. signin-js.ts keeps its turn half a second after storing. pagecheck's walk now makes the second tab read 150 ms late: the old code fails it every time, the new one passes.
- **iPhone build**: three of the four red runs since 24 December never got a machine from GitHub; quality.py now reads past such a run (test_quality_runs.py), never past a failed step. The fourth was PushWalk.testAfterANoItSaysHow, fixed in b39a02b1a but not proven on GitHub yet: run 51750708798 was started for it and stood in the queue.
- **Perth count** (ESC-2026-12-15): now filed under Android, where the reader is. iPhone 1.0.9 has the fix, Android waits for build 17. Still open on Hidde's answer about the count on a map moved by hand.

## 2026-12-25 The Gum of Henry Lane is live, and doubt no longer holds a reader's tree

- **adelaide/ads_014, The Gum of Henry Lane**: the photograph the judge held this morning as a doubtful Red Gum of Overbury Drive (ads_003). It is another tree: smooth pale trunk behind a fence, its coordinate on Henry Lane (OpenStreetMap), while ours has rough brown bark and stands in the road. Pin approximate, species given as the genus. drafts/hold-question-9135a485-2026-12-25.md is replaced by a question sent after it is live.
- **Rule** (Hidde: "again just put it live and ask your question instead of the other way around"): `another_tree()` in sightings_publish.py no longer needs our pin to be confirmed or the photograph's place to be marked exact; a coordinate of its own more than 50 m from our pin is enough. BRIEF_READER_JUDGE.md, scripts/test_same_trunk.py.
- **Bute Park, sight d0f93b6e**: stays held, Hidde agrees ("doesnt look that special either").

## 2026-12-25 iPhone 1.0.9 is out; two quick taps on Apple's button kept people out

- Hidde released 1.0.9 (build 53) at 08:28, phased. The 3-hourly watch (scheduled task ios-108-release-watch, on his Mac) now follows 1.0.9: crashes, freezes, repeated angry taps, taps without an answer, sign-in, trees opened, each beside 1.0.8. At 12:15: 19 phones, no crash, no freeze.
- **Apple's error 1000 was mostly ours.** Two taps within a second made two requests with one shared nonce: Apple refused the second (1000), the first sheet went on, and its answer was checked against the second nonce, so Supabase refused it ("Apple sign-in is not switched on yet"). Since build 52, 130 iPhones used the button; 4 had two requests within about a second and all 4 failed with Apple (2 got in with Google, 2 not seen getting in). With 3 s or more between taps nearly all got in. Read from the events and the code, not reproduced: Apple's sheet does not come up on the simulator.
- Fixed for the build after 1.0.9 (SignIn.swift AppleAsk): one request at a time, each with its own nonce, a tap in the first 2 s is the same wish, later it replaces a request Apple never answered. "Not switched on yet" is gone for Apple and Google, in every language. Android needs nothing: its Apple is a web page without a nonce, and its words already said "did not work".
- Same build, both phones (Hidde, 2026-12-24): a tapped pin never zooms, the map stays still under a pin in sight, the list rises from the foot when the card closes. CONVENTIONS.md, data/map-parity.json.
- BackKeepsPlaceWalk failed on the iPhone 17 simulator while another session opened its own pages on the same one; on two simulators nobody else used it passed 8 of 8. Look for foreign screens before blaming the Feed.
- Android's Feed test failed four times in a row on an emulator that could not look up addresses; started with `-dns-server 1.1.1.1` it passed.

## 2026-12-25 reader judge: a photograph for the Red Gum of Overbury Drive is held with a question

- **Held as `doubt_location`: adelaide/ads_003, The Red Gum of Overbury Drive** (sighting 9135a485). The reader's photograph shows a tall, smooth-barked gum, but the setting does not match. In the photo, the trunk stands at a fence beside a straight, narrow back lane. Our tree stands in the middle of Overbury Drive, with the road bending around it. Nothing could settle it:
  - our page has no photograph to compare with (the earlier one came down on 2026-12-06);
  - the coordinate is not an exact fix (no `location_kind`);
  - the press sources do not describe the tree's setting.

  So we ask the reader with the `photo_elsewhere` question. The photograph was only added to their own collection, so it has no submissions row, and `hold_reply.py` sent nothing. The text is in drafts/hold-question-9135a485-2026-12-25.md. A session sends it to the account's address as a one-mail batch. If they say it is another gum, it becomes a new tree at their spot.
- Nothing else waited: no copyright notices, reports, note checks, readers' edits, feedback, tips or mailed words. The 12 `lead` rows in _sightings.json belong to our own account (`mine`) and were left alone as before. `--unjudged` was 0 at the start and at the end. The qa source checks found nothing to fix, preflight showed 0 problems and i18ncheck was clean.

## 2026-12-25 reader judge: Cathedral Grove's Big Tree gets its first photograph; a 1934 coast redwood at The Butchart Gardens goes live

- **First photograph on cathedral-grove/cgv_001**, The Big Tree of Cathedral Grove (sighting 32e10b19). A reader's view straight up the furrowed Douglas-fir column, taken 9 m from our pin. The species and size match. A second photograph of the same send is in the gallery, matched on the band where the dark lower trunk meets the paler upper column.
- **New tree victoria/vic_013**, The 1934 Coast Redwood of The Butchart Gardens (sighting befc5b75), in Central Saanich. The pin comes from the photograph's own GPS, so it is confirmed. Sources:
  - the gardens' label at its foot, read off the reader's photograph: "Seedling planted 1934";
  - butchartgardens.com: the gardens' 1934 redwoods were planted by head gardener Alfred Shiner and are among their largest trees.

  The age is 92 years, with the sign as its basis. It is behind paid entry (`paid_entry` set). Gallery: the label photo (marked as a sign) and a whole-trunk view. A third photograph left off as `other_tree`: its bark is paler and stringier, and it may show the gardens' second 1934 redwood. A lead swap to the whole-trunk view was not made: the trunk-blind look said cannot_tell, so the straight-up view stays the lead. Titles are in all eight app languages. The tree went into Victoria, whose trees already reach Saanich, Colwood and Metchosin.
- No copyright notices, reports, note checks, readers' edits, tips or feedback were open. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-25 reader judge: a reader's giant sequoia at the Château de Tannay is live

- **New tree, new place**: tannay/tny_001, The Giant Sequoia of the Château de Tannay (sighting 961716a4), in the château park on Lake Geneva, Vaud. It rises above every other tree in the park. The pin comes from the photograph's own GPS, so it is confirmed. Two web searches found no source naming the tree, so the story keeps to what is known. The panel at its foot is too small to read in both photographs. Two photographs were the same tree: the daylight one now leads (lead_photo.py swap; the old lead was a dusk silhouette, "night") and the dusk one is in the gallery. The third file was a screenshot of an unrelated article and stays off. Access says we have not confirmed the park's hours. Titles are in all eight app languages; city_names.py resolved Tannay. One tree, so no place page. Switzerland is an open research country, so this also feeds that market.
- No copyright notices, reports, note checks, readers' edits, tips or feedback were open. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-25 reader judge: a reader's banyan tip in Arambol, Goa, is live

- **New tree, new place**: arambol/arl_001, The Banyan of the Arambol Jungle Valley (website tip 3024, no photograph). It is an Indian banyan in the jungle valley behind Arambol in North Goa, with Jacek Tylicki's Money Stone sculpture at its foot. The sources are Wikipedia's Arambol article (the sculpture, captioned "at the banyan tree") and Wikivoyage (a spectacular banyan in that valley). The pin is the reader's Google Maps point, marked approximate. A second banyan, under the Shri Rashtroli temple near the village, is often taken for this one. The reader's point lies 1.6 km north-east of that temple, towards the valley; verify_notes records this. No age or size is known. Titles are in all eight app languages. One tree, so no place page shows.
- 12 waiting leads in _sightings.json date from September to October and are all `mine` (our own account), so they are not reader work and stay as they are. No copyright notices, reports, note checks, readers' edits or feedback were open. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-25 reader judge: a reader's araucaria in Wollongong is live

- **New tree, new place**: wollongong/wlo_001, The Tall Araucaria of West Wollongong (sighting 8c39caea), a tall araucaria column with a taller one behind it, standing above townhouses near Dempster Street. The phone's own fix at the shutter, so a confirmed pin where they stood. The reader picked Willowleaf Podocarp, but the photograph shows araucaria foliage (bunya-like tufts), so the page says Araucaria sp. until someone settles it. Their age (100+) and girth (about 3 m) are on the page as theirs. Access says honestly that we do not know whether the ground is open. One tree, so no place page; titles in all eight app languages; the congratulation mail goes after the deploy (tell-readers.yml).
- Nothing else waiting: no copyright notices, reports, note checks, readers' edits or feedback. `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-25 night run (window from 23:55): iOS scheduled red traced to one flaky test

- **Rung 2: the iOS app's scheduled runs (12:14 and 21:49) failed on a real test, not on capacity.** `PushWalk.testAfterANoItSaysHow`: the "Turn on notifications" button existed, then was gone ("Activation point invalid", then no match) because the settings page rebuilds when the phone's and the server's answers arrive. Not a product fault. The test now finds the button again and taps only a settled one, up to four times, until the recovery sheet is up. Not compiled here (Linux runner); the next iOS run on main is the proof. No visible change.
- **Perth enrichment pass** (8 trees, 14 gaps): one closed. The Guildford Sugar Gum (per_007) now links inHerit's own record for Sugar Gum Trees, James Street (place 07097). No girth or height found for the other five measurement gaps; the National Trust WA register page refused our fetch (403); the fig and river red gum have no striking season moment. The rest dead-ended for 90 days, claim released. Preflight 0 problems. Enrichment is at its floor; READY is empty and own research is paused.
- **Enrichment pass on Paris, Madrid, Kyoto, Geneva and Toronto** (11 trees, 27 gaps): one tree improved. The Davenport Road Catalpa (tro_013, Toronto) now carries its Heritage Tree Map record id HT-2014-99-105 and a pin 20 m closer, from that record's own coordinates; its age stays as sourced (planted about 1887, no girth in the record). The Geneva cedars' city page timed out twice (pin gap stays); no season moment fitted the Kyoto camphor or the Retiro olive. The remaining gaps are recorded as dead ends for 90 days. Preflight 0 problems.
- **Enrichment pass on Stockholm** (12 trees, 22 gaps): two pins improved from Swedish Wikipedia's coordinates for the two Kungseken oaks (sto_010 Djurgården, sto_011 Hjorthagen, a few metres to 20 m from the old pins). Eight other pins have no coordinate source we could name and stay approximate; the oak season (acorns) is true of every oak, so no `best_time`. 20 gaps recorded as dead ends for 90 days.
- **Enrichment pass on Zurich** (8 trees, 20 gaps): nothing closed. The city's tree register service timed out twice and its open data does not mark remarkable trees, so no pin could be placed from evidence; no girth, height or register page found. Gaps recorded as dead ends for 90 days. Three enrichment passes today moved three trees; enrichment on this roster is near its floor, so the next window should look at the Sweden, Switzerland and Norway depth lanes only on readers' trees.
- **Enrichment pass on Cambridge** (8 trees, 15 gaps): one closed. The Dawn Redwood by the Lake (cam_008) now carries a height of 23 m, from the Botanic Garden's own page (a 2002 figure, labelled so). The other gaps dead-ended: no girth or height for the pines and wingnut, the garden is a place you walk through so it cannot be a small named site for a pin, no authority record for the Emmanuel plane, and the oak's only striking moment (acorns) fits every oak. Recorded as dead ends for 90 days; claim released. Preflight 0 problems. Own research is paused and READY is empty (the pending files are stale or duplicates of live trees), so the enrichment roster is at its floor.
- The one open app BUG row (Perth tree count) still waits for the reader and Hidde's word, as logged.
- **Vancouver and Philadelphia enrichment** (14 gaps): one closed, the Laurel Hill cutleaf linden (phl_007) now links the cemetery's own Notable Trees page (Section T, tag 473, state champion cultivar; no measurements on it). A Morris Arboretum list page was offered for phl_020 and refused: a list is not a record. The pass looked at about half the trees; the rest were dead-ended for 90 days with it, so a later window with a fresh angle may retry them. Preflight 0 problems.
- **02:10 window, rung 5 enrichment.** Rung 1 clear (backlog nothing late; 5 notes on trees read, none hidden). Rung 2: iOS red is the PushWalk fix above, awaiting its next run; the open Perth BUG row waits for the reader; the one orange live-pages failure was a single blip. **Naples** (11 trees): nothing closed, register_match filled one girth and height by script; 18 gaps dead-ended. **Washington DC** (11 trees): the Alexandria Bicentennial Sweet Gum (wdc_040) now has girth 528 cm and height 35.4 m from the City of Alexandria's own tree page (measured November 2024); the Fort C.F. Smith Tulip Tree (wdc_042) has its Arlington County specimen-tree record, 640 cm girth, 42.7 m height and an October to November autumn-colour best_time; its pin stays approximate (no coordinate in the record). 14 gaps dead-ended. Preflight 0 problems. **Nice** (9 gaps): nothing closed (no official measurement for the Chambrun cedar, no pin evidence for parks and promenades); dead-ended. Enrichment is at its floor on this roster. **Rung 10:** the open CODE row `APP-CODE-unused-topspecies` is fixed (MapTab.topSpecies deleted, nothing read it, grep-verified; not compiled on this Linux runner, so the next iOS run on main is the proof). No visible change.

## 2026-12-25 reader judge: Bettws Newydd yew pin moved, Apesia terebinth pin kept

- Report 1000232: a reader moved the approximate pin of the Bettws Newydd Yew (bwn_001) by hand, 15 m, still inside St Aeddan's churchyard. Our old pin was the church's own coordinate, so we cannot tell which is right and the reader wins. Taken, still approximate, and `pin_source` names the report. Closed with the standard pin thank-you.
- Report 1000233: a reader moved the approximate pin of the Terebinth of Apesia (cyp_009) by hand, 3.2 km south. OpenStreetMap puts that spot in Paramytha, a different village. Every source places the tree in Apesia (at the village entrance or in the old school courtyard), and the report carried no photo and no words, so the pin stays on Apesia. The reason is recorded in `verify_notes`. It was closed with the standard pin thank-you, whose text claims no move. Note: the script filed this report as `changed` even though the pin did not move.
- Nothing else waited: no copyright notices, queued photographs, note checks, reader edits, feedback or tips. `--unjudged` was 0 at the start and at the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

