# REVIEW — the fresh-eyes findings

Written daily by the Fresh-eyes review workflow (06:10 UTC): a separate,
empty context reads the last day's changes and the built site against the
corpus, and writes findings here, newest first. It never fixes anything.

Severities: **BLOCKER** (the site is wrong or broken; runs treat as rung 2),
**WARN** (drift or risk; rung 3), **NOTE** (worth knowing, no action forced).

<!-- archive-index -->

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-12](archive/REVIEW-2026-12.md)
- [2026-11](archive/REVIEW-2026-11.md)
- [2026-10](archive/REVIEW-2026-10.md)
- [2026-09](archive/REVIEW-2026-09.md)
- [2026-08](archive/REVIEW-2026-08.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
<!-- archive-index -->
## 2026-12-21

Monday (UTC): the corpus-rot audit (6) and the English copy reading (6b) were NOT done in this run; the last seven days' copy changes were not read. Last 24 hours: reader-judge commits (Wall Fig of Bolar mlr_004 live in Mangaluru), digest, night-run logs; no site or app source changed. Built Mangaluru: no em dashes or banned words; the new tree's story states no unsourced fact, pin from the photograph's GPS, access line honest.
- WARN site/dist/collections/ancient-oaks-of-europe.html and europes-most-remarkable-yews.html: "every coordinate verified" still on the page; about a third of pins are approximate. Hard rule 2 (faked precision). Standing since 2026-12-15, sixth day.
- WARN data/cities/denver.json dnv_001 (Shakespeare Elm): species still "Wych Elm (Ulmus glabra)" while the story doubts the species. Standing since 2026-12-18.
- NOTE data/cities/mangaluru.json: mlr_004 `found_by_reader.date` is 2026-12-21 while the sighting was sent the same night; fine, only noting the city's status is still `needs_curation` with four reader trees and no source for any.
- NOTE APP explore.png (SE, Discover): "Trending this month" shows ranks 1 to 3 on the left with a second column (ranks 4 to 6) clipped at the right edge, so a reader sees a photo and a stray "4", "5", "6" with no title until they scroll sideways. Titles truncate ("The Totteridge Y...", "Santa María del T..."). Look only; for a session.
- Read fine: feed, feedback sign-in sheet, map-bar ("21 trees"), map-full, map-pin (Łódź card); no clipped photos or false counts.

Sunday, no Monday duties. Last 24 hours: reader-judge commits (Harpeth Hills oak live in Nashville, Old Kennett red oak in Chadds Ford), night-run logs, a digest, photo copies; no site or copy source changed. Built Nashville, Chadds Ford and home: no em dashes or banned words. The new Harpeth Hills Oak page builds, its story attributes the girth to a visitor, pin honestly approximate.
- WARN site/dist/collections/ancient-oaks-of-europe.html and europes-most-remarkable-yews.html: "every coordinate verified" still on the page, and the app's collection screen shows the same sentence (collection.png, ancient oaks). About a third of pins are approximate. Hard rule 2 (faked precision). Standing since 2026-12-15, fifth day.
- WARN data/cities/denver.json dnv_001 (Shakespeare Elm): species still "Wych Elm (Ulmus glabra)" while the story doubts the species. Standing since 2026-12-18.
- WARN APP collection.png (SE, Europe's Ancient Oaks): the collection intro on the phone says "every coordinate verified" (same sentence as the web finding above; fixing the collection data fixes both). Hard rule 2. For a session if it needs wording judgement.
- NOTE APP early-adopter.png (SE): the Collected tab shows two "Pending" tiles with blank green placeholder art and no tree name, same as 2026-12-19's finding; still unclear to a reader which trees wait. Likely sweep seed data; look only.
- Read fine: collection-tab, contribute ("Sign in to have your say"), directions, early-adopter-sheet; no clipped photos or false counts.

## 2026-12-19

Saturday, no Monday duties. Last 24 hours: reader-judge and press-machine commits, a digest, the iOS CI split and button-walk change; no site or copy changes of note. Sample of built pages (aachen, adare, adelaide, denver, about): no em dashes or banned words.
- WARN site/dist/collections/ancient-oaks-of-europe.html and europes-most-remarkable-yews.html: "every coordinate verified" still on the page while about a third of pins are approximate. Hard rule 2 (faked precision). Standing since 2026-12-15, fourth day.
- WARN data/cities/denver.json dnv_001 (Shakespeare Elm): still "Wych Elm (Ulmus glabra)" while the story doubts the species. Standing since 2026-12-18; see yesterday's entry.
- NOTE APP collect-send-waiting.png vs collection-tab-full.png: the sheet says "2 photos added to the Wilhelminalinde" (one tree), but the Collected tab then shows two separate "Pending" tiles, both labelled Amsterdam, with generic placeholder art and no tree name. A visitor can read that as two trees collected, and the tiles do not say which tree is waiting. Possibly test-state only (the sweep's seeded data); a session should check with a real offline send. Other five screens (collect-intro, collect-place, collect-ticked, collect-voted, sheet copy) read consistently; no clipped photos, no false counts.

## 2026-12-17 code (full)

Nothing new in the code. (Pattern sweep of force unwraps, `[0]`, `!!`, GlobalScope and `first()` across iPhone and Android, plus the week's diffs to sign-in, HangWatch/TapWatch, MyTrees/Saves/Supa and signin-js; every hit read and guarded. Not a line-by-line read of the whole app: TreeDetail, TreeMap and the website scripts were covered by grep and the week's diffs only.)

## 2026-12-18

Friday, no Monday duties. Last 24 hours: reader-judge commits (Kennett Square ginkgo, Denver Shakespeare Elm photo and plaque, Paris terebinth sign photo), seven species intros, a pagegaps fix. Built site: no em dashes or banned words in the changed pages or species files.
- WARN site/dist/collections/ancient-oaks-of-europe.html and europes-most-remarkable-yews.html: "every coordinate verified" still on the page while about a third of pins are approximate. Hard rule 2 (faked precision). Standing since 2026-12-15, third day.
- WARN data/cities/denver.json dnv_001 (Shakespeare Elm): species field says "Wych Elm (Ulmus glabra)" while the story says the species is unconfirmed and to "read it as an elm". The page contradicts itself; either label the species "Elm (Ulmus sp.)" per "unknown species: publish and ask" or drop the doubt sentence. The story also ends a paragraph on what is not known (Stories rule).
- NOTE data/species/northern-rata.json intro: "the Department of Conservation's sign gives another 13 metres around the base" is ungrammatical ("gives another" reads as a second figure); suggest "gives 13 metres around the base and 800 to 1,000 years".
- NOTE data/species/terebinth.json intro: "sap was the first source of turpentine" is a superlative with no source named in the file; "That is why the City of Paris classes..." is a bridge claim (a shrub species being rare in tree form is not the Paris register's stated reason). Blueprint P-rules / no bridge claims.
- NOTE APP city.png / city-map-full.png (Aachen): the one-tree place is headed "The one tree" under "1 tree"; reads as a title rather than a section label, and the place shows an "ambassador" banner and a "Plus" prompt above/below a single row. For a session, not a night run.
- NOTE APP collect-describe.png (Amsterdam, new tree): the top half of the screen is an empty white hero above "A tree in Amsterdam", with nothing saying a photo goes there. A person sees a blank block; may be a sweep artefact (photo not loaded), worth a look by a session.
- NOTE APP collect-compare.png / collect-identify.png: the Wilhelminalinde row says "It is not certain which lime this is" in the find-it line, yet the "This is the one" button invites a confident match; copy says "in our database" (PRODUCT_COPY register). For a session.
- NOTE health: iOS app red on its schedule 3 runs in a row; already rung 2, not re-diagnosed.

## 2026-12-17

Thursday, no Monday duties. Last 24 hours: reader-judge, night-run log and run-health commits, a smoke_test.py flag change, one "record when each page last changed" script change; no city data, site or app source changed. Built site: no em dashes in any html; banned words appear only inside source URLs (Connemara, Tsitsikamma, Los Angeles), not in prose.
- WARN site/dist/collections/ancient-oaks-of-europe.html (and europes-most-remarkable-yews.html): "every coordinate verified" is still on the page, while 2018 of 5554 pins are approximate. Hard rule 2 (no faked precision). Standing since 2026-12-15, not fixed.
- NOTE health: the session-start brief shows iOS app red on its schedule 3 runs in a row and smoke red once; already rung 2, not re-diagnosed here.
- NOTE APP visitors.png (SE): "New from visitors" was captured as a header, one line of copy and a spinner on an empty page; if the sweep waited for the feed this is an empty state with no words, if not it is only a capture timing. Look only.
- NOTE APP city.png (SE, Aachen): the sheet says "1 tree" and then, a few lines below, a section titled "The one tree" over the single row; the count is said twice. Look only.
- NOTE APP collect-compare.png (SE): "Nobody has established which lime it is, so tell us if you know." is a sentence about our own data gap on a sheet whose one button is "This is the one"; the ask and the control do not match (a reader cannot "tell us" here). Look only.
- NOTE APP collect-describe.png (SE): a tree being added shows a blank white block of about half the screen above "A tree in Amsterdam", with no photograph or placeholder, so the page opens on emptiness. Look only.
- city-map-full.png and collect-away.png read fine.

## 2026-12-16 compliance

Nothing new. No open rows. Checked this week's changes: Cloudflare in front of the site and photos from Supabase storage (both named on the privacy page, dated 10 December 2026), the sign-in code and link changes (no new data), the description field in Edit tree (public text, same as notes), Translate under a note (phone-side on iPhone; the web link is a tap that opens Google Translate with the public note), the new mailed-photo permissions (real yeses quoted), no new tables. privacycheck.py passes.

## 2026-12-16

Wednesday, no Monday duties. Last 24 hours: New Zealand write pass (none publishable), 64 vendored photographs, walking routes, ambassador mail, then log and run-health commits; no site or app source changed. Read dunedin/royal-oak-of-dunedin.html, dunedin/tallest-tree-in-new-zealand.html and auckland/parnell-pohutukawa.html built: no em dashes, no banned words. Standing WARNs from 2026-12-15 (Miami baobabs "writer must not invent any", "every coordinate verified" in collections, Bryn Coed causal claim) were not re-grepped today; assume still present.
- NOTE APP tree-nophoto.png (SE): the title names two trees ("The Caucasian Wingnut and Weeping Silver Lime of Waldeckpark") but the facts card shows one age, one girth and one species (Caucasian Wingnut), so the lime has no row and the numbers read as belonging to both; a person would wonder which tree the 4.67 m is. Look only (hard rule 2, no faked precision).
- NOTE APP tree.png / tree-nophoto.png (SE): "Add a photo" appears twice on a photo-less tree (the card and the camera button in the bottom bar), and once more as a pill on a tree with a photo; a control with two homes on one screen. Look only.
- NOTE APP signin-wall.png, signin.png, species.png, species-pick.png: no contradiction found.


Nothing new. No open rows. Checked this week's changes: Cloudflare in front of the site and the AI-crawler block (privacy page names it, terms say the collection is ours), photos served from the Supabase bucket (named), the mail-consent box and Email switches (privacy page updated, off until the SQL is pasted), hearts and our answers on notes and on every feed post (Activity shows only public profile names; no new data), sign-in mail link to our own /auth (no new processor), mailer fixes (batch share, malformed address; no new recipients).

## 2026-12-15

Monday, but the corpus audit (6) and the copy reading (6b) were again not run (budget kept small): they are owed, not clean. Last 24 hours: reader trees (Franklin, Tennessee fwo_001, a Melbourne elm photo), 19 vendored photographs, walking routes, then log and run-health commits; no site or app source changed. Read franklin-tennessee/wise-old-oak.html built: no em dashes, the photograph is present, the council's claims are attributed ("the council says older"), the reader's estimate is stated as theirs, access says hours are unconfirmed. Standing from earlier entries, grepped today, still present (replacements as in the 2026-11-21 entry):
- WARN miami/baobabs-of-collins-park.html "writer must not invent any": public copy narrates process.
- WARN "every coordinate verified" still in api/browse.json, collections/ancient-oaks-of-europe.html, collections/europes-most-remarkable-yews.html (hard rule 2, pins are approximate); fix belongs in the collection data.
- WARN bryn-coed/white-oak-of-bryn-coed.html "so it grew out instead of up": causal claim without a source.
- NOTE franklin-tennessee/wise-old-oak.html: "That would put it here before Franklin was" leans on "more than 350 years" from one registry page; fine as attributed, look only.
- NOTE APP search.png (SE): with the keyboard open the floating tab bar and camera button sit over the third result and the keyboard's top edge, so a result row is half hidden behind it; a person would notice. Look only.
- NOTE APP review-ask.png (SE): "Are you enjoying Ancient Trees?" fires on a bare map with no trees visited; fine as a convention, look only.
- profile-signed-in, refused: no contradiction found.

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

