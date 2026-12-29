# Rules: research

How a pass works: BRIEF_RESEARCH.md and BRIEF_WRITING.md. Older text: archive/rules-before-2026-12-28/evening/.

**No new trees of our own unless there is a press appointment.** What readers and ambassadors send is always finished.

## Tree schema

Example: data/cities/london.json. Per tree: `id`, `name`, `species` ("Common (Latin)"), `age_estimate`, `age_min`, `age_max`, `age_basis` (`source|derived`), `location` {address, latitude, longitude, neighbourhood}, `story`, `verified_sources`, `access`, `photo` {url, license, attribution, attribution_url?, status `missing|found_needs_check|approved|held`}, optional `photos`, `curation_status`, `location_precision` (`confirmed|approximate`). Optional: `girth_cm`, `height_m` (from a register, a plaque or a reader's own measurement, never our prose), `best_time` {months, label, kind}, `recognise`, `location_site`, `official_register`, `pin_source`, `verify_notes`. `transport` in old data is not shown and not written.

- `attribution_url` makes the photographer's name the link.
- A reader's photograph carries `source: "contributor"` and `contributor_user_id` together, always.
- A reader's account in any public file is a code, `people.ref(uid)`, never the id; `people.uid(code)` finds the person. qa `check_no_reader_traces_in_the_repo()`.

## Verify

**A reader's tree** goes live when it has a GPS fix or a photograph and is somewhat special. It needs no written source: good reader input is the source (`reader_found()` in preflight, `found_by_reader.sighting_id`; never our own account). Unknown species as the genus, a short story, nothing invented. A photo tagged to the wrong tree of ours is a new tree, not a hold.

**The closed list.** A held lead names one of these in its `hold` field, and nothing else holds it (preflight `check_a_reader_lead_names_a_closed_reason()`):
- `bad_frame`: nothing in the photo shows a tree to recognise and no GPS fix finds it. A trunk shot, or a weak photo with a fix, goes live.
- `wrong_tree`, `wrong_subject`, `not_special`, `dead`, `no_location`.
- `not_public`: only when it cannot be seen from public ground, with `not_public_evidence`. A tree on private land visible from the street or a path ships with its pin on the viewing spot. Unsure means live.
- `not_theirs`: a photo they did not take.
- Only on a real doubt: `doubt_location`, `doubt_photo`, `doubt_info`, `inappropriate`.

No girth, age, source, site name or "a later pass" is ever a reason.

**A tree of our own** needs two independent sources for existence, species and age plus a placeable location, or one official register (or the owner of the ground) plus a life check. Conflict or a single source: publish with a note. Every one names a source (`check_every_tree_names_a_source()`), and a new one has a photo or a pin (preflight; trees live on 2026-10-01 are in data/photo-or-pin-baseline.json).

**Every tree:**
- **A judgement about whether it is good enough never blocks publication.** What does: fabrication, known dead, an unlicensed photo, a withheld or private location, or a location that cannot be stated honestly.
- `location_precision` is honest. A confirmed pin needs evidence (`check_pin_upgrades()`), and **a GPS fix at the tree is that evidence**: a geotag, a reader's or our own fix, a published GPS, also when the camera stood a few metres off (`check_a_gps_pin_is_confirmed()`).
- It can be told apart: a photo, a confirmed pin or a recognition line (`check_a_tree_can_be_told_apart()`).
- **Ages**: missing or approximate is fine. A derived estimate states its basis and stays broad; never sharpen a vague source, and never bridge a park's planting date to a tree without a source saying so. No basis: leave it empty and ask the reader on the page. An age a reader gives goes on the page as "by a reader's estimate" beside any other, never dropped for its reasoning (`check_a_readers_age_reaches_the_page()`).
- Unknown species or field: publish and ask the reader on the page. Never for location.
- Capture `girth_cm` and `height_m` whenever a source gives them (`scripts/heights.py`).

## Which trees get in

- **Something a person standing there can see**: big, tall or old for its species, a one-sentence story with a source, or plain spectacle. Protected or registered is not a reason, and neither is a reader's photograph alone (`note_a_reader_photograph_is_not_a_reason()`). "Not a tree" is no reason against: an old vine, wisteria or giant cactus worth the walk ships like a tree.
- Which trunk is worth the visit, not which has the name: a famous young tree hides the ancient one beside it, and that one is recorded as a lead with a coordinate (`note_a_young_tree_is_not_ancient()`). `python3 scripts/species_size.py` scores against the species worldwide (best of girth, sourced age, height; never summed); the cut is the city's target. People count as a source: two accounts within 30 m, one contributor plus a source, or one whose photo shows a visibly big tree.
- **Alive only.** One reported dead is checked and removed the same day; thin confirmation is stated on the page and holds nothing back. **One exception**: a standing dead tree still worth the detour, when a photograph shows it standing and striking, its pin comes from that photo or a GPS fix, and the page says plainly it is dead. Never a stump or a fallen trunk; a live tree of ours that dies still comes off unless Hidde keeps it.
- **A tree that should not be visited comes off the same day**: its owner asks, or an arborist or the site's keeper says visitors harm it.
- **A good location is enough, also in a dense wood**: "not visible from the air" is never a reason (`check_a_wood_is_no_reason()`).
- One tree, or an ensemble only when the ensemble is the destination with one place to stand.
- Four to eight trees inside about two kilometres is a walk and beats famous singletons (`scripts/cluster_register.py`); rank by cheapest walk, not cheapest tree. Day trips: within about 30 minutes by public transport, labelled with the real place and travel time.
- A city page needs four trees; its ceiling is the target in data/city-queue.json, never padded, and no good tree is held back for being one too many. A single epic tree ships on its own. When a city passes ten, titles stop saying ten. At most about a third behind a ticket (`check_paid_share()`, a note, never a gate), fixed by adding free trees.
- **Retire** with `python3 scripts/retire.py <city> <id>... --reason "why"`: it moves the tree to leads, adds the redirect, deletes photos and prints stale counts. A replacement reuses the id.

## A research pass

- Expensive work is discussed with Hidde first, in tokens (never money) and expected return. Target: 15k tokens per published tree or less. No pass under six expected candidates.
- **Brief** with `python3 scripts/passcheck.py --brief <place>`, never from memory. **Claim** with `--claim <place> --kind verify|write|photo` (expires after 4 hours), commit and push, then dispatch; `--release` when merged. `python3 scripts/backlog.py` checks what is live or in flight by distance, never by name. Before a place: `grep -ri "<place>" CURATION.md archive/`.
- **Two kinds of pass, never both**: `verify` (Sonnet: facts and verify_notes, no prose, no photos) and `write-stories` (Opus: 15 to 20 trees across cities). `photo-judge` (Opus) for viewing.
- A brief asks for what ships, findings on disk as found, about forty minutes, rejects kept. Log every pass in data/agent-costs.json; `python3 scripts/retro.py` writes RETRO.md.
- **Keep everything**: every tree met goes to data/leads/ (leads, or blocked with a one-line reason), registers to data/registers/, notes to data/research/.
- Every fetch has a hard timeout (`curl -m 20`); a host that hangs goes in data/fetch-blocklist.json.
- No dispatch without a new angle for: photo hunts on `exhausted` sources, from-zero city research nobody asked for, pin passes without register coordinates, aerial imagery or equivalent evidence to go on.
- **Search order**: (1) the official register, regional before national, looked up before a country opens: usable, fresh, what per tree? Pick from it first; (2) the historic parks, gardens, churchyards, temple precincts and cemeteries by name, in the local language; (3) the city's own tree route; (4) the local newspaper's survey; (5) a sweep in both languages; (6) cross-check (monumentaltrees.com for facts only, Atlas Obscura, park sites).

## Stories

- **Only what is known, as short or long as the facts carry it.** Every sentence is a sourced fact worth reading. Most trees need one to five sentences; when a written source gives a real story it may run to about 150 words, never as filling (the build refuses above 250). When a visitor's note already tells it well, two or three are enough. Before cutting a fact, ask whether somebody would retell it.
- **Open with the thing somebody would tell a friend about this tree**, then what it is, where it stands, how old. Never end on what is not known.
- No mood, no description of the photograph, no walking instruction. Never "hidden gem", "must-see", "breathtaking", "nestled", no em dashes, no colon reveal (`check_no_colon_reveal_in_an_indexed_story()`).
- **The story is ours, a note is one person's**: never quote or retell a visitor (one exception, mailed words with their yes: rules/readers.md), never write "a reader". A fact only a visitor gave says so: "about five metres round, as a visitor measured it". A sign at the tree is plain fact (rules/readers.md).
- **An ambassador's own description is the text**: 40 words or more from the person who looks after the place, or a tree near it, go in `story` word for word, checked for facts and copying, and not also as a note. A shorter or personal line stays a note.
- **No bridge claims**: when a sentence says two things are the same, or one causes the other, one source must say so.
- **Never ask a reader to do anything that harms the tree** (peel, snap, climb, carve), and add no warning either: leave it out (`check_no_invitation_to_harm_the_tree()`).
- Write the superlative you believe with its source; two of our pages never claim the same crown (`python3 scripts/superlatives.py`).
- Trees live before 2026-12-15 keep their text until Hidde says otherwise. Voice: TONE_OF_VOICE.md; the page: SEO_GEO_BLUEPRINT.md.

**Season**: phenology per species in data/phenology/ with `intensity` (`unseen|nice|striking|worth the trip`); no file means no calendar, and none below 25N. `best_time` only for a real peak, one per tree, scarce. A run never researches phenology from scratch.

## Registers

- Official designated-remarkable trees only, never full inventories: labelled dots without pages of their own. **Licence first**, compatible with commercial reuse, the proving sentence in OPEN_DATA_SURVEY.md; re-read a verdict that blocks a country.
- Coordinates default to approximate. Check: units are not always what the column says, corrupt fields look plausible (a year in an age column), twins metres apart are one entry, an age is as of the last measurement, and no register knows whether a tree still stands (`scripts/lifecheck.py`).
- **Australia's National Register of Big Trees** is all rights reserved: its map point may place one tree at a time beside a second source, never a bulk copy, its text, photos or nominators.

## Place names

English (Florence, Naples, Turin, Padua), no archaic exonyms (Livorno, not Leghorn); addresses and register names keep local spelling. Pairs in data/city-aliases.json. A renamed live city adds its old slug to `RENAMED_CITY_SLUGS` in site/src/lib/redirect-map.ts.
