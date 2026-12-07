# REVIEW — the fresh-eyes findings

Written daily by the Fresh-eyes review workflow (06:10 UTC): a separate,
empty context reads the last day's changes and the built site against the
corpus, and writes findings here, newest first. It never fixes anything.

Severities: **BLOCKER** (the site is wrong or broken; runs treat as rung 2),
**WARN** (drift or risk; rung 3), **NOTE** (worth knowing, no action forced).

<!-- archive-index -->

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-11](archive/REVIEW-2026-11.md)
- [2026-10](archive/REVIEW-2026-10.md)
- [2026-09](archive/REVIEW-2026-09.md)
- [2026-08](archive/REVIEW-2026-08.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
<!-- archive-index -->
## 2026-12-07

Web half: the last 24 hours were reader-judge, release-check and log commits plus two reader trees (Melbourne Edinburgh Gardens photographs; Mama Beech of Pendle Hill, mdp_003, Media PA). The Mama Beech page reads honestly (age "by the sign at the tree", age_basis source, no girth invented, no em dashes in site/dist/media-pennsylvania). Fixed since yesterday: contribute.html no longer says "verified against independent sources". Still standing in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html (and miami.gpx, key-west.gpx) "writer must not invent any": public copy narrates process.
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html (and api/trees.json, api/browse.json, so the iPhone collection screen) "every coordinate verified": hard rule 2, about 1,860 pins are approximate.
- NOTE Mama Beech meta description and title say "in Media" while the address is Wallingford; fine as the place name, only worth knowing.

Monday duties: the 6b reading of the week's English strings and the corpus-rot audit (6) were not done in this run, for lack of budget; the next run should do both.

App half (iPhone SE: profile-signed-in, profile, refused, review-ask, search, signin-email): looked at all six. Nothing a person would stumble on. The signed-out Settings, location sheet, rating ask, "lis" search and sign-in sheet agree with their titles and with each other.

- NOTE APP profile.png / profile-signed-in.png: the screen is titled "Settings" and carries "Ancient Trees Plus" under Help. Hard list 2 keeps the paywall off the website until Hidde says so; if "Plus" is only a placeholder row it is for a session to confirm it promises nothing priced. FOR HIDDE only if it names a price.

## 2026-12-06

Web half: the last 24 hours were reader-judge, log and run-health commits plus two new reader trees (Melbourne mel_028, English oak of the Abbotsford Convent; Alexandria Bicentennial Sweet Gum, wdc_040). Both built pages read honestly (register figures attributed, unknown age stated, no em dashes anywhere in site/dist). The WARNs of 2026-12-05 still stand in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (public copy never narrates process). Also in miami.gpx and key-west.gpx.
- WARN site/dist/contribute.html "verified against independent sources" (false since 2026-10-12, good reader input is the source).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (hard rule 2; about 1,860 pins are approximate). Also in api/trees.json and api/browse.json, so it reaches the iPhone app's collection screen.

App half (iPhone SE: map, own-tree, people, photo-viewer, place-pin, profile-edit): looked at all six. Nothing a visitor would stumble on; the correction screen's "You need an account to send this, so we can tell you what your correction changed" matches the judge flow.

- NOTE APP own-tree.png: a flat drawn tree stands in for the photograph on a tree with no photo; if this is the sweep's fixture it is fine, if it is what a reader sees on their own photo-less tree it reads as a placeholder bug. A session to confirm.

## 2026-12-05

Web half: the last 24 hours were reader-judge, log and run-health commits plus one new reader tree (Kochi, koc_001, rain tree of Ponnurunni). Its built page reads honestly (a reader's tree, "we would like to know more about it", no em dashes). The WARNs of 2026-12-04 still stand in site/dist, replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (public copy never narrates process).
- WARN site/dist/contribute.html "verified against independent sources" (false since 2026-10-12, good reader input is the source).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (hard rule 2; about 1,860 pins are approximate). Reaches the iPhone app's collection screen too.

App half (iPhone SE: explore, feed, feedback, map-bar, map-full, map-pin): looked at all six. Explore, feed, feedback and map-bar read cleanly and agree with their screens (sign-in sheet promise "we check every vote, correction and tip" matches the judge flow).

- NOTE APP map-pin.png: the tree sheet title for Łódź runs to three lines ("Dąb Fabrykant (the Factory Owner's Oak, also called Jagosz)") and pushes the photograph below the fold on an SE; a session to judge whether the name field should carry only the first name and move the aliases into the story. No rule broken.
- NOTE APP map-full.png: the floating "Map" pill sits over the "Copper Beech" subtitle row in the list; a scroll moment, not a fault, unless it is meant to stay clear of rows.

## 2026-12-04

Web half: the last 24 hours were data, log and run-health commits plus 11 vendored photographs (Ise, Eagle Street, Navacerrada, Nol, Ranelagh); no template or copy changed. No em dashes in site/dist. The WARNs of 2026-12-03 still stand in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (public copy never narrates process).
- WARN site/dist/contribute.html "verified against independent sources" (false since 2026-10-12, good reader input is the source).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (hard rule 2; about 1,860 pins are approximate). The same sentence reaches the iPhone app's collection screen (collection.png).

App half (iPhone SE: collection-tab, collection, contribute, directions, early-adopter-sheet, early-adopter): looked at all six.

- WARN APP collection.png: the intro of "Europe's Ancient Oaks You Can Act..." says "every coordinate verified", the same false precision claim as the web twin above; the fix is in the collection's data/collections file, so it fixes both surfaces.
- NOTE APP collection.png: the navigation title is cut to "Europe's Ancient Oaks You Can Act..." so a reader never sees the full name; a session to judge whether a two-line title or a shorter name is right.
- collection-tab, contribute, directions, early-adopter-sheet and early-adopter read cleanly and agree with their screens (the "Paris ambassador" badge beside Amsterdam photographs is test data).

## 2026-12-03 code (full)

Nothing new in the code. Sampled, not read line by line: force unwraps, `!!`, `[0]`/`first()` on possibly empty lists, GlobalScope, timers and observers in the iPhone and Android apps, and the listeners and debounce in the website's sign-in, people and map scripts. Every hit read was guarded or intentional. Open rows still stand: CA-2026-11-29-walk1-species-empty, ESC-2026-12-01-build-47-crashed-when-opening-a-tree-pag.

## 2026-12-03

Web half: the last 24 hours were data and log commits only (Ise Kiyomori Camphor live, Melbourne opening hours, walking routes, mail logs, run health); no template or copy changed. No em dashes in site/dist. The WARNs of 2026-12-01 still stand in site/dist (grep today), replacements as in the 2026-11-21 entry, not repeated in full:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (public copy never narrates process).
- WARN site/dist/contribute.html "verified against independent sources" (false since 2026-10-12, good reader input is the source).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (hard rule 2, and 1,864 pins are approximate).
- NOTE the session-start hook reports this review's newest finished run as FAILED (2026-12-02) and the scheduled deploy as failing once; not investigated here (a reviewer fixes nothing), rung 2 for a run: `gh run list --workflow=<file> -L 5`.

App half (iPhone SE: contribute, directions, early-adopter-sheet, early-adopter, explore, feed): looked at all six.

- NOTE APP feed.png: the byline under the two photographs reads "Wild Oak 2…" in sentence case and "MARGOT R." in capitals, so one list shows two name styles (the second reads as a shout); a session to check whether the display name is stored in capitals or styled so.
- NOTE APP explore.png (Discover): the "Trending this month" rows run in two columns and the right-hand column is cut at the screen edge (ranks "4", "5", "6" half visible, photographs flush to the edge), so the list reads as clipped rather than as a second column; a session to judge.
- NOTE APP early-adopter.png: the profile shows "0 followers 0 following" beside a flag but the test account carries both a "Paris ambassador" badge and photographs of Amsterdam; likely test data, no action.
- contribute.png, directions.png and early-adopter-sheet.png read cleanly and agree with their screens.

## 2026-12-01 compliance

Nothing new. Open rows privacy-date-stale (page still says 10 November 2026) and privacy-mail-route-sentence stand, not repeated; since 11-24 all script mail goes through Resend, so the second row's sentence is closer to true and a session can close it. Checked this week's changes (people search, live Feed, Activity follows, trending, appearance): each shows only what a public profile already shows, signed-in only for people search, and the privacy page covers it.

## 2026-12-01

Web half: the last 24 hours were data and log commits (reader photographs at Steinway Street and Split, mail logs, run health) plus one iOS fix (heart count tap area) and App Store demo-name flags; no page template or copy changed. No em dashes in site/dist. The four WARNs of 2026-11-30 still stand in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (public copy never narrates process).
- WARN site/dist/explore.html "Each pin opens a tree with its age, its species, why it is worth the walk..." (twenty-fifth review).
- WARN site/dist/contribute.html "verified against independent sources" (thirty-sixth review; false since 2026-10-12).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (hard rule 2).

App half (iPhone SE: city, collect-away, collect-compare, collect-describe, collect-identify, collect-intro): looked at all six.

- NOTE APP collect-away.png is pixel-identical to collect-intro.png (the "Add a tree" sheet over Amsterdam), so the screen named "away" is not being reached by the sweep; a session to check the sweep step, as with signin-email on 11-29.
- NOTE APP collect-describe.png ("A tree in Amsterdam"): the top half is an empty white block where a photograph would sit, with Age, Girth and Species all "Add"; likely the sweep has no photo loaded, but a session to confirm a real photo fills that space.
- NOTE APP collect-compare.png and collect-identify.png: "2.5 metres round" and "Nobody has established which lime it is, so tell us if you know" read as written by a person, fine; but the list row truncates the same text at "2.5..." mid-number, a session to judge.
- NOTE APP city.png (Aachen): the Highlights card's text is cut by the tab bar ("Small-leaved Lime · 1,000 years" sits against it); likely the sweep's scroll state, not a fault.

---

## 2026-11-30

Web half: the last 24 hours were data-only commits (Boston Moss Path Scarlet Oak and Leigh Woods Parish Yew reader photographs, mail logs, run health, an iOS UI test); no page template or copy changed. No em dashes in site/dist. The four WARNs of 2026-11-29 still stand in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (public copy never narrates process).
- WARN site/dist/explore.html "Each pin opens a tree with its age, its species, why it is worth the walk..." (twenty-fourth review).
- WARN site/dist/contribute.html "verified against independent sources" (thirty-fifth review; false since 2026-10-12).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (hard rule 2).

App half (iPhone SE: species-pick, species, tree-nophoto, tree, visitors, city-map-full): looked at all six.

- NOTE APP city-map-full.png (Aachen): the city's only tree, The Forster Linde, appears twice on one screen, as the Highlights card and again under "The one tree", with the same photo, species and age. A city of one tree could skip Highlights; a session to judge.
- NOTE APP species.png (African Mahogany): the header says "3 on the map" and the intro names trees in Rio, Plantation and Singapore; fine if those are the three, a session to confirm the count matches the intro.
- NOTE APP species-pick.png: the "Growing near you first" list shows a count beside every species except the ticked one, so the selected row's count is hidden; fine if intended.
- NOTE APP tree-nophoto.png: the "No photograph yet" card repeats the "Add a photo" action that the header row of tree.png also carries, and the bottom bar has a camera button too: three routes to the same action on one screen. A session to judge.
- NOTE APP city-map-full.png: the floating Map pill overlaps the "Help create Ancient Trees Plus" row; likely the sweep's scroll state, not a fault.

---

## 2026-11-29

Web half: the last 24 hours were data-only commits (New York enrichment access lines, the Buddha Head Fig reader photograph at Ayutthaya, mail logs, run health); no code or page templates changed. The four WARNs of 2026-11-28 still stand in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (thirteenth review; public copy never narrates process). Also in api/trees.json and the miami.gpx and key-west.gpx files.
- WARN site/dist/explore.html "Each pin opens a tree with its age, its species, why it is worth the walk..." (twenty-third review).
- WARN site/dist/contribute.html "verified against independent sources" (thirty-fourth review; false since 2026-10-12).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (fourteenth review; hard rule 2). Also in api/browse.json.

App half (iPhone SE: profile, refused, review-ask, search, signin-email, signin): looked at all six.

- NOTE APP signin-email.png is pixel-identical to signin.png (the three-button sheet, no email field), so the screen named "signin-email" is not being reached by the sweep; a session to check the sweep step, since the email form goes unseen.
- NOTE APP profile.png (Settings): "Ancient Trees Plus" sits under the HELP heading beside Send feedback and Rate the app; a paid offer under Help reads as support, not an offer. A session to judge the grouping.
- NOTE APP signin.png: titled "Sign in to keep this one" over a bare map with no tree in view, so "this one" has no referent in the sweep state; fine if it only opens from a tree, a session to confirm.
- NOTE APP search.png: the system "Speed up your typing" keyboard tip covers the lower half, a simulator artefact, not the app's.

---

## 2026-11-28

Web half: the last 24 hours were reader-judge work (Katikati ambassador, a spring photograph in the Waldmüllerpark Wingnuts' gallery, the Brockwell Oak lead), digests and run logs. vienna.html and london.html hold no em dashes; the Vienna reader photo carries its "Provided by a reader" licence and no name. The four WARNs of 2026-11-27 still stand in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (twelfth review; public copy never narrates process). Also in api/trees.json.
- WARN site/dist/explore.html "Each pin opens a tree with its age, its species, why it is worth the walk..." (twenty-second review).
- WARN site/dist/contribute.html "verified against independent sources" (thirty-third review; false since 2026-10-12).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (thirteenth review; hard rule 2). Also in api/browse.json.

App half (iPhone SE: own-tree, people, photo-viewer, place-pin, profile-edit, profile-signed-in): looked at all six.

- NOTE APP place-pin.png: the "Where is it really?" sheet says "You need an account to send this" under a disabled "The tree is here" button while the sweep may be signed in; a session to check the line only shows signed out, since a signed-in person would read it as a contradiction.
- NOTE APP profile-edit.png: Country is prefilled "United States" while Name is empty; a person outside the US who saves without looking publishes a wrong country on a public profile (every account is public). A session to check whether this is only the sweep fixture.
- NOTE APP own-tree.png: the hero is a flat green drawing standing in for a photograph, with Age and Girth "Add" rows; honest, but the placeholder fills most of the first screen. No fault, for a session's taste.

---

## 2026-11-27

Web half: the last 24 hours were reader-judge trees (Alstonville fig, Squamish cedar, Washington DC maples), an app Feed fix, a build fix for a duplicate common name and a view-transition error catch. Alstonville and Squamish hold no em dashes or banned words (single-tree places redirect to the tree, as designed). Four earlier WARNs still stand in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (eleventh review; public copy never narrates process). Also in api/trees.json.
- WARN site/dist/explore.html "Each pin opens a tree with its age, its species, why it is worth the walk..." (twenty-first review).
- WARN site/dist/contribute.html "verified against independent sources" (thirty-second review; false since 2026-10-12).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (twelfth review; hard rule 2). Also in api/browse.json.
- NOTE session start reports the iOS app workflow failing on its schedule (newest 2026-11-27); rung 2 for a run.

App half (iPhone SE: feed, feedback, map-bar, map-full, map-pin, map): looked at all six.

- NOTE APP map-pin.png (repeat of 2026-11-26): the Amsterdam map is open with a card for "Dąb Fabrykant", a Polish oak, and the map is not centred on it. Still reads as a card that contradicts the map; a session to check whether a pin tap or only the sweep fixture does this.
- NOTE APP map-full.png (repeat): the floating "Map" pill sits over the third list row and cuts "Copper Beech, 130 years" in half; a stray control next to the tab bar's own Map tab.
- NOTE APP feedback.png: the sheet titled "Feedback" says behind the sign-in "You need an account to send a tree", which does not match the title; the sign-in sheet's "vote, correction and tip" matches the feedback purpose better.

---

## 2026-11-25 code (full)

Nothing new in the code. Coverage was partial: pattern sweeps (force unwraps, `!!`, `[0]`/`first()`, `uniqueKeysWithValues`, GlobalScope, scroll/input listeners) over the iPhone app, Android app and site scripts, then reading each hit (SuggestedPeople.build, People.swift, CatalogueStore.kt, TreeDetail.kt YourPhotos, MapSearch.kt SearchIndex, map-filters-js, people-js). Every hit was guarded. Not read line by line: the largest Screens and Compose files. The next full sweep should not rely on this one.
"FOR HIDDE" appears only on judgment calls no run may make alone.

An empty day says "Nothing found." A reviewer that never finds anything is
suspect; a reviewer that finds fifteen nitpicks a day is worse.

---

## 2026-11-26

Web half: the last 24 hours were reader-judge fixes (Ames, Woolland, Goll Woods), 26 vendored photographs, walking routes and the daily digest. Ames, Woolland and Goll Woods pages hold no em dashes. The four WARNs of 2026-11-25 still stand in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (tenth review; public copy never narrates process). Also in api/trees.json, so the app reads it.
- WARN site/dist/explore.html "Each pin opens a tree with its age, its species, why it is worth the walk..." (twentieth review).
- WARN site/dist/contribute.html "verified against independent sources" (thirty-first review; false since 2026-10-12).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (eleventh review; hard rule 2). Also in api/browse.json, so fix the feed text.
- NOTE session start reports the newest Build and deploy site run as FAILED (2026-11-26) and the night run's deploy dispatch was refused (403); not investigated here, rung 2 for a run.

App half (iPhone SE: map-full, map-pin, map, own-tree, people, photo-viewer): looked at all six.

- NOTE APP map-pin.png: the Amsterdam map is open but the card on it is "Dąb Fabrykant", a Polish oak, with the map not centred on it. If the sweep's fixture only picked the first feed tree this is a test artefact; if a pin tap can open a tree far from the visible map, a visitor sees a card that contradicts the map (a session to check, not a run).
- NOTE APP map-full.png: the floating "Map" pill sits over the third list row and cuts "Copper Beech, 130 years" in half; it reads as a stray control with no obvious purpose next to the tab bar's own Map tab.

---

## 2026-11-25

Web half: the last 24 hours were reader-judge photograph batches (Turin ginkgo, Madison tupelo, Tokyo pine), vendored photos, a leads hand-back and an Android crash fix. Turin, Madison and Tokyo pages hold no em dashes. Four earlier WARNs still stand in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html still carry "writer must not invent any" (ninth review; public copy never narrates process).
- WARN site/dist/explore.html "Each pin opens a tree with its age, its species, why it is worth the walk..." (nineteenth review).
- WARN site/dist/contribute.html "verified against independent sources" (thirtieth review; false since 2026-10-12).
- WARN site/dist/collections/ancient-oaks-of-europe.html and collections/europes-most-remarkable-yews.html "every coordinate verified" (tenth review; hard rule 2; the yews page is new to this list). The sentence also reaches the app, so fix the feed text.

App half (iPhone SE: directions, early-adopter-sheet, early-adopter, explore, feedback, map-bar): looked at all six.

- NOTE APP explore.png (Discover): the hero says "Autumn is here" and "538 trees at their best this month", but the "At their best now" cards below show full summer-green crowns (Baarn, Leiden). The claim and the pictures disagree; check the best_time photos are in season.
- NOTE APP feedback.png: behind the sign-in sheet, a screen titled Feedback says "You need an account to send a tree", a promise about another flow.
- NOTE APP directions, early-adopter, early-adopter-sheet and map-bar read honestly; no findings.

## 2026-11-24 compliance

- privacy-date-stale: the privacy page's "Last updated: 10 November 2026" did not move though the page changed on 11-18, 11-20 and 11-22, and it promises the date changes with it.
- privacy-mail-route-sentence: "Mail we send goes out through Resend" is not the whole route; replies and ambassador mail still go through Gmail.
- Checked and still true: hearts and who gave them, photo month, profile links on notes and photos, the 90-day error reports. Open row hans-photos-app-only-yes stands, not repeated.

## 2026-11-24

Web half: the last 24 hours were reader-judge batches (East Hampton to six, Willistown to four, the Oslo willow, the Magdalen Plane, Albuquerque, Greenwich, Laurel Hill) plus deploy, mail and qa speed work. The new East Hampton, Willistown, Oxford and Oslo pages hold no em dashes. Four earlier WARNs still stand in site/dist (grep today), replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html (and key-west strangler figs, gpx, api/trees.json) still carry "writer must not invent any" (eighth review; public copy never narrates process).
- WARN site/dist/explore.html "Each pin opens a tree with its age, its species, why it is worth the walk..." (eighteenth review).
- WARN site/dist/contribute.html "verified against independent sources" (twenty-ninth review; false since 2026-10-12).
- WARN site/dist/collections/ancient-oaks-of-europe.html "every coordinate verified" (ninth review; hard rule 2). The same sentence now shows in the app (collection.png, "Every entry is publicly accessible, every coordinate verified"), so the fix must reach the feed text, not only the web page.

App half (iPhone SE: collect-ticked, collect-voted, collection-tab, collection-tab-full, collection, contribute): looked at all six.

- NOTE APP collection-tab-full.png (signed-in test account): both collected trees render as the same grey-green placeholder tree with only an "Amsterdam" chip and no tree name or photograph; a person cannot tell what they collected. Fine if the test fixture has no photos, a real gap if a collected tree without a lead photo looks like this.
- NOTE APP collect-voted.png: the note placeholder "Leave a note: share something you'd like the next visitors to read about this tree" uses a colon to join two clauses; "Leave a note for the next visitors" would do. The Wilhelminalinde "128 years old" is stated flat while the tree's own age is an estimate (age_basis); check it reads "about" elsewhere.
- NOTE APP collection.png, contribute.png, collect-ticked.png read honestly; no findings.

## 2026-11-23

Web half: last 24 hours were a reader-judge batch (Varese, Esrum, McMinnville, Siliqua, Rungis, new Birkerod and Paris trees). The new city pages hold no em dashes. The four earlier WARNs still stand in site/dist (grep today), not repeated in full; replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html (and miami.gpx, key-west.gpx, api/trees.json) still carry "writer must not invent any" (seventh review; public copy never narrates process).
- WARN site/dist/explore.html "Each pin opens a tree with its age, its species, why it is worth the walk..." (seventeenth review).
- WARN site/dist/contribute.html "verified against independent sources" (twenty-eighth review; false since 2026-10-12).
- WARN site/dist/collections/ancient-oaks-of-europe.html "every coordinate verified" (eighth review; hard rule 2).

App half (iPhone SE, collect flow: away, compare, describe, identify, intro, place): looked at all six.

- WARN APP collect-identify.png / collect-compare.png (Amsterdam): the sheet says "You are standing among trees we map. Pick the one in your photograph." but its only candidate is the Wilhelminalinde, "325 m south". A tree 325 m away is not one you stand among; the copy promises a nearness the list does not show. Say it only when a candidate is within a plausible distance, else go straight to "Add a new tree".
- NOTE APP collect-describe.png: the new-tree page opens with a large blank white area where the photograph should sit (hero empty above "A tree in Amsterdam"); reads as a failed image load, not a placeholder.
- NOTE APP collect-place.png: the pin is drawn through the map's "Amsterdam" label, so the label is struck by the pin stem.
- NOTE APP collect-away.png and collect-intro.png are the same screen; no finding.

## 2026-11-22

Web half: the last 24 hours were reader-judge work (Delhi peepal live, five Zwolle and Emmen photographs, two face-photos taken down in Bath and Cordoba). The new Delhi and Zwolle pages hold no em dashes. Four earlier WARNs still stand in site/dist (checked by grep today); not repeated in full, replacements as in the 2026-11-21 entry:

- WARN site/dist/miami/baobabs-of-collins-park.html and site/dist/key-west/strangler-figs-of-the-key-west-cemetery.html still show "writer must not invent any" (sixth review; process narration).
- WARN site/dist/explore.html "Each pin opens a tree with its age, its species, why it is worth the walk..." (sixteenth review).
- WARN site/dist/contribute.html "verified against independent sources" (twenty-seventh review; false since 2026-10-12).
- WARN site/dist/collections/ancient-oaks-of-europe.html "every coordinate verified" (seventh review; hard rule 2).

App half (iPhone SE: species, tree-nophoto, tree, visitors; iOS 18.5: city, city-map-full): looked at all six.

- WARN APP city.png and city-map-full.png (Aachen, one tree): the Forster Linde appears twice in a row, once under "Highlights" and again under "The one tree", and the sheet header says "1 tree". A place of one tree repeats itself; Highlights should not render when it would list the whole list. Also "Become the Aachen ambassador" is offered for a place with one tree (CLAUDE.md Ambassadors: two trees in one place earn it).
- NOTE APP city.png: the floating "Map" pill sits on top of the "Help create Ancient Trees Plus" card, cutting its title in half; reads as a collision, not a scroll crop.
- NOTE APP species.png and visitors.png read honestly; no findings.

## 2026-11-21

Web half: the last 24 hours were reader-judge photographs (Castlemaine's two trees, Birnam Oak, Fortingall Yew, Vienna's Hauptallee), the Stuttgart Rotwildpark write pass, an Android picker crash fix and a Discover link fix. The new Castlemaine, Dunkeld, Fortingall and Stuttgart pages hold no em dashes or banned words, and reader photographs carry their licence line. Earlier findings stand, all still present in site/dist (checked by grep):

- WARN site/dist/miami/baobabs-of-collins-park.html and site/dist/key-west/strangler-figs-of-the-key-west-cemetery.html still show "writer must not invent any" as page text (fifth review). Public copy never narrates our process. Replacement for the access line: "Free. Open access; opening hours not confirmed." Add a preflight check for "writer must" in `access` and `story`.
- WARN site/dist/explore.html still says "Each pin opens a tree with its age, its species, why it is worth the walk, and directions from where you are". Fifteenth review; app-only pins open a card without a story. Replacement: "Each pin opens a tree; some stories are in the app."
- WARN site/dist/contribute.html still says "verified against independent sources before it goes live". Twenty-sixth review. False since "Good reader input IS the source" (2026-10-12). Replacement: "We read every submission before it is kept."
- WARN site/dist/collections/ancient-oaks-of-europe.html and europes-most-remarkable-yews.html still say "every coordinate verified" (sixth review). Hard rule 2, faked precision. Replacement: "every entry is publicly accessible and links onward with a map".

App half (iPhone SE: refused, review-ask, search, signin-email, signin, species-pick): looked at all six. The location, rating and sign-in sheets and search results read honestly.

- NOTE APP signin-email.png is pixel-identical to signin.png (three buttons, "Continue with email" not opened), so the sweep's email step does not show the email form; worth a session checking that the capture taps through.
- NOTE APP species-pick.png: the bare numbers (320, 149, 129...) beside each species have no label, and the checked Pedunculate Oak has none. A reader cannot tell they are tree counts; a session decides whether a unit ("320 trees") or no number is right.

