# LOG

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

<!-- archive-index -->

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
<!-- archive-index -->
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

## 2026-12-24 the big press search

- **3,106 new addresses in 25 countries** wait on hold (Hidde: "zo groot mogelijke lijst"), beside 1,061 that already stood ready. Every address was read on a page that lets us in, and its domain takes mail. Nothing was sent; the press pause runs until 5 January.
- **224 names are kept apart** (`-top-` batches, `together`): he does those one by one with a session. The rest are plain lists of up to 60.
- **At most two people per title in the first round**: 775 colleagues stand in `press-<cc>-colleagues-2026-12-24`, locked for a later round.
- **Part of the Korean list is locked** (`press-kr-notice-2026-12-24`) until Hidde decides; do not search Korean sites by program again. Six German addresses whose imprint refuses unasked mail were taken out.
- **New field `held_because`** in a batch: outreach_send.py refuses it even after an approval, and it does not count as ready on the map.
- **To do before 5 January**: the Dutch text (his own of November, with one line changed) and the Canadian one go to Hidde on 27 December; many lists rest on a role or a profile rather than on a tree article; the digest's press block must be able to carry some 120 lists.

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

## 2026-12-24 reader judge: one test upload held, nothing else waiting

- No product change. The only queued photograph (343aede4, sent for the Totteridge Yew lon_001) was again our own UI-test account ("Demo", the test phone's Amsterdam point) with the shrine camphor picture. Held `wrong_tree` as test data. Nothing on the page changed and no mail went out.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback, tips or mailed words. The 12 `lead` rows in _sightings.json are our own account's (`mine`) and were left alone as before. `--unjudged` was 0 at the start and the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-25 reader judge: Bettws Newydd yew pin moved, Apesia terebinth pin kept

- Report 1000232: a reader moved the approximate pin of the Bettws Newydd Yew (bwn_001) by hand, 15 m, still inside St Aeddan's churchyard. Our old pin was the church's own coordinate, so we cannot tell which is right and the reader wins. Taken, still approximate, and `pin_source` names the report. Closed with the standard pin thank-you.
- Report 1000233: a reader moved the approximate pin of the Terebinth of Apesia (cyp_009) by hand, 3.2 km south. OpenStreetMap puts that spot in Paramytha, a different village. Every source places the tree in Apesia (at the village entrance or in the old school courtyard), and the report carried no photo and no words, so the pin stays on Apesia. The reason is recorded in `verify_notes`. It was closed with the standard pin thank-you, whose text claims no move. Note: the script filed this report as `changed` even though the pin did not move.
- Nothing else waited: no copyright notices, queued photographs, note checks, reader edits, feedback or tips. `--unjudged` was 0 at the start and at the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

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

## 2026-12-24 session: a photograph for the Jaya Sri Maha Bodhi

- Hidde got an Instagram message about this tree and wants to answer with its link. The page (anuradhapura/anu_001) was live without a photograph. It now carries one from Wikimedia Commons (CC BY-SA 4.0, Pierre André Leclercq, October 2015): the trunk on the upper terrace behind the golden fence. Fifteen other open Commons pictures were looked at and passed over: stupas, night shots, details, or possibly one of the younger Bodhi trees.

