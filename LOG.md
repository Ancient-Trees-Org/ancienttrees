# LOG

<!-- archive-index -->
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
<!-- archive-index -->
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

