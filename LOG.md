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
## 2027-01-02 reader judge: a note on the Brookwood Lock Oak read, nothing else waiting

- **Nothing changed in the product this run.** The reader who added the Brookwood Lock Oak (woking/wok_002) left a note on it. It gives the arm-span girth and says the tree is older than the canal, which the page already says. The note check is closed `holds` and the notes are marked read.
- Nothing else was waiting: no copyright notices, queue photographs, reports, readers' edits, feedback, tips or mailed photos. The 12 `lead` rows in _sightings.json with no hold are all `mine` (the owner's own photographs), so they are not reader work. reader_backlog --unjudged was empty at the start and the end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: a big oak beside the Brookwood locks is live in Woking

- **New tree: The Brookwood Lock Oak (woking/wok_002).** A reader sent it through the app; the same reader sent the Brookwood Country Park sequoia. It is a big open-grown oak on the Basingstoke Canal towpath, right next to a lock's balance beam. The photograph's own GPS and OpenStreetMap put it on the public towpath with lock gates a few metres away, so the pin is confirmed. The reader measured it at about 6 m round with outstretched arms and estimates 1,000 years. Both figures are given as theirs, as the rule says a reader's age must be; verify_notes records that six-metre oaks are more often a few hundred years old. The story names the canal's completion in 1794 (Wikipedia). It is now Woking's oldest tree by that estimate, so the intro, meta, question texts and a fourth FAQ mention it. Titles are in eight languages. There was one photograph and no extras; it is filed as `bare`, December. tree_approved.py mails the reader after the deploy.
- **The note on the Grinnell bur oak** (the low limb shows it grew up in open prairie; the ground was never ploughed) is already on the page. The note check is closed `holds` and notes are marked read.
- Nothing else was waiting: no copyright notices, reports, readers' edits, feedback or queue photographs. reader_backlog --unjudged was empty at the start and the end. qa --source-only, preflight (0 problems, after cutting Woking's question text back to 200 words) and i18ncheck were clean.

## 2027-01-02 reader judge: a prairie bur oak near Grinnell, Iowa, is live, a new place

- **New tree and place: The Bur Oak of Jacob Krumm Nature Preserve (grinnell/gnl_001), Iowa.** A reader sent it through the app with three photographs. It is a big, open-grown bur oak standing in the prairie grass, its lowest limbs spreading almost level just above the ground. OpenStreetMap puts the photograph's own GPS inside the Jacob Krumm Nature Preserve, a 450-acre Jasper County Conservation park open 5:00 to 22:30, so it is public. The pin is confirmed. The girth (about 3 m) and "older than settlement" are the reader's and are given as theirs. No register entry or article is near it. The reader's note becomes their own note. The intro, question texts, three FAQ and titles in eight languages are written, and Grinnell is added to us-states.json and the city aliases.
- **All three photographs are on the page.** The whole tree leads. The two further photographs show the same low limb and burr, so they are in the gallery (reader_extras `--same`). All three are filed as `bare`. tree_approved.py mails the reader after the deploy.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback or copyright notices. reader_backlog --unjudged was empty at the start and the end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: the 500-year-old Lambonnière oak is live at Pervenchères, a new place

- **New tree and place: The Lambonnière Oak (pervencheres/pvh_001), Orne, France.** A reader sent it through the app. It is a pedunculate oak over 500 years old and about 7.5 m round. The village roadman found it in a meadow in 1992. From 1993 the Association Faune et Flore de l'Orne raised public money for the site, which it now owns with more than 300 supporters. In 2015 it was voted the most beautiful tree in Lower Normandy. Guide Tourisme France and Sentiers en France confirm all of this. The reader placed the pin by hand about 1.4 km east, in the village. The tree is pinned on OpenStreetMap's named node at La Lambonnière, marked approximate. The intro, question texts, three FAQ and titles in eight languages are written.
- **Their photograph is not on the page.** It is a screenshot of a web page: rounded card corners and a website caption ("Le chêne de la Lombonnière") under a summer photo. The tree went live without it (`photo_unused` waits_for_their_yes). The standard doubt_photo_live mail asks whether they took it (hold_reply, row 3408). Their note reads as text copied from a website and is cut off mid-word, so it is kept off under `left`. It also says the trunk is hollow and gives a 2002 "arbre remarquable de France" label. No source we opened confirms either, so both stay in verify_notes only.
- **A new note on cop_066 (Copenhagen) was read.** It says the rampart stopped being a fortification by the 1870s, so the oak was probably planted then. The page already carries about 150 years as a reader's estimate, so nothing changed. Marked seen.
- Nothing else was waiting: no reports, note checks, readers' edits or copyright notices. reader_backlog --unjudged was empty at the start and the end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: a big oak on the Christianshavn rampart is live in Copenhagen

- **New tree: The Oak on Christianshavns Vold (copenhagen/cop_066).** The same reader who sent the Oléron cypress sent this one through the app. It stands on the grass beside the rampart path by Christianshavns Voldgade, next to a ball court and a playground. It has a short, burred trunk that splits at about head height into several thick limbs. It stands out on the rampart, so it went live under the closed list. The pin comes from the photograph's own GPS, so it is confirmed. The girth (about 2.5 m) and age (about 150 years) are the reader's and are given as theirs. The species, Pedunculate Oak, is also the reader's. A bare winter crown cannot settle oak against ash, and verify_notes says so. No register entry or article is near it. The golden retriever at its foot is not a person, so `people_shown` is false. Titles are in all eight languages. The reader's words become their own note. tree_approved.py mails the reader after the deploy.
- **The reader's new note on ole_001 was read.** It says how the wind and salt shaped the cypress. It doubts nothing and adds no figure, so no check was needed and it was marked seen.
- Nothing else was waiting: no reports, note checks, readers' edits, feedback or copyright notices. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: a wind-shaped cypress on the Île d'Oléron is live, a new place

- **New place and tree: The Monterey Cypress of Saint-Denis-d'Oléron (saint-denis-d-oleron/ole_001).** A reader sent it through the app. It grows beside a gravel path at the northern tip of the island, north of the hamlet of Les Moricières. The trunk splits near the ground into leaning, twisting limbs, and one long pale limb runs out almost level over bare roots. It stands out on that bare tip of the island, so it went live under the closed list. The pin comes from the photograph's own GPS, so it is confirmed. The girth (about 1.2 m) and age (about 100 years) are the reader's and are given as theirs. No register entry or article is near it. The reader's words become their own note. The species uses our canonical name, Monterey Cypress (Cupressus macrocarpa). Titles are in all eight languages, and city_names.py found no other names for the place. tree_approved.py mails the reader after the deploy.
- **The own-account shrine camphor (d92928e3) is now a duplicate of nagoya/ngy_002.** An earlier run left it as a lead. I laid it beside the page's lead photograph: it is the same Atsuta camphor, by the moss-covered root mound under the shimenawa rope, with the fence and the shrine shelter. It was sent from our own account with a coordinate in Amsterdam, so it is never published.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback or copyright notices. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: a winter view in the Ariostea ginkgo's gallery, a duplicate send left off

- **The Ginkgo of the Biblioteca Ariostea (ferrara/fer_004) has a reader's winter photograph in its gallery.** It was sent through the app. The ginkgo is bare, seen through the courtyard railings, with its own golden fan-shaped leaves on the gravel. It is the same tree as our summer lead: a short bole that splits low into several long straight stems, the right-hand one leaning out. The blind look said `cannot_tell` because the railings hide much of the frame. The GPS is 17 m from our confirmed pin and nothing speaks against it, so the photograph went up. Two out-of-focus bars cover a large part of the picture, so our Commons photograph keeps the lead. The reader's photo is `strip` with `tree_small`. `season_seen` is bare, taken January. The mail goes with the after-deploy batch.
- The same reader sent the same file twice at the same moment. The two were byte-identical, so the second (e31dc4dc) is rejected as a duplicate.
- The only other waiting item in the inbox is the own-account camphor lead d92928e3. An earlier run today already filed it as a lead, and it stays one. Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback or copyright notices. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: a second Highworth oak, the Field-Edge Oak, is live

- **New tree: The Field-Edge Oak of Highworth (highworth/hwt_002).** The reader who added the Valley Oak sent it through the app as another photograph of the Valley Oak. It shows a different tree. It is a big old oak in snow at the edge of a ploughed field. Its trunk is short, very broad and flared, with a hollow on the left, and it splits low into two huge sprawling limbs. The Valley Oak's trunk is taller and narrower. It splits higher into several upright stems, with a torn stub on the right, and it stands in a rough meadow. The blind look found no shared feature. The photograph's coordinate is 681 m south of the Valley Oak's pin. So the verdict was `other_tree`, and it went live as a tree of its own under the closed list. The pin is approximate, because the app sent no location_kind. The species is given only as the genus (oak). The `access` line names public footpath HH16 nearby and says we do not know whether a path passes right by it. A boy stands at its foot (`people_shown`), so any photograph of it without people will take the lead. `season_seen` is snow, taken January. Highworth's intro, meta, question texts and FAQ now say two trees. Titles are in all eight languages. tree_approved.py mails the reader after the deploy.
- The photograph's coordinate falls on the spot where the reader first placed the Valley Oak's pin by hand on 2026-12-12, before a photo fix moved it 662 m north. I took that to mean this oak is the one at this spot. The Valley Oak's photographs all show the other trunk.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips or copyright notices. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: a second view in the Sunken Lane Yew's gallery

- **The Sunken Lane Yew of Weston-under-Penyard (weston-under-penyard/wup_001) has a new photograph in its gallery.** It comes from the reader whose photograph now leads the page, sent on the same day. It shows the yew from further to the right along the bank: both stems on one root plate spilling down the red earth. It is sharp, in daylight, with nobody in it. I matched it by the slimmer right-hand stem and its limb reaching out to the right. The blind look could not match it, and no GPS speaks against it, because the coordinate was our own pin echoed back. So it goes in the gallery (`strip`), and the lead, which shows the whole tree better, stays. No `season_seen`, because a yew is evergreen. The photo-live mail goes in the weekly bundle.
- A third photograph from the same reader (0fefd8a1) was the same frame as the page's lead, seconds apart, so it was rejected as a duplicate. The blind look saw the same.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips, mailed photos, readers' words or copyright notices. d92928e3 in the inbox is our own test lead from the previous run, and it stays a lead. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: nothing from readers; one of our own test photographs filed as a lead

- **Nothing changed on the site.** No reader had sent anything new.
- The one queued photograph (d92928e3) came from our own account (`mine`). It was named "Demo", sent for the Totteridge Yew (london/lon_001), with a coordinate in Amsterdam. It shows a camphor with a shimenawa rope at a Shinto shrine, not the yew, so the verdict was `other_tree`. It is now the 13th `mine` lead. Our own photographs are never published or credited, so it stays a lead.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips, mailed photos, readers' words or copyright notices. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: a new lead photograph for the Sunken Lane Yew of Weston-under-Penyard

- **The Sunken Lane Yew (weston-under-penyard/wup_001) has a new lead photograph.** A second reader sent it through the app (taken 2026-12-27). It shows the whole yew, sharp and in daylight, with its roots pouring down the red bank, and nobody in it. It is the same tree: the narrower second stem right of the main trunk, with its hooked limb, is in both photographs, and the blind look agreed. The page's earlier photograph has a child standing among the roots (`people_shown`), so the new one leads (`add`) and that one moves to the gallery. No `season_seen` because a yew is evergreen. The pin stays put, because the reader's coordinate was our own pin echoed back. tell-readers.yml mails the reader after the deploy.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips, mailed photos, readers' words or copyright notices. The 12 open `mine` leads are our own account's and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: a second reader photograph on the Valley Oak of Highworth

- **The Valley Oak of Highworth (highworth/hwt_001) has a new photograph in its gallery.** A reader sent it through the app. It shows the oak at winter dusk as a silhouette against a blue sky. It is the same tree as the page's photographs: the same torn limb stub sits low on the right of the trunk. The blind look agreed. The page's daylight photograph shows the trunk better, so it still leads, and the new one goes behind it (`strip`, `season_seen` bare, taken January 2026). The photo-live mail goes through the usual weekly bundle.
- **One further photograph from the Hackberry of Isola Rizza's send (isr_001) stays off the page** as `other_tree`. It shows a rough-barked conifer trunk beside a wall and a stone post, not the hackberry's smooth grey stems. It shows only the trunk with netting at its foot, so nothing in it says the tree is worth a walk of its own. It was not made a tree.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips, mailed photos, readers' words or copyright notices. The 12 open `mine` leads are our own account's and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 a mail that went no longer drops out of the send log

- **Two sessions mailing at the same moment can no longer wipe each other's line.** Nothing changed on the site or in the app, and nobody was mailed twice.
- **What happened at 12:09:** two sessions in the main folder each ran `outreach_send.py`, and their mails left half a second apart (12:09:56.7 and 12:09:57.2). Each run kept its own copy of the send log from its start and wrote it back whole, so the second took the first one's line out. The digest build beside it had no part in it. The batch status and the OUTREACH.md row were not lost: that session only wrote them if the line was there.
- **The fix:** every script that writes the log now goes through `scripts/send_log.py`: one writer at a time, on the file as it is at that moment, replaced whole. Used by outreach_send, sent_once, contributor_reply, ambassador (three mails), signin_last_call, opt_out, sent_drafts and outreach_inbox. A log that cannot be read is never replaced by a new one, and an ambassador mail whose line cannot be written now says so.
- **Two more gaps of the same kind, closed in `private_store.py`:** a line written while a push or pull was waiting for Supabase could be overwritten. Pulls and pushes in one folder now wait for each other, and what was written meanwhile stays.
- Test: `scripts/test_send_log.py`, which replays 12:09 through the real sender. It failed on the old code and runs in qa with every push. It also refuses a script that writes the log by itself.
- **Not covered:** two machines pushing the log to Supabase in the same second (GitHub and this Mac). Each folder has its own lock.

## 2027-01-02 reader judge: nothing changed on the site; a website's picture kept off the Camphor Tree of Isola Bella

- **An app photograph sent for the Camphor Tree of Isola Bella (stresa/stx_002) stays off the page.** It is a phone screenshot of ilregistrodeglialberi.it's page for the tree, with the browser bar, the site's close button and its caption round the picture, so the photograph is that site's (`not_theirs`). The trunk fits our camphor, but the tree stays without a photograph. Its coordinate was our own pin echoed back. No mail went: a photograph for a tree we already map has no submissions row.
- This is the third picture today from the account that sent the Street View frames for the Hackberry of Isola Rizza and the Black Poplar of Vallese. **For Hidde:** the waiting draft to them (drafts/reply-reader-oppeano-poplar-2027-01-02.md) now says so, with one sentence you could add. Its mail text is unchanged.
- Two new notes from the same reader, under their hackberry and their poplar, say where each stands and what it looks like. Neither doubts anything or falls under a reason to hide. Both are marked read.
- Nothing else was waiting: no reports, note checks, readers' edits, feedback, tips, mailed photos, readers' words or copyright notices. The 12 open `mine` leads are our own account's and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: the Black Poplar of Vallese live, a new place near Verona; its picture was Street View

- **New place, Oppeano (Province of Verona), with one tree: the Black Poplar of Vallese** (oppeano/opp_001). A reader sent it through the app today. It is on Italy's national list of monumental trees (MASAF 01/G080/VR/05: 675 cm round, 22 m tall), 15 m from the reader's pin, and OpenStreetMap maps a "Pioppo Monumentale" on the same spot. The pin is on the register's point and is approximate. The story gives the register's figures, plus the reader's own girth (about six metres) and age (about 80 years) as theirs. Titles are in eight languages, and the Japanese place name was added through city_names.py.
- **The picture they sent is not on the page.** At full size it carries "(c) Google" watermarks over a car window and the crown: it is a Google Street View frame (`photo_unused` not_theirs). This is the same account that sent a Street View frame for the Hackberry of Isola Rizza this morning. So the page has no photograph yet.
- **For Hidde: a mail to this reader waits for your yes** in drafts/reply-reader-oppeano-poplar-2027-01-02.md, in Italian with the English beside it. No automatic mail fits. tree_approved.py sends nothing for a tree without the reader's own photo. `doubt_photo_live` would promise to add the picture on a yes, and `not_theirs` would say a photo of their own puts the tree on the map, which it already is. They were mailed today, so the one-week rest applies (`recent_ok` or 2027-01-09). Add the link once the page is deployed. (done 2027-01-02: sent on his yes)
- Nothing else was waiting: no queued photographs, reports, note checks, readers' edits, new notes, feedback or copyright notices. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck, season_seen --check and mailcheck were clean.

## 2027-01-02 digest: a link scanner's error no longer colours the web light

- Nothing changed in the product. The web light was orange on one report from the home page, "Object Not Found Matching Id:2, MethodName:update", the message an embedded Chrome such as a mail link scanner gives when its own bridge loses an object. None of our code has that text. scripts/web_errors.py now leaves it out, with a test.
- The Mac's main folder held a second copy of the night shift's log commit, which blocked the digest from taking in main. The copy is gone; every unsaved edit stayed.

## 2027-01-02 night shift (Mac): nothing red, the button test did not run

- Nothing changed in the product. The run started at 06:06 instead of 03:00, commands were slow, and the 06:45 stop passed before any simulator work. **The iPhone button test did not run.**
- The newest finished iPhone and Android test runs on main are green. The evening list was empty and the weekly list of 2026-12-28 has no open warning.
- Updating the main folder overlapped with another update of it, and unsaved edits in 73 files were left in a stash. They are back in the folder and the stash (581b64755) is kept. Two night parts can still run main_folder.py at the same time; that is not fixed.

## 2027-01-02 reader judge: nothing changed on the site; a Street View picture kept off the Hackberry of Isola Rizza

- **Two app photographs sent for the Hackberry of Isola Rizza (isr_001) stay off the page.** They are the same file twice. The picture carries "(c) 2026 Google" watermarks across the sky, the crown, the cars and the kerb: it is a Google Street View frame, not a photograph the reader took. The first is held `not_theirs` and the second rejected as a duplicate of it. Neither was in the strip. No mail went: a photograph sent for a tree we already map has no submissions row, and hold_reply.py said so. The reader's own photograph still leads the page.
- One new note, on the Provost's Plane (dub_005), is a short word of praise with nothing to check or hide. It is marked read.
- Nothing else was waiting: no reports, note checks, readers' edits, feedback, tips or copyright notices. The 12 open `mine` leads are our own account's and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: the Hackberry of Isola Rizza live, a new place near Verona

- **New place, Isola Rizza (Province of Verona), with one tree: the Hackberry of Isola Rizza** (isola-rizza/isr_001). A reader sent it through the app. It is a Mediterranean hackberry (bagolaro) beside the parish church of Santi Pietro e Paolo. The photograph shows a broad mossy trunk that splits at head height into six or more smooth grey stems under a yellowing crown. It is sharp, in daylight and colour, with nobody in it and no text over it, and it leads the page. The reader measured 420 cm round, which is large for the species, and gives about 100 years. Both figures are stated on the page as theirs (girth in the story, not in `girth_cm`). OpenStreetMap already maps a "Bagolaro monumentale" 7 m from their pin, and the church is about 40 m away. The tree is not on the MASAF national list. The pin was placed by hand, so it is approximate. `season_seen` is turning; the file has no date, so it is filed as November from the autumn colour. Titles are in eight languages and the Japanese name was added through city_names.py. The congratulation mail goes through tell-readers after the deploy.
- Nothing else was waiting: no queued photographs, reports, note checks, readers' edits, new notes, feedback, tips, mailed photos, readers' words or copyright notices. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: nothing changed on the site; one mail reply goes to Hidde

- **For Hidde: feedback 3398, a reply to our "Your photo has its own page" mail.** The reader says their photograph, which went live on 2026-12-30 as the Many-Stemmed Fig of Fern Gully (melbourne/mel_030), shows the Leaning Fig over the Boardwalk (mel_018) from the other side. I laid it beside all three Leaning Fig photographs again. Theirs has four or five smooth stems that part at ground level. The Leaning Fig is one fluted, buttressed trunk that forks only well above head height. That difference is in the tree itself, not in the angle. A fresh blind look (trunk-blind) also said two different trees, as both looks did on 2026-12-30. mel_030 stays live as its own tree, with the check written into its verify_notes. A suggested reply, signed Ancient Trees and clean in mailcheck, waits for your yes in drafts/reply-reader-3398-2027-01-02.md. The row is closed `needs_hidde`. (done 2027-01-02: sent on his yes)
- Nothing else was waiting: no queued photographs, reports, note checks, readers' edits, new notes, tips, mailed photos or copyright notices. The 12 open leads marked `mine` come from our own account and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: the Great Zelkova of Nerima Hakusan Shrine has a reader's winter photograph in its gallery

