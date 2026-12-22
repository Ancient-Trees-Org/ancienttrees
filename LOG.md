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
## 2026-12-18 session: a place can have several ambassadors, in the mails too

Readers with three live trees in a city now get a real question to become its ambassador, also where somebody already is (Hidde: "cities can have multiple ambassadors so fix that ruling", "het systeem moet beter"). Until today the most active readers got one P.S. line on their first day, or nothing at all when the city had an ambassador. A no is recorded and never asked again. The story is in DECISIONS.md.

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

## 2026-12-19 reader judge: a big plane on a Rome junction, a sunny photo of the Westbury Garden plane

- New tree live: **The Plane on Via Matteo Bandello** (rome/rom_035), sent through the app by the reader who photographed the Viale Jonio plane (rom_025). It is a different trunk, 793 m away: tall and leaning, where rom_025 is squat and forks low. The pin comes from the photo's GPS, and the street sign in the frame names the corner. The 5 m girth is the reader's and stays in the story as theirs. The lead photo shows the whole tree in autumn colour. One further photo went in the gallery; the other was the same file twice and stayed out. The Italian overlay has the tree and its count is now 33 others. App titles done in all seven languages.
- A reader's sunny winter photo of **The Plane of Westbury Garden** (bradford-on-avon/bfa_001) went into the gallery behind our river-side lead. The same hooked side limb shows in both, and the blind look agreed.
- Nothing else waited: no copyright notices, open reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-19 reader judge: a yellow buckeye at Old Kennett Meetinghouse

- New tree live: **The Yellow Buckeye of Old Kennett Meetinghouse** (chadds-ford/cdf_005), sent through the app by the same reader who sent the hemlock, tulip tree and cedars there. The photograph shows the whole tree; the species comes from the tag on its trunk; the girth (3.25 m) is the reader's own measurement. The pin was placed by hand, so it is approximate (42 m from the cedars, which the reader says stand across the lane). Its three further photographs are in the gallery and the tag photo is marked as a sign. The Chadds Ford intro now names it (trimmed to stay under 100 words). The app titles are done in all seven languages.
- Nothing else waited: no copyright notices, queued photographs, open reports, note checks or reader edits. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-19 night run, seventh attempt: shipped nothing, same state

- Pulled, no claims standing, 0 READY leads. Pending research files are stale or duplicates of live trees; the two genuine ones (taiwan, wexford: one tree each) are below the six-candidate floor and Taiwan's sits within 50 m of a live tree. Health's only red is the same two app BUG rows (Perth count waits on the reader, zoom discoverability is a UX row for Hidde). Nothing workable.

## 2026-12-19 night run, sixth attempt: shipped nothing, same state

- No claims standing, 0 READY leads, `passcheck.py --pending` lists only stale research files and duplicates of live trees (own research is paused). Health green, no red cells. The two open code-audit rows are a reader-confirmation wait and a UX row, neither a run's. Nothing workable.

## 2026-12-19 night run, fifth attempt: shipped nothing, same state

- Resolved a rebase conflict (sighting-queue.json took the empty queue, LOG.md kept both entries). No claims standing, 0 READY leads, the 470 "awaiting a writer" are almost all stale research files. Own research is paused; recognise --stuck and reader_words have nothing. health.py's only red is two open app BUG rows: one waits on the Perth reader's confirmation, the other (zoom discoverability) is a visible UX change and waits for Hidde.

## 2026-12-19 reader judge: the Plane of Viale Jonio in Rome gets its first photographs

- **The Plane of Viale Jonio** (rom_025), Rome's second-thickest registered plane, had no photograph. A reader sent four from the app, taken 8 December, 7 m from our pin. The lead now shows the whole tree: its swollen trunk at the traffic lights where it forks into two big limbs. The other three show the same trunk from closer, with the same bulges and the same traffic light, and are in the gallery. All are filed as green (season_seen). It is not a new tree, so it needs no new titles.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, tips, feedback or readers' words. The 12 old `lead` rows in _sightings.json are our own account's photographs, left alone as before. `reader_backlog.py --unjudged` read 0 at the start and at the end. qa `--source-only`, preflight (0 problems) and i18ncheck are clean.
## 2026-12-19 night run, fourth attempt (22:46 window): shipped nothing, same state

