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
## 2026-12-14

Monday, but the corpus audit (6) and the copy reading (6b) were not run: this review ran out of budget for them, so they are owed, not clean. Last 24 hours: reader trees (Toodyay tdy_001, Meadville Bentley Sycamore), then judge, ambassador, log and run-health data commits; no site or app source changed. Read toodyay/grand-old-gum-of-toodyay.html and meadville/bentley-sycamore.html built: no em dashes, no banned words, the Toodyay page reads the plaque. Standing from earlier entries, grepped today, still present (replacements as in the 2026-11-21 entry):
- WARN miami/baobabs-of-collins-park.html "writer must not invent any": public copy narrates process.
- WARN "every coordinate verified" still in collections/ancient-oaks-of-europe.html, collections/europes-most-remarkable-yews.html, api/trees.json (hard rule 2, pins are approximate); also in the app's collection intro, so the fix belongs in the collection data.
- WARN bryn-coed/white-oak-of-bryn-coed.html "so it grew out instead of up": causal claim without a source.
- NOTE key-west/strangler-figs-of-the-key-west-cemetery.html and miami.gpx, key-west.gpx matched the same grep; check whether they carry one of the three lines above.
- NOTE APP profile-edit.png (SE): Country is pre-set to United States while Name is empty; a visitor from elsewhere may save a country they never chose. Look only.
- NOTE APP own-tree.png (SE): the lead is a flat drawn oak, not a photograph; reads as a placeholder on a tree detail page. Look only.
- map, people, photo-viewer, place-pin: no contradiction found.

## 2026-12-13

Sunday, no Monday duties. Last 24 hours: reader trees (Devonport dvt_001, Highworth, Brook, Zeddam, Freixo do Meio, Cobham Hall), Sydney pins, Toronto tro_012, Victoria vic_010, then log, digest and run-health commits. Read devonport-tasmania/fenton-street-sequoia.html and brook-kent/hollow-black-poplar-of-brook.html built: no em dashes, no banned words, the reader's figures are stated as theirs ("Those are their figures and their history; we have found no register entry"), pins and access honest. Standing from 12-12, grepped again, still present (replacements as in the 2026-11-21 entry): miami/baobabs-of-collins-park.html "writer must not invent any" (WARN, public copy narrates process); api/browse.json and the Europe's Ancient Oaks collection "every coordinate verified" (WARN, hard rule 2); bryn-coed "so it grew out instead of up" (WARN, causal claim); nyc_146 unsourced hedge and "spread east to city parks" bridge claim (WARN).
- NOTE fenton-street-sequoia.html: "the reader who sent it now names it so too" is clumsy; consider "and the reader who sent it names it so too". Look only.
- NOTE hollow-black-poplar-of-brook.html: "Come in spring, as the reader did" rests on one reader's visit with no phenology file for black poplar; harmless, look only.
- NOTE APP explore.png (SE): the "Trending this month" rows are cut at the right edge by the next column (numbers 4, 5, 6 show as slivers); reads as a layout fault though it may be a paged list. A session decides whether the peek is intended.
- NOTE APP map-pin.png (SE): the card title "Dąb Fabrykant (the Factory Owner's Oak, also called Jagosz)" runs to three lines and pushes the photograph under the tab bar; the aliases belong in a subtitle, not the title. Look only.
- feed, feedback, map-bar, map-full: no contradiction found (map-full has the floating Map button crossing a list row, transient).

## 2026-12-12