- **The Great Zelkova of Nerima Hakusan Shrine (tokyo/tok_018) has a reader's photograph in its gallery, and its pin is now exact.** A reader sent it through the app today: a close winter view of the huge, hollowed, propped trunk with its shimenawa rope and bamboo wrap, at the foot of the stone stairs up to the shrine. I matched it to our Commons lead by the massive pale trunk propped on its right, left of the foot of the stairs. The blind look said `cannot_tell` because our photograph was taken from across the forecourt. Nothing speaks against the match, so the verdict was `add`. Two people walk up the stairs in it, so it is flagged `people_shown` and sits behind our lead. `season_seen` is bare. The pin moved 56 m, from the national register's approximate point to the photograph's fix, and is now confirmed. The reader's photo mail goes in their weekly bundle, because their last mail was six days ago.
- The one new note, under the Boundary Beech of Solàn (imr_001), gives directions and praise. It doubts nothing and gives no fact, so it was marked read.
- Nothing else was waiting: no reports, note checks, readers' edits, feedback, tips or copyright notices. The 12 open leads marked `mine` come from our own account and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: the Spreading Horse Chestnut of Wombat Hill leads with a reader's summer photograph

- **The Spreading Horse Chestnut of Wombat Hill (daylesford/dyl_002) is now led by a reader's photograph.** A reader sent it through the app today. It is sharp, taken in daylight in summer leaf, with the whole crown in the frame and nobody in it. I matched it to the page's photograph by the short fluted trunk splitting at about two metres into a ring of spreading limbs, with the old gun on its plinth at the foot. The blind look said `cannot_tell`: the two were taken from opposite sides. Its GPS is 23 m from our pin and nothing speaks against it, so the verdict was `add`. The earlier lead, where a visitor poses beside the trunk, moved to the gallery and is now flagged `people_shown`. `season_seen` is green.
- **The Blue Atlas Cedar of Wombat Hill (dyl_001) has the same reader's photograph in its gallery.** It is a close view with the blue skirt sweeping to the lawn, and that skirt hides the trunk. Neither I nor the blind look could match it to our lead, and its position is at our pin, so it went in as `strip` (`cannot_tell`, close_up) behind the lead. The cedar's plaque photograph in the gallery is now flagged `sign_subject`.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback or copyright notices. The 12 open `mine` leads belong to our own account and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: the Big Tree of Guildford leads with a reader's whole-tree view