- Read the 5 new tree notes (none on the closed list) and marked them seen. `reader_backlog.py` shows nothing late, so rom_025's photograph stays with the reader judge. `leads.py --ready` 0, `reader_words.py` 0 notes waiting (3 mail sentences await the sender's yes), `recognise.py --stuck` empty, enrich says nothing to do. health.py red only on the same two open app bug rows (Perth count awaits the reader; photo zoom is a visible UX change, Hidde's word). Open SPEED and CODE rows are Swift work that cannot be built or tested on this runner. Own research paused, so no verify pass.

## 2026-12-19 night run, third attempt: shipped nothing, same state as the second

- Re-checked in order: no claims, `leads.py --ready` 0, pending has only taiwan (1) and wexford (1), `recognise.py --stuck` empty, health.py red only on the same two open app bug rows (Perth count awaits the reader; photo zoom is a visible UX change, Hidde's word). Own research paused. Nothing dispatched because nothing met the floor.

## 2026-12-19 night run, second attempt: shipped nothing, nothing was workable

- No claims standing. `leads.py --ready` is 0. `passcheck.py --pending`: every verified file is either stale (already published) or flagged as a duplicate within 50 m or an id clash with a live tree; the only clean ones are taiwan (1, also flagged) and wexford (1), under the six-candidate floor. Own research is paused, so no verify pass.
- health.py is red only on two open app bug rows: the Perth count (fix and test in, waiting for the reader) and zoomable photographs (UX, Hidde's word). Neither is a run's to close.
- The 8 Sydney photographs are the reader judge's (rung 1), not the night run's.
- Left for a later run: the duplicate-flagged research files (about 30) need a hand check and folding into leads marked duplicate.

## 2026-12-19 reader judge: Waterford pin report thanked, pin kept

- Waterford report 1000223 (wrong location, People's Park Fennessii Oak, wtf_001), left open by the previous run while a detail might follow: still no coordinate, grid reference or words 19 minutes on. Our pin is the Heritage Trees of Ireland register point inside People's Park, so there was nothing to move it to. I closed it with the standard pin thank-you, which claims no move. If a detail arrives later, the row opens again.
- Nothing else waited: no photographs, no new trees, no tips, no feedback, no note checks, no reader edits and no copyright notices. reader_backlog --unjudged is empty at start and end.

## 2026-12-19 reader judge: the Children's Fig and the strangler fig in Sydney get their first photographs

- The same reader went on through the Royal Botanic Garden and sent 8 more photographs of two trees that had none:
  - **Children's Fig** (syd_012): their photograph of the whole fig on its lawn leads. Its approximate pin moved 37 m to the reader's GPS fix and is now confirmed. The last line of the story, which said the pin was unchecked, is gone. The garden's warning sign on the fence went into the gallery as a sign.
  - **Strangler Fig** (syd_017): their photograph of the whole tree alone on its lawn leads, with the garden's label visible on the trunk. A close-up of that label went into the gallery. It reads *Ficus watkinsiana*, Strangling Fig, so the species is now settled at this trunk; its text is in verify_notes and the label is listed as a source.
- Four further photographs are held: a whole view of the Children's Fig from another side, two base close-ups and a view up the strangler's stems. I could not find one feature to match in each pair, and the blind look said cannot_tell three times. For Hidde: four photo questions are in the digest (data/photo-questions.json). The photos stay held until he answers.
- Waterford report 1000223 (wrong location, People's Park Fennessii Oak) **stays open**. It came in 14 minutes before this run with no detail, coordinate or words, and its "report detail" row may still follow. Our pin is the register's approximate one, so nothing can move yet. The next run takes it.
- No open note checks, reader edits or copyright notices. reader_backlog --unjudged is empty at start and end. Twelve old `lead` rows in _sightings.json are owner-account or September photos that the inbox does not count. I left them as they are.
## 2026-12-19 night run (22:11 UTC window): nothing to take, nothing changed

- No tree or page changed. Own research is paused, nothing is ready to write, and the 470 "awaiting a writer" trees are stale files, duplicates, or trees with a held id. I did not dispatch an agent for them.
- Rung 1: the 8 Sydney photographs (syd_012, syd_017) are the reader judge's. Nothing a reader sent is late.
- Rung 2: health.py has one red, the app bugs. The Perth tree-count row has its test and waits for the reader to confirm. The zoomable-photographs row is a UX call and waits for Hidde.
- Rung 4: press mail is quiet until 2027-01-05 and many batches already wait, so no sourcing.
- No command was refused.

## 2026-12-19 reader judge: three Royal Botanic Garden trees in Sydney get their first photographs, and the lilly pilly turns out to be from 1828

- One reader walked the Royal Botanic Garden and sent 12 photographs of three trees that had none. Each page now leads with their photograph of the whole tree:
  - **Altissima Fig** (syd_018): the wide, low fig on its lawn.
  - **Black Booyong** (syd_019): the tree on its plank buttresses beside the path.
  - **Weeping Lilly Pilly** (syd_020): its two stems in the Palm Grove. Its approximate pin moved 6 m to the reader's GPS fix and is now confirmed.
- Four close-ups went into the galleries:
  - the fig's roots, with its label;
  - the booyong's buttresses, with its label;
  - the booyong's label;
  - the lilly pilly's label.
- **The garden's labels changed what the pages say.**
  - The lilly pilly's label says this tree is one of several in the Palm Grove planted in 1828 from material Charles Fraser and Allan Cunningham collected on the Brisbane River. Its story used to say nobody knew whether it was one of the 1820s originals. It now opens with the label's fact, and its age is "about 198 years, planted in 1828 by the label on its trunk".
  - The booyong's story now opens with the line on its label from Mary Burrows and gives the label's spelling of the name.
  - The fig's story no longer calls its species identification uncertain.
  - All three labels are copied word for word into `verify_notes`, and each label is listed as a source.
- **Five photographs are held, and they are questions for Hidde in the digest** (`ask_hidde.py`): 2 of the fig, 2 of the booyong, 1 of the lilly pilly. I read each as the same tree as its lead. In two rounds, the blind look could not match a fork or limb between these nearer views and the wide leads, so each is held as `doubt_photo` until he answers. No mail to the reader.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` read 0 at the start and at the end. qa `--source-only`, preflight (0 problems after one fix to a sentence of mine) and i18ncheck are clean.

## 2026-12-19 reader judge: the black cherry on North Mill Road live in Kennett Square

- New tree: **The Black Cherry of North Mill Road** (kennett-square/kns_002). It's a reader's tree, sent by the same person who sent today's Chadds Ford and Kennett trees. It stands alone on a farm-field bank beside a country lane north of Kennett Square, and its trunk is about 4.8 m round by their measure. Their photograph leads the page. A black-and-white shot of the same tree and a close-up of its roots are in the gallery. A Street View screenshot they included stays off (`screenshot`). The pin was placed by hand, so it is approximate, and access says it is seen from the road. Kennett Square now has two trees: its intro, meta, question text and FAQ cover both. The title is in seven languages.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` read 0 at the start and at the end. qa `--source-only`, preflight (0 problems) and i18ncheck are clean.

## 2026-12-19 reader judge: one test photo from our own account, held

- The only thing waiting was a photograph from our own test account ("Demo", GPS in Amsterdam), sent against the Totteridge Yew (lon_001). It shows a big camphor on a shrine mound, not the yew, so it is held as `wrong_tree`. Our own photos are never published. Nothing on the site changed.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or feedback. The 12 open leads in _sightings.json are still our own account's old photographs, left alone as before. `reader_backlog.py --unjudged` read 0 at the start and at the end. qa `--source-only`, preflight (0 problems) and i18ncheck are clean.

## 2026-12-19 night run, fourth attempt: nothing to ship, same findings

- Pulled, no claims, 0 READY leads, prepare.py BACKUP names nothing (own research paused; the 470 "awaiting a writer" are stale or duplicate research files, not new work). Health red is still only the two open app bug rows (Perth count waits on the reader; zoom discoverability is UX, his). Code-audit has no open BUG/SPEED/CODE row a run may take. Shipped 0 trees, changed nothing.

## 2026-12-19 night run, third attempt: nothing to ship, checked again

- Pulled, claims empty, 0 READY leads, `enrich.py --next` nothing, `recognise.py --stuck` 0, `pagegaps.py` only junk species ("not established", "Unknown"), `reader_words.py` 3 mail sentences waiting on the sender's yes. Photo shortlist offers one Commons CC BY-SA 2.0 candidate (Kalaloch), which the CC 4.0-only rule refuses. Health red is the same two deliberately open app bug rows. Shipped 0 trees, changed nothing.

## 2026-12-19 night run, second attempt: nothing to ship

- Pulled, claims empty, 0 READY leads, prepare.py names no workable pass (own research paused). Health: only the two red app bug rows, both deliberately open (Perth count waits on the reader; zoom discoverability is UX, his). Shipped 0 trees, changed nothing.

## 2026-12-19 night run (window from 20:11 UTC): four park intros

- **Rung picked**: 9, page gaps. Readers, health and published-wrong had nothing for a run; the two red app bug rows are blocked (Perth tree count waits on the reader, pinch-to-zoom discoverability is UX and his). Own research is paused, 0 READY leads, and the 470 "awaiting a writer" are almost all stale or duplicates of live trees under other ids (passcheck --pending).
- **What changed**: park pages written for Royal Botanic Gardens Victoria (Melbourne, 8 trees), Cantonspark (Baarn, 6), Jardin des Serres d'Auteuil (Paris, 5) and Jephson Gardens (Leamington Spa, 5), each from its own trees. `pagegaps.py` counted app-only trees toward a park, so it listed Sydney and Adelaide as gaps that cannot build (only 2 and 0 web trees); it now uses `park_groups.renderable`. Sydney and Adelaide drafts wait in out/tmp until their trees get web pages.
- Not touched: Dependabot branches (a session merges those), the two unvendored photos (daily photos.yml). Press batches stay quiet until 2027-01-05.

## 2026-12-19 session: Rob McBride is ambassador for Ellesmere

- His Winnie the Pooh Oak (ellesmere/ell_001) is live, and Hidde's mail of 18 December promised him the badge once the first tree was on. Granted without the standard mail; a reply to him is drafted and waits for Hidde's yes. Oswestry follows when the Aston Oak has a spot.

## 2026-12-19 session: both new builds looked at, and the red Android share test

- **Live, strangers only**: iPhone 1.0.8 (build 52) 49 phones, 0 crashes, 34 of 41 signed in at the wall; Android 16 88 phones, 0 crashes, one 6 s hang that came back, 39 of 43 signed in. Nothing asks for a pause; Apple's phased release is on day 3 of 7.
- **The red "Share your photo" test was the test's fault, not the button's.** It scrolled the button only to the screen's foot (bottom at 640), where Collect, Save and Take me there lie over the page from 560, so the tap hit or missed them by a few pixels. ShareOwnPhotoWalk now scrolls on until the button stands above the bar and fails if it cannot. No product change. Passed twice at CI's screen size; the old test passed there too, so the red itself was not reproduced, only the overlap measured.

## 2026-12-19 session: an article about old trees in general no longer counts as news about us

- The digest's "Where did they come from?" showed an Artsy exhibition of paintings as an article about us. Google matched the ordinary words "ancient trees" beside Artsy's own "Get the app". Hidde saw it was not about us.
- `press_watch.py` now leaves an alert out when Google's snippet has "ancient trees" only in lowercase and never our name, address or Hidde's name. When the snippet does not hold the words at all, the article still shows. Tested in its selftest; the Artsy item is marked `not_us`.

## 2026-12-19 reader judge (19:46 UTC): King Oak photograph held as a screenshot; empty Ruth Witness Tree report closed

- Nothing changed on the site. `reader_backlog.py --unjudged` read 0 at the start and the end. There were no copyright notices, leads, note checks, reader edits, tips or feedback.
- **King Oak, Tullamore (tlm_001), sighting caf63462**: held as `doubt_photo`. The file is a screenshot of a phone's gallery app, with the status bar, the gallery buttons and a strip of thumbnails around the picture. The picture itself is a big summer oak with heavy spreading limbs, which fits the King Oak, and it would be the tree's first photograph. A screenshot waits for its maker's yes. The reader only added it to their own collection, so there is no submissions row and `hold_reply.py` sent no mail.
- For Hidde: the King Oak photograph (sighting caf63462) looks like the reader's own gallery photo. If they send the original from the app, or tell us they took it, it can go up as the tree's first photograph.
- **Report 1000222** on the Ruth Witness Tree (franklin-tennessee/fwo_005) was still an empty "something else" chip after 76 minutes, so it is closed `holds` with no mail. The earlier note for Hidde about this reader stands.

## 2026-12-19 reader judge (18:42 UTC): nothing to judge; the Ruth Witness Tree's empty reports are its own adder's

- Nothing changed on the site. `reader_backlog.py --unjudged` read 0 at the start and the end. There were no copyright notices, sightings, leads, note checks, reader edits, tips or feedback.
- **Report 1000222** on the Ruth Witness Tree (franklin-tennessee/fwo_005) is still an empty "something else" chip, 12 minutes old. It stays open for an hour in case the detail follows, as with the earlier ones.
- **A pattern:** all five empty "something else" reports on this tree (1000217 to 1000220, now 1000222) come from the same account, the reader who added the tree on 12-18. Detail does arrive on other readers' "something else" reports (1000208, 1000210), so the field works. This reader seems to want something changed on their own tree and is not getting as far as typing it. Two guesses from the page: the subdivision name (their note gives a different name from the one in the Tennessee Urban Forestry Council source we used), or the `access` line saying we do not know whether the park is open.
- For Hidde: the adder of the Ruth Witness Tree has tapped "something else" five times over two days without typing anything. A short personal mail asking what they want changed (or pointing them to Edit tree, since it is their own tree) would settle it. No bug was filed, because they have not said anything fails.

## 2026-12-19 reader judge: nothing to judge, one report left open

- `reader_backlog.py --unjudged` read 0 at the start and the end of the run. No copyright notices, sightings, leads, note checks, reader edits, feedback or new submissions were waiting.
- **Left open:** report 1000222 on the Ruth Witness Tree (franklin-tennessee/fwo_005), a "something else" chip sent at 18:29 with no words yet. The written detail usually follows the chip, so there is nothing to act on or thank for. The next run takes it up once the words arrive, or closes it `holds` if none come.

## 2026-12-19 third attempt: nothing shipped

- READY shelf 0, no claims, own research paused, so nothing to write or dispatch. Deploy: all pushes since the Klippinge fix were skipped and this runner still gets 403 on dispatch, so the fix is not confirmed live; the next scheduled build or knock must carry it. Still open: 2 app BUG rows in data/code-audit.json.

## 2026-12-19 write pass: Horn-Lehe camellia not written, taken off the READY shelf

- **Nothing shipped.** The one READY lead, the Common Camellia at the Botanika in Horn-Lehe (reader tip #2670), cannot ship honestly yet. Its photograph has still not reached the database (`sightings_inbox.py --status`: 0 waiting), and a stranger's tree is never judged blind. A search for a written source on the Botanika's oldest camellia found nothing. The park's oldest plant on record is a Rhododendron calophytum from the 1930s.
- **Changed:** the lead in data/leads/horn-lehe.json now carries `needs_verification` and a `write_pass` note saying why, so `leads.py --ready` reads 0 and no further pass spends tokens on it. Its status stays `lead`, so the reader judge takes it up when the sighting arrives.

## 2026-12-19 second attempt: nothing shipped, shelf checked

- **Shelf:** `leads.py --ready` lists one tree, the Horn-Lehe camellia (reader tip #2670). Its photograph never reached the database, so it cannot be judged blind. It stays with the reader judge. The other 470 "awaiting a writer" trees are stale research files whose trees are already live under other ids (about 60 flagged by `passcheck.py --pending`). Own research is paused, so there was nothing to claim or dispatch.
- **Deploy:** the last real deploy run (17:47) failed; the later pushes were skipped, so the Klippinge fix is still not confirmed live. This runner cannot dispatch deploy.yml (403). The next knock should do it.
- **Open:** 2 app BUG rows in data/code-audit.json are red in health.py. I started none of them.

## 2026-12-19 night run: deploy fixed (rung 2), nothing else this window

- **Breakage fixed:** every site build since the Klippinge oak went live (e3c92c94d) failed with `s.normalize is not a function`. That commit put Klippinge's Japanese name into the `aliases` block of data/city-aliases.json as a list. `aliases` must hold local spelling to English name as strings, and `checkCityNames` in city-aliases.ts throws on a list. I removed the entry and put the name into `search_names.klippinge` (now `["Klippinge", "クリッピンゲ"]`), where the other places keep theirs. Preflight reads 0 problems. The site has been stale since then, because the failing builds left the live version as it was.
- **Not confirmed live:** pushes skip the deploy and this runner's token cannot dispatch it (HTTP 403 on `gh workflow run deploy.yml`). The next scheduled build or knock should carry the fix. If it still fails, the log line to read is the one under "generating static routes".
- **Open, not done this window:** open app BUG rows in data/code-audit.json (2, both found by people) are red in health.py. I started no work on them.
- **Reader work:** `reader_backlog.py` showed nothing late. Three new tree notes (Store Heddinge, Klippinge, Chadds Ford) were read and none fell under the closed list, so none was hidden. They are marked seen.
- **Follow-up:** a script step wrote a search name into `aliases` instead of `search_names`. A preflight check that `aliases` values are strings would catch this before the deploy does.

## 2026-12-19 reader judge: three northern white cedars in the Brandywine burial ground go live

- **New on the site:** The Northern White Cedar of Old Kennett Meetinghouse (chadds-ford/cdf_004). The reader who sent the hemlock and the tulip tree sent this as a photograph of the hemlock, cdf_002. Their four photographs show something else: three thick, stringy red-brown trunks in a row under one evergreen crown in the middle of the burial ground, and the tag on the trunk reads American arborvitae, Thuja occidentalis. So it became `other_tree` and then a tree of its own. It is on their hand-placed pin, kept approximate. The tag goes into verify_notes and sources, and their girth goes into the story as theirs. The whole-group photograph leads. The tagged trunk and the view from under the crown are in the gallery, and the tag photo is marked as a sign. The Chadds Ford intro names the cedars. Titles are in seven languages.
- Six new tree notes were read. None fell under the closed list, and the three that give facts were already closed by an earlier run. No copyright notices, reports, open note checks, reader edits or feedback were waiting. `--unjudged` read 0 at the start and at the end.
- The 12 `lead` rows with no hold in _sightings.json are all from September and October. Most are from our own account and earlier runs already looked at them; this run left them as they were.

## 2026-12-19 reader judge: a beech on a bank of bare roots near Store Heddinge goes live

- **New on the site:** The Root Beech of Store Heddinge (store-heddinge/shd_001) is a new one-tree place on Stevns, Denmark. It was sent by the same reader as the Klippinge beach oak, through the app, with the photograph's own GPS. It is a big European beech beside the path down to the beach at Kulstirenden, with a twin trunk and almost all of its roots lying on the surface of the slope. That is plainly worth the walk. The pin is confirmed on the fix. The place name comes from OpenStreetMap (postcode 4660 Store Heddinge). No register entry or article was found, and the reader gave no age or girth. Their second photograph, from the foot of the tree, shows the same twin trunk and is in the gallery. The lead is the wider frame. Titles are in all seven languages, both photographs are filed as `green`, and city-aliases has the place.
- No copyright notices, reports, note checks, reader edits or feedback were waiting. `--unjudged` read 0 at the start and at the end.

## 2026-12-19 reader judge: an oak on the beach at Klippinge goes live

- **New on the site:** The Beach Oak of Klippinge (klippinge/kli_001) is a new one-tree place on Stevns, Denmark. A reader sent it through the app with the photograph's own GPS. It is a pedunculate oak growing on the shingle beach at Køge Søhuse, by Køge Bay, in full leaf in September. An oak on the beach itself is plainly worth the walk. The pin is confirmed on the fix. The place name comes from OpenStreetMap: postcode 4672 Klippinge. No register entry or article was found, and the reader gave no age or girth, so the story says only where it stands. Its titles are in all seven languages, the place name is in city-aliases, and the photograph is filed as `green`.
- No copyright notices, reports, note checks, reader edits or feedback were waiting. `--unjudged` read 0 at the start and at the end.

## 2026-12-19 reader judge: a twisted beech near Pfungstadt goes live

- **New on the site:** The Twisted Beech of Pfungstadt (pfungstadt/pfu_001), a new one-tree place in Hesse, south of Darmstadt. A reader sent it through the app with the photograph's own GPS. It is a beech with a short mossy trunk, standing on a bank of leaves beside a lane at the edge of the woods, with bare limbs that coil in every direction. It is plainly worth the walk. The pin is confirmed on the fix. The 365 cm girth and the age of about 200 years are on the page as the visitor's. No register entry or article was found. Their second photograph, from the foot of the tree, is the same trunk and is in the gallery. The titles are in all seven languages, and the place name was looked up (city-aliases).
- No copyright notices, reports, note checks, reader edits or feedback were waiting. `--unjudged` read 0 at the start and at the end.

## 2026-12-19 night run: nothing to publish, one enrichment pass closed nothing

- **Changed on the site:** nothing.
- Rung 1: reader backlog clear. The two reader photographs of unmapped trees (Twisted Beech, Klippinge oak) are the reader judge's and were left to it. The Horn-Lehe camellia tip (submissions 2670) still has no photograph in the database, so it stays unjudged.
- Rung 2: health.py is red only on two open app BUG rows. The Perth count row has its fix and test and waits for the reader to confirm. The photo-zoom discoverability row is a visible UX change, so it waits for Hidde. No Xcode here, so neither is a run's.
- Enrichment: a verify pass on copenhagen+budapest (cop_064, bud_015, bud_016; 7 gaps) found no register page, measurement or striking season for any of them. The 7 gaps are recorded as dead ends for 90 days and the claim is released. About 69k tokens.
- Own research is paused and the shelf holds no READY lead of our own (the reader judge has since put the Pfungstadt and Klippinge trees live), so there was nothing to write.

## 2026-12-19 reader judge: the Copenhagen pair by the wood are named Saw-leaf Zelkovas

- **Changed on the site:** The Pair at the Edge of the Wood (copenhagen/cop_064) is now Saw-leaf Zelkova (Zelkova serrata). The reader who added it suggested the name (report 1000221). Their winter photograph backs it: the bare crowns are broom-shaped, with fine upright limbs fanning out from trunks that divide low. Our entry only said "unknown broadleaf" before. The story names no species, so no text needed changing, and no overlay carries this tree. The report is closed `changed`.
- The note check on rln_002 (Grandmother: one of a pair, 450 to 600 years) is closed `holds`. All of it is already on the page.
- No copyright notices, new photographs, reader edits, feedback or tips were waiting. `--unjudged` read 0 at the start and at the end. The 12 `lead` rows with no hold in _sightings.json are our own account's photographs (`mine`), so they are left alone as before.

## 2026-12-19 reader judge: Grandmother, the second Roslin Glen chestnut, goes live

- **New on the site:** Grandmother, the second Roslin Glen Chestnut (roslin/rln_002). Roslin now has two trees. The same reader sent it for Grandfather and said in their note which tree it was. It is the picture the last run left off rln_001 as further photograph 2, not photo 1 as that run guessed. It shows an old sweet chestnut on a bank, with several stems behind hazel and bramble. The photograph's GPS is 4 m from Grandfather. Midlothian View (2016) is the source for the pair. The girth on the sighting repeats Grandfather's, so it is not used. The intro, meta description and question context now name both trees, and the titles are in all seven languages. The Grandmother lead in data/leads/roslin.json is marked published.
- **Waiting for Hidde:** a reader's autumn photograph of the Weeping Beech of Helfenberg Park (dresden/dre_019) is held. It is the same account whose photographs lead the page. I see the same two-stem fork and the fallen twin behind it, but the blind second look could not tell, so it is in the digest through ask_hidde.py.
- The note check on rln_001 (name, the pair, 450 to 600 years) is closed `holds`: all of it is already on the page. No copyright notices, reports, reader edits or feedback were waiting. `--unjudged` read 0 at the start and at the end.

## 2026-12-19 reader judge: a 450-year chestnut in Roslin Glen goes live

- **New on the site:** Grandfather, the Roslin Glen Chestnut (roslin/rln_001), a new one-tree place in Midlothian. A reader sent it through the app with the photograph's own GPS. It shows a veteran sweet chestnut on a huge burred foot, with bare twisting limbs. Midlothian View (2016) confirms a pair of sweet chestnuts of about 450 years on the site of Rosebank House in Roslin Glen, listed in Heritage Trees of Scotland, and the 2016 council clearing round them. The pin is confirmed on the fix. The 650 cm girth is on the page as the visitor's. The titles are in all seven languages.
- The reader's two further photographs are left off as `other_tree`. Neither trunk could be matched to the lead, and photo 1 is probably the partner tree ("Grandmother", a few metres away). It is filed as a lead in data/leads/roslin.json.
- The id `rsl_001` was first written by mistake. It already belongs to Russell, NZ, so it was renamed to `rln_001` before commit. city_names.py found no Wikipedia match for Roslin (a note only).
- No copyright notices, reports, note checks, reader edits or feedback were waiting. `--unjudged` read 0 at the start and at the end.

## 2026-12-19 reader judge: the Tree of Science has its first photograph

- **New on the site:** The Tree of Science (budapest/bud_001), the 1823 plane on Margaret Island, now has a lead photograph. The same Margaret Island reader sent it through the app as a new tree ("Ancient sycamore"). It shows the whole tree in winter: a short massive trunk, long low limbs and a fence round it. The reader names the 1823 planting, as our story does, and the GPS fix stands between the water tower and the convent ruins. That makes it our tree, not a new one: `belongs_to` bud_001, queued, approved.
- The pin moved 74 m from approximate to the reader's GPS fix, now confirmed. The photo is filed as December, bare.
- There was nothing to lay it beside, because the page had no photograph before. No further photographs and no titles were needed.
- The intake logged HTTP 400 for two tip photographs' storage paths (f73e92aa…, 122e4e27…). `judgement.py --unjudged` lists neither as waiting, and `--unjudged` read 0 at the start and at the end.
- No copyright notices, reports, note checks, reader edits or feedback were waiting.

## 2026-12-19 reader judge: one note check closed, nothing else waiting

- The note under The Philemon and Baucis Planes (budapest/bud_015) was flagged `given`. It comes from the reader who added the pair, and its facts are already on the page (plaque, name, eight metres apart, the rail by the roots). Closed `holds`, no answer.
- No copyright notices, photographs, new leads, reports, reader edits, tips or feedback were waiting. The 12 leads without a hold in _sightings.json are our own account's photographs from September and October, which the inbox does not count. `--unjudged` read 0 at the start and at the end.

## 2026-12-19 reader judge: two more Margaret Island trees are live

- **New on the site:** The Philemon and Baucis Planes (budapest/bud_015) and The Many-Trunked Pagoda Tree of Margaret Island (budapest/bud_016). The same reader as the walnut sent both through the app, with the phone's GPS fix. Their photographs lead, filed as winter, bare.
  - **The planes:** the reader's note names a memorial plaque to the actor Péter Scherer, who called the pair after Ovid's Philemon and Baucis; that stays their word. An Origo article (June 2026) confirms the proposed memorial near the island's planes he loved. Not bud_001 or bud_005, which stand 300 to 450 m north.
  - **The pagoda tree:** about 200 years old, by the reader's estimate. It stands 53 m from our yew (bud_012), a different species.
- The second photograph in the plane send is the black walnut's plate. It stays off the planes' page (`other_tree`), and its text went into bud_014's `verify_notes`.
- **Margaret Island park page** now counts eight trees. Fourteen app titles were added.
- No copyright notices, reports, note checks, reader edits or feedback were waiting. `--unjudged` read 0 at the start and the end.

## 2026-12-19 night run (window 13:49): nothing to publish, short window

- Nothing changed on the site. The ladder gave no work for a night run: the reader backlog is clear (two Budapest photographs and the Bremen camellia tip wait on the reader judge, which owns them), health's only red is two open app rows (the Perth count, which waits on the reader, and a UX row for the zoom hint), and own research is paused.
- Read 4 new tree notes (none on the closed list) and marked them seen. Note checks: 0.
- Enrichment pass london+budapest (lon_060 Elder Oak, bud_014 Meadow Walnut): the FŐKERT page carries no girth, height or age, so the 6 gaps are closed as dead ends for 90 days. Both claims released.
- prepare.py: 3 READY leads, none writable (reader photograph or tip with no photograph yet).

## 2026-12-19 reader judge: a black walnut on Margaret Island is live

- **New on the site:** The Meadow Walnut of Margaret Island (budapest/bud_014). It is a big black walnut on open lawn on the island's western side, sent through the app with the phone's GPS fix, so its pin is confirmed. Their photograph leads; it is filed as winter, bare. The age is about 200 years, by their estimate. The story covers what the park authority's sources say about the island's walnuts and nothing else.
  - **Why not bud_010:** the reader's note matches what we say about our walnut by the Franciscan ruins. But OpenStreetMap puts those ruins exactly on bud_010's pin, about 400 m south-east of this fix. The island has other walnuts from the same planting, the Grand Hotel group included. So this is a tree of its own.
- **Margaret Island park page** now counts six trees in its title, meta and intro. Seven app titles were added.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback. `--unjudged` read 0 at the start and the end.

## 2026-12-19 reader judge: the Old Kennett tulip tree is live

- **New on the site:** The Tulip Tree of Old Kennett Meetinghouse (chadds-ford/cdf_003). It is a big tulip tree on the edge of the burial ground above Baltimore Pike, about 60 m east of the hemlock that went live earlier today. The same reader sent it through the app.
  - **Photos:** all four of their photographs are on the page. The whole tree leads. The trunk with its bench and the view up the trunk with a person for scale are in the gallery, each matched to the lead by the fork and the long limb to the right. The species tag is marked as a sign.
  - **What we used:** the tag's text is in verify_notes. Their 540 cm girth is in the story as a visitor's measure.
  - **Pin:** placed by hand, so it is approximate.
- **Chadds Ford now has three trees.** The intro names the tulip tree too. Seven app titles were added.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback. `--unjudged` read 0 at the start and the end.

## 2026-12-19 reader judge: the Old Kennett hemlock is live

- **New on the site:** The Eastern Hemlock of Old Kennett Meetinghouse (chadds-ford/cdf_002), a big hemlock at the northeastern edge of the Quaker burial ground where the first shots of the Battle of Brandywine were fired. It was sent through the app by the same reader who photographed the Brandywine Sycamore.
  - **Photos:** all four of their photographs are on the page. The whole tree leads. The trunk with a person for scale and the view up into the limbs are in the gallery, each matched to the lead by the long low limb. The species tag is marked as a sign.
  - **What we used:** the tag's text is in verify_notes. Their 360 cm girth is in the story as a visitor's measure, and the meetinghouse facts come from Wikipedia.
  - **Pin:** placed by hand, so it is approximate. It sits about 110 m from the meetinghouse, which fits their note.
- **Chadds Ford now has two trees**, so it gets a place page. The intro was rewritten to 85 words and names both trees. Seven app titles were added.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits or feedback. `--unjudged` read 0 at the start and the end.

## 2026-12-19 night run (window from 11:31 UTC): nothing to do, nothing changed

- **Did nothing useful.** Rung 1 was clear: `reader_backlog.py` and `--unjudged` both read 0. Rung 2: `health.py` was red only on "Open app bugs" (2 open). One is the Perth tree count, which already has its test and waits for the reader to confirm. The other is the photo viewer being hard to find, which is a UX call and not a run's.
- The only READY lead is the Horn-Lehe camellia tip (#2670). Its sighting and photograph never reached the database, so the reader judge owns it and the night run left it alone.
- `reader_words.py`, `recognise.py --stuck` and `enrich.py` had nothing. Own research is paused. The open SPEED and CODE rows are all iOS Swift work that needs the Mac's Xcode worktree and simulator, which this runner doesn't have.
- The session-start brief says the morning package (ochtendpakket, qa, pers) is missing, and that the iOS app failed twice on its schedule. Both belong to the Mac's night shift and CI, and I did neither. The dependabot branches (astro 7.5.0, supabase-js 2.120.0) still need a hand merge from a session.

## 2026-12-19 reader judge: a fourth test photo held, nothing else waiting

- **Held**: another "Demo" upload from our own test account (sighting 7e479969), sent from Amsterdam for the Totteridge Yew (lon_001). It shows the same Japanese-shrine camphor as the three before it, so it is held as `wrong_tree`. Nothing went up and no mail was sent.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or feedback. `reader_backlog.py --unjudged` read 0 at the start and the end. qa `--source-only`, preflight (0 problems) and i18ncheck are clean.

## 2026-12-19 reader judge: a reader's horse chestnut near Darmstadt is live

- New tree: The Lone Horse Chestnut near Einsiedel (darmstadt/dst_001). It is an open-grown horse chestnut alone on a meadow beside a path in the woods east of Darmstadt. The reader who sent the Trautheim oak this morning sent it through the app, and the photograph is in autumn colour. The pin was placed by hand, so it is approximate, and the access line says the pin marks the area. The age is the reader's estimate. The photo is filed in autumn by what it shows. Darmstadt is a new one-tree place, so it has no place page. Titles are in all seven languages.
- Nothing else was waiting: no copyright notices, queued photos, reports, note checks, own-tree edits or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end. Preflight, i18ncheck and qa --source-only are clean.

## 2026-12-19 reader judge: a reader's oak near Darmstadt is live

- New tree: The Pasture Oak of Trautheim (muhltal/mhl_001). It is an open-grown oak standing alone in a horse pasture at Trautheim, in Mühltal, Hesse. The reader sent it through the app with two photographs, one in leaf (the lead) and one bare in winter (in the gallery, recorded as the same tree by its twin stems). The pin was placed by hand, so it is approximate. The pasture is fenced and we could not tell whether a path passes it, so it went live with an honest access line (rule of 2026-12-07). The age is the reader's estimate. Mühltal is a new one-tree place, so it has no place page. Titles are in all seven languages, and the place names were looked up.
- Nothing else was waiting: no copyright notices, queued photos, reports, note checks, own-tree edits or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-19 night run (third attempt): same finding, nothing shipped

- No claims stood. READY is still only the Horn-Lehe camellia (photograph never arrived; `reader_backlog.py --unjudged` clean). The write shelf is stale or duplicate research files. Health red is the two open APP bug rows (Perth count awaits the reader, zoom discoverability is a UX row for Hidde). Research is paused, so no verify pass was dispatched.

## 2026-12-19 night run (later attempt): shelf still empty, nothing claimed

- Pulled, no claims stood. `leads.py --ready` holds only the Horn-Lehe camellia (tip 2670), whose photograph is not in the database, so it stays with the reader judge. The 470 'awaiting a writer' trees are stale research files (already published, or id/pin duplicates of live trees); none is writable. No pass dispatched, nothing shipped.

## 2026-12-19 night run: nothing for it to do, said plainly

- Rung 1: no reader photographs waiting, backlog clean, no open note checks. Seven new tree notes read, none on the closed hide list, all marked seen (two carry a given fact, `lon_060` and `rdd_001`, which the scan leaves to the reader judge).
- Rung 2: health.py's only red is two open APP bug rows. The Perth count row stays open until the reader confirms. The zoom row is a UX row and waits for Hidde. The night shift's red is the usage allowance, not breakage.
- Own research is paused, enrichment says nothing to do, and the one READY lead (the Bremen camellia, tip 2670) waits for its photograph under the reader judge. Press batches wait on the pause until 2027-01-05. No tree written, no pass dispatched.

## 2026-12-19 reader judge: the Aston Oak can be seen from the road, now we need its spot

- **Aston Oak, Oswestry** (lead `tip-2731`): the sender wrote back that it can be seen from the public highway, so the `not_public` hold is lifted. The tip still gives no spot: it has no coordinate, and neither a web search nor OpenStreetMap places the farm it names. It is now held as `no_location`, and the standard mail asking where it stands goes at the next knock. When they answer, it goes live with the pin on the roadside viewing spot. The photograph shows an enormous burred oak in snow and is worth leading the page. Their mail reply (feedback 2757) is filed as handled.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or photographs. `reader_backlog.py --unjudged` read 0 at the start and the end. qa `--source-only`, preflight (0 problems) and i18ncheck are clean.

## 2026-12-19 reader judge: a third test photo held, nothing else waiting

- **Held**: another "Demo" upload from our own test account (sighting f18cdb24), sent from Amsterdam for the Totteridge Yew (lon_001). It is the same Japanese-shrine camphor as the two earlier today and yesterday, so it is held as `wrong_tree`. Nothing went up and no mail was sent.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or feedback. `reader_backlog.py --unjudged` read 0 at the start and the end. qa `--source-only`, preflight (0 problems) and i18ncheck are clean.

## 2026-12-19 reader judge: one mail reply filed, nothing else waiting

- **Handled**: the Sydney ambassador answered this morning's "New on the Sydney list" mail (14 new trees) with a short acknowledgement. There was no question or fact in it, so it was filed as handled and no mail was sent. Hidde sees their words in the digest.
- Nothing else was waiting: no copyright notices, photographs, new trees, reports, note checks, reader edits or tips. `reader_backlog.py --unjudged` read 0 at the start and the end. Only the feedback ledger and this log changed; no data under data/cities was touched.

## 2026-12-19 reader judge: one test photo held, nothing else waiting

- **Held**: a second "Demo" photo from one of our own test accounts (sighting 1cdf1a66), sent from Amsterdam for the Totteridge Yew (lon_001). Like yesterday's, it shows a camphor at a Japanese shrine, not a yew, so it is held as `wrong_tree`. Nothing went up and no mail was sent.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or feedback. The 12 open leads in _sightings.json are our own account's old photographs, left alone as before. `reader_backlog.py --unjudged` read 0 at the start and the end. qa `--source-only`, preflight (0 problems) and i18ncheck are clean.

## 2026-12-19 night shift (Mac): the app's nightly tests give a verdict again

- **No product change.** The evening list was empty. Three nightly tests were red, and in all three the test was at fault, not the app.
- **iPhone, every button**: red or cancelled on every run back to at least 29 November. Four buttons were called dead while the test's own pictures showed them working: the map arrow (iOS's location question was up), Terms and Rate the app (Safari was open), and "more" under a story (the page still glided after the swipe, so the tap met the top bar). ButtonWalk.swift now sees an answer outside the app and looks again once the page stands still.
- **Android, every button**: red on 12-18. The test's clock drew a frame on a background thread while the app was drawing one, and all eleven screens after it failed. ButtonWalk.kt keeps that clock on the main thread.
- **iOS 18**: cut off at two and a half hours with every test green and only screenshots left. The job is two jobs side by side now (ios.yml `floor` and `floor-look`); the whole run took 1 h 17.
- Checked on the Mac for the screens concerned and on GitHub in full: runs 50429767964 (iOS), 50429771001 (Android), 50429785737 (iPhone buttons).
- **Open**: green means every button it tapped answered, not that it tapped them all. On nine of the sixteen screens the iPhone test finds buttons it cannot reach a second time (tree cards, save marks, and the share, menu and back buttons of a tree opened on the map). It names them and does not fail. Already so before tonight.

## 2026-12-19 Mac morning package: the daily digest saves itself again

- **Broken and fixed**: the digest of 18 December was built twice in the night and thrown away twice. The checks before a push run three photo tests that need Pillow, and the digest workflow did not install it. It does now (data-digest.yml), and the third run landed.
- No product change. The inbox was read and replies drafted; nothing was sent.

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-12](archive/LOG-2026-12.md)
- [2026-11](archive/LOG-2026-11.md)
- [2026-10](archive/LOG-2026-10.md)
- [2026-09](archive/LOG-2026-09.md)
- [2026-08](archive/LOG-2026-08.md)
- [2026-07](archive/LOG-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
## 2026-12-19 - Night run 2026-12-19 01:03 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 20 minute window, 1 turns, ended clean (success). Nothing reached data/cities.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your 5-hour limit · resets 1:20am (UTC)

## 2026-12-19 - Night run 2026-12-19 00:50 UTC ended without saying anything

Written by the workflow's Run health step, not by the run. 0.0 minutes of its 20 minute window, 1 turns, ended clean (success). 1 commit(s), none of them a published tree.

This entry exists because the run wrote none. The prompt asks every run to log even when it ships nothing, and a run that gives up is exactly the one that skips that instruction, so the count above is measured rather than reported.

What each attempt said as it stopped, in its own words (secrets scrubbed):

- Attempt 1: You've hit your 5-hour limit · resets 1:20am (UTC)

## 2026-12-18 night run (sixth attempt): still nothing to ship

No product change, no claims. Same state as the earlier attempts. The Horn-Lehe camellia (tip #2670) is the only READY lead and its photograph is not in the database, so a write pass would be blind. Own research is paused. health.py's only red is the 2 open app bugs: the Perth count (code fix in, waiting for the reader) and zoom discoverability (a UX call).

## 2026-12-18 reader judge: nothing new, one verdict recorded

No product change. Every list was empty: copyright notices, sightings queue, waiting leads, reports, note checks, reader edits, feedback, tips; `reader_backlog.py --unjudged` 0 at start and end. The previous run held the apptest photograph (85d68b74) but left its judgement stub without a verdict and uncommitted; it is now recorded as hold `no_location` (test data, no mail).

## 2026-12-18 reader judge: one test photo, no reader work

No product change. The only waiting photograph (85d68b74) came from apptest, the app's UI-test account, named "Demo" and sent for the Totteridge Yew from the test phone's default Amsterdam point; it shows a big camphor on a shrine mound. Filed as another tree and held `no_location`, no mail, nothing published. No copyright notices, reports, note checks, reader edits, feedback or tips open; `reader_backlog.py --unjudged` 0 at start and end. The 12 leads still at `lead` in _sightings.json are all our own photographs from September and October (`mine`, never published by a run) and were left as they are.

## 2026-12-18 night run (fifth attempt): still nothing to ship

No product change, no claims. Same state as the earlier attempts: the Horn-Lehe camellia (tip #2670) is the only READY lead and has no photograph in the database. reader_words, recognise --stuck and enrich --next have nothing; pagegaps shows only junk species and new park pages (barred while recovery mode holds). health.py's red is the 2 open app bugs (zoom discoverability, Perth count), which need a UX call or a device. The skipped Smoke test runs are log-only pushes, not a failure.

## 2026-12-18 night run (fourth attempt): nothing to ship, nothing claimed

No product change. No claims stood. `leads.py --ready` still holds only the Horn-Lehe camellia (tip #2670), whose photograph is not in the database, so a write pass would be blind. `reader_backlog.py --unjudged` shows 0. Own research is paused and every `*-verified.json` is stale or collides with a live id. health.py's only red is the 2 open app bugs (zoom discoverability, a Perth count report), which need a device or a UX call.

## 2026-12-18 night run (third attempt): same empty shelf, nothing shipped

- Pulled, no claims stood. Re-checked the one READY lead (Horn-Lehe camellia, tip #2670): still no photograph in the database, `reader_backlog.py --unjudged` shows 0 waiting, so the reader judge has nothing open and a write pass would be blind. Left it for the intake.
- Own research is paused and the other rungs are empty, so 0 trees shipped. Still open: `leads.py --ready` should skip a lead whose reason says it was not judged blind.

## 2026-12-18 night run (retry, later attempt): nothing to ship, claims clear

- No claims stood. The one READY lead (Horn-Lehe camellia, tip #2670) is a false positive: its photograph never reached the database and the reader judge's verdict says "not judged blind", so a write pass correctly refused it. `leads.py --ready` should treat a lead whose reason says that as blocked.
- Enrich, recognise `--stuck`, reader words and page gaps (no species or park page is allowed under recovery mode) are all empty. The two open app bug rows are the Perth count (waiting on the reader) and photo-zoom discoverability (UX, his call).
- Shipped 0 trees.

## 2026-12-18 night run (19:11 window): Android dead-tap bug closed, shelf still empty

- **Rung 2**: the Android "tapping a tree shows nothing until the app is reopened" row (feedback 2557) is closed as fixed. Both conditions it waited on are met: Android build 16 is live, and `app_crashes.py --hangs` shows no tap hang on it. The one hang it does show is a 6 s Google One Tap sign-in call on a single phone, which did not come back unanswered. Its test is SheetGoesWalk.kt plus the catalogue-fetch fix 204c20026.
- Two app bug rows stay open: the Perth tree count (waiting for the reader to confirm) and the photo-zoom discoverability ask (a UX call, so not a run's).
- `leads.py --ready` holds only the Horn-Lehe camellia, a reader's tip that belongs to the reader judge. Own research is paused, so there was nothing to write or verify.
- Shipped 0 trees.

## 2026-12-18 reader judge: two empty reports closed, nothing else waiting

- **The Ruth Witness Tree, Franklin (fwo_005)**: two "something else" reports a minute apart (1000219, 1000220) carried no detail, no coordinate and no words, on the tree a reader added today. Nothing to act on, so both closed `holds` with no mail; a detail sent later brings them back to the list.
- Nothing else was waiting: no copyright notices, queued photos, new reader trees, tips, note checks, reader edits or feedback. `reader_backlog.py --unjudged` read 0 at the start and the end. The 12 old `lead` rows in _sightings.json are our own account's and September leads, untouched as before.

## 2026-12-18 reader judge: two mail replies acted on

- **Elephant-Trunk Fig of Tilarán (tlr_001) has its photograph back**: its reader answered this afternoon's question by mail ("Yes, I took it"), so the banded photo is the lead again (bars rule allowed for 00fd8d2f, file and manifest row restored). Its two other banded photos stay off; the question only named the lead.
- **The Elder Oak, Barnes (lon_060)**: the reader's estimate of the trunk, about 1.4 to 1.5 m across (the fence stopped them measuring), is in the story as a visitor's estimate; girth_cm stays empty because it is not a measurement.
- Nothing else was waiting: no copyright notices, queued photos, new reader trees, reports, note checks or edits. `reader_backlog.py --unjudged` was empty at the start and the end. The 12 old `lead` rows in _sightings.json are our own account's and September leads, untouched as before.

## 2026-12-18 night run (second retry): shelf still empty, checked again

- No claims standing; `leads.py --ready` still holds only the Horn-Lehe camellia (a reader tip whose photograph never reached the database; the reader judge's). `passcheck.py --pending`: every verified file is stale, a duplicate of a live tree, or has an id clash. The one real item, wxf_001, is held because its pin is in Bunclody, not Wexford town (one tree, below the six-candidate minimum, and own research is paused).
- Health: the only red is two open app bug rows (an Android dead tap awaiting build 16, and the photo-zoom discoverability ask, which is a UX call for Hidde). Nothing fixable without a device.
- Shipped 0 trees.

## 2026-12-18 night run (retry): nothing to publish, shelf empty

- Pulled and resolved a rebase conflict by keeping main's Essaouira ombu entries (the reader judge had already handled that sighting). Dropped the earlier attempt's log-only commit; this entry replaces it.
- No claims standing. `leads.py --ready` holds one lead, a reader's tip (Horn-Lehe camellia), which belongs to the reader judge. Own research is paused, and the verified files are stale (already published). health.py's only red is two open APP bug rows (a zoomable-photo discoverability ask, and a Perth count and dead-tap report), both waiting on a reader's confirmation or a UX call.
- Shipped 0 trees.

## 2026-12-18 reader judge: a repeat Essaouira ombu photo turned down as a duplicate

- **The Ombu of the Essaouira Medina** (`essaouira/ess_001`): one app photograph came in, looking up into the crown from the courtyard. It is the same picture as the third gallery photograph that went up in the run before. The blind look said the same, frame for frame. It was turned down as a duplicate, so the page did not change and no mail went out.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or feedback. The 12 open leads in _sightings.json are our own account's old photographs, left alone as before. `reader_backlog.py --unjudged` read 0 at the start and the end. qa `--source-only`, preflight (0 problems) and i18ncheck are clean.

## 2026-12-18 reader judge: the Essaouira ombu's plaque read, four more photos on its page; the Bath redwood photo held

- **The Ombu of the Essaouira Medina** (`essaouira/ess_001`): a second reader sent four photographs. One is a close-up of the plaque by the tree, so it went in the gallery behind the lead and is marked as a sign. The other three show the tree itself, matched to the lead by its domed foot and fanning stems, and went in the gallery. The plaque had never been read. Now it has: the age is "over 250 years, by the plaque at its foot" (it had been a visitor's estimate). The story opens with the plaque's account: planted in Mogador in the reign of Sultan Sidi Mohammed Ben Abdellah. The plaque is now a source, and its text is copied into `verify_notes`. The place's question_context follows.
- **The Coast Redwood of the Great Dell** (`bath/bat_004`, no photograph yet): an app photograph was held as `doubt_location`. It shows a group of slim conifers next to a variegated holly. Their foliage looks more like western red cedar, and no trunk is the size of the park's tallest tree. It would have led a page that has no photograph, so it was not put up.
- For Hidde: the Bath photo was only added to the reader's own collection, so it has no submissions row and nothing mailed. The `photo_elsewhere` question is printed by `hold_reply.py 60c8b342-cfbf-45f0-82ff-9dab64e4b3b2 photo_elsewhere ...`. A session can send it to the account as a one-mail batch.
- The two empty "something else" reports on the Ruth Witness Tree (1000217, 1000218) were still empty after more than 30 minutes, so they are closed `holds`.
- No copyright notices, note checks, reader edits, tips or feedback were waiting. `reader_backlog.py --unjudged` read 0 at the start and the end. qa `--source-only`, preflight (0 problems) and i18ncheck are clean.

## 2026-12-18 reader judge: the Ruth Witness Tree reports still without detail

- Nothing changed on the site. The two "something else" reports on the Ruth Witness Tree (franklin-tennessee/fwo_005, 16:13 and 16:20 UTC) still had no detail, coordinate or words at 16:32. A closed report drops off `tree_reports.py --open`, so a detail that arrives after closing would go unjudged. They stay open one more run and are closed `holds` once they are an hour old with nothing in them. reader_backlog makes them late after 24 hours anyway.
- No copyright notices, sightings, leads, note checks, reader edits, tips or feedback were waiting. `reader_backlog.py --unjudged` read 0 at the start and the end.

## 2026-12-18 reader judge: two fresh reports on the Ruth Witness Tree left open

- Nothing changed on the site. Two app reports on the Ruth Witness Tree (franklin-tennessee/fwo_005, live since today) came in at 16:13 and 16:20 UTC with the chip "something else" and no detail, coordinate or words yet. The run read them at 16:23. The app's follow-up detail may still arrive, so both stay open for the next run instead of being closed `holds` with nothing to act on. If no detail comes, the next run closes them `holds`.
- No copyright notices, sightings, note checks, reader edits, tips or feedback were waiting. `reader_backlog.py --unjudged` read 0 at the start and the end.

## 2026-12-18 reader judge: a duplicate Poacher's Oak photograph turned down

- Nothing changed on the site. One app photograph of the Poacher's Oak (derby-derbyshire/dby_001) was the same file its reader sent earlier today, which already leads the page (pixel difference about 0.07 of 255, the same account; the blind look said the same). Rejected as `duplicate`, so no mail.
- No copyright notices, reports, note checks, reader edits, tips or feedback were waiting. `reader_backlog.py --unjudged` read 0 at the start and the end. qa source checks, preflight and i18ncheck are clean.

## 2026-12-18 reader judge: one note check closed, nothing else waiting

- Nothing changed on the site. The one open note check, on the Elder Oak (london/lon_060) from the reader who added it, was flagged for facts given; the age from the board, the fence and the lifted crowns are already in the story, so it closed `holds`.
- No copyright notices, sightings, reports, reader edits, tips or feedback were waiting. The 12 open leads in _sightings.json are our own account's old photographs, left alone as before. `reader_backlog.py --unjudged` read 0 at the start and the end. qa, preflight and i18ncheck are clean.

## 2026-12-18 reader judge: the Elder Oak on Barnes Common is live

- New in the product: **The Elder Oak** (london/lon_060), a bare, sprawling veteran Pedunculate Oak on Barnes Common that a reader sent from the app with three photographs. The Barnes Conservation board beside it was read and used: about 230 years old, grew up in open ground, now fenced, nearby crowns lifted to give it light. The pin was placed by hand, so it is approximate.
- Photographs: the whole-tree frame leads. I and the blind trunk check both said it is the same trunk; the swap was made with `lead_photo.py --swap`. The first frame with the board in front, and the close-up of the board (`sign_subject`), sit in the gallery. Season filed as bare and titles added in seven languages.
- No reports, note checks, reader edits, feedback or copyright notices were open. `reader_backlog.py --unjudged` read 0 at the start and the end. qa, preflight and i18ncheck are clean.

## 2026-12-18 night run (fourth attempt): nothing shipped

- No claims standing, reader backlog 0. The only READY lead is still the Horn-Lehe camellia (reader tip 2670), whose photograph is not in the database, so the reader judge owns it. Own research is paused, so nothing was dispatched. No product change.

## 2026-12-18 night run (third attempt): nothing shipped

- No claims standing. The only READY lead is the Horn-Lehe camellia (reader tip 2670). Its photograph never reached the database, so it cannot be judged blind and stays a lead for the reader judge. `reader_backlog.py --unjudged` shows nothing waiting. The 470 'awaiting a writer' are the stale or duplicate files the previous entry describes. Own research stays paused, so nothing was dispatched.

## 2026-12-18 night run (second attempt): nothing shipped, shelf has no writable tree of ours

- Nothing new on the site. The earlier attempt had stopped early. This one found no claims standing and a rebase conflict from the reader judge's data commits. I kept upstream's verdicts (Poacher's Oak and the Trieste plane stay published) and dropped a stale night-log commit.
- `leads.py --ready` has one lead, the Horn-Lehe camellia, a reader's tip, so the reader judge owns it. The "470 awaiting a writer" in `prepare.py --status` is mostly stale `*-verified.json` files for trees already published. The rest are duplicates of live trees under other ids (Cardiff, Cyprus, Croatia, Coimbra, Cordoba, Alpujarras) or ids that would overwrite live trees (Bristol bri_013 and bri_017, Cardiff car_001, Croatia cdl_003). Writing those would break hard rule 3. Own research stays paused.
- For the next run: cleaning up the stale and duplicate verified files (fold into leads marked duplicate, reassign ids) would make the pending count honest. I did not start it unasked.

## 2026-12-18 reader judge: the Poacher's Oak in Derby goes live

- **New on the map**: The Poacher's Oak in Markeaton Park, Derby (derby-derbyshire/dby_001). It is a hollow veteran pedunculate oak, said to have hidden a poacher from the bailiffs when the park was private land. A reader sent it through the app. The pin comes from the photo's own GPS, so it is confirmed. Sources: the Six Streets Derby page the reader linked, and the poem board at the tree's foot put up by the University of Derby and Derby City Council. The board photo is in the gallery, marked as a sign. The age of about 500 years is the reader's estimate. The tree has titles in seven languages and city names were looked up.
- **New place slug**: `derby-derbyshire` ("Derby, Derbyshire"), because `derby` is already Derby in Western Australia. It is a one-tree place, so it has no place page yet.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or feedback. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-18 reader judge: Trieste plane gets its first photograph

- **On the page**: a reader's winter photograph of The Second Plane of the Giardino Pubblico (tri_028, Trieste) now leads its page. Before this it had no photograph. The photo's GPS is 4 m from our pin, the bark is plane, and the trunk and limbs fit a 5.25 m plane. Filed as `bare`, December.
- **Varese**: the second further photograph of the Cedar of Via Rossetti (var_010) went into its gallery. It is a view up the same many-stemmed trunk.
- **Held**: a "Demo" photo from one of our own test accounts, sent from Amsterdam for the Totteridge Yew (lon_001). It shows a camphor in Japan, so it is not a yew and was not taken at the tree. Nothing went up and no mail was sent.
- Nothing else was waiting: no copyright notices, reports, note checks, reader edits, tips or feedback. The 12 open leads in _sightings.json are our own account's old photographs, left alone as before. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-18 night run, third attempt: nothing to write

No product change. No claims stood. READY is still only the Horn-Lehe camellia (reader tip #2670, no photograph in the database, the reader judge's). enrich: nothing to do. Own research paused, so no verify pass. Red in health: the iOS schedule run (another session has iOS runs in flight on main and its branch, left alone) and 2 open app bugs: Perth tree count (waits on the reader) and photo zoom discoverability (UX row, Hidde's word).

## 2026-12-18 night run, restart after early stop: nothing to write

No product change. No claims stood. `leads.py --ready` still lists only the Horn-Lehe camellia (reader tip #2670), whose photograph is not in the database, so it stays with the reader judge. `prepare.py --status`: own research paused, no enrichment to do. health.py is red on the iOS schedule and 2 open app bugs (dead-tap on Android, zoom discoverability): both need a simulator or device, which this runner lacks. Open housekeeping: the stale and id-colliding files in data/research/.

## 2026-12-18 night run, late attempt: nothing to write

Nothing shipped, and nothing on the shelf could be.
- No claims stood. `leads.py --ready` lists one lead: the Botanika camellia in Horn-Lehe (reader tip #2670). Its photograph never reached the database, so it cannot be judged blind and stays with the reader judge.
- Every unpublished file under data/research/ is either already live (stale) or sits within 50 m of a live tree or on a live tree's id (Bristol, Cardiff, Coimbra, Croatia, Alpujarras and others). Merging them would overwrite or duplicate live trees. Own research is paused, so no new verify pass was started.
- For the next run: folding those duplicate and id-collision research files into leads marked duplicate is the one open housekeeping job.

## 2026-12-18 session: a photograph you share travels as a card

On the website now, on iPhone and Android with their next build.

- **"Share your photo" sends a picture beside the link**: your photograph with the tree's name, its place and our address on it, one line of words ("I put this tree on the map." when you added the tree, "My photo of ... is on Ancient Trees." when you added only the photograph), and the link to the tree's page. Eight languages. On a computer the button still copies the link.
- **One look, Hidde's choice A, the words on the photograph.** The card takes the photograph's own shape, standing or lying, so no tree is squeezed. The card for a tree that has no page yet is the same card. No profile and no date on it (Hidde: "Nee, zonder"): the app it is sent in already shows both. What others do is in CONVENTIONS.md, "Sharing something you made that has no page".
- The numbers live once in data/share-card.json; qa `check_the_share_card_is_one_look()` compares the three platforms with it. New tests: scripts/test_share_card_web.py (daily, signedin-walk.yml), ShareCardTests and ShareOwnPhotoWalk on iPhone, ShareCardTest and ShareOwnPhotoWalk on Android; pagecheck draws a card before every deploy.
- **Found by the new test and fixed: the iPhone's share sheet could open empty and stay so.** The sheet opened on its own switch, before the card was handed over. "Share this tree" on a tree of your own used the same code, so the App Store build can have it too; both are fixed in the next build.
- Not tested: whether WhatsApp and Instagram keep the words and the link beside the picture. That needs a real phone.

## 2026-12-18 night run (window from 12:51 UTC): species intros, nothing else on the ladder
- Rung 1: reader backlog is 0; the one READY lead (Horn-Lehe camellia, reader tip 2670) waits for its photograph and belongs to the reader judge. Rung 2: the iOS red is GitHub's macOS runner capacity (jobs never acquired), not code; the two open app bugs stay open on purpose (no repro yet). Own research is paused and enrich says nothing to do.
- Page gaps: wrote species intros for Crack Willow (Helsinki, Ottawa, Wanaka) and Council Tree (Hong Kong, Sydney, Tha Maka) from their own trees. Preflight 0 problems.
## 2026-12-18 more press and LinkedIn for the five biggest countries

Hidde: "zorgen dat de lijst met relevante pers en linkedin profielen wordt aangevuld". 76 new press mails on hold (US 19, UK 19, Canada 14, Australia 12, Netherlands 12), none sent, waiting for his yes and for 5 January. 154 LinkedIn profiles, 94 of them people we did not have, Italy by LinkedIn only. Every person and address is in the private store (data/outreach-linkedin-press.json, drafts/batches/press-*-five-2026-12-18.json). Titles that refuse our fetcher were read through their public feeds or left out.

## 2026-12-18 session: the press machine has work every night until 5 January

- Hidde asked for a very big press list by 5 January. The night task ran but found nothing ready on two nights: every country waited out its 14 days. Until 5 January a country comes back after 3 days, places with 10 tree pages join, and names come before desks (BRIEF_PRESS.md, `SPRINT_UNTIL`).
- LinkedIn: profiles are now read from a journalist's own author page first; the web search alone found almost none.
- Nothing is sent; every list waits for his yes.

## 2026-12-18 session: the place name on the iPhone's map is no longer a button to VoiceOver

The iPhone's layout check was red on main since the searched place's name went on the map ("Aarhus"). Nothing looked wrong: the map software offers every label as a button, so VoiceOver read "Aarhus, button" and the check found a button that is too small. The name looks the same and is now only words (LaidOutMapView in TreeMap.swift, with a test). Website and Android never had it as a button. Goes with the next iPhone build.

## 2026-12-18 session: 18 photographs off the wrong page, and scripts that check every photograph

Hidde saw a photograph with plain bands on the Elephant-Trunk Fig of Tilaran. Its other photograph turned out to be the fig next door. Every live photograph (2,730) was then compared with all the others, every page with several photographs (464) was looked at, and 18 photographs came off 12 trees:

- **Off as another tree:** one at the Elephant-Trunk Fig (tlr_001), two at the Broken Oak of Castle Howard (cah_001), one at the Twisted Beech of the Trollskogen (thl_001), two at the Varese campus cedar (var_003), one at Te Matua Ngahere (wai_002, it was Tane Mahuta), the Schulmeisterlinde of Kaditz (dre_020, it was the Kaditzer Linde), three at the ANWB Linden in Groningen (gro_018), one at the Kisantu kapok (kis_001), two at the Meares Island cedar (mrs_001), one at an Istanbul plane (ist_004), one at the Boab Prison Tree (der_001, taken 80 km away) and one at the Baobab Plane of Penenden Heath (mdb_001).
- **Off as a screenshot:** the banded one on tlr_001. Its reader gets the standard mail asking whether they took it.
- **Without a photograph now:** tlr_001, dre_020 and gro_018. They keep their pin, story and recognition line.
- **Not settled, left up:** one gallery photograph each at nyc_145 and edi_021 and two at llp_001; the blind second look could not tell.
- **New:** further photographs and lead swaps need the same-tree look; bands and doubles are refused by `scripts/photo_checks.py`; a new photo rule must be run over the live pages once (data/photo-checks.json). Test: `scripts/test_photo_checks.py`.
- **Distance too** (Hidde: "why not?"): the judge of the Derby boab had written "Its GPS is 80 km off, so no pin moved", because distance only ever decided about the pin. A photograph taken over 1 km from our pin now waits for a look. The live ones over that line were looked at and stay.
- **Hidde settles what we cannot** ("use me if you cant figure it out - put them in the dd and i will help"): `scripts/ask_hidde.py` puts such photographs on the digest page, beside the page's own. The four above are in it, and the three that came in with black bars and were trimmed before this rule (Oakville okv_001, Reelig Glen rlg_001, Fortingall for_001).

## 2026-12-18 session: no more signs as cards in the Feed

Hidde saw the board of the Auteuil terebinth as its own card in the Feed and asked for the best photograph of the tree instead, as on the tree's page. The Feed now shows, of the photographs somebody sent together, the one that leads the tree's page, and never a sign. A send with only a sign gets no card, because the alternative was another person's photograph under this person's name; the sign stays in the tree's gallery. 18 sign photographs already on the site were looked at and marked (`sign_subject`). About 30 older cards switch to the better photograph that already leads their page. Web and both apps read the same feed, so no app build is needed. The judge can no longer approve a photograph whose words name a sign without saying whether the sign is the subject. A share nobody has judged yet can still show a sign until the judge gets to it.

## 2026-12-18 reader judge: the Ruth Witness Tree live near Franklin, Tennessee

- **Ruth Witness Tree** (`franklin-tennessee/fwo_005`). It came through the app from the reader who sent Franklin's other four trees. It is a chinkapin oak that Ruth Osburn saved from a housing development in 2022. Their note said "Arlington, TN", but the Tennessee Urban Forestry Council's page and a news report both put it in the Highland Park subdivision of Arrington, Williamson County, about 15 km east of Franklin. The council gives about 340 years and 227 inches round, which fits the reader's 576 cm. Those figures are on the page as the council's. Their photograph leads (December, bare crown). The pin was placed by hand, so it stays approximate. The park belongs to the homeowners' association, and the access line says we do not know whether it is open to everyone. Franklin's intro, meta and question text now name five trees.
- **Note check, Ipsley Alders Marsh Oak** (`redditch/rdd_001`): the note says it is the oldest tree in the reserve. The story now gives that claim as a visitor's.

There were no reports, reader edits or copyright notices, and no photographs of our trees waiting. `reader_backlog.py --unjudged` was empty at the start and end. Titles are in seven languages. preflight (0 problems), i18ncheck and qa `--source-only` are clean.

## 2026-12-18 reader judge: the Béziers olive and the Winnie the Pooh Oak in Ellesmere live, the Aston Oak held

- **Béziers olive** (`beziers/bez_001`, a new one-tree place). It came through the app with a GPS fix and two photographs. The city's plaque at its foot, read from the photograph and copied into verify_notes in French, says the olive is about 2,000 years old and was brought from an abandoned grove in the south of Spain. The page gives that age as the plaque's. The second photograph was stored sideways, so it was turned upright and made the lead because it shows the whole tree on Place Gabriel Péri. The plaque shot is in the gallery.
- **Winnie the Pooh Oak** (`ellesmere/ell_001`, a new one-tree place). It came as a website tip that named its Ancient Tree Inventory record (248: a veteran oak, alive, 4.70 m round, by the road, public). The tip's four images are stills from the BBC film with nursery children and a caption, so none goes on the page; the lead is marked `photo_unused not_a_photograph` and the further images are left out as screenshot and person. It is live without a photograph. The pin comes from the inventory's grid reference, converted to map coordinates and kept approximate; a recognition line names the roadside spot on Scotland Street. The reader's 350 years is on the page as their estimate.
- **Aston Oak, Oswestry**: held `not_public`. The sender says it stands on a private farm, reached only by arrangement, and gives no spot. The standard mail asking whether it can be seen from a public path goes at the next knock.
- **Plus answer 40** asked for zoomable photographs and a link to species details. Pinch to zoom exists in the photo viewer on both phones, so the reader not finding it is filed as an app bug (ESC-2026-12-18-a-reader-asked-for-zoomable-tree-photogr, rung-2 work). The species link is filed under "Ideas from readers" in PRODUCT_TODO.md.

There were no reports, note checks, reader edits or copyright notices. `reader_backlog.py --unjudged` was empty at start and end. Titles are in seven languages. preflight (0 problems), i18ncheck and qa `--source-only` are clean.

## 2026-12-18 reader judge: the Ipsley Alders Marsh oak live in Redditch (redditch/rdd_001)

A reader's photograph of a broad old oak in winter woodland, its trunk dividing low into great spreading limbs, with a GPS fix from the phone: live as a new one-tree place, Redditch (`rdd_001`, pin confirmed, filed as bare in December, titles in seven languages). The tree stands in Ipsley Alders Marsh, a Worcestershire Wildlife Trust reserve that is free and open dawn to dusk; the reserve facts on the page come from the Trust's own page. The reader's girth (about six metres) and age (250 to 300 years) are on the page as theirs. Species stays "Oak (Quercus sp.)" for readers to settle. Their short note becomes their own note under the tree.

Nothing else was waiting: no reports, note checks, edits, feedback or copyright notices. `reader_backlog.py --unjudged` was empty at start and end; preflight, i18ncheck and qa `--source-only` are clean.

## 2026-12-18 night run, third attempt: photographs onto our domain, nothing to write

Pulled, no claims. READY is still only the Botanika camellia, which belongs to the judge. The verified pile holds no writable tree: Taiwan's Alishan 28 is a twin of a live tree, and the Wexford pollard lime is held because its pin lies in Bunclody, not Wexford town, so it needs a verify pass that own research does not allow. vendor_photos.py put 500 px copies of 19 photographs onto our own domain (one, ulh_001, could not be downscaled, so it stays). The only red row in health.py is the Perth count bug, which waits on the reader. The morning package was missing at session start and belongs to the Mac's night shift, not this run.

## 2026-12-18 night run, second attempt: nothing to write, said plainly

Pulled, no claims standing. The only READY lead is the Botanika camellia (tip 2670), which has no photograph and belongs to the reader judge. Own research is paused, so no verify pass. health.py shows one red row, the Perth count bug (2026-12-15), which has a fix and waits for the reader to confirm. Reader backlog is 0. About 470 trees count as awaiting a writer, but the research files I checked are published already or twins of live trees under other ids (alpujarras, bristol, cardiff, croatia, cyprus). They need a hand-folding pass, not a write pass, and I left them alone. Shipped nothing.

## 2026-12-18 session: the Cypress of Abarkuh, our first tree in Iran

Hidde checked a slideshow of the oldest trees on Earth against our map ("do we have all these trees mapped?", then "Research and add it"). Of the seven he showed, five were there already: Jaya Sri Maha Bodhi, Vouves, Jomon Sugi, Gran Abuelo and Pando. Methuselah stays off because the US Forest Service withholds its place. Missing was the Cypress of Abarkuh in Yazd Province, now abarkuh/abk_001: estimated at 4,000 to 4,500 years, 25 metres tall, photographed (CC BY-SA 4.0), pin confirmed. It is in the app feed and a pin on the web maps, with no web page of its own (APP FIRST). Mehr News reported it healthy after the summer 2025 check and Hamshahri wrote about it on 2026-12-16. Girths in the sources conflict, so that field is empty. Opening hours were not found and free entry is from 2018; the page says the year.


## 2026-12-18 session: Suggest an edit and "+ Add" in both apps, with the next build

- **New in the iPhone and Android apps** (Hidde: "now build it in the iPhone and Android apps too"), the same as the website has since today. Nobody has it on their phone until the next build of each.
- A tree without an age, girth or height shows a light "+ Add" at the end of its facts row, naming what is missing. A tap opens one sheet with age, girth and height.
- Suggest an edit stands as a row under Getting there, above Something's wrong (Edit tree on a tree you added). The form has a Height field.
- Both ask to sign in first, then open what was pressed. What is sent arrives as the same "suggested edit" the reader judge reads; no database change.
- The feed says when a tree's age is not known (`age_missing`), so the apps do not decide that themselves. A phone with an older feed simply leaves age out of the Add line.
- **Repaired on the way**: on the iPhone the block Getting there gave its own name to every button in it, so no test could find them. On Android the last rows under Getting there had lines the iPhone does not draw; gone. The test that guards build 47's crash looked for code that had since been renamed and was failing unseen: it runs nowhere by itself, and reads today's page again now.
## 2026-12-18 write pass: the Botanika camellia (tip 2670) not written, nothing published

leads.py lists it READY only because it fails open. It is a reader's tree whose photograph has still not reached the database (no sighting in the queue or out/sightings), and a stranger's tree is never judged blind. No written source names a camellia at the Botanika (a search found only that its glasshouses opened in 2003), so there is no sourced fact to write from either. Left as a lead for the reader judge, who files it again when the sighting arrives. No story, titles or data changed.

## 2026-12-18 night run (10:31 UTC window): nothing to write, nothing changed

Walked the ladder and found no work a run may take. Changed nothing in the product or the data.
- **Rung 1**: reader backlog clear (`reader_backlog.py`), the reader judge ran 0.0h ago; `reader_words.py` 0 notes waiting (3 mail sentences wait for their senders' yes).
- **Rung 2**: health.py is red on one line only: two open APP bug rows (Android dead tap after a sheet, ESC-2026-12-14; Perth count, ESC-2026-12-15). Both have their fix on main and stay open on purpose until the reader confirms or Android build 16 is live and `app_crashes.py --hangs` is read; nothing for a Linux runner to add. Every SPEED and CODE row is already fixed.
- **Write pass**: 470 "awaiting a writer" is stale files (published, or ids already live). The one real unpublished tree is wxf_001, held on 2026-12-17: its pin is on Main Street in Bunclody, 37 km north of Wexford town, so it needs a verify pass to restate the place, and own research is paused. The reader's Botanika camellia (Bremen, tip 2670) waits for its photograph to reach the database; the judge owns it.
- **Photos**: the one shortlist candidate (Kalaloch Redcedar) is CC BY-SA 2.0, which we no longer take.
- **Page gaps**: only species and park intros, all behind the strict cut and invisible to Google; not worth the window.
- Not done: no mail, no Reddit, no sourcing (press quiet until 2027-01-05).

## 2026-12-18 session: two small faults on Android's tree page

On a narrow Android phone (360 wide, the most common width) "Collect" stood half off the screen and a loose dot opened the line with "Worth the visit". All three buttons now fit there in every language: closer together first, and in French, Spanish and Portuguese without their glyphs, because those words are long. Goes with the next Android build.

## 2026-12-18 session: after a jump to a place, the map says where you are

- **Why**: Hidde on Android build 16 tapped Ede, Munich and Glasgow; the map jumped there but nowhere on it said the name, and the sheet said only "7 trees". Our pins and dots are symbol layers placed before the style's place labels, so they took the labels' room: on the iPhone Munich showed Ingolstadt and Landshut at the edges but no Munich in the middle, and his Baarn screenshot had street names but no Baarn.
- **Reference**: Airbnb as the main one (mobile site, Ede: an "Ede" label on the map, "Woningen in Ede" in the search bar, "Meer dan 1000 woningen in Ede" over the list; after your own move it drops all three), Apple Maps (name on the map and as the sheet title), Google Maps (name and boundary on the map). Screens and mockup: drafts/design-2026-12-17-place-name. His yes, 2026-12-17: "Ja, bouw het".
- **Changed**: the searched place's name on the map above the pins while the search holds (web atPlaceLabel in map-page-script.ts, on a city page and for a country searched on /explore; iPhone TreeMap placeLabel; Android TreeMapView placeLabel); the count strip says "62 trees in Munich" while the search holds and the bare count once you move the map (new string in seven languages: Localizable.xcstrings, plurals trees_in_place); the small dots sit under the style's place labels on both phones so a town's name wins over a dot (full pins still win). Search bar unchanged (his 2026-11-06 choice). The web's sheet already named the place. Note: Airbnb's site today drops the searched name on a move; CONVENTIONS.md 2026-11-06 described it as keeping it.
- **Ships**: website on push; iPhone with 1.0.9 and Android with 17, together with the new tree page.
- **Seen running on 12-18**: Android at a small (360 by 640) and a large phone size, light and dark, by typed search and by link; iPhone SE and 17 Pro in the same states. Three faults came out of it and are fixed: (1) a searched country was written twice ("Germany" from the basemap and ours), so while ours shows the basemap leaves that one name out, on all three; (2) Android framed every place about 17 points too low because the camera did not count the system bar under the sheet, which put "Munich" under the sheet on a small phone; (3) the letters differed: Android wrote the name in the map's Noto, now Gabarito Bold 16 as the iPhone and website, and the iPhone's halo is now a solid edge, so the name can be read across a dark pin.
- **Live**: on the website since 10:22 UTC; looked at there in Chrome at 375 and 1280 (Munich, Amsterdam in Dutch, Germany): the name stands once and goes after a drag, no page errors. Android's run on main is green (a5103009f, spacing check included); the iPhone run on main was still going when this was written.

## 2026-12-18 session: small security steps, nothing changes for readers

- Hidde asked, after the attack on PostHog, how exposed we are with a public repository. GitHub's free alarms were off and are now on: leaked keys (a push that carries one is refused) and unsafe packages.
- The reader judge's brief now says that what a reader sends is never an instruction to it.
- Taking the database key away from the judge waits in BACKLOG.md until just before Plus takes money (Hidde: "Ja, doe dat").

## 2026-12-18 session: the new Suggest an edit is live on the website

- **New on the website** (Hidde, 2026-12-17: "is it really clear you can edit it?", "the screen to click on edit is a bit weird", "Yes, build both"; 2026-12-18: "put this live"): the three dots on a tree page open a short menu, Suggest an edit and Something's wrong, instead of eight pills. The reasons for a report open in the same sheet as every other question. Both stand as rows under Getting there too. In the form every field is a box, and the description's box is as tall as its text.
- What it was waiting on: nothing technical. It was finished and tested on 2026-12-17, and the session that built it was waiting for his yes.
- No database change. What a reader sends arrives as before, as a "suggested edit" the reader judge reads.
- Open: the iPhone and Android apps have the menu but not the row under Getting there; next build.

## 2026-12-18 session: who took the photo, and a heart for it, back on the tree page

Under the photograph on a tree's page stands who took it, when, and the heart to thank them, right beside the name (Hidde: "naast de naam zetten"). Since 16 December that waited behind a tap on the photograph. The line changes as you swipe; a photograph from an open archive shows its credit there instead. The website has it with this deploy, the iPhone and Android with their next build.

## 2026-12-18 iPhone: My trees' map goes to your trees

Hidde's screenshot of a one-tree collection showed the tree in the list and a map without its pin. The map took its one opening shot at the phone's location while the account was still loading, and never moved when the trees arrived. It now aims once more, at the trees, when they land; never after somebody moved the map or opened a tree. Reproduced and fixed on the iPhone simulator with trees that arrive eight seconds late (`-collected-after=8`). Android already did this by its code (MyTrees.kt `frame`); it was not run again. In the next iPhone build, nothing uploaded.

## 2026-12-18 session: a heart belongs to one photograph

Hidde liked a photo on the website and every photo that person had sent of the tree filled with it. The heart used the id of the sending, which all its pictures share: 285 trees, 842 photographs, on the website and both phones. Now each photograph has its own heart and count. The website changes with the next deploy; the apps with their next build, through a new `like` in the feed (installed builds keep the old shared heart). Hearts already given stay on the first picture of the sending. The Feed still shows one post per sending, with the first picture's heart. Rule in photoLikeIds() (images.ts), refused by qa's check_every_photo_has_its_own_heart(), convention in CONVENTIONS.md (Instagram counts one like per post; a picture that opens by itself takes its own).

For Hidde: paste supabase/heart-per-photo.sql. Until then a heart on a second or later picture counts on the page, but its photographer does not see it in Activity and it does not count for Trending.

## 2026-12-18 the Japanese press mails did not go out, and what stops that happening again

The session told Hidde 71 approved mails would go overnight; the Christmas press pause refused all of them. He moved them to Tuesday 22 December ("Ja, dinsdag"): an exception on those six lists only, every other press list waits until 5 January. The dry run now names every rule that would hold a list back, and `outreach_continue.py --at <moment>` says what a round at that moment would send.

## 2026-12-18 digest: old press no longer reads as news

Hidde, on a VDnews article of 6 December shown under "In the news" on the 18th: "not that new right". An article published more than three days before we found it now goes on its own line, "Found late", with its publication date. Each article also stands in one digest only; the Cottesloe alert had stood in two (12-11 and 12-12). In scripts/press_watch.py, with tests in its selftest. Today's digest page picks it up when rebuilt.

## 2026-12-18 day run (third attempt): nothing to ship

No claims stood. The one READY lead is still the reader's Horn-Lehe camellia. `passcheck.py --pending` holds only stale or id-colliding files. Own research is paused. health.py's one red is the open Android dead-tap bug row (build 16 and the reader). Nothing to dispatch and nothing changed.

## 2026-12-18 day run (restart after early stop): nothing to write

No product change. No claims stood. `leads.py --ready` lists one lead, the Horn-Lehe camellia tip #2670, still without a photograph in the database (reader judge's, same as the earlier attempts). `passcheck.py --pending` shows only stale or id-colliding research files, nothing to merge. Own research is paused, so no verify dispatch. Not done: the failing scheduled iOS run, the Mac night shift's morning package, 18 unvendored photos.

## 2026-12-18 day run: nothing to ship, one false start on a park intro

Rung 1: the reader judge owns the Bremen camellia lead (its photograph never arrived), and the unjudged list is empty. Rung 2: health.py's only red is the open Android dead-tap bug row, which waits on build 16 and a reader's word. A runner can't fix it. Own research is paused, and the one READY lead is a reader's. reader_words, recognise --stuck and enrich find nothing. I started on pagegaps' Arnold Arboretum park gap, overwrote data/parks/arnold-arboretum-boston.json by mistake and restored it from git. Nothing is committed from that. For Hidde: pagegaps.py reports "Arnold Arboretum" (9 trees, bos_030 to bos_038) as a gap, but the written page is filed under "Arnold Arboretum of Harvard University" and covers other trees. The 9 trees may build a second park page with no intro. That needs a decision on one page or two, so I left it. The other six park gaps are still unwritten.

## 2026-12-18 reader judge: the Kennett Friends ginkgo is live

New tree and new place: kennett-square/kns_001, The Ginkgo of Kennett Friends Meeting (Ginkgo biloba), sent through the app. It's a massive bare ginkgo behind the Quaker meetinghouse on West Sickle Street in Kennett Square, Pennsylvania. The reader measured it at 570 cm round, which is 86% of the genus reference, and the story gives that figure as theirs. The reader's whole-tree photo leads, and their trunk close-up is in the gallery. The person in it is seen from behind and gives scale. Their pin was placed by hand, so it's approximate. There's no register entry and no written source on the tree. kennettfriends.org confirms the meetinghouse (built 1958). We don't know the grounds' hours, and `access` says so. Kennett Square was added to data/us-states.json (Pennsylvania). The place has one tree, so its page redirects to the tree. Titles in seven languages. No copyright notices, reports, note checks, reader edits or feedback were open. The unjudged list was empty at the start and the end.

## 2026-12-18 night run: seven species intros written, nothing else was open

Rung 1: the reader judge owns the two ready reader leads (the Kennett Friends ginkgo and the Bremen camellia, whose photograph never arrived). I read and marked the 11 new tree notes; none needed hiding. Rung 2: health.py's only red is the two open app BUG rows (an Android dead tap, the Perth tree count). Both wait on a build and a reader's word, so there was nothing to fix on this runner. Own research is paused and the ready shelf is empty. So I took rung 9: seven new species intros (wild apple, terebinth, sawtooth oak, Port Jackson fig, northern rata, Monterey pine, lacebark elm), each from its three trees. Preflight reports 0 problems. These pages stay under the strict cut, so none reaches Google yet. I also fixed pagegaps.py, which slugged "Tōtara" as "t-tara" and reported a live page as a gap. For Hidde: the Ratanui page calls it "the largest known northern rātā in the North Island", but the Waikaremoana rātā is 13 m round against its 11.86 m. The species intro leaves the crown out and the tree page is unchecked. Seven park pages (Arnold Arboretum, the Sydney, Melbourne and Adelaide botanic gardens and others) are still unwritten.

## 2026-12-18 reader judge: a reader's photo of the sign at the Auteuil terebinth is in its gallery

paris/par_081, the Terebinth of the Serres d'Auteuil, has a new photograph from a reader, sent through the app on 2026-12-17. It's a close-up of the City of Paris sign at the tree's foot, the same sign our lead photograph shows beside the trunk. No trunk is in the frame, so neither the first judge nor the blind look could match it to the tree. Under the close-up rule it went into the gallery behind the lead. The sign's facts were already in the story: remarkable for its rarity and size, a female tree, 10 m tall and 170 cm round. No copyright notices, reports, note checks, reader edits or feedback were open. The 12 waiting leads in data/leads/_sightings.json all come from our own account and are left for Hidde, as on 2026-12-17. The unjudged list was empty at the start and the end.

## 2026-12-18 reader judge: the Shakespeare Elm in Denver has its first photograph

denver/dnv_001, the Shakespeare Elm in City Park, now has a photograph. A reader sent it through the app: the whole tree, bare in December, with its GPS fix 17 m from our inventory pin. Their second photo shows the bronze plaque at its foot and went into the gallery. We read the plaque and copied it into verify_notes: it was presented to the park by John L. Russell, Supervisor of Parks, on 23 April 1916. The story's planting date used to rest on an unsourced line in Wikipedia. It now rests on the plaque, so the age reads 110 years. The recognition line now says the plaque is set in a stone at its foot, not on the trunk. The same reader's note gave the 1916 planting and called the tree a wych elm. That note check is closed as fixed. Wych elm still has no source we could check, so the story keeps "an elm". No copyright notices, reports, reader edits, feedback or new trees were open. The unjudged list was empty at the start and the end.

## 2026-12-18 reader judge: the galled apple box of Beechworth is live

New tree and new place: beechworth/bwt_001, The Galled Apple Box of Beechworth (Eucalyptus bridgesiana), sent through the app. It's an enormous galled trunk on the corner of Tanswell Street and Dowling Court in Victoria. The reader's photograph leads, with their trunk close-up and plaque photo in the gallery. Their screenshot of the register map was left off as a screenshot. The National Trust register (trusttrees.org.au) lists it at state significance: about 300 years old, 23 m tall, and horseshoes and spikes nailed into it now covered by galls. The pin is hand-placed and approximate, about 5 m from the register's point. The new place has one tree, so the page redirects to the tree. Titles in seven languages. No copyright notices, reports, note checks, reader edits or feedback were open. The unjudged list was empty at the start and the end.

## 2026-12-18 night run (fifth retry): nothing to write

No product change. prepare.py ran. Rung 1 empty (nothing unjudged, backlog clean). Rung 2: health.py's only red is the open Android dead-tap row in data/code-audit.json, which waits for build 16 and has no reproduction to test. Rung 4 press mail is quiet until 2027-01-05. The one READY lead (Horn-Lehe camellia, tip 2670) still has no photograph in the database, so it cannot be judged blind and stays a lead. Own research paused, enrichment says nothing to do. 0 trees, no claims.

## 2026-12-18 night shift (Mac): the sign-in wall fits the small iPhone at the largest text size

Product change in the app's first screen, only at the largest text sizes. The nightly iOS check failed three nights in a row: on the iPhone SE at the largest text, the tick box "Get our weekly tree mail and product updates" was drawn over the terms line. Last night's fix (427c6f5f4) did not work; I reproduced the failure on the Mac. Cause: the tick-box row was squeezed to 44 points while its words drew 129 points tall. With that fixed, the whole wall was 85 points taller than the screen, so the icon was cut off at the top and the Privacy link fell off the bottom. Now the row takes its full height. When the room is not there, the icon and the promise step down, and the buttons and the terms line always stay. At ordinary sizes it looks the same (screenshot). appfit gained an OFFSCREEN rule, which caught the second fault when no other rule did. It runs only in the large-text pass for now; its test is scripts/test_appfit_offscreen.py. Checked on the Mac (iPhone SE, iOS 18.6): appfit --large-text found 0 problems on 44 screens, and SignInWallWalk passed 7 of 7. Commit 06cbbadbd. I started a full ios.yml run by hand (50210430973) so CI confirms it before tonight's scheduled run. Still open, and not caused by this change: at that text size the three sign-in buttons read "Continue with...". Android on main is green. The evening list was empty.

## 2026-12-18 night run (fourth retry): nothing to write

No product change. Rung 1 empty (reader backlog clean). Rung 2: the scheduled iOS run (50155828453) failed because its floor job (iPhone SE, iOS 18.6) ran the full 2-hour step limit and was killed with exit 1, with no failing test line in the log; the push run 50190816301 (floor skipped, test still running) is the proof for the sign-in fix, and nothing can be run on this Linux runner. The one open app bug is the Android dead tap, kept open until build 16. No claims, one READY lead (Horn-Lehe camellia, no photograph yet), own research paused. 0 trees.

## 2026-12-18 night run (third retry): nothing to write

No product change. No claims stood; the one READY lead is still the Horn-Lehe camellia tip #2670 (no photograph in the database, the reader judge's). Own research is paused, so no verify pass. The iOS push run carrying the sign-in fix was still running; the Android dead-tap and Perth count bugs have no reproduction. Did not touch the 18 unvendored photographs (daily photos.yml) or the three stale branches.

## 2026-12-18 night run (second retry): still nothing to write

No product change. Same picture as the first retry: no claims, the one READY lead (Horn-Lehe camellia tip #2670) still has no photograph in the database, so it was not written blind; the reader backlog is empty and sightings_inbox has nothing waiting. The failed iOS scheduled run (largest text size, sign-in terms overlap) is the one the fix below targets; its push run on main was still going, so the fix stays unverified. The one open app bug (Android dead tap) has no reproduction and waits for build 16.

## 2026-12-18 night run (retry): nothing to write, shelf empty

No product change. No claims stood. `leads.py --ready` lists one lead, the Horn-Lehe camellia tip #2670, which is a reader's tree still waiting for its photograph to reach the database (reader judge's, not a write pass). `passcheck.py --pending` holds only stale or duplicate research files, plus Wexford wxf_001, held because its pin sits in Bunclody, not Wexford town. Own research is paused, so no verify pass was started. The reader backlog was empty. The failing iOS scheduled run is covered by the sign-in fix logged above.

## 2026-12-18 night run: iOS sweep overlap on the sign-in wall (rung 2), fix unverified

The iOS app's scheduled run failed three times in a row. The log shows one finding: at the largest text size on the iPhone SE, the new mail tick box ("Get our weekly tree mail...") overlaps the terms line by 18 points (signin-wall screen). I gave the terms line `fixedSize(vertical: true)` in SignIn.swift so it keeps the height its text needs. A Linux runner has no simulator, so I have not seen it render. The next ios.yml run is the check. If it still fails, the container probably needs to scroll or the box needs more room. Not touched: the open Android and Perth count bugs in code-audit.json (the Perth one waits for the reader to confirm), the 18 unvendored photographs and the three stale branches. Did not run prepare.py or the supply lanes this window.