Saturday, no Monday duties. Last 24 hours: Granada El Abuelo (gra_013, live with Waste Magazine's photograph), home shelf card sizes, walk routes, photo vendoring, data and log commits. The El Abuelo page reads clean: no em dashes, permission recorded with their words, two sources, honest "Centuries old, never dated", precision confirmed. Standing from earlier entries, grepped today, still present (replacements as in the 2026-11-21 entry):
- WARN miami/baobabs-of-collins-park.html "writer must not invent any": public copy narrates process.
- WARN api/browse.json "every coordinate verified" (hard rule 2, pins are approximate); the same line opens the collection in the app, see APP below.
- WARN bryn-coed/white-oak-of-bryn-coed.html "so it grew out instead of up": causal claim without a source.
- WARN nyc_146 (12-11): unsourced hedge and "spread east to city parks" bridge claim still stand.
- WARN APP collection.png (SE, "Europe's Ancient Oaks You Can Act..."): intro says "every coordinate verified", hard rule 2; the fix is in the collection data and reaches both surfaces. collection-tab, contribute, directions, early-adopter and early-adopter-sheet: no contradiction found.

## 2026-12-11

Friday, no Monday duties. Last 24 hours: reader tree nyc_146 (Osage oranges, Central Park West), nine READY leads (Stockholm, Basel, Luxembourg, app-only), enrichment, release-check and log commits. No em dashes in site/dist new-york.html; no banned words in any built page. Standing from 12-07 to 12-10 (grep today, still present, replacements as in the 2026-11-21 entry): "writer must not invent any" on miami/baobabs-of-collins-park.html and key-west/strangler-figs-of-the-key-west-cemetery.html (WARN, public copy narrates process); "every coordinate verified" on the two collections pages and api/browse.json, api/trees.json (WARN, hard rule 2, pins are approximate); bryn-coed bco_001 "so it grew out instead of up" (WARN, causal claim, no source).
- WARN data/cities/new-york.json nyc_146 story: "Settlers later planted it by the million as living hedges ... before barbed wire, and from those hedges it spread east to city parks" and "prized for hunting bows" have no source (verified_sources is empty) and "spread east to city parks" is a bridge claim that these two trees are descendants of the hedge story. Hard rule 2 and no bridge claims. Cut the spread clause or source the species history.
- NOTE same story opens with the reader's raw note in quotes ("2 Osage orange trees .. edge of park") as the first line; readable, but an indexable page leading with a typo-level fragment reads thin. Look only.
- NOTE data/cities/stockholm.json sto_018 story gives metro stations ("a walk from the metro at Stadshagen or Sankt Eriksplan"); transport is no longer written (blueprint v1.27). The stations are not in a source line either.
- NOTE stockholm.json sto_017 "the fame went to them anyway" and the silver-spoons aside are not covered by the one register source listed; unsourced colour on an app-only page.
- WARN APP collect-send-waiting.png (SE): the sheet is titled "2 photos added to the Wilhelminalinde" while its own line says "Waiting for a connection. We'll send them automatically." and both thumbnails carry a clock; the title claims something not yet true. A session decides the wording (e.g. "2 photos ready for the Wilhelminalinde").
- NOTE APP collect-voted.png: the note prompt "Leave a note: share something you'd like the next visitors to read about this tree" says the same thing twice; look only. collect-intro, collect-place, collect-ticked and collection-tab-full: no contradiction found (the Collected grid shows two identical placeholder tiles labelled only "Amsterdam", test data).
## 2026-12-10 code

- APP-BUG-trending-never-retries-after-failed-load, Home.swift:416: a failed Trending load returns [] and still counts as loaded, so the once-per-catalogue guard never retries it this session.
- APP-SPEED-hidden-tree-page-fetches-on-every-pin, TreeDetail.swift:2485: the page built hidden under a pin's card runs its notes, photo-author and translation tasks for every pin tapped, opened or not.

Read: the last seven days of iPhone (TreeRise, search, map flight, photo cache), Android (search index, sign-in, state search) and web photo changes. Nothing else new.

## 2026-12-10

Thursday, no Monday duties. Last 24 hours: reader-judge (Taunggyi Min Kyaung fig, Orchha baobab, Alexandria sweet gum plaque), Android CI and log commits. No em dashes or banned words in site/dist/taunggyi.html. Standing from 12-07 to 12-09 (grep today, still present, replacements as in the 2026-11-21 entry):
- WARN site/dist/miami/baobabs-of-collins-park.html, key-west/strangler-figs-of-the-key-west-cemetery.html (and miami.gpx, key-west.gpx) "writer must not invent any": public copy narrates process.
- WARN site/dist/collections/ancient-oaks-of-europe.html, collections/europes-most-remarkable-yews.html, api/trees.json, api/browse.json "every coordinate verified": hard rule 2, about 1,860 pins are approximate.
- WARN data/cities/bryn-coed.json bco_001: causal "so it grew out instead of up" and "so even in bare winter that the crown" (12-08), unchanged.
- WARN data/cities/taunggyi.json tgy_001 story: "the leaves ... look to us more like a sacred fig" is our own species judgement from one photograph, with no source (hard rule 2, no bridge claims); the page still names it only as a fig, so cut the sentence or attribute it as a guess to the reader-facing ask only.
- NOTE same page: "about 25 metres round" is the reader's figure and is stated as theirs; fine.
- NOTE APP city.png (Aachen): "The one tree" heading and "1 tree" header repeat each other; the "Help create Ancient Trees Plus" row is cut by the tab bar (scrolls). Look only.
- NOTE APP collect-away.png, collect-identify.png: no contradiction; copy and the 325 m count agree. collect-describe.png and collect-compare.png are the same states as 12-09 (empty hero block still standing as WARN there).
## 2026-12-09

Web half: the last 24 hours were reader-judge, release-check, digest and log commits; no tree or page content changed. No em dashes or banned words in site/dist HTML. Standing from 2026-12-07/08 (grep today, still present):
- WARN site/dist/miami/baobabs-of-collins-park.html and key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (public copy narrates process; replacement as in the 2026-11-21 entry).
- WARN site/dist/collections/ancient-oaks-of-europe.html, collections/europes-most-remarkable-yews.html, api/browse.json (also api/trees.json, miami.gpx, key-west.gpx) "every coordinate verified": hard rule 2, about 1,860 pins are approximate.
- WARN data/cities/bryn-coed.json bco_001: causal "so it grew out instead of up" and the ungrammatical "so even in bare winter that the crown" from 2026-12-08, not yet changed.
- WARN APP collect-describe.png (SE, a tree the reader is adding in Amsterdam): the top third of the screen is an empty white block above the title "A tree in Amsterdam", with only back and overflow buttons, so the screen looks broken before the Age, Girth and Species "Add" rows appear. A person would notice; a session decides the hero state.
- NOTE APP city-map-full.png (Aachen): the section heading "The one tree" reads oddly for a place with a single tree, and a second "Map" pill floats above the tab bar's Map tab; the two say the same thing. Look only.
- NOTE APP collect-compare.png: no contradiction; copy and counts plausible. city.png, collect-away.png and collect-identify.png were not opened this run.

## 2026-12-08 compliance

Nothing new. No open rows. Checked this week's changes: the copyright notice route (privacy page names what is stored, five years, never shown; terms name the sender's confirmation and take-down; the public ledger data/copyright-claims.json holds no claimant name, address or words), the Bcc copy of replies to info+verstuurd@ (our own inbox, covered by the privacy page's mail sentence), translated stories on the phone (named), the digest clock (no reader data). Privacy and terms dated 6 December 2026.

## 2026-12-08

Tuesday, so no Monday duties. Last 24 hours: one reader tree (White Oak of Bryn Coed, bco_001, Pennsylvania), reader-judge and Android parity commits. No em dashes and no banned words in site/dist HTML (the two "must-see" hits are a third party's URL and headline in a source link).

- WARN data/cities/bryn-coed.json bco_001 story: "It has had the whole meadow to itself, so it grew out instead of up" (and "young for a white oak, which can live two or three centuries") are causal and species claims no source says; the plaque only gives measurements and "100 to 150 years". Rule: no bridge claims, never fabricate (hard rule 2). Cut the "so" clause or source it.
- WARN same story, "so even in bare winter that the crown reads as one shape" is ungrammatical ("so even ... that"). Replacement: "so even in bare winter the crown reads as one shape against the sky." The closer "If you know its history, tell us here." points to a field the page may not have.
- NOTE same page: pin is a hand-placed approximate one, honestly labelled in the address; fine.
- WARN APP tree-nophoto.png (Maastricht, Waldeckpark): the Species row shows "Caucasian Wingnut Pterocarya >" with the Latin name cut to the genus on the SE-size phone, so a species reads as a genus. Claims precision the screen does not give.
- NOTE APP tree-nophoto.png: the "Add a photo" button in the "No photograph yet" card wraps to two lines; the same action sits in the bottom bar, so a shorter label ("Add") would fit. Look only.
- NOTE APP species.png, tree.png, visitors.png: no contradiction, no cropped photograph, counts plausible.
- Still standing from 2026-12-07 (grep today): WARN site/dist/miami/baobabs-of-collins-park.html and key-west/strangler-figs-of-the-key-west-cemetery.html "writer must not invent any" (public copy narrates process); WARN collections/ancient-oaks-of-europe.html, collections/europes-most-remarkable-yews.html and api/browse.json "every coordinate verified" (hard rule 2, about 1,860 pins approximate).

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

