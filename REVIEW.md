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
## 2026-12-26

Last 24 hours: reader-judge data commits (Bartonville btv_001, Katikati merge, pins, mail replies) plus digest and log files. Yesterday's two meta-description WARNs are fixed in the build (Lyon plane now "132-year-old", Cathedral Grove now "An 800-year-old").

- NOTE, btv_001 hero photograph is 194 by 227 px (data/cities/bartonville.json, built bartonville/omg-tree-of-bartonville.html): the hero `<img>` has `sizes="(max-width: 900px) 100vw, 450px"` and a single 194w candidate, so it is upscaled to full phone width and will look soft. CLAUDE.md says a reader's photograph is never refused on the light score, so it ships rightly; the fault is only presentation. Also served from the Supabase storage host, not ancienttrees.app (the session brief's "2 photographs not on our own domain" is this class; "A photograph loads at the size it is shown" and vendoring rules). No rule broken; tell the reader judge to swap in a larger frame if the reader sends one.
- NOTE, the tree page and place page for bartonville carry no em dashes, banned words or private location; access says honestly it is a private ranch seen from the road (hard rule 10 holds).

App half (six iPhone SE screenshots: tree, visitors, city-map-full, city, collect-away, collect-compare):
- NOTE APP, visitors.png ("New from visitors") shows only the title, its one-line subtitle and a spinner on an otherwise empty white screen. If that is the real state at capture time it is the sweep catching a load, but a person on a slow network sees an empty page with no timeout or empty-state line; check the Faults.swift `-fault=slow` and `-fault=offline` frames for this screen (QA: "Every button answers", Faults.swift).
- NOTE APP, city.png and city-map-full.png are the same frame (Aachen, "1 tree in Aachen"); the sweep's "full" variant did not expand the sheet, so the full-height city list is not actually being looked at for this city.
- NOTE APP, collect-compare.png: the "How do I find it?" text for the Wilhelminalinde ends "It is not certain which lime this is." That closes a recognition line on what is not known (CLAUDE.md Stories: "Never end on what is not known"); it is also the one place a collector is asked to confirm a trunk, so the doubt is arguably the point. Judgement call for a session, not a fix.
- No contradictions found on tree.png (long title wraps to three lines but is not clipped; stats, Seasons "1 of 4" and the three bottom buttons are consistent) or collect-away.png ("Add a tree" sheet copy matches its two buttons).



Last 24 hours: reader-judge data commits only (Tannay tny_001, Arambol arl_001, West Wollongong wlo_001, Cathedral Grove cgv_001, Butchart Gardens vic_013). The five built tree pages have no em dashes and carry their photographs under the reader licence with no name. The findings below sit in the shared meta-description code and show on those pages too.

- WARN, meta description states a planting year as an age, on 41 built pages (site/src/lib/tree-copy.ts:208-211): the age is the first 2-to-4 digit number in `age_estimate`, so "planted 1894" or "from the register's planting band of 1890 to 1900" becomes "A 1894-year-old London Plane in Cordeliers, Lyon" (site/dist/lyon/plane-tree-of-place-antoine-rivoire.html; also "A 1811-year-old Bur Oak" in Paris, "A 1930-year-old Baobab" in Oahu, "A 1822-year-old Cedar" in Bad Homburg). That is the SERP snippet and og text, a false claim of age in the first sentence (hard rule 2, fabrication by parsing; CLAUDE.md Register checks: "a year in an age column"). Suggested: take the age only from a number followed by "year", never a four-digit number starting 18, 19 or 20, and prefer the leading figure of a range.
- WARN, wrong article in the same meta description, 69+ pages (site/src/lib/i18n.ts:1454 `metaLead`, `/^(8|11|18|8\d)$/`): the test matches only the exact strings 8, 11, 18 and 80 to 89, so "A 800-year-old Coast Douglas-fir in MacMillan Provincial Park, Cathedral Grove" (the page that went live today, cathedral-grove/big-tree-of-cathedral-grove.html) and "A 850-year-old", "A 180-year-old" (21 pages) ship with "A". Spoken, "eight hundred", "eighteen hundred" and "eight hundred and fifty" take "an". Suggested: `/^(8|18)\d*$/` on the leading digits, with 11 only for exactly 11 and 11000 and up read case by case. (The 2026-09-08 comment in that function says this exact class of fault was found once before.)
- NOTE, tannay place intro (data/cities/tannay.json, built tannay/index.html redirects to the tree, so it is not shown): "A visitor sent it to us. We have no official measurement or planting date for it yet; if you know its history, tell us on its page." narrates our process and ends on what is not known (CLAUDE.md Stories: "Never end on what is not known"; "Public copy never narrates our process"). The meta_description repeats "sent by a visitor". Harmless while the place has no page; rewrite before it gets one.

App half (six iPhone SE screenshots: signin-wall, signin, species-pick, species, stats, tree-nophoto): nothing found. Each screen is consistent with itself, its title matches its tab, counts shown ("3 on the map", "4 collected", "6 photos") are plausible against their lists, and the Leaderboards card is the "coming soon in Plus" card the 2026-12-22 profile-stats ruling allows, with no price.

