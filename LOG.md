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

## 2026-12-29 reader judge: a third test photograph refused, nothing from readers waiting

- **Nothing changed in the product.** One photograph waited, sent for the Totteridge Yew (lon_001) from our own account, named "Demo" and filed from Amsterdam. It shows a huge camphor at a Japanese shrine, not the yew. Rejected, no lead made (the Amsterdam spot would be a false pin for it), and no mail.
- No reports, note checks, readers' edits, new notes, feedback, tips or copyright notices were open. The twelve `lead` rows in _sightings.json without a `hold` are still our own account's photographs. `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-29 reader judge: Tauranga's hoop pine, a second test photograph refused

- **What changed in the product:** Tauranga has a fifth tree, tauranga/tgr_005 "The Tauranga Boys' College Hoop Pine", sent by the ambassador of Tauranga. It stands on the corner of Cameron Road and 13th Avenue and is seen from the street. It is in the New Zealand Tree Register (BPR/1368, 6 m from the reader's pin): 34.1 m high and 4.1 m round in 2016, planted around 1890. Great Trees of New Zealand called it the best hoop pine in the country. The pin is on the register's coordinate. It is marked confirmed because the reader's own pin and the register's agree. Both photographs are on the page: the whole tree leads, and the view across the crossing is in the gallery, marked `tree_small`. Titles are in eight languages. The intro, meta and question text now say five trees.
- The ambassador's description follows the register's own wording almost word for word. So it is not the story and not a public note (`left` in data/reader-text-notes.json), and the story is ours, from the register's facts. Their 435 cm girth is in verify_notes beside the register's 410 cm.
- **A second app test:** a drawn placeholder house was sent for the Bournemouth yew (bmh_001), like the Novato one earlier today. Rejected as `wrong_subject`, no mail. A note on that yew and two feedback rows (plus:46, 3292) carried only the test string from the same minutes. The note is hidden as spam, and both feedback rows are closed `handled`.
- The note on the Sapin Henri IV of Pinsot (lhb_001) says what the page already says. Marked read.
- No reports, note checks, readers' edits or copyright notices were open. `reader_backlog.py --unjudged` was empty at the start and the end. The congratulation mail goes by itself after the deploy.

## 2026-12-29 reader judge: Le Haut-Bréda's first tree, a Sapin Henri IV above Pinsot

- **What changed in the product:** Le Haut-Bréda (Isère, Belledonne) is a new place, and its one tree is a reader's, le-haut-breda/lhb_001 "The Sapin Henri IV of Pinsot". It is a huge, lichen-hung silver fir photographed in the snow. The reader gave a girth of 549 cm and an age of 400 years. Both match the two Sapins Henri IV beside the Chalet du Bout at about 1,400 m. The Département de l'Isère's listing of the Forêt du Bout natural area says they are more than 400 years old, and OpenStreetMap names both trees. A hiking blog's 1997 girth for the larger one is 5.49 m, as quoted in a search summary; the blog timed out here, so it is not used yet. The story says only that: one of the pair, over 400 years by the sources, about 5.5 m round as a visitor measured it. The reader's pin was placed by hand about half a kilometre down the track. The pin now sits on the named site and stays approximate.
- All four photographs are on the page. The reader's whole view leads, with a hiker small at the foot (`people_shown`). Their view without anyone in it is in the gallery. It should lead, but the blind look could not match a trunk feature in both pictures (the lead's trunk is hidden behind branches), so the swap was not made. A later photograph of the trunk settles it.
- Nothing else waited: no reports, note checks, reader edits, new notes or copyright notices. reader_backlog.py --unjudged was empty at the start and the end. The congratulation mail goes by itself after the deploy. Titles are in eight languages.

## 2026-12-29 session with Hidde: the old trees around Plovdiv ("Check and add them")

- **Two new trees in the app after the next deploy, no web pages:** the Old Plane of Belashtitsa (bhs_002, 13.8 metres round) and the Oak of St George's Chapel at Izvor (izv_001, 5.5 metres). The Plane of the Holy Spring at Bachkovo (bck_001) has a better line for finding it, from the sign in a photograph of 2015. That photograph is too dark for our own rule, so the page still has none.
- **The Belashtitsa plane was left out this afternoon because the state struck it off and we knew no reason.** A local article of 8 October has the story: drying since 2024, most of the crown bare in 2026, leaves still on the trunk and one low branch. It is in with that said plainly. It comes off when somebody reports it dead or felled.
- Not in: the 500-year oak of Izvor at Sveti Iliya, protected in July 2026. No source gives its place (data/leads/_bulgaria-register.json).
- In Plovdiv itself no protected ancient tree was found: the regional inspectorate's list has none in the city.

## 2026-12-29 reader judge: a test photograph refused, one edit kept back

- **Nothing changed in the product.** One photograph waited, sent for the Valley Oak of O'Hair Park in Novato (nvt_001). It is a drawn placeholder house, not a photograph, sent from the iPhone simulator's default spot in Mountain View. It looks like an app test. Rejected as `wrong_subject`, and no mail went out.
- A suggested edit on El Árbol del Tule (tul_001) cleared its age and gave none in its place. Kept back (`holds`): the age range comes from sources, and the edit was not from an ambassador. It came in minutes after the test photograph, so it may be part of the same test.
- Two new notes on the Bournemouth yew and monkey puzzle (bmh_001, bmh_002) were read. Nothing to hide, and the facts they give (church of 1891, Grade II listed) are already in both stories. Marked read.
- No note checks, no readers' edits, no feedback and no copyright notices were open. The twelve `lead` rows in _sightings.json without a `hold` are all our own account's photographs, not readers'. `reader_backlog.py --unjudged` is empty at the start and at the end.

## 2026-12-29 session: a sample of South Korea's protected-tree registers (Hidde: "Doe de steekproef")

- Nothing changed in the product. Ten regional files, 2,263 trees, were read; the national file refuses us. They are a lead list, not dots for the map: of 24 random pins about 11 are on or near a plausible tree, judged by eye from aerial photographs. Most trees are ordinary village zelkovas; 236 in North Gyeongsang are 6 metres round or more. Findings: OPEN_DATA_SURVEY.md, South Korea.
- No Korean app like ours was found. Closest: Namu Sarang (iPhone, 0 ratings) and N Heritage (all heritage, trees a small part).

## 2026-12-29 session with Hidde: where the registers have photographs we may use

- **Nothing changed in the product.** Every register we hold was checked for photographs of our trees without one. Only Hauts-de-Seine has them free, and those were placed today.
- Paris, Brussels, Ballarat and Rouen link to a photograph for up to 92 of our trees, but nothing found says the pictures are free. The Bomenstichting could be the largest: about 500 of our Dutch trees. Each needs one mail; none was written or sent.
- **New rule (Hidde)**: a free licence is added to the list without asking him.

## 2026-12-29 session: sixteen trees beside Paris get their photograph

- **Sixteen of the 37 trees of Hauts-de-Seine now show a photograph**, from the department's own register, among them Joséphine's Cedar of Marengo and the great plane of Villeneuve-l'Étang. With the bamboo-leaved oak that makes 17 of 37. The credit names the department and links the register and its licence.
- Hidde said yes to the French state's open licence (Licence Ouverte), so it stands in rules/photos.md for a photograph that is part of the licensed dataset.
- **Two were left off**: the Greek fir of Sceaux is a dark silhouette, the tall plane of Suresnes hides behind leaves. At Asnières the frame is cut to the tree, because a person beside it was blurred out.
- The photographs are from 2013 and 2014. The other nineteen trees have none in the register.

## 2026-12-29 session with Hidde: the Feed in both apps fetches the small photographs too

- **iPhone and Android, in their next versions** (Hidde: "Pas beide apps aan"): the Feed's grid loads the 400 pixel copy, as the website does since this afternoon, about a quarter of the bytes. If it does not come, the 800 one is fetched. One by one stays 800, and so does an Android screen wider than 460.
- All 423 feed photographs checked have their small copy. Looked at on the iPhone 17 simulator and the Android emulator: sharp, nothing moved. A test on each phone; all unit tests pass on both. The long button and screen walks were not run here.

## 2026-12-29 session: Android build 21 submitted to Google Play

- **Build 21 (0.1.1) was submitted for Google's review at about 22:10, on Hidde's yes, with a rollout to 20% once it is approved.** That is about 235 of 1,177 installs; build 16 stays for the rest. Release notes in ten language versions, Korean new.
- Google found no errors and no phone loses support. One warning, no debug symbols for native code: it blocks nothing.
- Build 21 itself was not run on a real phone, only on the emulator and in CI; the Samsung had an earlier build.
- **To do once it is live:** add 21 to `released` in data/android-releases.json, record its requirements (`scripts/android_requirements.py --apk out/play/ancient-trees-0.1.1-21.apk --record 21`), watch crashes a day or two, then 100%.

## 2026-12-29 reader judge: Bournemouth is a new place, with a reader's Irish yew and monkey puzzle at West Cliff Baptist Church

- **What changed in the product:** Bournemouth is a new place, with two trees one reader sent from the same corner in Westbourne. Both stand at West Cliff Baptist Church on Poole Road and Grosvenor Road; the Dorset Historic Environment Record has the church as Grade II, built 1891.
  - bournemouth/bmh_001, "The Irish Yew of West Cliff Baptist Church": an Irish yew grown into an unusually broad mass of dozens of spires, covered in red arils in December. All three of the reader's photographs are on the page. Their closer whole view leads (the blind look agreed), and the first view and a crown close-up are in the gallery.
  - bournemouth/bmh_002, "The Monkey Puzzle of West Cliff Baptist Church": a mature monkey puzzle beside the yew. It was the closer call on `not_special`, but it went live as the brief says, since the two make one stop.
  - Both are seen from the pavement over the church's low wall. The pins were placed by hand, so they are approximate. The stories hold only what is known; no age or girth. The place has an intro, question texts and three FAQ. Titles are in eight languages.
- The blind agent first said it had written its answer without making the Write call. It wrote the file when asked again, and the swap ran only after that.
- Nothing else waited: no copyright notices, queue photographs, reports, note checks, readers' edits, new notes or feedback. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source checks, preflight (0 problems), i18ncheck and season_seen --check are clean. The congratulation mail goes by itself after the deploy.

## 2026-12-29 reader judge: a Party Tree photograph asked in the digest, two notes read

- **What changed in the product:** nothing visible. A reader sent a photograph of the Party Tree (matamata/mmt_001): the classic view from the hill above Hobbiton, with the pine beside the lake, the Party Field and the inn across the water. By every sign it is our pine. But the blind look could not match a trunk from that far off, and the photo's coordinate is 135 m from our confirmed pin. `against()` reads that as contradicting, so the script refused it. It is held (`doubt_photo`) and **asked of Hidde among the digest's photo questions; a yes puts it on the page** (`ask_hidde.py --answer ... --yes`). No question went to the reader, since it would be an obvious yes.
- The same reader left a note under the Party Tree. It says building work for the original set damaged the roots, that the tree is declining slowly, and that people are now kept from underneath it. One search found no source for this. The note shows on the page itself, so it went into `verify_notes` only, and the story and access line stay as they are. The second note, under the Stow cum Quy oak (cam_014), is the adder's own text and is already reflected on the page. Both notes are marked read.
- Nothing else waited: no copyright notices, reports, note checks, readers' edits or feedback. The 12 leads in _sightings.json with no hold are our own account's (`mine`) and were left alone. `reader_backlog.py --unjudged` was empty at the start and at the end. qa source checks, preflight (0 problems) and i18ncheck are clean.

## 2026-12-29 reader judge: a reader's field oak at Stow cum Quy live under Cambridge

- **What changed in the product:** Cambridge has a new tree, and it is a reader's: cambridge/cam_014, "The Field Oak of Stow cum Quy". It is an open-grown pedunculate oak at a field edge by Station Road, east of Cambridge. Its wide crown is stag-headed: pale dead limbs stand among the live ones. The reader's close view leads, and their second view from the far side is in the gallery (both bare, December). The pin was placed by hand, so it is approximate, and the page says it marks the area. OpenStreetMap shows public footpaths 1, 3 and 4 starting beside it, so it can be seen from public ground. It goes under Cambridge with Girton and Eddington rather than on a new page of its own. The story is two sentences: where it stands and what it looks like. No girth or age is known. Titles are in eight languages.
- The Dead Chestnut of Mount Ochi (karystos/kys_001) gets its reader's second photograph in the gallery: the same broad, fissured trunk beside a mountain track. Their third photograph, taken in fog, shows a slimmer upright dead trunk. It is another tree, so it was left off as `other_tree`. It has no pin of its own, so it did not become a tree.
- Nothing else waited: no reports, note checks, reader edits, new notes, feedback or copyright notices. reader_backlog.py --unjudged was empty at the start and the end.

## 2026-12-29 reader judge: one mail reply filed for Hidde, nothing else waited

- **What changed in the product:** nothing. No reader's tree, photograph, report, note check, reader edit, new note, tip or copyright notice was waiting. reader_backlog.py --unjudged was empty at the start and the end.
- For Hidde: the reader behind the Molvízar carob (mol_001) answered the "your tree is live" mail. They ask whether there is a formula for girth or age, and they are weighing the ambassador role but think it should go to somebody Spanish. That is not a yes, so no badge was given and no no was recorded. Feedback 3283 is closed `needs_hidde`, and a suggested reply is in drafts/reply-reader-3283-2026-12-29.md. They have no measurement yet, so the page does not change.
- The 12 leads in data/leads/_sightings.json that show `lead` with no hold are all `mine` (our own account's photographs from Japan and Amersfoort, never auto-published), so none of them is a reader's tree waiting for a verdict.

## 2026-12-29 reader judge: Campo nell'Elba's first tree, a cypress grown into a stone wall

- **What changed in the product:** Campo nell'Elba, on the island of Elba, is a new place on the map. Its one tree is a reader's: campo-nell-elba/cne_001, "The Cypress in the Wall at Sant'Ilario". It is a Mediterranean cypress in a row behind a dry-stone wall on the hillside above Sant'Ilario in Campo, and its fluted grey trunk has grown out over the wall and pushed through it. The reader's photograph leads; it is seen from the lane. The story says only that and where it stands. No girth, height or age is known. Titles are in eight languages.
- The pin is the reader's own, placed by hand, so it is approximate. OpenStreetMap shows only dirt tracks and footpaths within 400 m of it, while the photograph shows a paved lane, so the pin may be some way off. The page says the pin marks the area, and the reader is asked where it stands by the standard mail after it goes live. I had no aerial imagery to match the wall against.
- Note check on the Dickerson sycamore ("biggest tree in Maryland, I was told") closed `holds`: it is hearsay with no source, so it stays the reader's note. That note is now marked read.
- Nothing else waited: no reports, reader edits, feedback or copyright notices. reader_backlog.py --unjudged was empty at the start and the end.

## 2026-12-29 reader judge: Dickerson's first tree, a sycamore on the Potomac bank

- **What changed in the product:** Dickerson, Maryland, is a new place on the map. Its one tree is a reader's: dickerson/dck_001, "The Sycamore on the Potomac at Dickerson". It is an American sycamore on the river bank in Dickerson Conservation Park (Montgomery Parks), between the Potomac and the C&O Canal towpath. The pin is confirmed from the photograph's own location. OpenStreetMap puts it inside the county park, so it is public ground. The reader's trunk photograph leads, and their look up into the white crown is in the gallery. The river view was left out because it shows no one tree. The story says only where it stands and what a sycamore is. No girth, height or age is known. Titles are in eight languages.
- This is the tree the earlier run left waiting (tip:3281, data/leads/leesburg.json) because its photographs were still uploading. They arrived, twice: sighting 4a532134 is the same send, with the same three photographs and fix, and is filed as a duplicate of dck_001. The upload was slow, not lost, so there is no bug.
- The reader's note says they were told it is the biggest tree in Maryland. We have no source, so it stays their note and is not in our story.
- Nothing else waited: no reports, note checks, reader edits, new notes or copyright notices. reader_backlog.py --unjudged was empty at the start and the end. The congratulation mail goes by itself after the deploy.

## 2026-12-29 session: the iPhone no longer downloads the whole catalogue at every start

- **Every cold launch fetched all trees, walks, species and browse files again (3.6 MB over the line, 16 MB unpacked), even when nothing had changed.** Measured on the simulator: 3.6 MB received per launch before, 10 KB after. iOS calls a launch "active" too, so the check meant for coming back to the app ran before the saved copy had been read, had no version to compare, and took everything. Seen in the simulator: two launches in a row on the live version, both files rewritten both times.
- **Fixed in CatalogueStore:** a refresh waits for the saved copy first. Both checks stay, at launch and on coming back (Hidde, 2026-10-21). In the simulator an unchanged version leaves the files alone and an outdated copy is replaced within seconds.
- It also closes a second fault from the same order: the saved copy could finish reading after the new one had arrived and put the old trees back on screen until the next check.
- CatalogueRefreshTests: three tests, red before the fix, green after. All unit tests green on iOS 18.6 and 26.5.
- Android read, not changed: it reads the saved copy before it asks, and skips the first return.
- Goes out with iPhone 1.1.1 (Hidde: "Ja, erbij"); nothing was archived or uploaded.

## 2026-12-29 session with Hidde: the night's release check grows with the app

- Nothing changed for readers. Asked whether the test chain keeps up while the app changes, the answer was no: five iPhone tests and one Android test were in no check, and pages such as Activity, somebody's profile and Find people were in no button test.
- **From now on** (scripts/release_coverage.py, both phones): a new test joins the check by itself, and a push that adds a page or a named button without a test, or without a written reason, is refused. What was untested stands on a list that may only shrink: 215 named controls on the iPhone, 171 on Android.
- **New tests**: the banner for a tree nearby, cropping the profile photograph, people you may know (iPhone), following back in Activity (iPhone). ButtonWalk has six more pages on each phone.
- **Found on the way**: the Follow back button in Activity had lost its own name to the row around it, so no test could find it. Fixed on the iPhone.
- **Found in the Android walks**: a newer version, or a language somebody chose for the app, left on the emulator stopped or failed them. They now install over the one and reset the other.
- **What it cannot see**: a button that keeps its name and does something new. The night lists the app changes since the last good check, those without a test first, and judges them by reading.

## 2026-12-29 reader judge: one app tree waits for its photograph, one note read

- No product change. An app tree came in at 16:08 UTC (row 3281, the point taken from the photograph, across the Potomac from Leesburg on the Maryland side), with a line that the sender was told it is the biggest tree in Maryland. Its sighting and photograph were still not on the server 25 minutes later, so it was not judged blind: filed as a lead in data/leads/leesburg.json (verdict `lead` on tip:3281) and judged from the photograph when the intake brings it in, as row 3151 was. If it has not arrived by tomorrow, the upload is a bug to look at.
- One new note, under the Carob of Camino del Arco (Molvízar), about its local name and uses: nothing to hide or fix, marked read.
- Nothing else waiting: no photographs in the queue, no reports, note checks, edits, copyright notices, mailed photos or feedback. reader_backlog.py --unjudged is empty at the start and the end.

## 2026-12-29 session: Android build 21 takes the place of 20

- **Build 20 was fully green and is not sent.** Hidde asked whether to wait; three things of today were not in it: a tree refused for a long age goes again cut to size, Activity shows each new tree of yours, and adding a tree says it is saved. Build 21 is build 20 plus main of this afternoon. He puts Android before the iPhone tonight if it needs the night.
- **Two online checks were red on main since this morning's "Saved in your trees" line**, both about that one line. Android was held against an iPhone measurement of 24 December (15.7 high, now 38, Android 36.5): the own tree page is measured again. On the iPhone nothing was wrong either: the alignment check (appfit) read the place where the wrapped sentence ends as a margin missed by 8 points. It knew that for plain text and now for words beside an icon, with a test that a real near miss is still caught.
- **French on Android said "tu" in 35 texts and "vous" in the rest**; the iPhone says "vous" everywhere. Android has the iPhone's words now, and qa refuses a "tu". Seen on the new screens' photographs in French, Japanese and Korean, which otherwise read right.
- Still open: the iPhone's translations were read again and Android's wording lags in about 50 to 100 texts per language (Nadel for Markierung, épingle for repère). Style, not faults; not in 21.
- Still open, Android: a tree page says "No photograph yet" while its photograph is still loading (TreeDetail.kt HeroFallback); the iPhone shows only the mark then (TreeDetail.swift, "the mark alone, never"). For the build after 21.

## 2026-12-29 session: Android build 20 takes the place of 19, Korean on Google Play

- **Android build 20 = build 19 plus place names in the reader's language.** Hidde wants them in before the press mails to France, Japan and Korea. Build 19 was fully green but is not sent. The release walk of 20 passed on the emulator, and Discover, a tree page and the feed were looked at in French, Japanese and Korean (Londres, ロンドン, 런던). The full online run is 52479290385. Nothing of the app is sent to Google yet.
- **The Korean store text went to Google Play for review** (Hidde: "Ja, zet erop"). The other nine languages were compared with drafts/play-store-listing.md and are the same, word for word. The store pictures are English in every language.
- **The iPhone gets the names in 1.1.1 too** (Hidde: rather everything in, then one release). Branch place-names-apps is merged, so the check of last night no longer covers what goes out; a new one is needed.
- **The feed printed trees' English titles on both phones** while Discover had them translated: the server sends a post's English title. Both feeds now take the reader's own title from the catalogue (`postTitle`), with a test on each phone, and qa refuses the old line.
- **Every other spot was walked for English** (Hidde: "zijn er nog andere vertaal plekken die we over het hoofd hebben gezien"). App texts are complete in all languages on both phones, tree titles too. Fixed on Android: a recent search printed the tree and the species in English, and Japanese times read "2h". 182 everyday species names added in seven languages where phones showed the Latin (data/species-names-hand.json; no native speaker has read them); that is data, so installed apps get it as well.
- Still English, on purpose or open: notifications (`push_langs` is English only, Hidde's choice of 2026-12-21), the story line under a post in the feed's list view, American states, and places we know no other name for.
- **Also in 20 and 1.1.1**: the last app words (Opslaan) and the empty card that showed while the map was still on its way to a searched place (Hidde: "neem mee in nieuwe builds"). The local checks passed on 9f884a62d, the version before that last fix: walk, coming back after Android ended the app, 3,000 random touches.
- **The empty card still flashed on a far search**: Santa Rosa from England read "No trees mapped in Santa Rosa yet" for two seconds and then landed on two trees, because the list counts inside the box asked for and the screen shows more. Until the map has landed nothing is called empty now, on both phones (`EmptyPlace.onTheWay`, tested on each). Found by watching three searches on the emulator. The "Nearest" row there printed an English tree name on Android; fixed.
- **"Signed out after a restart" was our own test account**, not the app: every online check that starts gives it a new password, which ends its other sessions. A second session that only watched fell away at the same moment, and the app stayed in through nine restarts between checks.

## 2026-12-29 session: sixteen registers done, 655 new trees, and the build that held them back

- **On the product after the next deploy: 655 new trees from the sixteen registers we had overlooked**, app first. Latvia 80, Bulgaria 94, Wallonia 42, Provence 66, Hauts-de-Seine 37, Ille-et-Vilaine 28, Haut-Rhin 42, Fribourg 30, Murcia 51, Istria and Croatia 42, Plymouth 15, Ballarat 21, Buenos Aires and Argentina 40, Bogota and Colombia 28, Recife 14, Noumea 25. Each has its own entry below.
- **The site did not build after Buenos Aires landed**, so no deploy could carry them: one pepper tree used Schinus areira where all others use Schinus molle. Put right, with the same slip in Ballarat's gum. Preflight had said 0 problems because it skipped app-only trees; it now counts them as the build does.
- **All those countries are closed again** in findable.py; only Poland stays open.
- **Weak in all sixteen**: nobody has been on the spot, life rests mostly on aerial photographs, and few have a photograph.

## 2026-12-29 session: Istria, 36 old trees, and six more elsewhere in Croatia

- **In the app after the next deploy, no web pages.** 42 new trees: 36 in Istria (34 in nine new places, two more in Pula) and one each in Slatina, Visoko, Nedelišće, Drežnica, Stubičke Toplice and Vrbovsko.
- **The source**: the catalogue of great trees by the institute in Poreč, whose tables are CC BY. The trees are in Table S2, not S1. The names and ages come from its online catalogue, which states no licence, so only facts were taken.
- **Ages**: not one is measured. Where a story gives an age it says it is local tradition. The 2,000 years told for the oak of Rogovići is only questioned in the story.
- **Weak spots**: nobody has been on the spot, and none of the 42 has a photograph. The Istrian trees were measured in autumn 2022 and stood in the catalogue in May 2026. Three Istrian pins are approximate (Banki, Kosinožići pine, Rogovići) and both yews outside Istria. Access was read from maps and pictures; for the chestnut of Heki, Baredine and Stara Barbariga the owner is unknown and `access` says so. The plane of Nedelišće has its age from a search summary only.
- **Also changed**: the hackberry of Medulin and the olive of Brijuni now carry their girths, and Pula's text no longer says there is no tree in Pula itself.
- **Not looked at fully**: free photographs. Wikimedia refused most of the lookups, so that search still has to be done.
- Left lying, with the reason: data/leads/_istria-register.json (35). Dedek, the oak of Maksimir in Zagreb, is on hold: it is reported fallen in May 2026.

## 2026-12-29 session: New Caledonia, our first 25 trees there

- **In the app after the next deploy, no web pages.** 22 trees in Nouméa, picked from the 144 in the city's town plan, and three outside it: the Grand Kaori of about 1,000 years in the Rivière Bleue park (Yaté), the banyan that holds a prison wall in Prony, and the cathedral banyan of Farino.
- **How they were chosen**: the city's own atlas has photographs and a map for each tree; all 144 were looked at. Eight of the 22 are figs, because the great trees of Nouméa are banyans. Pairs count as one.
- **Pins**: 16 confirmed and 9 approximate. The Farino pin was read off the park's map, good to about 100 metres.
- **No photographs.** The city's are under copyright and no open one could be shown to be the right tree. An open picture of a hollow fig on the Farino trail is noted in data/leads/noumea.json.
- **Held back**: the two flamboyants on the bend at Nouville, because no crown shows at their point from the air. 13 other leads with the reason in the same file.
- **Weak spots**: the register gives no girths and hardly any ages. The harbour banyan's story comes from a city booklet that names the street, not the register number; its photograph matches.

## 2026-12-29 session: Plymouth in England, 15 new trees in the app

- **In the app after the next deploy, no web pages.** Plymouth is new on the map with 15 trees: 14 from the city's survey of 153 ancient trees (Open Government Licence) and the cypress beside the Belvedere on the Hoe.
- **The best**: the oak at Saltram that carried the treehouse in Sense and Sensibility, the twisted sweet chestnut in the same garden, and the Copleston Oak in Tamerton Foliot, tied to a murder.
- **Two have a photograph**, both from iNaturalist (CC BY 4.0) and looked at.
- **Sign of life**: the survey is from 2010 to 2013. Eight have a dated photograph, visit or article from 2023 to 2026. Of the Widey Oak there is a photograph of 2026 that is most likely the same trunk, not proven. For six there is only a crown standing on satellite pictures of 2024: the Turkey oak, the seven-metre oak, the Lucombe oak of Manadon, the Tamerton plane, Ham Green and Littlewood Close.
- **The survey is wrong in places**: its points in Saltram's garden are about 250 metres off, so those pins come from photographs with GPS. It gives a Lucombe oak 390 years, older than the kind itself.
- **Two pins are on the path**, because the oak stands in a grazed field: ply_006 and ply_007.
- **Left out**, with the reason per tree in data/leads/plymouth.json. The best is a hollow Lucombe oak of 6.15 metres in Widey Woods without a recent sign of life. Two seem to be gone, a cedar and the Monterey pine at Saltram.

## 2026-12-29 session: our first trees in Colombia, 28 of them

- **New in the app: 28 trees in 10 places.** Bogotá 14, Cali 4, Medellín 3, and one each in Palmar, San Marcos, Sonsón, Caracolí, Valledupar, Villa del Rosario and Santa Marta. App first, no web page.
- **The best three**: the ceiba of Palmar, which the town was built around and made natural heritage in November 2026; the Guacarí of San Marcos, a banyan 75 metres wide that a man planted for his wife; and El Nogal in Bogotá, a walnut of more than 200 years that gave a neighbourhood its name.
- **Bogotá comes from the botanical garden's own register** (214 trees, CC BY 4.0, saved in data/registers/bogota-arbolado-patrimonial.json, no dots shown). It has heights and exact points, no girth and no age. More than half are palms, so we chose for height, story and place.
- **One photograph**, the walking fig in Cali. Two more have an open licence and were too poor to use: the redwood of Sonsón (against the light) and the Guacarí (heavily filtered).
- **Least certain**: the Tamarindo Histórico in Villa del Rosario (no recent sign of life beyond newspapers), the Caracolí (pin on the stream it stands by, not on the tree) and which cedar at the Quinta de Bolívar is the one Bolívar is said to have planted. All three are marked for checking.
- **Left out, kept as leads**: the Palo del Ahorcado, the best story in Bogotá, burnt in February 2026 with no sign of life since April; trees inside ministries, clubs and housing blocks; the 420-year-old ceiba of San Fernando in Cali, whose exact place we could not find.

## 2026-12-29 session: Recife and its baobabs, 14 new trees in the north-east of Brazil

- **In the app after the next deploy, no web pages**: ten trees in Recife, two in Ipojuca (near Porto de Galinhas), one in Olinda and one in Cabo de Santo Agostinho. Ten are baobabs.
- **The best**: the baobab for which Recife moved the channel of its river, the Barriguda of Fundão that gave its name to a pharmacy and a football team, and the baobab of Nossa Senhora do Ó, 17 metres round. That last one is the only one with a photograph (CC BY 4.0, looked at).
- **The source**: the city's list of protected trees, free under the ODbL and credited. The portal times out, so this is the file archived in 2024: 49 trees, not 54. The city's list of 2026 has 71 and could not be reached. The points are not shown as dots on the map.
- **Sign of life**: the list still names trees that are gone, among them the sacred gameleira of Pai Adão and the twin kapoks of Parnamirim. So each tree also needed a recent report, a dated photograph or a crown on aerial imagery.
- **Weak spots**: six pins are approximate. The ages come from local accounts and a survey that estimates them. The mango of Rua Neil Armstrong is certain as a tree in that street, less certain as the exact trunk.
- Left out, with the reason: data/leads/recife.json and _famous-brazil.json. The thickest of all, three baobabs grown together at 23 metres round, stands in the yard of a private college.

## 2026-12-29 session: Bulgaria, 94 new trees in the app

- **In the app after the next deploy, no web pages.** Bulgaria goes from 11 to 105 trees, in 78 new places and Sofia. They come from the state register of ancient trees: 28 kinds, among them planes, oaks, ashes, elms, poplars, pines, two walnuts, a date-plum in a monastery and the three sequoias of Yuchbunar.
- **The best three:** the plane on the square of Dzhigurovo (14.5 metres round on the register), the Tsar's Oak of Tulovo (8.6 metres), and the plane of Zlatolist, with a limb that rests on the ground.
- **Sign of life:** read on the register (trees struck off are left out) and looked up on aerial photographs. The register alone is no proof: two oaks at Nasalevtsi burnt in July 2025 and Wikidata still has them as standing.
- **Weak spots:** where trees stand close together the pin is approximate, and says so. Ages are the register's estimates. 78 of the 94 have no photograph. Nobody of ours has stood at any of them.
- **The famous plane of Belashtitsa (13.7 metres) is not in.** The state struck it off on 30 September 2026 and we found no reason. Its neighbour is in.
- Left lying, with the reason: data/leads/_bulgaria-register.json (124, of which about 80 are ready to look at for a second run).

## 2026-12-29 reader judge: the Painswick yews have their first photograph

- **Live**: a reader's photograph of the path between the clipped yews of St Mary's, Painswick (pns_001), now the page's lead; the page had none. The photo check called it blurred (13 against 14), but at full size the yews, roof tiles and window are sharp and only the near yew is soft, on purpose, so it passed with `--allow blurry`. The reader was mailed yesterday about another photo, so this one waits in their weekly bundle. No pin moved: the coordinate was our own pin.
- **Held**: one more "Demo" upload from our own UI-test account for the Totteridge Yew (a Japanese camphor, sent from Amsterdam), `wrong_tree`, no mail.
- Nothing else waited: no copyright notices, reports, note checks, new notes, edits, feedback, tips or mailed photos. The 12 open leads in _sightings.json are all our own account's (`mine`) and stay leads. `reader_backlog.py --unjudged` empty at start and end.

## 2026-12-29 session: the Haut-Rhin in Alsace, 42 new trees in the app

- **In the app after the next deploy, no web pages.** 42 trees in nine places, all new on the map: Colmar, Ribeauvillé, Kaysersberg, Munster, Guebwiller, Thann, Mulhouse, Altkirch and Ferrette. 40 come from the department's own survey of 137 remarkable trees, two (the tall sequoia of Ribeauvillé and the poplar of Thann) from other sources.
- **The three best:** the lime of Bergheim, which the town says it planted in 1313; the sequoia in the forest of Ribeauvillé, planted for the birth of Napoleon III's son and 58.1 metres high in 2013; the Tafelbaum of Stetten, the oak the villagers came to fell and left standing.
- **Sign of life**: about 100 register points were looked at on the French aerial photograph, which carries no date here. 21 pins say approximate, mostly in closed forest where one crown cannot be told from the next. For those the photograph shows forest, not the tree itself, and the survey is from 2006 to 2011.
- **None has a photograph.** The two free ones we found carry an older licence we do not use.
- **Weak spots**: nobody has been on the spot. The department's fact sheets are offline, so sizes are missing for a few trees. The age of 1313 at Bergheim is the town's word. The survey's 200 years for the sequoia of Orbey cannot be right and is left out.
- Left lying, with the reason: data/leads/_haut-rhin-register.json.

## 2026-12-29 session with Hidde: the Feed's photographs come back after a failed load, and a phone fetches a quarter of the bytes

- **Website**: Hidde's phone showed question marks for four Feed photographs at 15:58. All four files were there and loaded minutes later, so the load itself had failed; why is not known. The page never asked again. Now a feed photograph that fails is asked for again after 1, 4 and 12 seconds, and when the phone is back online or the page back in view, with no broken-image mark meanwhile. The home row does the same.
- **Lighter**: the Feed's grid now uses the 400 pixel copy on a phone, which existed and was used on the home page only: 1.3 MB for the first 24 photographs, was 5.3 MB. One by one keeps 800, and only the first two load before you scroll.
- **The 3,000 pixel copies (Hidde's question)** were not the cause: nothing on the website, iPhone or Android reads them. They are written after the normal photograph and deleted with it. What they do cost is the sender's upload. The apps send them over wifi only; the website cannot see mobile data in Safari on an iPhone, so there the large copy also goes over 4G.
- Test: walk_feed_photos() in pagecheck.py refuses every feed picture once; it fails on the site as it was and passes with the fix.

## 2026-12-29 session: Rennes and around, 28 new trees in the app

- **In the app after the next deploy, no web pages.** 28 trees in 6 places in Ille-et-Vilaine, Brittany, all new on the map: Rennes and its ring (16), Liffré (4), Les Iffs (3), Paimpont (2), Pléchâtel (2) and Amanlis (1). Twenty species, from oaks and yews to a cork oak and a Turkish hazel.
- **The three best:** the oak of Rocmignon at Amanlis, 7.4 metres round and saved from felling in 1970; the red cedar in Saint-Grégoire with the metal rungs of a lookout post of 1944; the hollow churchyard yew of Saint-Brieuc-des-Iffs, about 7 metres round.
- **Sign of life:** each was looked at on the French aerial photograph, flown here in May 2026, after storm Ciarán. The survey itself is undated and runs from 1993 to about 2020.
- **Not certain:** six pins say approximate. The ages are estimates by the surveyors, not counts. The holly of Milon, 7 metres round, may be several stems. The rungs at Saint-Grégoire and the rescue at Amanlis rest on the survey alone. The Japanese and Korean names were not read by native speakers.
- **One photograph**, the Chêne des Hindrés (CC BY-SA 4.0, looked at). Free photographs of the others were only partly searched, because Wikimedia Commons refused further requests.
- **Three are seen from the road or path only**, and their pins stand on the viewing place: the redwood of Saint-Aubin-d'Aubigné, the pear of La Tréhonais, the holm oak by the Parc des Tanneurs.
- **Left out:** 16 with reasons in data/leads/_ille-et-vilaine-register.json. Among them the oak grown against the chapel of Tertre Alix (no known public path) and the yew with an oak and a holly in its trunk at La Chapelle-Bouëxic (not checked since 1993).
- **The register:** 207 trees, 26 used. Most of the rest are in private gardens or of ordinary size. It is ODbL, so we take facts only, show no dots and credit it on the sources page.
- No press work, no mails. About 400k tokens, an estimate.

## 2026-12-29 session: Hauts-de-Seine, 37 new trees beside Paris in the app

- **In the app after the next deploy, no web pages.** From the department's open register of 1,127 trees: 37 in 20 towns, 19 of them new on the map (Sceaux, Meudon, Clamart, Rueil-Malmaison, Marnes-la-Coquette, Saint-Cloud, Sèvres, Suresnes, Boulogne-Billancourt, Garches, Issy, Asnières, Puteaux, Nanterre, Fontenay-aux-Roses, Châtillon, Le Plessis-Robinson, Vanves, Antony). Châtenay-Malabry goes from 3 to 11.
- **The best**: Joséphine's Cedar of Marengo at Malmaison, the plane of Villeneuve-l'Étang with a crown 45 metres wide, and the Chêne des Missions in its ring of fake standing stones.
- **Sign of life**: a crown at the point on the government's aerial photograph of August 2024. The register itself was measured in 2013 and 2014. Trees with no crown there were left out.
- **Weak spots**: 14 pins are approximate, most in closed woodland. Four trees are named by genus only or against the register (cma_010 is a cedar of Lebanon by the museum, an Atlas cedar by the register). The Sèvres empress tree looks smaller from above than in 2013.
- **Photographs**: one, the bamboo-leaved oak (CC BY-SA 4.0, looked at). The register has 639 more. Its licence covers them, but our own list of allowed licences does not name it, so none are used until Hidde says yes.
- Left lying, with the reason: data/leads/_hauts-de-seine-register.json.
## 2026-12-29 session: the Reykjavik whitebeam is the city's oldest tree, not the country's

- **Corrected on the page and in the app:** we called the whitebeam of 1884 (rey_001) the oldest planted tree in Iceland, in nine places. The rowans in the farm garden of Skriða in Hörgárdalur were planted around 1825 and still stand (Bændablaðið, on Iceland's old gardens). The whitebeam keeps "the oldest tree in Reykjavik". Found by the Iceland run this morning.

## 2026-12-29 session with Hidde: the Mac's disk was full again, because every worktree held its own 2 GB of photographs

- Nothing changed for readers. 8 GB was free, with 41 worktrees each holding the same photographs. They now share that space with the main folder (`scripts/share_photos.py`), which gave back about 40 GB in two rounds without deleting anything. No photograph changed in any of the 19 worktrees of the first round.
- The automatic cleanup now does this itself, every night and every two hours when less than 40 GB is free. A worktree used in the last half hour waits for the next round. Test: `scripts/test_share_photos.py`.

## 2026-12-29 session: the region of Murcia in Spain, 51 old trees

- **In the app after the next deploy, no web pages.** 51 trees: 49 in 13 new places (Moratalla, Caravaca de la Cruz, Murcia, the Ricote Valley, Lorca, Sierra Espuña, Cieza, Mula, Calasparra, Cartagena, Cehegín, Jumilla, Abanilla) and two more in Águilas. 50 come from the list of monumental trees in the region's own tree law (Ley 14/2016), one from other sources, the fig of Plaza Santo Domingo.
- **The best**: the Olivera Gorda in Ricote, where the donkeys could not move Saint Sebastian; the Fat Plane of Avilés, 33 metres tall in a dry streambed; the Pine of the Eagles near Mula, the thickest Aleppo pine in the law, alone among the almonds.
- **Sign of life**: about 105 trees were looked at on aerial photographs. For the 50 law trees that went in, those photographs are from June or July 2025. At least a dozen others turned out to be dead or gone and were left out.
- **Weak spots**: the update of the list from June 2020 was not read, because the official site asks for a bot check and we do not pass those. A tree the region removed then can still be among ours. Nobody has been on the spot. The law has no access field, so access was read from maps and aerial photographs. The fig of Santo Domingo has no news after 2017. Ten pins are approximate. No tree has a photograph. The girths are the law's and at least ten years old.
- Left out, with the reason: data/leads/_murcia-register.json. The best of them is the wild olive of Ríos in Abarán, which has no exact pin. About 220 rows of the law were never judged; all 324 are in data/registers/murcia-ley-14-2016.json.

## 2026-12-29 reader judge: nothing waiting, one thank-you for Hidde

- Nothing changed on the site. No reader's tree, photograph, report, note check, edit or new note was waiting; reader_backlog.py names none, at the start and at the end.
- The reader of the Petaluma pepper tree wrote back to say thank you (feedback 3277). Filed `needs_hidde` for him to read; it asks nothing, so no reply was drafted.
- The 12 leads in data/leads/_sightings.json still at `lead` are all our own account's photographs (`mine`), which are never auto-published, so no reader is waiting on them.

## 2026-12-29 session: Buenos Aires from 5 to 41 trees, and four famous trees elsewhere in Argentina

- **In the app after the next deploy, no web pages**: 36 new trees in Buenos Aires, plus the Algarrobo Abuelo in Merlo, the algarrobos of Ischilín and Purmamarca and the Alerce Abuelo in Los Alerces. Four have a photograph (the figs of San Martín de Tours and of the National Library, the ombú of Plaza Roma, the Algarrobo Abuelo).
- The city's list names only the square. The exact place came from its count of park trees. Seven of the 40 are marked approximate, and each story says so.
- **The Esterculia of Plaza Lavalle** had its pin 255 m off and an outdated species. Both are corrected.
- Not published because they are gone: the Collectors' ombú (felled in 2018, still on the city's list), the second fig of Plaza Dante and the 400-year-old olive of Aimogasta.
- Left out, with the reason per tree: data/leads/buenosaires.json and _famous-argentina.json. The large photograph copies still have to be made by photos.yml.

## 2026-12-29 session: Latvia, 80 new trees in the app

- **In the app after the next deploy, no web pages.** Latvia goes from 9 trees to 89: 77 in 31 new places and 3 more in Riga. From the national register of protected trees (CC0). The best: the Senči Oak of Kaive (10.5 metres round, the thickest tree in the Baltic states), Rieteklis's Juniper near Valmiera and Glück's Oaks in Alūksne (1685 and 1689).
- **Sign of life**: the live register marks dead, fallen and cancelled trees, and none of the 80 is one of those. For all 80 the crown was looked at on an aerial photograph. Seven of those are from 2017 to 2019, two carry no date here (the Staiši Oak and the Fairytale Oak of Blome), the rest are from 2020 to 2025.
- **Eight have a photograph**, all CC BY-SA 4.0 and looked at. The rest have none.
- **Weak spots**: nobody has been on the spot. The register has no owner field, so access was read from roads, paths and tourist sites. 23 say in `access` that you see them from the road. Many have little story beyond their size.
- **Not used**: daba.dziedava.lv, the Latvian great-tree database, has its own terms. We took nothing from it, and only left out trees it records as fallen.
- Left lying, with the reason: data/leads/_latvia-register.json. The register still holds some 540 other trees of six metres or more.

## 2026-12-29 session: 53 trees from the Czech national register go to the app

- **New in the app: 53 trees in 47 Czech places**, 45 of the places new, Czechia from 71 to 124 trees. Hidde was told of the list and said "en publiceer ze". Names in eight languages. App first: no web page until a reader adds something.
- **Chosen from** the 4,279 usable rows of the register: the thickest of each species, 130 looked at. 10 oaks, 18 limes and 25 others, among them the thickest oak, maple, plane, spruce, alder and giant sequoia of the country.
- **The three best:** Žižka's Oak in Náměšť, 10.3 metres round under a shingled roof; the lime of Praskolesy with a bell inside; the Snake Queen of Dolní Moravice.
- **Alive:** every one shows a crown at its point on the state aerial photographs of 2024 or 2025. Weakest: the Třebovice ash, the Pacov hornbeam, the second oak of Nové Hrady, the sycamore of Babí, the beech of Děčín and the Kroměříž tulip tree. Their pages say so.
- **Not checked:** opening hours at Děčín Castle, Kroměříž, Teplá abbey and Mendel's abbey; each says so under access. 16 pins are approximate. The titles were not read by native speakers.
- **Photographs:** 34 of the 53, from Wikimedia, all looked at.
- **Fell off:** 77 of the 130, of which 28 have their reason in data/leads/_famous-czech-republic.json. The famous yew of Vilémovice is one: private land.
- The Jáchymov and Brno texts changed, because trees joined there. About 520k tokens by estimate, inside the 600k.

## 2026-12-29 reader judge: one more Demo test upload turned away, nothing from readers

- **No product change.** The only queued photograph (22467d6a, sent for the Totteridge Yew lon_001) was one more "Demo" upload from our own UI-test account. It came from the test phone's Amsterdam point, 358 km from the tree, and showed the same Japanese shrine camphor picture as before. Rejected `wrong_subject` through sightings_publish.py. Nothing went up and no mail went out.
- **For Hidde:** our app tests still send uploads to the live database, also after the iPhone fix. data/code-audit.json still has no BUG row for it.
- No copyright notices, reports, note checks, readers' edits, new notes, feedback, tips or readers' words were waiting. The 12 leads in _sightings.json with no hold are all our own (`mine`), so this run did not judge them. reader_backlog --unjudged was empty at the start and at the end.

## 2026-12-29 session: 28 more old trees in South Korea, picked from the national register

- **What changed in the product:** South Korea goes from 67 to 95 mapped trees, and from 28 to 45 places. New on the map: Sejong, Cheongju, Cheonan, Goesan, Buyeo, Dangjin, Gimje, Jinan, Gurye, Hwasun, Yecheon, Uiryeong, Namhae, Hapcheon, Geochang, Gangneung, Seongju. A second or third tree in Geumsan, Gangjin, Gochang, Hamyang, Yeongwol and Cheongdo. App and map first, no web pages.
- **The three best:** the pine Seoksongnyeong in Yecheon, which owns land and pays tax; the ginkgo of Yogwang-ri in Geumsan, 13.2 metres round; the ginkgo of Byeongyeong that Hendrick Hamel probably knew.
- **Photographs:** 27 of the 28, all from the Korea Heritage Service (KOGL Type 1, code A), each one looked at. The Apgaksu ginkgo in Cheongju has none: the only free picture was taken at night.
- **The thin big cities did not grow.** The register holds no usable trees left inside Daegu, Daejeon, Gwangju, Ulsan or Suwon. New ones stand near them: Sejong and Cheongju by Daejeon, Hwasun by Gwangju, Seongju and Cheongdo by Daegu.
- **Left out:** ten trees, with the reason in data/leads/_famous-south-korea.json. Among them the 800-year nutmeg-yew of Bijarim on Jeju (no exact pin), the Haje hackberry in Gunsan (no pin, beside an air base) and the Haksaru zelkova in Hamyang (school yard).
- **Not certain:** the Hapcheon pine was last in the news in February 2023, the Hamel ginkgo in August 2024. Five pins are approximate. Many of the heritage service's photographs carry no date and look old. The Japanese and Korean titles were not read by native speakers.
- **The register:** about 190 tree entries are left, some 105 of them single trees or small groups. Our guess is that 60 to 80 would suit.
- My first push of the claim dropped Norway's claim from data/in-flight.json for a minute or so; put back in the next commit.
- South Korea is closed again in findable.py. No press work, no mails. It cost about 350k tokens, over the 300k planned.

## 2026-12-29 session: Provence and the southern Alps, 66 new trees in the app

- **In the app after the next deploy, no web pages.** 66 trees in 20 places, all new on the map: 29 in the Hautes-Alpes (Gap, Guillestre, Briançon, Veynes, Orpierre, Saint-Firmin, La Grave), 18 in the Vaucluse, 12 in the Alpes-de-Haute-Provence, 5 in the Alpes-Maritimes and 2 in the Bouches-du-Rhône. Every kind Hidde's list asked for: planes, oaks, larches, chestnuts, one olive.
- **Sign of life**: each was looked at on the French aerial photograph, some on a street photograph as well. 31 pins say approximate, mostly in mountain woods where one crown cannot be told from the next. The register itself is from 2003 to 2012.
- **The register covers half the region.** It has the departments 04, 05 and 84 and little else, so the famous ones on the coast (the olive of Roquebrune, the elm of Gorbio, the ash of Vence, the plane of Lamanon, the pine of Miramas) come from their own sources. Nothing in the Var could be verified.
- **Two have a photograph** (Roquebrune, Lamanon), both public domain and looked at.
- **Held back**: the magnolia of 1780 at Brantes (visits by appointment only) and the cedar in the courtyard at Buoux (one has to ask), with 31 others and their reasons in data/leads/_provence-register.json.
- **Weak spots**: the juniper of Saint-Crépin broke in 2017 and what stands is a hiker's report; whether the black locust still lives in the plane of Cadenet is not checked.
## 2026-12-29 reader judge: a carob above Lobres, and first photographs for a Hong Kong banyan and a Rome cork oak

- **New tree and place**: the Carob of Camino del Arco (molvizar/mol_001), a big old carob whose twisted trunk grows against a small whitewashed building above Lobres, Molvízar, on Granada's Costa Tropical. Pinned on the photograph's GPS fix, all three of the reader's photographs on the page, access "seen from the track". No register or article found for it.
- **First photographs**: the Roadside Banyan of Garden Road (hkg_016, taken through a vehicle window, sharp enough) and the Cork Oak of the Orangery (rom_004). Both trees had none.
- No copyright notices, reports, note checks, readers' edits, new notes or feedback were waiting. reader_backlog --unjudged empty at start and end.

## 2026-12-29 session: 30 trees from the canton of Fribourg are in the app

- **In the app after the next deploy, no web pages.** 30 trees in 18 places, all new places, out of the canton's list of 60 spectacular trees. Among them a silver fir 7.5 metres round that lost its tops to the storm Lothar, a lone yew with a bench under it, a tree that is half beech and half rowan, and an ash that once carried a goods lift.
- **The canton's fact sheets are good**: every tree has a name, a size and usually a story, and all 60 were read. The texts and photographs are the canton's own and are not used.
- **Five were left out because they look dead or doubtful** on the 2023 aerial photograph, the 44 metre oak of the Galm forest first of all.
- **Pins**: 19 stand on the tree's own crown, 11 say approximate, mostly in dense wood. The elm at Treyvaux stands in a private farmyard, so its pin is on the public lane.
- **Weak spots**: the newest sign of life is the aerial of 2023, and for the trees in dense wood that shows living forest, not the one tree. None has a photograph.
- Left over, with reasons: 32 leads in data/leads/_fribourg-register.json.

## 2026-12-29 session: 33 Swedish trees in the app, out of the county registers

- **33 new trees in Sweden, 51 to 84**, app first (Hidde, on the list: "Zet ze live"). None has a photograph yet, so none has a web page. Built with scripts/build_sweden_register_2026_12_29.py.
- **Funnel**: 207,130 measured trees over two metres round in seven counties, 1,889 healthy and in the thickest 1% of their species, 73 looked at from the air and on the map, 24 kept at first, the rest to data/leads/sweden-register-dec29.json with the reason.
- **What made it cheap**: Sweden's list of natural monuments joined to the county measurements. 18 of the 24 come from it. OPEN_DATA_SURVEY.md, "Sweden, second route".
- **Nine more after Hidde's question**: big trees in dense wood, first dropped because no aerial shows the trunk. A good location is enough is now a rule with a check (DECISIONS.md), so 33 went in and 40 stay leads.
- **Weak spot**: signs of life. 8 of 33 have one from 2016 or later; the rest rest on an undated aerial photograph and an older visit. Photographs were not looked for (Wikimedia refused).
- About 300k tokens, some 9k per tree.

## 2026-12-29 session: 14 more trees in Ballarat, the leads finished

- **In the app after the next deploy, no web pages.** Hidde asked for the 16 trees left over this afternoon. Ballarat goes from 17 to 31. The best: two elms grafted into one where couples marry (the Wedding Elm), the Exeter elm the city calls arguably the best in Australia, and the old red gums around Lake Burrumbeet.
- **Two are not in.** The Sitka spruce is gone: a crown in 2020, bare gravel in 2022, and off the gardens' own list. The sequoia avenue is an avenue, not a tree.
- **What settled it**: the gardens keep a public plant list with a date (ballarat.gardenexplorer.org, updated July 2026). The Exeter elm was grey from the air only because it leafs out late.
- **Put right**: the notes of eleven trees from this afternoon called their aerial photograph December 2024; it is October 2022, and March 2025 for three more. All of them are from after the storm of October 2021, so no verdict changes.
- **Weak spots**: the Wedding Elm and the red gums have an approximate pin. Five rest on the city's register alone (Turner Court, Dover Street, Lexton Street, Lakeside, Lake Burrumbeet). No photographs.

## 2026-12-29 session: Ballarat and Learmonth in Australia, 21 new trees in the app

- **In the app after the next deploy, no web pages.** Two new places: Ballarat with 17 trees (Buninyong and Mount Helen included) and Learmonth with 4. Out of the city's register of 150 rows. The best: the Corroboree Tree that a street in Buninyong goes around, the elm W. G. Grace is said to have planted in 1874, and the oak in Buninyong that was saved with bark grafts after somebody cut it all the way around.
- **Sign of life**: an aerial photograph from after the storm for nearly all (October 2022 to March 2025). The register still lists trees that a storm felled in October 2021; the great cottonwood by the fernery was one, and it is not in.
- **One has a photograph** (the blue gum of Scott Parade, public domain, looked at).
- **Weak spots**: two pins are approximate (the royal firs, the split carob). Nine trees rest on the register alone. The firs have no sign of life after the 2021 storm except dark crowns from the air.
- **Held back** with the reason: 16 leads in data/leads/ballarat.json, first the Exeter elm, which looks grey from the air.

## 2026-12-29 session: Christchurch, Lyttelton, Akaroa and Hong Kong, 27 new trees in the app

- **In the app after the next deploy, no web pages**: Christchurch 12 to 22 trees, Lyttelton new with 6, Akaroa 2 to 7, Hong Kong 23 to 29. Hidde saw the list first and said all 27. Among them the oak from Gallipoli, the 52 metre mountain ash of Orton Bradley Park, the rātā that came in a matchbox and the hollow tree of Lai Chi Wo.
- Four have a photograph. Weakest signs of life: the St Cuthbert's oak (2015) and Reuben's swings (2021), both with a full crown on the aerial image.
- Left out, with the reason per tree: data/leads/christchurch.json and hong-kong.json.

## 2026-12-29 session: the reminder about readers' trees under answers that had nothing to do with it

- Hidde: "de reprompted hook aan het einde is volgens mij een dikke error". It was, twice over. The check (scripts/hooks/verdict_stop.py) took a search through a script for having shown him the trees, and took the summary of a long conversation for a message of his, so it asked about three trees again.
- Now only a script that really ran counts, and only what he typed himself. Tests in scripts/hooks/test_verdict_stop.py; 2 of the last 25 sessions would have been held for nothing.

## 2026-12-29 reader judge: three photographs up, the Rome planes' pin was 270 m off

- **The Twin Planes of the Eleven Fountains (Rome)**: a reader's winter photograph of both planes on the staircase now leads; the Commons view of the steps moved to the gallery. Its position put it 238 m from our "confirmed" pin. OpenStreetMap's node for the Fontana degli Undici Zampilli showed our pin was the wrong one: it stood near the garden entrance. The pin is now on the staircase between the two trees.
- **The Southover Grange Mulberry (Lewes)**: two photographs from one reader (the whole tree, turned upright first, and its trunk close up) are in the gallery. The reader's rainbow photograph stays the lead. The pin moved 34 m to the photographs' position and stays approximate, because the sighting does not say what kind of fix it is. Pin report 1000253, a hand move of 15 m, got the standard thank-you.
- The blind look could not match the trunks in any of the three, and nothing about their place speaks against them, so they went up. Both readers' photo mails wait in the weekly bundle: each got one yesterday or today.
- Nothing else waited: no copyright notices, note checks, reader edits, new notes or feedback. The twelve waiting leads in _sightings.json are our own account's (`mine`) and are left alone. The unjudged list was empty at the start and at the end.

## 2026-12-29 session with Hidde: two more nets so nobody's details become public

- **Nothing changed for a visitor.** Before every push `scripts/publiccheck.py` refuses a person's address or raw account id in any added line or commit message. Every Monday `scripts/outsider.py` (outsider.yml) asks what a stranger can read in the database, the storage, the photographs, the logs and the workflow files; health.py goes red when something is open.
- **First look from outside: clean.** 38 tables, 7 buckets, 148 photographs, 62 logs, 12 workflow files.
- An ambassador without a public profile now stands in data/ambassadors.json as a code. Three old mail scripts with addresses in them are gone; their batches are in the private store.
- **Not certain**: `git pull` in the reader judge's step "Readers' words become their note" sometimes fails on a missing password. It did so before this work and was not looked into.
## 2026-12-29 session: 31 trees from the Spanish and Portuguese registers are in the app

- **New in the app: 16 trees in Castile and León and 15 in Portugal**, on Hidde's "Publish all 31". App first: no web page until a reader adds something. None has a photograph.
- Three register trees turned out not to be there: the Pino Macareno fell in 2019, the chestnut of Soito is dead, and the juniper of Calatañazor has an empty field at its point.
- Weakest part: eleven of the 31 show only a green crown from the air as a sign of life, and the cypress of Silos has no dated sign. Named in data/research/iberia-registers-dec29-notes.md.
- Spain and Portugal stay closed for new searching; placing these did not need them open.

## 2026-12-29 session: 37 Japanese trees go to the app

- **New in the app: 37 trees in 35 Japanese places**, 34 of the places new, with names in eight languages. Miyagi and Tochigi had no tree at all. Hidde saw the list: "Alle 37 erin". No web pages, app first.
- 23 pins fall on the crown in an aerial photograph, 14 are approximate. None has a photograph of ours yet.
- For 7 the proof that the tree still stands is thin, and their pages say so: Seicho-ji, Fuma, Shitabi, Yusuhara, Misaki, Takayama Fudo and Yakusho-ji.
- 11 finalists fell off, mostly for want of recent proof, and are leads in data/leads/_famous-japan.json.
- The ministry's database moved to a new site this month and the old reader is dead. scripts/jp_kyoju_layer.py replaces it.

## 2026-12-29 session with Hidde: the Asian press mails go in the first week of January

- Singapore (9 mails), Hong Kong (3, new) and Taiwan (3, new) go on 5 January, the day the press pause ends, and Korea's 33 on 6, 7 and 8 January. They stood on 1 to 5 February. I had moved them to after Lunar New Year; Hidde wants them out as soon as possible.
- Checked with the sender's own gate: each list goes on its day, no address was mailed before, no dead link.
- Taiwan was to have five to eight: the other English titles publish no editorial address, or refused our fetch.

## 2026-12-29 session: 25 trees picked from Norway's national register

- **New in the app: 25 trees in 16 places**, Norway from 47 to 72. Oslo 3 (now 13), Horten 3, Moss 3, Drammen 3, Skien 2, and one each in Kvam, Leikanger, Stavern, Kristiansand, Risør, Sandefjord, Bjørnafjorden, Gran, Vardø, Ringerike and Holmsbu.
- **The best three**: the Berge Oak in Hardanger, 10.6 metres round with a rowan growing in it; the gallows pine near Hønefoss, which lost its iron collar in the winter of 2026; and the oak of Holmsbu that a colony of painters put on canvas and the village saved.
- **Seven have a photograph** (Oslo 3, Drammen, Stavern, Vardø, Hønefoss). The register's own photographs state no licence. Nothing usable was found for this morning's 17; the search failed for four of them (the Jutul Pine and three in Stavanger).
- **Life checks**: nearly all rest on aerial photographs of 2023 to 2025. Weakest: the Holdhus Alder (last seen 2015, closed wood from above) and the Huvik Oak (bare crown in April 2025). Nobody checked whether the Gannestad park is always open.
- **Left out, 18 kept as leads**: on farms without a view shown (Nes on Jeløy 7.14 m, Rød 7.2 m), probably gone (Slagen church, Arenfeldts vei), or too ordinary. The Veholt oak is dead.
- The register holds 20,571 old trees; about 190 more or less fit what we look for (four metres round, top grade, near a church, park, school or path). Kept in data/research/norway-register-shortlist.json.
- **Live on Hidde's yes** ("Zet ze live"), after he saw the list. The national list (20,808 records, no dots shown) is saved in data/registers/norway-naturbase-large-trees.json.
- App first, no web page. Norway is closed again for our own research.

## 2026-12-29 session: which tree registers really need permission

- **Nothing changed on the product.** Nine registers checked at the source, no tree chosen or published.
- **Four are free after all**, so nobody is asked: Murcia (about 330 trees, printed in the law itself), Haut-Rhin (137, French law lets anyone use what a public body publishes; facts only, never its photographs), Recife (54) and Istria (64).
- **Five need a yes**: Turkey, Peru, Quito, Exmoor and Dartmoor. **One short mail each went out the same afternoon**, signed Ancient Trees, on Hidde's word ("stuur die vijf toestemmingsmails maar"). No register is used before its owner says yes.
- Not read: Quito's own sites and Peru's open data portal, which refuse us.
- Proof and addresses of the sources: OPEN_DATA_SURVEY.md, "Checked twice on 2026-12-29".

## 2026-12-29 session with Hidde: the rights of every photograph checked at its source

- **Two photographs came off, both in Munich** (the Twin Elms, the Fern-leaved Beech's second one). We had written CC BY-SA 4.0 and "Peterf"; Wikimedia says CC BY-SA 3.0, which we do not use, by Rufus46. They had stood there since the first Munich batch in July. The elms have no photograph now, the beech keeps its reader's.
- **What was compared:** every photograph on a tree from Wikimedia, iNaturalist and the Korea Heritage Service, not only the new ones, against the licence its source gives today. Everything added since 15 December agrees. One held photograph that is not shown (nol_001) could not be found again.
- **How it slipped through:** qa reads the licence we wrote down, never the source's own.

## 2026-12-29 session: 33 trees from the Dutch national register are live, app first

- **New: 33 Dutch trees**, 28 of the places new, chosen for a story to tell: the oak through the roof in Breklenkamp, the beech that swallowed a grave in Oude Pekela, the buried oak of Appelscha. No photographs yet. Hidde saw the list first: "ja zet de 33 bomen live".
- **15 of the 33 pins are approximate.** Weakest: Horn and Den Ham were last inspected in 2021, and the opening hours of the courtyard in The Hague come from the register alone. All of it in data/research/netherlands-dec29-notes.md.
- **No mail to the Bomenstichting.** 512 of our 580 Dutch trees already rest on this register, which asks for its name to be mentioned.
- **The register marks its dead trees** in a status number our file never explained. It does now.
## 2026-12-29 session: Wallonia, 42 new trees in the app

- **In the app after the next deploy, no web pages.** 42 trees in 39 places in the Walloon part of Belgium, new on the map, from the region's own register of remarkable trees (CC BY 4.0). Among them the oak of almost eight metres round in the park of Enghien, the Arbre des Quatre Frères in Sivry-Rance, the Tchabotte de Saint-Nicolas in Furnaux and the oak that took over as nail tree in Stambruges.
- **Sign of life:** each site was looked at on the region's aerial photographs of summer 2023 and spring 2026. Nobody has been there for us, and no tree has a photograph yet.
- **Weak spots:** nine pins are approximate (Le Mesnil, Tournai, Warsage, Walk, Oizy, Haut-le-Wastia, Fenffe, Hastière, Stambruges). Many girths are from the 1990s; the text gives the year.
- **Held back at the last look:** the lime of Durbuy, because the only crown at its point is purple. The Oak of the Youth in Sautin has the best story of all but no pin.
- The register's letter P means public ownership, not open to the public: schools and prisons are among them. Its field dictionary could not be fetched.
- Left lying, with the reason: data/leads/_wallonia-register.json (42). Register: data/registers/wallonia-ahrem.json.

## 2026-12-29 session: Piedmont and Geneva, 22 new trees in the app

- **In the app after the next deploy, no web pages** (Hidde saw the list first: "Zet ze live"). 15 trees in 14 places in Piedmont, new on the map: Monteu Roero, Alessandria, Santena, Mergozzo, Stresa (2), Moncenisio, Carcoforo, Pietraporzio, Demonte, Vinadio, Piedimulera, Giaglione, Crodo and Rima. Geneva goes from 21 to 28.
- **Sign of life**: Piedmont approved its list again on 23 July 2026 and marks dying trees on it. All 15 are on it. In Geneva each crown stands on the swisstopo aerial photograph.
- **Five have a photograph** (Santena, Isola Madre, Carcoforo, Cimamulera, Meinier), all CC BY-SA 4.0 and looked at.
- **Weak spots**: six pins in Piedmont are approximate (Monteu Roero, Mergozzo, Bergemolo, Rio Freddo, Crodo, Rima). At Bergemolo two crowns stand 25 m apart and which is the elm is not settled.
- Left lying, with the reason: data/leads/_piedmont-register.json and geneva.json.

## 2026-12-29 reader judge: one reader's edit taken in, nothing else waiting

- **The Oak Avenue of Via Lame (Volta Reno) follows its reader's edited text.** Their note on the page now shows the new words. The story now says the avenue is more than two kilometres long and that a provision of 27 January 1943 first described it as an avenue of centuries-old oaks. It also says today's oaks were planted more than fifty years ago. The heritage line they no longer give is gone, and the age reads "more than 50 years, by a reader's estimate". Their Pending clears after the deploy.
- Nothing else was waiting: no photographs in the queue, no reports, no note checks, no new notes, no feedback, no copyright notices. reader_backlog.py --unjudged was empty at the start and the end.
- The 12 leads in data/leads/_sightings.json that still read `lead` are all from Hidde's own account (`mine`). Those are never published by a run, so they were left as they are.

## 2026-12-29 session: a search for tree registers we had overlooked, worldwide

- **Nothing changed on the product.** Search only; no tree chosen, imported or published.
- **Twelve usable lists we did not have.** The best: Latvia (26,323 trees, free of any condition, 684 of six metres round or more), Bulgaria (2,143 ancient trees, 131 of five metres or more alive with a point), Wallonia (blocked in July, now open: 182 public trees of five metres or more), Provence (2,058, with stories and who owns the ground) and Hauts-de-Seine beside Paris (1,127).
- **One permission away**: Turkey (about 900 trees with age and girth), Peru (228), Murcia (162), Haut-Rhin (137) and others, each with whom to ask. Nobody was written to.
- **Not complete**: 29 countries shared a search with their neighbours, and for about a hundred only the world catalogues were searched. They are named in data/register-scouting.json, row "World search 2026-12-29".
- Detail: OPEN_DATA_SURVEY.md, "The overlooked registers".

## 2026-12-29 session: why some trees from the app never reached us

- **What went wrong, twice, both on the iPhone.** (1) Somebody who writes more than 60 characters at "How old is it?" had the whole tree refused by our database, photographs and all, on every try, and the app said nothing. Reproduced on our test account. (2) The app stopped sending when it was put away right after Save, and went on only when it was next opened.
- **How often:** of 672 trees sent from the app, 41 have no row with us; most of those were deleted by their sender or sent again. Two (submissions 2200 and 2946) are almost certainly refused ones: the phone sent the photographs again this week and the tree still did not land. For the ones whose photograph never came either, the data does not say whether it was the second fault or a deletion.
- **Repaired:** a refused tree goes again with the words cut to size, on iPhone and Android, and the iPhone asks for time to finish sending. Reaches people with the next app release.
- **Pasted by Hidde the same day:** supabase/sighting-longer-words.sql (checked on the test account). It raises the limits, so the phones already out there deliver what they still hold when the app is opened, without an update and with every word kept.
- For the judge: "no sighting for this submission" does not mean the sender deleted it.

## 2026-12-29 session: three trees that had been stuck are live

- **New on the map:** the Banyan of Pak Tai Temple in Hong Kong (hkg_023), the Cypresses of Vipolže in Slovenia (vpz_001, the two thickest of the country by the national register) and the Dead Chestnut of Mount Ochi in Greece (kys_001, a standing dead tree). Their photographs lay in our storage while the tree itself was refused.
- **How it was searched:** every sighting (1,767), every submission (1,364) and every file (3,015) laid beside the verdicts. 101 sets of photographs had no tree; 27 had been judged and later deleted by their sender, and most of the others that came with a place are live from a second send.
- **Not published, because their sender may have deleted them:** a giant gum in Tasmania (submission 885) and an old yew in Nichinan, Japan (1364). For Hidde to say.
- The Makata cedar's photographs (1140, 1183) are the same picture from Google Maps, with another person's name on one, so that page stays without.
- The pin of the Greek tree is the reader's own and lies 2 km from the chestnut forest they write about; the page says approximate.

## 2026-12-29 session: Activity shows your new trees, and "like" instead of "give a heart"

- **Found by a reader**: "2 trees you added are on the map" opened Activity, and Activity had no trees in it. With Activity already open the tap looked like it did nothing.
- **In the next app builds and on the website**: Activity has a row per tree, "Your tree X is on the map", with its photograph; a tap opens the tree. Activity refreshes when the app comes back with it open, and a tap no longer puts a second Activity over the first.
- **For apps already installed**: a notification about several trees now opens the first of them instead of a list without trees.
- **"Like" everywhere** (Hidde): "Sanne liked your photo of X", "2 likes", "See who liked it", in every language, on web, iPhone, Android and in the weekly mail. The heart stays as the icon.
- One face in Activity now stands at the same left edge in every row.
- supabase/activity-trees.sql is pasted (Hidde, 2026-12-29: "Success"). Not yet seen with a real account: the tree rows on the website after the deploy.

## 2026-12-29 reader judge: first photographs for the Canterbury baobab plane and the Rome magnolia

- **Two trees that had no photograph now have one, from readers in the app.** The Cathedral Precincts Baobab Plane in Canterbury (cbt_003): the swollen trunk in winter, with the Cathedral's "The Plane Tree" board at its foot. Its approximate pin moved 70 m to the photograph's GPS and is now confirmed. The Magnolia of Via Corsini in Rome (rom_017): the whole evergreen crown over the street. Its confirmed pin stays.
- The Cathedral's board is copied into cbt_003's `verify_notes` and named as a source. It says at least three of the city's seven baobab planes were planted in the early 1800s by William Masters, but not which three, so the story is unchanged.
- **Mails not sent yet**: this session had no mail credentials. The photo-live mail for both readers waits in data/photo-live-mailed.json (the Canterbury reader is also inside the 7-day gap). The next run with credentials sends them. The apps' status was written back to Supabase.
- One new note, on the Petaluma pepper tree ("Heritage Tree"), was read and marked seen. It is the claim the session above already checked against the city's register, so nothing changed.
- The 12 leads in data/leads/_sightings.json marked `lead` with no hold are all `mine` (our own account's photographs), which a run never publishes. They were left as they are.
- The Petaluma tree's titles are now in the app's eight languages.
- Empty: copyright notices, reports, note checks, readers' edits, feedback. reader_backlog `--unjudged` showed 0 at the start and the end.

## 2026-12-29 reader judge: one app tree held, nothing else waiting

- **Nothing changed on the product.** The only item waiting was a "Pedunculate Oak" sent from the app in northern India (dfe89b8c). Both photographs show the inside of a room: a loudspeaker, a bed and a metal trunk, and no tree. Held `wrong_subject`. No mail goes for that reason.
- Empty lists: copyright notices, the photo queue, reports, note checks, readers' edits, new notes, feedback. reader_backlog `--unjudged` showed 0 at the start and the end.

## 2026-12-29 session: the Petaluma pepper tree is live, and the second question to its reader is gone

- **New: The Pepper Tree of Eighth Street, Petaluma** (pmc_001), a reader's tree with a huge burled trunk. It was held as private ground.
- **The pin is an estimate**: the middle of Eighth Street, up to about 400 metres off. The page says so. The street was looked at on Street View and from the air, and the tree was not found. That it shows from the sidewalk is assumed.
- **The mail planned for 30 December is withdrawn** (submission 3238). Hidde: "i just dont want you to repeat questions", and about whether it can be seen from the sidewalk: "obviously a yes than dont ask". Both are in BRIEF_READER_JUDGE.md now.
- The reader calls it a Heritage Tree of the town. The city's register, last updated in 2006, does not list it, so the page does not say it.
## 2026-12-29 session: Slovenia, 23 new trees in the app

- **In the app after the next deploy, no web pages**: Slovenia goes from 5 to 28 trees. Maribor 5 (the Old Vine, over 400 years old; the Betnava plane, 7.85 m round; the Radvanje plane; the oak by the Judgement Tower; the ginkgo on Slomškov trg), Ljubljana from 4 to 7, Ptuj 2, and one each in Bled, Vrba, Portorož, Strane, Predjama, Črna na Koroškem, Radeče, Kočevska Reka, Kostanjevica, Brežice, Orlek, Trdkova and Gorenja Trebuša.
- **Photographs**: 8 of the 23, from Wikimedia, all looked at. Below the half that was asked: Commons has almost nothing usable of the city trees.
- **Two wrong pins put right**: the two planes on Streliška in Ljubljana stood about 250 m from where they are. The official register and OpenStreetMap agree within 3 m.
- **Not reached**: Ljubljana has 7 of about 8. Bohinj, Celje and Piran town have none (Bohinj's great spruces are deep in the forest, Celje's two giant planes stand among farm buildings).
- **Thin**: the planes of Fužine, Ajdovščina, Ptuj and Bled rest on the official register alone, without a size or an age, and no recent proof of life. Napoleon's Oak has its story from a hikers' page only.
- 16 leads with their reason in data/leads/_famous-slovenia.json, and the 391 trees of national importance with coordinates in data/research/slovenia-register-trees.json. Slovenia is closed again in findable.py. No press work, no mails. About 330k tokens, over the 300k planned.

## 2026-12-29 session: photographs for the Singapore trees, from 5 to 13

- **What changed in the product:** eight more trees in Singapore have a photograph, 13 of 34 instead of 5. The asked 17 was not reached: the open sources ran dry. New: the Terap Nasi and the Earpod Tree in Fort Canning, the Mangrove Apples of Chek Jawa, and in the Botanic Gardens the Sausage Tree, the Saga Tree, the West Indian Locust Tree, the Penaga Laut and the Marsh Pulai.
- **How they were matched:** each beside the NParks register's own picture of that tree (looked at, never copied). Most of it came from one visitor's walk of August 2012 on Wikimedia, where every tree has its name in the title and a time; earlier sweeps missed it because those files carry no position. Least certain is the terap: matched on its side stem and on being taken three minutes before the Madras Thorn 55 metres away.
- **Left out:** a tall tree by Corner House (33 m from the Kempas, 32 m from the Chengal Pasir, sign unreadable) and a wall of leaves that is probably the African Butter Tree. Both held in data/photo-queue.json. The Burmese Banyan has only a picture of hanging roots.
- **For Hidde, one possible request:** the National Parks Board has a good picture of all 21 trees still without one, and its terms ask for written consent. One yes would cover them all. Nobody was written to.
- **Still without a photograph, best known first:** the Kapok of Seah Im Road, the Banyan of Tiong Bahru Park, the Burmese Banyan, the Baobab, the Cannon Ball Tree, the Bodhi Tree of Pearl's Hill, the Tamalan of Fort Canning, the Mandela Tree, and 13 more in the Gardens.
- Searched: Wikimedia by position, by category and by species name, and iNaturalist around every pin. Openverse (Flickr) refused us for the day and Wikimedia's text search was too busy, so those two are not exhausted.

## 2026-12-29 session: four British cities, 13 new trees in the app

- **New in the app:** Birmingham from 1 to 6 trees, Leeds from 2 to 4, Liverpool from 4 to 8, Manchester from 5 to 7. Titles are in eight languages. They are app first, so no web page.
- **The three best:** the sweet chestnut of Elmdon Park next to Birmingham (dated to 1518 from its growth rings), the hollow oak by the moat of Dunham Massey outside Manchester (over 500 years by the National Trust's sign, propped since 2023), the Great Oak of Eastham across the water from Liverpool (over 500 years, about 5.35 metres round, 2 km from the yew we already had).
- **Photographs:** only the Dunham Massey oak has one. The Eastham Yew, which we already had, got its first. Of the other twelve there is no photograph we may use.
- **Pins:** eight confirmed. Five are approximate: the cedar in Harborne, the copper beech in the Botanical Gardens, the plane in Prince's Park and the two trees in Birkenhead Park.
- **Short of the aim** of about 8 each, on purpose: Leeds has 4, because the old oaks of Harewood, Roundhay and Temple Newsam have no spot anybody wrote down. Birmingham has 6 and Manchester 7.
- **Not certain:** the last proof that the Elmdon chestnut lives is a photograph of November 2020. That the oak photographed in Moseley Bog is the 300-year-old one the Wildlife Trust names is likely, not stated. Titles were written by AI and not read by native speakers.
- What was left out waits with its reason in data/leads/ (birmingham-uk, leeds, liverpool, manchester). The United Kingdom is closed again in findable.py. No press work, no mails. About 420k tokens by estimate, over the 350k asked for.

## 2026-12-29 session with Hidde: the other notifications say who it was too

- **Live with this commit, iPhone and Android, no new build needed.** Hidde: "heb je de les naar vergelijkbare berichten en andere talen doorgepakt". Every notification about people was checked, in all nine languages:
  - several photos liked by one person: "Anna liked 2 of your photos" (it said "liked your photo", whatever the number);
  - two people: "Anna and Ben liked your photos", "Anna and Ben now follow you" (it said "2 people"); too long for a line, or a private profile, and the number comes back;
  - several notes by one person: "Anna left you 2 notes", with the first note under it (it said "2 new notes on your trees");
  - a heart and a note by the same person: the note, with its words (it said "New likes and notes for you");
  - one photo: "Anna shared a new photo" (it said "shared a tree", also for a photo of a tree already on the map).
- German: "Ein Besucher gefällt dein Foto" was wrong grammar, now "mag".
- Left alone: photos of saved trees keep no name in the title (Hidde, 2026-12-27).

## 2026-12-29 session: Bern, Lucerne and Lugano, 15 new trees in the app

- **New in the app**: Bern is new with 5 trees, Lugano new with 4, Lucerne from 1 to 7. Titles are in nine languages. They are app first, so no web page.
- **The three best**: the elm of the Vögeligärtli in Lucerne (33 metres tall and 5 round, near the station, after eight large elms died there in 2022), the weeping beech of Dreilindenpark in Lucerne (wider than it is tall), the four planes of Parco Ciani in Lugano that hang out over the lake.
- **Why December found nothing**: it concluded Bern and Lucerne had no public tree list. Both cities publish theirs as open data, and tree surveyors measured the big trees of Lugano in 2012 with GPS points. 13 of the 15 pins are confirmed on the aerial photograph of 2024.
- **No photographs.** One plane in Parco Ciani has a usable picture, but its GPS is 26 metres from ours, so it may be the tree beside it. All 15 wait for readers.
- **Thin**: the California bay at Villa Saroli was last recorded in 2012, and its story says so. Lucerne's measurements are from June 2021, because the city's download did not answer.
- **Left out**: the thickest tree in Switzerland (14.48 metres, in Lucerne), because nobody says where it stands; a poplar of 8.25 metres and four sequoias in Lucerne, between private gardens; several oaks in Bern whose exact trunk we cannot point out; the big sequoia on Lugano's lakefront, no exact spot. All are in data/leads. Bern stopped at 5, not 8, and Winterthur was not started.
- Switzerland is closed again for own research. About 560k tokens, over the 300k asked for.

## 2026-12-29 session: South Africa, 24 new trees in the app

- **New in the app**: 3 to 27 trees. Cape Town from 1 to 8, Stellenbosch, Somerset West, Pretoria and Knysna 2 each, and one each in Durban, Johannesburg, Houwhoek, Albertinia, Mossel Bay, Hoekwil, Hogsback, Kruger and Leydsdorp. Titles in eight languages. App first, no web page.
- **The three best**: the Wonderboom in Pretoria (one fig with 13 trunks, about 1,000 years), the Treaty Tree in Cape Town (the milkwood where the Dutch gave up the Cape in 1806), the blue gum of the Houw Hoek Hotel (planted on 28 August 1850 for a birth).
- **Walk**: four trees in Arderne Gardens, two in the Company's Garden.
- **Two wrong pins put right**: the Sagole Baobab moved 1.3 km and the Big Tree of Tsitsikamma about 400 metres, both onto several GPS fixes that agree.
- **The reader's tip** (Wedding Tree, tip 937) was already live since 20 November as cpt_001; its stale lead is gone.
- **Photographs**: 19 of 24, from iNaturalist and one from Wikimedia, all looked at. None for the pear, the Treaty Tree, the Kweekskoolboom, Van der Stel's Oak and the Johannesburg poplar.
- **Not certain**: the pin of the rubber fig is approximate, and which of Durban's two banyans is the listed one rests on two of three observers. Van der Stel's Oak was last seen in 2021. The Leydsdorp fee and caretaker come from older visitor reports. The Japanese and Korean titles were not read by native speakers.
- **Johannesburg and Pretoria stayed under four each**: the other listed trees stand in a residential complex, a school or behind the university's gates, or have no recent sign of life. The great Buffelsdrift baobab has photographs and an exact pin but stands on a farm that nobody says receives visitors. Seventeen leads and five blocked in data/leads/_famous-south-africa.json.
- South Africa is closed again in findable.py. No press work, no mails. About 340k tokens, an estimate.

## 2026-12-29 session: four Swedish cities, 14 new trees in the app

- **New in the app**: Malmö from 1 to 7, Uppsala is new with 4, Gothenburg from 5 to 7, Lund is new with 2. Titles are in eight languages. App first, so no web page.
- **The three best**: the plane in Raoul Wallenbergs park in Malmö (about 6.25 m round, called Sweden's largest in a 2003 book), the laurels of Linnaeus in Uppsala (about 250 years in tubs, their leaves still go to the honorary doctors), Vretatallen near Uppsala (a pine people hammered nails into against toothache).
- **Photographs**: 1 of 14, the great spruce of Uppsala (CC0, looked at). The other current pictures we found do not allow commercial use, and Wikimedia refused many of our searches today, so a photo pass can still find more.
- **Short of the aim**: Gothenburg 7 and not 10, Lund 2 and not 4. Gothenburg's county list dates from 2011 and gives no sign that a tree still stands; around Lund the protected trees have no size or recent sighting.
- **Repaired**: Gothenburg's page said the Torslanda lime was for eighty years the city's only protected tree. The national register has another one at Kviberg since 1991, so that is gone.
- **Not certain**: the savings bank oak rests on Wikipedia ("is said to") and the map, with no recent sighting. Size of the Uppsala spruce comes from walkers. Pins in Lund's garden, of the laurels and of the savings bank oak are approximate. Malmö's girths are worked out from the city's trunk diameters.
- **Left out on purpose**: the hollow oak of Nåntuna lund, over 7 m round, because the county says visitors' feet can harm it. Twelve leads with their reason in data/leads/_famous-sweden.json.
- **Two sources for later** (OPEN_DATA_SURVEY.md): the national list of protected trees can be downloaded after all, and Malmö publishes every tree it manages, both free to use.
- Sweden is closed again in findable.py. No press work, no mails. About 270k tokens by estimate, under the 300k.

## 2026-12-29 session: Auckland and Wellington, 14 new trees in the app

- **New in the app**: Auckland from 7 to 14 trees, Wellington from 1 to 8. All seven new Auckland trees stand in the centre, from Myers Park through Albert Park and the university to the Domain, so they make one walk. Six of the seven in Wellington stand between Parliament, the Botanic Garden and Plimmer Steps. App first, so no web page.
- **The three best**: the ombu of Albert Park (cut down in the early 1970s, it grew back with ten trunks from a hollow base), the pōhutukawa of The Terrace (an office building was given a curved front to spare its branches), the Royal Pōhutukawa of Parliament (planted by the Prince of Wales in 1920, burned on one side in the occupation of 2022, recovered).
- **Photographs**: 4 of the 14 have one (cork oak, bald cypress, Domain fig, Soundshell pōhutukawa). For the ombu and the Parliament pōhutukawa there were open pictures, but not certainly of this trunk.
- **Not certain**: Plimmer's Oak is in poor health and its newest news is from 2023. The Selwyn Oak has no dated sign of life after 2010 beyond the cemetery's trail leaflet. The Waterloo Quadrant oak's age is the register's guess.
- **Left out, in data/leads/_famous-new-zealand.json**: a 57 metre mountain ash in Central Park, Wellington (one source, from 2016), a sparse Sitka spruce, the Windsor and Boscobel oaks (no exact spot), the Glendowie fig and a small kauri of 1901. Dunedin and Hamilton were not reached.
- New Zealand is closed again in findable.py. No press work, no mails. About 230k tokens by estimate.

## 2026-12-29 session: Bergen, Trondheim and Stavanger, 17 new trees in the app

- **New in the app**: Bergen from 1 to 8 trees, Trondheim (6) and Stavanger (4) are new places. Titles in eight languages. App first, so no web page. Bergen's own text is rewritten round the new trees.
- **The three best**: Fosswinckel's limes in Bergen (from 1753, older than the institute built at their end), the cedar of Laksevåg in Bergen (said to be a present from English sailors), the Grilstad oak in Trondheim (4.40 metres round).
- **No photographs at all.** No open one was found at any of the seventeen pins; the only two of Muséhagen's trees that turned up have an old licence we do not use. Wikimedia refused most of our searches that day, so a later hunt may still find some.
- **Pins**: 13 confirmed on the environment agency's surveyed points. Approximate: the limes, the cedar in Nygårdsparken, the ginkgo of Muséhagen and the Jutul pine.
- **Not certain**: most trees were last seen by a surveyor between 2010 and 2016. The Jutul pine rests on one source from 2009 and stands far from a road. Whether you may walk up to the Grilstad oak is not written anywhere. The Våland school oak is seen from the street. The Japanese and Korean titles were not read by native speakers.
- **Left out**, with reasons in data/leads/_famous-norway.json: Bergen's thickest oak (5.25 metres, private garden), the protected limes of Rieber-Mohns vei (private), a big ash, the elms of Møllevegen and the hollow oaks on the island Fogn, which deserve a run of their own.
- **New source for all of Norway**: the agency's descriptions of large old trees can be read per tree, open licence (OPEN_DATA_SURVEY.md). Norway is closed again in findable.py. No press work, no mails. About 210k tokens by estimate.

## 2026-12-29 session: four thin Canadian cities, 18 new trees in the app

- **New in the app**: Calgary from 1 to 6 trees, Edmonton from 1 to 5, Halifax from 1 to 5, and Winnipeg is new with 5. App first, no web page. Titles in eight languages.
- **The three best**: Bessie Goodman's Cottonwood in Winnipeg (dug up on the riverbank by a nine-year-old in 1891), the weeping ash in the Halifax Public Gardens that the arborist refused to cut, and the Fish Creek Giant in Calgary (5.28 m round, the largest balsam poplar recorded in Alberta by the tree register).
- **Walks**: three of the Winnipeg trees stand in Point Douglas, three of the Halifax trees stand near the beech in the Public Gardens.
- **Photographs**: none of the 18 has one we may use. Vancouver got its first two, the Lees Trail Douglas-fir and the Lovers Walk redcedar. Quebec City got none.
- **Not certain**: six trees rest on the city's own tree inventory alone (cgy_006, edt_004, edt_005, wnp_003, wnp_004, and wnp_005 for its size). The school cottonwood was last photographed in 2018, a crown stands there from the air. The Horsefield Oak has no settled species or age. The Horticultural Hall elms have an approximate pin.
- Six leads and five dead or unusable trees in data/leads/_famous-canada.json. Canada is closed again in findable.py. No press work, no mails. About 330k tokens, an estimate.
- Found on the way: the open tree inventories of Calgary (with a heritage flag), Edmonton, Winnipeg and Halifax give position and trunk size per tree. `vendor_photos.py` stops at the first photograph that is not live yet (a 404 on our own domain); it was run around that.
## 2026-12-29 reader judge: a three-stemmed oak in Stockholm

- **What changed in the product:** a reader's oak in Vinsta, Hässelby, is live as stockholm/sto_020, "The Three-Stemmed Oak of Vinsta", pin from the phone's own fix. The county's inventory of valuable trees has an oak of 546 cm 7 m from that spot (LstAB.60009412, healthy, 2010), so the girth is on the page. Both photographs are up; the reader's whole-tree view leads, their trunk view is in the gallery. Titles in eight languages. The congratulation mail goes by itself after the deploy.
- Nothing else waited: no copyright notices, no reports, no note checks, no edits by readers, no new notes, and `reader_backlog.py --unjudged` was empty at the start and the end.

## 2026-12-29 session: photographs for the Polish trees, 36 new ones

- **What changed in the product:** 35 Polish trees got their first photograph, and the held one of the oak of Palac Szustra was settled and is up. Warsaw 13 to 21 of 38, Krakow 12 to 20 of 41, Poznan 0 to 3 of 10, Wroclaw 2 to 5 of 12, Gdansk still 6 of 11. Outside the cities 14, among them Lech and Rus at Rogalin, the Bolko oak at Hniszow, the lime of Czarny Potok, the Maryna poplar, the Stubborn Mazur and the Zarzecze plane.
- **The three best:** the Bolko oak at Hniszow in low sun, the lime of Czarny Potok, Krzysztof the oak in Poznan.
- **What worked:** Polish Wikipedia's lists of natural monuments, which tie one photograph to one register number, and one Commons search per city that returns only allowed licences.
- **Wrong on the map, fixed:** Ciechomski's pear in Warsaw stood 286 m from the register's point. The photograph's own geotag is 5 m from the register, so the pin is there now and confirmed.
- **The Perkun oak is most likely dead.** In June 2016 it stood bare in a green forest. It stays as a standing dead tree and its story says so. Its state today is not confirmed.
- **A photograph on the wrong tree, fixed:** the five Szustra Oaks in Warsaw wore the picture of the single oak 40 m further on. The camera position and the Polish monument list both say so. It moved to that oak, and the five have a new one of an oak with the monument plate.
- **Still short:** Krakow is just under half; Poznan, Wroclaw and Gdansk are below it because the photographs of their trees are CC BY-SA 3.0, which we do not use. The list is in CURATION.md. The white poplar on plac Serkowskiego stays held on Hidde's doubt.
- **Tool:** vendor_photos.py no longer stops the whole run when Wikimedia has no copy of a small photograph; it takes the original.

## 2026-12-29 session: no address in what the workflows print

- **Nothing changed in the product.** On GitHub every address a script prints now becomes a code (`scripts/log_safe.py`), error texts included; on the Mac you still read the address. `python3 scripts/log_safe.py --code <address>` says which code is whose.
- A new workflow that runs a script needs the same PYTHONPATH line, and qa `check_no_address_in_a_public_log()` stops the push when it is missing. No mail was sent.
## 2026-12-29 session with Hidde: a notification about several photos says whose they are

- **Live with this commit, iPhone and Android, no new build needed**: when one person you follow shares more than one photo, the notification reads "Shady Sequoia 7424 shared 2 new photos" with the place under it. It said "2 new photos from people you follow" with two long tree names, while it was one person (Hidde: "waarom niet username shared 2 new photos"). Photos by several people keep the old sentence.
- Two photos of one tree now open that tree. Two different trees still open the photo page.
- In all nine languages; French and Spanish leave out "new" to fit one line on Android.

## 2026-12-29 session: the big cities of South Korea, 23 new trees in the app

- **New in the app**: Seoul from 9 to 18 trees, Busan from 3 to 6, Incheon from 1 to 6, Gwangju from 1 to 4, and Daegu is new with 3. Titles are in eight languages. They are app first, so no web page.
- **The three best**: the Jukseong-ri pines in Busan (six pines under one crown, on a hill above a harbour), the Seocho juniper in Seoul (about 890 years by the district's count, on an island in the road before the Supreme Court), the Chamseongdan hornbeam in Incheon (alone on a stone altar on a mountain top).
- **Photographs**: 10 of the 23 have one, all from the Korea Heritage Service (KOGL Type 1). Three trees we already had got their first: the palace juniper in Seoul, the crape myrtles and the Suyeong pine in Busan.
- **Repaired**: the pin of the Suyeong pine stood about 130 m off.
- **Short of the aim**: Daejeon got nothing new and Daegu has 3, not 4, because the other good trees there have no sure spot. Seven of the nine new Seoul trees have no photograph we may use.
- **Not certain**: the Beomeosa ginkgo rests on one visitor's page and the map. The pins of the Beomeo ginkgo (up to 80 m), the Dodong Seowon ginkgo and the Simwonjeong zelkova are approximate. The drum willow in Gwangju looks hard pruned from the air. For about ten trees the register is the newest sign of life.
- 17 leads with their reason in data/leads/_famous-south-korea.json. South Korea is closed again in findable.py. No press work, no mails. It cost about 340k tokens, over the 250k planned.
## 2026-12-29 Israel, the big cities: thirteen new trees in the app (a session Hidde had started)

- **New in the app:** Tel Aviv from 1 to 6, Jerusalem from 1 to 5, Haifa from 0 to 3, Beersheba from 0 to 1. No web pages, as with every new tree of our own. Four have a photograph.
- **The best three:** the banyan of Mikveh Israel, planted in 1888 and now a wood of its own; the cypresses beside which the Shrine of the Báb in Haifa was built; the palm Einstein planted at the old Technion in 1923.
- **Under the aim** of about ten, eight and four: eleven good candidates were held because nobody has shown them alive in recent years, the exact spot is not settled, or their age has no source. The sycamore of Gan HaShikma in Jaffa is the first one to come back for. All in data/leads/_famous-israel.json.
- **Border and safety:** nothing from East Jerusalem, the West Bank or the Golan Heights, the choice made earlier today, which Hidde has not commented on. None of the four cities is in an area the British travel advice warns against.
- **Not read:** Tel Aviv city's own tree files refuse our requests.
- Israel is closed again for research of our own (scripts/findable.py). About 450,000 tokens by estimate, over the 300,000 asked for.

## 2026-12-29 session: Taiwan's big cities, 25 more trees, app first

- **What changed in the product:** 25 trees in both apps, titles in eight languages, no web pages. Taipei goes from 5 to 13, Taichung from 4 to 9, Tainan from 2 to 5. New Taipei (5) and Kaohsiung (4) are new places.
- **The three best:** the banyans of the old Customs Wharf in Tamsui (15.4 metres round), the Bishop Wood King of Houlongzai in Taichung (14.71 metres, on its county sign), the banyans that grew through the Anping warehouse in Tainan (paid entry).
- **Photographs:** 15 of 25, each looked at. Ten have none: tpe_008 to tpe_013, ntp_005, tnn_004, khh_003 and khh_004.
- **Pins:** 21 confirmed, on the government's surveyed points, a photograph's own fix or the crown on the 2024 aerial photographs. Four are approximate: Fu Garden, Muzha Park, the Botanical Garden and Xizi Bay.
- **Not certain:** the married banyans of Taichung Port, the green banyan of Zhenping, Xizi Bay and the kamani of Luodi Hill rest on one source each. Titles were written by AI and not read by native speakers.
- **Fewer than asked in Taipei and Tainan** (13 of about 15, 5 of about 6), on purpose: what was left had no photograph, no sure trunk or no sure access. All of it waits with its reason in data/leads/_famous-taiwan.json.
- **New source:** New Taipei's register of 1,275 protected trees with surveyed points, open licence, in OPEN_DATA_SURVEY.md. Taiwan is closed again in findable.py.

## 2026-12-29 reader judge: Bredevoort's first tree, a lime by the tea pavilion in the Tuinen van St. Bernardus

- **What changed in the product:** Bredevoort, the book town in the Achterhoek, is a new place on the map. Its one tree is a reader's: bredevoort/bdv_001, "The Lime by the Tea Pavilion". It is a big burred trunk on the water's edge beside the little white tea pavilion in the Tuinen van St. Bernardus, off the Landstraat. The pin is confirmed from the phone's own fix, and the reader's photograph leads. The story says only where it stands and that the beeches and oaks around it are in the national register. It has no age, because none is known. Titles are in eight languages.
- **A near miss, caught by preflight:** a register entry 7 m from the fix is a Norway maple planted 1900-1910, "along the water by the music pavilion". My first version made the tree that maple. Preflight refused it: the live register marks that maple Dood/geveld since its March 2025 inspection. So the living tree in this December photograph is another tree. The bark (burrs with sprout tufts) reads as a lime, given as the genus only. The pavilion fits the register's "theekoepeltje" beside the living beech group (no. 1692673), which stands on the right of the photo. Nothing of the maple stayed on the page. The register's facts did not fit the photograph, and only the check stopped them.
- **Demo upload again:** sighting f3c6f5f6 was one more "Demo" photograph for the Totteridge Yew (lon_001) from our own UI-test account, sent from the test phone's Amsterdam point. It shows the same Japanese shrine camphor. Rejected as `wrong_subject`, no mail. For Hidde: an app test still uploads to the live database. data/code-audit.json has no BUG row for it yet.
- Nothing else waited: no reports, note checks, reader edits, new notes, feedback or copyright notices. reader_backlog.py --unjudged was empty at the start and the end. The congratulation mail goes by itself after the deploy.

## 2026-12-29 session: 15 old trees in the big cities of Mexico, app first

- **What changed in the product:** Mexico goes from 42 to 57 trees. New places: Puebla (4), Monterrey (2) and Mérida (2). Added to: Guadalajara (1 to 4), Oaxaca (3 to 5) and Mexico City (12 to 14). Titles in eight languages, no web pages.
- **The three best:** the oak of Avenida Múnich in Monterrey (a plate beside it shows its growth rings, the innermost marked 1639), the ash of Xonaca in Puebla (in the middle of the street, the cars drive round it) and the ceiba of Itzimná in Mérida (neighbours leave sweets for the goblin in its trunk).
- **Short of the aim:** Mexico City 14 of about 16, Monterrey and Mérida 2 of 4, Querétaro stays at 2. Nothing was padded.
- **Photographs: 2 of 15** (the Monterrey oak and the chewing gum tree of Coyoacán). The good ones of the others carry a licence that forbids commercial use.
- **Weakest:** two pins are a street corner, not the trunk (the laurel of the explosions in Guadalajara, the rain tree in Mérida). The tree that walked is matched to its spot by its shape. The burnt ash in Puebla is about 30 percent alive. Puebla's four are a council proposal, not yet heritage.
- **Caught by looking:** the plate at the Monterrey oak gives 1610 and 1639, so "older than Monterrey" (founded 1596) did not go in.
- Left out, with reasons: data/leads/_mexico-cities.json, 12 leads and 4 blocked. Among them El Tlatoani in Chapultepec (no source says where it stands) and Mérida's first heritage ceibas (park not found on the map). Mexico is closed again in findable.py.

## 2026-12-29 session: Hong Kong gets four more photographs and eight exact pins

- **What changed in the product:** 11 of our 22 Hong Kong trees now have a photograph, it was 7. New: the Rubber Fig of Lugard Road, the Pink Shower Tree of The Murray in flower (two), the Camphor of Kowloon Park Drive and the Banyan of Signal Hill Garden.
- **All 22 pins are exact, it was 14.** No pin moved. The register point was already right, and each of the eight now has a second witness: a GPS photograph at the tree, or its crown on the Hong Kong government's aerial picture (the Tai Chi Garden fig and Kwai Chung). All eight read Alive in the register, inspected in 2026.
- **The held camphor is settled:** the register's order of trees along Haiphong Road leaves only one directly west of the flyover, and that is ours.
- **Left out:** a photograph of the right kapok in Hong Kong Park, too grey for our rule on stock photographs.
- **Still without a photograph, a reader's job:** King Banyan of Kowloon Park, the camphors of She Shan, Sha Lo Wan, Lai Chi Wo and the Botanical Gardens, King George V Park, the two figs and the kapok of Hong Kong Park, Garden Road, Kwai Chung.
- **Possible requests, nobody written to:** iNaturalist 108084736 (She Shan) and 254799485 (Lai Chi Wo) are the two that would lead a page. Their licence forbids commercial use.
- **Worth knowing:** opening whole Commons categories found what the search and the map sweep had missed since October. Note in data/photo-queue.json.

## 2026-12-29 session with Hidde: adding a tree says that we look into the rest, and that it is saved

- **Both apps, in their next build** (a reader's questions through Hidde): while adding a tree it says "Fill in what you know. We'll look into the rest after you save." After Save the sheet says "Your tree is saved", with Done in green and Share grey. The tree's own page shows a green tick, "Saved in your trees. We're looking into it for the map.", and its Share button is grey too. All nine languages.
- **Website:** the add-a-tree page and its thank-you say the same.
- **Why a reader's Dubai tree waited twelve days:** on 17 December only its coordinate reached us, not the photograph. The judge took it for deleted by its sender and filed it. The photograph arrived today and the tree went live the same morning. Ten more app trees since 21 November are filed the same way, without a photograph.

## 2026-12-29 reader judge: Oman's first tree, a giant baobab in the hills behind Mirbat

- **What changed in the product:** Mirbat, in Dhofar, is a new place on the map, and its one tree is a reader's (mirbat/mrb_001, "The Great Baobab of Mirbat"). It is a vast grey baobab among limestone boulders about 9 km north-west of the town, off the road to Tawi Atayr. The pin is confirmed from the photograph's own GPS. The story gives only what sources say about Dhofar's baobabs: about 200 of them, protected, some put at over 300 years (Gulf News). The pin sits where guides place the Wadi Hinna grove, but no source puts this tree there, so the page does not say it. Titles are in eight languages, and Oman has its names in other languages for search. The sender is the one who sent the Dubai tree this morning.
- **Photographs:** their whole view of the tree, with nobody in it, leads. A second shot, from behind somebody with their arms round the trunk, is in the gallery: it matches the lead on the rotted hollow at the foot of the trunk and is marked as posed, so it stays out of the Feed. A third shot, somebody posing face-on, is left out (`person`).
- **A near miss, caught:** the first id I gave the tree, mir_001, is Mirano's. Preflight refused it, and the title step had already overwritten the Mirano magnolia's titles in tree-titles.json. I restored that file and renamed the baobab to mrb_001 before anything was committed.
- Nothing else waited: no queue photographs, reports, note checks, reader edits, feedback or copyright notices. One new note (on the Dubai tree, by its sender) was read, needed nothing and is marked seen. reader_backlog.py --unjudged was empty at the start and the end. The congratulation mail goes by itself after the deploy.

## 2026-12-29 reader judge: Dubai's first tree, an old weeping tree left standing in an Umm Suqeim building site

- **What changed in the product:** Dubai is a place on the map with one tree, a reader's (dubai/dxb_001, "The Weeping Tree of Umm Suqeim"). It is a big old tree with a short, twisted, deeply furrowed trunk and long hanging branches, standing alone in a building site in Umm Suqeim 3, about a kilometre from Souk Madinat Jumeirah. The photograph's own GPS gives a confirmed pin, and theirs is the lead photograph. Titles are in eight languages, and the United Arab Emirates now has its names in other languages for search.
- **Where it got lost:** the same sighting first came in on 2026-12-17 as tip-2687 without its photograph. It was filed as a lead in data/leads/dubai.json because the photograph seemed deleted. Today the photograph is here, so that lead is closed as published too.
- **Species left open:** the weeping crown and the trunk fit a ghaf, but they fit a pepper tree just as well. It is marked "to be confirmed" and the page asks readers. Access says honestly that we do not know how close you can get while the work goes on.
- Nothing else waited: no queue photographs, reports, note checks, reader edits, new notes or copyright notices. reader_backlog.py --unjudged was empty at the start and the end. The congratulation mail goes by itself after the deploy.

## 2026-12-29 reader judge: a third signed tree at Stelle, and a twin-trunked red gum in Perth

- **What changed in the product:** two readers' trees are live. Stelle now has three trees: a Douglas fir (sle_003) on the Waldlehrpfad Buchwedel, from the same reader as the beech and the cedar. Its trail sign reads "Douglasie 1897", the same year as the cedar's, and that sign gives its age (about 129 years). Perth has a river red gum in Brown's Lake Reserve, Bedford (per_015), which splits just above the ground into two great trunks. The reader measured it at about six metres round, and the page gives that figure as theirs. The park's name comes from OpenStreetMap.
- Both have the phone's own GPS fix, so both pins are confirmed. Theirs are the lead photographs, and the fir's second photograph (looking up its trunk) is in the gallery. Stelle's intro, meta, question texts and FAQ now say three trees. Titles are in eight languages.
- Nothing else waited: no queue photographs, reports, note checks, reader edits, new notes, feedback or copyright notices. reader_backlog.py --unjudged was empty at the start and the end. The open leads under our own account (Nara, Kyushu, Amersfoort) are `mine` and stay leads. The congratulation mails go by themselves after the deploy.

## 2026-12-29 session with Hidde: a second full read of the tree titles

- **What changed in the apps:** about 1,020 tree titles corrected across the eight languages, after a second reader went through all 5,886 trees, this time place by place. Titles still in Czech, Finnish, Dutch or French are translated, a fruit or nut is a tree again (vijg, Kirsche), accents are back on Polish, Catalan and Czech names, and a park has one name within its place. Dutch still had a "kankereik".
- **Wrong names in English too:** the great zelkova in Tamba stands in Kaibara, not Kashiwara, and the kneeling maple of Krasnystaw is Klęczące Drzewo. Both were looked up. Neither tree has a web page, so no address changed.
- **Nine place names** in the apps were misspelt in Japanese or Korean, or named another village (Polchow, not Pölchow).
- **Left standing:** the camphor of Oimatsu Tenjin (fuk_016): the shrine is read Ikimatsu today, but its page address hangs on the name and addresses do not change before the end of March 2027.
- **Not certain:** read by AI, not by native speakers. Japanese and Korean spellings of foreign names are the weakest part.

## 2026-12-29 session with Hidde: "No trees mapped here yet" no longer comes up on the way to a searched place

- **Both apps, in their next build**: the list under the map stays on the place you searched until the map is there. The rising sheet cut the move short, and where the map stood at that moment was taken for where it was. Reproduced on the iPhone simulator (a tree near London closed, then Oxford searched) and gone with the fix over eight searches; on Android built and unit-tested, the flight itself not watched on a phone. It goes into iPhone 1.1.1, which was checked before this change.
- **Website and both apps**: the grey card with Add a tree stands only where there is plainly nothing, no tree of ours in view and none within 5 km. Closer by you see just the nearest tree.
- Tests: MapOnTheWayTests (iPhone), PlaceAnswerTests on both phones, the empty card's walk in pagecheck.py.

## 2026-12-29 reader judge: two signed trees on the forest trail at Stelle, south of Hamburg

- **What changed in the product:** a new place, Stelle (Landkreis Harburg, Germany), with two trees one reader sent from the Waldlehrpfad Buchwedel. The trees are a mossy European beech (sle_001) and a western red cedar (sle_002). Each has a wooden trail sign at its foot, "Rotbuche 1860" and "Riesen-Lebensbaum 1897". The signs give the ages as plain fact, and the reader's own ages agree. Both further photographs went up as the same trunks, and titles are in eight languages.
- **Pins:** the cedar has the photo's own fix, 5 m from the trail, so it is confirmed. The beech's pin was placed by hand about 780 m off the trail the reader named. It now stands on the trail, approximate, with the sign as its recognition line. If the reader's spot was right after all, a report moves it.
- **Caught before the push:** the prefix `stl` belongs to St. Louis. Applying titles under it had overwritten St. Louis's stl_001 and stl_002 titles in data/tree-titles.json. Restored from git, and Stelle's trees are now `sle_`.
- Nothing else waited: no queue photographs, reports, note checks, reader edits, new notes or copyright notices. reader_backlog.py --unjudged is empty at start and end. The congratulation mail goes by itself after the deploy (tell-readers.yml).

## 2026-12-29 session: the first 16 trees in Israel, app first

- **What changed in the product:** Israel is on the map in both apps, with 16 trees in 15 places, titles in eight languages and no web pages. Ashkelon, Netanya, Tel Aviv, Jerusalem, Tzuba (2), Beit Shemesh, Ben Shemen, Hatzeva, Sde Boker, Eilat, Ginosar, Karkur, Ramot Menashe, Amiad and Deir Hanna. Eleven have a photograph.
- **The three best:** the Lady of the Sycamore in Ashkelon (11 metres round, in no survey until December 2022), the Umm Khalid sycamore in Netanya (over 12 metres, drawn in 1881), the olives of Deir Hanna (one of them 10.5 metres round).
- **Left out on purpose:** the West Bank, East Jerusalem (so also the olives of Gethsemane) and the Golan. That was the choice of the session that started this run, not Hidde's. Nothing north of Route 89, where the British government advises against travel.
- **Caught by looking:** the giant oak of Kiryat Tiv'on is a bare trunk on photographs of November 2025. The oak at Rabbi Halafta's grave is held, because a photograph of July 2025 does not show it.
- **Weakest of the 16:** the Big Cypress of Ramot Menashe has no written source, only three photographers and the map. The oak of Sheikh Abdallah rests on one source, the forestry journal.
- 30 leads with reasons in data/leads/_famous-israel.json, sources in data/research/israel-dec29-notes.md. Israel still stands open in findable.py.

## 2026-12-29 session: 25 old trees in Poland are live in the app

- **New in the app**: seven more in Wroclaw (it had five), a second one in Łódź, and 17 famous single trees in 17 new places. Among them Bartek near Zagnańsk, the Giant of Chojna (Poland's thickest plane), the Crooked Forest near Gryfino, the pine on Sokolica, the European Tree of the Year 2025 in Dalków and Poland's own winner of 2026 in Przeworsk. They are app first, so none has a web page.
- **How each was checked**: its own row in the national register, fetched one at a time and laid on the tree's point in OpenStreetMap, plus a second source for its size and health. The full register was not imported.
- **Photographs**: 8 of 25, all CC BY-SA 4.0 and looked at. The Guide Oak and the Sokolica pine have weak light. Seventeen trees have none, because most Polish photographs on Wikimedia carry a licence we do not use (CC BY-SA 3.0).
- **Not certain**: the last sign of life is older for six trees: Bąkowo and Januszkowice (2023), Szczecin, Młock, the Kosynier oak in Łódź and Czarny Potok (2018). It is written in their notes, and their pages say so where the health was poor.
- **Left out**: Wiąz Wiedźmin, Dąb Chrobry in Nogat, Buk Sobieskiego and two more are dead or cut down. Five others wait in data/leads/_famous-poland.json for a sign of life, a sure pin or a public view. Poznań got nothing new: it already had ten, and nothing better was found.
- Titles are in eight languages. Japanese and Korean names were transliterated from knowledge, not looked up. No press work was done and no mail was sent.
## 2026-12-29 session: Taiwan from 9 to 28 trees (Hidde: "i mean that you will look for trees in these countries")

- **What changed in the product:** 19 new trees in the app, 18 with a photograph, in 12 new places and Taipei. Taichung 4, Tainan 2, Gukeng 2, Taoyuan 2, and one each in Changhua, Gongguan, Jiji, Caotun, Nantou, Fenglin, Ligang, Baisha (Penghu) and Taipei. App first, no web pages. Titles in eight languages.
- **The three best:** the Zemin Camphor in Houli, 17.87 metres round over a temple that lends money; the Great Banyan of Tongliang, one tree over a whole temple square; the banyan of Shierdian, one sapling that became a forest.
- **Pins:** 18 confirmed, matched to GPS photographs or to OpenStreetMap. Giant No. 5 of Lalashan is approximate and has no photograph.
- **Thin spots:** the Sun and Moon Trees and the Changhua bishop wood rest on one written source. Most ages are press or local estimates and the texts say so. Titles were written by AI, no native speaker has read them.
- **Corrected on the way:** the Taiwan country text said a shampoo advert of 2001 made the Chishang tree famous; our own tree page has the airline commercial of 2013.
- **Left out, in data/leads/_famous-taiwan.json:** the school tree of Kaohsiung (no proof visitors may enter), the mango of Yufeng (two thirds rotten in 2023), the great camphor of Shenmu (cut off by debris flows), Smangus (no single trunk pinned). Xitou's giant fell in 2016 and is blocked. The registers of Taipei and Taoyuan are open for reuse: OPEN_DATA_SURVEY.md.
- Cost: about 300,000 tokens, estimated, one session without agents.

## 2026-12-29 session: Iceland from 4 to 17 trees, app first

- **13 new trees**, on the maps and in the app, no web pages. Three in Akureyri, two in Seyðisfjörður, two more in Reykjavik, and one each in Selfoss, Kirkjubæjarklaustur, Öræfi, Hafnarfjörður, Dýrafjörður and Hallormsstaður. Six have a photograph. A seventh, of the poplar of Brekkugata in Akureyri, came off the same day: it scored POOR on colour, which rules out a stock photograph.
- **The best three:** the spruce on a rock in the river at Selfoss, which nobody knows who planted; the lone rowan of the abandoned farm Sandfell, with a photograph; and the spruce in Seyðisfjörður that was left standing when a landslide destroyed the houses around it in 2020.
- **Source:** the Icelandic Forestry Association's Tree of the Year, read article by article, with Akureyri's own forestry society for later measurements. Text and photographs there are theirs; the photographs we use are from Wikimedia Commons under CC BY-SA 4.0.
- **One published position was wrong.** The association's map link for the Selfoss spruce lies on another islet, about 350 metres off. The aerial photograph shows the tree; our pin is on the bank where you look at it.
- **13 left out, kept in data/leads/_famous-iceland.json with the reason:** mostly no exact spot (the great willow of Skógar), a private garden nobody can see into, or a modest tree.
- **Found wrong, not changed:** the Reykjavik whitebeam is called the oldest planted tree in Iceland. The rowans of Skriða were planted about 1825. It is probably the oldest imported tree.
- Iceland was opened for this in findable.py and is closed again.
- **Fixed on the way:** three deploys in a row stopped on two photographs, of the kneeling tree in Krasnystaw and Kinone-bashi in Tamba. Their names were corrected this morning and the picture files still carried the old ones. They are renamed.

## 2026-12-29 session: 31 old trees in South Korea, before its press mails (Hidde: "Ja, doe de run")

- **What changed in the product:** South Korea goes from 13 trees in 4 places to 44 in 27, from Sokcho to Jeju. All 31 new ones are national Natural Monuments. App and map first, no web pages of their own (Google recovery mode).
- **The ones to see:** the Wonju ginkgo (15.7 m round), the pine with a minister's rank and its wife, the Andong ginkgo raised 15 metres out of a reservoir, the hackberry from Extraordinary Attorney Woo, the eight pines of Sancheondan on Jeju.
- **Two fell off:** the Ballyong pine in Icheon (pine wilt disease, city closed the access, retry when it reopens) and the Daechi-ri zelkova in Damyang (in a school yard, no word that anybody may enter). Both in data/leads.
- **Source:** the Korea Heritage Service's search service is open without an account, so the old block is lifted in data/register-scouting.json, with the addresses. It holds more trees for a later run.
- **Photographs:** 30 of the 31 have one; only Seonamsa's plums do not. 42 come from the Korea Heritage Service itself, under KOGL Type 1 (free, also commercially, source named), the licence three Seoul-area photographs already had. I asked Hidde for it; he answered "waarom is dit een vraag?". Only photographs the service marks A are used, never D.
- **Repaired with it:** the site and the apps showed no source under a KOGL photograph, though that licence asks for one. They do now, those three included.
- **Not certain:** no dated 2025 or 2026 report on health for Andong's Sasin-ri zelkova, the Nine Pine and the three on Jeju; the register lists them as standing. The Daejeon zelkova's pin is approximate. Titles in eight languages were read by no native speaker.
- Own research in South Korea is closed again in scripts/findable.py.

## 2026-12-29 session: Mexico run, 24 new trees (Hidde: "do a mexico run")

- **What changed in the product:** Mexico went from 18 to 42 trees on the map and in the apps, in 23 places instead of 7. 21 have a photograph (11 of the 24 new ones, all openly licensed and looked at). No web pages: app first. All 24 have their title in eight languages.
- **Where:** Oaxaca state 8 (three in the city, Cuilápam, San Sebastián Tutla, the Son of the Tule, Tlacolula, Santa Ana del Río), Aguascalientes 3, Mexico City 2, Querétaro 2 and Concá, and one each in Cuernavaca, General Terán, La Antigua, Guadalajara, Tzintzuntzan, San Javier (Baja California Sur), Chalma and Pachuca.
- **Best source:** the state of Oaxaca's own register of notable trees (Nuestras Raíces, 2020). Its printed coordinates for Güilá, Lachigoló and Libres are wrong, so those trees were left out.
- **Left out, kept as leads:** Teitipac and San Miguel del Río (two giants, access not confirmed), El Guapo and the Huentitán fig (no recent proof they stand), the second fig at Oaxaca's old station, the Kikil ceiba (drying out in 2024). Yucatán, Campeche and Quintana Roo gave nothing new.
- **Weak spots:** 13 new trees have no photograph, and Tlacolula and Santa Ana del Río rest on the 2020 register plus satellite pictures from 2025 and 2026. Which of two ahuehuetes in the Tule churchyard is "the son" is not settled; the text names no side.
- Mexico is out of the open set again (scripts/findable.py). Mexico City's thickest tree no longer says "twelve declared so far": the city added trees in May 2026.

## 2026-12-29 session with Hidde: Finland from 14 to 34 trees, app first, before its nine press mails of 25 January

- **20 new trees**, on the maps and in the app, no web pages. Ten in Espoo, among them two oaks of about 400 years less than 200 metres apart near lake Bodom, and one each in Hämeenlinna, Hämeenkyrö, Heinola, Tampere, Pargas, Kitee, Uurainen, Jyväskylä, Pello and Salo. Three have a photograph (Timi's Pine, the Tsar's Poplar, the Cygnaeus Oak).
- **Two dead trees caught by looking.** Plattertallen on Åland was verified as standing, but has no needles left in its own 2011 photographs: not published. Timi's Pine is dead too, by the municipality's 2024 photograph; it stands and is striking, so it is on with "the pine has died since" in the story.
- **Nine of the Espoo trees come from the city's own list** (a point per tree, girth, health, decisions up to 2026), kept in data/research/espoo-natural-monuments.json. Only trees within sight of a street or path were taken. No dated visit was found for them, and the pages carry `flagged`.
- Still open: the Wijk manor oak in Kemiönsaari (676 cm) needs a pin and an answer about access. Tampere's and Oulu's lists did not answer that day.
- Finland was opened for this in findable.py and is closed again. South Korea and Mexico run in their own sessions.

## 2026-12-29 session: every tree title proofread in eight languages (Hidde: "Ja, doe maar")

- **What changed in the product:** about 13,000 of the 45,900 translated tree titles are corrected: Dutch 803, German 444, French 432, Spanish 425, Italian 645, Portuguese 775, Japanese 4,728, Korean 4,737. Both apps read them from the feed, so no new build is needed.
- **What was wrong:** another tree than the Latin says (a sweet chestnut for a horse chestnut, a common fig for a Moreton Bay fig, cedar for Cryptomeria and Thuja), literal lines ("De kampioens-Mexicaanse plataan", "(nummer twee)"), English place names left in, lost accents (Güell, Náměstí), and Japanese and Korean titles with names in Latin letters. The same place is now spelled one way per language.
- **Species names the apps print:** about 50 corrected through data/species-names-hand.json, which now wins over our pages and Wikipedia: Kokosnoot for a coconut palm, Appel for an apple tree, German plurals, "Olijfwilg, waarschijnlijk smalbladige olijfwilg".
- **App strings, with the next build:** the last "Bewaar" is "Opslaan", Portuguese "você" is "tu", Spanish "viejo" is "antiguo".
- **Measured afterwards:** a fresh sample of 520 live titles held about eight real mistakes (1.5 percent), none of them embarrassing, all mild; those are corrected too. A second full pass is not worth its tokens.
- **Not certain:** proofread by AI, no native speaker has read them. Small Dutch, Polish, Baltic and Scandinavian names in Japanese and Korean are transliterated from knowledge, not looked up. Shrine characters that a search did not confirm (hir_022, hir_033) went back to katakana. War_001's notification line waits because its story changed; that was so before.

## 2026-12-29 session with Hidde: Korean in the App Store, ready with 1.1.1

- **Version 1.1.1 stands as a draft in App Store Connect**, with Korean as its tenth language (name, subtitle, keywords, description) and What's new in all ten. Read back from Apple: every field equals drafts/app-store-metadata-1.1.1.md. No build attached, nothing submitted.
- The first What's new was odd (Hidde: "rare text zeg") and promised the first tree that opens by itself, which only new people see. Rewritten; the pair is in PRODUCT_COPY.md.
- No Korean speaker has read the text. The store pictures are English there, as in every other language.
- Google Play has no Korean text yet: it is written in drafts/play-store-listing.md and waits for Hidde. Gallup Korea 2026: 81% Galaxy, 19% iPhone; in their twenties 53% iPhone.

## 2026-12-29 session: seven Portuguese trees live from a tip by mail

- **New on the map**: the King's Cork Oak in Mafra (maf_001), the Silver Lime of Trancoso (tco_001), the Giant Cedar of Casa de Mateus (vlr_001, with a CC0 photograph), the Carvalho do Padre Zé near Batalha (rdf_001), the Ancient Olive of Monsaraz (msz_001), the Pine of Penedo João Pires in Mesquitela (mqt_001) and the Tulip Tree of Casa de Lamas in Vieira do Minho (vdm_001).
- A reader sent the ten candidates for Portuguese Tree of the Year 2027; three were already ours. The contest's own pages give a GPS position per tree, by its owner or municipality, and recent photographs. Six still need a photograph of their own: the contest's are not free to use.
- The Batalha oak was held up by a slip in the article ("half a century"); the parish says 467 years. The olive's 3,000 years is the municipality's figure and is written that way.

## 2026-12-29 reader judge: a cloth-wrapped fig in Bangkok and a field oak in Castelo Branco are live

- **Live**: bangkok/bkk_007, The Cloth-Wrapped Fig of Talat Noi, a big fig whose trunk is bound in coloured cloth, beside the So Heng Tai mansion on a public lane. The reader's photograph leads and the pin is the photograph's own GPS fix. Species given as the genus. The reader's text with it was one line of their own followed by a bulleted explainer that reads as copied from a chatbot, so it stays off as a note (`left` in data/reader-text-notes.json).
- The reader's two further photographs show a second cloth-wrapped fig on the same lane: it has a low horizontal limb and no curtain of roots. Neither my look nor the blind look matched it to the lead's trunk, so both are left off as `other_tree`. The second fig is kept as a lead in data/leads/bangkok.json, since further photographs carry no position of their own.
- **Live, new place**: castelo-branco/ccb_001, The Field Oak of Castelo Branco, a lone oak at a field edge on the city's eastern edge, about 2.5 m round as the visitor measured it. The pin is the phone's GPS fix. The page says oak (genus): the reader said pedunculate, but Pyrenean oak is the likelier one there. Access is unknown (a farm track passes close), so it went live with an honest access line.
- North Walsham's lead photograph was viewed at full size after the blur check flagged it: it is soft but plainly readable, so `--allow blurry`. Its further photograph, a map screenshot, is left off.
- Titles for both trees are in eight languages. No reports, note checks, reader edits or new notes were waiting. The unjudged backlog was empty at the start and is empty at the end. preflight shows 0 problems, and i18ncheck and qa --source-only are clean.

## 2026-12-29 session: the digest page takes in main before it is built

- **Hidde got the page with rows on it that were wrong, and a list of them instead of a repair.** The page was built from a checkout seven commits behind, and `--check` called it up to date: the North Walsham oak stood under "Trees to inspect" while it was live. A build now takes in main first (`digest_state.sync()`, fast-forward only, his answers kept), and `--check` refuses a page when main has newer files it is made from.
- The list behind "Trees to inspect" is built with the page, so the count and the list agree.
- "Waiting for you" drops our own tests' uploads, and a line marked done with its date. The red photograph light came from a run before yesterday's rule change; run again, green.
- "Open for you" still showed the Union Ridge trustee's mail (3212), answered on 28 December with The Queen's page live. The check that closes answered rows looked only at an address on the row, and this row names an account. It reads the account's address now, and it runs before every build, not only at night (test_feedback_replied.py).
- A "could not tell which tree" that turned out to be a new tree counts under New trees added, and a settled one leaves its own row (`settle_unsure()`). This week's three were one cherry in Paris, par_082.
- A reminder to upload an app version leaves "Waiting for you" by itself once phones with a store build run that version (`already_released()`).
- "Mails ready for you" also shows the replies a session drafts during the day, not only the morning's.
- Tests in test_digest_state.py and test_digest_seen.py. Feedback 3249 (the pin in a reader's own collection, aerial photographs) has a session of its own.

## 2026-12-29 session: the pin that did not move (feedback 3249), and what aerial photos would take

- **The pin of your own tree does move, in every app we still ship.** The reader is on build 5 of the old Android test app, which Google removed and no update reaches. There, moving the pin of a tree still being added only sent us a correction, and Save kept the old spot. The new app has had it right since build 9 (29 November), the iPhone since the same day. No app code changed.
- **What was missing is a test on the screen itself.** OwnPinWalk, the same on iPhone and Android: a tree being added, and a tree in your collection through Edit tree, each moved and then opened again to see it stands there. With the old behaviour put back, the first goes red on both; the collection one was not tried that way. In the release check from now on. ESC-2026-12-28 closed.
- **What the reader sees now:** the live tree shows the corrected pin, and My trees on all three follows the published one. The website moves your own pin at once too; nothing to fix.
- **For Hidde:** this reader needs the new app from Google Play, and only a mail by hand can say so (nothing was sent). Five phones on the old app opened it since 27 December.
- **Aerial photos while placing a pin:** looked up, not built (CONVENTIONS.md "Satellite view while placing a pin"). It no longer needs a paid provider: Esri's imagery works in our own map on all three, free up to 2 million tiles a month. One thing to ask Esri in writing first: whether we may keep the pins readers place on it.
- Found beside it, filed and not fixed: on Android's Move the pin the address field lies hidden behind the title bar (ESC-2026-12-29).
- **Aerial photos parked the same day**, after Hidde asked whether they are really needed: one reader asked, and readers can already add extra photographs. A reply asking them to install the new app went out on his yes (drafts/reply-tauranga-ambassador-2026-12-29.md); they are off the waiting "The Android app is out" mail.

## 2026-12-29 reader judge: the North Walsham oak now stands in Pigney's Wood

- **The North Walsham oak's page now says where it really stands.** The reader who added it edited their text to say it grows in Pigney's Wood. OpenStreetMap confirms that: the pin is at the edge of the Pigney's Wood nature reserve (North Norfolk Community Woodland Trust, permissive access, free car park), next to the Paston Way. The address, access line, story, recognition line, intro, question texts and two FAQ answers now say so. The access line no longer says "we do not know whether a path passes". Their new text follows into their note (reader_text_notes --follow). The edit is taken in (reader_edits --done). The name and pin are unchanged.
- Two new notes read, none hidden. The Taos blue spruce note ("largest in Taos") was already in the story.
- The 12 `lead` rows without a hold in _sightings.json are all our own account (`mine`), so they were not judged here. No copyright notices, reports, note checks, open feedback or new submissions. The backlog was empty at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems (the question context first ran 205 words, then was trimmed to 198). i18ncheck clean.

## 2026-12-29 reader judge: an old oak near North Walsham is live, a new place

- **New on the map: North Walsham, Norfolk.** The Old Oak of Old Hall Street (north-walsham/nwa_001) is a reader's tree. It is a veteran pedunculate oak with a short, very thick, knobbly trunk that splits low into great limbs, at a field edge about 2 km north-east of the town centre. The reader's age of about 450 years is on the page as their estimate. They placed the pin by hand, so it is approximate. OpenStreetMap shows paths about 30 m from the pin and a public footpath about 50 m off. The access line says we do not know whether a path passes the trunk. The photograph came inside plain white page margins with nothing written on them. I cut the margins off (photo_checks --allow bars --crop) and it leads the page. It shows the tree bare, filed as `bare` with no month. Titles are in all eight languages, and the search names are set (city_names.py). The congratulation mail goes once the deploy is out.
- No copyright notices, reports, note checks, reader edits, new notes or open feedback. The backlog was empty at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck clean. season_seen --check clean.

## 2026-12-29 release check: iPhone 1.1.1 is ready, 27 of 27

- **Ready to release: yes.** Every stage passed the first time, on commit b98c879d6, which already has "the first tree opens by itself". Nothing had to be fixed, and the app code on main is still exactly what was checked.
- GitHub's iOS run on main is green too (52420241238), so release.py will not refuse on it. The earlier red runs had no free Mac for some jobs; no test failed in them.
- Not covered: the feedback button's round trip and the share card on real photographs skipped themselves, as they do in every check.
- **Bug in our own tests, for the version after 1.1.1:** they still send "Demo" photographs to the live database. The likely route, read in the code and not reproduced: ShareOwnPhotoWalk leaves them on the simulator, and the next walk on the real test account starts without -mine-demo, so the guard in SightingSync lets them through. No reader can trigger it. Left alone tonight so that the checked app is the one that goes out.
- Waits for Hidde: archiving and uploading 1.1.1. Nothing was uploaded. (done 2026-12-30)

## 2026-12-29 night shift (Mac): one false age out of Google's text, iPhone tests green again

- Changed on the website: the description Google shows no longer states an age when our two sources disagree. Perth's Old Jarrah Tree said "A 1500-year-old Jarrah" while the heritage register says 400 to 800; it now opens "A Jarrah 6 metres round in Armadale, Perth." The page still gives both ages. The rule covers 11 trees (`agesDisagree()` in site/src/lib/age-short.ts) and qa refuses a miss. Live and read back. f92029032, the weekly review's only open WARN.
- iPhone tests on GitHub were red only because no Mac was free. The automatic retry ran them all on the current app: green, iOS 18 included. No app code changed.
- Every button, signed out: passed on the Mac in 55 minutes. The signed-in half is next.
- Android: green. The evening list was empty.

## 2026-12-29 reader judge: a blue spruce in Taos is live, a new place

- **New on the map: Taos, New Mexico.** The Blue Spruce on La Posta Road (taos/tos_001) is a reader's tree. It is a big lone Colorado blue spruce with a near-perfect conical crown, beside a car park in plain view of the street. The pin is the photograph's own GPS fix, so it is confirmed. The facts about the species come from Wikipedia's Blue spruce article. The reader calls it the largest blue spruce in town, and the page says that is their claim. The reader's girth of 100 cm is left off the page: the trunk looks wider than a metre round, so the figure may be a diameter. Titles are in all eight languages, and the state is in us-states.json. The congratulation mail goes once the deploy is out (tree_approved.py waits for the live feed).
- city_names.py matched Taos to the Taos Pueblo article and stored the Pueblo's names as the town's search names. I set it to the article "Taos, New Mexico" by hand.
- **A near miss, worth a check (for Hidde):** I first gave the tree the id tao_001, which Taormina already uses. tree_titles.py --apply then overwrote the Taormina stone pine's eight titles, and the dry-run congratulation linked to Taormina. I caught it before the commit: the titles are restored, the tree is now tos_001, and no tree id is used twice now. No check refuses a tree id that another city already uses. One in preflight would catch this.
- Sighting 3a45f131 was one more "Demo" upload from our own UI-test account for the Totteridge Yew. It came from the Amsterdam point and showed the same shrine camphor, so I rejected it as `wrong_subject`. No mail went out. Our test still uploads to production.
- No copyright notices, reports, note checks, reader edits or new notes. The backlog was empty at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck clean. season_seen --check clean.

## 2026-12-29 night shift: one reader's refused mail held up two others, and the digest's push

- **Readers' answers go out again.** The sender stopped at the first person the "not sent twice" guard refused, here a second question under the same subject. Two other readers' answers waited behind it since the evening of 28 December. Now that person waits and the rest go (contributor_reply.py). Test in test_sent_once.py, seen failing without the fix, and a line in qa. The guard itself is unchanged, so the Petaluma question goes once its 36 hours are over, on the morning of 30 December.
- **The daily digest could not be pushed at 02:12**: test_feed_publish.py needed a key that job does not have. The test brings its own stand-in now, and the second run landed.
- Seven candidates for Portuguese Tree of the Year 2027 are kept as leads in data/leads/_famous-portugal.json; three of the ten were on the map already. The Batalha oak's register girth does not match the contest's, so its register coordinate is not used.

## 2026-12-29 reader judge: Android emulator test data turned away, and its note on El Palo Alto hidden

- Nothing changed in the product. Everything waiting was test data from the Android emulator.
- Sighting 1fb5b40e was sent for El Palo Alto (palo-alto/pla_001), which has no photograph yet. It is the emulator's built-in fake camera scene, a pixel-art house, sent from the emulator's default spot in Mountain View, 8 km from the tree. Rejected as `wrong_subject` through sightings_publish.py. No mail went out.
- The same account left the note "Magnificent giant redwood!" under El Palo Alto, and it was public on the page. It is hidden as spam (test data), as the sev_009 test line was on 2026-11-17.
- Tip 3256 was a tree with no photograph from the same emulator spot (37.42200,-122.08406). It is held as `wrong_subject`, like row 3250 yesterday.
- For Hidde: this is the second emulator upload in two days, and the first that wrote a public note on a live tree. An Android test sends photographs, trees and notes to production. It needs a test account the judge can filter out, or a test that does not upload for real.
- The 12 waiting leads in data/leads/_sightings.json are still all our own account's photographs and stay leads. No copyright notices, reports, note checks, reader edits, open feedback or readers' words. The backlog was empty at the start and at the end. qa source checks: nothing to fix. Preflight: 0 problems. i18ncheck clean.