- **The Big Tree of Guildford (castlemaine/cmn_003) is now led by a reader's photograph of the whole tree.** A reader sent it through the app today. It is taken from across the road and shows the whole river red gum, from the flared reddish base behind the bollards up to the crown against a blue sky. It is sharp, in daylight and colour, with nobody in it. I matched it to the page's close-ups by the long low limb to the left, the short horizontal limb to the right and the epicormic clump, and the blind look said `yes` on the same limbs. Its GPS is 0 m from our pin. The verdict was `add`, and it now leads; the earlier close-ups (also a reader's) and the sign are in the gallery. No `season_seen` (evergreen). The pin is unchanged. The photo mail goes through the usual route after the deploy.
- The same reader left a note on the tree today. It mentions a reconciliation bench across from it, made from one of the tree's fallen limbs. I read it and marked it seen. It doubts nothing and gives no measurement, so the story is unchanged.
- Nothing else was waiting: no reports, note checks, readers' edits, feedback, tips or copyright notices. The 12 open `mine` leads belong to our own account and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: the Forked Stone Pine of Castlemaine has a reader's photograph in its gallery

- **The Forked Stone Pine (castlemaine/cmn_002) has a new reader's photograph in its gallery.** A reader sent it through the app today. It is a stone pine with two long stems, shot from below into the umbrella crown against a blue sky. It is sharp, in daylight and colour, and upright. Shrubs in front hide the base, the fork and the register tag, so neither I nor the blind look could match the trunk to the page's photographs (both `cannot_tell`). Bark, build and crown agree. The stems look closer together than our V, which a side-on angle explains. A second two-stemmed pine stands nearby, so it could still be that one. Nothing rules it out: its position is 31 m from our pin, with no `location_kind`. Under the 2026-12-20 rule it went in the gallery (`strip`), never the lead. `season_seen` green. Pin unchanged. The photo mail goes through the usual route after the deploy.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips or copyright notices. The 12 open `mine` leads are our own account's and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: the Royal Oak of Castlemaine has a reader's summer photograph in its gallery

- **The Royal Oak of Castlemaine (castlemaine/cmn_001) has a second reader's photograph.** A reader sent it through the app today. It shows the oak in full summer leaf from under the crown: the short, thick trunk splits low into massive limbs, one running out long and low to the left, and the stone block stands at its foot. It is sharp, in daylight and colour, and upright. I matched it to the page's lead by that low fork and the long left limb. The blind look answered `cannot_tell`: the angles were too different for it. It saw no second tree, and its GPS is 0 m from our pin, so the photograph went up under the 2026-12-20 rule. A woman stands beside the trunk looking up (`people_shown`), so it went in the gallery behind the lead, which shows nobody. `season_seen` green. Pin unchanged. The photo mail goes through the usual route after the deploy.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips, mail-quote yeses or copyright notices. The 12 open `mine` leads are our own account's and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems), i18ncheck and season_seen --check were clean.

## 2027-01-02 reader judge: nothing changed on the site; a Kenrokuen pine held

- Nothing changed in the product this run.
- A reader sent a winter photograph through the app for **the Karasaki Pine (kanazawa/kan_003)**, which still has no photograph. It shows a different pine. The photo is of a tall, upright pine with one central snow-rope pole, standing on a snowy moss lawn in a row of pines. There is no pond in the frame. The page describes a tree that runs out low and wide over Kasumigaike. Our pin is approximate (the pond) and the photo has no `location_kind`, so distance settled nothing. The verdict is `other_tree`. Judged as a new tree, it is held `not_special`: it is a garden pine no bigger than its neighbours, and the garden ropes more than 800 trees each winter. This is a judgement call, so it shows on his inspect page. The rules send no mail for this.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips, mail-quote yeses or copyright notices. The 12 open `mine` leads are our own account's and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: the Raised-Root Pine in Kenrokuen has a reader's winter photograph leading

- **The Raised-Root Pine (kanazawa/kan_004) now leads with a reader's photograph.** They sent it through the app today. It shows the whole black pine on its moss mound, with the bare roots standing above the ground, the trunk splitting above them, the prop poles round it and fresh snow on the lawn. It is sharp, in daylight and colour, and upright. Its GPS is 19 m from our pin. I matched it to our Commons close-up by the raised roots under the fork. The blind look answered `cannot_tell`: in a wide view the roots are too small to match one by one. It saw no second tree, and no GPS speaks against it, so the photograph went up under the 2026-12-20 rule. The Commons close-up moved to the gallery. `season_seen` snow, month 1. Pin unchanged (ours is confirmed). The photo mail is queued for after the deploy.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips, mail-quote yeses or copyright notices. The 12 open `mine` leads are our own account's and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: the Shire Secretary's Cedar has its first photograph

- **The Shire Secretary's Cedar (learmonth/lrm_003) now has a photograph.** A reader sent it through the app, and the page had none before. It shows the whole deodar in daylight, from the trunk to the top, standing over the High Street footpath beside a picket fence. The drooping branch tips and the height fit the recognition line. There was nothing on the page to compare it with, so no blind look was needed, and it leads the page. A person stands on the verge at its foot, so it carries `people_shown`: the first photograph without a person takes the lead from it. The pin was not moved. The coordinate was our own register pin sent back (0 m, no `location_kind`). No season is set, because it is an evergreen. The photo mail goes through the usual route after the deploy.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips, mail-quote yeses or copyright notices. The 12 open `mine` leads are our own account's and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: the Blue Cedar of Coghills Creek has its first photograph

- **The Blue Cedar of Coghills Creek (learmonth/lrm_004) now has a photograph.** A reader sent it through the app, and the page had none before. It shows the whole cedar in daylight beside the weatherboard Coghills Creek Community Hall, with the hall's name board in the frame. That fits the story and the recognition line ("the only big tree beside the hall"). There was nothing on the page to compare it with, so no blind look was needed, and it leads the page. A visitor stands at the left, so it carries `people_shown`: the first photograph without a person takes the lead from it. The pin was not moved. The coordinate was our own pin sent back (0 m, no `location_kind`). No season is set, because it is an evergreen. The photo mail goes through the usual route.
- Nothing else was waiting: no reports, note checks, readers' edits, new notes, feedback, tips, mail-quote yeses or copyright notices. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-02 reader judge: nothing changed on the site

- Nothing changed in the product this run. No new tree or photograph was waiting.
- One note check was closed as `holds`: a note under the Courthouse Pohutukawa of Gisborne (gsb_001) gives its planting year and clipped crown. The reader who added the tree wrote it, and both facts are already on the page. Two more new notes are praise (the Beedelup karri forest and the Prado cedar in Montevideo), with no doubt or fact in them. All three are marked read.
- Nothing else waited: no queued photographs, reports, readers' edits, tips, feedback, mail-quote yeses or copyright notices. The 12 open `mine` leads are our own account's and stay leads. reader_backlog --unjudged was empty at start and end. qa --source-only, preflight (0 problems) and i18ncheck were clean.

## 2027-01-01 reader judge: the courthouse pohutukawa live in Gisborne

- **New place, Gisborne (New Zealand), with one tree: the Courthouse Pohutukawa of Gisborne** (gisborne/gsb_001). It was sent through the app with a photograph carrying its own GPS fix. The photograph shows the whole tree from across Customhouse Street, clipped into one huge even dome of dark green and full of buds. It stands by the footpath and can be seen from the street. The pin is where the reader stood, a few metres off, and is confirmed. The Ministry of Justice lists the courthouse at 1 Customhouse Street, which matches the pin. There is no register entry, and I found no written source for the planting year 1892, so the page gives it as the reader's. The "Christmas tree" line comes from the Department of Conservation. The story is three sentences and the reader's photograph leads. Also: titles in eight languages and the place's names in other languages (city_names.py). The congratulation mail goes from tell-readers.yml after the deploy.
- The first id, gis_001, was already used by Goose Island State Park. tree_titles showed it, and I renamed the new tree to gsb_001 before the push. Preflight does not catch an id used by two cities: worth a check.
- No reports, note checks, new notes, edits to readers' own trees, queued photographs, open feedback or copyright notices. reader_backlog --unjudged was empty at start and end.

## 2027-01-01 reader judge: the karri forest of the Beedelup Falls Walk live in Pemberton

- **Pemberton gets a fifth tree: the Karri Forest of the Beedelup Falls Walk** (pemberton/pem_005), sent through the app with a photograph and a pin the reader placed by hand. The photograph shows tall pale karri rising from the far shore of a lake, with dead white trunks standing in the water. It went live as an ensemble: the forest is what people come for, and it is seen from one spot on the walk. OpenStreetMap puts the pin on the Beedelup Falls Walk, so it is approximate and marks the viewing spot. There is no register entry, and the reader gave no age or girth. The story is two plain sentences and the reader's photograph leads. Pemberton's intro and question texts now say five trees. Titles in eight languages. The congratulation mail goes from tell-readers.yml after the deploy.
- No reports, note checks, new notes, edits to readers' own trees, queued photographs, open feedback or copyright notices. reader_backlog --unjudged was empty at start and end.

## 2027-01-01 reader judge: a cedar in Montevideo live, a reader's photo on the Vouves olive

- **New place, Montevideo (Uruguay), with one tree: the Cedar of Lebanon in the Prado** (montevideo/mvd_001), sent through the app with a photograph and a pin the reader placed by hand. The photograph shows a big cedar standing alone on a lawn beside a curving path, its branches in flat tiers and one long low limb. The pin falls on a footpath inside Parque Prado, so it is approximate. No register entry and no write-up of the tree turned up; a reader's tree needs neither. The story gives only the park's facts (largest of Montevideo's parks, 1873, Miguelete Creek; Wikipedia) and what the tree looks like. No age is given and none is invented. The reader's photograph leads. Also: city-aliases and titles in eight languages.
- **The Olive Tree of Vouves (crete/crt_001)**: a reader's May 2025 photograph of the whole olive from a corner of its stone-walled bed now sits in the gallery behind our Commons lead. The enclosure matches ours exactly. But the crown hangs almost to the ground and hides the trunk, so neither my look nor the blind look could match a feature of the trunk itself. Nothing about where it was taken speaks against it, so it went up, and a photograph we cannot match stays out of the lead spot.
- No reports, note checks, new notes, edits to readers' own trees, open feedback or copyright notices. reader_backlog --unjudged was empty at start and end. The remaining waiting leads in _sightings.json are all our own account's (`mine`), which are never published automatically.

## 2027-01-01 reader judge: Fallbrook's Moreton Bay fig live

- **New place, Fallbrook (San Diego County, California), with one tree: the Moreton Bay Fig of Fallbrook** (fallbrook/fbk_001), sent through the app with a photograph and a pin the reader placed by hand. The photograph shows the whole spreading fig with a "Historic Tree" sign at the edge of its mound. The Fallbrook Historical Society has written up its history: planted about 1917 on the homestead of James Henry Bush; when the land was sold, the sale required the tree to be kept; as a boy in the 1920s Marion Clemmens played marbles under it; it appears on the town's signs. The story uses those facts. Age: about 110 years, which is the Society's figure and also the reader's. The pin is about 25 m from the Carl's Jr. the Society names, so it fits, but it stays approximate. The reader's photograph leads. Access: seen from the parking lot, and the sign asks people not to go past it.
- The one further file was the same picture again, left out as a duplicate. Added Fallbrook to us-states.json (California) and city-aliases, and titles in eight languages.
- No reports, note checks, new notes, edits to readers' own trees, queued photographs, open feedback or copyright notices. reader_backlog --unjudged was empty at start and end.

## 2027-01-01 reader judge: two new ambassadors, Tacoma and Kilmacanogue

- **Tacoma and Kilmacanogue have ambassadors**: two readers answered our mail asking to look after their place, and that answer is the yes, so both badges are on (`ambassador.py --grant --send`). This machine had no mail credentials, so the standard "Looking after" welcome did not go; the next knock's `--welcome-missing --send` sends it. The Tacoma reader asked how much time it takes: the welcome says "Whenever you have time", so it needed no draft (feedback 3388, 3389 closed handled).
- One new note, under the Chestnut of Renaio (barga/bga_001): it is the adding reader's own text, naming the five monumental chestnuts of Renaio, and the page and its leads already carry that. It doubts nothing; marked seen.
- No photographs, leads, reports, note checks, readers' edits, tips or copyright notices waited. The 12 `mine` leads are our own account's. reader_backlog --unjudged was empty at start and end.

## 2027-01-01 reader judge: first photograph for the Willow Oak Circle in Washington DC

- **The Willow Oak Circle (washington-dc/wdc_009) has its first photograph**: a reader's October shot of the ring of willow oaks from the path, sharp and in daylight, and it leads. Its pin moved 51 m to the photo's GPS fix and is now confirmed. I ran the publish without `--send`, so the photo-live mail was not queued; I queued it afterwards with the script's own `queue_mail()`, and it goes out with the next after-deploy flush.
- The same reader reported a hand-moved pin for this tree, about 20 m from the photo's fix. The photo's GPS fix stays (rule: a photograph's GPS beats a hand-moved pin). Closed with the standard pin thank-you (report 1000266).
- No note checks, readers' edits, new notes, feedback, tips or copyright notices were open. The 12 `lead` rows in _sightings.json without a hold are all our own account's photographs (`mine`), which never auto-publish, so this run left them alone. reader_backlog --unjudged was empty at start and end.

## 2027-01-01 reader judge: the Chestnut of Renaio live in Barga

- **New place, Barga (Tuscany), with one tree: the Chestnut of Renaio** (barga/bga_001), sent through the app with three photographs and the photo's own GPS. It's a hollow sweet chestnut split into two huge burred stems, beside the road in the mountain hamlet of Renaio. A stone carved with a verse at its foot (9 July 2006) says it has given fruit for 700 years. The reader also says 700 and measured it at 11.65 m round; the girth is given in the story as their measurement. Confirmed pin, their photograph leads. I could read the stone only in part; its full text is in verify_notes.
- The two other photographs show two **other** old chestnuts of Renaio (the reader's note says there are five close together). They have no location of their own, so they stayed off this page (`other_tree`) and are recorded as leads in data/leads/barga.json. A coordinate from a visitor would put them live.
- Removed "Barqa" from Barga's search names: city_names.py had added it, and that is the Libyan region.
- The one new note (on the Glencormac yew, from its own sender) gives Fennell's book as its source. That is already on the page, so it is marked read and nothing changed.
- Titles in eight languages. No reports, note checks, edits to readers' own trees, queued photographs or copyright notices were open. reader_backlog --unjudged was empty at start and end.

## 2027-01-01 reader judge: the Glencormac yew live in Kilmacanogue

- **New place, Kilmacanogue (Co. Wicklow), with one tree: the Glencormac yew** (kilmacanogue/kmg_001), sent through the website with a photograph of its fluted trunk. It stands at the end of the yew walk in the Avoca Handweavers garden, long thought Ireland's oldest and largest yew: 6.19 m round in 2009 (Tree Register of Ireland, via the Ancient Yew Group), 500 years or more in the national heritage-tree survey. Their photograph leads. The pin is the coordinate they typed off a map, 67 m from the register's point, so it is approximate. Open during the shop's hours. The Heritage Trees row had kept it a lead because nobody had confirmed the garden is open; the reader and Fennell's text both say it is.
- Titles in the app's eight languages; the congratulation mail goes after the deploy (tree_approved.py waits for the feed).
- Nothing else waiting: no queued photographs, reports, note checks, edits to readers' own trees, new notes or feedback. reader_backlog --unjudged empty at start and end.

## 2027-01-01 session: a reader's tree live sooner

- **From sent to live took 35 to 55 minutes today; three waits are shorter now** (Hidde: "Bouw ze alle drie"). Nothing a visitor sees changed.
- **The judge starts two minutes after a tree is sent, not ten** (reader-judge.yml). On a busy day it starts more often, which costs more tokens. Revert: `sleep 600`.
- **The browser check before every deploy runs in three Chromes that share the list**: 182 seconds in a trial build, where it was 460 to 480. All 61 checks still run, each once (test_pagecheck_split.py, run by qa). On the Mac Chrome hung for minutes on closing after the last check, so each share ends its own Chrome once its verdict is in; a share stuck for 12 minutes prints where and is red.
- **Small copies of photographs are kept between deploys**: 23 seconds where it was 176. All 7,420 were made again every time. They are stored under the hash of their photograph, so a replaced photograph never keeps its old copy.
- **Measured on the first tree sent afterwards** (the Glencormac yew, 19:33 UTC): live 20 minutes later. Its site update took 10 minutes, with nothing ahead of it in the queue.

## 2027-01-01 reader judge: nothing new to judge, the Poole pine's note read

- **Nothing changed in the product.** No photographs, readers' trees, reports, readers' edits, feedback or copyright notices were waiting. `reader_backlog.py --unjudged` was empty at the start and at the end.
- **The one note check:** the Poole pine's note is its reader's own description, now their note on the tree. It was flagged "dead" only because it says "uprooted", and it describes a living tree, so it was closed `holds`. Its one new fact, that the tree is named in the 2017 Poole Park arboricultural survey, is recorded in verify_notes. It stays out of the story because we found no copy of the survey.
- Twelve leads in _sightings.json still read `lead` with no hold. All are from our own account (`mine`), are never published automatically, and their files are not on this machine, so they are not readers' work.

## 2027-01-01 session: Android, an address can be typed again under Move the pin

- **On Android the address field on "Where is it really?" lay hidden behind the title bar**, so nobody could type an address there. It now stands right under the bar, as on the iPhone; typed coordinates lead to the right spot. It counts wherever that map opens: a tree's page, Edit tree, a draft and a tree of your own. The pin and the map did not move.
- **In the next Android build, after 23.** Nothing was sent to Google. The iPhone never had the fault.
- The new test fails on the old version (field at 65, bar down to 231) and passes on the new one; the two older tests of this screen and the unit tests pass too. Looked at on the emulator, one screen size; picking a suggested address was not tried, only typed coordinates.

## 2027-01-01 reader judge: the Leaning Pine of Poole Park live, a yew from Poland held with a question

- **New on the map: the Leaning Pine of Poole Park** (poole/pol_001, a new one-tree place called Poole). It is a Corsican pine by the boating lake. The wind half uprooted it, it kept growing with a low, almost level trunk, and it now rests on wooden supports. The reader's photograph leads and their two close-ups of the shoots are in the gallery; one was a screenshot, cut free of the phone's navigation bar. The pin is where they placed it by hand, so it is approximate. The app dated the photos January, but pollen cones on every shoot show late spring, so they are filed as May. Their line about children climbing the tree stays out of the story. Titles are in all eight app languages.
- **Held: "Taxus baccata in Mysłakowice"** as `doubt_location`. It is a big yew behind a red fence, named for Mysłakowice, but the phone's fix lies about 40 km north at a house in Bystrzyca near Wleń. A dark band down one edge suggests the picture may be a photo of a screen, so the fix need not be at the tree. We found no source for a yew in Mysłakowice. The standard mail asks where it stands (goes at the next knock).
- No reports, note checks, readers' edits, new notes or copyright notices were open. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2027-01-01 session: the one iPhone 1.1.1 that ended on screen, looked into

- **Nothing changed in the product.** One phone in Japan (1 January, 14:45 UTC) reported that build 57 had ended while on screen. Most likely somebody swiped it away while it was still starting; not proven.
- **What speaks against a crash:** our crash reporter sent nothing for build 57, from any phone. The app ended before its first measurement, so in the first moments after opening, and no freeze of two seconds or more was noted. The same phone then opened the app five times in 36 seconds, each time as far as the sign-in wall, signed in with Google and used the map, Discover and two saves without trouble.
- **Tried on a simulator with the store's own code (iOS 26.5):** five fresh installs opened in Japanese, no crash. Swiped away calmly or about two seconds after opening: no report. Held still just after opening and then swiped away: exactly the report from Japan.
- Left unanswered in data/crash-fixes.json on purpose: an answer would silence a second phone with the same.
- **Android build 23 is live** for 20% since 13:29 Dutch time. One real phone so far, no crash.

## 2027-01-01 reader judge: two readers' trees live, the Jefferson Park sequoia in Tacoma and a new place, Asolo

- **Tacoma, tac_012, The Jefferson Park Giant Sequoia.** A reader's photograph of the whole tree. It stands on the City of Tacoma Heritage Tree register (DBH 147 in, against 83 in for the Wright Park sequoia), which is the story's source. The reader's note reads as copied from a website or a chatbot, so it went under `left` in reader-text-notes.json and does not show as their note. Its "largest outside California" claim traces back only to monumentaltrees.com and forum posts, so it is not on the page. The pin is the reader's, placed by hand, so it is approximate.
- **Asolo (new place), aso_001, El Castagner of Asolo.** A hollow, fluted sweet chestnut on Via Foresto Vecchio, about 300 years old by Blitz Quotidiano and a geocache page. The Città di Asolo's "Alberi Monumentali d'Italia" sign beside it is read into verify_notes. The pin is placed by hand (approximate). All three photographs are up: the whole trunk leads (`lead_photo.py --swap ... close_up`, one send), and the sign photo and a second trunk view are in the gallery. Both trunk views are filed `bare`. The town has no entry within 100 m in the MASAF register file. Intro, question texts and FAQ were written, and city_names was run for Asolo.
- Titles for both trees are in the app's eight languages. Tacoma's meta description now says twelve trees.
- Feedback 3380, a mail reply: the reader who moved the Berkeley Square Plane pin on site (lon_004 is already on their GPS fix) asks what else near N1 they could help with. Closed `needs_hidde`; the row names five nearby trees with approximate pins. No draft was written.
- For the next run: my first `reader_extras --sheet` recorded Asolo's extra 1 as `already_live` under a file I then replaced. I reset that ledger row by hand before `--same`/`--apply`.
- Nothing else was open: no copyright notices, queued photographs, reports, note checks, reader edits or new notes. reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 reader judge: a quiet run, one note read

- Nothing changed in the product. One new note under the Prince of Wales Oak at Sweetwaters (ol-pejeta/olp_001) gives its planting in 1930 by Edward, Prince of Wales, at what was Sweetwater Ranch. The page already carries all of it from the board at the tree, so the note check closed `holds` ("already on the page") and the note is marked read.
- Nothing else waited: no copyright notices, queued photographs, reports, reader edits, feedback, tips, mailed photos or readers' words. The 12 `lead` rows in _sightings.json are still our own account's (`mine`). reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 reader judge: the Broad Olive of the Temple of Juno Terrace is found and has its first photograph

- **The Broad Olive of the Temple of Juno Terrace (agrigento/agr_007) has its first photograph, and now we know which trunk it is.** The register's point lay on the temple stones, so until now nobody knew which olive it meant. The reader's daylight photograph shows a very broad olive on splayed bare roots that splits low into several heavy limbs. The photo's own GPS is 6 m from the register point. I laid it beside the Commons photograph of the famous spiral olive (agr_001, about 66 m west), which is a single leaning stem in a dry-stone ring, and this is plainly a different tree. It fits the register's squat, widest olive. Theirs leads. The pin moved 6 m to the photo's fix and is now `confirmed`. The story had said the tree was unpinned and had no picture, and asked for a photograph, so I rewrote it from the same register facts (it has no translations). `taken_month` 1 is from the photograph's own date. No `season_seen`, since an olive is evergreen. The photo-live mail goes after the deploy (`--flush-mail`).
- Nothing else waited: no copyright notices, reports, note checks, reader edits, new notes, feedback, tips, mailed photos or readers' words. The 12 `lead` rows in _sightings.json are still our own account's (`mine`). reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2027-01-01 reader judge: the Prince of Wales Oak at Sweetwaters, a new place in Kenya

- **New tree and new place: The Prince of Wales Oak at Sweetwaters (ol-pejeta/olp_001), Ol Pejeta Conservancy, Kenya.** A reader's photograph shows a many-stemmed oak in a lodge garden with a painted board at its foot. The board says it is a European oak planted in 1930 by Edward, Prince of Wales, in the presence of Lord Delamere, when he came to tea at what was then Sweetwaters Ranch. The board is taken as true: its text is in `verify_notes`, and it is the source in `verified_sources`, with the age "about 96 years, planted in 1930". The photo's own GPS gives a confirmed pin. The reader's photograph leads; it carries `people_shown` for a figure in a doorway behind. The access line says plainly what we do not know: the tree stands in a lodge garden inside a conservancy that charges entry, and we do not know whether visitors who are not staying may walk in. The place has its intro, question texts and three FAQ, titles in eight languages, and names looked up (city_names.py). The congratulation mail goes after the deploy.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, new notes, feedback or readers' words. reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2027-01-01 reader judge: the Patcham Peace Yew has its first photograph

- **The Patcham Peace Yew (brighton/bhm_009) has its first photograph**: a reader's daylight view of the whole lower tree among the churchyard graves. It shows the many fluted stems rising from one low trunk, just as the recognition line says. The page had no photograph, so theirs leads. The pin did not move: the reader's coordinate was our own pin echoed back, so it stays `approximate`. `taken_month` 1 is from the photograph's own date. No `season_seen`, since a yew is evergreen. The photo-live mail goes after the deploy (`--flush-mail`).
- Nothing else waited: no copyright notices, reports, note checks, reader edits, new notes, feedback or tips. The 12 `status: "lead"` rows in data/leads/_sightings.json are all our own account's photographs (`mine`), which are never published automatically, so they are not reader work. reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2027-01-01 reader judge: Bahrain's Tree of Life goes live, first photographs for the Arcadian Oak and Newton's Apple Tree

- **New place and tree: The Tree of Life, Bahrain (bahrain/bhr_001).** A reader's photograph shows it plainly: the lone tree on its desert hill, with the railing round the trunk. Their pin was placed by hand 4.6 km off in open desert, so the pin sits on the published coordinate (Wikipedia, Wikidata) and stays `approximate`. The story is five sourced facts from Wikipedia: over 400 years old, planting dated to 1582, about ten metres tall, the 50 m roots, pottery found in 2010, 65,000 visitors a year. The species is given as the genus (Mesquite, Prosopis sp.). Wikipedia says P. juliflora, other accounts say ghaf, and juliflora reached Arabia long after 1582. It was left off on 2026-12-30 because of travel advice for our own research. That is not on the closed list for a reader's tree. The place has an intro, question texts, three FAQ, city and country names, and titles in all eight app languages. The congratulation mail goes after the deploy (tree_approved.py).
- **The Arcadian Oak (charleston/chs_004) has its first photograph**, a reader's view of the whole live oak with the Belgian-block ring the recognition line names. A man stands at the trunk (`people_shown`). The pin did not move: the coordinate was our own.
- **Newton's Apple Tree (cambridge/cam_001) has its first photograph**, the bare apple in its willow ring before Trinity's Great Gate. The same reader's wider view with the gate went to the gallery (same trunk, same support and ring). Both are filed `bare`.
- One new note, on the Arcadian Oak (parking and the park), read and marked seen: nothing to act on. No copyright notices, reports, note checks, reader edits or feedback. reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2027-01-01 reader judge: a daylight view leads the Cedar of Celimontana, a second cedar on its lawn goes live in Rome

- **The Cedar of Celimontana (rome/rom_008) is now led by a reader's daylight photograph** of the whole tree. Before, the lead was an earlier reader's silhouette against a bright sky, which is now in the gallery with the Commons photo. My look matched the trunk to the Commons photograph: a massive flared base splitting low into several upright stems. The blind look could not tell either way. The GPS is 67 m from our register pin, inside the 100 m the rule allows, so it went up.
- **New tree: The Cedar on the Lawn of Villa Celimontana (rome/rom_038).** The same reader sent this photo for the Aleppo Pine (rom_009), but it shows a cedar: one straight trunk, standing alone on a lawn by a gravel path. It is not our cedar either. No register lists it; the nearest entries are our two trees, 66 m east. The species is given as the genus (Cedrus sp.). The pin is approximate, because the app did not say whether the location was a GPS fix. The story is two sourced sentences about the villa. The recognition line tells it apart from the Cedar of Celimontana. It has an Italian overlay and titles in all eight app languages. The reader's mail, which asks which tree it is, goes after the deploy (tree_approved.py). The Aleppo Pine still has no photograph.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, new notes or feedback. The other waiting leads in _sightings.json are all our own account's (`mine`), which is never auto-published. reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems), i18ncheck (it/rome) and season_seen --check are clean.

## 2027-01-01 reader judge: the figs of Cartagena's Plaza de San Francisco go live, a second board photo for Adonis

- **New tree: The Figs of Plaza de San Francisco (cartagena-spain/ctv_003).** It is Cartagena's third tree and the only one with a photograph. One reader sent two app sightings from one visit: two huge Moreton Bay figs under one shared crown, either side of the Isidoro Máiquez statue. Both were located by the phone's own GPS, 2 m apart, and OpenStreetMap puts that fix in the Plaza de San Francisco. The pin is confirmed. The view with the statue leads; the one from the other side of the square is in the gallery. Neither register knows these figs: they are not in Murcia's Ley 14/2016 annex, and corroborate.py found nothing. The Región de Murcia tourism page carries the story: the square was laid out in 1844 on the site of the Franciscan convent, and photographs of the statue's unveiling in 1927 show the figs were not there yet. So the age is "under 100 years" (derived). A pine older than the figs still stands at the corner towards Calle Campos. The Cartagena intro now mentions the figs. Titles are in all eight app languages. The reader's "your tree is live" mail goes after the deploy (tree_approved.py).
- **Adonis (rome/rom_002) has a third photograph in its gallery.** It comes from the same reader as this morning's grove view: a second board in the Valle dei Platani, with a big old plane behind it. The board fills the lower half, so the photo is marked `sign_subject` and sits behind the lead. Neither my look nor the blind look could match the trunk to the night-time lead, and nothing speaks against it. The board's text (Roma Capitale: eleven planes planted at the beginning of the seventeenth century, the 2021 works and the first clone) is copied into verify_notes and the board is named in verified_sources. It agrees with the story.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, new notes or feedback. reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2027-01-01 reader judge: a reader's winter photo leads the Berkeley Square Plane, the Adonis grove in Rome gets a daylight view

- **The Berkeley Square Plane (london/lon_004) is led by a reader's photograph**: the whole plane on the square's lawn in winter, foot to crown. Before, the lead was a stock close-up of the trunk in leaf, which is now in the gallery. Both looks found the same trunk: the heavy low limb rising to the right, with the burr on the left opposite it. The pin was approximate (the square); it moved 96 m to the phone's fix and is now confirmed. The same reader's moved-pin report (1000265) lands 4 m from that fix, so it closed with the standard pin thank-you. One thing for later: the recognition line still says the entry marks the square rather than one trunk, which is still true of the story, so I left it.
- **Adonis (rome/rom_002) has a second photograph in its gallery**: the grove of old planes in the Valle dei Platani in winter sun, with the park's monumental-tree board. Our lead is a night shot up one trunk, so neither look could match a fork; nothing speaks against it, so it went up behind the lead. I read the board into verify_notes and named it in verified_sources. It gives age 400 years, and girth 520 cm and height 18 m marked "(med)", which are the grove's averages, so girth_cm and height_m stay empty.
- Nothing else waited: no copyright notices, note checks, reader edits, new notes, feedback or new tips. The twelve `lead` rows in _sightings.json are still our own account's (`mine`). reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2027-01-01 reader judge: the Leccio of the Lake has fallen and is off the map, a reader's photo leads the Piazza di Siena cypress

- **The Leccio of the Lake (rome/rom_006) is retired.** The same reader who sent the Villa Borghese pine and cork oak this morning photographed it today: there is no standing tree. A felled holm oak trunk lies on the grass beside its board ("Quercus ilex (L.) (leccio), Esemplare monumentale", about care work on the tree), with the ground where it stood fenced off, 9 m from our pin. The national register of trees (ilregistrodeglialberi.it 9253, the same coordinate as our pin) records it as "Deceduto il 04/10/2026" and says it fell in October 2026, so it stood dead on our map for three months. retire.py moved it to data/leads/rome.json and added the redirect for rome/leccio-of-the-lake. I also removed its Italian overlay entry. The photograph was rejected as `dead`. First I ruled out the Quercia del Lupo, which fell in 2018 on Viale Antonino e Faustina, not here. The blind look said cannot_tell, since there is no standing tree to compare.
- **The Cypress of Piazza di Siena (rome/rom_021) has its first photograph**, from the same reader: the whole broad cypress on one thick trunk, with the arena's terraces behind. It leads the page, and the pin moved 30 m from the piazza's centre to the reader's fix. The tree's internal note now says so. It is an evergreen, so no season_seen. The photo-live mail went through sightings_publish.py.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, new notes or feedback. The twelve `lead` rows in _sightings.json are still our own account's (`mine`). reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems), i18ncheck and season_seen --check are clean.

## 2027-01-01 reader judge: a stone pine and a cork oak in Villa Borghese are live, a reader's cedar photo on the lake

- **Two new trees in Rome**, sent through the app today by one reader walking round the Giardino del Lago in Villa Borghese. Both pins come from the phone's GPS fix, so both are confirmed. **The Stone Pine of the Giardino del Lago (rome/rom_036)** is a tall umbrella pine whose crown stands clear above the trees around it, south-west of the lake. Its story opens with Respighi's Pines of Rome (1924), whose first movement is about the Villa Borghese pines. **The Cork Oak on Viale del Lago (rome/rom_037)** has a tall trunk in deep cork bark. Its second photograph, looking up into the crown, sits in the gallery, checked as the same fork. The street sign in the photo was read: Viale del Lago. corroborate.py finds no register entry or article for either tree, and neither is the monumental holm oak (rom_006) nearby. Ages are unknown and left empty. Titles are added in the eight app languages, and the Italian overlay has both trees. The congratulation mail goes through tree_approved.py after the deploy.
- **Their third photograph went into the gallery of The Cedar Above the Lake (rom_015)**, behind our Commons lead of the whole tree over the lake. It is a view up the trunk from close below. Neither my look nor the blind look could match the trunk, because our photograph hides its lower half. Nothing speaks against it: it was taken 10 m from our pin, with the same species and build.
- The Italian Rome page's title, meta, question_meta and intro counted "33" trees, which was stale. I took the number out, as the English page already has none, so the copy no longer goes stale with each new tree.
- One new note was read and marked seen: "2 trees in one" under the Rufford beech (edw_002), which the page already says. No reports, note checks, reader edits, feedback or copyright notices were open. The backlog was empty at the start and at the end.

## 2027-01-01 reader judge: the two-in-one beech of Rufford Abbey is live

- **New tree: The Two-in-One Beech of Rufford Abbey (edwinstowe/edw_002).** It was sent through the app today (sighting 0bff303a) by the reader who sent us the Major Oak. It is a fern-leaved beech in full autumn colour on a lawn in Rufford Abbey Country Park, inside a picket fence. Their second photograph is Nottinghamshire County Council's sign at the fence. We read it and use it as plain fact: a veteran tree, two trees in one (a beech sapling grafted onto another tree's roots), the trunk now hollow and fenced off against falling branches, one of the ornamental trees of Rufford's formal gardens, about 90 years old. The pin comes from the photograph's GPS, so it is confirmed. No register entry stands within 100 m.
- It went under Edwinstowe, about 3 km north, because the reader named it there and we already map the Major Oak there. The intro now names both trees. The tree leads and the sign sits in the gallery (`sign_subject`). It is filed as November, `turning`. Titles are in the eight app languages. The congratulation mail goes through tree_approved.py after the deploy. Their typed note becomes their own note when reader_text_notes.py runs.
- One new note was read and marked seen, and its note check is closed: on the Stoneleigh catalpa (vlv_001) the reader gives the Pennsylvania Forestry Association's girth and height and says the ground is protected. All of that is already on the page, so `holds`.
- Nothing else waited: no copyright notices, reports, reader edits or feedback. reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 reader judge: the great catalpa of Stoneleigh is live, Villanova is a new place

- **New tree and place: The Catalpa of Stoneleigh (villanova-pennsylvania/vlv_001).** A reader sent it through the app today (sighting 90019786) with three photographs. It is a big, gnarled southern catalpa, bare, with pods in the crown, at Catalpa Court in Stoneleigh: A Natural Garden, the free public garden Natural Lands runs on County Line Road. Natural Lands owns the ground and gives its measurements: 204 in round (girth_cm 518), 82 ft tall (height_m 25), 63 ft across. It was already mature when the Olmsted brothers laid out a tennis court beside it in 1914, and a storm later took a large part of its main trunk. Natural Lands ranks it 4th in Pennsylvania in 2020 and 3rd in 2021, so the page says "one of the largest". No age was derived. The reader placed the pin by hand, so it stays approximate; it lies inside the garden.
- All three photographs are on the page. The whole tree leads. Two trunk views are in the gallery, matched on the low sideways limb and the burled fork; one has a visitor walking past (`people_shown`). All are filed as December, `bare`. The place got its intro, question texts, FAQ, alias and its row in data/us-states.json. Titles are in the eight app languages. It went under Villanova, not Media (13 km off, which has an ambassador), because Villanova is the town at the pin. The congratulation mail goes through tree_approved.py after the deploy.
- One new note read and marked seen: the Lone Ghaf in Dubai (dxb_002). It doubts nothing and needed nothing.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback or readers' words. reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 session: Android build 23 sent to Google, iPhone 1.1.1 is in the store

- **Android build 23 (0.1.1) was sent for Google's review on Hidde's yes, with a rollout to 20%** (239 of 1,194 installs). Once approved it goes out by itself. Release notes in ten language versions.
- **The rollout of build 21 is stopped**, so that 23 could take its place: Play allows no new release beside one that is still rolling out. Whoever has 21 keeps it, and 23 goes to the same phones first. Build 21 had 17 phones and no crash.
- **iPhone 1.1.1 (build 57) is live**, in its phased release since 31 December, day 2 today. 35 phones, no crash in our own numbers. Of 16 new people who saw the sign-in wall, 15 passed it. Apple has no numbers on it yet.
- Google warns that 23 carries no debug symbols for native code. That is other people's code (the map, the translator), delivered without them; our own code is readable. Nothing to do.
- **Still to do:** see whether Google approved 23, then watch crashes, sign-in and added trees for a few days before 100%. No record was found of 23 having run on a real phone.

## 2027-01-01 daily digest: settled trees no longer read "open"

- Nothing changed in the product. Hidde's digest page showed four readers' trees as "open" that the judge had already dealt with (three live, one kept as a lead). It now takes the status from data/judgements.json (`tip_verdicts()` in show_digest.py, with a test).
- A photograph judged twice was two rows under "Trees to inspect"; it is one row now.

## 2027-01-01 reader judge: a lone ghaf in the Mugatrah dunes becomes Dubai's second tree

- **New tree: The Lone Ghaf of the Mugatrah Dunes (dubai/dxb_002).** A reader sent it through the app (sighting ff8047ed) with three photographs and the photograph's own location, so the pin is confirmed. It is a ghaf standing alone on a low mound among the open dunes of Mugatrah, in the south of Dubai emirate. It stands out in its setting, so it goes live. The reader's photograph of the whole tree with nobody in it leads. Their photo of a woman walking up to it is in the gallery (`people_shown`, `people_subject`). The third photo, over a dune crest, is soft all over and stays off as `too_blurry`. The story gives their age of about 30 years as their estimate. It also says the ghaf is the UAE's national tree and survives extreme drought (Wikipedia). Their girth of 800 cm is kept off the page because the two stems in the photographs are far thinner than that; it is in verify_notes. The Dubai intro, meta, question texts and FAQ now cover two trees. Titles are in all eight app languages. The congratulation mail goes through tree_approved.py after the deploy.
- **Tip 3361 was the same reader's first send of this tree**, a minute earlier, from the same spot and without a photograph (sighting 6fb92664, which never reached the queue). Its verdict is `publish` as dxb_002. No second tree and no second mail.
- Nothing else waited: no copyright notices, queue photographs, reports, note checks, reader edits, new notes, feedback, mailed photos or readers' words. reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 reader judge: a reader's tip puts the Yoyogi Park troop-review pine in Tokyo on the map

- **New tree: The Pine of the Imperial Troop Review (tokyo/tok_031)**, from a website tip with no photograph (submission 3360). It is a Japanese black pine near Panorama Plaza in Yoyogi Park. The park was then the army's Yoyogi Parade Ground, and the emperor is said to have stood beside this pine at the troop reviews held there from 1917 to 1944. Two sources back it: tabi-mag and senseki-kikou (a guide to war-era sites around the park). An OpenStreetMap information board named 閲兵式の松 stands 10 m from the Google Maps place the reader gave. The pin is that place, marked approximate. senseki-kikou names Emperor Meiji, but he died in 1912, before the reviews began, so the story does not name an emperor. A blog's 12 m and 2.5 m are in verify_notes only. The age is unknown. Titles are in all eight app languages. The Japanese overlay has the tree, and its counts now read 30 and 29. The reader's mail goes through the usual after-deploy route.
- Nothing else was waiting: no queue photographs, copyright notices, reports, note checks, reader edits, new notes or feedback. The twelve `lead` rows in _sightings.json are still our own account's (`mine`). reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 reader judge: the Dogata chinquapin in Kanazawa now leads with a reader's photograph

- **The Chinquapins of Dogata (kanazawa/kan_001) has a reader's photograph as its lead** (sighting 93ddea1a). It shows the tree whole, seen from the lawn in front of the Shiinoki Cultural Complex on a grey January day. It has the same low dome of crown over a fan of propped, sprawling limbs as our Commons photograph, which has moved to the gallery. The blind look could not tell whether it is the same trunk, because the limbs are in shadow, but it saw nothing that speaks against it, so the photograph goes up under the 2026-12-20 rule. No season is recorded, because the chinquapin is evergreen. The photo-live mail is queued. As in the run before, this run applied the photograph without `--send`, so the mail was queued by hand with `queue_mail()`.
- One new note, under the London plane of Treasury Gardens (mel_032). It says the tree is magnificent and unpruned and that it stands opposite the Commonwealth building. It doubts nothing, and the page already carries the location, so it stays as their note and is marked read. No reports, note checks, reader edits, feedback or copyright notices were open. The twelve `lead` rows in _sightings.json are still our own account's (`mine`). reader_backlog `--unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 reader judge: a big London plane in Melbourne's Treasury Gardens goes live

- **New tree: The London Plane of Treasury Gardens (melbourne/mel_032).** A reader sent it through the app (sighting a75c4a20) with two photographs. Both show the same broad, unpruned plane from two angles, with the same white car and bluestone wall, on Treasury Place at the north edge of Treasury Gardens, opposite the Commonwealth Offices. The reader gave it a girth of about 3 m and an age of 125 years, and both appear on the page as their figures. The City of Melbourne's open tree data has no plane of that size recorded at the pin, so nothing sourced replaces them. The pin was placed by hand, so it stays approximate; it sits on Treasury Place, which matches their words and the photographs. The first photograph leads and the second is in the gallery (season: green). The titles are in the eight app languages. Melbourne's question_meta now says "thirty-one more" (it still said twenty-nine). The congratulation mail goes through tree_approved.py.
- No photographs of our own trees were waiting. No reports, note checks, reader edits, new notes, feedback or copyright notices were open. reader_backlog `--unjudged` was empty at the start and at the end.

## 2027-01-01 reader judge: the Hongo camphor in Tokyo gets its first photographs; a river view in Bangkok turned away

- **The Camphor Tree of Hongo Yumicho (tokyo/tok_022) has photographs for the first time.** A reader sent three (sighting 2a9016e6). All three show the same trunk, with its shimenawa rope and bamboo fence, on the narrow Hongo street. The whole view from the street leads and the other two go in the gallery. There is a signboard at the tree, but it is too blurred in the photograph to read, so nothing was taken from it. No season is recorded, because camphor is evergreen. The photo-live mail is queued. This reader was last mailed on 2026-12-27, so the one-a-week rule holds it until 2027-01-03. The queue was filled by hand (`queue_mail()`), because the first pass ran without `--send`, which applies the photographs but queues no mail.
- **The Fig of the Marine Department Pier (bangkok/bkk_008):** a new photograph (32d030c3) was rejected as `wrong_subject`. It shows the pier building from the river, with only a crown above the roof and no trunk. The blind look found no tree in it to compare either. The same reader's older river view (e8b985a4 x2) shows the fig's crown between the pavilion and the yellow colonnaded building. It went in the gallery, marked `tree_small`. Their edit to that photograph's month was taken in.
- One new note, under the Old Jarrah in Perth (per_005), gives walking directions and doubts nothing. It stays as their note and is marked read. No reports, no note checks, no feedback and no copyright notices were open. The twelve `lead` rows in _sightings.json without a hold are all our own (`mine`) and were not judged. reader_backlog `--unjudged` was empty at the start and at the end.

## 2027-01-01 night shift (Mac): a second tap on Map works with location off, and the red iOS 18 tests are repaired

- **In both apps, a second tap on the Map tab did nothing for somebody who has location switched off** (e04ada0a3). It should do what the locate arrow does (Hidde, 2026-11-22), and the arrow does explain that location is off. The button walk found it on the iPhone's country page. Android had the same gap. Each app has a test that failed on the old version and passes on the new one (RefusedWalk, SecondTapWalk.kt). It reaches phones with the next builds.
- **The two red iPhone tests on iOS 18 were the tests' own fault, not the app's** (f936b0017). `PushWalk`: the hook that opens a page for a test took its request back while the page was still sliding in; repeated on the Mac under load, old version 2 of 2 failed, new version 2 of 2 passed. `SignedOutWalk.testNoteAsks`: the helper swiped past "Write a note" and only looked further down; that one never failed on the Mac, so its cause rests on GitHub's recording.
- **Not confirmed yet:** the iOS 18 job runs only on its schedule, so the next scheduled ios.yml run has to show it green. GitHub's runs on e04ada0a3 were not finished either. The full signed-in button half was not walked again after the fix, only the country page, and the signed-out half was not walked tonight.
- Android on main is green. Two push runs of 2026-12-31 (52968849392, 52953977173) ran out of their 1500 seconds without a crash; nothing was changed for that. The evening list was empty and the weekly review has no open warning in its newest entry.

## 2027-01-01 reader judge: nothing from readers waited; one test send turned away

- Nothing changed in the product this run. The only item in the queue was another "Demo" send from our own UI-test account (sighting a82353c5). It was filed for the Totteridge Yew (london/lon_001) from the test phone's default point in Amsterdam, 358 km from the tree. I looked at the photograph: a great camphor at a Japanese shrine, with a straw rope round the trunk, a wooden fence and sake barrels. It is not the yew. Rejected as `wrong_subject`, like the earlier Demo sends. It is test data, so there is no lead and no mail.
- Nothing from readers waited: no copyright notices, reports, note checks, reader edits, new notes, feedback, tips, mailed photos or readers' words. The 12 `lead` rows in _sightings.json are still our own account's (`mine`), so they are not judge work. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 reader judge: the Ballarat Blue Gum has its first photograph, a reader's

- **The Blue Gum of the Sensory Garden (ballarat/blx_008) now has a photograph for the first time. A reader sent it through the app on 2026-12-31 (sighting a97f7acb).** It is a sharp daylight shot of the huge trunk dividing into pale limbs, with bark peeling off in strips, among the garden's exotic conifers. That fits the species and the recognition line. It leads because the page had no photograph, so there was nothing to lay it beside. The pin did not move: the app sent back our own pin (0 m, no location kind). There is no `season_seen`, because the tree is evergreen.
- The first publish call ran without `--send`, which left out two steps: writing the status back to Supabase and queueing the photo-live mail. Both were done afterwards with the script's own `mark_status()` and `queue_mail()`. The mail goes after the deploy, as usual.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, new notes, feedback, tips, mailed photos or readers' words. The 12 `lead` rows in _sightings.json are still our own account's (`mine`). `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 reader judge: Ireland's tallest tree shows a visitor's 2024 height and how to find the trunk

- **The Tallest Tree in Ireland, Powerscourt (enniskerry/enk_001): the story now gives a visitor's 2024 re-measurement, 59.3 m after storm damage, beside the estate's 61.5 m (suggested edit 1000264, closed `changed`).** The sender is not an ambassador, so the edit was read as a correction. No published 2024 figure turned up, so `height_m` stays at the estate's number and the new figure is given as the visitor's. The FAQ answer says the same. "No newer measurement is known" came out of the story because it is no longer true. A search summary mentions an Irish Forestry table giving 60.1 m for 2016, but the journal's PDF returned 401, so it is not used.
- **The recognition line now tells the trunk apart from its neighbour.** It now reads: a clean trunk with its short dead twigs removed, about 20 m north of the River Walk before its first bend east of the Weir's Lodge gate. This comes from the same reader's new note and the edit. The note was flagged "dead" for its dead twigs. It doubts nothing, so its check is closed `holds` and the note is marked read. No mail or answer goes, because changing the page is the answer.
- Nothing else waited: no copyright notices, queued photographs, note checks, reader edits, feedback, tips or readers' words. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 reader judge: the pin of Ireland's tallest tree moved to where a reader put it

- **The Tallest Tree in Ireland, Powerscourt (enniskerry/enk_001): the pin moved 34 m to where a reader placed it by hand (report 1000263).** Our pin was approximate and only a guess from the register's point, and the 2026-12-30 mail had said it stood on the wrong side of the path. The pin follows the reader, and `location_precision` stays `approximate` because a hand-placed spot is not a GPS fix. The standard pin thank-you went.
- One new note read and marked seen: the Covaleda yew (cov_002), a short description in Spanish. Nothing to hide, and no doubt or new fact in it.
- Nothing else waited: no copyright notices, queued photographs, note checks, reader edits, feedback or tips. The 12 `lead` rows in _sightings.json are still our own account's (`mine`). `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2027-01-01 reader judge: a reader's yew near the Laguna Negra is live in Covaleda

- **New tree: The Yew near the Laguna Negra (covaleda/cov_002), with the reader's photograph as its lead.** It was sent through the app today and shows a broad old yew among Scots pines, with ferns and granite on the forest floor, in the pinewood of the Parque Natural Laguna Negra y Circos Glaciares de Urbión in Soria. It is plainly special and on public ground. The reader placed the pin by hand, so it stays `approximate`, and the access line says the pin marks the area. No register entry or article names this yew. The story is two sourced sentences about where it grows. No age was invented. The reader's name for it, "Tejo centenario", is kept in verify_notes only. Filed as August from the photograph's own date, with no season (evergreen). It went under Covaleda, whose Pino Rey is 3 km south; the lake lies across Vinuesa and Covaleda. One sentence about the yew was added to Covaleda's intro. A repeated recognition sentence came out to keep the intro under 100 words. Titles in the eight app languages are applied. The congratulation mail goes out with tree_approved.py after the deploy.
- One new note read and marked seen: the Kirkstall Abbey ginkgo (lds_003), a memory of autumn colour. It needed nothing.
- Nothing else waited: no copyright notices, queued photographs, reports, note checks, reader edits or feedback. The 12 other `lead` rows in _sightings.json are still our own account's (`mine`). `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 reader judge: the Comox Street Wingnut in Vancouver has its first photograph

- **The Comox Street Wingnut (vancouver/van_003) now leads with a reader's photograph. Until today the page had none.** It was sent through the app today and shows the whole tree in winter: a massive, deeply furrowed trunk on the grass strip of a West End street among apartment blocks, forking low into a wide bare crown. The photograph's own GPS lies 6 m from the city register's point. The bark and the habit fit a Caucasian wingnut, and the trunk fits the register's 116.8 cm diameter. photo_light called it POOR because the day was overcast. The photo is still in colour and sharp, so as a reader's photograph in daylight it ships. Filed as December, `bare`. The pin was already confirmed and is unchanged. No other photographs came with it. The photo mail goes through flush_mail.
- The same reader's note under the tree was read and marked seen. It has nothing to hide and no fact or doubt to act on.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback or tips. The 12 `lead` rows in _sightings.json are still our own account's (`mine`). `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 reader judge: the Cavallermaggiore cypress's story gives the visitor's height too

- **The Bald Cypress of Cavallermaggiore (cav_001): the story now gives the visitor's 33 m beside the register's 30 m.** The note from the reader who added it gave the height and named Sobrero as the planter. The planter was already on the page as a visitor's word. `height_m` stays at the register's figure. The note check is closed `fixed`, with no answer under the note because nothing on the page was wrong.
- Three new notes read: that cypress note, and the Penallt reader's descriptions of the yew (pen_002) and the sweet chestnut (pen_001). Penallt has no ambassador, so those descriptions stay notes. None was hidden, and all three are marked read.
- A quiet run otherwise, with nothing new to put live. There were no copyright notices, queued photographs, reports, reader edits, feedback, tips, mailed photos or readers' words. The 12 `lead` rows in _sightings.json are still our own account's (`mine`) and were left alone. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 reader judge: the bald cypress of Cavallermaggiore is live, a new place in Piedmont

- **New on the map: The Bald Cypress of Cavallermaggiore (cavallermaggiore/cav_001), a new one-tree place south of Turin.** A reader sent it through the app with four photographs. It is a 30 m bald cypress in rust-red autumn needles among old brick farm buildings, with its trunk splitting low into fluted stems. It is the national register's cipresso calvo (MASAF 04/C376/CN/01, Via del Santuario 19: 490 cm round, 30 m tall, 100 to 200 years by Piedmont's list, protected also for its history). The pin is on the register's coordinate, 69 m from the reader's hand-placed pin, and stays approximate. The reader says Ascanio Sobrero, who first made nitroglycerin, planted it. No source found names the planter, so the story gives that as a visitor's word; that the town was his summer home is sourced (visitcuneese.it). Piedmont lists the tree as privately owned. The photographs show an open courtyard with cars and people, but we cannot tell whether anyone may walk in, so it went live with an honest access line, as the rules say.
- All four photographs are on the page. The whole tree without people leads. The three further photographs show an arborist climbing in the crown and sit in the gallery as `people_shown`. All four are filed as autumn (`turning`). The place has its intro, question texts, FAQ and city alias, and the titles are in the eight app languages. The congratulation mail goes after the deploy.
- **The id `cvm_001` I first gave it was already taken by Le Perché in Châtel-sur-Montsalvens.** tree_titles.py caught it before the push, and the tree is now `cav_001`. Preflight did not flag the duplicate id. That is a gap in our own checks, worth a check one day.
- Old Tjikko (fulufjallet/ful_001): a reader moved its approximate pin, which had no recorded source, by 14 m. The pin follows them, stays approximate as a hand-placed pin, and the standard pin thank-you went out.
- Nothing else waited: no copyright notices, note checks, reader edits, new notes or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 reader judge: the ancient yew of Penallt Old Church is live, Penallt's second tree

- **New on the map: The Penallt Old Church Yew (penallt/pen_002).** It was sent by the same reader as the chestnut, through the app, with three photographs. It is an ancient hollow female yew on a rise among the graves east of the church, 82 m from the chestnut. The Ancient Yew Group (record 1104) confirms it: 698.5 cm round near the ground in 2016. The record also quotes the vicar's 1940 parish guide on the fire of 6 July 1939, which burnt away one of its two inner stems; that guide calls it more than a thousand years old. The story opens with the fire. The age shows both the guide's figure and the reader's 800 to 1,000 years. `girth_cm` 699 comes from the source. The pin is the photograph's own GPS, so it is confirmed.
- The whole-tree view leads (no people; the yew is evergreen, so no season is filed). The trunk close-up and the inside of the hollow are in the gallery, each said to be the same tree. The yew is now Penallt's hero and oldest tree, and the intro, meta, question texts and FAQ name both trees. Titles are in the eight app languages. The congratulation mail goes after the deploy.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, new notes or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 reader judge: the old sweet chestnut at Penallt Old Church is live

- **New on the map: The Sweet Chestnut of Penallt Old Church (penallt/pen_001), a new one-tree place in Monmouthshire above the Wye Valley.** A reader sent it through the app with three photographs: a huge hollow, burred trunk on the open bank by the lane at the church's lych gate, with a red telephone box and a footpath sign beside it. It is more than 400 years old by the reader's estimate. No register lists it, and no web source names this tree. The church facts come from Wikipedia and the Cadw listing (Grade I, late 13th or early 14th century, the porch dated 1539). The pin is approximate, because the app did not record how the point was made. It lies about 30 m from the listed lychgate, which fits what the reader wrote.
- All three photographs are on the page. The whole view from the lane, with nobody in it, leads; the trunk-blind agent also said yes to it. The reader's first photograph has a walker at its edge and is in the gallery. All three are filed as bare winter shots. Titles are in the eight app languages, and the place's intro, question texts and FAQ are written. The reader's typed note becomes their own note when reader_text_notes.py runs. The congratulation mail goes after the deploy.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, new notes or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 reader judge: first photographs for two Chicago trees, the Kenilworth Witness Oak seen alive again

- **The Kenilworth Witness Oak (chicago/chi_006) has its first photograph, and it shows the oak standing on 2026-12-26.** The page used to say the oak had not been reported alive since 2014. The reader's photograph shows the whole bur oak on the parkway strip at a Kenilworth Avenue corner, with a school across the road. The story now says a visitor photographed it standing in December 2026, and the recognition line no longer says "go expecting an oak and not a guarantee". The pin stays approximate, because the app sent back our own pin rather than a GPS fix.
- **The Bitternut Hickory of Thatcher Woods (chicago/chi_020) has its first photograph:** a view straight up the tall, slender trunk in bare woodland. Its bark of interlacing ridges fits a bitternut. photo_light calls it POOR (almost colourless), but that is a grey winter day in a bare wood, and a reader's daylight photograph of the tree ships whatever that score says.
- Neither tree had a photograph to compare with, so no blind look was needed. Both photographs are filed `bare`, December.
- **The reader has not been mailed yet.** This session has no mail credentials. Both photographs wait in photo-live-mailed.json, and the next run that has the credentials sends the mail through `--flush-mail --send`.
- Nothing else was waiting: no reports, note checks, reader edits, new notes, feedback or copyright notices, and reader_backlog `--unjudged` is empty at the start and at the end. The 12 old leads with status `lead` are all our own account's (`mine`), and those are never published automatically.

## 2026-12-31 reader judge: a sixth Wellington tree, the holm oak at Foxdown Hill

- **New on the map: The Holm Oak of Foxdown Hill (wellington-somerset/wsm_006).** It was sent by the reader who sent the town's other five trees, and it is their own entry on Transition Town Wellington's Tree Tales map (no. 58). It is a holm oak with two gnarled trunks in a V, about 5 m round and about 400 years old, both by the reader's estimate. It grows in a private garden with a deck built around its stems. OpenStreetMap puts the public road Foxdown Hill 7 m from it, so it can be seen from public ground and goes live under hard rule 10. The access line says to look from the road and that the garden is not open. All four of their photographs are on the page.
- **Pin:** the what3words square they gave, the same square Tree Tales gives. Opening what3words directly is refused from here (403), but its map service (`mapapi.what3words.com/api/convert-to-coordinates?words=...&format=json`) answers without a key. As a test I gave it the square for the Wellingtonia (wsm_001), and it returned our existing pin exactly. So the new pin is `confirmed`.
- They sent the tree twice, seven minutes apart, with the same photograph. tip-3344 ("Hom Oak") is filed as a duplicate of wsm_006.
- The text they typed is copied word for word from their Tree Tales entry, so it is kept off as a note (`left` in reader-text-notes.json). Its facts are in the story as theirs. I did not ask about the photographs again: this account already confirmed it took the photographs of the same author's Wellingtonia, and this tree is in that author's own garden.
- **The lead is still the view straight up into the crown.** I tried to make the photograph that shows more of the tree (stems from the fork up into the crown) the lead, but the trunk-blind agent answered `cannot_tell`, so lead_photo.py refused the swap. Worth a look by eye.
- Meta and question texts for the place now say six trees. Titles are in the eight app languages. No mail went from this run; the congratulation goes after the deploy.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, new notes, feedback or tips. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 reader judge: the Taormina stone pine now stands in the public garden, on its finder's word

- **The Stone Pine over the Taormina Terrace (tao_001) has a new pin, story and access line.** The reader who added it moved its pin 243 m onto Taormina's public garden and rewrote the description: the tree is in that garden, which is open to everyone and costs nothing. The page now names Parco Florence Trevelyan, adds the garden's history (begun by Florence Trevelyan after 1890, with plants she brought in; the town took it over after her death; source: Wikipedia), and its access line and FAQ now say anyone can visit free. Before, the page said we did not know whether the garden was open. The pin stays approximate because it was placed by hand. I rewrote the intro and question text to match. The pin report got the standard thank-you. The suggested edit is closed `changed` and the reader edit is marked taken in.
- Their edit also changed the girth from 1500 cm to 15 cm. The trunk in their photograph is plainly far more than 15 cm round, so no girth goes on the page (`doubt_info`, noted in verify_notes). No mail went, because hold_reply.py has no text for a doubtful fact. Both apps read a bare "15" as metres, so they must have typed the unit.
- Nothing else waited: no copyright notices, photographs, waiting leads, note checks, new notes, feedback or tips. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 reader judge: one more Demo test upload turned away, nothing from readers

- **Nothing changed in the product.** The only photograph in the queue (abc6ab57, sent for the Totteridge Yew lon_001) was one more "Demo" upload from our own UI-test account, filed from the test phone's Amsterdam point 358 km from the tree. I looked at it: it is the same Japanese shrine camphor with a rope round its trunk. Rejected `wrong_subject` through sightings_publish.py. Nothing went up, no lead, no mail. For Hidde: our app tests still upload to the live database.
- One new note, on the Newstead Cedar (rvh_001), came from the reader who added it and says it fell over and still grows. The page already says that. Nothing hidden, marked read.
- Nothing else waited: no copyright notices, reports, note checks, reader edits, feedback, tips, mailed photos or readers' words. The 12 open leads in _sightings.json are still all our own account's and stay leads. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 session: a long ticket text folds, on the website and both apps

- **The blue "You need a ticket to see this tree" block now shows two lines and Read more** (Hidde: the text is "soms echt mega lang"). It held up to 714 characters, half of the 458 ticketed trees over 200, and was the one access text that never folded. On a phone General Sherman's went from 274 to 39 pixels. The full text stays in the page. The website has it at the next deploy, iPhone and Android with their next version. qa's `check_the_story_folds_alike` holds all three.

## 2026-12-31 reader judge: the Newstead Cedar at Newstead Abbey

- **What changed on the site:** a new place, Ravenshead in Nottinghamshire, with one tree: **the Newstead Cedar** (ravenshead/rvh_001), a Cedar of Lebanon in the grounds of Newstead Abbey, Lord Byron's old home, that has fallen over and kept on growing. Its long limbs bend down to the ground under one low crown. A reader sent it through the app with the photograph's own GPS, so the pin is confirmed. Both of their photographs are on the page: the whole tree from the path leads, and the view under the crown is in the gallery (same tree, by the snaking limbs over bare earth). No register entry and no age. The story keeps to the abbey's history from Wikipedia and the reader's fact, and their note becomes their own note. Access: the abbey park is open to the public. Titles are in eight languages.
- **Baarn, tip 3342:** an app tree with a phone GPS fix and nothing else. No name, no words, and no sighting row with that id in the sightings table, so there is no photograph to judge. Verdict `lead`, filed in data/leads/baarn.json until the photograph arrives. No mail.
- Nothing else was open: no copyright notices, reports, note checks, new notes, edits or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean. The congratulation for the cedar goes once the deploy has it in the live feed (`tree_approved.py`).

## 2026-12-31 session: Android build 23, the sign-in screen as on the iPhone

- **The Android sign-in screen has the iPhone's balance** (Hidde: "de uitlijning en balans van het loginscherm op ios is beter"). The promise stood too high because the line under it left empty room behind; the tick and the terms were darker than on the iPhone; tall phones now keep the iPhone's air at top and foot. Measured beside the iPhone: every element within 5 points. A test fails when the promise leaves the middle.
- **Build 21 in the store, seven days, 12 phones, no crash.** All five app freezes came from three phones in the United States, probably Google's test robots; one phone in Romania had one slow start of 3.6 seconds.
- **The freeze counter counted nonsense**: one phone in Barcelona sent ten visits frozen for 292 million years, Android's "no value". Fixed in 23, with a test.
- **Slow photographs** (Hidde's question): our own files come in 0.15 to 0.4 seconds and stay on the phone. 282 of 4,341 page photographs still come from other sites, about a second each; zooming in fetches the original, which on Wikimedia averages 6 MB. Nothing changed.
- Hidde said yes to sending it with a slow rollout, after this look. Build 22 was never sent; 23 takes its place.
- **The release check of 23: yes, 16 of 16, and no failed round in any log** (166 rounds). The signed file is ready; it is not at Google yet, the upload is by hand.
- **GitHub's own Android walk went red twice on this code, each time the app's main thread standing still until time ran out, on a different test.** It stopped the same way on 30 and 31 December before this change, so it is not build 23. No real phone in the last week reported a freeze that never came back. The cause on that machine is not found.

## 2026-12-31 reader judge: the Hotsboom near Maastricht, two Budapest trees get their first photograph

- **What changed on the site:** a new place, Gronsveld, with one tree: **the Hotsboom** (gronsveld/grv_001), a large-leaved lime at the edge of the Savelsbos that once marked the border between the lordship of Cadier and the county of Gronsveld. Archive papers name a boundary tree of that name on the spot in 1444. A reader sent it as "Lime in Maastricht" with the phone's GPS fix, 13 m from the national register's entry (LRMB 1696950) and 7 m from Wikidata's. Both ages are on the page: the register's planting date of 1800 to 1850, and the 300 to 400 years Wikipedia gives. The 4.5 m girth is the reader's and says so. Their photograph leads. It shows a man at the bench, so it is marked `people_shown`. Titles are in eight languages and the city names have been looked up.
- **Budapest:** the reader's photographs now lead the Plane Tree of Dobrentei Square (bud_009) and the Taban Mulberry (bud_004), pages that had no photograph. The plane stands over the Platán Grill terrace with the green building pressed against its crown. The mulberry leans on its props on the Tabán slope. Both match our page, and with nothing to compare against there was no blind look. Both pins were our own pins echoed back, so neither moved. The first apply ran without `--send`, so the Supabase status was written afterwards with `mark_status`.
- The congratulation for the Hotsboom waits for the deploy (`tree_approved.py`: "not in the live feed yet"). Nothing else was open: no copyright notices, reports, note checks, new notes, edits, feedback or tips. The other 12 `lead` rows are our own account's (`mine`) and were left alone. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 reader judge: the Nan Bodhi tree is 15 metres round

- **What changed on the site:** the Bodhi tree of Wat Phra That Chae Haeng (nan/nan_001) is now about 15 metres round, not six. The reader who added it changed the girth through Edit tree and sent the same number in a Suggest an edit (report 1000259). It is their tree, so their number goes in. Their photograph fits it: a huge buttressed base filling the platform, with a monk beside it for scale. `girth_cm` is 1500, and the story, place texts and FAQ all say about 15 metres, as a visitor measured it. No translation carries Nan. Report closed `changed`, edit taken in with `reader_edits.py --done`. No mail, since the page changing is the answer.
- Nothing else was open: no copyright notices, queued photographs, note checks, new notes, feedback, tips or reader words. The 12 `lead` rows in _sightings.json are still our own account's (`mine`) and were left alone. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 session: the apps say which language they are shown in

- **From the next version on, on iPhone and Android, we can count the languages the app is used in.** Hidde asked whether every language is used and nothing could say: only phones with notifications on carry one, 59 so far. Every event now carries `app_lang`, the language the app is shown in and not the phone's own (a Swedish phone reads English and says "en"). iPhone 1.1.1 and Android build 22 do not send it.
- `python3 scripts/posthog.py --languages` counts phones per language. The privacy page names it.

## 2026-12-31 session: the numbers on a profile, twice as wide on a computer

- **The window that opens from the counts on a profile** (Leaderboards, most popular contribution, countries, oldest trees, species) is 760 wide on a computer instead of 384, with larger type and pictures, the two leaderboards side by side and six species in a row. Hidde: "een beetje klein, prima voor mobiel". Phones and both apps are unchanged. Looked at on the live page at 1440, 1280 and 375, with one country and with twelve.

## 2026-12-31 reader judge: one photograph, nothing went live

- **Nothing changed on the site.** One photograph was waiting. It was sent for the Turkish hazel of Square Maurice-Gardette in Paris (par_024, which has no photograph yet), but it shows a London plane, taken from an upper window over the square. I filed it as `other_tree` and judged it as a new tree: held `not_special`. It is an ordinary square plane, it is in no register, and the sender meant the hazel. That is a judgement call, so it shows on Hidde's inspect page. No mail goes for this hold.
- No copyright notices, reports, note checks, reader edits, new notes, feedback or reader words were open. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-31 session: a new press page

- **ancienttrees.app/press is new**: what the app is in one sentence, the press kit as one download, info@ancienttrees.app, the app in a picture, four articles and four photographs. The long stories about species and the old screenshots are gone. Looked at first: Flighty, AllTrails, komoot.
- **It stays up to date**: the counts are made at every build; the app picture is replaced with `scripts/press_kit.py`, and `release.py` and RELEASE_CHECKLIST.md remind.
- **The kit** holds the photographs Hidde always sends journalists, without the one with his son.
- **A wrong claim corrected**: the collection on trees from elsewhere said four in ten old trees in European cities are not European. Our own count makes it a quarter. The number and "mostly" are out of its title and introduction; its address is unchanged.

## 2026-12-31 reader judge: the Rotterdam Atlas cedar gets its first photograph

- **The Atlas Cedar of Heemraadspark** (rotterdam/rot_012) now has a reader's photograph as its lead, the first on the page. It shows the whole cedar: one short trunk, wide flat tiered limbs of blue-green needles and a broad flat crown, alone on a lawn behind a clipped hedge with the singel's brick terraces behind. The photograph's GPS is 18 m from our pin. The file had been saved lying on its side with no orientation tag, so it was turned upright first (`photo_checks.py --turn ... 270`), and the published file was checked upright. There was nothing on the page to compare it with, so no blind look ran. It is evergreen, so it has no `season_seen`. It was applied without `--send` by mistake: the Supabase status was then written and the "your photo is live" mail queued through the script's own `mark_status()` and `queue_mail()`, and the normal flush sends it.
- Empty this run: copyright notices, reports, note checks, readers' edits, new notes, feedback, tips, further photographs and readers' words. The 12 `lead` rows in _sightings.json are still our own account's (`mine`) and were left alone. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-31 reader judge: nothing new waited, two note checks closed

Nothing changed in the product. No reader's tree, photograph, report, edit, feedback, tip or mailed photo was waiting, and there were no copyright notices; `reader_backlog.py --unjudged` was empty at the start and at the end. The two new notes are the Westbourne reader's descriptions of the Corsican pines (bmh_003) and the Douglas fir (bmh_004). Their one fact, the preservation order of 2000 (T105 to T108, T109), is already in both stories, so both checks closed `holds` and the notes are marked read. The 12 leads in data/leads/_sightings.json that still say `lead` all carry `mine` (the owner account's own photographs from Nara, Kagoshima, Kumamoto, Fukuoka and Amersfoort). They are not reader work, and by rule no tree of our own goes up without a press appointment, so they stay as they are. qa source, preflight and i18ncheck are clean.

## 2026-12-31 Android release check: build 22 is ready

- **Klaar om te releasen: ja.** Every stage of the check has passed on the code of build 22. No fault in the app was found, nothing in it was changed, nothing was uploaded. Sending it waits for Hidde.
- **It took three rounds, none of it the app.** The Mac was on battery with its lid closed and slept from 00:36 to 09:02; two button screens (My trees signed in, Profile signed out) stood still in that sleep and passed later. The emulator was started on Hidde's phone hotspot and kept its name server after the Mac moved to wifi, so from 09:17 it found no server: the feed tiles, three test account walks and one notification walk failed on that, and passed on a freshly started one. At 11:39 Android itself went down in the emulator (its known graphics hang, `HardwareRenderer.nCreateProxy`) after 35 good button rounds; the five screens left without a verdict were walked on a fresh one, ten of ten.
- **The check called that crash a pass** ("16 of 16") while nine rounds said FAIL. Fixed: a round without a verdict fails the stage, and Android going down restarts the emulator and walks the round again. **The check of 8 December passed the same way with 28 rounds failed**, so that yes was worth less than it said. A test phone must now also find a real web address, not only have a route.
- **Build 21 in the store, last three days**: 10 phones, 3 of them probably Google's test robots, no crash. Too few to go to 100%. One phone in Barcelona sent dozens of frozen frames with a longest of 9223324342463 ms: Android's "no value", which FrameWatch.kt counts as a frozen frame. Not fixed; it is in 22 too, and it makes the freeze numbers unreliable.
- **For Hidde**: a night check needs the charger, an open lid and one and the same network. On a real phone, look at the three opening photographs, Done and Share after adding a tree, the first tree's card with the largest letters, and "Keep me posted" on the profile (no test presses it).

## 2026-12-31 session: the Corsican pines and the Douglas fir of Westbourne live, on Hidde's word

- **Two new pages in Bournemouth**: "The Corsican Pines of Westbourne" (bmh_003) and "The Douglas Fir of Westbourne" (bmh_004), from the reader who sent the yew and the monkey puzzle. They were held as `not_special`; Hidde overruled that, because the reader says they can be seen from the driveway. The access line says they stand on private grounds. Pins approximate, placed by hand. The preservation order in the stories is the reader's own finding and was not looked up.
- **The digest hides itself when numbers are missing.** A mail run on the Mac started the rebuild with an old, dead database key from the mail settings, so the page lost accounts, photographs and notes while still called up to date. The build now always takes the key from its own file. It now stays hidden and tries again (digest_state.holes, with a test). A note on a tree that left the map shows its name instead of its id.

## 2026-12-31 session: the country link comes up under a tall photograph too

- **Website, desktop:** on a tree page with a tall photograph, no year and no nearby trees, "Trees in Thailand" and its like stand right below the photograph instead of alone under an empty stretch (the Nan Bodhi tree). The change of 2026-12-28 did this for wide photographs only. Phones are unchanged.

## 2026-12-31 reader judge: the Vienna ginkgo and sequoia get their first photograph; two place errors corrected

- **The Twin Giants of Sternwartepark** (vienna/vie_010) now has a reader's photograph as its lead, the first on the page. It shows the giant sequoia's narrow evergreen cone, the bare ginkgo beside it and the villa's bay window, in winter daylight. The register's own Commons photograph (ND 817) shows the same pair, the same villa and the same poplars, and the photograph's GPS is 27 m from the register pin. `season_seen` is bare. It was published without `--send`, so the "your photo is live" mail was queued by hand in data/photo-live-mailed.json, and the normal flush sends it.
- **Wrong on the page, now fixed**: the photograph and the register (Türkenschanzstraße 46, plot 1191) put the pair in a fenced private villa garden across the road from the Sternwartepark, not in the park. OSM puts the park's edge south-west of the pin. The access line said "Free, public park". It now says the pair stands in a private garden and is seen from the street over the fence. The recognition line, the address, the story's second paragraph and the German overlay changed with it. For Hidde: the name still says "of Sternwartepark" (German: "im Sternwartepark"). It was not renamed, because a rename changes the URL during recovery mode.
- **The Bodhi Tree of Wat Phra That Chae Haeng** (nan/nan_001): the reader who added it wrote in their note that it stands outside the temple. Their photograph shows a brick square with the temple's white wall and chedi behind, which fits. "In the temple courtyard" is corrected to "just outside the temple" in the story, recognition line, access, intro, meta, question texts and FAQ. note_checks had no check for this note, so no answer was written under it. The page itself is the answer.
- The 12 leads that look like they are waiting in _sightings.json are all our own account's (`mine`), from September and October, so they were left alone. Empty this run: copyright notices, reports, note checks, reader edits, feedback, tips. `reader_backlog.py --unjudged` was empty at the start and at the end. Preflight: 0 problems. qa source-only and i18ncheck: clean.

## 2026-12-31 night shift (Mac): nothing fixed, one iPhone test still red

- This run did nothing useful for the product. It started at 06:32 instead of 03:00, and the release check held the Mac until 07:00, so no simulator work and no button walk was done.
- **Still red: `SignedOutWalk.testNoteAsks`** on the iPhone SE with iOS 18 (ios.yml run 52854863806, 597 passed, 1 failed). Tapping "Write a note" signed out did not open the sign-in sheet. Whether the app or the test's tap is wrong is not known; next step is to reproduce it on an iOS 18 SE simulator.
- Android's three newest runs are green, the evening list was empty, and the weekly review has no open warning in its newest entry.

## 2026-12-31 reader judge: a second Talat Noi fig live in Bangkok, a willow renamed by its reader

- **The Fig of the Marine Department Pier** (bangkok/bkk_008): sent from the app by the same reader who gave us the Cloth-Wrapped Fig (bkk_007) two days ago. The photograph shows a wide old fig whose great limbs fan out low from a short trunk, cloth offerings at its base, a stone balustrade round it, in the Marine Department's forecourt by the N4 pier. The pin comes from the photograph's own GPS and is confirmed. It stands 159 m from bkk_007, but the setting is plainly different, so it is a separate tree. Species stays as the genus (Ficus). A woman stands at the edge of the frame (`people_shown`), but it is the only photograph, so it leads. Their second photograph is a QR sign at a shrine about 50 m off. It says nothing about the tree, so it stays off the page (`no_tree`). The intake had also queued that same sign picture twice for bkk_007. Both were rejected (`wrong_subject`, one also a duplicate): they show no tree. The congratulation mail goes through tree_approved.py once the page is live.
- **Reader edit**: the reader who added bagnolo-san-vito/bsv_001 renamed it "Weeping Willow in Bagnolo San Vito". The name is on the tree, the old URL redirects (RENAMED_TREE_SLUGS), and the edit is marked `--done`.
- Titles for both in the app's eight languages. Empty this run: copyright notices, reports, note checks, new notes, feedback. `reader_backlog.py --unjudged` was empty at the start and at the end. Preflight: 0 problems. qa source-only and i18ncheck: clean.

## 2026-12-31 reader judge: a Bodhi tree at a temple near Nan, Thailand, live as a new place

- **The Bodhi Tree of Wat Phra That Chae Haeng** (nan/nan_001, new one-tree place Nan, Thailand): a reader sent it from the app with the phone's own GPS fix. The photograph shows a big, thick-trunked sacred fig on a raised white platform in the temple courtyard, in clear daylight. The pin is confirmed, the reader's six-metre girth is in the story as a visitor's measure, and the temple facts come from Thai Wikipedia. It is not in the Ministry of Culture heritage register. The two plaques at its foot are too small to read in this frame, so nothing was taken from them; the place's context asks visitors what they say. A monk walks past in the photograph (`people_shown`), but it is the only photograph, so it leads. Titles in all eight app languages; the city's names were looked up (city_names.py). The congratulation mail goes through tree_approved.py once the page is live.
- Empty this run: copyright notices, the sighting queue, reports, note checks, reader edits, new notes, feedback. `reader_backlog.py --unjudged` was empty at the start and at the end; the Bodhi tree was waiting as a lead, not dropped. Preflight: 0 problems (after removing null age keys and shortening the meta description). qa source-only and i18ncheck: clean.

## 2026-12-31 reader judge: the Brighton cork oak's canopy, from its reader's note, on the page

- **The Cork Oak of Brighton Town Hall** (melbourne/mel_031): the reader who added it left a note giving the canopy as about 50 metres wide. No source measures the spread, so the story now gives it as a visitor's figure. The note check is closed `fixed`, with no answer under the note because nothing on the page was wrong. No translation carries this tree. The note was read and marked seen.
- Empty this run: copyright notices, the sighting queue, reports, reader edits, feedback, tip stubs, mailed photos and readers' words. The twelve `lead` rows in _sightings.json with no hold are still our own account's photographs, left as they are. `reader_backlog.py --unjudged` was empty at the start and at the end. Preflight: 0 problems. qa source-only and i18ncheck: clean.

## 2026-12-31 reader judge: the Cork Oak of Brighton Town Hall goes live under Melbourne, the withdrawn Amsterdam lead closed

- **New tree: The Cork Oak of Brighton Town Hall** (melbourne/mel_031), in Brighton, Victoria. A reader sent it through the app with two photographs: the whole tree across the town hall lawn, and the trunk under its crown. The National Trust of Australia register lists it at the Brighton Civic Centre, 15 Boxshall Street, for outstanding size: 21 m tall, trunk 2 m across, said to be around 100 years old. The reader's 200 cm is that diameter, so it is not used as a girth; their age of 140 is on the page as theirs. The pin is approximate because the reader placed it by hand. The whole-tree view leads, the trunk view is in the gallery (same send, same trunk), and the titles are in all eight app languages. The reader's congratulation mail goes after the deploy (`tree_approved.py`).
- **Lead 619afc1b, "A tree in Amsterdam", is closed** as `blocked` in the leads and in sightings-processed. Its sender took it back (submission 3310), and its photograph never reached storage, which still answers HTTP 400. No run will name it as waiting any more.
- **New note on the King George Oak of Wivenhoe**: read. Its facts (the subsidence claim, the plan to fell it, the campaign) are already on the page with sources, so nothing changed and nothing was hidden.
- Empty this run: copyright notices, the sighting queue, reports, note checks, reader edits, feedback, tip stubs and readers' words. `reader_backlog.py --unjudged` was empty at the start and at the end. Preflight: 0 problems. qa source-only and i18ncheck: clean.

## 2026-12-30 reader judge: nothing to judge

- This run did nothing useful: nothing new came in, and the product is unchanged.
- Empty this run: copyright notices, the sighting queue, reports, note checks, new notes, reader edits, feedback, tip stubs and readers' words. `reader_backlog.py --unjudged` was empty at the start and at the end.
- Lead 619afc1b, "A tree in Amsterdam", is unchanged: its sender took it back and its photograph was never on disk, so it is not judged blind. A session still needs to close it in a way preflight accepts.

## 2026-12-30 reader judge: nothing to judge

- Nothing useful came out of this run: nothing new came in, and the product is unchanged.
- Empty this run: copyright notices, the sighting queue, reports, note checks, new notes, reader edits, feedback and tip stubs. `reader_backlog.py --unjudged` was empty at the start and at the end.
- Lead 619afc1b, "A tree in Amsterdam", hasn't changed: its sender took it back and its photograph was never on disk, so it is not judged blind. A session still needs to close it in a way preflight accepts.

## 2026-12-30 reader judge: the King George Oak's sender edited their note

- **The King George Oak of Wivenhoe**: the reader who added it changed what they wrote. Their note on the tree now shows the new text (`reader_text_notes.py --follow`). It adds no fact the page doesn't already have, and the story never quoted their words, so nothing else changed. The edit is marked done, which clears their Pending once the deploy is out.
- Empty this run: copyright notices, the sighting queue, reports, note checks, new notes, feedback and tip stubs. `reader_backlog.py --unjudged` was empty at the start and at the end.
- Lead 619afc1b, "A tree in Amsterdam", is unchanged: its sender took it back, its photograph never reached us, and it is not judged blind. A session still needs to close it in a way preflight accepts.

## 2026-12-30 reader judge: nothing to judge

- This run did nothing useful: nothing new came in, and nothing changed in the product.
- Empty this run: copyright notices, the sighting queue, reports, note checks, new notes, reader edits, feedback and tip stubs. `reader_backlog.py --unjudged` was empty at the start and at the end.
- Lead 619afc1b, "A tree in Amsterdam", stays as the entries below describe: its sender took it back, its photograph was never on disk, and it is not judged blind. A session still needs to close it in a way preflight accepts.

## 2026-12-30 reader judge: nothing to judge, the Amsterdam lead's missing photograph explained

- This run changed nothing in the product: nothing new came in.
- **Lead 619afc1b, "A tree in Amsterdam", is submission 3310**, one of the three trees from the account whose trees have all left the database (the session above). That explains why storage answers HTTP 400 (it did again this run): the photograph is not still uploading. Still not judged blind. **For Hidde / a session**: no closed-list code fits a tree its sender took back, so the lead stays `lead`, and preflight's NOTE and every run's "still waiting" line will go on naming it until a session closes it in a way preflight accepts.
- Copyright notices, the sighting queue, reports, note checks, new notes, reader edits, feedback and tip stubs were all empty. `reader_backlog.py --unjudged` was empty at the start and at the end; preflight 0 problems.

## 2026-12-30 session with Hidde: the digest names its trees

- **Nothing changed for readers.** In the digest, "Readers sent since you looked" showed a tree by its internal code. It now shows the tree's name, or the name the reader gave (`row_names()` in show_digest.py).
- **The Amsterdam trees without a photograph (3302, 3310, 3311) are no proof of a broken upload.** One account made today sent all three, and none of its trees is in the database any more, the one whose photograph we did see included. Whose account it is, is not known, so it is not on our own list.

## 2026-12-30 reader judge: nothing new to judge, the King George Oak's note read

- Nothing changed in the product this run.
- One new note, under wivenhoe/wvn_001 The King George Oak, written by the reader who added it: it links the campaign and the inventory record. Both are already the page's sources and the felling story is already told, so the fields stay as they are. Nothing in it doubts the tree or falls under the hide list. Marked read.
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam": `fetch_waiting_photos.py` still gets HTTP 400 from storage, so it is not judged blind. The For-Hidde line from earlier runs stands: a session should look at the app's upload path.
- Nothing open in copyright notices, reports, note checks, reader edits or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-30 reader judge: the King George Oak of Wivenhoe goes live

- **New on the map: Wivenhoe (Essex), one tree, wivenhoe/wvn_001 The King George Oak**, a reader's app photograph with the photo's own GPS (confirmed pin). The oak in the King George V car park off the High Street that the town council agreed to fell over subsidence in 2025; the Stop the Chop campaign won an interim High Court injunction (December 2025) and a judicial review (February 2026). Ancient Tree Inventory 270789 gives a hybrid sessile and English oak, 3.00 m round; ages 150 to 180 from the press, over 170 by the reader. Photograph viewed: the whole bare crown over temporary fencing, sharp. Campaign updates to March 2026 and today's photograph show it standing. The council's solicitors mentioned Acute Oak Decline in February 2026: in verify_notes, not in the story. Titles in eight languages; the congratulation mail goes after the deploy.
- The first build used id wvh_001, which is Wolverhampton's Tettenhall Yews; caught by tree_titles and rebuilt as wvn_001.
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam": storage still answers HTTP 400, so it is not judged blind. The For-Hidde line from earlier runs stands.
- Nothing open in copyright notices, reports, note checks, new notes, reader edits or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-30 reader judge (20:00 UTC): nothing to judge, Amsterdam still waits for its photograph

- **Nothing changed in the product; this run did nothing useful beyond checking.**
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam" (pin placed by hand, so it needs its photograph to go live). Storage still answers HTTP 400, now about six hours after it was sent, so it is not judged blind. **For Hidde**: this is no longer an upload still under way; a session should find out why the app's photograph never reached storage.
- Nothing open in copyright notices, the sighting queue, reports, note checks, new notes, reader edits, tips or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-30 reader judge: nothing to judge, Amsterdam still waits for its photograph

- **Nothing changed in the product; this run did nothing useful beyond checking.**
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam" (hand-placed pin, no GPS fix, so it cannot go live without the photograph). `fetch_waiting_photos.py` still gets HTTP 400 from storage, so it is not judged blind. The For-Hidde line stands: a session looks at how the app uploads photographs.
- Nothing open in copyright notices, the sighting queue, reports, note checks, new notes, reader edits, tips, mailed photos, readers' words or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-30 reader judge: a second Mountain Brook garden tree held, Amsterdam still waits for its photograph

- **Nothing went live.** One new tree was judged: lead d3f160f0, "Horse Chestnut in Mountain Brook", a wide low-limbed tree on a mown lawn. The phone's GPS lands on the same house plot as that reader's Southern red oak (7698f3b3, held 2026-12-28), and the photograph is taken from inside the private lawn with a fence and house behind. Held `not_public` under hard rule 10, with `not_public_evidence`. No second mail: that reader was already asked whether the garden can be seen from the street (row 3242), and their answer reopens both.
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam". `fetch_waiting_photos.py` still gets HTTP 400 from storage, so it is not judged blind. The For-Hidde line stands: a session looks at how the app uploads photographs.
- Nothing open in copyright notices, the sighting queue, reports, note checks, new notes, reader edits, tips, feedback or readers' words. `reader_backlog.py --unjudged` was empty at the start and at the end. Preflight 0 problems, qa source checks and i18ncheck clean.

## 2026-12-30 reader judge: nothing to judge, Amsterdam still waits for its photograph

- **Nothing changed in the product; this run did nothing useful beyond checking.**
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam" (pin placed by hand, register elm 80 m off). `fetch_waiting_photos.py` still gets HTTP 400 from storage, so it is not judged blind. The For-Hidde line stands: a session looks at how the app uploads photographs.
- Nothing open in copyright notices, the sighting queue, reports, note checks, new notes, reader edits, tips or feedback. The backlog was empty at the start and at the end.

## 2026-12-30 reader judge: nothing to judge, Amsterdam still waits for its photograph

- **Nothing changed in the product; this run did nothing useful beyond checking.**
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam" (pin placed by hand, register elm 80 m off). `fetch_waiting_photos.py` still gets HTTP 400 from storage, so it is not judged blind. The For-Hidde line stands: tomorrow a session looks at how the app uploads photographs.
- Nothing open in copyright notices, the sighting queue, reports, note checks, new notes, reader edits or feedback. The backlog was empty at the start and at the end.

## 2026-12-30 reader judge: nothing to judge, Amsterdam still waits for its photograph

- **Nothing changed in the product; this run did nothing useful beyond checking.**
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam". `fetch_waiting_photos.py` still gets HTTP 400 from storage, so it is not judged blind. The For-Hidde line stands: tomorrow a session looks at how the app uploads photographs.
- Nothing open in copyright notices, the sighting queue, reports, note checks, new notes, reader edits, tips or feedback. The backlog was empty at the start and at the end.

## 2026-12-30 Nine more countries open with their famous trees: 17 trees, in the app

- **What changed in the product:** the app gets 17 trees in nine countries where the map was empty: Namibia (2), Uganda (2), Uruguay (3), Kosovo (3), Ghana, Madagascar (2), Kazakhstan (2), Azerbaijan and Guinea. Ten have a photograph. App first, no web pages. Hidde: "Ja, zoek ze uit".
- **Not added, on purpose:** the Tree of Life in Bahrain (Dutch travel advice red), the Sahabi Tree in Jordan (orange, no proof of life), the Wilhelminaboom in Paramaribo (no proof that it still stands), the Lady Knutsford tree in Ghana (fell in 2020). All with their reason in data/leads/_famous-single-trees.json.
- **Least certain:** six pins are approximate (Nakayima, the Ibirapitá in Artigas, Bukosh, Likoshan, the Big Tree of Oda, Auliyeagash). At the Nakayima Tree a branch killed five people in 2024; the shrine is open again but nobody may go up to the tree, and the access line says so.
- **Photographs:** a recent picture named after the baobab of Mahajanga shows another baobab 700 metres away, so it was not used.
- To undo: scripts/build_famous_2026_12_30.py says how.


## 2026-12-30 reader judge: nothing to judge, Amsterdam still waits for its photograph

- **Nothing changed in the product; this run did nothing useful beyond checking.**
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam". `fetch_waiting_photos.py` still gets HTTP 400 from storage, so it is not judged blind. Its photograph has been missing since 13:50 UTC; the For-Hidde line stands: a session looks at the app's upload path tomorrow.
- Nothing open in copyright notices, the sighting queue, reports, note checks, new notes, reader edits, tips, mailed photos or feedback. The backlog was empty at the start and at the end.

## 2026-12-30 reader judge: nothing to judge, Amsterdam still waits for its photograph

- **Nothing changed in the product; this run did nothing useful beyond checking.**
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam". `fetch_waiting_photos.py` still gets HTTP 400 from storage, so it is not judged blind. The For-Hidde line stands: if it is still missing tomorrow, a session looks at the app's upload path.
- The other 12 waiting leads in data/leads/_sightings.json are our own photographs (`mine`), not reader work.
- Nothing open in copyright notices, the sighting queue, reports, note checks, new notes, reader edits, tips or feedback. The backlog was empty at the start and at the end.

## 2026-12-30 reader judge: nothing to judge, Amsterdam still waits for its photograph

- **Nothing changed in the product; this run did nothing useful beyond checking.**
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam". Storage still answers HTTP 400 for its photograph, so it is not judged blind. Same as the earlier runs today: if it is still missing tomorrow, a session looks at the app's upload path.
- Nothing open in copyright notices, the sighting queue, reports, note checks, new notes, reader edits, tips, mailed photos, readers' words or feedback. The backlog was empty at the start and at the end.

## 2026-12-30 reader judge: nothing to judge, Amsterdam still waits for its photograph

- **Nothing changed in the product; this run did nothing useful beyond checking.**
- One new note under the Twin Trunks of Sugarloaf Mountain (dck_002), a guess at the species and a word on its height and twin trunks. It doubts nothing and the page already asks for the species. Nothing to hide, marked read.
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam". `fetch_waiting_photos.py` still gets HTTP 400 from storage, so it is not judged blind. It was sent at 13:50 UTC today. The earlier For-Hidde line stands: if it is still missing tomorrow, a session looks at the app's upload path.
- Nothing open in copyright notices, the sighting queue, reports, note checks, reader edits, tips or feedback. The backlog was empty at the start and at the end.

## 2026-12-30 reader judge: the Twin Trunks of Sugarloaf Mountain go live under Dickerson

- **What changed in the product:** a new reader's tree, dickerson/dck_002, "The Twin Trunks of Sugarloaf Mountain" (lead a4549fc5). It shows two tall straight trunks rising from one base beside the yellow-blazed Saddleback Horse Trail, with the trail blaze on the trunk itself. The pin is the phone's own fix and is confirmed. OpenStreetMap puts that spot on the trail inside the Sugarloaf Mountain reserve (Stronghold Inc., free, open 8:00 to sunset), so it is public. The photograph leads (bare, December).
- **Why under Dickerson:** the park's address is Dickerson, MD, and the same reader's sycamore (dck_001) is there, about 12 km south-west. Dickerson's intro, meta, question texts and FAQ now speak of two trees.
- **Species left unconfirmed:** the reader asked "poplar maybe?". The bare bark fits a tulip tree but could be an oak, so the page asks. The story stays short because no girth, height or age is known. Titles are in the app's eight languages. The congratulation mail goes through tell-readers once the page is live.
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam". Storage still answers HTTP 400 for its photograph, so it is not judged blind. The earlier For-Hidde line about the app's upload path stands.
- Nothing open in copyright notices, the sighting queue, reports, note checks, reader edits or new notes. The backlog was empty at the start. Preflight 0 problems, qa source clean, i18ncheck clean.

## 2026-12-30 session with Hidde: Moldova opens, 14 trees in 10 places

- **What changed in the product:** the app has its first trees in Moldova, the third country of the plan Hidde said yes to today. Stephen the Great's Oak in Cobîlea, 7.66 metres round with a legend of church treasure in the hollow; the Schinoasa Oak in the capital, 32 metres wide; the Great Oak of Pîrîta, 6.75 metres round; Old Man Andrei's Oak alone in a field. Twelve of the fourteen carry a photograph. App first, no web pages.
- **Where they come from:** the 1998 law that protects 433 trees, and two surveys by the Botanical Garden with girth, height, crown and age, found as scans in the Internet Archive.
- **Not certain:** the sizes are from 2011 and 2012. The pins in Cobîlea, Nisporeni and Durlești are approximate.
- **Left over:** the other sites, with their health and point where there is one, in data/leads/_moldova-register.json.
- **Cost:** about 170k tokens, 12k a tree.

## 2026-12-30 session with Hidde: North Macedonia opens, 18 trees in 12 places

- **What changed in the product:** the app has its first trees in North Macedonia, the second country of the plan Hidde said yes to today. Seven planes in Ohrid within two kilometres, led by the one Saint Clement is said to have planted; the Plane of Teovo, 7.56 metres round with benches around it; the oak of Krivogaštani where ten pairs of herons nest; a mulberry that lay down in a monastery yard and still bears fruit. Six carry a photograph. App first, no web pages.
- **Where they come from:** the national lists of natural rarities and natural monuments, read on Macedonian Wikipedia, with sizes and ages from state studies. The ministry's own files could not be opened.
- **Two published points were wrong and are not used:** Radoviš lay 800 metres off and Lesnovo in a bare field. Both pins now come from OpenStreetMap; Lesnovo's is the monastery, not the tree.
- **Left over:** 14 leads without a pin, among them a poplar of 8.3 metres and an aspen of 8.6 (data/leads/_north-macedonia-register.json).
- **Cost:** about 150k tokens, 8k a tree.

## 2026-12-30 reader judge: nothing to judge, Amsterdam still has no photograph

- **Nothing changed in the product; this run did nothing useful beyond checking.**
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam". `fetch_waiting_photos.py` still gets HTTP 400 from storage, so it is not judged blind. The For-Hidde line about the app's upload path still applies: a session should look at it tomorrow.
- Nothing open in copyright notices, the sighting queue, reports, note checks, reader edits, new notes or feedback. The backlog was empty at the start and at the end. The other twelve waiting leads in _sightings.json are our own account's sightings and were left as they are.

## 2026-12-30 reader judge: nothing to judge, Amsterdam still has no photograph

- **Nothing changed in the product.** This run did nothing useful beyond checking.
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam" (hand-placed pin, 80 m from an elm in the city's special-trees list). Storage still answers HTTP 400 for its photograph, so it is not judged blind. If it has not arrived by tomorrow, a session looks at the app's upload path, as the earlier For-Hidde line says.
- Nothing open in copyright notices, the sighting queue, reports, note checks, reader edits, new notes, tips, feedback or readers' words. The backlog was empty at the start and at the end.

## 2026-12-30 session with Hidde: Albania opens, 29 trees in 25 places

- **What changed in the product:** the app has its first trees in Albania (Hidde: "Ja, begin met Albanië"). Among them the 32-metre Plane of Libohovë with café tables under it, the Plane of Piraj where villagers marry and hold election meetings, the burned-out Plane of the Bezistan in Elbasan, Skanderbeg's Olive in Krujë castle and the wind-bent Flag Pine on the Llogara pass. Three carry a photograph (Elbasan, Palasë, Leskovik). App first, no web pages. Albania is closed again.
- **Where they come from:** the state list of natural monuments, 231 trees and groups with a point (data/research/albania-monuments.json). Thirteen have a written story or measurements. Sixteen are on the list, and I looked at each on an aerial photograph: a crown of 20 metres or more at the spot. Their texts say only that.
- **Not certain:** a new list was approved on 24 December with 59 monuments struck off, partly trees that were cut or dried out. The names sit behind a bot check, which I left alone. One of ours may have lost its place on the list; the texts say "Albania has listed it". Bërzeshtë has two candidate points 500 metres apart; the pin is on the restaurant named after the tree.
- **Left over:** 205 leads with the reason in data/leads/_albania-register.json. The Tabakë plane in Tirana died in 2021.
- **Cost:** an estimated 900k tokens, 31k a tree, twice our target. The agents looked for stories on trees that have none. Next time the aerial look comes first.
- **Next countries, ranked** (data/research/new-countries-2026-12-30.json): North Macedonia (about 30 sites, seven listed planes in Ohrid) and Moldova (433 protected trees, 92 sites with a point) are ready. Malta, Kosovo, Macau and Liechtenstein have lists without sizes or points. Paraguay needs permission.
- **Also fixed:** the check that signs in every day failed on a test that did not know the new tap before the code field; it passes again.

## 2026-12-30 reader judge: the Westbourne Douglas fir held, Amsterdam still has no photograph

- **Nothing changed in the product.**
- **Held `not_special`**: "Douglas Fir in Bournemouth" (lead d6809b1b). It comes from the same sender as the Corsican grove held earlier today. It stands on the same strip behind lock-up garages, 35 m away, and was photographed in mist from the same flats. It is a tall fir, but ordinary for a mature Douglas fir among Bournemouth's wooded streets. The sender's own words say the strip has no way in. No mail. It is a judgement call, so it is on his inspect page; a yes there puts it live.
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam". Storage still answers HTTP 400 for its photograph, so it stays unjudged rather than judged blind. The earlier For-Hidde line about the app's upload path stands.
- Nothing open in copyright notices, reports, note checks, reader edits, new notes, feedback or readers' words. The backlog was empty at the start and at the end. Preflight 0 problems, qa source clean, i18ncheck clean.

## 2026-12-30 reader judge: the Acton Park chestnut has its first photograph

- **The Acton Park Sweet Chestnut (Wrexham)** now has a lead photograph, a reader's winter shot of the whole tree. Its pin moved 29 m to their phone's fix and is now confirmed. Someone walking a dog is small at the edge, so the photo is marked `people_shown`.
- **The Restormel Sessile Oak (Lostwithiel)**: a second reader's view up the lane is in the gallery. I matched it on the ivied trunk forking low. The blind look said cannot_tell, no "no", and nothing in GPS spoke against it.
- **Held `not_special`**: "The Hidden Corsican Grove of Westbourne" (Bournemouth, lead fbba6c29). Four mature Corsican pines of ordinary size behind lock-up garages, on a strip with no way in. It is a group, not one tree to walk to. No mail. The call is on his inspect page.
- **Mail reply 3324**: thanks, plus a no to being Bournemouth's ambassador because they moved away. Recorded with `ambassador.py --declined`, so they are not asked again.
- **Still waiting**: lead 619afc1b, "A tree in Amsterdam". Its photograph still gives HTTP 400 from the bucket, so it is not judged blind. The next run takes it.
- Nothing open in reports, note checks, reader edits, new notes or copyright notices. The backlog was empty at the start and is empty at the end.

## 2026-12-30 session with Hidde: Android build 22 is made, not sent

- **Build 21 stays at 20% and goes on teaching us** (Hidde: "lijkt me nog wel goed daar even van te leren"). Nothing of 22 went to Google; that waits for his yes.
- **In 22, and not in 21**: everything the iPhone got today. Adding a tree is one screen and lands on your own trees, the pencil opens Edit tree and Merge is inside it, the magic link leads when signing in, signing out starts over on the map, the three new opening photographs, "Keep me posted", the lighter photographs in the Feed's grid. Not in it: the Leaderboards page, still being made.
- **Fixed for 22**: a tree page said "No photograph yet" for as long as its photograph was loading. Now only the species' mark stands there, as on the iPhone. PhotoOnItsWayWalk holds every download and looks; it fails on the old code and passes on this.
- **Checked**: 371 unit tests; on the emulator the walks for a tree page, moving a pin, merging, signing in by mail and the pinch on a photograph; the signed release build opened, signed in through the mail's link and went through its tabs. It asks nothing of a phone that 21 did not. The emulator itself stopped answering once and was restarted; the same test then passed three times.
- out/play/ancient-trees-0.1.1-22.aab on the Mac, notes in drafts/play-release-notes-22.md (the text of 21: most phones still have 16). The release check runs tonight at 23:00.

## 2026-12-30 reader judge: four Gresford Yew photographs held for Hidde, the Amsterdam pair waits for its photographs

- **Nothing changed in the product.** One reader sent four photographs for the Gresford Yew (gresford/gfd_001), from the churchyard with a photo GPS fix 63 m from our approximate pin: the inside of the hollow, a look up the trunk, bark grown over a railing, and a whole yew in a round railing with a man standing beside it. I put them up first, then took them back off in the same run. Neither my look nor the blind look (three blind sheets) could match any of them to the trunk in our lead. In the whole view, both of us also saw a trunk narrower than nine metres round. Gresford has 33 younger yews, so this may be one of those. Preflight would not let our posed group photograph keep leading above these photographs. A swap needs the blind look's yes, which none of them got. So all four are held, the files are kept, the pin is back where it was (approximate), and no photo-live mail goes out.
- **For Hidde:** in the digest, `ask_hidde.py`: is this send the Gresford Yew or a younger yew beside it? A yes puts them back in the queue. If it is the Yew, the look up the trunk should probably take the lead from the posed group shot.
- **Gap in the checks (not fixed, outside a judge's work):** preflight `check_posed_people_never_lead_over_the_tree()` wants any people-free gallery photograph to take over a posed lead. That includes close-ups of bark, which rules/photos.md says never lead while a photograph of the tree is on file. The swap tool, meanwhile, says "the lead stays" when the blind look cannot tell. A run in that position can only hold the photographs.
- **Amsterdam, submissions 3310 and 3311 (sightings 619afc1b and 9849d17a):** still no photographs, about two hours after sending (storage answers HTTP 400 at 15:00 UTC). They now carry a written verdict `lead` ("waits for the photograph"), so `reader_backlog.py --unjudged` is empty, but neither is judged on its merits. No name, species or note came with them, so nothing shows either tree is special. The For-Hidde line in the entry below stands: if the files have not come by tomorrow, a session should look at the app's upload path.
- No copyright notices, reports, note checks, readers' edits, new notes or feedback were open. No titles to translate.

## 2026-12-30 reader judge: a second photograph of the Churchyard Beech of Rye, Amsterdam still has no photographs

- **What changed in the product:** the Churchyard Beech of Rye (rye_001) has a reader's photograph of the whole tree in its gallery. It shows the bare winter crown over the headstones, with the timber-framed houses of Church Square behind. My look and the blind look both say it is the same trunk: the same low split into many stems and the same long limb running out level to the right. The page's own photograph stays the lead. It is closer and in brighter light, and it is also a reader's. The reader's photo-live mail went through the usual weekly bundle.
- **Still not judged, and why `reader_backlog.py --unjudged` is not empty:** submission 3310 (sighting 619afc1b, hand-placed pin near the Huntingdon elms in the register, about 80 m off). Storage still answers HTTP 400 for its photograph at 14:40 UTC, almost two hours after it was sent (13:50 Amsterdam time). Its partner, tip 3311 (9849d17a, the phone's GPS, nothing in the register near it), was sent by the same app two minutes later and also has no photograph. Neither carries a name, species or note. With nothing to look at, nothing shows either one is special, so I judged neither blind. The previous run planned to put 9849d17a live on its GPS fix alone. I did not, because a fix shows where a tree stands, not whether it is worth the walk.
- **For Hidde:** two app trees from Amsterdam in two minutes, and neither photograph reached storage in almost two hours. That may be an upload that never finished on the phone. No bug is filed yet: no reader has said anything failed. If the photographs have not arrived by tomorrow, a session should look at the app's upload path for this send.
- No copyright notices, reports, note checks, readers' edits, new notes or feedback were open. No titles to translate.

## 2026-12-30 reader judge: nothing to judge, the two Amsterdam trees still have no photograph

- **Nothing changed in the product; this run did nothing useful.** No copyright notices, queued photographs, reports, note checks, readers' edits, new notes or feedback were open.
- **Still waiting:** the two Amsterdam trees sent at 13:50 and 13:52 UTC (sighting 619afc1b / tip 3310, hand-placed pin; tip 3311 for 9849d17a, the phone's GPS). Storage still answers HTTP 400 for the first photograph at 14:23 UTC, and the second still has no photograph. Not judged blind. `reader_backlog.py --unjudged` is empty because both are under the 45-minute mark; if they pass it with no photograph, the next run judges 9849d17a on its GPS fix and asks for a picture.

## 2026-12-30 reader judge: two Edinburgh pin moves kept, Amsterdam still uploading

- **Nothing changed in the product.** Small run: two pin reports and one note.
- **Edinburgh, two pin moves from one reader three minutes apart** (reports 1000257, 1000258): the Wentworth Elms of Holyroodhouse (edi_006, 3.1 km) and the Tall Trees of the Hermitage of Braid (edi_009, 832 m) were both moved to the same point, by Blackford Pond. That point is neither at the palace garden nor in the Hermitage glen, and two different trees on one spot looks like a map confirmed where the phone stood. Both pins stay. One standard pin thank-you went (1000257); the second closed `holds` so they don't get the same mail twice.
- One new note under the Farndon Yew: praise for the stone in its trunk, nothing to hide or act on.
- **Still waiting:** the two Amsterdam trees (sighting 619afc1b, tip 3311 for 9849d17a). Storage still answers HTTP 400 for the first photograph, and the intake found no photograph row for the second. Not judged blind; both are under the 45-minute mark. No note checks, readers' edits, feedback, copyright notices or titles were open.

## 2026-12-30 reader judge: the Restormel Sessile Oak and three Karlsruhe trees go live, the Farndon Yew gets its first photograph

- **What changed in the product:** 4 readers' trees are live in 2 new places, and 3 trees we map have readers' photographs.
- **The Restormel Sessile Oak (lostwithiel/lwt_001), new place Lostwithiel.** A big oak on the bank of the lane below Restormel Castle, with the photograph's GPS. The reader's note said it was one of the Queen's Green Canopy's 70 ancient trees. The QGC list has the Restormel Sessile Oak on a lane in the Fowey Valley beside the castle: 5.54 m round, about 400 years old, fighting around it in 1644. Girth and age are from that list. Their close view is in the gallery; their third picture repeated the first. The main queensgreencanopy.org address now redirects to an unrelated site, so I read the shop.queensgreencanopy.org copy and did not follow the redirect.
- **Karlsruhe, new place, three trees from one reader, each with the phone's GPS, in the Botanical Garden beside the palace:** a giant sequoia alone on the lawn, 4 m round by the reader (kar_001); a dense columnar sequoia by the round pond and the domed building (kar_002); and a weeping beech hanging to the ground, seen from the lawn behind a low fence (kar_003). Free, open from 6 am until dusk. Species from the photographs (giant sequoia, weeping beech), open to readers' correction.
- **The Farndon Yew (farndon/fdn_001)** has its first photograph, the whole tree by the church path. The same reader's close-up of the rock caught in the trunk, the thing the recognition line names, is in the gallery. The pin moved 97 m to the photograph's GPS and is confirmed now.
- **Cardiff:** readers' photographs of Old Man's Wood Beech (crd_005, looking up the trunk) and the Blackfriars Champion Plane (crd_004, close wide view among the friary walls) are in the galleries behind the leads. For both, my look and the blind look were cannot_tell: different angles, nothing conflicting. The leads stay the page's whole-tree photographs.
- Titles in the eight app languages for the 4 new trees. One note under the Torsebro Beech read: a plain description, nothing to hide. No reports, note checks, readers' edits or feedback were open.
- **Waiting:** two Amsterdam trees sent around 13:50 UTC (sighting 619afc1b, tip 3311 for 9849d17a). Storage still answers HTTP 400 for the first photograph after four tries over 40 minutes, and the second has no sighting row with a photograph yet. That looks like an upload still under way from the phone, so I left both for the next run and did not judge them blind. The lead names no closed reason, which preflight notes but does not fail.

## 2026-12-30 session: the red Android check, after this morning's add screen

- **Nothing changed in the product, and nothing was broken in it.** Android was red on main because the checks still expected the old add screen. Build 21 in the store never had that screen.
- **"Where does it stand?"**: the title grew from 24 to 26 this morning and takes two lines on a small phone. The app then ties the last two words with a hard space (Text.kt), and the walk looked for a plain one. The walks read both as the same words now.
- **A second photograph of a tree being added**: the button is Edit tree's now, under its own name; the walk still looked for the old one.
- **The X on "Where does it stand?"** moved to the title's line on both phones; the spacing check held Android against the iPhone's old place.
- **The other red run of today** (52724322967) sat 17 minutes in NearbyBannerWalk, right after the app opened, until its time was up. The same test passed in the next run and here. It looks like the emulator's known graphics hang (Launches.kt), but that run kept nothing that proves it.

## 2026-12-30 session: the right fir on the page of Ireland's tallest tree

- **What changed in the product:** The Tallest Tree in Ireland (enniskerry/enk_001) shows the right tree. The reader whose photograph went up on 28 December wrote that it was a neighbouring fir, went back the next day and mailed the right one. Theirs replaces it, and the first photograph is off the page.
- **The pin is still approximate and unchanged.** They say it stands on the wrong side of the path. It is the point of heritage register record 437, which was never proven to be this fir. The new photograph has no GPS, so the reply asks for the coordinates they offered.
- "Show us where it is" was tried on the live page on a computer: it opens and drags. Why it did not move for them is not known.

## 2026-12-30 reader judge: the Torsebro Beech goes live, the Kinsky Garden plane led by a reader's photograph

- **What changed in the product:** the Torsebro Beech (knislinge/knl_003) is live. It is the beech the morning run left waiting for its photograph. The photographs came in as sighting 867a3751 and I looked at all three: a big smooth grey beech whose trunk splits into three straight leaders, with mossy root flares, at the edge of the woods about 150 m from the Torsebro Bruk Oak. The reader placed the pin by hand, so it is approximate. Their girth (200 cm) is in the story as theirs. The county register's entry 11 m away is an oak, not this tree. All three photographs are on the page, the view up the leaders leads, and the titles are in the eight app languages. Knislinge's intro, meta and question answer now name three trees. Tip 3305 (the same tree, sent first as words only) and its lead in data/leads/knislinge.json are closed as published.
- **The Plane of Kinsky Garden (prague/prg_003)** has two photographs from one reader, taken from the hill side in December. The landscape frame leads now; the reader's portrait frame and our Commons photograph are in the gallery. Both frames show the empty plinth at the trunk's foot, where the story's stolen statue stood. Anchor: the long low limb running toward the evergreen shrubs. On the first sheet (reader photo against Commons) the blind look said cannot_tell, because the two photos are taken from different sides. On the second sheet it said yes against the reader's other frame. No GPS of their own, so nothing spoke against it.
- **A mistake I put right:** I ran the first Prague verdict without `--send`, so its status write to Supabase and its photo-live mail entry were skipped. I wrote both by hand with the script's own `mark_status()` and `queue_mail()`. The mail goes after the deploy as usual.
- **Left alone on purpose:** twelve `mine: true` leads in _sightings.json (the owner's account, Japan and Amersfoort) still read as waiting. Our own photos are never published on their own, and runs have always left them, so they are not reader work.
- Nothing else waited: no copyright notices, reports, note checks, readers' edits, new notes or feedback. The backlog was empty at the start and at the end. Preflight 0 problems, i18ncheck clean, qa source checks nothing to fix, season check clean.

## 2026-12-30 reader judge: the Dienzenhofer Gardens oak in Prague gets its first photograph

- **What changed in the product:** the Oak of Dienzenhofer Gardens (prague/prg_011) had no photograph. Now a reader's photograph leads its page: the bare December oak, its crown wider than it is tall, on the grass island with traffic around it by the bridge approach, just as the story describes. The pin was already confirmed. The photo is filed as `bare`.
- **The Bonsai Ginkgo of Na Slupi** (prg_013): the same reader's second photograph, a wider view across the lawn, had been in the strip since it arrived ("live first"). It shows the same trunk, and the blind look agrees: the hollow in the trunk and the sprout at its foot match. It stays in the gallery, because the reader's closer frame still shows the tree better and keeps the lead.
- Nothing else waited: no copyright notices, reports, note checks, readers' edits, new notes, feedback or tips. The backlog was empty at the start and at the end. The 12 leads in _sightings.json without a hold are from September and October, mostly our own account (never auto-published); this run did not judge them again. Preflight 0 problems, i18ncheck clean, qa source checks found nothing to fix. The photo-live mail goes through flush_mail().

## 2026-12-30 reader judge: a eucalyptus in Scopello goes live, the Siamese Kauri gets a reader's photograph

- **What changed in the product:** a new place, Scopello in western Sicily (scopello/scp_001, the Eucalyptus of the Scopello Baglio). A reader sent it through the app with the phone's own GPS fix: a big eucalyptus with a trunk that flares into thick ribbed roots over the paving, in the middle of the baglio courtyard at the heart of the hamlet (OpenStreetMap puts the fix on Baglio Isonzo). Anyone can walk into the courtyard. The species is given as the genus. No register entry and no written source about the tree; FAI's Luoghi del Cuore lists a low, branching fig in the same courtyard, which is a different tree. The pin is confirmed, the photograph leads, and there are titles in the eight app languages. The congratulation mail goes once the deploy is out (tree_approved.py).
- **The Siamese Kauri** (coromandel-forest-park/sqk_002): a reader's photograph from the foot of the tree, showing the shared base forking into two stems (the recognition line). Its GPS is 4 m from our pin. It now leads, and our iNaturalist photograph moves to the strip. The blind look said "cannot tell", because our photograph cuts off the base, and it saw nothing against the match; with no conflict and the GPS at the pin, it went up. The same reader's note under the tree is praise and needed nothing.
- Nothing else waited: no copyright notices, reports, note checks, readers' edits, feedback or further photographs. The backlog was empty at the start and at the end. Preflight 0 problems (after an empty age key on the new tree was dropped), i18ncheck clean, qa source checks found nothing to fix.

## 2026-12-30 reader judge: the Torsebro beech kept as a lead, nothing else waiting

- **Nothing changed in the product.** The one open item was the beech at Torsebro bruk (submission 3305), sent from the app two minutes after the oak that went live this afternoon. Six hours on there is still no sightings row for it (867A3751) and the submission carries no photograph. The pin was placed by hand, and the county board's register has only oaks within 400 m. With no photograph and no GPS fix there is nothing for it to go live on, so it is a lead in data/leads/knislinge.json (verdict `lead`) and gets judged when a photograph arrives. No mail went: the reader's congratulation for the oak is already on its way.
- **Worth watching:** a tree submission from app:collect with no sightings row behind it happened once before (tip 2032, Ise, 2026-12-03). Either the reader removed it, or the photograph got lost on the way up. Two cases are not enough evidence for a BUG row. A third one should get a BUG row.
- Nothing else waited: no copyright notices, photographs in the queue, reports, note checks, readers' edits, new notes, feedback, mailed photos or readers' words. The 12 open leads in _sightings.json are still our own account's. The backlog was empty at the start and at the end. qa source checks found nothing to fix, preflight 0 problems, i18ncheck clean.

## 2026-12-30 reader judge: an oak at Torsebro bruk goes live, a beech waits for its photograph

- **What changed in the product:** the Torsebro Bruk Oak (knislinge/knl_002) is live. A reader sent it through the app, with the photograph of the whole oak alone on open grass beside a footpath, bare in December. The county board of Skåne's tree inventory has an oak 622 cm round 22 m from the reader's pin (LstM.45312, measured 2007), so the pin sits on the register's coordinate and is marked approximate, and the girth is the register's. The age is the reader's estimate, 300 to 500 years, in the age field. Knislinge's page now names two oaks, and the new one with its photograph leads the page. Titles in the eight app languages. The congratulation mail goes once the deploy is out (tree_approved.py).
- **Waiting, on purpose:** the same reader sent a beech 150 m further south (submission 3305, sighting 867A3751), with words but no photograph, at 11:03. The sightings table has no row for it yet, so its photograph is probably still on the way. The pin was placed by hand and the register holds only oaks there, so without the photograph there is nothing to put it live on. The next run takes it.
- Nothing else waited: no reports, note checks, readers' edits, new notes, feedback or copyright notices. The backlog was empty at the start and at the end. Preflight 0 problems, i18ncheck clean, qa source checks found nothing to fix.

## 2026-12-30 session with Hidde: adding a tree is one screen, and lands on your own trees

- **What changed in the product:** "Add new tree" (it said "Yes, add this tree") opens the same screen as Edit tree, so there is one screen to fill in and not two. After Save you stand on your own profile with the new tree first, and "Your tree is saved" lies over it. The search of our trees has a way back. A tree of your own at the spot is asked about first. One row is one button with an arrow, and every step has the same title line.
- **Merge with another tree** left the menu on a tree of your own ("te veel aandacht") and stands above Remove in Edit tree. One merge is on record since November; nearby ones leave no trace, so there may be more. The menu then held one line, so it is a pencil that opens Edit tree straight away. iPhone and Android.
- **Caught before the build:** the saved tree's sheet had made the profile page too deep for a phone's stack, the crash of build 47. The release's own test stopped it. Every local round since 11:14 had crashed on it too, and my summary of those rounds did not show a crash. Its two halves are now built apart.
- **Signing in:** "Check your email" shows only the button to the mail app; "Use the code instead" opens the code on its own step. iPhone, Android and website, every language.
- iPhone: in the next 1.1.1 build, for his phone, not sent to Apple. Android: in the build after 21. Website: live with this push.

## 2026-12-30 session with Hidde: the Android start that stood still, looked into, nothing changed

- **Nothing changed in the product.** One phone on build 21 (Romania) stood still for 3.6 seconds on the opening photograph. Google's test robots report the same line (`HardwareRenderer.setStopped`): the app waits for the phone to draw its first picture. It is a wait, not a crash.
- **Reproduced only on an emulator drowned in other work** (16 busy loops per core): 3.1 seconds, the same line. With nothing beside it, on one core, build 21's successor opens in about 0.3 seconds and no frame is frozen.
- **Tried and thrown away:** reading the tree list after the first picture for somebody new, at a lower priority. Under load it froze 3 of 6 starts against 2 of 6 without it. On one weak core there was no freeze either way; the first picture came about 0.1 second sooner, and beside other work the trees came after 10 seconds instead of 4. Our own reading is not the cause; do not build this again without new evidence.
- Build 16 does not count frozen frames, so nobody can say yet whether 21 is worse. **To do with the 100% check:** `python3 scripts/posthog.py --frozen`, and look at how many real phones freeze on "cover", robots left out.

## 2026-12-30 reader judge: one photograph sent twice, nothing else waiting

- **What changed in the product:** nothing. The only thing waiting was a photograph of the Bonsai Ginkgo of Na Slupi in Prague (prague/prg_013), sighting 60ee40b2. It is the very same file, byte for byte, as the first of the two wider views from this morning's send (cd3a1276), which is already in the gallery. Rejected as a duplicate. The reader gets no mail for it.
- Nothing else waited: no reports, note checks, readers' edits, new notes, feedback, tips or copyright notices. The 12 open leads in _sightings.json are still our own account's. The backlog was empty at the start and at the end. qa source checks found nothing to fix, preflight 0 problems.

## 2026-12-30 reader judge: the Bonsai Ginkgo of Na Slupi gets its first photographs

- **What changed in the product:** the Bonsai Ginkgo of Na Slupi in Prague (prague/prg_013) had no photograph at all. Now it has three, all sent from the app by one reader today (sighting cd3a1276). They show the tree bare in December sun: the short, hugely swollen trunk, the twisting low limbs and the wide drooping crown by the glasshouse doors, just as the recognition line describes. The portrait frame leads because the tree fills it. The two wider views of the same trunk are in the gallery, matched on the long low limb to the left. All three are filed as `bare`. The label at its foot is too small to read, so nothing was taken from it. The photo-live mail is queued and goes out after the deploy.
- Nothing else waited: no reports, note checks, readers' edits, new notes, feedback, tips, mailed photos, readers' words or copyright notices. The 12 open leads in _sightings.json are still our own account's. The backlog was empty at the start and at the end. qa source checks found nothing to fix, preflight 0 problems, i18ncheck clean.

## 2026-12-30 session with Hidde: a warning before the photograph storage is full

- **Nothing changed for readers.** The file storage at Supabase is measured every day with the digest. From 70% of the 100 GB in the plan it is red in health.py and stands under "Open for you" in the digest (Hidde: "Bouw de waarschuwing"). It should have been there before the large copies went on for everybody on 28 December.
- **Today: 8.3 GB, 8%**, over seven buckets; the large copies are 13 files, 0.04 GB. The 2.54 GB named on 28 December was readers' own photographs alone.
- Tried with a made-up 73 GB: red in both places. A measurement that stops for more than three days is red too. `scripts/storage_room.py`, with a test, held in place by qa.
- **Not covered**: traffic (250 GB a month in the plan). Our key cannot read it. Nothing downloads the large copies yet; look at it before the apps show them.

## 2026-12-30 reader judge: one note read, nothing else waiting

- **What changed in the product:** nothing. The only new item was a note under the Cypresses of Vipolže (vipolze/vpz_001), written by the reader who added the tree. It gives no measurement or age. Its claim that the trees are among Europe's oldest comes only as hearsay, so it stays off the page, and what the page already says about the missing age and Slovenia's oldest cypresses still holds. Note check closed `holds`, note marked read, no answer.
- Nothing else waited: no photographs, leads, reports, readers' edits, tips, feedback, mailed photos, readers' words or copyright notices. The 12 open leads in _sightings.json are still our own account's and stay as they are. The backlog was empty at the start and at the end. qa source checks found nothing to fix, preflight 0 problems, i18ncheck clean.

## 2026-12-30 reader judge: an empty frame from Amsterdam held

- **What changed in the product:** nothing went live. The one waiting app tree, "A tree in Amsterdam" (sighting 6bc74b78), has a photograph with no tree in it at all: a smooth gradient from pale blue to dark navy, most likely the lens pointed at the sky or covered. It has a GPS fix from the photo, but with nothing in the frame there is no particular tree for that fix to find, and nothing to show it is special. Held `bad_frame`. The standard bad_frame mail (submission 3302) asks for a photo of the whole tree and goes at the next knock. The reader sent nothing else.
- Nothing else waited: no photographs of our trees, no reports, no note checks, no readers' edits, no new notes, no feedback, no mailed photos, no copyright notices. The backlog is empty at the start and the end.

## 2026-12-30 reader judge: the Cypress in the Wall moves from Elba to Sesto Fiorentino

- **What changed in the product:** the cypress grown through a stone wall, live since yesterday as a tree on Elba, really stands near Florence. The reader who added it reported the pin wrong (report 1000256) and gave the address next to it: Via di Chiosina 3, in the hills of Collina above Sesto Fiorentino. Their own tree, their move: it is now the Cypress in the Wall of Via di Chiosina, place Sesto Fiorentino, pinned on that address (approximate, an address, not the trunk). The story, intro, place texts and FAQ no longer mention Elba; the photograph fits too (a mortared stone wall with a rendered top, as in the Florentine hills). Same id, so saves and the reader's sighting stay linked. Titles in the app's eight languages, search names for Sesto Fiorentino.
- Redirects: /campo-nell-elba goes to /sesto-fiorentino (RENAMED_CITY_SLUGS), and the old tree URL to the new one (CROSS_CITY_MERGED_TREE_SLUGS).
- The report carried a sentence of their own, so no standard thank-you went; a suggested reply in Italian, with its English, is in drafts/reply-reader-1000256-2026-12-30.md for Hidde. Report closed `holds`.
- Nothing else waited: no photographs, no new trees, no note checks, no readers' edits, no new notes, no feedback, no copyright notices. The twelve old leads with status `lead` in _sightings.json are all our own (`mine`). The backlog is empty at the start and the end.

## 2026-12-30 reader judge: a Himalayan pine in Milan

- **What changed in the product:** a reader's tree is live as milan/mil_031, the Himalayan Pine of Parco Testori: a big broad pine on the lawn of Parco Giovanni Testori in Villapizzone. It is pinned on the phone's own GPS fix and led by the reader's photograph. Story and recognition line in English and Italian, titles in the app's eight languages. Milan's pages now say thirty-one trees. The congratulation mail goes by itself once the deploy is live.
- One new note, on the Bournemouth Irish yew: praise and the facts already on the page (the 1891 church, the monkey puzzle beside it). Marked read, nothing hidden.
- Nothing else waited: no photographs of our trees, no reports, no note checks, no readers' edits, no feedback, no copyright notices. The backlog is empty at the end.

## 2026-12-30 session with Hidde: three new opening photographs, and a real button under Leaderboards

- The app opens with Hidde's three: the baobab of Mirbat in Oman, the camphor of Atsuta Shrine in Nagoya, the clipped yews of Painswick. The camphor carries its maker's name, as its licence asks. The files we hold are 1,500 to 1,600 pixels high, so they are a little soft on the biggest phones. iPhone and Android.
- Under Leaderboards stands a white button, no longer loose words: "Keep me posted" (his: "Hou me op de hoogte"), where it said "Tell me when it's here". iPhone, Android and website.
- Large copies of photographs: since the switch went on for everybody (28 December, 19:38) only iPhone build 53 sends them, and all three people on it who sent a photograph did. Build 52 and older and Android 16 cannot. So most new photographs have none yet, and it grows as people update. One gap closed on iPhone: somebody who had just signed in was skipped until the app had been away and back.

## 2026-12-30 session with Hidde: the magic link leads when you sign in, and signing out starts over

- **What changed in the product:** after you ask for a sign-in mail, the iPhone app now says "Tap the magic link in the email we sent to ..." with Open Gmail or Open Mail as the big button; the code from the mail stands under it as the spare. Hidde, on his phone: the mail leads with the link and the screen led with the code. The same on Android and the website, in every language.
- **Signing out** closes every page, so the next account starts on the map. He signed out in Settings, signed in with a new account and stood in Settings again.
- iPhone: goes into 1.1.1, not sent to Apple yet. Android: in the next build after 21. Website: live with this push.
- He also saw "Vienna" after typing "Wenen": his app is probably in English, and names follow the language of the app. The Dutch name is in his version and in the live data.

## 2026-12-30 session with Hidde: the Party Tree of Hobbiton has its whole portrait

- **What changed in the product:** the Party Tree (matamata/mmt_001) now leads with a reader's photograph: the whole pine beside the lake, the Party Field in front. Hidde looked and said "yeah its sthe same tree put it up". It replaces a stock view of the trunk and lower limbs, which shows the same low limb on the left and the same split into steep stems. The pin stays, since it was confirmed at the tree.

## 2026-12-30 session with Hidde: the digest without a Google test robot in it

- **Nothing changed for readers.** The digest showed the store reviewer's mail address as feedback, as a note on a tree and as two Plus ideas. A Google Play test robot types that address. Its account is on our own list now, and a Plus answer holding only that address is left out (`ours.is_robot_words()`, pinned in test_play_robots.py).
- The seven-day table always shows App Store reviews beside Play Store reviews, also in a week without any (Hidde: "app store review seem to be missing from dd"). They came in all along, the last on 19 December; a row of zeros was hidden.
- Also off the page: an artwork on Artsy that a Google Alert took for an article about us, a line about 1.1.1 that stood there twice, and two open rows that repeated a mail already drafted.

## 2026-12-30 session: Android build 21 is live on Google Play for 20%

- **Google approved build 21 within the hour; it has been out since 29 December 22:43, to 20% of phones.** Still to do: watch crashes a day or two, then 100%.
- Its permissions and features are recorded, so the next build is checked against it. **21 goes into `released` in data/android-releases.json only at 100%**: that list mails readers that their fix is in the store, and at 20% most of them cannot get it yet.
- No crash or freeze from build 21 in our own numbers on the morning of 30 December; few phones have it so far.

## 2026-12-30 release check iPhone 1.1.1, with the place names: ready to release, yes

- **30 of 30 passed the first time**, on commit 08c618029 with that evening's 7,074 trees. No app code was changed. Report: `.claude/worktrees/keuring-2026-12-29/out/release-check/2026-12-29-2300-ios/report.html`.
- **The names were looked at in Dutch, French, Japanese and Korean**, on a small and a big iPhone: Discover, a tree page, the feed, the map and search read in the language wherever we have a name, and search finds a place by both names. Some places have no name in our file yet and stay as they were, such as Fortingall in Korean.
- **Fixed, our own check and not the app**: GitHub's iPhone run was red, which blocks a release. It saw the map's locate button under the tab bar while somebody searches, but the search page covers the map then. `appfit.py` knows this now, with a test (`test_appfit_buried.py`). It is merged, so the night shift's note that it still had to be is settled.
- GitHub at 06:34: every test and fit step green, iOS 18 included; the run was still taking its last screenshots.
- Five notification walks skip themselves on a phone that answered before. Run on a clean install: all passed.
- For a later version: on the iPhone 17 Pro the keyboard covers the words of the tab bar while searching, and our tests still send "Demo" photographs to the live database.
- Waits for Hidde: archiving and uploading 1.1.1.

## 2026-12-30 reader judge: the Dubai tree is a ghaf

- **What changed in the product:** the Weeping Tree of Umm Suqeim (dubai/dxb_001) is now a Ghaf (Prosopis cineraria). The reader who added it gave the species through Edit tree. The tree is theirs, so their word goes in, and their photograph fits it: long weeping branches of fine leaves on a thick, twisted trunk. The page's FAQ answer and the place text no longer say the species is unknown. No translation carries Dubai. Taken in with `reader_edits.py --done`. No mail, since the page changing is the answer.
- Nothing else waited: no copyright notices, queue photographs, reports, note checks, new notes, feedback, tips or mailed photographs. The 12 leads in _sightings.json with no hold are still all our own account's (`mine`) and were left alone. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-30 reader judge: the Perth ambassador's line on the Brown's Lake red gum

- **What changed in the product:** the Twin-Trunked Red Gum of Brown's Lake (perth/per_015) now ends "Managed by the City of Bayswater." The ambassador of Perth sent it through Suggest an edit (report 1000255): our story, word for word, plus that one sentence. Bedford is in the City of Bayswater, so nothing was wrong and it went in as written, named in `verified_sources`. No translation carries this tree. Closed `changed`; no mail, since the page changing is the answer.
- The "Demo" test upload from our own account that the last run kept as an open lead (351a4a63) is now held as `wrong_subject`, like the earlier ones. I looked at the photograph: it is the same Japanese shrine camphor picture, filed from the test phone's Amsterdam point. As an open lead with no hold it would have looked like waiting work to every run. Nothing published, no mail. For Hidde: our app tests still upload to the live database (fourth day running).
- Nothing else waited: no copyright notices, note checks, new notes, reader edits, feedback or new submissions. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-30 reader judge: a second reader photograph for the Atsuta camphor

- **What changed in the product:** the Camphor of Atsuta Shrine (nagoya/ngy_002) has a new reader photograph in its gallery, the whole tree from the approach in winter sun. I matched the trunk on the moss-covered burl mound and the limbs splitting above it, and the blind look agreed. Visitors stand in front of the tree, so it is marked `people_shown` and our lead stays first. Camphor is evergreen, so it gets no season.
- A photograph sent from our own account for the Totteridge Yew (london/lon_001), named "Demo" and pinned to central Amsterdam, shows a tall broadleaf behind a wooden fence, not the yew. Both looks said it is another tree, so it went in as `other_tree` and is now an own-account lead, which is never published. It looks like a test send.
- The new note under the Six-stemmed Plane of Christchurch (chc_015) says where to see it from and praises the six stems. It doubts nothing and adds no fact, so I marked it seen. No copyright notices, reports, note checks, reader edits or feedback were open. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source, preflight (0 problems) and i18ncheck are clean.

## 2026-12-30 reader judge: a first photograph for the Six-stemmed Plane of Christchurch

- **What changed in the product:** the Six-stemmed Plane of St Michael's (christchurch/chc_015) has its first photograph. A reader sent it from the app: the fused stems and low, heavy limbs in summer leaf, with the timber church's red doors behind. It stood 7 m from the register pin, so the pin stays as it is. The page had no photograph, so there was nothing to compare and no blind look. Its "on the page" mail is queued in data/photo-live-mailed.json and goes after the deploy. The publish step ran without `--send` first, which skips the queueing, so I queued it with the script's own `queue_mail()`.
- Nothing else waited: no copyright notices, reports, note checks, new notes, reader edits or feedback. The 12 leads in _sightings.json with no hold are all our own account's (`mine`), which are never published by themselves. `reader_backlog.py --unjudged` was empty at the start and at the end.

## 2026-12-30 night shift (Mac): no simulator tests, the release check had the Mac

- **Nothing changed in the product.** The evening list was empty and the weekly review list has nothing open. CI red skipped: release check held the Mac. The Android run is green.
- **The iPhone run on GitHub is still red, on the measuring check (appfit.py), not on the walks through the app.** Two findings, read from the logs of run 52628518444:
  - `map-recentre` under the tab bar on the search screen, iOS 18. The release check judged it harmless (the search covers the map) and changed appfit.py with a test, test_appfit_buried.py. That sits uncommitted in the worktree keuring-2026-12-29; it has to be merged before the run can go green.
  - `place-pin` on the iPhone SE, iOS 26.2: the whole window measured at exactly half size, while the iPhone 17 Pro in the same run was fine. Probably measured mid-animation, not proven. For a session with a simulator: let SweepFrames wait for the full window width before it dumps the screen.
- The red push run 52614996744 is GitHub's: no Mac was free for its test job.

## 2026-12-30 night run: the Meeting Tree of London, Ontario

- **What changed in the product:** a new place and tree, london-ontario/ldn_001 "The Meeting Tree", a white oak 4.71 metres round at Westminster Ponds. A reader named it by mail. By stories passed down it was a meeting place on the Underground Railroad. The pin is confirmed: eight GPS fixes on iNaturalist agree within metres, and one of them carries the heritage number. OpenStreetMap's only mapped tree nearby is another one, 100 m away. No photograph yet: every one found is non-commercial.
- Two web pages give 678 and 700 years without any basis; the page says more than 250, as Forests Ontario does.
- The same reader named the Comfort Maple (pelham/pel_001, already on the map, no photograph) and the Grandmother Tree at a scout camp near Clearville. That one is a lead: it seems to stand on the camp's own ground, so the drafted reply asks whether anybody can walk to it.

## 2026-12-30 night run: the Via Lame oaks in spring and autumn

- **What changed in the product:** the Oak Avenue of Via Lame (volta-reno/vre_002) has nine more photographs in its gallery, sent by mail by the reader who added it, this time without a signature on them. Until now the page only showed the avenue bare in December; six of the nine show it in fresh spring leaf. One misty view measured as soft and was let through after a look at full size.
- **The winter photograph still leads.** The spring view down the road would make the better lead, but the blind look cannot match a single trunk in an avenue, so the swap was refused and it waits for Hidde's word (gallery photograph 4, lead_photo.py).

## 2026-12-30 reader judge: a second reader photograph of the Melbourne water gum

- **What changed in the product:** melbourne/mel_017 "The Water Gum that Reaches Out" has a second reader's photograph in its gallery. It is a sharp daylight view from the lawn, with the tree filling the frame. The first reader's landscape photograph still leads, because the card's 4:3 crop keeps the whole spread of limbs from it and would cut this portrait frame off at the base.
- I matched the trunk by the long limb that runs almost flat to the left and the heavy stem leaning right, and the blind look agreed. The photograph was taken 12 m from our confirmed pin, and the pin was left as it was. The photo-live mail goes by itself after the deploy.
- Nothing else waited: no reports, note checks, readers' edits, new notes, feedback, tips or copyright notices. The twelve `lead` rows without a `hold` are still our own account's photographs. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-30 reader judge: a new fig in Fern Gully, Melbourne

- **What changed in the product:** Melbourne has a 30th tree, melbourne/mel_030 "The Many-Stemmed Fig of Fern Gully", beside the Fern Gully boardwalk in the Royal Botanic Gardens. The reader's photograph leads its page. Titles are in eight languages, and the question text now says twenty-nine more trees.
- The reader sent the photograph for the Leaning Fig (mel_018), 26 m away, but it shows another tree. It has several stems rising nearly upright from one low base, while the Leaning Fig is one buttressed trunk that curves over the boardwalk. The blind look also said two different trees, so the verdict was `other_tree`, judged as a new tree. The sighting has no `location_kind`, so the pin is approximate. The species is given only as the genus (Ficus sp.), and the recognition line tells it apart from the Leaning Fig. The congratulation mail and the question about the tree go by themselves after the deploy.
- Nothing else waited: no reports, note checks, readers' edits, new notes, feedback, tips or copyright notices. The twelve `lead` rows without a `hold` are still our own account's photographs. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-30 reader judge: a second photograph of the Fern Gully Montezuma cypress

- **What changed in the product:** melbourne/mel_027 "The Montezuma Cypress of Fern Gully" has a reader's second photograph in its gallery. It looks straight up the broad fluted trunk, which splits into several stems under the feathery crown. The earlier reader's photograph still leads. The new one is a view up the trunk too, from another side, and does not show more of the tree.
- Neither the blind look nor I could find a fork or scar that shows in both photographs. Nothing conflicts and the photograph was taken 14 m from our pin, so it went up under the 2026-12-20 rule. The photo-live mail goes by itself after the deploy.
- **The pin was not moved.** `sightings_publish.py` moved it 14 m to the photograph's coordinate and marked it confirmed. But this sighting carries no `location_kind`, and the brief treats an empty kind as approximate. Pin, precision and `pin_source` are back to how they were (the reader's typed coordinate from tip-2000, approximate). For a session: `move_pin()` does not read `location_kind`, so an empty or `placed` coordinate can come out as a confirmed fix. It should only confirm `device` or `photo`.
- Nothing else waited: no reports, note checks, readers' edits, new notes, feedback, tips or copyright notices. The twelve `lead` rows without a `hold` are still our own account's photographs. `reader_backlog.py --unjudged` was empty at the start and will be checked again before the push.

## 2026-12-30 reader judge: two Melbourne photographs now lead their pages

- **What changed in the product:** one reader sent two photographs from Melbourne's Royal Botanic Gardens, and both now lead their pages. melbourne/mel_025 "The Bunya Pine with Branches to the Ground": the whole tree seen from the lawn, branches to the grass, where our lead had looked up from beneath it. The pin moved 36 m to the reader's fix and is now confirmed. melbourne/mel_020 "The Whomping Willow Coral Tree": the knuckled limbs from the path, with a few red cockscombs out. The earlier photographs stay in the gallery.
- The blind look said "cannot tell" for both: the bunya's trunk is hidden in every photograph, and the coral tree was seen from another angle. It saw no conflict, and the photos' GPS fixes are 36 m and 16 m from our pins, so they went up under the 2026-12-20 rule. The photo-live mail goes by itself after the deploy.
- Nothing else waited: no reports, note checks, readers' edits, new notes, feedback, tips or copyright notices. The twelve `lead` rows without a `hold` are still our own account's photographs. `reader_backlog.py --unjudged` was empty at the start and the end.