## 2026-12-24 code (full)

- APP-CODE-unused-topspecies, ios/AncientTrees/AncientTrees/Screens/MapTab.swift:1647: MapTab.topSpecies is never read.

Coverage note: a pattern-led pass, not a line-by-line read. Checked force unwraps, first() and [0] on Android and iPhone, SwiftUI computed properties that run on every redraw, and listener handling in the website scripts (soft-nav records and removes them, so no double listeners). All clean. The largest files (TreeDetail.kt, MainActivity.kt, Discover.kt, signin-js.ts, map-page-script.ts) were not read whole.

## 2026-12-24

Last 24 hours: one data commit (Chiang Mai cnx_001 gets a second reader photograph in the gallery, the lead unchanged), plus the Android/iOS adding-a-tree work from 12-23. Built chiang-mai.html and its yang na page: no em dashes, the new photograph is a reader's, all rights reserved, with no name printed, as the 2026-09-04 rule requires.

- WARN APP signin-email.png (sign-in sheet): the toggle "Weekly tree mail and updates" offers a mail that does not exist yet. The 2026-12-23 compliance entry records the weekly tree mail as off until Hidde's word. Hard list / CLAUDE.md "promising what is not there"; either the toggle waits until the mail does, or the label says what is actually sent. FOR HIDDE only if he wants the toggle kept as an opt-in collected ahead of the mail.
- NOTE APP search.png: the tab bar and Add button float over the iOS keyboard-tip sheet ("Speed up your typing...") in the SE sweep. This is the simulator's first-run keyboard dialog, not our screen; the sweep could dismiss it so the search state is seen clean.
- NOTE APP profile.png and refused.png: Settings shows Location "On" while the refused sheet (location off) is the same session's other state. Different sweep states, no contradiction on a single screen.

## 2026-12-23 compliance

- profile-numbers-page-not-on-privacy (session): the new numbers page behind a profile (countries, species, oldest trees, most popular contribution, Plus leaderboard waitlist card) is not named in the privacy page's profile paragraph or waitlist sentence (GDPR art. 13).

Checked and fine: notifications through Apple and Firebase (named, privacy page dated 22 December), quiet-ambassador mails (our own ambassadors, reset by any sign), welcome mail without unsubscribe (sent once, expected), weekly tree mail off until his word, no new tables beyond what privacycheck.py covers (it passes).

## 2026-12-23

Wednesday, no Monday duties. Last 24 hours: reader-judge commits (Hollywood fig lax_034 live, two photographs and the National Trust plaque added to the Castlemaine stone pine cmn_002), appfit and walk-test changes, digest and lastmod data; no site or copy source changed. Built Castlemaine: no em dashes or banned words; cmn_002's story states only the plaque's register listing, the 80 m figure matches the pins (about 83 m), the visitor's age is labelled as theirs, and the sign photograph sits in the gallery, not the lead.
- WARN site/dist/collections/ancient-oaks-of-europe.html and europes-most-remarkable-yews.html: "every coordinate verified" still on the page; about a third of pins are approximate. Hard rule 2 (faked precision). Standing since 2026-12-15, eighth day; the app's collection screen carries the same sentence.
- WARN data/cities/denver.json dnv_001 (Shakespeare Elm): species still "Wych Elm (Ulmus glabra)" while the story doubts the species. Standing since 2026-12-18.
- NOTE site/dist/castlemaine.html: the cards read "Stone Pine · 150 years" and "River Red Gum · 530 years". The first is a visitor's guess and the second is "more than 530" by the National Trust's estimate; the card drops both qualifiers. Hard rule 2 (never sharpen a vague source); the tree pages themselves say it correctly.
- Read fine (APP, SE): own-tree ("Pending"), people (Find people), photo-viewer (credit "Śryż (CC BY-SA 4.0)" shown), place-pin ("Where is it really?"), profile-edit, Settings (profile-signed-in); no clipped photos, contradictions or false counts.

## 2026-12-22

Tuesday, no Monday duties. Last 24 hours: reader-judge commits, quiet night-window logs, a digest, photo copies, and one source change (a603d4007: tree story shown whole up to 150 words, past that five lines and Read more). The change reads correctly in TreeDetail.astro (button only rendered when storyLong; script folds only `[data-long]`). Built El Hierro, Franklin, Derby, Ekero, Oswestry, Fish Lake: no em dashes or banned words.
- WARN site/dist/collections/ancient-oaks-of-europe.html and europes-most-remarkable-yews.html: "every coordinate verified" still on the page; about a third of pins are approximate. Hard rule 2 (faked precision). Standing since 2026-12-15, seventh day; the app's collection screen carries the same sentence.
- WARN data/cities/denver.json dnv_001 (Shakespeare Elm): species still "Wych Elm (Ulmus glabra)" while the story doubts the species. Standing since 2026-12-18.
- Read fine (APP, SE): map (Amsterdam, "21 trees"), own-tree-only ("Only in your trees"), own-tree ("Pending"), people (Find people), photo-viewer (credit "Śryż (CC BY-SA 4.0)" shown, as the licence requires), place-pin ("Where is it really?"); no clipped photos, contradictions or false counts.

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
