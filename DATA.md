# DATA — the daily numbers, and what they mean

One entry per day, newest first, written automatically by the data-digest
workflow. Numbers are for the previous UTC day. While volume is tiny the
conclusion says so plainly; noise is never narrated as trend (Hidde's
standing rule, 2026-07-27).

Three event counts changed meaning on 2026-08-20, and the fall in them is the
fix rather than a regression. Until that date `app-cta`, `directions` and
`walks-app` were each counted by two click listeners at once, so one click
inserted two rows. Read any figure for those three from before 2026-08-20 as
roughly double the real number, and do not compare one across that date.
`app-cta` was worse than doubled: it also fired on the two `walks-app` links,
because those point at /app and the listener matched the href. Every other
event on the list is unaffected.

<!-- archive-index -->

**Older entries live in the archive**, moved by `scripts/archive_logs.py`, nothing deleted:

- [2026-11](archive/DATA-2026-11.md)
- [2026-10](archive/DATA-2026-10.md)
- [2026-09](archive/DATA-2026-09.md)
- [2026-08](archive/DATA-2026-08.md)
- [2026-07](archive/DATA-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
<!-- archive-index -->
## 2026-12-06 (previous UTC day)

**Today: 4 android waitlist signups arrived yesterday (2453 total); 9 tree submissions and an ambassador request for Cimadolmo and 5 feedback reports arrived yesterday (834 submissions of every kind in all); 17 accounts were opened yesterday (1317 accounts in all).**

**North star: 466 people have uploaded a tree or photo of their own (+49 this week); 84 of them did it on more than one day (+13). 895 of 5317 trees have a photograph of their own (+58 this week); 681 only a stock photo, 3741 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 205 | 329 |
| ... of which from search | every search engine | 26 | 85 |
| ... from Google | Google's recovery | 19 | 71 |
| ... from Bing | Bing | 4 | 5 |
| Website visitors who came back | people who stay | 71 | 70 |
| App downloads (first-time) | people | 506 | 1941 |
| New accounts | people | 90 | 252 |
| Phones back within 30 days | people who stay | 8 of 15 | 13 of 35 |
| Trees saved to Want to go | intent | 127 | 427 |
| Trees collected | goal 1: stood at a tree | 108 | 260 |
| Readers' contributions | data: trees, photos, corrections | 194 | 329 |
| Worth-it votes | one tap, not a contribution | 42 | 67 |
| Shares (app and web) | word of mouth, since 10-30 | 93 | 238 |
| Visits from a shared link | what sharing brings | 20 | 38 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 26 Oct | 13 | 15% | - | 23% | - |
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | ... | ... |
| 16 Nov | 3395 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1565 | ... | ... | ... | ... |
| 30 Nov | 614 | ... | ... | ... | ... |

**Quality**: Web green, iOS red, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | grey: no checks wired yet |

**Plus question** (27 answers, 1 new; 9 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Download offline maps | 9 |
| A richer log of every tree you've collected | 9 |
| Recommended tree walks for a city trip | 8 |
| Seasonal alerts when trees are at their best | 8 |
| Something else | 8 |

**New ambassadors yesterday: 2.** Jona Ç. (Cimadolmo); Kenny R. (Nashville). Each got the mail and the badge automatically; 77 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (3; everything else handled and recorded, 136 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2095 | your call | Reply to our photo question on the Lesaka redwood: the photo was taken by another person in the household, so the photographer's yes is still missing; draft asks for it |
| feedback 2115 | your call | Copenhagen ambassador declines to visit the new Birkerod trees and asks for more Dyrehaven oaks over 5 m girth; suggested reply in drafts, oak wish is his call while own research is paused |
| feedback 2145 | your call | Asks which fig their Fort Lauderdale tree is; not identifiable from their photos, draft asks for a leaf close-up |

Reader judge: 66 agent minutes yesterday, 274 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 12-05 | 12-06 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 101 | 53 | 28 | 23 | 15 | 14 | 19 | **253** |
| New accounts | 19 | 14 | 11 | 13 | 7 | 9 | 17 | **90** |
| Saves | 37 | 51 | 11 | 13 | 4 | 4 | 7 | **127** |
| Android waitlist | 32 | 12 | 7 | 5 | 2 | 1 | 4 | **63** |
| App downloads | 103 | 102 | 53 | 33 | 46 | 25 | – | **362** |
| App deletions | 8 | 13 | 3 | 6 | 5 | 6 | – | **41** |
| App phones | 309 | 325 | 274 | 241 | 239 | 252 | 369 | **1607** |
| Trees opened in the app | 533 | 389 | 408 | 315 | 329 | 269 | 657 | **2900** |
| Trees collected | 5 | 8 | 3 | 5 | 4 | 5 | 11 | **41** |
| Trees sent | 14 | 7 | 14 | 7 | 3 | 5 | 9 | **59** |
| Pin moved | 0 | 1 | 0 | 2 | 2 | 1 | 1 | **7** |
| Written feedback | 5 | 5 | 9 | 7 | 3 | 3 | 6 | **38** |
| Report on a tree | 1 | 4 | 0 | 0 | 0 | 3 | 1 | **9** |
| Collected far from our pin | 1 | 1 | 0 | 0 | 0 | 0 | 0 | **2** |
| Worth-it votes | 8 | 4 | 3 | 7 | 1 | 2 | 17 | **42** |
| Ambassador asks | 0 | 1 | 0 | 0 | 2 | 0 | 1 | **4** |
| Website photos | 0 | 4 | 1 | 7 | 0 | 0 | 0 | **12** |
| iPhone photos | 18 | 11 | 24 | 11 | 16 | 15 | 23 | **118** |
| Android photos | 1 | 1 | 0 | 0 | 0 | 0 | 1 | **3** |
| Tree notes | 4 | 2 | 7 | 6 | 5 | 0 | 4 | **28** |
| Photo likes | 3 | 4 | 3 | 1 | 1 | 0 | 30 | **42** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (4 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-06 | A | A tree in Cimadolmo | - | - | - | hold | - |
| 2026-12-06 | B | The Horse Chestnut of Square Louise Michel | Paris | Horse Chestnut (Aesculus hippo | - | hold | - |
| 2026-12-06 | C | A tree in Cahuzac-sur-Vère | - | - | - | hold | - |
| 2026-12-04 | D | Too Me, Two Yew (Trees) | - | European Yew | - | hold | - |
- From 4 readers: reader A 1, reader B 1, reader C 1, reader D 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-06)

- a session on the Mac should look at those two.
- build 49 can be made once iOS CI is green.
- next Android build carries fix for AbstractMethodError @ LocationManager$ListenerTransport.
- either make that one-line change from a session, or re-calibrate ScreenDepthTests on the newest runtime; the 96 KB figure may be too tight on iOS 26, or a screen from today's sign-in-lines change got deeper.
- the size scan found three more small live reader photos my audit missed: Nottingham ntm_001 lead (640 px, sent through the website, whose form keeps 1600), Akaroa akr_001 lead (667 px, same route)
- one Gmail filter, to:info+verstuurd@ancienttrees.app → skip the inbox, mark as read, label "Beantwoord".

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-06 | E | Pine Island, Derryclare Lough | Connemara | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/connemara/pine-island-derryclare-lough) |
| 12-06 | F |  | ? | a reader's photograph, published | not live yet |
| 12-05 | G |  | ? | a reader's photograph, published | not live yet |
| 12-05 | H | The Judas Tree of Mélykút Church Hill | Mélykút | a reader's photograph, published | [live](https://ancienttrees.app/melykut/judas-tree-of-melykut-church-hill) |
| 12-05 | D |  | ? | a reader's photograph, published | not live yet |
| 12-05 | I | The Myrtle Beech of Maits Rest | Apollo Bay | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/apollo-bay/myrtle-beech-of-maits-rest) |
| 12-05 | J |  | ? | a reader's photograph, published | not live yet |
| 12-05 | J |  | ? | a reader's photograph, published | not live yet |
| 12-05 | K |  | ? | a reader's photograph, published | not live yet |
| 12-05 | L |  | ? | a reader's photograph, published | not live yet |
| 12-05 | M | The Holm Oaks of Giardini del Frontone | Perugia | a reader's photograph, published | [live](https://ancienttrees.app/perugia/holm-oaks-of-giardini-del-frontone) |
| 12-05 | N | The Mesdag Garden Oak | The Hague | a reader's photograph, published | [live](https://ancienttrees.app/the-hague/mesdag-garden-oak) |
| 12-05 | O |  | ? | a reader's photograph, published | not live yet |
| 12-05 | P |  | ? | a reader's photograph, published | not live yet |
| 12-06 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-06 | R |  | ? | a reader's photograph, published | not live yet |
| 12-06 | S |  | ? | a reader's photograph, published | not live yet |
| 12-06 | T | Alexandria Bicentennial Sweet Gum | Washington DC | a reader's photograph, published | [live](https://ancienttrees.app/washington-dc/alexandria-bicentennial-sweet-gum) |
| 12-06 | U | The Oldest Plane of Bahçeköy | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/oldest-plane-of-bahcekoy) |
| 12-06 | V |  | ? | a reader's photograph, published | not live yet |
| 12-06 | U | The Ahtapot Çınar | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/ahtapot-cnar) |
| 12-06 | A |  | ? | a reader's photograph, published | not live yet |
| 12-06 | A | The Black Poplar of San Michele di Piave | Cimadolmo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cimadolmo/black-poplar-of-san-michele-di-piave) |
| 12-06 | W | The Fig in Manaccan Church Wall | Manaccan | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/manaccan/fig-in-manaccan-church-wall) |
| 12-06 | W | The Monterey Cypress over the Creek | Manaccan | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/manaccan/monterey-cypress-over-the-creek) |
| 12-06 | X | The Rijksmuseum Poplar | Amsterdam | a reader's photograph, published | [live](https://ancienttrees.app/amsterdam/rijksmuseum-poplar) |
| 12-06 | Y | The Old Plane of Quai de la Bruche | Strasbourg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/strasbourg/old-plane-of-quai-de-la-bruche) |
| 12-06 | Z | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-06 | A1 | The Hollow Beech of Hampstead Heath | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/hollow-beech-of-hampstead-heath) |
| 12-06 | B1 | The Japanese Oak in Jephson Gardens | Royal Leamington Spa | a reader's photograph, published | [live](https://ancienttrees.app/leamington-spa/japanese-oak-in-jephson-gardens) |
| 12-06 | C1 | The Tulip Trees of Nolenspark | Maastricht | a reader's photograph, published | [live](https://ancienttrees.app/maastricht/tulip-trees-of-nolenspark) |
| 12-06 | D1 | Waverley Abbey Yew | Farnham | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/farnham/waverley-abbey-yew) |
| 12-06 | E1 |  | ? | a reader's photograph, published | not live yet |
| 12-06 | F1 | The Camperdown Elm | New York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/new-york/camperdown-elm) |
| 12-06 | Z | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-05 | Q | cnx_003 (The Bodhi Tree at Sunset) | Chiang Mai | a reader's feedback changed the page | - |
| 12-05 | T | Alexandria Bicentennial Sweet Gum | Washington DC | a reader's correction changed the page | - |
| 12-06 | B1 | The Japanese Oak in Jephson Gardens | Royal Leamington Spa | a reader's correction changed the page | - |
- From 30 readers: reader A 2, reader B1 2, reader J 2, reader Q 2, reader T 2, reader U 2, reader W 2, reader Z 2, reader A1 1, reader C1 1, reader D 1, reader D1 1, reader E 1, reader E1 1, reader F 1, reader F1 1, reader G 1, reader H 1, reader I 1, reader K 1, reader L 1, reader M 1, reader N 1, reader O 1, reader P 1, reader R 1, reader S 1, reader V 1, reader X 1, reader Y 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-06 | 906AA288-77BA-41D3-8A2A-523401D251C1 | Hong Kong | - | lead | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-05 | The Master Oak | London | - | hold | - |
| 2026-12-04 | Deans Oak | - | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-03 | 6A06D1A7-9B3C-4251-A370-29725A684E93 | Toba | - | lead | - |
| 2026-12-03 | The Raincliffe Woods Beech | Scarborough | - | hold | - |
| 2026-12-03 | The Raincliffe Woods Beech | Scarborough | - | hold | - |
| 2026-12-03 | The Wingnut of the Ranelagh Garden | Paris | - | reject | - |
| 2026-12-03 | The Moreton Bay Fig of Santa Barbara | Santa Barbara | - | hold | - |
| 2026-12-03 | The Sequoia of the Palacio de Navarra | Pamplona | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** bedford, ny (2 times), bolo (2 times), purley (2 times), 02067, berlin, bosto, brist, calabria, carpi, copen, england, foligno, frankfurt, goth, imola, it, lucc, maast, marcianise, rome.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 6 | crash | 1.0.5 (47) | (no AncientTrees frame) | 2 | 2026-12-01 | fixed in build 48, released |
| 2 | hang | 1.0.6 (48) | main (AncientTreesApp.swift:0) | 1 | 2026-12-05 | no code fix yet |

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 828 | 253 |
| map | 231 | 121 |
| my-trees | 77 | 23 |
| feed | 58 | 15 |
| discover/more-near-you | 26 | 8 |
| feed/person | 25 | 5 |
| discover/index | 20 | 6 |
| discover/trending | 13 | 7 |
| discover/person | 13 | 1 |
| map/treeMap | 12 | 3 |
| discover/collection | 8 | 4 |
| link | 8 | 3 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 28 | 9 |
| cities | 17 | 15 |
| records | 16 | 14 |
| trending | 13 | 7 |
| best | 7 | 6 |
| visitors | 6 | 4 |
| countries | 3 | 3 |
| lists | 2 | 2 |
| islands | 1 | 1 |
| species | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-27 | 24 | 52 | 46.2% | 11.2 |
| 11-28 | 17 | 57 | 29.8% | 26.8 |
| 11-29 | 25 | 70 | 35.7% | 20.5 |
| 11-30 | 24 | 76 | 31.6% | 25.0 |
| 12-01 | 5 | 49 | 10.2% | 32.0 |
| 12-02 | 10 | 49 | 20.4% | 23.9 |
| 12-03 | 5 | 39 | 12.8% | 28.4 |
| 12-04 | 11 | 42 | 26.2% | 16.9 |
| 12-05 | 4 | 45 | 8.9% | 28.2 |
| 12-06 *partial* | 13 | 42 | 31.0% | 23.6 |
| **window** | **138** | **521** | **26.5%** | |
- Top queries (10d): ancient trees app (i158, p1); ancient trees (i17, p25); ancient tree (i14, p65); ancient trees map (i4, p4); ancienttrees.app (i1, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-30 | 247 | 11 | 4.5% |
| 12-01 | 291 | 11 | 3.8% |
| 12-02 | 290 | 10 | 3.4% |
| 12-03 | 290 | 4 | 1.4% |
| 12-04 | 269 | 7 | 2.6% |
| 12-05 | - | - | 0.0% |
| 12-06 | - | - | 0.0% |
| **7 days** | **1387** | **43** | **3.1%** |
- Week before: 1558 impressions, 60 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

**Monday: the slow tables.** They rarely change a day's decision, so they come once a week.

**Website actions, ever** (the events table begins 2026-08-01, when the funnel was repaired; a zero has never fired at all)

| Action | Ever |
|---|---:|
| search-home | 195 |
| app-cta | 194 |
| signin-open | 51 |
| search-bar | 39 |
| waitlist-submit | 36 |
| home-fav | 35 |
| search-explore | 26 |
| home-visitors | 23 |
| home-country | 21 |
| visitors-page | 21 |
| share_arrived | 18 |
| search-none-home | 17 |
| app-open | 17 |
| search-bar-m | 11 |
| search-empty-home | 9 |
| feed-grid | 8 |
| home-oldest | 8 |
| directions | 7 |
| share_tapped | 7 |
| signin-done | 7 |
| tree-photo-sent | 7 |
| search-none-bar | 6 |
| suggestion-submit | 6 |
| search-empty-explore | 5 |
| search-none-explore | 5 |
| signin-oauth | 5 |
| signin-link-sent | 4 |
| visit | 4 |
| home-dir-tree | 2 |
| home-dir-species | 1 |
| home-dir-city | 1 |
| home-dir-collection | 1 |
| save | 1 |
| search-none-bar-m | 1 |
| worthit-worth it | 1 |
| worthit-not worth it | 0 |
| **all** | **800** |

**App events, ever** (measured since 2026-08-30)

| What | Ever |
|---|---:|
| app_open | 17688 |
| tab | 9892 |
| tree_opened | 28008 |
| directions | 746 |
| tree_saved | 1281 |
| tree_visited | 518 |
| sighting_recorded | 1202 |
| sync_skipped | 0 |
| sync_failed | 11 |
| location | 9337 |
| pin_tapped | 5539 |
| map_moved | 1110 |
| share_tapped | 589 |
| app_exit_counts | 528 |
| app_exit_abnormal | 191 |
| plus-open | 183 |
| discover_tap | 104 |
| $rageclick | 91 |
| $exception | 40 |
| feed_filter | 37 |
| pin_dropped | 33 |
| plus-answer | 20 |
| feed_layout | 16 |
| plus-tellme | 6 |
| app_crash_note | 1 |
| **all** | **77171** |

**What readers told us** (7 days, structure only; the words stay in the database)

| Day | Tree | What | Note | From | Outcome |
|---|---|---|---|---|---|
| 11-30 | 5E4CD77C-C4A1-429F-8504-11E89B2364 | tree sent in | - | 7933 | - |
| 11-30 | The Amur Cork Trees and Crimean Li | correction sent in | 18 chars, read it in the database | 7e2e | holds |
| 11-30 | 9E21DE48-28A6-4542-AFEB-C6ECEBF823 | tree sent in | 17 chars, read it in the database | c020 | - |
| 11-30 | F8813380-F188-4DB3-AAC6-B936FFDD42 | tree sent in | - | cd40 | - |
| 11-30 | 4DF67EC7-5FFB-47D3-926F-227298BF26 | tree sent in | - | cd40 | - |
| 11-30 | C5A401E5-DE41-4982-9114-587FFFB14F | tree sent in | - | cd40 | - |
| 11-30 | 79B43F0C-4EE3-4174-8F8F-DD20E37C9E | tree sent in | 181 chars, read it in the database | cd40 | - |
| 11-30 | 94210788-0477-4F73-85B6-D3CC0F417D | tree sent in | 317 chars, read it in the database | cd40 | - |
| 11-30 | F40ED7CF-13D6-4480-8959-A3675EAD45 | tree sent in | - | cd40 | - |
| 11-30 | 6D933C25-008F-462C-9585-724E482542 | tree sent in | 96 chars, read it in the database | a369 | - |
| 11-30 | B859FB14-B1A6-4E57-9E40-1641EB16DF | tree sent in | 134 chars, read it in the database | a369 | - |
| 11-30 | 9E21DE48-28A6-4542-AFEB-C6ECEBF823 | Hi there
Thanks for the email.
I d | - | c020 | - |
| 11-30 | EFA223BB-5D9B-4BA1-A60B-D46503C642 | tree sent in | - | 5f37 | - |
| 11-30 | New Orleans | ﻿Two suggestions - your burled liv | - | c9cb | holds |
| 11-30 | 1468CEDD-7185-4735-9134-DE8780782B | tree sent in | - | 04e6 | - |
| 11-30 | 666AD0D1-6C04-4C05-AE11-9BB93C93FC | tree sent in | - | 760b | - |
| 11-30 | 1468CEDD-7185-4735-9134-DE8780782B | Tnx,

The tree is part of a small  | - | 04e6 | - |
| 11-30 | 004F8E8C-EA19-4DF7-9C02-0B109CE375 | tree sent in | 297 chars, read it in the database | 0e4f | - |
| 11-30 | 6ED24AC9-D565-41D9-8D7B-4D702B3B2A | Hi!

While I’m honored to be asked | - | 0f89 | - |
| 11-30 | AF6E0585-3276-4821-89A8-5331C55FB9 | report | 184 chars | 8799 | holds |
| 11-30 | The Town Hall Plane | correction sent in | 168 chars, read it in the database | 8799 | holds |
| 12-01 | The Myrtle Beech of Maits Rest | correction sent in | 170 chars, read it in the database | f193 | changed |
| 12-01 | war_038 (The Silver Maple of Jazdó | report | 45 chars | d91e | holds |
| 12-01 | 0A3FB00C-1D03-4F95-BEBC-E5A08EA7B2 | report | 163 chars | 86c2 | holds |
| 12-01 | New Orleans | Close enough, thanks 👍🏻
Sent from  | - | c9cb | - |
| 12-01 | 1AA0A017-3D93-4520-84A1-8B8CC0C06B | tree sent in | - | 2708 | - |
| 12-01 | chestnut | Hello,
Here’s the beech photos - t | - | 4a39 | - |
| 12-01 | ulv_002 (The Conishead Priory Doug | report | 71 chars | aabf | holds |
| 12-01 | ulv_001 (The Conishead Priory Ceda | report | 113 chars | aabf | holds |
| 12-01 | The Centenary Trees of Parque de l | Hi Hidde,

Thanks for the email an | 474 chars | 8e14 | - |
| 12-01 | Fort Lauderdale | ambassador request | - | 0fb5 | - |
| 12-01 | Fort Lauderdale | Hidde Hello !

This is ai wonderfu | 327 chars | 0fb5 | - |
| 12-01 | Algerian Oak, Quercus canariensis | tree sent in | 13 chars, read it in the database | 9891 | changed |
| 12-01 | Bunya Pine, Araucaria bidwillii | tree sent in | 43 chars, read it in the database | 9891 | changed |
| 12-01 | 803EB2F3-6367-4D67-BEFE-146A0B5D26 | Hi Hidde
Sorry I got the wrong tre | - | b888 | - |
| 12-01 | A tree near Katikati | correction sent in | 88 chars, read it in the database | 23b6 | holds |
| 12-01 | 00B36E53-2BB4-4E42-99F4-17F55656A3 | tree sent in | 181 chars, read it in the database | 23b6 | - |
| 12-01 | Moreton Bay Fig, Ficus macrophylla | tree sent in | 79 chars, read it in the database | 9891 | changed |
| 12-01 | Montezuma Cypress, Taxodium mucron | tree sent in | 46 chars, read it in the database | 9891 | - |
| 12-01 | Bunya Pine, Araucaria bidwillii | tree sent in | 122 chars, read it in the database | 9891 | changed |
| 12-02 | 98D3E6AE-DDD2-431F-85A2-A568A79E92 | tree sent in | - | 3471 | - |
| 12-02 | 7C5A5865-9794-42A4-A6D6-0BB5BFD8F6 | tree sent in | 213 chars, read it in the database | 3471 | - |
| 12-02 | 16E302DD-B61E-4BAA-AEE0-7EBA6DB119 | tree sent in | 242 chars, read it in the database | 3471 | - |
| 12-02 | D154AD48-C150-4631-AD2C-F192DA0206 | tree sent in | - | 3471 | - |
| 12-02 | 15B3A213-9994-4F86-B40C-F998BB37F9 | tree sent in | 116 chars, read it in the database | 3471 | - |
| 12-02 | 63EEC9CD-4E93-48AA-AE82-1E0C573A13 | tree sent in | - | 3471 | - |
| 12-02 | F47C0134-83C3-465D-838A-905E0255EE | tree sent in | - | 51bb | - |
| 12-02 | 5A45A927-D0A0-4637-8A8C-CD89121DC0 | tree sent in | - | 51bb | - |
| 12-02 | 9F1D5397-326D-4937-87C6-A61C8AF986 | tree sent in | - | 51bb | - |
| 12-02 | - | Hi, it seems like I still can't ad | - | dfbc | - |
| 12-02 | 91A05164-37FB-4D24-B428-ECC2C8A9BD | tree sent in | 41 chars, read it in the database | 8e6b | - |
| 12-02 | 457844D5-B93C-4483-8BCE-F79993D18A | tree sent in | - | 4d68 | - |
| 12-02 | The Knobbly Chestnut Oak of Willis | correction sent in | 24 chars, read it in the database | 3471 | holds |
| 12-02 | The Queen White Oak of Springton M | correction sent in | 24 chars, read it in the database | 3471 | holds |
| 12-02 | E42A929E-26DD-4A6E-9278-3A8915A434 | tree sent in | 271 chars, read it in the database | 3471 | - |
| 12-02 | The Burled Sycamore of Circular Av | correction sent in | 58 chars, read it in the database | 3471 | holds |
| 12-02 | B3F9F6CC-5523-439F-87CB-33E086EF8E | tree sent in | - | 4d68 | - |
| 12-02 | - | Hello, I've joined the group.  The | - | no acct | - |
| 12-02 | - | Thanks, I've got it installed now  | - | no acct | - |
| 12-02 | 00B36E53-2BB4-4E42-99F4-17F55656A3 | Thanks. Im happy to be an ambassad | - | 23b6 | - |
| 12-02 | 821B2734-40A3-40E3-B9D9-B974E28CAC | tree sent in | 132 chars, read it in the database | 5ece | - |
| 12-02 | Fort Lauderdale | Hidde,
Some people are wondering a | - | 0fb5 | - |
| 12-02 | - | I can’t be the ambassador for Salt | - | 6d28 | - |
| 12-03 | - | Hi Hidde!

Thank you for the updat | - | 0b2c | - |
| 12-03 | 1DC1C0E5-DAD1-4B2C-B752-3DEE805FF6 | tree sent in | - | ca81 | - |
| 12-03 | 6A06D1A7-9B3C-4251-A370-29725A684E | tree sent in | - | ca81 | - |
| 12-03 | - | Hello,
As I am interested in ancie | - | c05d | - |
| 12-03 | E9916415-757B-4D0C-A276-76DF57F500 | tree sent in | 14 chars, read it in the database | 07ea | - |
| 12-03 | FDF8FB9E-0FEB-4326-98BF-699BD2300E | tree sent in | 38 chars, read it in the database | 07ea | - |
| 12-03 | - | Thank you.
I have just had a quick | 230 chars | 8707 | - |
| 12-03 | chestnut | Hello Hidde,
I've tried adding the | - | 4a39 | - |
| 12-03 | undefined (undefined) | correction sent in | 90 chars, read it in the database | 6bc9 | changed |
| 12-03 | 11ACB5FA-1851-45F0-A658-5A55ECA408 | tree sent in | - | 0941 | - |
| 12-03 | - | There are several that I can add i | - | 6d28 | - |
| 12-03 | 43.249399375867824, -1.76442451676 | tree sent in | 54 chars, read it in the database | 25ac | open_question |
| 12-03 | The Zaandam wingnut | Great, thanks!
Can't use the app y | 630 chars | 9bad | - |
| 12-03 | - | Hi Hidde!

That's great to hear! I | - | 0b2c | - |
| 12-03 | European Beech near Bergamo | correction sent in | 90 chars, read it in the database | 0941 | holds |
| 12-03 | 106CA84B-97B8-4142-9103-CA781DE917 | tree sent in | - | 8799 | - |
| 12-04 | Atlanta | ambassador request | - | e837 | - |
| 12-04 | 43.249399375867824, -1.76442451676 | Hi, It was taken by my wife & she  | - | 25ac | - |
| 12-04 | B19C636E-ECB0-4DB0-8D3E-5487D853E5 | Hi Hidde,
I’ve downloaded the new  | 88 chars | 7e0c | - |
| 12-04 | Utrecht | ambassador request | - | 05a1 | - |
| 12-04 | Plantation Woods Senegal mahogany | correction sent in | 92 chars, read it in the database | 0fb5 | holds |
| 12-04 | Plantation Woods Senegal mahogany | correction sent in | 91 chars, read it in the database | 0fb5 | changed |
| 12-04 | 4DE08174-116D-4E18-8191-542676A45E | tree sent in | - | 0fb5 | - |
| 12-04 | - | Hi
Thanks for Your message.
Unfort | 864 chars | no acct | - |
| 12-04 | C79D68FA-B761-4EA7-AF30-E20FE329BC | tree sent in | 12 chars, read it in the database | c166 | - |
| 12-04 | 9599741C-39BD-4976-B695-3390424A14 | tree sent in | - | c166 | - |
| 12-05 | cnx_003 (The Bodhi Tree at Sunset) | report | dead or gone | 7e27 | changed |
| 12-05 | 4DE08174-116D-4E18-8191-542676A45E | Hello there Ancient Tree Team,

Th | - | 0fb5 | - |
| 12-05 | 27FA75D2-BA3E-4062-A2AD-764A0EB49A | tree sent in | - | bd16 | - |
| 12-05 | 4228C0E1-FA01-4812-884C-0FA4AAD146 | report | 129 chars | 21da | holds |
| 12-05 | A5269F21-5A21-4268-8504-5A3EF7A250 | report | 113 chars | 21da | holds |
| 12-05 | 9B46A891-EDD7-4D57-A5B4-BC81442857 | tree sent in | 29 chars, read it in the database | 887d | - |
| 12-05 | F104BD47-5F3A-47DF-B794-3FA042F14D | tree sent in | 17 chars, read it in the database | 95de | - |
| 12-05 | - | I would enjoy being the Ancient Tr | - | 5387 | - |
| 12-05 | Alexandria Bicentennial Sweet Gum | correction sent in | 91 chars, read it in the database | b519 | changed |
| 12-05 | 667E8095-0716-4AD9-8D36-C8347A5711 | tree sent in | 207 chars, read it in the database | 586c | - |
| 12-05 | ACB5FF2D-7C18-4736-8F6C-CE8E2A91F0 | tree sent in | 122 chars, read it in the database | b75c | - |
| 12-05 | - | Hiii. Oh my. I didn't know I sent  | - | b519 | - |
| 12-06 | FA3EBD10-6ED5-4987-AC09-DD6C65B32F | tree sent in | - | 7e27 | - |
| 12-06 | D41E52DF-B380-4248-9B69-23C41BC49A | tree sent in | 276 chars, read it in the database | e364 | - |
| 12-06 | 3C8435E1-77DA-4C8D-9CB9-96184D5364 | report | 209 chars | 5e37 | holds |
| 12-06 | 906AA288-77BA-41D3-8A2A-523401D251 | tree sent in | 367 chars, read it in the database | e364 | - |
| 12-06 | D7F337EC-7408-4069-B3BF-1387C06DDB | tree sent in | 56 chars, read it in the database | fc73 | - |
| 12-06 | 5B80331B-FC1A-4CE5-AC3B-FDA8D7596C | tree sent in | - | 2daf | - |
| 12-06 | 42BF3F13-EEDA-46C9-A088-6009B81F75 | tree sent in | - | 2daf | - |
| 12-06 | 18D7C2A5-5CCA-46B6-B74E-C8ED2253E6 | tree sent in | - | 2daf | - |
| 12-06 | - | Yeh feel free to put those up.
Tha | 49 chars | 27c8 | - |
| 12-06 | 4DE08174-116D-4E18-8191-542676A45E | Hidde Hi,
I did take a photo the d | - | 0fb5 | - |
| 12-06 | lon_052 (The Gnarled Beech of Hamp | correction sent in | 80 chars, read it in the database | d118 | holds |
| 12-06 | The Japanese Oak in Jephson Garden | correction sent in | 91 chars, read it in the database | b888 | changed |
| 12-06 | 4B2EDBE1-5C4B-45D3-882D-1D2BF1F298 | tree sent in | - | 2d59 | - |
| 12-06 | E59C1AE6-94D2-4918-901D-33503380DF | tree sent in | - | bb34 | open_question |
| 12-06 | 4FE1CB00-E56F-42E1-8C89-EC11BC883F | Yes, I took it.
Deb Gilpin
608-616 | - | 5142 | - |
| 12-06 | Cimadolmo | ambassador request | - | 2daf | - |
| 12-06 | - | Thank you, Hidde! I look forward t | - | 0b2c | - |
| 12-06 | - | Ok. Thanks!! I love this app 💕

“W | - | b519 | - |

- 3 arrived signed out, so they cannot be told apart.
- 116 rows from 61 accounts.

**App Store downloads** (Apple's own count, not PostHog)

| Day | Downloads |
|---|---:|
| 2026-11-28 | 69 |
| 2026-11-29 | 144 |
| 2026-11-30 | 103 |
| 2026-12-01 | 102 |
| 2026-12-02 | 53 |
| 2026-12-03 | 33 |
| 2026-12-04 | 46 |
| 2026-12-05 | 25 |
| **8 days** | **575** |
- First-time downloads only, which is what App Store Connect's Trends screen counts; redownloads and updates are not in this table.

**Where the downloads came from** (7 days, Apple's attribution)

| Came from | Via | Downloads |
|---|---|---:|
| App Store search | - | 406 |
| Web referrer | - | 102 |
| App referrer | - | 64 |
| App Store browse | - | 3 |
| **window** | | **575** |
- Countries: IT (158); CA (126); US (110); GB (38); NL (31); IN (19)
- Apple's own source split, first-time downloads only. "Web referrer" with our own domain is the site's app page; "App Store search" is somebody who typed into the store. "Unavailable" is Apple's word for a source it could not attribute.

**Bing's index** (pages crawled and in index, Bing Webmaster Tools)

| Day | Pages crawled | Pages in index |
|---|---:|---:|
| 11-30 | 173 | 5247 |
| 12-01 | 346 | 5275 |
| 12-02 | 201 | 5275 |
| 12-03 | 193 | 5307 |
| 12-05 | 234 | 5360 |
| 12-06 | 442 | 5409 |
- In index the week before: 5218.

**Who they are** (full cut, Mondays)
Audience, 28 days of search (1284 clicks, 4048 impressions):
- Countries: ita c623/i1032; gbr c164/i448; aus c90/i221; usa c58/i440; deu c46/i184
- Devices: MOBILE c1069/i2671; DESKTOP c198/i1315; TABLET c17/i62
- Landing pages: / c1222/i1997; /app c4/i44; /explore c4/i42; /it c3/i27; /es/alicante c2/i4
- Search language (top 100 named queries, crude match, most clicks are in queries Google withholds): English 46q c1009/i1488; unclassified 46q c14/i68; Spanish 3q c0/i10; German 2q c0/i2; Italian 1q c0/i1; French 1q c0/i1; Polish 1q c0/i1

**Google Analytics** (last 7 days, visitors who accepted cookies)

| Day | People | New | Returning | Visits | Pageviews | Engaged visits |
|---|---:|---:|---:|---:|---:|---:|
| 11-30 | 101 | 92 | 9 | 153 | 415 | 86 |
| 12-01 | 53 | 43 | 10 | 94 | 208 | 53 |
| 12-02 | 28 | 23 | 5 | 55 | 157 | 23 |
| 12-03 | 23 | 16 | 7 | 48 | 140 | 22 |
| 12-04 | 15 | 9 | 6 | 41 | 82 | 18 |
| 12-05 | 14 | 9 | 5 | 33 | 82 | 20 |
| 12-06 | 19 | 13 | 6 | 32 | 81 | 16 |
| **window** | | **205** | | **456** | **1165** | **238** |
- People per day are not summed: one person on two days is one person, and GA counts them once per day.
- Coming back (28 days): 130 returning against 532 new, 20% of the people GA saw.

| Page | Pageviews | People |
|---|---:|---:|
| / | 347 | 138 |
| /explore | 247 | 117 |
| /visitors | 51 | 4 |
| /feed | 22 | 3 |
| /countries | 14 | 13 |
| /profile | 14 | 1 |
| /rome | 13 | 6 |
| /cities | 11 | 9 |
| /canada | 10 | 4 |
| /port-renfrew/big-lonely-doug | 10 | 9 |

| Came from | Visits | People |
|---|---:|---:|
| (direct) / (none) | 285 | 142 |
| ctvnews.ca / referral | 39 | 15 |
| google / organic | 30 | 21 |
| accounts.google.com / referral | 28 | 4 |
| theguardian.com / referral | 23 | 14 |
| substack / email | 18 | 13 |
| ecosia.org / organic | 5 | 2 |
| trae.dk / referral | 5 | 1 |
- GA sees only visitors who pressed Accept on the cookie bar; read it as a sample.

Backlinks (watched pages):
| Site | Links to | rel | First seen |
|---|---|---|---|
| getlisbon.com | /lisbon | followed | 2026-09-08 |
| getlisbon.com | /pt/lisbon | followed | 2026-09-08 |
| www.baumkunde.de | /copenhagen | followed | 2026-09-26 |
| www.baumkunde.de | /rogalin/russ-oak | followed | 2026-09-26 |
| wilder.pt | / | followed | 2026-10-24 |
5 linking page(s), 5 followed. Checked by fetching the page: a link with rel="noreferrer" never appears in the referrer table, so these two lines measure different things and neither replaces the other. Unknown links stay a manual read of Search Console's Links report. This run read 6 of 12 fetched (6 unreachable), out of 28 watched pages.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-06T00:09 | 7.1 | 0 | 7 | 0 | - |
| 12-06T01:25 | 3.5 | 0 | 4 | 0 | - |
| 12-06T05:29 | 4.7 | 0 | 6 | 0 | - |
| 12-06T07:49 | 3.7 | 0 | 4 | 0 | - |
| 12-06T09:46 | 4.0 | 1 | 10 | 2 | Swaraj Dweep +1 |
| 12-06T13:51 | 5.2 | 0 | 7 | 0 | - |
| 12-06T16:30 | 7.0 | 0 | 8 | 1 | Madeira |
| 12-06T18:29 | 4.6 | 0 | 5 | 0 | - |
| 12-06T20:31 | 4.6 | 0 | 6 | 2 | - |
| 12-06T22:31 | 5.4 | 0 | 4 | 1 | Barcelona |
| **10 runs** | **50** | **1** | **61** | | |

- 9 of 10 produced no trees; 1 to 2 commands refused per run; last build that went live: 0h ago.

**What they made**

- reader judge: a reader's thank-you filed, nothing else waiting
- Enrichment batch 2: 10 pin gaps recorded as dead ends; LOG
- Enrichment: bcn_019 pin and register from OSM and the Ajuntament; LOG the iOS layout drift
- Record when each page last changed
- Reader judge: a leaf close-up of the Fort Lauderdale root-mat fig (ftl_017) into its gallery
- Record when each page last changed
- Record when each page last changed
- reader judge: a reader's photograph leads the Camperdown Elm
- reader judge: an ambassador's thank-you filed, nothing else waiting
- Android: LocationListener as an object, not a lambda (AbstractMethodError on Android 9, build 5), with its catch and answer
- Readers' accounts: deleted ones unlinked, form trees moved onto their senders' accounts
- Record when each page last changed
- reader judge: the Daintree strangler fig photo back up, its reader confirmed they took it (cc-003)
- reader judge: a gnarled tree near Cahuzac-sur-Vère held not_public, reader asked whether a path passes it

Machine: 12 chain attempts yesterday, 12 got real work time (~121 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c127/i322); /montreal (c1/i15); /tangier/moreton-bay-fig-of-the-mendoubia (c1/i4); /munich (c1/i3); /cadiz/pohutukawa-of-parque-genoves (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'non la trovo' (i3, p1)
    - 'ancienttrees.app' (i1, p1)
    - 'dove la scarico' (i1, p2)
    - 'acient trees' (i1, p9)
    - 'ancestral trees' (i1, p70)
    - 'angeloak' (i1, p85)
    - 'app news' (i1, p1)
    - 'barlind tre' (i1, p89)
    - and 1 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 295 | 9 | 24 | 0.08 | 1 |
| Not yet rich | 595 | 13 | 31 | 0.05 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| montreal | 1 | 15 | 6.7% | 60.4 | 0.4% | montreal trees (i2, p80) |
| malaga | 0 | 11 | 0.0% | 91.9 | 0.4% | árboles históricos de málaga (i11, p92) |
| tenerife | 0 | 11 | 0.0% | 76.9 | 0.4% | dragon tree tenerife age (i2, p70) |
| paris | 0 | 10 | 0.0% | 41.1 | 0.4% | paris trees (i2, p84) |

- Plus 255 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 3 people in 7 days, 0 of them got in afterwards.

## 2026-12-05 (previous UTC day)

**Today: an android waitlist signup arrived yesterday (2450 total); 5 tree submissions and 3 feedback reports arrived yesterday (824 submissions of every kind in all); 9 accounts were opened yesterday (1304 accounts in all).**

**North star: 459 people have uploaded a tree or photo of their own (+52 this week); 82 of them did it on more than one day (+15). 886 of 5313 trees have a photograph of their own (+59 this week); 1057 only a stock photo, 3370 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 248 | 273 |
| ... of which from search | every search engine | 29 | 80 |
| ... from Google | Google's recovery | 19 | 69 |
| ... from Bing | Bing | 5 | 4 |
| Website visitors who came back | people who stay | 72 | 62 |
| App downloads (first-time) | people | 550 | 2002 |
| New accounts | people | 98 | 294 |
| Phones back within 30 days | people who stay | 8 of 16 | 14 of 36 |
| Trees saved to Want to go | intent | 135 | 473 |
| Trees collected | goal 1: stood at a tree | 136 | 261 |
| Readers' contributions | data: trees, photos, corrections | 190 | 403 |
| Worth-it votes | one tap, not a contribution | 40 | 68 |
| Shares (app and web) | word of mouth, since 10-30 | 103 | 247 |
| Visits from a shared link | what sharing brings | 22 | 49 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 19 Oct | 39 | 15% | 100% of 1 | 10% | 0% of 1 |
| 26 Oct | 13 | 15% | - | 23% | - |
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | ... | ... |
| 16 Nov | 3395 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1565 | ... | ... | ... | ... |

**Quality**: Web green, iOS green, Android grey, Backup green. Nothing wrong seen; not read: page speed (needs a PageSpeed key); security alerts (off in GitHub settings).

**Plus question** (26 answers, 0 new; 9 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Download offline maps | 8 |
| Recommended tree walks for a city trip | 8 |
| Seasonal alerts when trees are at their best | 8 |
| Something else | 8 |

**Fixed since 3 Dec: 1.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 4 Dec | Web | My trees on /account: trees sent through the website form (submissions) have no ⋯ / Edit tree and no way to add a photo afterwards; Edit... | a person | yes |

**New ambassadors yesterday: 1.** Rooted Pine 0518 (Lyon). Each got the mail and the badge automatically; 76 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (3; everything else handled and recorded, 131 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2095 | your call | Reply to our photo question on the Lesaka redwood: the photo was taken by another person in the household, so the photographer's yes is still missing; draft asks for it |
| feedback 2115 | your call | Copenhagen ambassador declines to visit the new Birkerod trees and asks for more Dyrehaven oaks over 5 m girth; suggested reply in drafts, oak wish is his call while own research is paused |
| feedback 2145 | your call | Asks which fig their Fort Lauderdale tree is; not identifiable from their photos, draft asks for a leaf close-up |

Reader judge: 47 agent minutes yesterday, 240 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-29 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 12-05 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 60 | 101 | 53 | 28 | 23 | 15 | 14 | **294** |
| New accounts | 25 | 19 | 14 | 11 | 13 | 7 | 9 | **98** |
| Saves | 14 | 37 | 51 | 11 | 13 | 4 | 5 | **135** |
| Android waitlist | 24 | 32 | 12 | 7 | 5 | 2 | 1 | **83** |
| App downloads | 144 | 103 | 102 | 53 | 33 | 46 | – | **481** |
| App deletions | 7 | 8 | 13 | 3 | 6 | 5 | 6 | **48** |
| App phones | 347 | 309 | 324 | 273 | 241 | 237 | 249 | **1549** |
| Trees opened in the app | 606 | 533 | 388 | 408 | 315 | 329 | 269 | **2848** |
| Trees collected | 23 | 5 | 8 | 3 | 5 | 4 | 5 | **53** |
| Trees sent | 8 | 14 | 7 | 14 | 7 | 3 | 5 | **58** |
| Pin moved | 3 | 0 | 1 | 0 | 2 | 2 | 1 | **9** |
| Written feedback | 4 | 5 | 5 | 9 | 7 | 3 | 3 | **36** |
| Report on a tree | 0 | 1 | 4 | 0 | 0 | 0 | 3 | **8** |
| Collected far from our pin | 0 | 1 | 1 | 0 | 0 | 0 | 0 | **2** |
| Worth-it votes | 15 | 8 | 4 | 3 | 7 | 1 | 2 | **40** |
| Ambassador asks | 0 | 0 | 1 | 0 | 0 | 2 | 0 | **3** |
| Website photos | 0 | 0 | 4 | 1 | 7 | 0 | 0 | **12** |
| iPhone photos | 19 | 18 | 11 | 24 | 11 | 16 | 15 | **114** |
| Android photos | 13 | 1 | 1 | 0 | 0 | 0 | 0 | **15** |
| Tree notes | 6 | 4 | 2 | 7 | 6 | 5 | 0 | **30** |
| Photo likes | 0 | 3 | 4 | 3 | 1 | 1 | 0 | **12** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (3 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-05 | A | The Fig in Manaccan Church Wall | Manaccan | Common Fig (Ficus carica) | - | hold | - |
| 2026-12-05 | A | The Monterey Cypress over the Creek | Manaccan | Monterey Cypress (Cupressus ma | - | hold | - |
| 2026-12-04 | B | Too Me, Two Yew (Trees) | - | European Yew | - | hold | - |
- From 2 readers: reader A 2, reader B 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-05)

- the same reader is sending photographs through the app again, two weeks after asking for all of theirs to come down.
- draft reply in drafts/reply-reader-2145-2026-12-05.md, asking for a leaf and fig close-up if they walk past again.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-04 | C | The Moreton Bay Fig of Santa Barbara | Santa Barbara | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/santa-barbara/moreton-bay-fig-of-santa-barbara) |
| 12-04 | D | The Sequoia of the Palacio de Navarra | Pamplona | a reader's photograph, published | [live](https://ancienttrees.app/pamplona/sequoia-of-the-palacio-de-navarra) |
| 12-04 | E | The Japanese Cheesewood of the Ciutadella | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/japanese-cheesewood-of-the-ciutadella) |
| 12-04 | F | The Millennial Olives of Azeitao | Azeitao | a reader's photograph, published | [live](https://ancienttrees.app/azeitao/millennial-olives-of-azeitao) |
| 12-04 | G | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-04 | G | Plantation Woods Senegal mahogany | Fort Lauderdale | a reader's photograph, published | [live](https://ancienttrees.app/fort-lauderdale/plantation-woods-senegal-mahogany) |
| 12-04 | H | Oak No. 1577 of Belton Park | Belton | a reader's photograph, published | [live](https://ancienttrees.app/belton/oak-no-1577-of-belton-park) |
| 12-04 | G | Plantation Woods Senegal mahogany | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/plantation-woods-senegal-mahogany) |
| 12-04 | G | Plantation Woods Senegal mahogany | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/plantation-woods-senegal-mahogany) |
| 12-04 | G | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-04 | G | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-04 | G | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-04 | G | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-04 | I | The Big Tree at the Alamo | San Antonio | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/san-antonio/big-tree-at-the-alamo) |
| 12-04 | B | The Master Oak | London | a reader's photograph, published | [live](https://ancienttrees.app/london/master-oak) |
| 12-05 | J |  | ? | a reader's photograph, published | not live yet |
| 12-05 | K | The Judas Tree of Mélykút Church Hill | Mélykút | a reader's photograph, published | [live](https://ancienttrees.app/melykut/judas-tree-of-melykut-church-hill) |
| 12-05 | B |  | ? | a reader's photograph, published | not live yet |
| 12-05 | L | The Myrtle Beech of Maits Rest | Apollo Bay | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/apollo-bay/myrtle-beech-of-maits-rest) |
| 12-05 | M |  | ? | a reader's photograph, published | not live yet |
| 12-05 | M |  | ? | a reader's photograph, published | not live yet |
| 12-05 | N |  | ? | a reader's photograph, published | not live yet |
| 12-05 | O |  | ? | a reader's photograph, published | not live yet |
| 12-05 | P | The Holm Oaks of Giardini del Frontone | Perugia | a reader's photograph, published | [live](https://ancienttrees.app/perugia/holm-oaks-of-giardini-del-frontone) |
| 12-05 | Q | The Mesdag Garden Oak | The Hague | a reader's photograph, published | [live](https://ancienttrees.app/the-hague/mesdag-garden-oak) |
| 12-05 | R |  | ? | a reader's photograph, published | not live yet |
| 12-05 | S |  | ? | a reader's photograph, published | not live yet |
| 12-06 | T |  | ? | a reader's photograph, published | not live yet |
| 12-06 | U |  | ? | a reader's photograph, published | not live yet |
| 12-06 | V |  | ? | a reader's photograph, published | not live yet |
| 12-06 | W | Alexandria Bicentennial Sweet Gum | Washington DC | a reader's photograph, published | [live](https://ancienttrees.app/washington-dc/alexandria-bicentennial-sweet-gum) |
| 12-06 | X | The Oldest Plane of Bahçeköy | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/oldest-plane-of-bahcekoy) |
| 12-04 | G | Plantation Woods Senegal mahogany | Fort Lauderdale | a reader's correction changed the page | - |
| 12-05 | T | cnx_003 (The Bodhi Tree at Sunset) | Chiang Mai | a reader's feedback changed the page | - |
| 12-05 | W | Alexandria Bicentennial Sweet Gum | Washington DC | a reader's correction changed the page | - |
- From 23 readers: reader G 9, reader B 2, reader M 2, reader T 2, reader W 2, reader C 1, reader D 1, reader E 1, reader F 1, reader H 1, reader I 1, reader J 1, reader K 1, reader L 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader R 1, reader S 1, reader U 1, reader V 1, reader X 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-06 | 906AA288-77BA-41D3-8A2A-523401D251C1 | Hong Kong | - | open | - |
| 2026-12-05 | The Master Oak | London | - | hold | - |
| 2026-12-04 | Deans Oak | - | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-03 | 6A06D1A7-9B3C-4251-A370-29725A684E93 | Toba | - | lead | - |
| 2026-12-03 | The Raincliffe Woods Beech | Scarborough | - | hold | - |
| 2026-12-03 | The Raincliffe Woods Beech | Scarborough | - | hold | - |
| 2026-12-03 | The Wingnut of the Ranelagh Garden | Paris | - | reject | - |
| 2026-12-03 | The Moreton Bay Fig of Santa Barbara | Santa Barbara | - | hold | - |
| 2026-12-03 | The Sequoia of the Palacio de Navarra | Pamplona | - | hold | - |
| 2026-12-03 | 106CA84B-97B8-4142-9103-CA781DE91748 | Baarn | - | hold | - |
| 2026-12-02 | A tree in Hangzhou | - | - | hold | - |
| 2026-12-02 | A tree in Hangzhou | - | - | hold | - |

1 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** amst (5 times), ann a (2 times), anchorage, alaska, ber, canada, coesfeld, cop, essen, goteborg, komiza, ontario, oregon, pollino, roma.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 6 | crash | 1.0.5 (47) | (no AncientTrees frame) | 2 | 2026-12-01 | fixed in build 48, released |
| 2 | hang | 1.0.6 (48) | main (AncientTreesApp.swift:0) | 1 | 2026-12-05 | no code fix yet |

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 523 | 166 |
| map | 167 | 88 |
| feed | 58 | 16 |
| my-trees | 45 | 17 |
| discover/index | 20 | 6 |
| feed/person | 19 | 4 |
| discover/person | 13 | 1 |
| map/treeMap | 11 | 2 |
| discover/trending | 8 | 5 |
| discover/collection | 8 | 4 |
| my-trees/person | 7 | 2 |
| map/species | 7 | 4 |

| Discover row | Taps | People |
|---|---:|---:|
| records | 13 | 11 |
| cities | 12 | 11 |
| trending | 8 | 5 |
| more-near-you | 8 | 4 |
| visitors | 7 | 5 |
| best | 7 | 6 |
| lists | 2 | 2 |
| countries | 2 | 2 |
| islands | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-26 | 42 | 108 | 38.9% | 25.1 |
| 11-27 | 24 | 52 | 46.2% | 11.2 |
| 11-28 | 17 | 57 | 29.8% | 26.8 |
| 11-29 | 25 | 70 | 35.7% | 20.5 |
| 11-30 | 24 | 76 | 31.6% | 25.0 |
| 12-01 | 5 | 49 | 10.2% | 32.0 |
| 12-02 | 10 | 49 | 20.4% | 23.9 |
| 12-03 | 5 | 39 | 12.8% | 28.4 |
| 12-04 | 11 | 42 | 26.2% | 16.9 |
| 12-05 *partial* | 4 | 40 | 10.0% | 26.6 |
| **window** | **167** | **582** | **28.7%** | |
- Top queries (10d): ancient trees app (i189, p1); app ancient trees (i5, p1); ancient trees (i21, p34); ancient tree (i16, p58); ancient trees map (i5, p4)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-28 | 152 | 5 | 3.3% |
| 11-29 | 194 | 8 | 4.1% |
| 11-30 | 247 | 11 | 4.5% |
| 12-01 | 291 | 11 | 3.8% |
| 12-02 | 290 | 10 | 3.4% |
| 12-03 | 290 | 4 | 1.4% |
| 12-05 | - | - | 0.0% |
| **7 days** | **1464** | **49** | **3.3%** |
- Week before: 1803 impressions, 63 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-05T09:48 | 6.3 | 0 | 4 | 0 | - |
| 12-05T13:49 | 5.3 | 0 | 6 | 0 | - |
| 12-05T18:29 | 3.9 | 0 | 6 | 0 | - |
| 12-05T19:46 | 5.9 | 0 | 5 | 0 | - |
| 12-06T00:09 | 7.1 | 0 | 7 | 0 | - |
| 12-06T01:25 | 3.5 | 0 | 4 | 0 | - |
| 12-06T05:29 | 4.7 | 0 | 6 | 0 | - |
| 12-06T07:49 | 3.7 | 0 | 4 | 0 | - |
| **8 runs** | **40** | **0** | **42** | | |

- 8 of 8 produced no trees; last build that went live: 0h ago.

**What they made**

- Reader judge: a reader's photograph of the Oldest Plane of Bahçeköy, Istanbul, is now its lead
- Reader judge: fourth look, nothing new, Hong Kong banyan photograph still missing
- Fresh-eyes review: 5 finding(s)
- Reader judge: third look, Hong Kong banyan photograph still missing
- Reader judge: Hong Kong banyan photograph still not uploaded
- Reader judge: Hong Kong banyan waits for its photograph
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy
- reader judge: first photograph on the Alexandria Bicentennial Sweet Gum (wdc_040)
- Readers told their tree or photograph is live, after the deploy
- reader judge: the English oak of the Abbotsford Convent live in Melbourne (mel_028)
- reader judge: the fig Tung Chee-hwa planted in Victoria Park live in Hong Kong (hkg_022)
- Photographs readers sent, queued for a look; vouched ones live

Machine: 11 chain attempts yesterday, 11 got real work time (~107 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c158/i367); /bologna (c1/i3); /munich (c1/i3); /cadiz/pohutukawa-of-parque-genoves (c1/i2); /es/alicante (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'ancienttrees.app' (i1, p1)
    - 'android' (i1, p2)
    - 'dove la scarico' (i1, p2)
    - "non trovo l'app su play store" (i1, p2)
    - 'acient trees' (i1, p9)
    - 'ancestral trees' (i1, p70)
    - 'angeloak' (i1, p85)
    - 'barlind tre' (i1, p89)
    - and 1 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 287 | 8 | 26 | 0.09 | 1 |
| Not yet rich | 586 | 13 | 32 | 0.05 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| tenerife | 0 | 15 | 0.0% | 77.8 | 0.4% | arbol drago tenerife (i2, p90) |
| montreal | 0 | 14 | 0.0% | 64.6 | 0.4% | montreal trees (i2, p80) |
| malaga | 0 | 12 | 0.0% | 92.0 | 0.4% | árboles históricos de málaga (i12, p92) |

- Plus 256 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 3 people in 7 days, 0 of them got in afterwards.

## 2026-12-04 (previous UTC day)

**Today: 2 android waitlist signups arrived yesterday (2448 total); 3 tree submissions and an ambassador request for Atlanta and an ambassador request for Utrecht and 3 feedback reports arrived yesterday (813 submissions of every kind in all); 7 accounts were opened yesterday (1294 accounts in all).**

**North star: 447 people have uploaded a tree or photo of their own (+49 this week); 77 of them did it on more than one day (+13). 872 of 5303 trees have a photograph of their own (+70 this week); 1057 only a stock photo, 3374 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 268 | 244 |
| ... of which from search | every search engine | 32 | 74 |
| ... from Google | Google's recovery | 22 | 64 |
| ... from Bing | Bing | 6 | 3 |
| Website visitors who came back | people who stay | 73 | 57 |
| App downloads (first-time) | people | 597 | 2036 |
| New accounts | people | 105 | 319 |
| Phones back within 30 days | people who stay | 5 of 14 | 14 of 36 |
| Trees saved to Want to go | intent | 153 | 503 |
| Trees collected | goal 1: stood at a tree | 144 | 278 |
| Readers' contributions | data: trees, photos, corrections | 195 | 442 |
| Worth-it votes | one tap, not a contribution | 55 | 59 |
| Shares (app and web) | word of mouth, since 10-30 | 135 | 220 |
| Visits from a shared link | what sharing brings | 23 | 54 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week**: failed today (HTTP Error 504: Gateway Timeout).

**Quality**: Web orange, iOS orange, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | orange: 2 compliance fix(es) open | orange: 2 compliance fix(es) open | grey: no checks wired yet |
| Live | orange: 1 new error type(s), first "TypeError: null is not an object (evaluating 'moved.textCont" in inline | green | grey: no checks wired yet |

**Plus question** (26 answers, 1 new; 9 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Download offline maps | 8 |
| Recommended tree walks for a city trip | 8 |
| Seasonal alerts when trees are at their best | 8 |
| Something else | 8 |

**Fixed since 3 Dec: 3.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 4 Dec | Web | My trees on /account: trees sent through the website form (submissions) have no ⋯ / Edit tree and no way to add a photo afterwards; Edit... | a person | yes |
| 3 Dec | Android | Android: species filter with nothing within 50 km: "No tree of ours within fifty kilometres." sits under the tab bar at peek height. | code review | no |
| 3 Dec | iPhone | Adding photos to a tree we map on iPhone: a reader could not tell the upload went through; the same file arrived three times (byte for by... | a person | yes |

**New ambassadors yesterday: 2.** Gink (Atlanta); Sarieke B. (Utrecht). Each got the mail and the badge automatically; 75 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (3; everything else handled and recorded, 129 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2095 | your call | Reply to our photo question on the Lesaka redwood: the photo was taken by another person in the household, so the photographer's yes is still missing; draft asks for it |
| feedback 2115 | your call | Copenhagen ambassador declines to visit the new Birkerod trees and asks for more Dyrehaven oaks over 5 m girth; suggested reply in drafts, oak wish is his call while own research is paused |
| feedback 2145 | your call | Asks which fig their Fort Lauderdale tree is; not identifiable from their photos, draft asks for a leaf close-up |

Reader judge: 41 agent minutes yesterday, 251 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-28 | 11-29 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 34 | 60 | 101 | 53 | 28 | 23 | 15 | **314** |
| New accounts | 16 | 25 | 19 | 14 | 11 | 13 | 7 | **105** |
| Saves | 23 | 14 | 37 | 51 | 11 | 13 | 4 | **153** |
| Android waitlist | 8 | 24 | 32 | 12 | 7 | 5 | 2 | **90** |
| App downloads | 69 | 144 | 103 | 102 | 53 | 33 | – | **504** |
| App deletions | 5 | 7 | 8 | 13 | 3 | 6 | 5 | **47** |
| App phones | 328 | 347 | 309 | 323 | 272 | 241 | 237 | **1624** |
| Trees opened in the app | 520 | 606 | 533 | 388 | 406 | 315 | 329 | **3097** |
| Trees collected | 29 | 23 | 5 | 8 | 3 | 5 | 4 | **77** |
| Trees sent | 9 | 8 | 14 | 7 | 14 | 7 | 3 | **62** |
| Pin moved | 3 | 3 | 0 | 1 | 0 | 2 | 2 | **11** |
| Written feedback | 2 | 4 | 5 | 5 | 9 | 7 | 3 | **35** |
| Report on a tree | 3 | 0 | 1 | 4 | 0 | 0 | 0 | **8** |
| Collected far from our pin | 0 | 0 | 1 | 1 | 0 | 0 | 0 | **2** |
| Worth-it votes | 17 | 15 | 8 | 4 | 3 | 7 | 1 | **55** |
| Ambassador asks | 0 | 0 | 0 | 1 | 0 | 0 | 2 | **3** |
| Website photos | 2 | 0 | 0 | 4 | 1 | 7 | 0 | **14** |
| iPhone photos | 19 | 19 | 18 | 11 | 24 | 10 | 16 | **117** |
| Android photos | 19 | 13 | 1 | 1 | 0 | 0 | 0 | **34** |
| Tree notes | 11 | 6 | 4 | 2 | 7 | 6 | 5 | **41** |
| Photo likes | 5 | 0 | 3 | 4 | 3 | 1 | 1 | **17** |
| App Store reviews | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-04 | A | Too Me, Two Yew (Trees) | - | European Yew | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-04)

- draft reply in drafts/reply-reader-2145-2026-12-05.md, asking for a leaf and fig close-up if they walk past again.
- build 48 exit rate is 3 of 148 phones; during a phased release pausing is his call in App Store Connect.
- consider pausing the build 48 phased release if the exit rate climbs.
- the interview briefing is drafts/rte-mooney-prep-2026-12-06.md.
- a reply to Bruce waits in drafts/reply-bruce-melbourne-2026-12-04.md.
- a suggested answer in drafts/reply-reader-2115-2026-12-04.md.
- the site output needs to shrink (images are the likely bulk)
- the two walks above, and the 2.3 GB Pages artifact.
- the site artifact needs to get under 1 GB or Pages will keep timing out.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-03 | B |  | ? | a reader's photograph, published | not live yet |
| 12-03 | C | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/moreton-bay-fig-of-rushcutters-bay-park) |
| 12-03 | C | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/moreton-bay-fig-of-rushcutters-bay-park) |
| 12-03 | C | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/moreton-bay-fig-of-rushcutters-bay-park) |
| 12-03 | C | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/moreton-bay-fig-of-rushcutters-bay-park) |
| 12-03 | C | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/moreton-bay-fig-of-rushcutters-bay-park) |
| 12-03 | B |  | ? | a reader's photograph, published | not live yet |
| 12-03 | D | The Cedar of Monfalletto | La Morra | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/la-morra/cedar-of-monfalletto) |
| 12-03 | E | The Eagle Street Fig Trees | Brisbane | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/brisbane/eagle-street-fig-trees) |
| 12-03 | F | The Raincliffe Woods Beech | Scarborough | a reader's photograph, published | [live](https://ancienttrees.app/scarborough/raincliffe-woods-beech) |
| 12-03 | G | The Wingnut of the Ranelagh Garden | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/wingnut-of-the-ranelagh-garden) |
| 12-03 | G | The Wingnut of the Ranelagh Garden | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/wingnut-of-the-ranelagh-garden) |
| 12-03 | H | The Chestnut above Cortine | Nave | a reader's photograph, published | [live](https://ancienttrees.app/nave/chestnut-above-cortine) |
| 12-03 | I | The Giant Sequoia of the Taconera | Pamplona | a reader's photograph, published | [live](https://ancienttrees.app/pamplona/giant-sequoia-of-the-taconera) |
| 12-03 | I |  | ? | a reader's photograph, published | not live yet |
| 12-03 | J | The Tree of Life | New Orleans | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/new-orleans/tree-of-life) |
| 12-04 | K | The Moreton Bay Fig of Santa Barbara | Santa Barbara | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/santa-barbara/moreton-bay-fig-of-santa-barbara) |
| 12-04 | I | The Sequoia of the Palacio de Navarra | Pamplona | a reader's photograph, published | [live](https://ancienttrees.app/pamplona/sequoia-of-the-palacio-de-navarra) |
| 12-04 | L | The Japanese Cheesewood of the Ciutadella | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/japanese-cheesewood-of-the-ciutadella) |
| 12-04 | M | The Millennial Olives of Azeitao | Azeitao | a reader's photograph, published | [live](https://ancienttrees.app/azeitao/millennial-olives-of-azeitao) |
| 12-04 | N | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-04 | N | Plantation Woods Senegal mahogany | Fort Lauderdale | a reader's photograph, published | [live](https://ancienttrees.app/fort-lauderdale/plantation-woods-senegal-mahogany) |
| 12-04 | O | Oak No. 1577 of Belton Park | Belton | a reader's photograph, published | [live](https://ancienttrees.app/belton/oak-no-1577-of-belton-park) |
| 12-04 | N | Plantation Woods Senegal mahogany | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/plantation-woods-senegal-mahogany) |
| 12-04 | N | Plantation Woods Senegal mahogany | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/plantation-woods-senegal-mahogany) |
| 12-04 | N | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-04 | N | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-04 | N | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-04 | N | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-04 | P | The Big Tree at the Alamo | San Antonio | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/san-antonio/big-tree-at-the-alamo) |
| 12-04 | A | The Master Oak | London | a reader's photograph, published | [live](https://ancienttrees.app/london/master-oak) |
| 12-05 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-05 | R | The Judas Tree of Mélykút Church Hill | Mélykút | a reader's photograph, published | [live](https://ancienttrees.app/melykut/judas-tree-of-melykut-church-hill) |
| 12-03 | G | undefined (undefined) | - | a reader's correction changed the page | - |
| 12-04 | N | Plantation Woods Senegal mahogany | Fort Lauderdale | a reader's correction changed the page | - |
| 12-05 | S | cnx_003 (The Bodhi Tree at Sunset) | Chiang Mai | a reader's feedback changed the page | - |
- From 19 readers: reader N 9, reader C 5, reader G 3, reader I 3, reader B 2, reader A 1, reader D 1, reader E 1, reader F 1, reader H 1, reader J 1, reader K 1, reader L 1, reader M 1, reader O 1, reader P 1, reader Q 1, reader R 1, reader S 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-04 | Deans Oak | - | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-03 | 6A06D1A7-9B3C-4251-A370-29725A684E93 | Toba | - | lead | - |
| 2026-12-03 | The Raincliffe Woods Beech | Scarborough | - | hold | - |
| 2026-12-03 | The Raincliffe Woods Beech | Scarborough | - | hold | - |
| 2026-12-03 | The Wingnut of the Ranelagh Garden | Paris | - | reject | - |
| 2026-12-03 | The Moreton Bay Fig of Santa Barbara | Santa Barbara | - | hold | - |
| 2026-12-03 | The Sequoia of the Palacio de Navarra | Pamplona | - | hold | - |
| 2026-12-03 | 106CA84B-97B8-4142-9103-CA781DE91748 | Baarn | - | hold | - |
| 2026-12-02 | A tree in Hangzhou | - | - | hold | - |
| 2026-12-02 | A tree in Hangzhou | - | - | hold | - |
| 2026-12-02 | The Cedar of Monfalletto | La Morra | - | hold | - |
| 2026-11-30 | The Willow Pond Dawn Redwood | Boston | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** cop (3 times), alberta, canada, canberra, cope, domiko, hexham, levico terme, london, mel, pamplona, paris, south, toron, trent, voorburg.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 6 | crash | 1.0.5 (47) | (no AncientTrees frame) | 2 | 2026-12-01 | fixed in build 48, released |

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 376 | 119 |
| map | 139 | 72 |
| feed | 36 | 10 |
| my-trees | 26 | 12 |
| discover/index | 20 | 6 |
| feed/person | 16 | 2 |
| discover/person | 13 | 1 |
| discover/collection | 8 | 4 |
| link | 7 | 2 |
| discover/trending | 7 | 4 |
| discover/more-near-you | 6 | 3 |
| discover/best | 6 | 5 |

| Discover row | Taps | People |
|---|---:|---:|
| records | 13 | 11 |
| cities | 10 | 9 |
| more-near-you | 8 | 4 |
| best | 7 | 6 |
| trending | 7 | 4 |
| visitors | 6 | 4 |
| lists | 2 | 2 |
| countries | 2 | 2 |
| islands | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-25 | 102 | 166 | 61.4% | 6.7 |
| 11-26 | 42 | 108 | 38.9% | 25.1 |
| 11-27 | 24 | 52 | 46.2% | 11.2 |
| 11-28 | 17 | 57 | 29.8% | 26.8 |
| 11-29 | 25 | 70 | 35.7% | 20.5 |
| 11-30 | 24 | 76 | 31.6% | 25.0 |
| 12-01 | 5 | 49 | 10.2% | 32.0 |
| 12-02 | 10 | 49 | 20.4% | 23.9 |
| 12-03 | 5 | 39 | 12.8% | 28.4 |
| 12-04 *partial* | 9 | 39 | 23.1% | 16.4 |
| **window** | **263** | **705** | **37.3%** | |
- Top queries (10d): ancient trees app (i296, p1); ancient trees (i19, p37); app ancient trees (i5, p1); ancient tree (i17, p61); ancient trees map (i8, p5)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-27 | 165 | 10 | 6.1% |
| 11-28 | 152 | 5 | 3.3% |
| 11-29 | 194 | 8 | 4.1% |
| 11-30 | 247 | 11 | 4.5% |
| 12-01 | 291 | 11 | 3.8% |
| 12-02 | 290 | 10 | 3.4% |
| 12-03 | - | - | 0.0% |
| **7 days** | **1339** | **55** | **4.1%** |
- Week before: 1860 impressions, 66 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-04T09:09 | 4.5 | 0 | 5 | 0 | - |
| 12-04T11:29 | 6.6 | 0 | 6 | 0 | - |
| 12-04T13:29 | 10.1 | 0 | 9 | 1 | London |
| 12-04T15:49 | 8.1 | 0 | 10 | 1 | Fort Lauderdale |
| 12-04T16:36 | 5.8 | 0 | 8 | 0 | - |
| 12-04T18:49 | 4.9 | 0 | 10 | 1 | Fort Lauderdale |
| 12-04T20:50 | 6.7 | 0 | 9 | 1 | London |
| 12-04T23:09 | 5.4 | 0 | 5 | 0 | - |
| 12-05T00:31 | 4.4 | 0 | 6 | 0 | - |
| 12-05T03:09 | 4.3 | 0 | 5 | 0 | - |
| 12-05T05:29 | 5.2 | 0 | 5 | 0 | - |
| 12-05T07:50 | 5.6 | 0 | 4 | 0 | - |
| **12 runs** | **72** | **0** | **82** | | |

- 12 of 12 produced no trees; 1 to 1 commands refused per run; last build that went live: 0h ago.

**What they made**

- Reader judge: four reader photographs on the Mélykút Judas tree, its first
- Log: eighth attempt found nothing to ship
- Log: seventh attempt found nothing to ship
- Log: sixth attempt found nothing to ship
- Log: fifth attempt found nothing to ship
- Fresh-eyes review: 5 finding(s)
- Fresh-eyes review: 3 finding(s)
- Readers told their tree or photograph is live, after the deploy
- Log: fourth attempt found nothing to ship
- Log: third attempt found nothing to ship
- Log: second attempt found nothing to ship
- Log: night run found nothing to do
- Record when each page last changed
- reader judge: rain tree in Ponnurunni, Kochi, live as koc_001

**Reader photographs in a strip, live first, not yet looked at** (5)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip 69bddb6f-a241-4800-8d2d-a5259a57c2a7` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip 4c65c74e-4d37-471b-9d61-a6fb4b8ea619` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip fe3bb245-22f9-44d0-b3a3-f5b69bfb1fce` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip b8623d92-c899-4011-87e6-a49a2ec6e4d8` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip e3301a06-8fd1-450d-ae0f-a349d25c28c6` |

Machine: 12 chain attempts yesterday, 12 got real work time (~153 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c253/i488); /it (c2/i4); /bologna (c1/i3); /munich (c1/i3); /cadiz/pohutukawa-of-parque-genoves (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'ancienttrees.app' (i1, p1)
    - 'android' (i1, p2)
    - 'dove la scarico' (i1, p2)
    - "non trovo l'app su play store" (i1, p2)
    - 'trova app' (i1, p1)
    - 'ancestral trees' (i1, p70)
    - 'angeloak' (i1, p85)
    - 'barlind tre' (i1, p89)
    - and 1 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 284 | 7 | 26 | 0.09 | 0 |
| Not yet rich | 575 | 13 | 31 | 0.05 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| tenerife | 0 | 17 | 0.0% | 77.9 | 0.4% | arbol drago tenerife (i2, p90) |
| montreal | 0 | 12 | 0.0% | 73.8 | 0.4% | montreal trees (i2, p80) |
| malaga | 0 | 12 | 0.0% | 83.9 | 0.4% | árboles históricos de málaga (i11, p91) |

- Plus 256 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 3 people in 7 days, 1 of them got in afterwards.

## 2026-12-03 (previous UTC day)

**Today: 5 android waitlist signups arrived yesterday (2446 total); 7 tree submissions and 7 feedback reports arrived yesterday (803 submissions of every kind in all); 13 accounts were opened yesterday (1285 accounts in all).**

**North star: 442 people have uploaded a tree or photo of their own (+62 this week); 76 of them did it on more than one day (+15). 862 of 5238 trees have a photograph of their own (+83 this week); 1059 only a stock photo, 3317 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 292 | 211 |
| ... of which from search | every search engine | 37 | 66 |
| ... from Google | Google's recovery | 27 | 57 |
| ... from Bing | Bing | 7 | 2 |
| Website visitors who came back | people who stay | 73 | 52 |
| App downloads (first-time) | people | 684 | 2069 |
| New accounts | people | 128 | 320 |
| Phones back within 30 days | people who stay | 4 of 13 | 15 of 38 |
| Trees saved to Want to go | intent | 163 | 520 |
| Trees collected | goal 1: stood at a tree | 157 | 327 |
| Readers' contributions | data: trees, photos, corrections | 225 | 444 |
| Worth-it votes | one tap, not a contribution | 60 | 62 |
| Shares (app and web) | word of mouth, since 10-30 | 133 | 219 |
| Visits from a shared link | what sharing brings | 23 | 63 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 19 Oct | 39 | 15% | 100% of 1 | 10% | 0% of 1 |
| 26 Oct | 13 | 15% | - | 23% | - |
| 02 Nov | 17 | 24% | 100% of 2 | ... | ... |
| 09 Nov | 3571 | 12% | 35% of 93 | ... | ... |
| 16 Nov | 3395 | ... | ... | ... | ... |
| 23 Nov | 1565 | ... | ... | ... | ... |

**Quality**: Web red, iOS orange, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | orange: 2 compliance fix(es) open | orange: 2 compliance fix(es) open | grey: no checks wired yet |
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | grey: no checks wired yet |

**Plus question** (25 answers, 0 new; 8 asked to be told; 13 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Recommended tree walks for a city trip | 8 |
| Something else | 8 |
| Download offline maps | 7 |
| Seasonal alerts when trees are at their best | 7 |

**Fixed since 2 Dec: 4.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 3 Dec | Android | Android: species filter with nothing within 50 km: "No tree of ours within fifty kilometres." sits under the tab bar at peek height. | code review | no |
| 3 Dec | iPhone | Adding photos to a tree we map on iPhone: a reader could not tell the upload went through; the same file arrived three times (byte for by... | a person | yes |
| 2 Dec | Android | Android: a tree being added lived in memory only, so Android ending the app behind the camera lost its name, story and photographs | code review | yes |
| 2 Dec | Web | bug_fixed_mail told readers on the old Android app (old Play account, build 5) that the fix was out and to update; no update reaches them... | a person | yes |

**New ambassadors yesterday: 1.** Cristy C. (Humboldt Redwoods State Park). Each got the mail and the badge automatically; 73 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (2; everything else handled and recorded, 124 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2027 | your call | Fort Lauderdale ambassador says people around them ask whether there will be an Android app; when and how to answer about Android is his call. No draft written. |
| feedback 2045 | your call | A reader asked how the map differs from the Woodland Trust's Ancient Tree Inventory; suggested answer in drafts/reply-reader-2045-2026-12-03.md |

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-27 | 11-28 | 11-29 | 11-30 | 12-01 | 12-02 | 12-03 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 38 | 34 | 60 | 101 | 53 | 28 | 24 | **338** |
| New accounts | 30 | 16 | 25 | 19 | 14 | 11 | 13 | **128** |
| Saves | 14 | 23 | 14 | 37 | 51 | 11 | 13 | **163** |
| Android waitlist | 15 | 8 | 24 | 32 | 12 | 7 | 5 | **103** |
| App downloads | 93 | 69 | 144 | 103 | 102 | 53 | – | **564** |
| App deletions | 16 | 5 | 7 | 8 | 13 | 3 | – | **52** |
| App phones | 329 | 328 | 347 | 309 | 323 | 272 | 239 | **1703** |
| Trees opened in the app | 447 | 520 | 606 | 533 | 388 | 406 | 315 | **3215** |
| Trees collected | 9 | 29 | 23 | 5 | 8 | 3 | 5 | **82** |
| Trees sent | 17 | 9 | 8 | 14 | 7 | 14 | 7 | **76** |
| Pin moved | 2 | 3 | 3 | 0 | 1 | 0 | 2 | **11** |
| Written feedback | 2 | 2 | 4 | 5 | 5 | 9 | 7 | **34** |
| Report on a tree | 0 | 3 | 0 | 1 | 4 | 0 | 0 | **8** |
| Collected far from our pin | 0 | 0 | 0 | 1 | 1 | 0 | 0 | **2** |
| Worth-it votes | 6 | 17 | 15 | 8 | 4 | 3 | 7 | **60** |
| Ambassador asks | 1 | 0 | 0 | 0 | 1 | 0 | 0 | **2** |
| Website photos | 1 | 2 | 0 | 0 | 0 | 1 | 6 | **10** |
| iPhone photos | 25 | 19 | 19 | 18 | 11 | 24 | 11 | **127** |
| Android photos | 4 | 19 | 13 | 1 | 1 | 0 | 0 | **38** |
| Tree notes | 1 | 11 | 6 | 4 | 2 | 7 | 6 | **37** |
| Photo likes | 2 | 5 | 0 | 3 | 4 | 3 | 1 | **18** |
| App Store reviews | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (3 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-03 | A | The Moreton Bay Fig of Santa Barbara (2 photos) | Santa Barbara | Moreton Bay Fig (Ficus macroph | - | hold | - |
| 2026-12-03 | B | The Sequoia of the Palacio de Navarra (2 photos) | Pamplona | Giant Sequoia (Sequoiadendron  | - | hold | - |
| 2026-12-03 | C | A tree in Baarn | - | - | - | hold | - |
- From 3 readers: reader A 1, reader B 1, reader C 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-03)

- a suggested reply in drafts/reply-reader-2047-2026-12-03.md (mailcheck clean).

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-02 | D |  | ? | a reader's photograph, published | not live yet |
| 12-02 | E |  | ? | a reader's photograph, published | not live yet |
| 12-02 | F |  | ? | a reader's photograph, published | not live yet |
| 12-02 | G |  | ? | a reader's photograph, published | not live yet |
| 12-02 | G |  | ? | a reader's photograph, published | not live yet |
| 12-02 | G |  | ? | a reader's photograph, published | not live yet |
| 12-02 | G |  | ? | a reader's photograph, published | not live yet |
| 12-02 | H |  | ? | a reader's photograph, published | not live yet |
| 12-02 | H |  | ? | a reader's photograph, published | not live yet |
| 12-02 | H |  | ? | a reader's photograph, published | not live yet |
| 12-02 | H |  | ? | a reader's photograph, published | not live yet |
| 12-02 | H |  | ? | a reader's photograph, published | not live yet |
| 12-02 | H |  | ? | a reader's photograph, published | not live yet |
| 12-02 | E | The Black Pine of Ebner-Eschenbach-Park | Vienna | a reader's photograph, published | [live](https://ancienttrees.app/vienna/black-pine-of-ebner-eschenbach-park) |
| 12-02 | E | The Black Pine of Ebner-Eschenbach-Park | Vienna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/vienna/black-pine-of-ebner-eschenbach-park) |
| 12-02 | E |  | ? | a reader's photograph, published | not live yet |
| 12-02 | I | The Bur Oak Savanna of Union Ridge Cemetery | Chicago | a reader's photograph, published | [live](https://ancienttrees.app/chicago/bur-oak-savanna-of-union-ridge-cemetery) |
| 12-02 | J |  | ? | a reader's photograph, published | not live yet |
| 12-02 | K |  | ? | a reader's photograph, published | not live yet |
| 12-02 | H |  | ? | a reader's photograph, published | not live yet |
| 12-02 | L | The Ginkgo by the Castle Church | Mainau | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/mainau/ginkgo-by-the-castle-church) |
| 12-02 | L | The Victoria Lime | Mainau | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/mainau/victoria-lime) |
| 12-02 | K |  | ? | a reader's photograph, published | not live yet |
| 12-02 | M | The Shamona Creek White Oak | Exton | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/exton/shamona-creek-white-oak) |
| 12-02 | N |  | ? | a reader's photograph, published | not live yet |
| 12-03 | O |  | ? | a reader's photograph, published | not live yet |
| 12-03 | P | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/moreton-bay-fig-of-rushcutters-bay-park) |
| 12-03 | P | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/moreton-bay-fig-of-rushcutters-bay-park) |
| 12-03 | P | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/moreton-bay-fig-of-rushcutters-bay-park) |
| 12-03 | P | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/moreton-bay-fig-of-rushcutters-bay-park) |
| 12-03 | P | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/moreton-bay-fig-of-rushcutters-bay-park) |
| 12-03 | O |  | ? | a reader's photograph, published | not live yet |
| 12-03 | Q | The Cedar of Monfalletto | La Morra | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/la-morra/cedar-of-monfalletto) |
| 12-03 | R | The Eagle Street Fig Trees | Brisbane | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/brisbane/eagle-street-fig-trees) |
| 12-03 | S | The Raincliffe Woods Beech | Scarborough | a reader's photograph, published | [live](https://ancienttrees.app/scarborough/raincliffe-woods-beech) |
| 12-03 | T | The Wingnut of the Ranelagh Garden | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/wingnut-of-the-ranelagh-garden) |
| 12-03 | T | The Wingnut of the Ranelagh Garden | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/wingnut-of-the-ranelagh-garden) |
| 12-03 | U | The Chestnut above Cortine | Nave | a reader's photograph, published | [live](https://ancienttrees.app/nave/chestnut-above-cortine) |
| 12-03 | B | The Giant Sequoia of the Taconera | Pamplona | a reader's photograph, published | [live](https://ancienttrees.app/pamplona/giant-sequoia-of-the-taconera) |
| 12-03 | B |  | ? | a reader's photograph, published | not live yet |
| 12-03 | V | The Tree of Life | New Orleans | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/new-orleans/tree-of-life) |
| 12-03 | T | undefined (undefined) | - | a reader's correction changed the page | - |
- From 20 readers: reader H 7, reader P 5, reader E 4, reader G 4, reader T 3, reader B 2, reader K 2, reader L 2, reader O 2, reader D 1, reader F 1, reader I 1, reader J 1, reader M 1, reader N 1, reader Q 1, reader R 1, reader S 1, reader U 1, reader V 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-03 | 6A06D1A7-9B3C-4251-A370-29725A684E93 | Toba | - | lead | - |
| 2026-12-03 | The Raincliffe Woods Beech | Scarborough | - | hold | - |
| 2026-12-03 | The Raincliffe Woods Beech | Scarborough | - | hold | - |
| 2026-12-03 | The Wingnut of the Ranelagh Garden | Paris | - | reject | - |
| 2026-12-03 | The Moreton Bay Fig of Santa Barbara | Santa Barbara | - | hold | - |
| 2026-12-03 | The Sequoia of the Palacio de Navarra | Pamplona | - | hold | - |
| 2026-12-02 | A tree in Hangzhou | - | - | hold | - |
| 2026-12-02 | A tree in Hangzhou | - | - | hold | - |
| 2026-12-02 | The Cedar of Monfalletto | La Morra | - | hold | - |
| 2026-12-01 | Montezuma Cypress, Taxodium mucronatum | Melbourne, Australia | - | lead | - |
| 2026-11-30 | The Willow Pond Dawn Redwood | Boston | - | hold | - |
| 2026-11-30 | The Plane Tree of Gråbrødre Torv | Copenhagen | - | hold | - |
| 2026-11-28 | The Weeping Beech of Assistens | Copenhagen | - | hold | - |
| 2026-11-28 | The Handkerchief Tree of Assistens | Copenhagen | - | other_tree | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** united ki (5 times), a, aberdeen, dall, detroit, durham, freising, kyoto, las rambles park barcelona, manhattan, melb, mil, nether, new, oakland, pamplona, reggio emilia, tokyo, toronto, united.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 6 | crash | 1.0.5 (47) | (no AncientTrees frame) | 2 | 2026-12-01 | fixed in build 48, released |

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 227 | 73 |
| map | 90 | 45 |
| feed | 25 | 7 |
| discover/index | 17 | 5 |
| my-trees | 13 | 6 |
| discover/trending | 7 | 4 |
| discover/collection | 6 | 2 |
| discover/best | 5 | 4 |
| discover | 5 | 2 |
| discover/visitors | 4 | 2 |
| discover/more-near-you | 3 | 2 |
| search | 3 | 3 |

| Discover row | Taps | People |
|---|---:|---:|
| records | 9 | 7 |
| cities | 7 | 6 |
| trending | 7 | 4 |
| best | 6 | 5 |
| more-near-you | 5 | 3 |
| visitors | 4 | 2 |
| lists | 1 | 1 |
| islands | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-24 | 255 | 381 | 66.9% | 5.0 |
| 11-25 | 102 | 166 | 61.4% | 6.7 |
| 11-26 | 42 | 108 | 38.9% | 25.1 |
| 11-27 | 24 | 52 | 46.2% | 11.2 |
| 11-28 | 17 | 57 | 29.8% | 26.8 |
| 11-29 | 25 | 70 | 35.7% | 20.5 |
| 11-30 | 24 | 76 | 31.6% | 25.0 |
| 12-01 | 5 | 49 | 10.2% | 32.0 |
| 12-02 | 10 | 49 | 20.4% | 23.9 |
| 12-03 *partial* | 2 | 24 | 8.3% | 28.8 |
| **window** | **506** | **1032** | **49.0%** | |
- Top queries (10d): ancient trees app (i531, p1); app ancient trees (i15, p1); ancient trees map (i17, p5); ancient trees (i16, p37); ancienttrees (i3, p3)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-26 | 218 | 6 | 2.8% |
| 11-27 | 165 | 10 | 6.1% |
| 11-28 | 152 | 5 | 3.3% |
| 11-29 | 194 | 8 | 4.1% |
| 11-30 | 247 | 11 | 4.5% |
| 12-01 | 291 | 11 | 3.8% |
| 12-02 | - | - | 0.0% |
| **7 days** | **1267** | **51** | **4.0%** |
- Week before: 1868 impressions, 68 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-03T02:29 | 0.0 | 0 | 2 | 0 | - |
| 12-03T06:31 | 8.1 | 0 | 6 | 3 | Melbourne |
| 12-03T13:49 | 8.7 | 0 | 7 | 0 | - |
| 12-03T18:09 | 7.5 | 0 | 10 | 3 | - |
| 12-03T20:10 | 6.1 | 0 | 6 | 0 | - |
| 12-03T22:29 | 5.8 | 0 | 10 | 1 | Aruba, Bridgetown, Brighton, Busan, +29 more |
| 12-04T00:49 | 6.0 | 0 | 7 | 0 | - |
| **7 runs** | **42** | **0** | **48** | | |

- 7 of 7 produced no trees; 1 to 3 commands refused per run; 1 wrote nothing to LOG.md; last build that went live: 2h ago.

**What they made**

- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Reader judge: indoor photo from Baarn held wrong_subject; nothing else waiting
- Night run log: fourth attempt, nothing to ship
- Night run log: third attempt, nothing to ship
- Night run log: second attempt, stale research files only
- Night run log: nothing to ship, one Android layout bug left open
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: a reader's photograph leads the Tree of Life in New Orleans
- reader judge: pin moved on a reader's own held Bergamo beech, hold stands
- reader judge: Humboldt ambassador's thank-you filed

**Reader photographs in a strip, live first, not yet looked at** (6)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 12-02 | The Shamona Creek White Oak | Exton | `sightings_publish.py --unstrip 45f70545-acfd-4fa6-a770-134d272b4908` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip 69bddb6f-a241-4800-8d2d-a5259a57c2a7` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip 4c65c74e-4d37-471b-9d61-a6fb4b8ea619` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip fe3bb245-22f9-44d0-b3a3-f5b69bfb1fce` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip b8623d92-c899-4011-87e6-a49a2ec6e4d8` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip e3301a06-8fd1-450d-ae0f-a349d25c28c6` |

Machine: 11 chain attempts yesterday, 11 got real work time (~97 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c493/i791); /explore (c2/i11); /it (c2/i7); /app (c1/i12); /cadiz/pohutukawa-of-parque-genoves (c1/i5)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'ancienttrees' (i3, p3)
    - 'android' (i2, p2)
    - 'ancienttrees.app' (i1, p1)
    - 'dove la scarico' (i1, p2)
    - 'download' (i1, p1)
    - 'hidde burgmans' (i1, p3)
    - "non trovo l'app su play store" (i1, p2)
    - 'trova app' (i1, p1)
    - and 3 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 280 | 8 | 32 | 0.11 | 0 |
| Not yet rich | 569 | 14 | 30 | 0.05 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| tenerife | 0 | 18 | 0.0% | 77.9 | 0.4% | arbol drago tenerife (i2, p90) |
| montreal | 0 | 13 | 0.0% | 75.6 | 0.4% | montreal trees (i2, p80) |
| malaga | 0 | 13 | 0.0% | 85.2 | 0.4% | árboles históricos de málaga (i12, p92) |

- Plus 256 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 3 people in 7 days, 1 of them got in afterwards.

## 2026-12-02 (previous UTC day)

**Today: 7 android waitlist signups arrived yesterday (2441 total); 14 tree submissions and 6 feedback reports arrived yesterday (790 submissions of every kind in all); 11 accounts were opened yesterday (1272 accounts in all); the machine produced nothing across all 7 knocks in the last 24h (0.0 real minutes total, 0 trees), not a quiet night.**

**North star: 435 people have uploaded a tree or photo of their own (+66 this week); 75 of them did it on more than one day (+15). 854 of 5233 trees have a photograph of their own (+84 this week); 1062 only a stock photo, 3317 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 323 | 164 |
| ... of which from search | every search engine | 43 | 57 |
| ... from Google | Google's recovery | 32 | 49 |
| ... from Bing | Bing | 7 | 2 |
| Website visitors who came back | people who stay | 75 | 37 |
| App downloads (first-time) | people | 959 | 2092 |
| New accounts | people | 139 | 335 |
| Phones back within 30 days | people who stay | 5 of 13 | 15 of 39 |
| Trees saved to Want to go | intent | 169 | 530 |
| Trees collected | goal 1: stood at a tree | 164 | 338 |
| Readers' contributions | data: trees, photos, corrections | 234 | 488 |
| Worth-it votes | one tap, not a contribution | 55 | 75 |
| Shares (app and web) | word of mouth, since 10-30 | 143 | 233 |
| Visits from a shared link | what sharing brings | 25 | 66 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web red, iOS red, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | red: deploy failure on main | red: iOS build failure on main | grey: no checks wired yet |
| Live | orange: 5 new error type(s), first "TypeError: self.6efz5daayga1rlod is not a function" in inline | green | grey: no checks wired yet |
| Open bugs | green | orange: 2 open, 1 found by people | grey: no checks wired yet |

**Plus question** (25 answers, 0 new; 8 asked to be told; 13 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Recommended tree walks for a city trip | 8 |
| Something else | 8 |
| Download offline maps | 7 |
| Seasonal alerts when trees are at their best | 7 |

**Fixed since 2 Dec: 2.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 2 Dec | Android | Android: a tree being added lived in memory only, so Android ending the app behind the camera lost its name, story and photographs | code review | yes |
| 2 Dec | Web | bug_fixed_mail told readers on the old Android app (old Play account, build 5) that the fix was out and to update; no update reaches them... | a person | yes |

**New ambassadors yesterday: 2.** Philip S. (Tauranga); Andrew C. (Denver). Each got the mail and the badge automatically; 73 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (3; everything else handled and recorded, 117 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 1985 | your call | Third try sending beech photos by mail, plus a question about his profile name; attachments only readable in the inbox. Draft in drafts/reply-reader-1985-2026-12-02.md. |
| feedback 1991 | your call | Declines the Bilbao ambassador badge (a visiting cyclist); Melbourne tips filed in data/leads/melbourne.json (Ngargee Tree a lead, Burnley Oval stump blocked). Badge still on, revoke by hand; draft in drafts/reply-reader-1991-2026-12-02.md. |
| feedback 2027 | your call | Fort Lauderdale ambassador says people around them ask whether there will be an Android app; when and how to answer about Android is his call. No draft written. |

Reader judge: 42 agent minutes yesterday, 262 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-26 | 11-27 | 11-28 | 11-29 | 11-30 | 12-01 | 12-02 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 56 | 38 | 34 | 60 | 101 | 53 | 28 | **370** |
| New accounts | 24 | 30 | 16 | 25 | 19 | 14 | 11 | **139** |
| Saves | 18 | 14 | 23 | 14 | 38 | 51 | 11 | **169** |
| Android waitlist | 19 | 15 | 8 | 24 | 32 | 12 | 7 | **117** |
| App downloads | 120 | 93 | 69 | 144 | 103 | 102 | – | **631** |
| App deletions | 8 | 16 | 5 | 7 | 8 | 13 | – | **57** |
| App phones | 360 | 329 | 328 | 347 | 309 | 322 | 272 | **1806** |
| Trees opened in the app | 738 | 447 | 520 | 606 | 533 | 388 | 406 | **3638** |
| Trees collected | 8 | 9 | 29 | 23 | 5 | 8 | 3 | **85** |
| Trees sent | 7 | 17 | 9 | 8 | 14 | 7 | 14 | **76** |
| Pin moved | 7 | 2 | 3 | 3 | 0 | 1 | 0 | **16** |
| Written feedback | 8 | 2 | 2 | 4 | 5 | 5 | 9 | **35** |
| Report on a tree | 0 | 0 | 3 | 0 | 1 | 4 | 0 | **8** |
| Collected far from our pin | 0 | 0 | 0 | 0 | 1 | 1 | 0 | **2** |
| Worth-it votes | 2 | 6 | 17 | 15 | 8 | 4 | 3 | **55** |
| Ambassador asks | 0 | 1 | 0 | 0 | 0 | 1 | 0 | **2** |
| Website photos | 0 | 1 | 2 | 0 | 0 | 0 | 1 | **4** |
| iPhone photos | 19 | 25 | 19 | 19 | 18 | 11 | 24 | **135** |
| Android photos | 2 | 4 | 19 | 13 | 1 | 1 | 0 | **40** |
| Tree notes | 3 | 1 | 11 | 6 | 4 | 2 | 7 | **34** |
| Photo likes | 3 | 2 | 5 | 0 | 3 | 4 | 3 | **20** |
| App Store reviews | 0 | 0 | 1 | 0 | 0 | 0 | 0 | **1** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-02 | A | The Cedar of Monfalletto (2 photos) | La Morra | Cedar of Lebanon (Cedrus liban | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-02)

- the Fort Lauderdale ambassador writes that people around them ask whether there will be an Android app (feedback 2027, needs_hidde; no draft written).
- drafts/reply-reader-1000180-2026-12-02.md.
- 1985 (Scarborough beech photos by mail plus a profile question; draft in drafts/reply-reader-1985-2026-12-02.md).
- the reader-judge workflow's agent still needs looking at.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-02 | B |  | ? | a reader's photograph, published | not live yet |
| 12-01 | C | The Ada Tree | Powelltown | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/powelltown/ada-tree) |
| 12-01 | C | The Myrtle Beech of Maits Rest | Apollo Bay | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/apollo-bay/myrtle-beech-of-maits-rest) |
| 12-01 | D | The Black Walnut of Đardin | Split | a reader's photograph, published | [live](https://ancienttrees.app/split/black-walnut-of-dardin) |
| 12-01 | E |  | ? | a reader's photograph, published | not live yet |
| 12-01 | F |  | ? | a reader's photograph, published | not live yet |
| 12-01 | F |  | ? | a reader's photograph, published | not live yet |
| 12-02 | G |  | ? | a reader's photograph, published | not live yet |
| 12-02 | H |  | ? | a reader's photograph, published | not live yet |
| 12-02 | I |  | ? | a reader's photograph, published | not live yet |
| 12-02 | I |  | ? | a reader's photograph, published | not live yet |
| 12-02 | I |  | ? | a reader's photograph, published | not live yet |
| 12-02 | I |  | ? | a reader's photograph, published | not live yet |
| 12-02 | J |  | ? | a reader's photograph, published | not live yet |
| 12-02 | J |  | ? | a reader's photograph, published | not live yet |
| 12-02 | J |  | ? | a reader's photograph, published | not live yet |
| 12-02 | J |  | ? | a reader's photograph, published | not live yet |
| 12-02 | J |  | ? | a reader's photograph, published | not live yet |
| 12-02 | J |  | ? | a reader's photograph, published | not live yet |
| 12-02 | G | The Black Pine of Ebner-Eschenbach-Park | Vienna | a reader's photograph, published | [live](https://ancienttrees.app/vienna/black-pine-of-ebner-eschenbach-park) |
| 12-02 | G | The Black Pine of Ebner-Eschenbach-Park | Vienna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/vienna/black-pine-of-ebner-eschenbach-park) |
| 12-02 | G |  | ? | a reader's photograph, published | not live yet |
| 12-02 | K | The Bur Oak Savanna of Union Ridge Cemetery | Chicago | a reader's photograph, published | [live](https://ancienttrees.app/chicago/bur-oak-savanna-of-union-ridge-cemetery) |
| 12-02 | L |  | ? | a reader's photograph, published | not live yet |
| 12-02 | M |  | ? | a reader's photograph, published | not live yet |
| 12-02 | J |  | ? | a reader's photograph, published | not live yet |
| 12-02 | N | The Ginkgo by the Castle Church | Mainau | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/mainau/ginkgo-by-the-castle-church) |
| 12-02 | N | The Victoria Lime | Mainau | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/mainau/victoria-lime) |
| 12-02 | M |  | ? | a reader's photograph, published | not live yet |
| 12-02 | O | The Shamona Creek White Oak | Exton | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/exton/shamona-creek-white-oak) |
| 12-02 | P |  | ? | a reader's photograph, published | not live yet |
| 12-01 | C | The Myrtle Beech of Maits Rest | Apollo Bay | a reader's correction changed the page | - |
| 12-01 | I | Algerian Oak, Quercus canariensis | Melbourne, Australia | a reader's tree changed the page | - |
| 12-01 | I | Bunya Pine, Araucaria bidwillii | Melbourne, Australia | a reader's tree changed the page | - |
| 12-01 | I | Moreton Bay Fig, Ficus macrophylla | Melbourne, Australia | a reader's tree changed the page | - |
| 12-01 | I | Bunya Pine, Araucaria bidwillii | Melbourne, Australia | a reader's tree changed the page | - |
- From 15 readers: reader I 8, reader J 7, reader G 4, reader C 3, reader F 2, reader M 2, reader N 2, reader B 1, reader D 1, reader E 1, reader H 1, reader K 1, reader L 1, reader O 1, reader P 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-03 | The Moreton Bay Fig of Rushcutters Bay | Sydney | - | open | - |
| 2026-12-03 | The Moreton Bay Fig of Rushcutters Bay | Sydney | - | open | - |
| 2026-12-03 | The Moreton Bay Fig of Rushcutters Bay | Sydney | - | open | - |
| 2026-12-03 | The Moreton Bay Fig of Rushcutters Bay | Sydney | - | open | - |
| 2026-12-03 | The Moreton Bay Fig of Rushcutters Bay | Sydney | - | open | - |
| 2026-12-02 | A tree in Hangzhou | - | - | hold | - |
| 2026-12-02 | A tree in Hangzhou | - | - | hold | - |
| 2026-12-02 | The Cedar of Monfalletto | La Morra | - | hold | - |
| 2026-12-01 | Montezuma Cypress, Taxodium mucronatum | Melbourne, Australia | - | lead | - |
| 2026-11-30 | The Willow Pond Dawn Redwood | Boston | - | hold | - |
| 2026-11-30 | The Plane Tree of Gråbrødre Torv | Copenhagen | - | hold | - |
| 2026-11-28 | The Weeping Beech of Assistens | Copenhagen | - | hold | - |
| 2026-11-28 | The Handkerchief Tree of Assistens | Copenhagen | - | other_tree | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |

5 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** toronto (3 times), atlanta (2 times), fountain valley (2 times), albu, balt, boston, brisbane, cairo, calgary, cambridge, chi, denver, florida usa, halifax, ita, italia, kt14 7da, lon, new, new yo.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 6 | crash | 1.0.5 (47) | (no AncientTrees frame) | 2 | 2026-12-01 | fixed in build 48, released |

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 153 | 50 |
| map | 76 | 34 |
| feed | 19 | 7 |
| my-trees | 9 | 5 |
| discover/trending | 6 | 3 |
| discover/best | 5 | 4 |
| discover | 5 | 2 |
| discover/visitors | 4 | 2 |
| discover/more-near-you | 3 | 2 |
| search | 3 | 3 |
| discover/index | 2 | 2 |
| map/species | 1 | 1 |

| Discover row | Taps | People |
|---|---:|---:|
| best | 6 | 5 |
| trending | 6 | 3 |
| cities | 5 | 5 |
| more-near-you | 5 | 3 |
| visitors | 4 | 2 |
| records | 3 | 3 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-23 | 32 | 82 | 39.0% | 12.0 |
| 11-24 | 255 | 381 | 66.9% | 5.0 |
| 11-25 | 102 | 166 | 61.4% | 6.7 |
| 11-26 | 42 | 108 | 38.9% | 25.1 |
| 11-27 | 24 | 52 | 46.2% | 11.2 |
| 11-28 | 17 | 57 | 29.8% | 26.8 |
| 11-29 | 25 | 70 | 35.7% | 20.5 |
| 11-30 | 24 | 76 | 31.6% | 25.0 |
| 12-01 | 5 | 49 | 10.2% | 32.0 |
| 12-02 *partial* | 7 | 32 | 21.9% | 26.3 |
| **window** | **533** | **1073** | **49.7%** | |
- Top queries (10d): ancient trees app (i557, p1); app ancient trees (i15, p1); ancient trees map (i16, p5); ancient trees (i15, p39); ancienttrees (i3, p3)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-26 | 218 | 6 | 2.8% |
| 11-27 | 165 | 10 | 6.1% |
| 11-28 | 152 | 5 | 3.3% |
| 11-29 | 194 | 8 | 4.1% |
| 11-30 | 247 | 11 | 4.5% |
| 12-01 | - | - | 0.0% |
| 12-02 | - | - | 0.0% |
| **7 days** | **976** | **40** | **4.1%** |
- Week before: 1868 impressions, 68 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-02T00:49 | 0.0 | 0 | 2 | 0 | - |
| 12-02T03:08 | 0.0 | 0 | 1 | 0 | - |
| 12-02T07:29 | 0.0 | 0 | 1 | 0 | - |
| 12-02T13:09 | 0.0 | 0 | 2 | 0 | - |
| 12-02T15:09 | 0.0 | 0 | 1 | 0 | - |
| 12-02T19:29 | 0.0 | 0 | 1 | 0 | Exton, La Morra |
| 12-03T00:09 | 0.0 | 0 | 2 | 0 | Sydney |
| **7 runs** | **0** | **0** | **10** | | |

- 7 of 7 produced no trees; 7 wrote nothing to LOG.md; last build that went live: 0h ago, 2 failed since.

**What they made**

- Readers told their tree or photograph is live, after the deploy
- Photographs readers sent, queued for a look; vouched ones live
- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Photographs readers sent, queued for a look; vouched ones live

**Reader photographs in a strip, live first, not yet looked at** (6)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 12-02 | The Shamona Creek White Oak | Exton | `sightings_publish.py --unstrip 45f70545-acfd-4fa6-a770-134d272b4908` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip 69bddb6f-a241-4800-8d2d-a5259a57c2a7` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip 4c65c74e-4d37-471b-9d61-a6fb4b8ea619` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip fe3bb245-22f9-44d0-b3a3-f5b69bfb1fce` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip b8623d92-c899-4011-87e6-a49a2ec6e4d8` |
| 12-03 | The Moreton Bay Fig of Rushcutters Bay Park | Sydney | `sightings_publish.py --unstrip e3301a06-8fd1-450d-ae0f-a349d25c28c6` |

Machine: 7 chain attempts yesterday, 7 got real work time (~45 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c522/i831); /explore (c2/i10); /it (c2/i8); /app (c1/i14); /bologna (c1/i3)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'ancienttrees' (i3, p3)
    - 'android' (i2, p2)
    - 'ancienttrees.app' (i1, p1)
    - 'dove la scarico' (i1, p2)
    - 'download' (i1, p1)
    - 'hidde burgmans' (i1, p3)
    - "non trovo l'app su play store" (i1, p2)
    - 'trova app' (i1, p1)
    - and 3 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 278 | 8 | 30 | 0.11 | 0 |
| Not yet rich | 558 | 13 | 26 | 0.05 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| tenerife | 0 | 18 | 0.0% | 80.1 | 0.4% | arbol drago tenerife (i2, p90) |
| montreal | 0 | 13 | 0.0% | 76.7 | 0.4% | century trees (i1, p96) |
| malaga | 0 | 12 | 0.0% | 84.2 | 0.4% | árboles históricos de málaga (i11, p92) |

- Plus 256 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 3 people in 7 days, 1 of them got in afterwards.

## 2026-12-01 (previous UTC day)

**Today: 12 android waitlist signups arrived yesterday (2436 total); 7 tree submissions and an ambassador request for Fort Lauderdale and 5 feedback reports arrived yesterday (778 submissions of every kind in all); 14 accounts were opened yesterday (1265 accounts in all).**

**North star: 430 people have uploaded a tree or photo of their own (+77 this week); 75 of them did it on more than one day (+19). 835 of 5216 trees have a photograph of their own (+84 this week); 1062 only a stock photo, 3319 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 403 | 61 |
| ... of which from search | every search engine | 75 | 22 |
| ... from Google | Google's recovery | 57 | 21 |
| ... from Bing | Bing | 9 | 0 |
| Website visitors who came back | people who stay | 91 | 13 |
| App downloads (first-time) | people | 1531 | 2130 |
| New accounts | people | 169 | 356 |
| Phones back within 30 days | people who stay | 4 of 17 | 16 of 34 |
| Trees saved to Want to go | intent | 305 | 441 |
| Trees collected | goal 1: stood at a tree | 183 | 356 |
| Readers' contributions | data: trees, photos, corrections | 246 | 523 |
| Worth-it votes | one tap, not a contribution | 60 | 83 |
| Shares (app and web) | word of mouth, since 10-30 | 169 | 238 |
| Visits from a shared link | what sharing brings | 36 | 74 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web red, iOS orange, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | red: deploy failure on main | orange: 2 compliance fix(es) open | grey: no checks wired yet |
| Live | orange: 6 new error type(s), first "TypeError: self.9nga912w1ta9iw34app is not a function" in inline | orange: crash fix waiting for the store build | grey: no checks wired yet |
| Open bugs | green | orange: 3 open, 1 found by people | grey: no checks wired yet |

**Plus question** (25 answers, 0 new; 8 asked to be told; 13 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Recommended tree walks for a city trip | 8 |
| Something else | 8 |
| Download offline maps | 7 |
| Seasonal alerts when trees are at their best | 7 |

**Fixed since 29 Nov: 8.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 1 Dec | iPhone | Crash: Five crashes 12:58 to 13:01 on 2026-12-01, one iPhone SE (2nd gen), iOS 18.7.8: SIGSEGV with the fault in thread 0's stack guard p... | crash report | ? |
| 30 Nov | Web | A reader's second and third photographs of one sending showed no name under them (the Udrycze-Koniec lime): readerPhotoId() refused sight... | a person | yes |
| 30 Nov | iPhone | Undo after removing a save or a tick stayed 4 seconds, too short to reach (build 46 round) | our test walk | yes |
| 30 Nov | iPhone | Deleting your own note had no Undo, the one removal with no way back (build 46 round) | our test walk | yes |
| 30 Nov | iPhone | The tree page's corner map stayed light in dark mode: the snapshot read UITraitCollection.current inside an async task (build 46 round) | our test walk | yes |
| 30 Nov | iPhone | Light flash at a cold start in dark mode: the map loaded the light style before the window carried the app's Appearance (build 46 round) | our test walk | yes |
| 30 Nov | iPhone | Edit tree and Suggest an edit drew Apple's own map (purple at night) instead of ours (build 46 round) | our test walk | yes |
| 30 Nov | Web | Reader judge intake read only the first 1,000 shared sightings (Supabase's silent row cap); every share after 2026-11-29 evening went unj... | a person | yes |

**New ambassadors yesterday: 2.** Chris W. (Bilbao); Golden Ash 3480 (Fort Lauderdale). Each got the mail and the badge automatically; 71 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (1; everything else handled and recorded, 109 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| report 1000178 | left open | something else on ulv_001 |

Reader judge: 38 agent minutes yesterday, 282 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-25 | 11-26 | 11-27 | 11-28 | 11-29 | 11-30 | 12-01 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 109 | 56 | 38 | 34 | 60 | 101 | 54 | **452** |
| New accounts | 41 | 24 | 30 | 16 | 25 | 19 | 14 | **169** |
| Saves | 146 | 19 | 14 | 23 | 14 | 38 | 51 | **305** |
| Android waitlist | 50 | 19 | 15 | 8 | 24 | 32 | 12 | **160** |
| App downloads | 328 | 120 | 93 | 69 | 144 | 103 | – | **857** |
| App deletions | 12 | 8 | 16 | 5 | 7 | 8 | 13 | **69** |
| App phones | 579 | 360 | 329 | 328 | 347 | 307 | 322 | **2045** |
| Trees opened in the app | 922 | 738 | 447 | 520 | 606 | 532 | 388 | **4153** |
| Trees collected | 9 | 8 | 9 | 29 | 23 | 5 | 8 | **91** |
| Trees sent | 19 | 7 | 17 | 9 | 8 | 14 | 7 | **81** |
| Pin moved | 1 | 7 | 2 | 3 | 3 | 0 | 1 | **17** |
| Written feedback | 3 | 8 | 2 | 2 | 4 | 5 | 5 | **29** |
| Report on a tree | 1 | 0 | 0 | 3 | 0 | 1 | 4 | **9** |
| Collected far from our pin | 0 | 0 | 0 | 0 | 0 | 1 | 1 | **2** |
| Worth-it votes | 8 | 2 | 6 | 17 | 15 | 8 | 4 | **60** |
| Ambassador asks | 1 | 0 | 1 | 0 | 0 | 0 | 1 | **3** |
| Website photos | 0 | 0 | 1 | 2 | 0 | 0 | 0 | **3** |
| iPhone photos | 22 | 19 | 25 | 19 | 19 | 18 | 11 | **133** |
| Android photos | 5 | 2 | 4 | 19 | 13 | 1 | 1 | **45** |
| Tree notes | 0 | 3 | 1 | 11 | 6 | 4 | 2 | **27** |
| Photo likes | 2 | 3 | 2 | 5 | 0 | 3 | 4 | **19** |
| App Store reviews | 1 | 0 | 0 | 1 | 0 | 0 | 0 | **2** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-01 | A | The Silver Maple of Jazdów | Warsaw | Silver Maple (Acer saccharinum | - | reject | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-01)

- if not done yet, ask for expedited review of build 48 (developer.apple.com/contact/app-store/?topic=expedite).
- send it if you want to.
- a symbolicated trace of 0x13ab0 would settle the SIGBUS if it repeats.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 11-30 | B | The Caucasian Oak in Jephson Gardens | Royal Leamington Spa | a reader's photograph, published | [live](https://ancienttrees.app/leamington-spa/caucasian-oak-in-jephson-gardens) |
| 11-30 | C | The Japanese Pagoda Tree of Carrer de la Guardia Urbana | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/japanese-pagoda-tree-of-carrer-de-la-guardia-urbana) |
| 11-30 | D | The Sedum Path Himalayan Pine | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/sedum-path-himalayan-pine) |
| 11-30 | C | The Osage Orange of Carrer Maria Montessori | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/osage-orange-of-carrer-maria-montessori) |
| 11-30 | D | The Anemone Path Zelkova | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/anemone-path-zelkova) |
| 11-30 | E | The Parish Yew, Leigh Woods | Bristol | a reader's photograph, published | [live](https://ancienttrees.app/bristol/parish-yew-leigh-woods) |
| 11-30 | D | The Moss Path Scarlet Oak | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/moss-path-scarlet-oak) |
| 11-30 | D | The Pilgrim Path Nikko Fir | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/pilgrim-path-nikko-fir) |
| 11-30 | F |  | ? | a reader's photograph, published | not live yet |
| 11-30 | G |  | ? | a reader's photograph, published | not live yet |
| 11-30 | H |  | ? | a reader's photograph, published | not live yet |
| 11-30 | I |  | ? | a reader's photograph, published | not live yet |
| 11-30 | I |  | ? | a reader's photograph, published | not live yet |
| 11-30 | I |  | ? | a reader's photograph, published | not live yet |
| 11-30 | I |  | ? | a reader's photograph, published | not live yet |
| 11-30 | I |  | ? | a reader's photograph, published | not live yet |
| 11-30 | I |  | ? | a reader's photograph, published | not live yet |
| 11-30 | J |  | ? | a reader's photograph, published | not live yet |
| 11-30 | J |  | ? | a reader's photograph, published | not live yet |
| 11-30 | K | Winfield Scott's Olive Trees | Scottsdale | a reader's photograph, published | [live](https://ancienttrees.app/scottsdale/winfield-scotts-olive-trees) |
| 11-30 | L | Yang Na of the City Pillar, Wat Chedi Luang | Chiang Mai | a reader's photograph, published | [live](https://ancienttrees.app/chiang-mai/yang-na-of-the-city-pillar-wat-chedi-luang) |
| 11-30 | M | The Plane Tree of Gråbrødre Torv | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/plane-tree-of-grabrodre-torv) |
| 11-30 | N |  | ? | a reader's photograph, published | not live yet |
| 11-30 | O |  | ? | a reader's photograph, published | not live yet |
| 11-30 | P |  | ? | a reader's photograph, published | not live yet |
| 11-30 | Q | The DeSoto Oak | Tampa | a reader's photograph, published | [live](https://ancienttrees.app/tampa/desoto-oak) |
| 11-30 | R | The English Elm of Stuyvesant Square | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/english-elm-of-stuyvesant-square) |
| 11-30 | S | The Ginkgo of Đardin | Split | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/split/ginkgo-of-dardin) |
| 11-30 | R | The Willow Oak of Steinway Street | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/willow-oak-of-steinway-street) |
| 12-01 | T | The Ada Tree | Powelltown | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/powelltown/ada-tree) |
| 12-01 | T | The Myrtle Beech of Maits Rest | Apollo Bay | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/apollo-bay/myrtle-beech-of-maits-rest) |
| 12-01 | U | The Black Walnut of Đardin | Split | a reader's photograph, published | [live](https://ancienttrees.app/split/black-walnut-of-dardin) |
| 12-01 | V |  | ? | a reader's photograph, published | not live yet |
| 12-01 | W |  | ? | a reader's photograph, published | not live yet |
| 12-01 | W |  | ? | a reader's photograph, published | not live yet |
| 12-01 | T | The Myrtle Beech of Maits Rest | Apollo Bay | a reader's correction changed the page | - |
- From 22 readers: reader I 6, reader D 4, reader T 3, reader C 2, reader J 2, reader R 2, reader W 2, reader B 1, reader E 1, reader F 1, reader G 1, reader H 1, reader K 1, reader L 1, reader M 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader S 1, reader U 1, reader V 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-02 | The Black Pine of Ebner-Eschenbach-Par | Vienna | - | open | - |
| 2026-12-02 | The Black Pine of Ebner-Eschenbach-Par | Vienna | - | open | - |
| 2026-12-02 | Bunya Pine, Araucaria bidwillii | Melbourne, Australia | - | open | - |
| 2026-12-02 | A tree in Hangzhou | - | - | open | - |
| 2026-12-02 | A tree in Hangzhou | - | - | open | - |
| 2026-12-01 | Montezuma Cypress, Taxodium mucronatum | Melbourne, Australia | - | open | - |
| 2026-11-30 | The Willow Pond Dawn Redwood | Boston | - | hold | - |
| 2026-11-30 | The Plane Tree of Gråbrødre Torv | Copenhagen | - | hold | - |
| 2026-11-28 | The Weeping Beech of Assistens | Copenhagen | - | hold | - |
| 2026-11-28 | The Handkerchief Tree of Assistens | Copenhagen | - | other_tree | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |
| 2026-11-28 | The Ficus of Piazza Marina | Palermo | - | reject | - |
| 2026-11-28 | The Ficus of Piazza Marina | Palermo | - | reject | - |
| 2026-11-28 | The Elm Allee of Literary Walk | New York | - | hold | - |

20 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** berw (3 times), irvi (3 times), seattle (3 times), 21702 (2 times), 55422 (2 times), london (2 times), melbourne (2 times), new york (2 times), oxford (2 times), portland (2 times), rogers (2 times), saint joh (2 times), springfield virginia (2 times), virginia (2 times), washingt (2 times), winchester (2 times), 40206, australia, ba1 6jr, balt.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 6 | crash | 1.0.5 (47) | (no AncientTrees frame) | 2 | 2026-12-01 | fixed in build 48, released |

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 78 | 31 |
| map | 33 | 20 |
| feed | 17 | 5 |
| my-trees | 6 | 2 |
| discover/trending | 6 | 3 |
| discover | 5 | 2 |
| discover/best | 5 | 4 |
| discover/visitors | 4 | 2 |
| search | 3 | 3 |
| discover/species | 1 | 1 |
| map/species | 1 | 1 |
| discover/more-near-you | 1 | 1 |

| Discover row | Taps | People |
|---|---:|---:|
| best | 6 | 5 |
| trending | 6 | 3 |
| visitors | 4 | 2 |
| cities | 3 | 3 |
| more-near-you | 3 | 2 |
| records | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-22 | 204 | 351 | 58.1% | 5.2 |
| 11-23 | 32 | 82 | 39.0% | 12.0 |
| 11-24 | 255 | 381 | 66.9% | 5.0 |
| 11-25 | 102 | 166 | 61.4% | 6.7 |
| 11-26 | 42 | 108 | 38.9% | 25.1 |
| 11-27 | 24 | 52 | 46.2% | 11.2 |
| 11-28 | 17 | 57 | 29.8% | 26.8 |
| 11-29 | 25 | 70 | 35.7% | 20.5 |
| 11-30 | 24 | 76 | 31.6% | 25.0 |
| 12-01 *partial* | 5 | 41 | 12.2% | 33.2 |
| **window** | **730** | **1384** | **52.7%** | |
- Top queries (10d): ancient trees app (i738, p1); app ancient trees (i14, p1); ancient tree app (i10, p3); ancient tree (i28, p33); ancient trees (i18, p34)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-25 | 314 | 9 | 2.9% |
| 11-26 | 218 | 6 | 2.8% |
| 11-27 | 165 | 10 | 6.1% |
| 11-28 | 152 | 5 | 3.3% |
| 11-29 | 194 | 8 | 4.1% |
| 11-30 | 247 | 11 | 4.5% |
| 12-01 | - | - | 0.0% |
| **7 days** | **1290** | **49** | **3.8%** |
- Week before: 1731 impressions, 68 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-01T07:30 | 4.4 | 0 | 4 | 0 | - |
| 12-01T13:49 | 0.0 | 0 | 1 | 0 | - |
| 12-01T18:29 | 0.0 | 0 | 1 | 0 | - |
| 12-01T20:29 | 0.0 | 0 | 1 | 0 | - |
| 12-02T00:49 | 0.0 | 0 | 2 | 0 | - |
| 12-02T03:08 | 0.0 | 0 | 1 | 0 | - |
| **6 runs** | **4** | **0** | **10** | | |

- 6 of 6 produced no trees; 5 wrote nothing to LOG.md; last build that went live: 15h ago, 12 failed since.

**What they made**

- Photographs readers sent, queued for a look; vouched ones live
- Photographs readers sent, queued for a look; vouched ones live
- Contributor replies and ambassador invitations sent, log updated
- Vendor 25 photograph file(s) onto our own domain
- Contributor replies and ambassador invitations sent, log updated
- Photographs readers sent, queued for a look; vouched ones live
- Photographs readers sent, queued for a look; vouched ones live
- Readers told their tree or photograph is live, after the deploy
- Record when each page last changed
- Reader judge: Goll Woods rock elm (state champion sign) and 1692 bur oak live; white oak's sign read onto its page
- Readers told their tree or photograph is live, after the deploy
- Reader judge: Mangaluru, the Root Curtain Banyan of Bolar (mlr_003), a reader's 'not sure which' photo that shows neither rain tree; place texts say three trees; report 1000176 closed
- Record when each page last changed
- Reader judge: a reader's photograph of the Black Walnut of Đardin in Split, the tree's first

Machine: 10 chain attempts yesterday, 10 got real work time (~68 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c717/i1121); /it (c3/i15); /explore (c3/i14); /app (c1/i16); /contribute (c1/i9)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'android' (i4, p2)
    - 'ancienttrees' (i3, p3)
    - 'ancienttrees.app' (i1, p1)
    - 'dove la scarico' (i1, p2)
    - 'download' (i1, p1)
    - 'hidde burgmans' (i1, p3)
    - "non trovo l'app su play store" (i1, p2)
    - 'trova app' (i1, p1)
    - and 3 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 277 | 8 | 29 | 0.10 | 0 |
| Not yet rich | 540 | 12 | 28 | 0.05 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| tenerife | 0 | 18 | 0.0% | 80.1 | 0.4% | arbol drago tenerife (i2, p90) |
| malaga | 0 | 12 | 0.0% | 84.2 | 0.4% | árboles históricos de málaga (i11, p92) |
| montreal | 0 | 10 | 0.0% | 68.7 | 0.4% | century trees (i1, p96) |
| paris | 0 | 10 | 0.0% | 29.1 | 0.4% | trees of paris (i2, p92) |

- Plus 255 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 3 people in 7 days, 1 of them got in afterwards.

## 2026-11-30 (previous UTC day)

**Today: 32 android waitlist signups arrived yesterday (2426 total); 14 tree submissions and 4 feedback reports arrived yesterday (756 submissions of every kind in all); 19 accounts were opened yesterday (1247 accounts in all).**

**North star: 425 people have uploaded a tree or photo of their own (+94 this week); 73 of them did it on more than one day (+23). 831 of 5214 trees have a photograph of their own (+104 this week); 1062 only a stock photo, 3321 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 421 | 0 |
| ... of which from search | every search engine | 92 | 0 |
| ... from Google | Google's recovery | 76 | 0 |
| ... from Bing | Bing | 7 | 0 |
| Website visitors who came back | people who stay | 85 | 0 |
| App downloads (first-time) | people | 1593 | 3553 |
| New accounts | people | 229 | 382 |
| Phones back within 30 days | people who stay | 12 of 29 | 9 of 21 |
| Trees saved to Want to go | intent | 380 | 355 |
| Trees collected | goal 1: stood at a tree | 210 | 401 |
| Readers' contributions | data: trees, photos, corrections | 286 | 554 |
| Worth-it votes | one tap, not a contribution | 65 | 94 |
| Shares (app and web) | word of mouth, since 10-30 | 200 | 257 |
| Visits from a shared link | what sharing brings | 30 | 87 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web red, iOS orange, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | orange: 2 compliance fix(es) open | orange: 2 compliance fix(es) open | grey: no checks wired yet |
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | grey: no checks wired yet |
| Open bugs | green | orange: 2 open | grey: no checks wired yet |

**Plus question** (25 answers, 0 new; 8 asked to be told; 13 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Recommended tree walks for a city trip | 8 |
| Something else | 8 |
| Download offline maps | 7 |
| Seasonal alerts when trees are at their best | 7 |

**Fixed since 29 Nov: 8.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 30 Nov | Web | A reader's second and third photographs of one sending showed no name under them (the Udrycze-Koniec lime): readerPhotoId() refused sight... | a person | yes |
| 30 Nov | iPhone | Undo after removing a save or a tick stayed 4 seconds, too short to reach (build 46 round) | our test walk | yes |
| 30 Nov | iPhone | Deleting your own note had no Undo, the one removal with no way back (build 46 round) | our test walk | yes |
| 30 Nov | iPhone | The tree page's corner map stayed light in dark mode: the snapshot read UITraitCollection.current inside an async task (build 46 round) | our test walk | yes |
| 30 Nov | iPhone | Light flash at a cold start in dark mode: the map loaded the light style before the window carried the app's Appearance (build 46 round) | our test walk | yes |
| 30 Nov | iPhone | Edit tree and Suggest an edit drew Apple's own map (purple at night) instead of ours (build 46 round) | our test walk | yes |
| 30 Nov | Web | Reader judge intake read only the first 1,000 shared sightings (Supabase's silent row cap); every share after 2026-11-29 evening went unj... | a person | yes |
| 29 Nov | Web | Contribute form drops a photo without a word: if a picked photo cannot be read or its upload fails, the tree is sent without it and the s... | a person | yes |

**New ambassadors yesterday: 3.** Ricardo S. (Groningen); Peter Kálnai (Warsaw); Michael H. (Munich). Each got the mail and the badge automatically; 70 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you: nothing.** Feedback handled and recorded: 109 (`python3 scripts/feedback.py`). Reader judge: 58 agent minutes yesterday, 330 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-24 | 11-25 | 11-26 | 11-27 | 11-28 | 11-29 | 11-30 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 61 | 109 | 56 | 38 | 34 | 60 | 102 | **460** |
| New accounts | 74 | 41 | 24 | 30 | 16 | 25 | 19 | **229** |
| Saves | 124 | 146 | 19 | 14 | 23 | 14 | 40 | **380** |
| Android waitlist | 76 | 50 | 19 | 15 | 8 | 24 | 32 | **224** |
| App downloads | 674 | 328 | 120 | 93 | 69 | 144 | – | **1428** |
| App deletions | 12 | 12 | 8 | 16 | 5 | 7 | – | **60** |
| App phones | 774 | 579 | 360 | 329 | 328 | 347 | 306 | **2408** |
| Trees opened in the app | 1401 | 922 | 738 | 447 | 520 | 606 | 532 | **5166** |
| Trees collected | 14 | 9 | 8 | 9 | 29 | 23 | 5 | **97** |
| Trees sent | 20 | 19 | 7 | 17 | 9 | 8 | 14 | **94** |
| Pin moved | 8 | 1 | 7 | 2 | 3 | 3 | 0 | **24** |
| Written feedback | 6 | 3 | 8 | 2 | 2 | 4 | 5 | **30** |
| Report on a tree | 3 | 1 | 0 | 0 | 3 | 0 | 1 | **8** |
| Collected far from our pin | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |
| Worth-it votes | 9 | 8 | 2 | 6 | 17 | 15 | 8 | **65** |
| Ambassador asks | 2 | 1 | 0 | 1 | 0 | 0 | 0 | **4** |
| Website photos | 0 | 0 | 0 | 1 | 2 | 0 | 0 | **3** |
| iPhone photos | 38 | 21 | 19 | 25 | 19 | 19 | 18 | **159** |
| Android photos | 1 | 5 | 2 | 4 | 19 | 13 | 1 | **45** |
| Tree notes | 6 | 0 | 3 | 1 | 11 | 6 | 4 | **31** |
| Photo likes | 5 | 2 | 3 | 2 | 5 | 0 | 3 | **20** |
| App Store reviews | 0 | 1 | 0 | 0 | 1 | 0 | 0 | **2** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (5 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-11-30 | A | The Heimanseik | Amsterdam | Pedunculate Oak (Quercus robur | - | hold | - |
| 2026-11-30 | A | - | Amsterdam | - | - | hold | - |
| 2026-11-30 | B | Lacebark Elm | - | Lacebark Elm | 30 cm | hold | - |
| 2026-11-30 | C | - | - | - | - | hold | - |
| 2026-11-29 | D | - | Royal Leamington Spa | Pine (Pinus sp.) | - | hold | - |
- From 4 readers: reader A 2, reader B 1, reader C 1, reader D 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-11-30)

- a symbolicated trace of 0x13ab0 would settle the SIGBUS if it repeats.
- yes or no on the account-side draft table for Android.
- re-dispatch ios.yml, postbox.yml and livecheck.yml from a session.
- reaches phones with the next iOS and Android builds.
- upload build 46 from the Organizer, the five TestFlight checks, phased release at submit; then paste supabase/profiles-lockdown.sql once 46 and the Android build are in the stores.
- supabase/profiles-lockdown.sql (own row only; a follow readable by others only between two public profiles)
- drafts/reply-reader-1000170-2026-11-30.md asks the reader which tree is gone and for a photograph of the spot.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 11-29 | E | The Dragon Tree of the Orto Botanico | Catania | a reader's photograph, published | [live](https://ancienttrees.app/catania/dragon-tree-of-the-orto-botanico) |
| 11-29 | F | The Copper Curtain of Soseto | Gavardo | a reader's photograph, published | [live](https://ancienttrees.app/gavardo/copper-curtain-of-soseto) |
| 11-29 | G | The Downy Oak of Capodimonte | Naples | a reader's photograph, published | [live](https://ancienttrees.app/naples/downy-oak-of-capodimonte) |
| 11-29 | H |  | ? | a reader's photograph, published | not live yet |
| 11-29 | H |  | ? | a reader's photograph, published | not live yet |
| 11-29 | I | The Argyle Street Ash | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/argyle-street-ash) |
| 11-29 | I | The Argyle Street Ash | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/argyle-street-ash) |
| 11-29 | I | The Suffragette Oak | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/suffragette-oak) |
| 11-29 | I | The Suffragette Oak | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/suffragette-oak) |
| 11-29 | J | Wilmington Yew | Wilmington | a reader's photograph, published | [live](https://ancienttrees.app/wilmington-east-sussex/wilmington-yew) |
| 11-29 | I | The Red Conifer by the Pond | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/red-conifer-by-the-pond) |
| 11-29 | K |  | ? | a reader's photograph, published | not live yet |
| 11-29 | D | The Sweet Gum on the Aviary Path | Royal Leamington Spa | a reader's photograph, published | [live](https://ancienttrees.app/leamington-spa/sweet-gum-on-the-aviary-path) |
| 11-29 | L |  | ? | a reader's photograph, published | not live yet |
| 11-29 | M | The Willow Pond Dawn Redwood | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/willow-pond-dawn-redwood) |
| 11-29 | M | The Willow Pond Dawn Redwood | Boston | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/boston/willow-pond-dawn-redwood) |
| 11-29 | N | The Pepper Tree of Carrer Joaquim Blume | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/pepper-tree-of-carrer-joaquim-blume) |
| 11-30 | D | The Caucasian Oak in Jephson Gardens | Royal Leamington Spa | a reader's photograph, published | [live](https://ancienttrees.app/leamington-spa/caucasian-oak-in-jephson-gardens) |
| 11-30 | N | The Japanese Pagoda Tree of Carrer de la Guardia Urbana | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/japanese-pagoda-tree-of-carrer-de-la-guardia-urbana) |
| 11-30 | M | The Sedum Path Himalayan Pine | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/sedum-path-himalayan-pine) |
| 11-30 | N | The Osage Orange of Carrer Maria Montessori | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/osage-orange-of-carrer-maria-montessori) |
| 11-30 | M | The Anemone Path Zelkova | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/anemone-path-zelkova) |
| 11-30 | O | The Parish Yew, Leigh Woods | Bristol | a reader's photograph, published | [live](https://ancienttrees.app/bristol/parish-yew-leigh-woods) |
| 11-30 | M | The Moss Path Scarlet Oak | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/moss-path-scarlet-oak) |
| 11-30 | M | The Pilgrim Path Nikko Fir | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/pilgrim-path-nikko-fir) |
| 11-30 | P |  | ? | a reader's photograph, published | not live yet |
| 11-30 | Q |  | ? | a reader's photograph, published | not live yet |
| 11-30 | R |  | ? | a reader's photograph, published | not live yet |
| 11-30 | S |  | ? | a reader's photograph, published | not live yet |
| 11-30 | S |  | ? | a reader's photograph, published | not live yet |
| 11-30 | S |  | ? | a reader's photograph, published | not live yet |
| 11-30 | S |  | ? | a reader's photograph, published | not live yet |
| 11-30 | S |  | ? | a reader's photograph, published | not live yet |
| 11-30 | S |  | ? | a reader's photograph, published | not live yet |
| 11-30 | T |  | ? | a reader's photograph, published | not live yet |
| 11-30 | T |  | ? | a reader's photograph, published | not live yet |
| 11-30 | U | Winfield Scott's Olive Trees | Scottsdale | a reader's photograph, published | [live](https://ancienttrees.app/scottsdale/winfield-scotts-olive-trees) |
| 11-30 | V | Yang Na of the City Pillar, Wat Chedi Luang | Chiang Mai | a reader's photograph, published | [live](https://ancienttrees.app/chiang-mai/yang-na-of-the-city-pillar-wat-chedi-luang) |
| 11-30 | W | The Plane Tree of Gråbrødre Torv | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/plane-tree-of-grabrodre-torv) |
| 11-30 | X |  | ? | a reader's photograph, published | not live yet |
| 11-30 | Y |  | ? | a reader's photograph, published | not live yet |
| 11-30 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-30 | A1 | The DeSoto Oak | Tampa | a reader's photograph, published | [live](https://ancienttrees.app/tampa/desoto-oak) |
| 11-30 | B1 | The English Elm of Stuyvesant Square | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/english-elm-of-stuyvesant-square) |
| 11-30 | C1 | The Ginkgo of Đardin | Split | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/split/ginkgo-of-dardin) |
| 11-30 | B1 | The Willow Oak of Steinway Street | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/willow-oak-of-steinway-street) |
| 11-29 | O | The Parish Yew, Leigh Woods | Bristol | a reader's correction changed the page | - |
| 11-29 | D1 | chestnut | Scarborough, UK | a reader's feedback changed the page | - |
| 11-29 | E1 | Sugar Maple | Ottawa | a reader's tree changed the page | - |
| 11-29 | L | D73478FA-E39A-4757-8A48-45EC7674AA24 | Tandridge | a reader's feedback changed the page | - |
| 12-01 | F1 | The Myrtle Beech of Maits Rest | Apollo Bay | a reader's correction changed the page | - |
- From 29 readers: reader M 6, reader S 6, reader I 5, reader N 3, reader B1 2, reader D 2, reader H 2, reader L 2, reader O 2, reader T 2, reader A1 1, reader C1 1, reader D1 1, reader E 1, reader E1 1, reader F 1, reader F1 1, reader G 1, reader J 1, reader K 1, reader P 1, reader Q 1, reader R 1, reader U 1, reader V 1, reader W 1, reader X 1, reader Y 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-11-30 | The Willow Pond Dawn Redwood | Boston | - | hold | - |
| 2026-11-30 | The Plane Tree of Gråbrødre Torv | Copenhagen | - | hold | - |
| 2026-11-28 | The Weeping Beech of Assistens | Copenhagen | - | hold | - |
| 2026-11-28 | The Handkerchief Tree of Assistens | Copenhagen | - | other_tree | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |
| 2026-11-28 | The Ficus of Piazza Marina | Palermo | - | reject | - |
| 2026-11-28 | The Ficus of Piazza Marina | Palermo | - | reject | - |
| 2026-11-28 | The Elm Allee of Literary Walk | New York | - | hold | - |
| 2026-11-27 | Bella di Ceciliano | Arezzo | - | reject | - |
| 2026-11-27 | Bella di Ceciliano | Arezzo | - | reject | - |
| 2026-11-26 | The Preston Twin | Brighton | - | reject | - |
| 2026-11-26 | The Cedar of the University Campus | Varese | - | reject | - |
| 2026-11-26 | The Act of Union Beeches of North Berw | North Berwick | - | hold | - |
| 2026-11-26 | The Sweet Chestnut of Greenwich Park | London | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** toronto (5 times), ottawa (4 times), winnipeg (4 times), montreal (3 times), regina (3 times), desoto oak (2 times), london (2 times), nice (2 times), paris (2 times), vancouver (2 times), alexandria, alicante, ascoli, asheville, ashford, berlin, bhopal, bologna, bost, boston.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 17 | 3 |
| feed | 12 | 4 |
| map | 9 | 5 |
| discover/trending | 6 | 3 |
| discover | 5 | 2 |
| search | 3 | 3 |
| discover/best | 3 | 2 |
| discover/species | 1 | 1 |
| discover/visitors | 1 | 1 |
| discover/more-near-you | 1 | 1 |

| Discover row | Taps | People |
|---|---:|---:|
| trending | 6 | 3 |
| best | 3 | 2 |
| visitors | 1 | 1 |
| cities | 1 | 1 |
| more-near-you | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-21 | 15 | 47 | 31.9% | 15.7 |
| 11-22 | 204 | 351 | 58.1% | 5.2 |
| 11-23 | 32 | 82 | 39.0% | 12.0 |
| 11-24 | 255 | 381 | 66.9% | 5.0 |
| 11-25 | 102 | 166 | 61.4% | 6.7 |
| 11-26 | 42 | 108 | 38.9% | 25.1 |
| 11-27 | 24 | 52 | 46.2% | 11.2 |
| 11-28 | 17 | 57 | 29.8% | 26.8 |
| 11-29 | 25 | 70 | 35.7% | 20.5 |
| 11-30 *partial* | 23 | 65 | 35.4% | 24.2 |
| **window** | **739** | **1379** | **53.6%** | |
- Top queries (10d): ancient trees app (i737, p1); app ancient trees (i14, p1); ancient tree app (i10, p3); ancient tree (i25, p32); ancient trees (i19, p32)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-23 | 257 | 11 | 4.3% |
| 11-24 | 258 | 11 | 4.3% |
| 11-25 | 314 | 9 | 2.9% |
| 11-26 | 218 | 6 | 2.8% |
| 11-27 | 165 | 10 | 6.1% |
| 11-28 | 152 | 5 | 3.3% |
| 11-29 | - | - | 0.0% |
| **7 days** | **1364** | **52** | **3.8%** |
- Week before: 1597 impressions, 67 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 11-30T08:09 | 6.4 | 0 | 8 | 0 | Boston |
| 11-30T10:28 | 7.4 | 0 | 14 | 0 | Granada, Leipzig, Melbourne |
| 11-30T12:49 | 11.5 | 0 | 9 | 1 | Bamberg, Chatenay Malabry, Kyoto, Padua, +1 more |
| 11-30T15:08 | 7.9 | 1 | 6 | 1 | Udrycze Koniec +1 |
| 11-30T18:04 | 6.1 | 0 | 7 | 1 | - |
| 11-30T20:29 | 5.4 | 0 | 7 | 0 | - |
| 11-30T22:29 | 5.8 | 0 | 6 | 0 | - |
| 12-01T00:48 | 6.2 | 0 | 6 | 0 | - |
| 12-01T03:09 | 5.2 | 0 | 4 | 0 | - |
| 12-01T07:30 | 4.4 | 0 | 4 | 0 | - |
| **10 runs** | **66** | **1** | **71** | | |

- 9 of 10 produced no trees; 1 to 1 commands refused per run; last build that went live: 0h ago.

**What they made**

- Answer iOS build 47 SIGBUS report; log night window
- Compliance review: 0 new finding(s)
- Fresh-eyes review: 8 finding(s)
- Fresh-eyes review: 4 finding(s)
- Answer two unanswered app crash reports, log the night window
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: Maits Rest myrtle beech pin moved to a reader's GPS fix on the walk
- Weekly analysis: restore DATA.md and add the 2026-12-01 entry
- Weekly analysis
- iOS: the heart's count tap area ends on the screen edge, not 6 points past it (appfit CLIPPED on Feed and Visitors, the scheduled ios.yml failure)
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Reader judge: the Willow Oak of Steinway Street gets a reader's four photographs and its web page; New York counts 32

Machine: 12 chain attempts yesterday, 12 got real work time (~132 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c726/i1125); /it (c3/i15); /explore (c3/i14); /app (c1/i16); /contribute (c1/i10)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'android' (i4, p2)
    - 'ancienttrees' (i3, p3)
    - 'dove la scarico' (i1, p2)
    - 'download' (i1, p1)
    - 'hidde burgmans' (i1, p3)
    - "non trovo l'app su play store" (i1, p2)
    - 'trova app' (i1, p1)
    - 'ancestral trees' (i1, p70)
    - and 1 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 277 | 9 | 29 | 0.10 | 0 |
| Not yet rich | 536 | 12 | 25 | 0.05 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| tenerife | 0 | 16 | 0.0% | 82.8 | 0.4% | arbol drago tenerife (i2, p90) |
| malaga | 0 | 11 | 0.0% | 82.7 | 0.4% | árboles históricos de málaga (i10, p91) |
| paris | 0 | 10 | 0.0% | 29.1 | 0.4% | trees of paris (i2, p92) |

- Plus 256 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 3 people in 7 days, 1 of them got in afterwards.

## Weekly analysis 2026-12-01

Eighteenth weekly analysis. Reads 11-23 to 11-29 against 11-16 to 11-22, from the 11-29 daily entry (the newest, and the only one with a full week of day rows). App downloads for 11-29 are not in yet (Apple lags a day) and Google's 11-29 row is partial.

**Scorecard**

| Week | Google impr. | Google clicks | CTR | Position | Bing impr. / clicks | Visitors (GA, new) | From Google | Downloads (first-time) | New accounts | Saves | Readers' contributions |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 11-16 to 11-22 | 570 (to 11-21) | 260 | 46% | 6.6 to 32.5 | 1,248 / 54 | 3,042 | 70 | 6,957 | 539 | 402 | 624 |
| 11-23 to 11-29 | 901 | 494 | 55% | 5.0 to 26.8 | 1,364 / 52 (to 11-28) | 329 | 71 | 1,941 | 252 | 397 | 329 |

Per day, accounts 42 / 74 / 41 / 24 / 30 / 16 / 25; downloads 165 / 674 / 328 / 120 / 93 / 69 (11-29 not in); Google clicks 32 / 255 / 102 / 42 / 24 / 17 / 22. Two Google spikes (11-22 with 204 clicks, 11-24 with 255), then a floor of about 20 clicks a day. The spikes sit at CTR 58% and 67% at position 5, which is the brand query ("ancient trees app", 737 impressions at position 1); "ancient tree" and "ancient trees" sit at positions 30 to 32. Device and per-visit ratios are not in the entries, so none is claimed.

**Outreach yield** (data/mail-yield.json, mailbox read true, built 11-30; weeks keyed by the Monday of our first mail; week before last = 11-16)

| Group | Mailed, week of 11-16 | Answered of those | Mailed, total | Answered, total | Rate | Linked |
|---|---:|---:|---:|---:|---:|---:|
| archive | 0 | 0 | 27 | 6 | 22% | 0 |
| nature | 0 | 0 | 83 | 8 | 10% | 1 |
| guide | 4 | 0 | 43 | 2 | 5% | 1 |
| source | 0 | 0 | 64 | 9 | 14% | 0 |
| press | 30 | 3 | 208 | 13 | 6% | 0 |
| tourism | 1 | 1 | 20 | 6 | 30% | 0 |
| garden | 0 | 0 | 97 | 11 | 11% | 0 |
| society | 0 | 0 | 149 | 25 | 17% | 1 |
| council | 2 | 1 | 60 | 10 | 17% | 0 |
| other | 1,275 | 33 | 2,238 | 119 | 5% | 2 |

The week of 11-16 sent 1,312 mails; 38 answered so far (3%). The week of 11-23 sent 674 (other 616, press 52); 15 answered, too young to judge. Five links in all, none new in two weeks.

**What moved:**
1. The Guardian aftershock has flattened: downloads fell from 6,957 to 1,941 a week, accounts from 539 to 252, contributions from 624 to 329. By the end of the week downloads sit at 69 to 120 a day and accounts at 16 to 30, still far above the 2 a day before 11-15.
2. Google clicks rose (260 to 494) only through two brand-query spikes; the floor is about 20 a day and no tree query appears. Noise level for page recovery.
3. GA visitors read 329 against 3,042, but GA shows 0 for 11-23 and the earlier week held the Guardian day; from Google is flat (71 against 70). Read it as the floor, not a collapse.
4. Bing is flat (1,364 impressions, 52 clicks against 1,248 / 54); its index grew from 4,929 to 5,218 pages.
5. 420 people have sent a tree or photo (+109); 71 did it on more than one day (+23). Phones back within 30 days 13 of 35 (8 of 16 before). Saves held at about 400.

**Suggestions, ranked:**
1. **[run]** Write the day-7 and day-30 read of the Guardian cohort (11-15 and 11-16 arrivals) from PostHog. With downloads at 69 to 120 a day and deletions at 5 to 16 a day, it decides whether the spike was traffic or users. The 30-day row (13 of 35) measures cohorts from five weeks ago and cannot answer it.
2. **[FOR HIDDE]** Outreach volume against yield: 2,238 "other" mails answered 119 (5%) with 2 links, while the small groups answer better (archive 22%, tourism 30%, society 17%, council 17%, from 20 to 149 mails each). Press had 208 mails, 13 answers, 0 links. Decide whether the next waves are fewer, pitched mails to those groups.
3. **[run]** Search-term gaps: the 11-29 "Searched yesterday" list is Canada-heavy (toronto 7, canada 6, edmonton 4, ottawa 4, calgary 3, halifax 2, ontario 2, british columbia 4, comfort maple 2, ancient forest 2). Check each against data/cities, leads and register scouting; Canada is a focus country, so a city with searches and no page is a lead.
4. **[run]** Quality lights not green: Web and iOS next version orange on 2 compliance fixes each, Live Web orange on a new error type ("TypeError: undefined has no property 'disabledUntilTimestamp'" in a promise), iOS 2 open bugs. This is rung-2 work.
5. **[sessie]** Feedback rows 1883 and 1884 are mail replies with no text, probably photo attachments; the filing script keeps text only, so photos are dropped. Make it keep attachments, since photos are the data we want.

**Watch next week:** whether the daily floor holds at 70 to 120 downloads and 16 to 40 accounts; Google clicks net of brand spikes (about 20 a day) and whether any non-brand tree query appears; the 11-16 batch's final answer rate (3% now); the reader judge's agent minutes (454 in 7 days, down from 981).

## 2026-11-29 (previous UTC day)

**Today: 24 android waitlist signups arrived yesterday (2402 total); 8 tree submissions and 4 feedback reports arrived yesterday (740 submissions of every kind in all); 25 accounts were opened yesterday (1231 accounts in all).**

**North star: 420 people have uploaded a tree or photo of their own (+109 this week); 71 of them did it on more than one day (+23).**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 329 | 0 |
| ... of which from search | every search engine | 85 | 0 |
| ... from Google | Google's recovery | 71 | 0 |
| ... from Bing | Bing | 5 | 0 |
| Website visitors who came back | people who stay | 66 | 0 |
| App downloads (first-time) | people | 1941 | 6957 |
| New accounts | people | 252 | 539 |
| Phones back within 30 days | people who stay | 13 of 35 | 8 of 16 |
| Trees saved to Want to go | intent | 397 | 402 |
| Trees collected | goal 1: stood at a tree | 254 | 520 |
| Readers' contributions | data: trees, photos, corrections | 329 | 624 |
| Worth-it votes | one tap, not a contribution | 67 | 128 |
| Shares (app and web) | word of mouth, since 10-30 | 240 | 321 |
| Visits from a shared link | what sharing brings | 38 | 104 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web orange, iOS orange, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | orange: 2 compliance fix(es) open | orange: 2 compliance fix(es) open | grey: no checks wired yet |
| Live | orange: 1 new error type(s), first "TypeError: undefined has no property 'disabledUntilTimestamp" in promise | green | grey: no checks wired yet |
| Open bugs | green | orange: 2 open | grey: no checks wired yet |

**Plus question** (25 answers, 1 new; 8 asked to be told; 13 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Recommended tree walks for a city trip | 8 |
| Something else | 8 |
| Download offline maps | 7 |
| Seasonal alerts when trees are at their best | 7 |

**Fixed since 19 Nov: 6.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 29 Nov | Web | Contribute form drops a photo without a word: if a picked photo cannot be read or its upload fails, the tree is sent without it and the s... | a person | yes |
| 29 Nov | Web | Automatic mails (congratulation, bug fixed, ambassador) went twice when two runs overlapped: 11 readers, 3 fixed-mails, 7 ambassador mail... | a person | yes |
| 29 Nov | Android | Android: switching tabs threw the tab away, so Feed's Near you came back as Everyone and Discover's scroll and every remembered state res... | a person | yes |
| 29 Nov | Web | Two runs sent the same reader the same tree congratulation, nine minutes apart (Bentivoglio, 2026-11-28) | a person | yes |
| 29 Nov | Web | Android: ages in one list format differently ("9550 years" beside "3,350 years"); the Oldest pill on Discover wraps to two lines. The wor... | code review | no |
| 29 Nov | Android | Android: adding a tree, the reader could not set the tree's place on the map although location was on (the pin went to Amsterdam), and co... | a person | yes |

**New ambassadors yesterday: 2.** Madeleine W. (Waipoua Forest); Alex R. (Warlingham). Each got the mail and the badge automatically; 69 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (4; everything else handled and recorded, 101 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 1864 | your call | Chestnut's spot (woodland beside the road) put on its page; reader asks about photos that never reached the submissions, reply drafted |
| feedback 1883 | your call | Mail reply with no text, sent right after we asked for the Scarborough photos again; any photos attached sit in the inbox, the filing script keeps text only |
| feedback 1884 | your call | Second mail reply with no text from the same reader, probably more photos attached; look in the inbox, then the photos can go on sca_001/sca_002 |
| feedback 1889 | your call | ambassador badge for Warlingham granted; page now names the hollow yew and the 1998 Conservation Foundation estimate as the reader reports, girth from the Ancient Yew Group; question about adding photos answered in a draft |

Reader judge: 56 agent minutes yesterday, 454 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-23 | 11-24 | 11-25 | 11-26 | 11-27 | 11-28 | 11-29 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 0 | 61 | 109 | 56 | 38 | 34 | 60 | **358** |
| New accounts | 42 | 74 | 41 | 24 | 30 | 16 | 25 | **252** |
| Saves | 89 | 124 | 146 | 19 | 14 | 23 | 15 | **430** |
| Android waitlist | 35 | 76 | 50 | 19 | 15 | 8 | 24 | **227** |
| App downloads | 165 | 674 | 328 | 120 | 93 | 69 | – | **1449** |
| App deletions | 7 | 12 | 12 | 8 | 16 | 5 | 7 | **67** |
| App phones | 407 | 774 | 579 | 360 | 329 | 328 | 347 | **2496** |
| Trees opened in the app | 704 | 1401 | 922 | 738 | 447 | 520 | 606 | **5338** |
| Trees collected | 17 | 14 | 9 | 8 | 9 | 29 | 23 | **109** |
| Trees sent | 35 | 20 | 19 | 7 | 17 | 9 | 8 | **115** |
| Pin moved | 3 | 8 | 1 | 7 | 2 | 3 | 3 | **27** |
| Written feedback | 3 | 6 | 3 | 8 | 2 | 2 | 4 | **28** |
| Report on a tree | 3 | 3 | 1 | 0 | 0 | 3 | 0 | **10** |
| Worth-it votes | 10 | 9 | 8 | 2 | 6 | 17 | 15 | **67** |
| Ambassador asks | 2 | 2 | 1 | 0 | 1 | 0 | 0 | **6** |
| Website photos | 1 | 0 | 0 | 0 | 1 | 2 | 0 | **4** |
| iPhone photos | 55 | 38 | 21 | 19 | 25 | 19 | 19 | **196** |
| Android photos | 4 | 1 | 5 | 2 | 4 | 19 | 13 | **48** |
| Tree notes | 6 | 6 | 0 | 3 | 1 | 11 | 6 | **33** |
| Photo likes | 3 | 5 | 2 | 3 | 2 | 5 | 0 | **20** |
| App Store reviews | 1 | 0 | 1 | 0 | 0 | 1 | 0 | **3** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (5 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-11-29 | A | The Japanese Oak in Jephson Gardens | Royal Leamington Spa | Japanese Evergreen Oak (Quercu | - | hold | - |
| 2026-11-29 | A | - | Royal Leamington Spa | Pine (Pinus sp.) | - | hold | - |
| 2026-11-29 | B | Sugar Maple | Ottawa | - | - | hold | - |
| 2026-11-28 | C | The Ancient Cycad of the Palm House | Copenhagen | Mexican Cycad (Dioon edule) | - | hold | - |
| 2026-11-28 | C | - | Copenhagen | - | - | hold | - |
- From 3 readers: reader A 2, reader C 2, reader B 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-11-29)

- drafts/reply-reader-1000170-2026-11-30.md asks the reader which tree is gone and for a photograph of the spot.
- yes or no on the draft-on-account table.
- the draft-on-account design for Android needs your yes on a new table.
- they ask whether they can add more photos tomorrow.
- drafts/reply-reader-1885-2026-11-29.md asks the sender whether they took the pictures and, if so, for the original photos.
- look for photos attached to his two replies in the inbox.
- the same reader asks why the photos he sent are not used.
- Android build 9 is releasable.** Upload out/play/ancient-trees-0.1.0-9.aab (versionCode 9, built from 8d66ddba1)
- no reader send for ~18 hours is quiet, not broken (PostHog shows no send attempts and no failures overnight; saves and new accounts keep arriving).

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 11-28 | D | The Waldmüllerpark Wingnuts | Vienna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/vienna/waldmullerpark-wingnuts) |
| 11-28 | E |  | ? | a reader's photograph, published | not live yet |
| 11-28 | E |  | ? | a reader's photograph, published | not live yet |
| 11-28 | E |  | ? | a reader's photograph, published | not live yet |
| 11-28 | F |  | ? | a reader's photograph, published | not live yet |
| 11-28 | C | The Weeping Beech of Assistens | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/weeping-beech-of-assistens) |
| 11-28 | C | The Handkerchief Tree of Assistens | Copenhagen | a reader's photograph, published | [live](https://ancienttrees.app/copenhagen/handkerchief-tree-of-assistens) |
| 11-28 | E | The Oak on Its Roots in Birkerød | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/oak-on-its-roots-in-birkerod) |
| 11-28 | E | Skovfogedegen | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/skovfogedegen) |
| 11-28 | G |  | ? | a reader's photograph, published | not live yet |
| 11-28 | H | The Palms of Casa de la Misericordia | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/palms-of-casa-de-la-misericordia) |
| 11-28 | H | The Oriental Plane of Placa de la Universitat | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/oriental-plane-of-placa-de-la-universitat) |
| 11-28 | H | The Silk Tree of the Ciutadella | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/silk-tree-of-the-ciutadella) |
| 11-28 | H | The Japanese Cheesewood of the Ciutadella | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/japanese-cheesewood-of-the-ciutadella) |
| 11-28 | I |  | ? | a reader's photograph, published | not live yet |
| 11-28 | H | The Osage Orange of the Ciutadella | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/osage-orange-of-the-ciutadella) |
| 11-28 | H | The London Plane of the Ciutadella | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/london-plane-of-the-ciutadella) |
| 11-28 | H | The Mexican Oak of the Ciutadella | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/mexican-oak-of-the-ciutadella) |
| 11-28 | J | The Cedar of Lebanon of Acquasanta | Genoa | a reader's photograph, published | [live](https://ancienttrees.app/genoa/cedar-of-lebanon-of-acquasanta) |
| 11-28 | H | The Casuarina of the Cascada | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/casuarina-of-the-cascada) |
| 11-28 | K | The Pine of Ashbridges Bay | Toronto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/toronto/pine-of-ashbridges-bay) |
| 11-28 | L | The Himalayan Cedar of the German Institute | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/himalayan-cedar-of-the-german-institute) |
| 11-28 | L | The Ginkgo of Villa Sciarra | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/ginkgo-of-villa-sciarra) |
| 11-28 | M | The Elm Allee of Literary Walk | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/elm-allee-of-literary-walk) |
| 11-28 | N | The McDonogh Oak | New Orleans | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/new-orleans/mcdonogh-oak) |
| 11-28 | O | The Plane of Agia Paraskevi | Tsagarada | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tsagarada/plane-of-agia-paraskevi) |
| 11-28 | L | The Second Olivastro of Santu Baltolu | Sardinia | a reader's photograph, published | [live](https://ancienttrees.app/sardinia/second-olivastro-of-santu-baltolu) |
| 11-28 | L | The Ficus of Piazza Marina | Palermo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/palermo/ficus-of-piazza-marina) |
| 11-28 | L | Ilice di Carrinu | Zafferana Etnea | a reader's photograph, published | [live](https://ancienttrees.app/zafferana-etnea/ilice-di-carrinu) |
| 11-28 | P | Buddha Head Fig, Wat Mahathat | Ayutthaya | a reader's photograph, published | [live](https://ancienttrees.app/ayutthaya/buddha-head-fig-wat-mahathat) |
| 11-29 | Q | The Dragon Tree of the Orto Botanico | Catania | a reader's photograph, published | [live](https://ancienttrees.app/catania/dragon-tree-of-the-orto-botanico) |
| 11-29 | R | The Copper Curtain of Soseto | Gavardo | a reader's photograph, published | [live](https://ancienttrees.app/gavardo/copper-curtain-of-soseto) |
| 11-29 | S | The Downy Oak of Capodimonte | Naples | a reader's photograph, published | [live](https://ancienttrees.app/naples/downy-oak-of-capodimonte) |
| 11-29 | T |  | ? | a reader's photograph, published | not live yet |
| 11-29 | T |  | ? | a reader's photograph, published | not live yet |
| 11-29 | U | The Argyle Street Ash | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/argyle-street-ash) |
| 11-29 | U | The Argyle Street Ash | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/argyle-street-ash) |
| 11-29 | U | The Suffragette Oak | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/suffragette-oak) |
| 11-29 | U | The Suffragette Oak | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/suffragette-oak) |
| 11-29 | V | Wilmington Yew | Wilmington | a reader's photograph, published | [live](https://ancienttrees.app/wilmington-east-sussex/wilmington-yew) |
| 11-29 | U | The Red Conifer by the Pond | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/red-conifer-by-the-pond) |
| 11-29 | W |  | ? | a reader's photograph, published | not live yet |
| 11-29 | A | The Sweet Gum on the Aviary Path | Royal Leamington Spa | a reader's photograph, published | [live](https://ancienttrees.app/leamington-spa/sweet-gum-on-the-aviary-path) |
| 11-29 | X |  | ? | a reader's photograph, published | not live yet |
| 11-29 | Y | The Willow Pond Dawn Redwood | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/willow-pond-dawn-redwood) |
| 11-29 | Y | The Willow Pond Dawn Redwood | Boston | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/boston/willow-pond-dawn-redwood) |
| 11-29 | H | The Pepper Tree of Carrer Joaquim Blume | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/pepper-tree-of-carrer-joaquim-blume) |
| 11-30 | A | The Caucasian Oak in Jephson Gardens | Royal Leamington Spa | a reader's photograph, published | [live](https://ancienttrees.app/leamington-spa/caucasian-oak-in-jephson-gardens) |
| 11-30 | H | The Japanese Pagoda Tree of Carrer de la Guardia Urbana | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/japanese-pagoda-tree-of-carrer-de-la-guardia-urbana) |
| 11-30 | Y | The Sedum Path Himalayan Pine | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/sedum-path-himalayan-pine) |
| 11-30 | H | The Osage Orange of Carrer Maria Montessori | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/osage-orange-of-carrer-maria-montessori) |
| 11-30 | Y | The Anemone Path Zelkova | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/anemone-path-zelkova) |
| 11-30 | Z | The Parish Yew, Leigh Woods | Bristol | a reader's photograph, published | [live](https://ancienttrees.app/bristol/parish-yew-leigh-woods) |
| 11-30 | Y | The Moss Path Scarlet Oak | Boston | a reader's photograph, published | [live](https://ancienttrees.app/boston/moss-path-scarlet-oak) |
| 11-28 | H | The Mexican Oak of the Ciutadella | Barcelona | a reader's correction changed the page | - |
| 11-28 | H | The Black Locust of the Ciutadella | Barcelona | a reader's correction changed the page | - |
| 11-29 | Z | The Parish Yew, Leigh Woods | Bristol | a reader's correction changed the page | - |
- From 25 readers: reader H 13, reader E 5, reader L 5, reader U 5, reader Y 5, reader A 2, reader C 2, reader T 2, reader Z 2, reader D 1, reader F 1, reader G 1, reader I 1, reader J 1, reader K 1, reader M 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader R 1, reader S 1, reader V 1, reader W 1, reader X 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-11-30 | The Willow Pond Dawn Redwood | Boston | - | hold | - |
| 2026-11-28 | The Weeping Beech of Assistens | Copenhagen | - | hold | - |
| 2026-11-28 | The Handkerchief Tree of Assistens | Copenhagen | - | other_tree | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |
| 2026-11-28 | The Ficus of Piazza Marina | Palermo | - | reject | - |
| 2026-11-28 | The Ficus of Piazza Marina | Palermo | - | reject | - |
| 2026-11-28 | The Elm Allee of Literary Walk | New York | - | hold | - |
| 2026-11-27 | Bella di Ceciliano | Arezzo | - | reject | - |
| 2026-11-27 | Bella di Ceciliano | Arezzo | - | reject | - |
| 2026-11-26 | The Preston Twin | Brighton | - | reject | - |
| 2026-11-26 | The Cedar of the University Campus | Varese | - | reject | - |
| 2026-11-26 | The Act of Union Beeches of North Berw | North Berwick | - | hold | - |
| 2026-11-26 | The Sweet Chestnut of Greenwich Park | London | - | hold | - |
| 2026-11-26 | The Brockwell Oak | London | - | reject | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** toronto (7 times), canada (6 times), edmonton (4 times), ottawa (4 times), calgary (3 times), ancient forest (2 times), british colombia (2 times), cana (2 times), comfort maple (2 times), edmon (2 times), halifax (2 times), ontario (2 times), van (2 times), vanc (2 times), amsterd, berl, brisba, british columbia, brussels, ca.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| feed | 10 | 3 |
| discover/trending | 6 | 3 |
| discover | 5 | 2 |
| map | 4 | 2 |
| discover/best | 3 | 2 |
| search | 2 | 2 |
| discover/species | 1 | 1 |
| discover/visitors | 1 | 1 |

| Discover row | Taps | People |
|---|---:|---:|
| trending | 6 | 3 |
| best | 3 | 2 |
| visitors | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-20 | 20 | 66 | 30.3% | 22.9 |
| 11-21 | 15 | 47 | 31.9% | 15.7 |
| 11-22 | 204 | 351 | 58.1% | 5.2 |
| 11-23 | 32 | 82 | 39.0% | 12.0 |
| 11-24 | 255 | 381 | 66.9% | 5.0 |
| 11-25 | 102 | 166 | 61.4% | 6.7 |
| 11-26 | 42 | 108 | 38.9% | 25.1 |
| 11-27 | 24 | 52 | 46.2% | 11.2 |
| 11-28 | 17 | 57 | 29.8% | 26.8 |
| 11-29 *partial* | 22 | 55 | 40.0% | 18.5 |
| **window** | **733** | **1365** | **53.7%** | |
- Top queries (10d): ancient trees app (i737, p1); app ancient trees (i13, p1); ancient tree app (i10, p3); ancient tree (i27, p30); ancient trees (i21, p32)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-23 | 257 | 11 | 4.3% |
| 11-24 | 258 | 11 | 4.3% |
| 11-25 | 314 | 9 | 2.9% |
| 11-26 | 218 | 6 | 2.8% |
| 11-27 | 165 | 10 | 6.1% |
| 11-28 | 152 | 5 | 3.3% |
| 11-29 | - | - | 0.0% |
| **7 days** | **1364** | **52** | **3.8%** |
- Week before: 1597 impressions, 67 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

**Monday: the slow tables.** They rarely change a day's decision, so they come once a week.

**Website actions, ever** (the events table begins 2026-08-01, when the funnel was repaired; a zero has never fired at all)

| Action | Ever |
|---|---:|
| app-cta | 256 |
| search-home | 141 |
| waitlist-submit | 63 |
| signin-open | 58 |
| visitors-page | 49 |
| search-bar | 42 |
| home-visitors | 23 |
| search-explore | 21 |
| signin-oauth | 17 |
| search-bar-m | 17 |
| signin-done | 15 |
| home-fav | 15 |
| search-none-home | 10 |
| share_arrived | 9 |
| app-open | 8 |
| search-empty-home | 8 |
| save | 6 |
| search-empty-explore | 6 |
| search-none-explore | 5 |
| home-country | 5 |
| share_tapped | 3 |
| directions | 3 |
| tree-photo-sent | 3 |
| home-park | 2 |
| empty-place-add | 2 |
| home-oldest | 2 |
| home-species | 2 |
| visit | 2 |
| search-none-bar | 1 |
| suggestion-submit | 1 |
| home-dir-city | 1 |
| home-dir-tree | 1 |
| pin-moved | 1 |
| signin-link-sent | 1 |
| worthit-worth it | 1 |
| worthit-not worth it | 0 |
| **all** | **800** |

**App events, ever** (measured since 2026-08-30)

| What | Ever |
|---|---:|
| app_open | 15406 |
| tab | 8643 |
| tree_opened | 25257 |
| directions | 671 |
| tree_saved | 1133 |
| tree_visited | 478 |
| sighting_recorded | 1072 |
| sync_skipped | 0 |
| sync_failed | 7 |
| location | 8755 |
| pin_tapped | 1657 |
| share_tapped | 517 |
| map_moved | 340 |
| plus-open | 170 |
| app_exit_abnormal | 108 |
| pin_dropped | 20 |
| plus-answer | 19 |
| $rageclick | 11 |
| discover_tap | 10 |
| feed_filter | 6 |
| plus-tellme | 5 |
| feed_layout | 1 |
| $exception | 1 |
| **all** | **64287** |

**What readers told us** (7 days, structure only; the words stay in the database)

| Day | Tree | What | Note | From | Outcome |
|---|---|---|---|---|---|
| 11-23 | 313C857A-AB44-4040-8562-8D940ACC21 | tree sent in | 20 chars, read it in the database | 74e3 | - |
| 11-23 | 2BEAEF82-D143-42AB-96F8-0DA147AA5F | tree sent in | - | 74c9 | open_question |
| 11-23 | 81BFA129-EA0E-4F2A-82CD-4625248520 | tree sent in | 161 chars, read it in the database | 7933 | - |
| 11-23 | 65E2AF45-3F00-48F9-9926-93DEA3E166 | tree sent in | - | 99e8 | - |
| 11-23 | hbg_005 (The Japanese Pagoda Tree  | report | 148 chars | 3a3c | holds |
| 11-23 | Bergamo | ambassador request | - | 59fa | - |
| 11-23 | AF63C929-B2A5-443B-A829-BC13A86ADA | tree sent in | - | 23cf | - |
| 11-23 | C3CD1F53-19D6-4281-8E1D-13B9C620E1 | tree sent in | - | 23cf | - |
| 11-23 | A57AAE3B-B4F6-4CB6-BA60-EB4C2C5DEB | tree sent in | 160 chars, read it in the database | 7578 | - |
| 11-23 | C519F040-52D0-4E92-AE64-94EAD678D2 | tree sent in | - | 23cf | - |
| 11-23 | B236B30F-6F5B-4A10-8CD2-11A7524B54 | tree sent in | - | 23cf | - |
| 11-23 | 72E9F7BD-86B1-497E-AB3E-D702A42B13 | report | 88 chars | 2014 | holds |
| 11-23 | D40D0B0E-3082-4D02-9810-A60256D6BC | tree sent in | - | 23cf | - |
| 11-23 | 8FAA5FE0-68A1-43DB-BFAC-D5BE097E97 | tree sent in | - | 23cf | - |
| 11-23 | 7C8A8735-4486-4B48-A5EA-5AC657F581 | tree sent in | - | 23cf | - |
| 11-23 | 612DBA2E-2227-4CA5-87FD-41F581F70F | tree sent in | - | 23cf | - |
| 11-23 | The Ginkgo of Đardin | correction sent in | 91 chars, read it in the database | 1d93 | changed |
| 11-23 | 2FF9E6A6-F9C3-4800-B312-549F353C53 | tree sent in | - | 5b90 | - |
| 11-23 | 28ECE313-A518-403A-A24C-C960B32CCF | tree sent in | - | 5b90 | - |
| 11-23 | ECBEB1A2-03B5-4EC4-B19C-4772926D63 | tree sent in | - | 74df | - |
| 11-23 | 72D1CA58-7BBE-4B2B-B00E-5D5D3AD902 | tree sent in | - | 74df | - |
| 11-23 | sev_004 (The Cypress of the Glorie | report | something else | a214 | holds |
| 11-23 | D4EB7852-67E9-4A04-A8F1-682B3029C1 | tree sent in | - | 74df | - |
| 11-23 | EDC354C1-8F72-43FC-99B8-3B1921A03B | tree sent in | 70 chars, read it in the database | ca57 | - |
| 11-23 | B19EA802-78DE-410B-9B8D-2367EB9B8E | tree sent in | 69 chars, read it in the database | 5b90 | - |
| 11-23 | A79615A3-47BC-4C00-A0BF-8BAD7B370B | tree sent in | - | 5b90 | - |
| 11-23 | BCEE6D6B-18FF-46D5-AD1D-D93C603A4D | tree sent in | - | 0c0d | - |
| 11-23 | A79615A3-47BC-4C00-A0BF-8BAD7B370B | For the Tall Plane of the jardin d | - | 5b90 | - |
| 11-23 | A79615A3-47BC-4C00-A0BF-8BAD7B370B | For the Tall Plane of the jardin d | - | 5b90 | - |
| 11-23 | F7766292-5FA0-4270-967C-F350519F35 | tree sent in | - | 63a2 | - |
| 11-23 | 2505D7D8-7607-45B8-BA13-297B511DA5 | tree sent in | - | 0e4f | - |
| 11-23 | Ancient mesquite | The tree is on a currently empty l | 77 chars | 9fff | - |
| 11-23 | Ginkgo in London | correction sent in | 89 chars, read it in the database | 8ced | holds |
| 11-23 | C5A932E5-AB17-4E42-AA7B-E9367C26CB | tree sent in | - | 8ced | - |
| 11-23 | Mexico City | ambassador request | - | f9ef | - |
| 11-23 | F973FAAB-F5C6-4C6E-A229-CAFAB41E9C | tree sent in | - | 95de | - |
| 11-23 | F2FC1760-9EAF-40E7-84C3-C0B294E94B | tree sent in | - | 95de | - |
| 11-23 | D2B837B4-3747-420B-82CA-EB1FE69BD6 | tree sent in | - | 95de | - |
| 11-23 | 6FB2EE82-0DF9-4F02-8885-66F4D01827 | tree sent in | - | 95de | - |
| 11-23 | 2B13F306-CAEA-438E-906D-A1CEAE4D98 | tree sent in | - | 95de | - |
| 11-23 | 05617476-9451-4E3B-964A-30CD0A06E1 | tree sent in | 4 chars, read it in the database | 95de | - |
| 11-23 | B1CBD78E-14EC-4393-91A7-20141B439B | tree sent in | 235 chars, read it in the database | 30b3 | - |
| 11-23 | 48DC4E46-0F57-4C74-96B8-ECBBAA5DDB | tree sent in | - | 4427 | - |
| 11-23 | A64C6A5A-DB8D-4168-B1E0-43F3B8CAF6 | tree sent in | - | e781 | - |
| 11-23 | The Laurel Hill Cutleaf Linden | correction sent in | 92 chars, read it in the database | 3471 | changed |
| 11-23 | CA6BA683-9FF8-4DE1-ADF3-D8F2055E89 | tree sent in | 310 chars, read it in the database | 3471 | - |
| 11-24 | 48B2515D-E2ED-48AA-93B6-638DF9CCF9 | tree sent in | - | 4a0d | - |
| 11-24 | 04CF3B8E-6EEF-4ED2-A40A-D4443F49DD | tree sent in | 72 chars, read it in the database | 9a7d | - |
| 11-24 | 2BEAEF82-D143-42AB-96F8-0DA147AA5F | Hey there!

It's on university gro | - | 74c9 | - |
| 11-24 | 2BEAEF82-D143-42AB-96F8-0DA147AA5F | Hey there!

It's on university gro | - | 74c9 | - |
| 11-24 | 9F5E1316-EDCC-411D-96B7-6009ED8872 | tree sent in | - | 4a6e | - |
| 11-24 | C3EF540C-EC5E-417E-BDC0-56886DAB62 | tree sent in | - | 4a6e | - |
| 11-24 | cls_001 (The Oak of Clingoe Hill) | report | 168 chars | 4a6e | holds |
| 11-24 | cls_001 (The Oak of Clingoe Hill) | report | 420 chars | 4a6e | holds |
| 11-24 | tsg_001 (The Plane of Agia Paraske | report | 141 chars | 1021 | holds |
| 11-24 | 5ECC87A6-C5D8-4C48-8755-934BDC6982 | tree sent in | 94 chars, read it in the database | 0482 | - |
| 11-24 | Black Mulberry in London | correction sent in | 89 chars, read it in the database | 0482 | holds |
| 11-24 | 745E0FD4-ABAF-413B-A870-67EB466731 | tree sent in | 35 chars, read it in the database | 4301 | - |
| 11-24 | E604000D-20CF-4082-885D-3E34C988C9 | tree sent in | 78 chars, read it in the database | 5c46 | open_question |
| 11-24 | Zelkova serrata of Kanayama | tree sent in | 47 chars, read it in the database | ece5 | changed |
| 11-24 | 2CBEAFCC-400D-4069-A050-CEE4750261 | tree sent in | 90 chars, read it in the database | f7f1 | - |
| 11-24 | White Mulberry near Verona | correction sent in | 90 chars, read it in the database | f7f1 | holds |
| 11-24 | White Mulberry near Verona | correction sent in | 90 chars, read it in the database | f7f1 | holds |
| 11-24 | B40CEB87-E4E0-4441-8C93-32D663A7CC | Hi there,

unfortunately I don't k | - | b238 | open_question |
| 11-24 | 8BEA95CA-5896-4A4E-A003-BFD05305EF | tree sent in | - | ca3d | - |
| 11-24 | 55890F31-4EAA-43A5-93A5-9F8D0E298A | tree sent in | 93 chars, read it in the database | dfd0 | - |
| 11-24 | Ficus macrophylla near Naples | correction sent in | 92 chars, read it in the database | ca3d | holds |
| 11-24 | Ficus macrophylla near Naples | correction sent in | 90 chars, read it in the database | ca3d | holds |
| 11-24 | Ficus macrophylla near Naples | correction sent in | 90 chars, read it in the database | ca3d | holds |
| 11-24 | Ficus macrophylla near Naples | correction sent in | 92 chars, read it in the database | ca3d | holds |
| 11-24 | CA3121A2-A7D7-4193-91D8-1AA8D9838B | tree sent in | 14 chars, read it in the database | 18f1 | - |
| 11-24 | 54CF46DD-E218-47F7-9F93-07D8509AF6 | tree sent in | 111 chars, read it in the database | f7f1 | - |
| 11-24 | 35263410-988C-419F-9141-F49826A2F8 | tree sent in | - | 3d53 | - |
| 11-24 | The Araucaria of Piazza Vanvitelli | correction sent in | 112 chars, read it in the database | 88ed | holds |
| 11-24 | 2F5CF480-F2C6-4497-809B-5F41110D08 | tree sent in | - | 1e79 | - |
| 11-24 | 0B7FAE72-A8FB-4712-BE01-C4957F2CC6 | tree sent in | 201 chars, read it in the database | 966f | - |
| 11-24 | Horse Chestnut near Oxford | correction sent in | 89 chars, read it in the database | 966f | holds |
| 11-24 | F7D1128B-0FA1-443A-84EB-6D78C06254 | tree sent in | - | 4322 | - |
| 11-24 | 09BC8573-E772-4D62-BFC1-7B4647F4D2 | tree sent in | - | 4322 | - |
| 11-24 | Rome | ambassador request | - | a0e6 | - |
| 11-24 | Glasgow | ambassador request | - | a0e6 | - |
| 11-24 | B40CEB87-E4E0-4441-8C93-32D663A7CC | Hei,

I’d be happy to do so!

Chee | - | b238 | - |
| 11-24 | F976CBC6-E809-4DA0-98AC-5367E26DC9 | tree sent in | - | 0fce | - |
| 11-24 | 54CF46DD-E218-47F7-9F93-07D8509AF6 | 🙏

Alessandro Facci ha reagito tra | 108 chars | f7f1 | - |
| 11-24 | 0BA26D05-E4E9-4A8D-90AA-DC21290BF5 | tree sent in | 44 chars, read it in the database | 3bea | - |
| 11-25 | 88830390-1B3A-4ACB-81C0-8E97B27028 | tree sent in | - | 31d7 | - |
| 11-25 | BE5A23FB-6BAE-44EE-9726-AA1CF1D76C | tree sent in | 510 chars, read it in the database | e229 | - |
| 11-25 | B8B6298A-A004-460A-BB5D-8FED0B4314 | tree sent in | - | e229 | - |
| 11-25 | beech | tree sent in | 91 chars, read it in the database | 4a39 | open_question |
| 11-25 | chestnut | tree sent in | 70 chars, read it in the database | 4a39 | open_question |
| 11-25 | cam_002 (The Milton Mulberry) | correction sent in | 90 chars, read it in the database | f573 | changed |
| 11-25 | 2B60934B-B1D3-4799-9020-D3189D7541 | tree sent in | - | 1a7c | - |
| 11-25 | BA5E165E-4669-4825-B637-62B75C6086 | tree sent in | - | 1a7c | - |
| 11-25 | BDDCDA78-CEEF-4F9D-BFD3-40836FC366 | tree sent in | - | 74df | - |
| 11-25 | thm_001 (St. Wolfgang's Oak (Wolfg | report | wrong location | 74df | changed |
| 11-25 | Nottingham | ambassador request | - | ff56 | - |
| 11-25 | 8AE07F75-F6BA-4055-A274-FB7F03B4F3 | tree sent in | - | 1efd | - |
| 11-25 | AF38A0D5-0114-4C0E-8B25-336A957B89 | tree sent in | - | 1efd | - |
| 11-25 | 96E2B8D1-62D5-4891-9C1B-44273B4474 | tree sent in | 137 chars, read it in the database | a350 | - |
| 11-25 | chestnut | The What3Words location is | 35 chars | 4a39 | - |
| 11-25 | chestnut | The What3Words location is | 36 chars | 4a39 | - |
| 11-25 | 2CB06822-0A38-4545-8080-3567DC38C0 | tree sent in | 22 chars, read it in the database | 5140 | - |
| 11-25 | B0E1710A-8883-4F30-8D9E-A080D25E8D | tree sent in | 973 chars, read it in the database | 92b5 | - |
| 11-25 | 861D7CDB-6E15-4015-8E3C-E2B0607CA8 | tree sent in | - | dfd8 | - |
| 11-25 | E6CDB912-6896-4DBB-B9C2-47113B0AA5 | tree sent in | - | 0f89 | - |
| 11-25 | F164BEB1-52B2-48B0-BCE5-B7EF17025C | tree sent in | - | 0f89 | - |
| 11-25 | 017CA42D-D76D-4780-B798-67C72E4E0D | tree sent in | - | 0f89 | - |
| 11-25 | 6ED24AC9-D565-41D9-8D7B-4D702B3B2A | tree sent in | - | 0f89 | - |
| 11-25 | DA72A5BE-2E9A-402C-A662-4A7AEB4965 | tree sent in | 196 chars, read it in the database | cf40 | - |
| 11-25 | - | Not able to add trees | - | dfbc | - |
| 11-26 | Woolland Yew | correction sent in | 90 chars, read it in the database | 1a7c | changed |
| 11-26 | AF38A0D5-0114-4C0E-8B25-336A957B89 | Information pertaining to the Syca | 259 chars | 1efd | - |
| 11-26 | 636CE3A4-B14C-444F-99B2-39E18202BE | tree sent in | - | 6210 | - |
| 11-26 | 86A25F84-EA89-44EF-BC1C-08815D28A3 | tree sent in | 17 chars, read it in the database | a369 | - |
| 11-26 | Norfolk Island pine (Araucaria het | tree sent in | 398 chars, read it in the database | 8e6b | changed |
| 11-26 | 892F8835-DD62-4BDF-8707-7A87CD59BF | tree sent in | 93 chars, read it in the database | a0e6 | - |
| 11-26 | European Larch in Glasgow | correction sent in | 89 chars, read it in the database | a0e6 | holds |
| 11-26 | A tree in Varese | correction sent in | 90 chars, read it in the database | a369 | holds |
| 11-26 | 6ECCACCE-EF19-4567-BA8E-A5D8248F36 | tree sent in | 24 chars, read it in the database | a369 | - |
| 11-26 | ABE80A15-CBFE-42C9-9B7C-93736D2539 | tree sent in | 81 chars, read it in the database | a369 | - |
| 11-26 | ABE80A15-CBFE-42C9-9B7C-93736D2539 | Thanks for your kind answer.

The  | - | a369 | - |
| 11-26 | Norfolk Island pine (Araucaria het | Hi,

Thank you for adding the tree | 740 chars | 8e6b | - |
| 11-26 | Norfolk Island pine (Araucaria het | Hi Hidde,

I'd be glad to join the | 943 chars | 8e6b | - |
| 11-26 | E604000D-20CF-4082-885D-3E34C988C9 | Hi, I took the photo myself when t | - | 5c46 | - |
| 11-26 | ABE80A15-CBFE-42C9-9B7C-93736D2539 | Over the next few days, I’ll be ad | - | a369 | - |
| 11-26 | A tree in Madrid | correction sent in | 89 chars, read it in the database | a369 | holds |
| 11-26 | FD353C48-EA8B-4530-AEEF-6B57609B37 | tree sent in | 47 chars, read it in the database | a369 | - |
| 11-26 | Bella di Ceciliano | correction sent in | 91 chars, read it in the database | 5c46 | changed |
| 11-26 | FD353C48-EA8B-4530-AEEF-6B57609B37 | (no plain-text part) | - | a369 | - |
| 11-26 | The Plane of the Certosa di Vigoda | correction sent in | 94 chars, read it in the database | 8b02 | holds |
| 11-26 | The Old Oak at Tolo | correction sent in | 91 chars, read it in the database | 8b02 | changed |
| 11-26 | The Bearded Larch of the Col du Ba | correction sent in | 53 chars, read it in the database | e229 | holds |
| 11-27 | 43DD1D12-DD99-4DE0-A421-99D36E7D64 | tree sent in | 61 chars, read it in the database | 417f | - |
| 11-27 | E53755B2-3F8D-4DB4-84E8-FC0FFB9184 | tree sent in | - | de53 | - |
| 11-27 | C428C962-FCBF-4BB1-B6C9-47A9E267F2 | tree sent in | - | 71ab | - |
| 11-27 | got_002 (Skarseken) | correction sent in | 92 chars, read it in the database | 148b | changed |
| 11-27 | The Twisted Muku of Omiya Gate, Ky | correction sent in | 37 chars, read it in the database | cd40 | holds |
| 11-27 | BDDB92B5-0EFD-43EB-B661-C7592A388E | tree sent in | - | 14ed | - |
| 11-27 | F466425F-5733-43BF-AD8B-9A44FE9668 | tree sent in | - | 2eda | - |
| 11-27 | C4A19BEF-1B0D-4C9E-970D-325BD64CF8 | tree sent in | - | 2eda | - |
| 11-27 | E88184B7-FFE2-4A39-AE1E-657EDA36D7 | tree sent in | 350 chars, read it in the database | a350 | - |
| 11-27 | 36E8A880-DC48-4F47-8FDF-E60C4BBE6A | tree sent in | - | 909d | open_question |
| 11-27 | 2549A442-0870-4E1F-910D-BF1B18E339 | tree sent in | 185 chars, read it in the database | a369 | - |
| 11-27 | 16C8B4F6-E3CC-4085-8F5E-A320922256 | tree sent in | 185 chars, read it in the database | a369 | - |
| 11-27 | 15C9C8EB-0F24-4F63-8B09-9F54138FBC | tree sent in | - | da6b | - |
| 11-27 | Downy Oak | correction sent in | 89 chars, read it in the database | da6b | holds |
| 11-27 | DBD699AB-CF16-49CF-A847-8159DA83DB | tree sent in | 254 chars, read it in the database | f4df | - |
| 11-27 | Powelltown | ambassador request | - | 2e75 | - |
| 11-27 | 24FDCCB3-A454-4556-8169-2BAD2FB36A | Dear Ancient Trees Team,

Thanks f | 49 chars | 1388 | - |
| 11-27 | 1FF6CC31-6BE5-40D3-90E8-62B0A221BD | tree sent in | - | 9591 | - |
| 11-27 | 4B492B05-4CE4-46EC-8151-2C49E23433 | tree sent in | - | c8b6 | - |
| 11-27 | B03E2273-A3DB-4F93-8887-CB08AF8479 | tree sent in | - | c8b6 | - |
| 11-27 | 412D732A-A569-428B-A51E-CD7BB7F821 | tree sent in | - | 23b6 | - |
| 11-27 | 2C29B653-F9B7-4E11-8AB1-4E5C8DFB6F | tree sent in | 72 chars, read it in the database | 00e1 | - |
| 11-28 | 412D732A-A569-428B-A51E-CD7BB7F821 | Hi there
I would be keen to be an  | - | 23b6 | - |
| 11-28 | 3DBC8AF8-6ABF-47D4-92D0-B7BCDD41C4 | tree sent in | - | 23cf | - |
| 11-28 | F1118A64-24A1-4DE4-95B9-8641A4DDBE | tree sent in | - | bd16 | - |
| 11-28 | D406DD32-8C5F-442A-8A0A-1B718B1804 | tree sent in | - | 23cf | - |
| 11-28 | 0AB146F5-656C-4403-9974-BEB4B34757 | tree sent in | - | 23cf | - |
| 11-28 | B19C636E-ECB0-4DB0-8D3E-5487D853E5 | tree sent in | 44 chars, read it in the database | 7e0c | open_question |
| 11-28 | 281CA01F-F9A1-494B-89B1-416875B0BE | tree sent in | - | e379 | - |
| 11-28 | Holm Oak near Rome | correction sent in | 88 chars, read it in the database | e379 | holds |
| 11-28 | The Mexican Oak of the Ciutadella | correction sent in | 91 chars, read it in the database | 29bc | changed |
| 11-28 | B19C636E-ECB0-4DB0-8D3E-5487D853E5 | Hello,

The tree (a fir) is locate | 809 chars | 7e0c | - |
| 11-28 | bcn_037 (The Japanese Cheesewood o | report | 221 chars | 29bc | holds |
| 11-28 | The Black Locust of the Ciutadella | correction sent in | 91 chars, read it in the database | 29bc | changed |
| 11-28 | 8AEFA773-8C44-403A-86E2-144DC686B1 | report | 144 chars | 7009 | holds |
| 11-28 | CE4C5494-56A0-4303-8B8C-2CF49F8FF2 | tree sent in | - | 7009 | - |
| 11-28 | 5198B700-E6B6-4308-B222-68570B95C2 | tree sent in | - | 7009 | open_question |
| 11-28 | bcn_035 (The Black Locust of the C | report | 190 chars | 29bc | holds |
| 11-28 | 91240112-CCB0-4DDC-8FD6-2E15A741D8 | tree sent in | - | 0941 | - |
| 11-29 | 57E17314-5F84-45DB-B4F7-88FBE5DB4B | tree sent in | - | 206d | - |
| 11-29 | 58309740-8586-4C70-B1BF-C3166CE67F | tree sent in | - | 8b1f | - |
| 11-29 | B3855ABD-4792-4F15-A8CD-6E9A1E79C8 | tree sent in | - | 9c42 | - |
| 11-29 | Horse Chestnut near Ripon | correction sent in | 88 chars, read it in the database | 9c42 | holds |
| 11-29 | A tree near Ripon | correction sent in | 89 chars, read it in the database | 9c42 | holds |
| 11-29 | F92556CD-AB68-420F-BF34-71771748A4 | tree sent in | - | 9c42 | - |
| 11-29 | 0B57CD9D-B62E-412C-A904-4032F0D636 | tree sent in | - | 967f | - |
| 11-29 | chestnut | Hello,
The old chestnut is in wood | - | 4a39 | - |
| 11-29 | D73478FA-E39A-4757-8A48-45EC7674AA | tree sent in | - | ee05 | - |
| 11-29 | The Parish Yew, Leigh Woods | correction sent in | 92 chars, read it in the database | 2215 | changed |
| 11-29 | 4B676396-10F3-421A-B7E2-FF3138C7DE | tree sent in | 144 chars, read it in the database | 87f6 | - |
| 11-29 | chestnut | (an empty reply) | - | 4a39 | - |
| 11-29 | chestnut | (an empty reply) | - | 4a39 | - |
| 11-29 | Sugar Maple | tree sent in | 108 chars, read it in the database | baf5 | - |
| 11-29 | D73478FA-E39A-4757-8A48-45EC7674AA | Hi team,

Very happy to be the amb | - | ee05 | - |
| 11-30 | 5E4CD77C-C4A1-429F-8504-11E89B2364 | tree sent in | - | 7933 | - |
| 11-30 | The Amur Cork Trees and Crimean Li | correction sent in | 18 chars, read it in the database | 7e2e | holds |
| 11-30 | 9E21DE48-28A6-4542-AFEB-C6ECEBF823 | tree sent in | 17 chars, read it in the database | c020 | - |

- 189 rows from 96 accounts.

**App Store downloads** (Apple's own count, not PostHog)

| Day | Downloads |
|---|---:|
| 2026-11-21 | 130 |
| 2026-11-22 | 492 |
| 2026-11-23 | 165 |
| 2026-11-24 | 674 |
| 2026-11-25 | 328 |
| 2026-11-26 | 120 |
| 2026-11-27 | 93 |
| 2026-11-28 | 69 |
| **8 days** | **2071** |
- First-time downloads only, which is what App Store Connect's Trends screen counts; redownloads and updates are not in this table.

**Where the downloads came from** (7 days, Apple's attribution)

| Came from | Via | Downloads |
|---|---|---:|
| App Store search | - | 1664 |
| App referrer | - | 198 |
| Web referrer | - | 198 |
| App Store browse | - | 11 |
| **window** | | **2071** |
- Countries: IT (1256); GB (239); US (121); AU (108); NL (51); DK (47)
- Apple's own source split, first-time downloads only. "Web referrer" with our own domain is the site's app page; "App Store search" is somebody who typed into the store. "Unavailable" is Apple's word for a source it could not attribute.

**Bing's index** (pages crawled and in index, Bing Webmaster Tools)

| Day | Pages crawled | Pages in index |
|---|---:|---:|
| 11-23 | 145 | 4978 |
| 11-24 | 380 | 5031 |
| 11-25 | 254 | 5135 |
| 11-26 | 229 | 5158 |
| 11-27 | 157 | 5179 |
| 11-28 | 190 | 5198 |
| 11-29 | 184 | 5218 |
- In index the week before: 4929.

**Who they are** (full cut, Mondays)
Audience, 28 days of search (1306 clicks, 7523 impressions):
- Countries: ita c598/i1151; gbr c167/i682; aus c92/i324; usa c73/i1151; deu c50/i440
- Devices: MOBILE c1067/i4732; DESKTOP c219/i2679; TABLET c20/i112
- Landing pages: / c1164/i1874; /explore c6/i53; /app c5/i58; /united-states/maryland c5/i30; /de c4/i44
- Search language (top 100 named queries, crude match, most clicks are in queries Google withholds): English 50q c960/i1421; unclassified 36q c17/i55; German 5q c1/i25; Spanish 6q c0/i20; Italian 2q c0/i2; French 1q c0/i1

**Google Analytics** (last 7 days, visitors who accepted cookies)

| Day | People | New | Returning | Visits | Pageviews | Engaged visits |
|---|---:|---:|---:|---:|---:|---:|
| 11-24 | 61 | 61 | 0 | 80 | 249 | 51 |
| 11-25 | 109 | 103 | 6 | 152 | 364 | 86 |
| 11-26 | 56 | 47 | 9 | 94 | 236 | 42 |
| 11-27 | 38 | 33 | 5 | 58 | 145 | 30 |
| 11-28 | 34 | 29 | 5 | 57 | 157 | 24 |
| 11-29 | 60 | 56 | 4 | 84 | 270 | 53 |
| **window** | | **329** | | **525** | **1421** | **286** |
- People per day are not summed: one person on two days is one person, and GA counts them once per day.
- Coming back (28 days): 66 returning against 329 new, 17% of the people GA saw.

| Page | Pageviews | People |
|---|---:|---:|
| / | 372 | 192 |
| /explore | 214 | 104 |
| /visitors | 56 | 8 |
| /profile | 37 | 2 |
| /about | 15 | 12 |
| /account | 13 | 6 |
| /amsterdam | 13 | 8 |
| /cities | 13 | 12 |
| /barcelona | 12 | 8 |
| /countries | 12 | 10 |

| Came from | Visits | People |
|---|---:|---:|
| (direct) / (none) | 285 | 193 |
| google / organic | 125 | 76 |
| accounts.google.com / referral | 25 | 5 |
| ecosia.org / organic | 15 | 7 |
| ctvnews.ca / referral | 14 | 12 |
| (not set) / (not set) | 13 | 9 |
| theguardian.com / referral | 13 | 8 |
| esp / Email | 8 | 3 |
- GA sees only visitors who pressed Accept on the cookie bar; read it as a sample.

Backlinks (watched pages):
| Site | Links to | rel | First seen |
|---|---|---|---|
| www.baumkunde.de | /copenhagen | followed | 2026-09-26 |
| www.baumkunde.de | /rogalin/russ-oak | followed | 2026-09-26 |
| wilder.pt | / | followed | 2026-10-24 |
3 linking page(s), 3 followed. Checked by fetching the page: a link with rel="noreferrer" never appears in the referrer table, so these two lines measure different things and neither replaces the other. Unknown links stay a manual read of Search Console's Links report. This run read 8 of 12 fetched (4 unreachable), out of 28 watched pages.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 11-29T12:29 | 15.2 | 0 | 12 | 2 | Brisbane, Brussels, Glasgow, London, +3 more |
| 11-29T14:48 | 9.3 | 1 | 12 | 0 | Corigliano D Otranto +1, Glasgow, Liverpool, Sintra |
| 11-29T18:08 | 4.4 | 0 | 9 | 0 | - |
| 11-29T20:09 | 5.3 | 0 | 7 | 0 | Leamington Spa |
| 11-29T22:26 | 5.2 | 0 | 5 | 0 | - |
| 11-30T00:29 | 6.4 | 0 | 7 | 0 | Boston |
| 11-30T05:09 | 7.4 | 0 | 8 | 0 | Bristol |
| 11-30T05:44 | 5.1 | 0 | 7 | 0 | Boston |
| **8 runs** | **58** | **1** | **67** | | |

- 7 of 8 produced no trees; 2 to 2 commands refused per run; last build that went live: 2h ago.

**What they made**

- Fresh-eyes review: 9 finding(s)
- Fresh-eyes review: 4 finding(s)
- Boston: reader's photograph of the Moss Path Scarlet Oak live, pin confirmed from GPS
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy
- CountryStaysWalk waits for the saved country on the row instead of reading it once (ios run 46320726974 passed and failed on the same code)
- Reader judge: first photograph of the Leigh Woods Parish Yew, pin confirmed
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Reader judge: first photograph of the Mount Auburn zelkova
- Reader judge: duplicate Mount Auburn dawn redwood photograph turned down
- Reader judge: first photograph of the Barcelona Osage orange
- Reader judge: first photograph of the Mount Auburn Himalayan pine

Machine: 12 chain attempts yesterday, 12 got real work time (~116 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c722/i1105); /explore (c3/i14); /it (c3/i14); /app (c1/i16); /contribute (c1/i8)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'android' (i4, p2)
    - 'ancienttrees' (i3, p3)
    - 'hidde burgmans' (i3, p2)
    - 'dove la scarico' (i1, p2)
    - 'download' (i1, p1)
    - "non trovo l'app su play store" (i1, p2)
    - 'trova app' (i1, p1)
    - 'ancestral trees' (i1, p70)
    - and 1 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 267 | 8 | 27 | 0.10 | 0 |
| Not yet rich | 522 | 12 | 23 | 0.04 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| tenerife | 0 | 16 | 0.0% | 81.6 | 0.4% | arbol drago tenerife (i2, p90) |
| malaga | 0 | 12 | 0.0% | 83.4 | 0.4% | árboles históricos de málaga (i11, p91) |
| monterey | 0 | 10 | 0.0% | 71.7 | 0.4% | lone cypress (i5, p79) |

- Plus 256 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 3 people in 7 days, 1 of them got in afterwards.

## 2026-11-28 (previous UTC day)

**Today: 8 android waitlist signups arrived yesterday (2367 total); 9 tree submissions and 2 feedback reports arrived yesterday (726 submissions of every kind in all); 16 accounts were opened yesterday (1205 accounts in all).**

**North star: 407 people have uploaded a tree or photo of their own (+131 this week); 67 of them did it on more than one day (+27).**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 273 | 0 |
| ... of which from search | every search engine | 80 | 0 |
| ... from Google | Google's recovery | 69 | 0 |
| ... from Bing | Bing | 4 | 0 |
| Website visitors who came back | people who stay | 61 | 0 |
| App downloads (first-time) | people | 2002 | 6828 |
| New accounts | people | 294 | 845 |
| Phones back within 30 days | people who stay | 14 of 36 | 7 of 16 |
| Trees saved to Want to go | intent | 458 | 532 |
| Trees collected | goal 1: stood at a tree | 266 | 472 |
| Readers' contributions | data: trees, photos, corrections | 403 | 746 |
| Worth-it votes | one tap, not a contribution | 68 | 174 |
| Shares (app and web) | word of mouth, since 10-30 | 248 | 336 |
| Visits from a shared link | what sharing brings | 49 | 124 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web orange, iOS orange, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | grey: no checks wired yet |
| Open bugs | green | orange: 3 open, 2 found by people | grey: no checks wired yet |

**Plus question** (24 answers, 1 new; 8 asked to be told; 13 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Recommended tree walks for a city trip | 8 |
| Something else | 8 |
| Download offline maps | 7 |
| Seasonal alerts when trees are at their best | 6 |

**Fixed since 19 Nov: 9.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 27 Nov | iPhone | Back from a tree or profile reloaded the Feed, Find people and profiles, so the list came back scrolled elsewhere | a person | yes |
| 27 Nov | iPhone | A heart tapped on a photo while signed out asked for a sign-in and then was not given | a person | no |
| 27 Nov | iPhone | A tree you add up to 30 km from one of our places is named and placed after that place on both phones ("A tree near Ripon", the tree page... | a person | yes |
| 26 Nov | iPhone | After the third tree page the rating ask fired while the page was leaving, never showed, and blocked every other sheet: collect, the came... | our test walk | yes |
| 26 Nov | iPhone | Feed > Following stayed empty after following somebody, pull to refresh included | our test walk | no |
| 26 Nov | iPhone | Offline, a tree with a photograph said 'No photograph yet' and 'No notes yet' | our test walk | yes |
| 26 Nov | iPhone | Another person's profile at extra-extra-large text cut both counts to '0 follow...' | our test walk | no |
| 26 Nov | iPhone | Tree page at extra-extra-large text: 'Amst...Amsterdam · Worth the...', district run into the city | our test walk | no |
| 26 Nov | iPhone | A tree card dragged down on the map landed on the list's bar stop and the tab bar went away | a person | yes |

**New ambassadors yesterday: 3.** Shaily N. (Pemberton); Jonathan B. (Sequoia National Park); Philip S. (Katikati). Each got the mail and the badge automatically; 65 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you: nothing.** Feedback handled and recorded: 101 (`python3 scripts/feedback.py`). Reader judge: 61 agent minutes yesterday, 583 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-22 | 11-23 | 11-24 | 11-25 | 11-26 | 11-27 | 11-28 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 0 | 0 | 61 | 109 | 56 | 38 | 34 | **298** |
| New accounts | 67 | 42 | 74 | 41 | 24 | 30 | 16 | **294** |
| Saves | 59 | 89 | 124 | 146 | 19 | 14 | 23 | **474** |
| Android waitlist | 103 | 35 | 76 | 50 | 19 | 15 | 8 | **306** |
| App downloads | 492 | 165 | 674 | 328 | 120 | 93 | – | **1872** |
| App deletions | 15 | 7 | 12 | 12 | 8 | 16 | 5 | **75** |
| App phones | 755 | 407 | 774 | 579 | 360 | 329 | 328 | **2825** |
| Trees opened in the app | 1467 | 704 | 1401 | 922 | 737 | 447 | 519 | **6197** |
| Trees collected | 38 | 17 | 14 | 9 | 8 | 9 | 29 | **124** |
| Trees sent | 34 | 35 | 20 | 19 | 7 | 17 | 9 | **141** |
| Pin moved | 8 | 3 | 8 | 1 | 7 | 2 | 3 | **32** |
| Written feedback | 12 | 3 | 6 | 3 | 8 | 2 | 2 | **36** |
| Report on a tree | 3 | 3 | 3 | 1 | 0 | 0 | 3 | **13** |
| Worth-it votes | 16 | 10 | 9 | 8 | 2 | 6 | 17 | **68** |
| Ambassador asks | 0 | 2 | 2 | 1 | 0 | 1 | 0 | **6** |
| Website photos | 4 | 1 | 0 | 0 | 0 | 1 | 2 | **8** |
| iPhone photos | 66 | 55 | 38 | 21 | 19 | 25 | 19 | **243** |
| Android photos | 6 | 4 | 1 | 5 | 2 | 4 | 19 | **41** |
| Tree notes | 5 | 6 | 6 | 0 | 3 | 1 | 11 | **32** |
| Photo likes | 0 | 3 | 5 | 2 | 3 | 2 | 5 | **20** |
| App Store reviews | 0 | 1 | 0 | 1 | 0 | 0 | 0 | **2** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (4 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-11-28 | A | The Ancient Cycad of the Palm House | Copenhagen | Mexican Cycad (Dioon edule) | - | hold | - |
| 2026-11-28 | A | - | Copenhagen | - | - | hold | - |
| 2026-11-28 | B | A tree near Bergamo | - | - | - | hold | - |
| 2026-11-27 | C | Black Poplar near Ulverston | - | Black Poplar | - | hold | - |
- From 3 readers: reader A 2, reader B 1, reader C 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-11-28)

- iOS app red since the 13:59 run on BackKeepsPlaceWalk and CountryStaysWalk; needs a Mac session.
- drag out/play/ancient-trees-0.1.0-8.aab into Play's internal testing release, then install from the internal link on your phone.
- a suggested reply to report 1000166 is in drafts/reply-reader-1000166-2026-11-28.md.
- a reply to the Bentivoglio reader waits in drafts/reply-reader-1813-2026-11-28.md (it says the tree is on the map, the bug is being fixed, and the language wish is noted).
- the stale `data/research/*-verified.json` files (duplicates of live trees under other ids)
- the Arnold Arboretum address fix (nine addresses to "Arnold Arboretum of Harvard University", then rewrite that intro for 15 trees).
- the "Looking after Katikati" welcome mail did NOT go out (this runner has no mail credentials), and no knock sends it later.
- drag the .aab into the open release page, roll it out, and join through the link on the phone.** After his five minutes it is promoted to the closed test, and 7 goes into data/android-releases.json.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 11-27 | D | The Hollow Cedar of Shannon Falls | Squamish | a reader's photograph, published | [live](https://ancienttrees.app/squamish/hollow-cedar-of-shannon-falls) |
| 11-27 | E | The Flame-Leaved Maple of the Arboretum | Washington DC | a reader's photograph, published | [live](https://ancienttrees.app/washington-dc/flame-leaved-maple-of-the-arboretum) |
| 11-27 | E | The Yamaki Pine | Washington DC | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/washington-dc/yamaki-pine) |
| 11-27 | F |  | ? | a reader's photograph, published | not live yet |
| 11-27 | G | Skarseken | Gothenburg | a reader's photograph, published | [live](https://ancienttrees.app/gothenburg/skarseken) |
| 11-27 | H | The Twisted Muku of Omiya Gate, Kyoto Gyoen | Kyoto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kyoto/twisted-muku-of-omiya-gate-kyoto-gyoen) |
| 11-27 | I |  | ? | a reader's photograph, published | not live yet |
| 11-27 | J |  | ? | a reader's photograph, published | not live yet |
| 11-27 | K |  | ? | a reader's photograph, published | not live yet |
| 11-27 | K |  | ? | a reader's photograph, published | not live yet |
| 11-27 | L |  | ? | a reader's photograph, published | not live yet |
| 11-27 | M | The Cedar of Lebanon of Villa Torlonia | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/cedar-of-lebanon-of-villa-torlonia) |
| 11-27 | N | The Whistler Cork Oak (Sobreiro Assobiador) | Aguas de Moura | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/aguas-de-moura/whistler-cork-oak-sobreiro-assobiador) |
| 11-27 | O | The Plane Tree of Piazza Minghetti | Bologna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bologna/plane-tree-of-piazza-minghetti) |
| 11-27 | P | The Moreton Bay Fig of Villa Bellini | Catania | a reader's photograph, published | [live](https://ancienttrees.app/catania/moreton-bay-fig-of-villa-bellini) |
| 11-27 | P | The Larger Bunya Pine of Villa Bellini | Catania | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/catania/larger-bunya-pine-of-villa-bellini) |
| 11-27 | Q |  | ? | a reader's photograph, published | not live yet |
| 11-27 | Q |  | ? | a reader's photograph, published | not live yet |
| 11-27 | R |  | ? | a reader's photograph, published | not live yet |
| 11-27 | S | The Methuselah Tree | Woodside | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/woodside/methuselah-tree) |
| 11-27 | S |  | ? | a reader's photograph, published | not live yet |
| 11-27 | T |  | ? | a reader's photograph, published | not live yet |
| 11-27 | U |  | ? | a reader's photograph, published | not live yet |
| 11-27 | U |  | ? | a reader's photograph, published | not live yet |
| 11-27 | V |  | ? | a reader's photograph, published | not live yet |
| 11-27 | W |  | ? | a reader's photograph, published | not live yet |
| 11-27 | X | The Brockwell Oak | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/brockwell-oak) |
| 11-28 | Y | The Waldmüllerpark Wingnuts | Vienna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/vienna/waldmullerpark-wingnuts) |
| 11-28 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-28 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-28 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-28 | A1 |  | ? | a reader's photograph, published | not live yet |
| 11-28 | A | The Weeping Beech of Assistens | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/weeping-beech-of-assistens) |
| 11-28 | A | The Handkerchief Tree of Assistens | Copenhagen | a reader's photograph, published | [live](https://ancienttrees.app/copenhagen/handkerchief-tree-of-assistens) |
| 11-28 | Z | The Oak on Its Roots in Birkerød | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/oak-on-its-roots-in-birkerod) |
| 11-28 | Z | Skovfogedegen | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/skovfogedegen) |
| 11-28 | B1 |  | ? | a reader's photograph, published | not live yet |
| 11-28 | C1 | The Palms of Casa de la Misericordia | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/palms-of-casa-de-la-misericordia) |
| 11-28 | C1 | The Oriental Plane of Placa de la Universitat | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/oriental-plane-of-placa-de-la-universitat) |
| 11-28 | C1 | The Silk Tree of the Ciutadella | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/silk-tree-of-the-ciutadella) |
| 11-28 | C1 | The Japanese Cheesewood of the Ciutadella | Barcelona | a reader's photograph, published | [live](https://ancienttrees.app/barcelona/japanese-cheesewood-of-the-ciutadella) |
| 11-28 | D1 |  | ? | a reader's photograph, published | not live yet |
| 11-28 | C1 | The Osage Orange of the Ciutadella | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/osage-orange-of-the-ciutadella) |
| 11-28 | C1 | The London Plane of the Ciutadella | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/london-plane-of-the-ciutadella) |
| 11-28 | C1 | The Mexican Oak of the Ciutadella | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/mexican-oak-of-the-ciutadella) |
| 11-28 | E1 | The Cedar of Lebanon of Acquasanta | Genoa | a reader's photograph, published | [live](https://ancienttrees.app/genoa/cedar-of-lebanon-of-acquasanta) |
| 11-28 | C1 | The Casuarina of the Cascada | Barcelona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/barcelona/casuarina-of-the-cascada) |
| 11-28 | F1 | The Pine of Ashbridges Bay | Toronto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/toronto/pine-of-ashbridges-bay) |
| 11-28 | G1 | The Himalayan Cedar of the German Institute | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/himalayan-cedar-of-the-german-institute) |
| 11-28 | G1 | The Ginkgo of Villa Sciarra | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/ginkgo-of-villa-sciarra) |
| 11-28 | H1 | The Elm Allee of Literary Walk | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/elm-allee-of-literary-walk) |
| 11-28 | I1 | The McDonogh Oak | New Orleans | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/new-orleans/mcdonogh-oak) |
| 11-28 | J1 | The Plane of Agia Paraskevi | Tsagarada | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tsagarada/plane-of-agia-paraskevi) |
| 11-28 | G1 | The Second Olivastro of Santu Baltolu | Sardinia | a reader's photograph, published | [live](https://ancienttrees.app/sardinia/second-olivastro-of-santu-baltolu) |
| 11-28 | G1 | The Ficus of Piazza Marina | Palermo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/palermo/ficus-of-piazza-marina) |
| 11-28 | G1 | Ilice di Carrinu | Zafferana Etnea | a reader's photograph, published | [live](https://ancienttrees.app/zafferana-etnea/ilice-di-carrinu) |
| 11-28 | K1 | Buddha Head Fig, Wat Mahathat | Ayutthaya | a reader's photograph, published | [live](https://ancienttrees.app/ayutthaya/buddha-head-fig-wat-mahathat) |
| 11-27 | G | got_002 (Skarseken) | Gothenburg | a reader's correction changed the page | - |
| 11-28 | C1 | The Mexican Oak of the Ciutadella | Barcelona | a reader's correction changed the page | - |
| 11-28 | C1 | The Black Locust of the Ciutadella | Barcelona | a reader's correction changed the page | - |
- From 35 readers: reader C1 10, reader G1 5, reader Z 5, reader A 2, reader E 2, reader G 2, reader K 2, reader P 2, reader Q 2, reader S 2, reader U 2, reader A1 1, reader B1 1, reader D 1, reader D1 1, reader E1 1, reader F 1, reader F1 1, reader H 1, reader H1 1, reader I 1, reader I1 1, reader J 1, reader J1 1, reader K1 1, reader L 1, reader M 1, reader N 1, reader O 1, reader R 1, reader T 1, reader V 1, reader W 1, reader X 1, reader Y 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-11-28 | The Weeping Beech of Assistens | Copenhagen | - | hold | - |
| 2026-11-28 | The Handkerchief Tree of Assistens | Copenhagen | - | other_tree | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |
| 2026-11-28 | The Ginkgo of Villa Sciarra | Rome | - | reject | - |
| 2026-11-28 | The Ficus of Piazza Marina | Palermo | - | reject | - |
| 2026-11-28 | The Ficus of Piazza Marina | Palermo | - | reject | - |
| 2026-11-28 | The Elm Allee of Literary Walk | New York | - | hold | - |
| 2026-11-27 | Bella di Ceciliano | Arezzo | - | reject | - |
| 2026-11-27 | Bella di Ceciliano | Arezzo | - | reject | - |
| 2026-11-26 | The Preston Twin | Brighton | - | reject | - |
| 2026-11-26 | The Cedar of the University Campus | Varese | - | reject | - |
| 2026-11-26 | The Act of Union Beeches of North Berw | North Berwick | - | hold | - |
| 2026-11-26 | The Sweet Chestnut of Greenwich Park | London | - | hold | - |
| 2026-11-26 | The Brockwell Oak | London | - | reject | - |
| 2026-11-26 | The Brockwell Oak | London | - | reject | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** forli cesena (3 times), kolkata (3 times), termi (3 times), aarhus, arezzo, aux, bolo, charlotte, cheltenham, del, india, mi, palermo, rave, roma, southampton ny, torin, wr.

**Where trees are opened in the app** (last 7 days, strangers): no data yet; it arrives with the app build after 2026-11-27.

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-19 | 19 | 60 | 31.7% | 32.5 |
| 11-20 | 20 | 66 | 30.3% | 22.9 |
| 11-21 | 15 | 47 | 31.9% | 15.7 |
| 11-22 | 204 | 351 | 58.1% | 5.2 |
| 11-23 | 32 | 82 | 39.0% | 12.0 |
| 11-24 | 255 | 381 | 66.9% | 5.0 |
| 11-25 | 102 | 166 | 61.4% | 6.7 |
| 11-26 | 42 | 108 | 38.9% | 25.1 |
| 11-27 | 24 | 52 | 46.2% | 11.2 |
| 11-28 *partial* | 15 | 45 | 33.3% | 23.5 |
| **window** | **728** | **1358** | **53.6%** | |
- Top queries (10d): ancient trees app (i723, p1); app ancient trees (i13, p1); ancient tree app (i10, p3); ancient tree (i27, p30); ancient trees (i23, p31)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-22 | 349 | 13 | 3.7% |
| 11-23 | 257 | 11 | 4.3% |
| 11-24 | 258 | 11 | 4.3% |
| 11-25 | 314 | 9 | 2.9% |
| 11-26 | 218 | 6 | 2.8% |
| 11-27 | 165 | 10 | 6.1% |
| 11-28 | - | - | 0.0% |
| **7 days** | **1561** | **60** | **3.8%** |
- Week before: 1380 impressions, 67 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 11-28T10:28 | 16.7 | 0 | 11 | 1 | - |
| 11-28T12:29 | 4.1 | 0 | 6 | 0 | - |
| 11-28T14:29 | 7.2 | 1 | 8 | 1 | Toronto +1, Barcelona |
| 11-28T14:55 | 4.8 | 0 | 6 | 0 | - |
| 11-28T18:08 | 5.8 | 0 | 7 | 1 | - |
| 11-28T20:08 | 4.9 | 0 | 5 | 0 | New York |
| 11-29T00:27 | 6.3 | 0 | 6 | 0 | New York |
| **7 runs** | **50** | **1** | **49** | | |

- 6 of 7 produced no trees; 1 to 1 commands refused per run; last build that went live: 3h ago.

**What they made**

- Fresh-eyes review: 8 finding(s)
- Contributor replies and ambassador invitations sent, log updated
- Record when each page last changed
- New York enrichment: access on the two NYBG trees, claim released
- Log: iOS red light read, nothing to fix on this runner
- Photographs readers sent, queued for a look; vouched ones live
- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Record when each page last changed
- New York enrichment: access lines on four trees, claim released
- Night run log: iOS red on two UI walks, needs a Mac session
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy

Machine: 11 chain attempts yesterday, 11 got real work time (~101 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c717/i1094); /explore (c3/i16); /it (c3/i15); /app (c1/i16); /contribute (c1/i8)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'android' (i4, p2)
    - 'ancienttrees' (i3, p3)
    - 'hidde burgmans' (i3, p2)
    - 'dove la scarico' (i1, p2)
    - 'download' (i1, p1)
    - "non trovo l'app su play store" (i1, p2)
    - 'trova app' (i1, p1)
    - 'ancestral trees' (i1, p70)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 256 | 8 | 26 | 0.10 | 0 |
| Not yet rich | 513 | 12 | 22 | 0.04 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| tenerife | 0 | 15 | 0.0% | 81.2 | 0.4% | arbol drago tenerife (i2, p90) |
| monterey | 0 | 13 | 0.0% | 73.8 | 0.4% | lone cypress (i5, p79) |
| malaga | 0 | 12 | 0.0% | 83.7 | 0.4% | árboles históricos de málaga (i11, p91) |

- Plus 256 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 6 people in 7 days, 2 of them got in afterwards.

## 2026-11-27 (previous UTC day)

**Today: 15 android waitlist signups arrived yesterday (2358 total); 17 tree submissions and an ambassador request for Powelltown and a feedback report arrived yesterday (716 submissions of every kind in all); 29 accounts were opened yesterday (1186 accounts in all).**

**North star: 398 people have uploaded a tree or photo of their own (+141 this week); 64 of them did it on more than one day (+30).**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 244 | 0 |
| ... of which from search | every search engine | 74 | 0 |
| ... from Google | Google's recovery | 64 | 0 |
| ... from Bing | Bing | 3 | 0 |
| Website visitors who came back | people who stay | 55 | 0 |
| App downloads (first-time) | people | 2036 | 6703 |
| New accounts | people | 318 | 806 |
| Phones back within 30 days | people who stay | 15 of 37 | 6 of 15 |
| Trees saved to Want to go | intent | 505 | 481 |
| Trees collected | goal 1: stood at a tree | 274 | 442 |
| Readers' contributions | data: trees, photos, corrections | 442 | 678 |
| Worth-it votes | one tap, not a contribution | 59 | 166 |
| Shares (app and web) | word of mouth, since 10-30 | 221 | 321 |
| Visits from a shared link | what sharing brings | 54 | 116 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web red, iOS orange, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | grey: no checks wired yet |
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | grey: no checks wired yet |
| Open bugs | green | orange: 10 open, 9 found by people | grey: no checks wired yet |

**Plus question** (23 answers, 0 new; 7 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 7 |
| Recommended tree walks for a city trip | 7 |
| Seasonal alerts when trees are at their best | 5 |

**Fixed since 19 Nov: 22.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 27 Nov | iPhone | A heart tapped on a photo while signed out asked for a sign-in and then was not given | a person | no |
| 27 Nov | iPhone | A tree you add up to 30 km from one of our places is named and placed after that place on both phones ("A tree near Ripon", the tree page... | a person | yes |
| 26 Nov | iPhone | After the third tree page the rating ask fired while the page was leaving, never showed, and blocked every other sheet: collect, the came... | our test walk | yes |
| 26 Nov | iPhone | Feed > Following stayed empty after following somebody, pull to refresh included | our test walk | no |
| 26 Nov | iPhone | Offline, a tree with a photograph said 'No photograph yet' and 'No notes yet' | our test walk | yes |
| 26 Nov | iPhone | Another person's profile at extra-extra-large text cut both counts to '0 follow...' | our test walk | no |
| 26 Nov | iPhone | Tree page at extra-extra-large text: 'Amst...Amsterdam · Worth the...', district run into the city | our test walk | no |
| 26 Nov | Web | Tree pages and cards cut the age at the comma in 2,000: 'Kingley Vale 500 to 2', 'about 1' on 27 pages, 8 cards | a person | yes |
| 26 Nov | Android | Android: a tree of your own with a photograph put its pin on the map from a worker thread after the download (MapLibre CalledFromWorkerTh... | our test walk | yes |
| 26 Nov | Android | Android: search 'oak' listed Adriatic and Aleppo Oak and never Pedunculate Oak (426): species ties were alphabetical | our test walk | yes |
| 26 Nov | Android | Android: Back from a tree or species found by Discover's search landed on Discover and the query was gone | our test walk | no |
| 26 Nov | Android | Android: a private account saw its own heart as 'A visitor' in the hearts list | our test walk | yes |

And 10 more (data/code-audit.json, data/crash-fixes.json).

**New ambassadors yesterday: 4.** Yussre E. (New York); Shady Sequoia 7424 (Kyoto); Evergreen Yew 7187 (Powelltown); Sunlit Chestnut 1733 (Lake Waikaremoana). Each got the mail and the badge automatically; 64 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you: nothing.** Feedback handled and recorded: 100 (`python3 scripts/feedback.py`). Reader judge: 80 agent minutes yesterday, 754 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-21 | 11-22 | 11-23 | 11-24 | 11-25 | 11-26 | 11-27 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 0 | 0 | 0 | 61 | 109 | 56 | 38 | **264** |
| New accounts | 41 | 67 | 42 | 74 | 41 | 24 | 29 | **318** |
| Saves | 53 | 60 | 89 | 124 | 146 | 19 | 14 | **505** |
| Android waitlist | 21 | 103 | 35 | 76 | 50 | 19 | 15 | **319** |
| App downloads | 130 | 492 | 165 | 674 | 328 | 120 | – | **1909** |
| App deletions | 9 | 15 | 7 | 12 | 12 | 8 | – | **63** |
| App phones | 421 | 755 | 407 | 774 | 579 | 359 | 329 | **2930** |
| Trees opened in the app | 830 | 1467 | 704 | 1401 | 922 | 737 | 447 | **6508** |
| Trees collected | 24 | 38 | 17 | 14 | 9 | 8 | 9 | **119** |
| Trees sent | 25 | 34 | 35 | 20 | 19 | 7 | 17 | **157** |
| Pin moved | 11 | 8 | 3 | 8 | 1 | 7 | 2 | **40** |
| Written feedback | 5 | 12 | 3 | 6 | 3 | 8 | 2 | **39** |
| Report on a tree | 1 | 3 | 3 | 3 | 1 | 0 | 0 | **11** |
| Worth-it votes | 8 | 16 | 10 | 9 | 8 | 2 | 6 | **59** |
| Ambassador asks | 1 | 0 | 2 | 2 | 1 | 0 | 1 | **7** |
| Website photos | 1 | 4 | 1 | 0 | 0 | 0 | 1 | **7** |
| iPhone photos | 46 | 66 | 55 | 38 | 21 | 19 | 25 | **270** |
| Android photos | 5 | 6 | 4 | 1 | 5 | 2 | 4 | **27** |
| Tree notes | 8 | 5 | 6 | 6 | 0 | 3 | 1 | **29** |
| Photo likes | 0 | 0 | 3 | 5 | 2 | 3 | 2 | **15** |
| App Store reviews | 0 | 0 | 1 | 0 | 1 | 0 | 0 | **2** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (3 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-11-27 | A | Black Poplar near Ulverston | - | Black Poplar | - | hold | - |
| 2026-11-26 | B | The Cedar of Lebanon of Acquasanta | Genoa | Cedar of Lebanon (Cedrus liban | - | hold | - |
| 2026-11-15 | C | - | New Orleans | - | - | hold | - |
- From 3 readers: reader A 1, reader B 1, reader C 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-11-27)

- the "Looking after Katikati" welcome mail did NOT go out (this runner has no mail credentials), and no knock sends it later.
- `gh workflow run deploy.yml` once.
- run `gh workflow run deploy.yml` once to put the fix live.
- one mail to the New Orleans reader waits in drafts/reply-reader-lead-91f2f869-2026-11-27.md (a session sends it).

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 11-26 | D |  | ? | a reader's photograph, published | not live yet |
| 11-26 | E | The Preston Twin | Brighton | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/brighton/preston-twin) |
| 11-26 | F | The Silk Mulberry of Ca' di David | Verona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/verona/silk-mulberry-of-ca-di-david) |
| 11-26 | G |  | ? | a reader's photograph, published | not live yet |
| 11-26 | H |  | ? | a reader's photograph, published | not live yet |
| 11-26 | I |  | ? | a reader's photograph, published | not live yet |
| 11-26 | G |  | ? | a reader's photograph, published | not live yet |
| 11-26 | G |  | ? | a reader's photograph, published | not live yet |
| 11-26 | J | The Ginkgo of Varese | Varese | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/varese/ginkgo-of-varese) |
| 11-26 | J | The Great Cedar of Varese | Varese | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/varese/great-cedar-of-varese) |
| 11-26 | G |  | ? | a reader's photograph, published | not live yet |
| 11-26 | K | The Act of Union Beeches of North Berwick Law | North Berwick | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/north-berwick/act-of-union-beeches-of-north-berwick-law) |
| 11-26 | L |  | ? | a reader's photograph, published | not live yet |
| 11-26 | M | The Sweet Chestnut of Greenwich Park | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/sweet-chestnut-of-greenwich-park) |
| 11-26 | N | The Brockwell Oak | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/brockwell-oak) |
| 11-27 | O | The Hollow Cedar of Shannon Falls | Squamish | a reader's photograph, published | [live](https://ancienttrees.app/squamish/hollow-cedar-of-shannon-falls) |
| 11-27 | P | The Flame-Leaved Maple of the Arboretum | Washington DC | a reader's photograph, published | [live](https://ancienttrees.app/washington-dc/flame-leaved-maple-of-the-arboretum) |
| 11-27 | P | The Yamaki Pine | Washington DC | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/washington-dc/yamaki-pine) |
| 11-27 | Q |  | ? | a reader's photograph, published | not live yet |
| 11-27 | R | Skarseken | Gothenburg | a reader's photograph, published | [live](https://ancienttrees.app/gothenburg/skarseken) |
| 11-27 | S | The Twisted Muku of Omiya Gate, Kyoto Gyoen | Kyoto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kyoto/twisted-muku-of-omiya-gate-kyoto-gyoen) |
| 11-27 | T |  | ? | a reader's photograph, published | not live yet |
| 11-27 | U |  | ? | a reader's photograph, published | not live yet |
| 11-27 | V |  | ? | a reader's photograph, published | not live yet |
| 11-27 | V |  | ? | a reader's photograph, published | not live yet |
| 11-27 | W |  | ? | a reader's photograph, published | not live yet |
| 11-27 | X | The Cedar of Lebanon of Villa Torlonia | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/cedar-of-lebanon-of-villa-torlonia) |
| 11-27 | Y | The Whistler Cork Oak (Sobreiro Assobiador) | Aguas de Moura | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/aguas-de-moura/whistler-cork-oak-sobreiro-assobiador) |
| 11-27 | Z | The Plane Tree of Piazza Minghetti | Bologna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bologna/plane-tree-of-piazza-minghetti) |
| 11-27 | A1 | The Moreton Bay Fig of Villa Bellini | Catania | a reader's photograph, published | [live](https://ancienttrees.app/catania/moreton-bay-fig-of-villa-bellini) |
| 11-27 | A1 | The Larger Bunya Pine of Villa Bellini | Catania | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/catania/larger-bunya-pine-of-villa-bellini) |
| 11-27 | G |  | ? | a reader's photograph, published | not live yet |
| 11-27 | G |  | ? | a reader's photograph, published | not live yet |
| 11-27 | B1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | C1 | The Methuselah Tree | Woodside | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/woodside/methuselah-tree) |
| 11-27 | C1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | D1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | E1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | E1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | F1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | G1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | H1 | The Brockwell Oak | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/brockwell-oak) |
| 11-28 | I1 | The Waldmüllerpark Wingnuts | Vienna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/vienna/waldmullerpark-wingnuts) |
| 11-26 | J1 | Woolland Yew | Woolland | a reader's correction changed the page | - |
| 11-26 | H | Norfolk Island pine (Araucaria heterophylla), Palheiro Gardens | Funchal, Madeira, Portugal | a reader's tree changed the page | - |
| 11-26 | K1 | Bella di Ceciliano | Arezzo | a reader's correction changed the page | - |
| 11-26 | L1 | The Old Oak at Tolo | Kvam | a reader's correction changed the page | - |
| 11-27 | R | got_002 (Skarseken) | Gothenburg | a reader's correction changed the page | - |
- From 35 readers: reader G 6, reader A1 2, reader C1 2, reader E1 2, reader H 2, reader J 2, reader P 2, reader R 2, reader V 2, reader B1 1, reader D 1, reader D1 1, reader E 1, reader F 1, reader F1 1, reader G1 1, reader H1 1, reader I 1, reader I1 1, reader J1 1, reader K 1, reader K1 1, reader L 1, reader L1 1, reader M 1, reader N 1, reader O 1, reader Q 1, reader S 1, reader T 1, reader U 1, reader W 1, reader X 1, reader Y 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-11-27 | Bella di Ceciliano | Arezzo | - | reject | - |
| 2026-11-27 | Bella di Ceciliano | Arezzo | - | reject | - |
| 2026-11-26 | The Preston Twin | Brighton | - | reject | - |
| 2026-11-26 | The Cedar of the University Campus | Varese | - | reject | - |
| 2026-11-26 | The Act of Union Beeches of North Berw | North Berwick | - | hold | - |
| 2026-11-26 | The Sweet Chestnut of Greenwich Park | London | - | hold | - |
| 2026-11-26 | The Brockwell Oak | London | - | reject | - |
| 2026-11-26 | The Brockwell Oak | London | - | reject | - |
| 2026-11-25 | The Carolyn Black Tupelo | Madison | - | reject | - |
| 2026-11-25 | The Tall Tree | Humboldt Redwoods State Park | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | The Silk Mulberry of Ca' di David | Verona | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** modena (5 times), lisbon (3 times), bath (2 times), ita (2 times), london (2 times), osaka (2 times), palermo (2 times), porto (2 times), aberystwyth, af, bolo, bournemouth, cata, edinbur, firenze, holm oak, italy, kyoto, leuven, lisb.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 1 | hang | 1.0.4 (41) | AncientTrees+0x376463 | 1 | 2026-11-21 | none |

**Where trees are opened in the app** (last 7 days, strangers): no data yet; it arrives with the app build after 2026-11-27.

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-18 | 33 | 67 | 49.3% | 17.8 |
| 11-19 | 19 | 60 | 31.7% | 32.5 |
| 11-20 | 20 | 66 | 30.3% | 22.9 |
| 11-21 | 15 | 47 | 31.9% | 15.7 |
| 11-22 | 204 | 351 | 58.1% | 5.2 |
| 11-23 | 32 | 82 | 39.0% | 12.0 |
| 11-24 | 255 | 381 | 66.9% | 5.0 |
| 11-25 | 102 | 166 | 61.4% | 6.7 |
| 11-26 | 42 | 108 | 38.9% | 25.1 |
| 11-27 *partial* | 22 | 46 | 47.8% | 10.1 |
| **window** | **744** | **1374** | **54.1%** | |
- Top queries (10d): ancient trees app (i728, p1); app ancient trees (i13, p1); ancient tree app (i10, p3); ancient trees (i21, p28); ancient tree (i24, p24)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-21 | 242 | 3 | 1.2% |
| 11-22 | 349 | 13 | 3.7% |
| 11-23 | 257 | 11 | 4.3% |
| 11-24 | 258 | 11 | 4.3% |
| 11-25 | 314 | 9 | 2.9% |
| 11-26 | 218 | 6 | 2.8% |
| 11-27 | - | - | 0.0% |
| **7 days** | **1638** | **53** | **3.2%** |
- Week before: 1241 impressions, 70 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 11-27T06:08 | 4.7 | 0 | 6 | 2 | Washington Dc |
| 11-27T12:08 | 4.1 | 0 | 15 | 0 | - |
| 11-27T13:25 | 6.2 | 0 | 7 | 2 | Catania |
| 11-27T15:28 | 3.1 | 0 | 3 | 1 | - |
| 11-27T17:48 | 11.6 | 0 | 11 | 3 | - |
| 11-27T19:54 | 5.2 | 2 | 8 | 1 | Coeur Dalene +2 |
| 11-27T22:08 | 4.8 | 0 | 9 | 1 | London |
| 11-28T01:48 | 4.5 | 0 | 6 | 0 | - |
| **8 runs** | **44** | **2** | **65** | | |

- 7 of 8 produced no trees; 1 to 3 commands refused per run; last build that went live: 2h ago.

**What they made**

- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: Katikati ambassador, walk start for the Kaimai Kauri
- Night run log: fourth attempt, nothing writable
- Night run log: third attempt, nothing writable
- Night run log: second attempt, nothing writable
- Night run log: iOS failure was runner capacity, nothing writable
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: a spring photograph in the Waldmüllerpark Wingnuts' gallery
- Readers told their tree or photograph is live, after the deploy
- Readers told their tree or photograph is live, after the deploy
- Night run log: third retry, nothing writable
- Night run log: second retry, shelf empty, iOS red was a cancelled run

Machine: 12 chain attempts yesterday, 12 got real work time (~103 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c732/i1106); /explore (c3/i16); /it (c3/i15); /app (c1/i16); /contribute (c1/i8)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'android' (i4, p2)
    - 'ancienttrees' (i3, p3)
    - 'hidde burgmans' (i3, p2)
    - 'download' (i1, p1)
    - "non trovo l'app su play store" (i1, p2)
    - 'trova app' (i1, p1)
    - 'এই অ্যাপের লিংক দাও' (i1, p2)
    - 'ancestral trees' (i1, p70)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 241 | 6 | 23 | 0.10 | 0 |
| Not yet rich | 501 | 11 | 22 | 0.04 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| monterey | 0 | 16 | 0.0% | 74.1 | 0.4% | lone cypress (i6, p82) |
| tenerife | 0 | 15 | 0.0% | 82.3 | 0.4% | arbol drago tenerife (i2, p90) |
| malaga | 0 | 11 | 0.0% | 83.5 | 0.4% | árboles históricos de málaga (i10, p92) |

- Plus 256 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 6 people in 7 days, 1 of them got in afterwards.

## 2026-11-26 (previous UTC day)

**Today: 19 android waitlist signups arrived yesterday (2345 total); 7 tree submissions and 7 feedback reports arrived yesterday (703 submissions of every kind in all); 24 accounts were opened yesterday (1163 accounts in all).**

**North star: 388 people have uploaded a tree or photo of their own (+145 this week); 62 of them did it on more than one day (+32).**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 211 | 0 |
| ... of which from search | every search engine | 66 | 0 |
| ... from Google | Google's recovery | 57 | 0 |
| ... from Bing | Bing | 2 | 0 |
| Website visitors who came back | people who stay | 44 | 0 |
| App downloads (first-time) | people | 2069 | 6552 |
| New accounts | people | 320 | 773 |
| Phones back within 30 days | people who stay | 15 of 38 | 6 of 13 |
| Trees saved to Want to go | intent | 522 | 450 |
| Trees collected | goal 1: stood at a tree | 292 | 409 |
| Readers' contributions | data: trees, photos, corrections | 444 | 633 |
| Worth-it votes | one tap, not a contribution | 62 | 157 |
| Shares (app and web) | word of mouth, since 10-30 | 220 | 299 |
| Visits from a shared link | what sharing brings | 63 | 105 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web red, iOS orange, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | grey: no checks wired yet |
| Live | red: new error spreading: "AbortError: Transition was skipped. skipTransition() called" in promise, 16 reports on 13 pages | green | grey: no checks wired yet |
| Open bugs | green | orange: 10 open, 9 found by people | grey: no checks wired yet |

**Plus question** (23 answers, 1 new; 7 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 7 |
| Recommended tree walks for a city trip | 7 |
| Seasonal alerts when trees are at their best | 5 |

**Fixed since 19 Nov: 26.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 26 Nov | iPhone | After the third tree page the rating ask fired while the page was leaving, never showed, and blocked every other sheet: collect, the came... | our test walk | yes |
| 26 Nov | iPhone | Feed > Following stayed empty after following somebody, pull to refresh included | our test walk | no |
| 26 Nov | iPhone | Offline, a tree with a photograph said 'No photograph yet' and 'No notes yet' | our test walk | yes |
| 26 Nov | iPhone | Another person's profile at extra-extra-large text cut both counts to '0 follow...' | our test walk | no |
| 26 Nov | iPhone | Tree page at extra-extra-large text: 'Amst...Amsterdam · Worth the...', district run into the city | our test walk | no |
| 26 Nov | Web | Tree pages and cards cut the age at the comma in 2,000: 'Kingley Vale 500 to 2', 'about 1' on 27 pages, 8 cards | a person | yes |
| 26 Nov | Android | Android: a tree of your own with a photograph put its pin on the map from a worker thread after the download (MapLibre CalledFromWorkerTh... | our test walk | yes |
| 26 Nov | Android | Android: search 'oak' listed Adriatic and Aleppo Oak and never Pedunculate Oak (426): species ties were alphabetical | our test walk | yes |
| 26 Nov | Android | Android: Back from a tree or species found by Discover's search landed on Discover and the query was gone | our test walk | no |
| 26 Nov | Android | Android: a private account saw its own heart as 'A visitor' in the hearts list | our test walk | yes |
| 26 Nov | Android | Android: the avatar letter differed, Settings from the address and My trees from the profile name | our test walk | yes |
| 26 Nov | Android | Android: a map filter that hid the chosen tree left its card open | our test walk | yes |

And 14 more (data/code-audit.json, data/crash-fixes.json).

**New ambassadors yesterday: 2.** Windinthewillowz (New Forest); Silver Beech 4146 (Hobart). Each got the mail and the badge automatically; 59 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (2; everything else handled and recorded, 84 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 1708 | your call | planting date (about 1810, the garden's belief) put on the Palheiro araucaria's page in English and Portuguese as a reader's estimate; they ask when Android comes, reply offering the test group drafted |
| feedback 1715 | your call | Mail reply about the Madrid eucalyptus came with no plain-text part, so the run could not read it; it is in the inbox to read |

Reader judge: 55 agent minutes yesterday, 768 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-20 | 11-21 | 11-22 | 11-23 | 11-24 | 11-25 | 11-26 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 0 | 0 | 0 | 0 | 61 | 109 | 56 | **226** |
| New accounts | 31 | 41 | 67 | 42 | 74 | 41 | 24 | **320** |
| Saves | 31 | 53 | 60 | 89 | 124 | 146 | 19 | **522** |
| Android waitlist | 16 | 21 | 103 | 35 | 76 | 50 | 19 | **320** |
| App downloads | 127 | 130 | 492 | 165 | 674 | 328 | – | **1916** |
| App deletions | 3 | 9 | 15 | 7 | 12 | 12 | 8 | **66** |
| App phones | 420 | 421 | 755 | 407 | 774 | 579 | 359 | **3023** |
| Trees opened in the app | 598 | 830 | 1467 | 704 | 1401 | 922 | 737 | **6659** |
| Trees collected | 14 | 24 | 38 | 17 | 14 | 9 | 8 | **124** |
| Trees sent | 13 | 25 | 34 | 35 | 20 | 19 | 7 | **153** |
| Pin moved | 3 | 11 | 8 | 3 | 8 | 1 | 7 | **41** |
| Written feedback | 4 | 5 | 12 | 3 | 6 | 3 | 8 | **41** |
| Report on a tree | 5 | 1 | 3 | 3 | 3 | 1 | 0 | **16** |
| Worth-it votes | 9 | 8 | 16 | 10 | 9 | 8 | 2 | **62** |
| Ambassador asks | 1 | 1 | 0 | 2 | 2 | 1 | 0 | **7** |
| Website photos | 2 | 1 | 4 | 1 | 0 | 0 | 0 | **8** |
| iPhone photos | 32 | 46 | 66 | 55 | 38 | 21 | 19 | **277** |
| Android photos | 1 | 5 | 6 | 4 | 1 | 5 | 2 | **24** |
| Tree notes | 3 | 8 | 5 | 6 | 6 | 0 | 3 | **31** |
| Photo likes | 0 | 0 | 0 | 3 | 5 | 2 | 3 | **13** |
| App Store reviews | 0 | 0 | 0 | 1 | 0 | 1 | 0 | **2** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-11-26 | A | The Cedar of Lebanon of Acquasanta | Genoa | Cedar of Lebanon (Cedrus liban | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-11-26)

- paste supabase/profile-newest-first.sql in Supabase's SQL editor; until then profiles keep the old order.
- paste supabase/profile-appearance.sql in the Supabase SQL editor (https://supabase.com/dashboard/project/caimvxiyrtifilimlkqw/sql/new).
- the same reader asks when the Android app comes out, because they want to add more of the garden's trees on site.
- paste supabase/feed-live.sql in the Supabase SQL editor.
- your own heart says "You" only once the `photo_likers` function from supabase/photo-hearts-who.sql is pasted (the iPhone needs the same paste).

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 11-25 | B | The Three Hundred Year Pine | Tokyo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tokyo/three-hundred-year-pine) |
| 11-25 | C | The Carolyn Black Tupelo | Madison | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madison/carolyn-black-tupelo) |
| 11-25 | D | The Ginkgo of the Giardini Cavour | Turin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/turin/ginkgo-of-the-giardini-cavour) |
| 11-25 | E | The Sequoia of the Giardini Margherita | Bologna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bologna/sequoia-of-the-giardini-margherita) |
| 11-25 | F |  | ? | a reader's photograph, published | not live yet |
| 11-25 | G | The Hajdukova Murva (Hajduk's Mulberry) | Split | a reader's photograph, published | [live](https://ancienttrees.app/split/hajdukova-murva-hajduks-mulberry) |
| 11-25 | H | The Battersea Park Hybrid Strawberry Tree | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/battersea-park-hybrid-strawberry-tree) |
| 11-25 | I | The Place du Cirque Plane | Geneva | a reader's photograph, published | [live](https://ancienttrees.app/geneva/place-du-cirque-plane) |
| 11-25 | J | The George Green Sweet Chestnuts | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/george-green-sweet-chestnuts) |
| 11-25 | J | The George Green Sweet Chestnuts | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/george-green-sweet-chestnuts) |
| 11-25 | K | The Cedar of Piazza Bra | Verona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/verona/cedar-of-piazza-bra) |
| 11-25 | L |  | ? | a reader's photograph, published | not live yet |
| 11-25 | M |  | ? | a reader's photograph, published | not live yet |
| 11-25 | M |  | ? | a reader's photograph, published | not live yet |
| 11-25 | L |  | ? | a reader's photograph, published | not live yet |
| 11-25 | N |  | ? | a reader's photograph, published | not live yet |
| 11-25 | O | The Giant Tree | Humboldt Redwoods State Park | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/humboldt-redwoods-state-park/giant-tree) |
| 11-25 | O | The Tall Tree | Humboldt Redwoods State Park | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/humboldt-redwoods-state-park/tall-tree) |
| 11-25 | P | The Great Cedar of Varese | Varese | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/varese/great-cedar-of-varese) |
| 11-25 | Q |  | ? | a reader's photograph, published | not live yet |
| 11-25 | R |  | ? | a reader's photograph, published | not live yet |
| 11-25 | S |  | ? | a reader's photograph, published | not live yet |
| 11-25 | R |  | ? | a reader's photograph, published | not live yet |
| 11-25 | T |  | ? | a reader's photograph, published | not live yet |
| 11-25 | U |  | ? | a reader's photograph, published | not live yet |
| 11-25 | V |  | ? | a reader's photograph, published | not live yet |
| 11-26 | W |  | ? | a reader's photograph, published | not live yet |
| 11-26 | X | The Preston Twin | Brighton | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/brighton/preston-twin) |
| 11-26 | Y | The Silk Mulberry of Ca' di David | Verona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/verona/silk-mulberry-of-ca-di-david) |
| 11-26 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-26 | A1 |  | ? | a reader's photograph, published | not live yet |
| 11-26 | B1 |  | ? | a reader's photograph, published | not live yet |
| 11-26 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-26 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-26 | C1 | The Ginkgo of Varese | Varese | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/varese/ginkgo-of-varese) |
| 11-26 | C1 | The Great Cedar of Varese | Varese | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/varese/great-cedar-of-varese) |
| 11-26 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-26 | D1 | The Act of Union Beeches of North Berwick Law | North Berwick | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/north-berwick/act-of-union-beeches-of-north-berwick-law) |
| 11-26 | E1 |  | ? | a reader's photograph, published | not live yet |
| 11-26 | F1 | The Sweet Chestnut of Greenwich Park | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/sweet-chestnut-of-greenwich-park) |
| 11-26 | G1 | The Brockwell Oak | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/brockwell-oak) |
| 11-27 | H1 | The Hollow Cedar of Shannon Falls | Squamish | a reader's photograph, published | [live](https://ancienttrees.app/squamish/hollow-cedar-of-shannon-falls) |
| 11-27 | I1 | The Flame-Leaved Maple of the Arboretum | Washington DC | a reader's photograph, published | [live](https://ancienttrees.app/washington-dc/flame-leaved-maple-of-the-arboretum) |
| 11-27 | I1 | The Yamaki Pine | Washington DC | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/washington-dc/yamaki-pine) |
| 11-27 | J1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | K1 | Skarseken | Gothenburg | a reader's photograph, published | [live](https://ancienttrees.app/gothenburg/skarseken) |
| 11-27 | L1 | The Twisted Muku of Omiya Gate, Kyoto Gyoen | Kyoto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kyoto/twisted-muku-of-omiya-gate-kyoto-gyoen) |
| 11-27 | M1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | N1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | O1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | O1 |  | ? | a reader's photograph, published | not live yet |
| 11-27 | N |  | ? | a reader's photograph, published | not live yet |
| 11-27 | P1 | The Cedar of Lebanon of Villa Torlonia | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/cedar-of-lebanon-of-villa-torlonia) |
| 11-25 | Q1 | cam_002 (The Milton Mulberry) | Cambridge | a reader's correction changed the page | - |
| 11-25 | P | thm_001 (St. Wolfgang's Oak (Wolfgangseiche)) | Thalmassing | a reader's feedback changed the page | - |
| 11-26 | L | Woolland Yew | Woolland | a reader's correction changed the page | - |
| 11-26 | A1 | Norfolk Island pine (Araucaria heterophylla), Palheiro Gardens | Funchal, Madeira, Portugal | a reader's tree changed the page | - |
| 11-26 | R1 | Bella di Ceciliano | Arezzo | a reader's correction changed the page | - |
| 11-26 | S1 | The Old Oak at Tolo | Kvam | a reader's correction changed the page | - |
| 11-27 | K1 | got_002 (Skarseken) | Gothenburg | a reader's correction changed the page | - |
- From 44 readers: reader Z 4, reader L 3, reader A1 2, reader C1 2, reader I1 2, reader J 2, reader K1 2, reader M 2, reader N 2, reader O 2, reader O1 2, reader P 2, reader R 2, reader B 1, reader B1 1, reader C 1, reader D 1, reader D1 1, reader E 1, reader E1 1, reader F 1, reader F1 1, reader G 1, reader G1 1, reader H 1, reader H1 1, reader I 1, reader J1 1, reader K 1, reader L1 1, reader M1 1, reader N1 1, reader P1 1, reader Q 1, reader Q1 1, reader R1 1, reader S 1, reader S1 1, reader T 1, reader U 1, reader V 1, reader W 1, reader X 1, reader Y 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-11-26 | The Preston Twin | Brighton | - | reject | - |
| 2026-11-26 | The Cedar of the University Campus | Varese | - | reject | - |
| 2026-11-26 | The Act of Union Beeches of North Berw | North Berwick | - | hold | - |
| 2026-11-26 | The Sweet Chestnut of Greenwich Park | London | - | hold | - |
| 2026-11-26 | The Brockwell Oak | London | - | reject | - |
| 2026-11-26 | The Brockwell Oak | London | - | reject | - |
| 2026-11-25 | The Carolyn Black Tupelo | Madison | - | reject | - |
| 2026-11-25 | The Tall Tree | Humboldt Redwoods State Park | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | The Silk Mulberry of Ca' di David | Verona | - | hold | - |
| 2026-11-24 | The Ficus of Piazza Marina | Palermo | - | hold | - |
| 2026-11-22 | a tree we do not map | Brussels | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** vittorio veneto (13 times), udine (4 times), milano (3 times), bost (2 times), boston (2 times), california (2 times), japan (2 times), kyoto (2 times), mil (2 times), milan (2 times), potenza picena (2 times), tokyo (2 times), trento (2 times), amsterdam, balt, barcelo, benga, berlin, bishop, bologna.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 1 | crash | 1.0.4 (41) | AncientTrees+0x35fccc | 1 | 2026-11-20 | fixed in build 42, waiting for release |
| 1 | hang | 1.0.4 (41) | AncientTrees+0x376463 | 1 | 2026-11-21 | none |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-17 | 59 | 132 | 44.7% | 15.0 |
| 11-18 | 33 | 67 | 49.3% | 17.8 |
| 11-19 | 19 | 60 | 31.7% | 32.5 |
| 11-20 | 20 | 66 | 30.3% | 22.9 |
| 11-21 | 15 | 47 | 31.9% | 15.7 |
| 11-22 | 204 | 351 | 58.1% | 5.2 |
| 11-23 | 32 | 82 | 39.0% | 12.0 |
| 11-24 | 255 | 381 | 66.9% | 5.0 |
| 11-25 | 102 | 166 | 61.4% | 6.7 |
| 11-26 *partial* | 33 | 97 | 34.0% | 27.7 |
| **window** | **772** | **1449** | **53.3%** | |
- Top queries (10d): ancient trees app (i762, p1); app ancient trees (i13, p1); ancient tree app (i10, p3); ancient trees (i20, p25); ancient tree (i23, p21)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-20 | 222 | 13 | 5.9% |
| 11-21 | 242 | 3 | 1.2% |
| 11-22 | 349 | 13 | 3.7% |
| 11-23 | 257 | 11 | 4.3% |
| 11-24 | 258 | 11 | 4.3% |
| 11-25 | 314 | 9 | 2.9% |
| 11-26 | - | - | 0.0% |
| **7 days** | **1642** | **60** | **3.7%** |
- Week before: 1144 impressions, 62 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3); ancient trees app (c2/i8, p5); who planted the western red cedar tree in blarney ireland (c2/i8, p2)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 11-26T12:29 | 2.7 | 1 | 6 | 2 | Madeira +1 |
| 11-26T17:08 | 3.5 | 0 | 5 | 0 | - |
| 11-26T19:08 | 6.3 | 0 | 7 | 0 | - |
| 11-26T20:50 | 3.3 | 0 | 4 | 0 | - |
| 11-27T01:28 | 3.5 | 0 | 5 | 2 | - |
| 11-27T06:08 | 4.7 | 0 | 6 | 2 | Washington Dc |
| **6 runs** | **24** | **1** | **33** | | |

- 5 of 6 produced no trees; 2 to 2 commands refused per run; last build that went live: 0h ago.

**What they made**

- Reader judge: a reader's photograph now leads the Cedar of Lebanon of Villa Torlonia, Rome (sighting f19ad4b8)
- Readers told their tree or photograph is live, after the deploy
- Reader judge: a walking sweet chestnut in Betchworth Park, Dorking, live from a reader's photograph (sighting e88184b7)
- Reader judge: the giant rata of the Ngamoko Track at Lake Waikaremoana, and a cedar and a magnolia in Livorno's Villa Fabbricotti, live from readers' photographs (sightings 24fdccb3, f466425f, c4a19bef)
- Readers told their tree or photograph is live, after the deploy
- Readers told their tree or photograph is live, after the deploy
- Reader judge: a pillar-rooted fig beside Boat Harbour Drive in Hervey Bay, live from a reader's photograph, seen from the road (sighting bddb92b5)
- Reader judge: a second photograph of the Kyoto Gyoen muku in its strip, and its pin follows the photo's GPS onto the wall (sighting f17b77f9)
- Reader judge: the Kyoto Gyoen muku's pin moves off Marutamachi-dori onto the park's south wall (report 1000159)
- Reader judge: Skarseken's first photograph from a reader, and its pin moved to the reader's spot (report 1000158)
- Fresh-eyes review: 8 finding(s)
- Fresh-eyes review: 5 finding(s)
- Readers told their tree or photograph is live, after the deploy
- Catch the rejected view-transition promises when a swap is skipped (web error AbortError, 16 reports)

**Reader photographs in a strip, live first, not yet looked at** (3)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 11-25 | The Giant Tree | Humboldt Redwoods State Park | `sightings_publish.py --unstrip 45373393-9b42-4b86-904f-cb9fc689d00f` |
| 11-25 | The Tall Tree | Humboldt Redwoods State Park | `sightings_publish.py --unstrip 67933e44-d017-44fd-9497-68b5a39e964f` |
| 11-25 | The Great Cedar of Varese | Varese | `sightings_publish.py --unstrip bddcda78-ceef-4f9d-bfd3-40836fc3667d` |

Machine: 9 chain attempts yesterday, 9 got real work time (~58 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c760/i1150); /explore (c3/i21); /it (c3/i16); /app (c1/i21); /contribute (c1/i12)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'android' (i4, p2)
    - 'ancienttrees' (i3, p3)
    - 'hidde burgmans' (i3, p2)
    - 'download' (i1, p1)
    - 'trova app' (i1, p1)
    - 'এই অ্যাপের লিংক দাও' (i1, p2)
    - 'chêne guillotin' (i1, p66)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 236 | 6 | 22 | 0.09 | 0 |
| Not yet rich | 493 | 12 | 27 | 0.05 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| monterey | 0 | 18 | 0.0% | 74.4 | 0.4% | lone cypress (i6, p82) |
| tenerife | 0 | 14 | 0.0% | 81.8 | 0.4% | arbol drago tenerife (i2, p90) |
| malaga | 0 | 11 | 0.0% | 83.5 | 0.4% | árboles históricos de málaga (i10, p92) |
| olympic-national-park | 0 | 11 | 0.0% | 62.1 | 0.4% | duncan memorial cedar tree (i2, p48) |

- Plus 255 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 6 people in 7 days, 2 of them got in afterwards.

## 2026-11-25 (previous UTC day)

**Today: 50 android waitlist signups arrived yesterday (2324 total); 19 tree submissions and an ambassador request for Nottingham and 3 feedback reports arrived yesterday (683 submissions of every kind in all); 41 accounts were opened yesterday (1133 accounts in all).**

**North star: 369 people have uploaded a tree or photo of their own (+144 this week); 60 of them did it on more than one day (+36).**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 164 | 0 |
| ... of which from search | every search engine | 57 | 0 |
| ... from Google | Google's recovery | 49 | 0 |
| ... from Bing | Bing | 2 | 0 |
| Website visitors who came back | people who stay | 24 | 0 |
| App downloads (first-time) | people | 2092 | 6202 |
| New accounts | people | 335 | 735 |
| Phones back within 30 days | people who stay | 15 of 39 | 6 of 13 |
| Trees saved to Want to go | intent | 532 | 422 |
| Trees collected | goal 1: stood at a tree | 337 | 336 |
| Readers' contributions | data: trees, photos, corrections | 488 | 555 |
| Worth-it votes | one tap, not a contribution | 75 | 142 |
| Shares (app and web) | word of mouth, since 10-30 | 233 | 269 |
| Visits from a shared link | what sharing brings | 66 | 100 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web orange, iOS orange, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | grey: no checks wired yet |
| Open bugs | green | orange: 3 open, 3 found by people | grey: no checks wired yet |

**Plus question** (23 answers, 2 new; 7 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 7 |
| Recommended tree walks for a city trip | 7 |
| Seasonal alerts when trees are at their best | 5 |

**Fixed since 19 Nov: 9.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 25 Nov | iPhone | Map loses every pin after a light or dark switch until a pan | a person | yes |
| 25 Nov | iPhone | Tree page credit reads Photo: with an empty name for a reader's photograph | a person | yes |
| 25 Nov | iPhone | iOS 18 navigation bar is see-through when content scrolls under it | a person | no |
| 25 Nov | iPhone | My trees follower count overlaps the name at large text | a person | no |
| 24 Nov | iPhone | A tapped pin's card would not swipe away: it needed half the card's height of drag; now 56 or a light flick (Material 3), iOS and Android | a person | no |
| 24 Nov | Android | Sign in with Google took the browser's account with no chooser; prompt=select_account on iOS, Android and web | a person | yes |
| 24 Nov | iPhone | Tree page Age field cut a thousands separator as a clause break: about 1,000 years showed as about 1 on 24 trees (report 1000138); Androi... | a person | yes |
| 24 Nov | iPhone | The country picked in the app was never saved: the apps' upsert was refused for an empty display_name (fixed server-side by supabase/flag... | a person | yes |
| 24 Nov | iPhone | A tree sent from the app with only further photographs (main photo empty) was never read by sightings_inbox, so no lead existed and it sa... | a person | yes |

**New ambassadors yesterday: 3.** Gnarled Olive 1956 (Hiroshima); Michael H. (Geneva); Roger H. (Nottingham). Each got the mail and the badge automatically; 57 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you: nothing.** Feedback handled and recorded: 80 (`python3 scripts/feedback.py`). Reader judge: 34 agent minutes yesterday, 866 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-19 | 11-20 | 11-21 | 11-22 | 11-23 | 11-24 | 11-25 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 0 | 0 | 0 | 0 | 0 | 61 | 109 | **170** |
| New accounts | 39 | 31 | 41 | 67 | 42 | 74 | 41 | **335** |
| Saves | 28 | 31 | 53 | 60 | 89 | 125 | 146 | **532** |
| Android waitlist | 22 | 16 | 21 | 103 | 35 | 76 | 50 | **323** |
| App downloads | 153 | 127 | 130 | 492 | 165 | 674 | – | **1741** |
| App deletions | 7 | 3 | 9 | 15 | 7 | 12 | – | **53** |
| App phones | 484 | 420 | 421 | 756 | 407 | 775 | 580 | **3116** |
| Trees opened in the app | 865 | 598 | 843 | 1468 | 704 | 1407 | 922 | **6807** |
| Trees collected | 42 | 14 | 24 | 38 | 17 | 14 | 9 | **158** |
| Trees sent | 30 | 13 | 25 | 34 | 35 | 20 | 19 | **176** |
| Pin moved | 4 | 3 | 11 | 8 | 3 | 8 | 1 | **38** |
| Written feedback | 8 | 4 | 5 | 12 | 3 | 6 | 3 | **41** |
| Report on a tree | 6 | 5 | 1 | 3 | 3 | 3 | 1 | **22** |
| Worth-it votes | 15 | 9 | 8 | 16 | 10 | 9 | 8 | **75** |
| Ambassador asks | 5 | 1 | 1 | 0 | 2 | 2 | 1 | **12** |
| Website photos | 1 | 2 | 1 | 4 | 1 | 0 | 0 | **9** |
| iPhone photos | 47 | 32 | 46 | 66 | 55 | 38 | 21 | **305** |
| Android photos | 26 | 1 | 5 | 6 | 4 | 1 | 5 | **48** |
| Tree notes | 6 | 3 | 8 | 5 | 6 | 6 | 0 | **34** |
| Photo likes | 0 | 0 | 0 | 0 | 3 | 5 | 2 | **10** |
| App Store reviews | 1 | 0 | 0 | 0 | 1 | 0 | 0 | **2** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (5 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-11-25 | ? | beech | Scarborough, UK | - | 400 cm | lead | - |
| 2026-11-25 | ? | chestnut | Scarborough, UK | - | 420 cm | lead | - |
| 2026-11-25 | ? | F164BEB1-52B2-48B0-BCE5-B7EF17025C74 | - | - | - | hold | - |
| 2026-11-25 | ? | 6ED24AC9-D565-41D9-8D7B-4D702B3B2A40 | - | - | - | hold | - |
| 2026-11-22 | A | The Oldest Plane Tree in Europe | Τσαγκαράδα | - | 1300 cm | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-11-25)

- the Supabase trigger (the instant path)
- paste supabase/suggested-more.sql into the Supabase SQL editor.** The Management API token in ~/.ancienttrees-supabase.env is refused since 2026-11-25 ("Invalid access token"), so it could not be run from here.
- next Android build carries fix for PhotoViewer IndexOutOfBounds.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 11-24 | B |  | ? | a reader's photograph, published | not live yet |
| 11-24 | C |  | ? | a reader's photograph, published | not live yet |
| 11-24 | D |  | ? | a reader's photograph, published | not live yet |
| 11-24 | E | Travilah Oak | Washington DC | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/washington-dc/travilah-oak) |
| 11-24 | F | The Cedar near Clingoe Hill | Colchester | a reader's photograph, published | [live](https://ancienttrees.app/colchester/cedar-near-clingoe-hill) |
| 11-24 | F | The Cedar near Clingoe Hill | Colchester | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/colchester/cedar-near-clingoe-hill) |
| 11-24 | G | The Plane of Agia Paraskevi | Tsagarada | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tsagarada/plane-of-agia-paraskevi) |
| 11-24 | G | The Plane of Agia Paraskevi | Tsagarada | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tsagarada/plane-of-agia-paraskevi) |
| 11-24 | H |  | ? | a reader's photograph, published | not live yet |
| 11-24 | I |  | ? | a reader's photograph, published | not live yet |
| 11-24 | J | The Cedar of Celimontana | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/cedar-of-celimontana) |
| 11-24 | K |  | ? | a reader's photograph, published | not live yet |
| 11-24 | L |  | ? | a reader's photograph, published | not live yet |
| 11-24 | M | The Pohutukawa of Campo Santana | Lisbon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lisbon/pohutukawa-of-campo-santana) |
| 11-24 | N |  | ? | a reader's photograph, published | not live yet |
| 11-24 | O |  | ? | a reader's photograph, published | not live yet |
| 11-24 | P |  | ? | a reader's photograph, published | not live yet |
| 11-24 | Q | The Ginkgo of Piazza Indipendenza | Verona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/verona/ginkgo-of-piazza-indipendenza) |
| 11-24 | Q | The Ginkgo of Piazza Indipendenza | Verona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/verona/ginkgo-of-piazza-indipendenza) |
| 11-24 | R | The Silver-Limbed Oak of Tranekær | Tranekær | a reader's photograph, published | [live](https://ancienttrees.app/tranekaer/silver-limbed-oak-of-tranekaer) |
| 11-24 | S |  | ? | a reader's photograph, published | not live yet |
| 11-24 | T | The Vondelpark Poplar | Amsterdam | a reader's photograph, published | [live](https://ancienttrees.app/amsterdam/vondelpark-poplar) |
| 11-24 | U |  | ? | a reader's photograph, published | not live yet |
| 11-24 | V |  | ? | a reader's photograph, published | not live yet |
| 11-24 | V |  | ? | a reader's photograph, published | not live yet |
| 11-24 | W | The Ficus of Piazza Marina | Palermo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/palermo/ficus-of-piazza-marina) |
| 11-24 | X | The Olive Tree of Azoria (Kavousi) | Crete | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/crete/olive-tree-of-azoria-kavousi) |
| 11-24 | K | The Silk Mulberry of Ca' di David | Verona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/verona/silk-mulberry-of-ca-di-david) |
| 11-24 | Y | Kirkstall Abbey ginkgo | Leeds | a reader's photograph, published | [live](https://ancienttrees.app/leeds/kirkstall-abbey-ginkgo) |
| 11-24 | T | The Vondelpark Poplar | Amsterdam | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/amsterdam/vondelpark-poplar) |
| 11-24 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-24 | A1 | El Árbol del Tule | Santa María del Tule | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/santa-maria-del-tule/el-arbol-del-tule) |
| 11-24 | B1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | C1 | The Carolyn Black Tupelo | Madison | a reader's photograph, published | [live](https://ancienttrees.app/madison/carolyn-black-tupelo) |
| 11-25 | D1 | The Three Hundred Year Pine | Tokyo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tokyo/three-hundred-year-pine) |
| 11-25 | C1 | The Carolyn Black Tupelo | Madison | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madison/carolyn-black-tupelo) |
| 11-25 | E1 | The Ginkgo of the Giardini Cavour | Turin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/turin/ginkgo-of-the-giardini-cavour) |
| 11-25 | F1 | The Sequoia of the Giardini Margherita | Bologna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bologna/sequoia-of-the-giardini-margherita) |
| 11-25 | G1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | H1 | The Hajdukova Murva (Hajduk's Mulberry) | Split | a reader's photograph, published | [live](https://ancienttrees.app/split/hajdukova-murva-hajduks-mulberry) |
| 11-25 | I1 | The Battersea Park Hybrid Strawberry Tree | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/battersea-park-hybrid-strawberry-tree) |
| 11-25 | J1 | The Place du Cirque Plane | Geneva | a reader's photograph, published | [live](https://ancienttrees.app/geneva/place-du-cirque-plane) |
| 11-25 | K1 | The George Green Sweet Chestnuts | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/george-green-sweet-chestnuts) |
| 11-25 | K1 | The George Green Sweet Chestnuts | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/george-green-sweet-chestnuts) |
| 11-25 | Q | The Cedar of Piazza Bra | Verona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/verona/cedar-of-piazza-bra) |
| 11-25 | L1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | M1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | M1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | L1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | N1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | O1 | The Giant Tree | Humboldt Redwoods State Park | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/humboldt-redwoods-state-park/giant-tree) |
| 11-25 | O1 | The Tall Tree | Humboldt Redwoods State Park | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/humboldt-redwoods-state-park/tall-tree) |
| 11-25 | P1 | The Great Cedar of Varese | Varese | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/varese/great-cedar-of-varese) |
| 11-25 | Q1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | R1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | S1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | R1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | T1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | U1 |  | ? | a reader's photograph, published | not live yet |
| 11-25 | V1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | L | Zelkova serrata of Kanayama | Ota, Japan | a reader's tree changed the page | - |
| 11-25 | W1 | cam_002 (The Milton Mulberry) | Cambridge | a reader's correction changed the page | - |
| 11-25 | P1 | thm_001 (St. Wolfgang's Oak (Wolfgangseiche)) | Thalmassing | a reader's feedback changed the page | - |
| 11-26 | L1 | Woolland Yew | Woolland | a reader's correction changed the page | - |
- From 48 readers: reader L1 3, reader Q 3, reader C1 2, reader F 2, reader G 2, reader K 2, reader K1 2, reader L 2, reader M1 2, reader O1 2, reader P1 2, reader R1 2, reader T 2, reader V 2, reader A1 1, reader B 1, reader B1 1, reader C 1, reader D 1, reader D1 1, reader E 1, reader E1 1, reader F1 1, reader G1 1, reader H 1, reader H1 1, reader I 1, reader I1 1, reader J 1, reader J1 1, reader M 1, reader N 1, reader N1 1, reader O 1, reader P 1, reader Q1 1, reader R 1, reader S 1, reader S1 1, reader T1 1, reader U 1, reader U1 1, reader V1 1, reader W 1, reader W1 1, reader X 1, reader Y 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-11-25 | The Carolyn Black Tupelo | Madison | - | reject | - |
| 2026-11-25 | The Tall Tree | Humboldt Redwoods State Park | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | The Silk Mulberry of Ca' di David | Verona | - | hold | - |
| 2026-11-24 | The Ficus of Piazza Marina | Palermo | - | hold | - |
| 2026-11-22 | a tree we do not map | Brussels | - | hold | - |
| 2026-11-20 | Tyler Arboretum Giant Sequoia | Media | - | lead | - |
| 2026-11-19 | The Ivy Elm of Park Oliwski | Gdansk | - | hold | - |
| 2026-11-19 | A tree I found | - | - | hold | - |
| 2026-11-19 | The Amur Cork Trees and Crimean Linden | Vilnius | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** udine (4 times), varese (4 times), bologna (3 times), italy (3 times), mil (3 times), milan (3 times), mira (3 times), bergamo (2 times), denmark (2 times), mathusalem (2 times), milano (2 times), napoli (2 times), padova (2 times), pelago (2 times), perth (2 times), roma (2 times), sarde (2 times), torino (2 times), trani (2 times), treviso (2 times).

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 1 | crash | 1.0.4 (41) | AncientTrees+0x35fccc | 1 | 2026-11-20 | fixed in build 42, waiting for release |
| 1 | hang | 1.0.4 (41) | AncientTrees+0x376463 | 1 | 2026-11-21 | none |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-16 | 116 | 204 | 56.9% | 6.6 |
| 11-17 | 59 | 132 | 44.7% | 15.0 |
| 11-18 | 33 | 67 | 49.3% | 17.8 |
| 11-19 | 19 | 60 | 31.7% | 32.5 |
| 11-20 | 20 | 66 | 30.3% | 22.9 |
| 11-21 | 15 | 47 | 31.9% | 15.7 |
| 11-22 | 204 | 351 | 58.1% | 5.2 |
| 11-23 | 32 | 82 | 39.0% | 12.0 |
| 11-24 | 254 | 381 | 66.7% | 5.0 |
| 11-25 *partial* | 70 | 103 | 68.0% | 4.6 |
| **window** | **822** | **1493** | **55.1%** | |
- Top queries (10d): ancient trees app (i809, p1); ancient tree app (i8, p3); ancient trees (i16, p18); ancient tree (i20, p20); ancienttrees (i3, p3)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-18 | 177 | 9 | 5.1% |
| 11-19 | 226 | 8 | 3.5% |
| 11-20 | 222 | 13 | 5.9% |
| 11-21 | 242 | 3 | 1.2% |
| 11-22 | 349 | 13 | 3.7% |
| 11-23 | 257 | 11 | 4.3% |
| 11-24 | - | - | 0.0% |
| **7 days** | **1473** | **57** | **3.9%** |
- Week before: 1028 impressions, 56 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3); ancient trees app (c2/i8, p5); who planted the western red cedar tree in blarney ireland (c2/i8, p2)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 11-25T06:58 | 6.9 | 0 | 7 | 1 | Turin |
| 11-25T13:00 | 1.7 | 0 | 2 | - | - |
| 11-26T01:27 | 3.0 | 0 | 3 | 0 | - |
| **3 runs** | **12** | **0** | **12** | | |

- 3 of 3 produced no trees; 1 to 1 commands refused per run; 1 wrote nothing to LOG.md; last build that went live: 0h ago.

**What they made**

- Night run log: nothing shipped, deploy dispatch refused (403)
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: Ames sycamore's corner and reader's age estimate, Woolland Yew pin moved 6 m, two orphaned Goll Woods tips held
- Readers told their tree or photograph is live, after the deploy
- reader judge: seven readers' trees live (Casargo beech, two Goll Woods oaks, Cape Neddick oak, Cat Tien tung, looped oak of Stanton upon Hine Heath, Thredbo snow gum); 'not able to add trees' recorded as an app bug
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy
- reader judge: Big Belly Oak, Brudenell Oak, Kingley Vale yews, Ames sycamore live; Giant Tree pin on the reader's fix
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Photographs readers sent, queued for a look; vouched ones live

**Reader photographs in a strip, live first, not yet looked at** (3)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 11-25 | The Giant Tree | Humboldt Redwoods State Park | `sightings_publish.py --unstrip 45373393-9b42-4b86-904f-cb9fc689d00f` |
| 11-25 | The Tall Tree | Humboldt Redwoods State Park | `sightings_publish.py --unstrip 67933e44-d017-44fd-9497-68b5a39e964f` |
| 11-25 | The Great Cedar of Varese | Varese | `sightings_publish.py --unstrip bddcda78-ceef-4f9d-bfd3-40836fc3667d` |

Machine: 10 chain attempts yesterday, 5 got real work time (~26 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c811/i1209); /explore (c3/i23); /app (c2/i25); /it (c2/i15); /contribute (c1/i17)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'ancienttrees' (i3, p3)
    - 'hidde burgmans' (i3, p2)
    - 'android' (i3, p1)
    - 'android au' (i1, p1)
    - 'download' (i1, p1)
    - 'trova app' (i1, p1)
    - 'এই অ্যাপের লিংক দাও' (i1, p2)
    - 'chêne guillotin' (i1, p66)
    - and 1 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 234 | 5 | 15 | 0.06 | 0 |
| Not yet rich | 473 | 13 | 21 | 0.04 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| monterey | 0 | 18 | 0.0% | 74.4 | 0.4% | lone cypress (i6, p82) |
| malaga | 0 | 11 | 0.0% | 83.5 | 0.4% | árboles históricos de málaga (i10, p92) |

- Plus 257 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, tenerife, berlin.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 40 people in 7 days, 8 of them got in afterwards.

## 2026-11-24 (previous UTC day)

**Today: 76 android waitlist signups arrived yesterday (2276 total); 20 tree submissions and an ambassador request for Glasgow and an ambassador request for Rome and 5 feedback reports arrived yesterday (659 submissions of every kind in all); 74 accounts were opened yesterday (1090 accounts in all).**

**North star: 354 people have uploaded a tree or photo of their own (+147 this week); 57 of them did it on more than one day (+37).**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 61 | 0 |
| ... of which from search | every search engine | 22 | 0 |
| ... from Google | Google's recovery | 21 | 0 |
| ... from Bing | Bing | 0 | 0 |
| Website visitors who came back | people who stay | 9 | 0 |
| App downloads (first-time) | people | 2130 | 5493 |
| New accounts | people | 356 | 673 |
| Phones back within 30 days | people who stay | 16 of 34 | 5 of 14 |
| Trees saved to Want to go | intent | 443 | 365 |
| Trees collected | goal 1: stood at a tree | 363 | 280 |
| Readers' contributions | data: trees, photos, corrections | 523 | 475 |
| Worth-it votes | one tap, not a contribution | 83 | 126 |
| Shares (app and web) | word of mouth, since 10-30 | 238 | 229 |
| Visits from a shared link | what sharing brings | 74 | 76 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web red, iOS orange, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | grey: no checks wired yet |
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | grey: no checks wired yet |

**Plus question** (21 answers, 1 new; 5 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 7 |
| Recommended tree walks for a city trip | 5 |
| Seasonal alerts when trees are at their best | 4 |

**Fixed since 19 Nov: 6.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 24 Nov | iPhone | A tapped pin's card would not swipe away: it needed half the card's height of drag; now 56 or a light flick (Material 3), iOS and Android | a person | no |
| 24 Nov | Android | Sign in with Google took the browser's account with no chooser; prompt=select_account on iOS, Android and web | a person | yes |
| 24 Nov | iPhone | Tree page Age field cut a thousands separator as a clause break: about 1,000 years showed as about 1 on 24 trees (report 1000138); Androi... | a person | yes |
| 24 Nov | iPhone | The country picked in the app was never saved: the apps' upsert was refused for an empty display_name (fixed server-side by supabase/flag... | a person | yes |
| 24 Nov | iPhone | A tree sent from the app with only further photographs (main photo empty) was never read by sightings_inbox, so no lead existed and it sa... | a person | yes |
| 22 Nov | iPhone | Edit profile put the saved country back after picking another (the .task on the Form re-ran when the Country list popped) | a person | yes |

**New ambassadors yesterday: 7.** Tonya R. (Olympic National Park); Eryl T. (Ardkinglas); Katharyn J. (Houston); Ged R. (Boston); a reader (Rome); a reader (Glasgow); Jakob G. (Girona). Each got the mail and the badge automatically; 54 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (1; everything else handled and recorded, 77 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 1603 | your call | Asks what the ambassador role involves before saying yes, no age known yet; suggested answer in drafts/reply-reader-1603-2026-11-24.md |

Reader judge: 109 agent minutes yesterday, 1001 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-18 | 11-19 | 11-20 | 11-21 | 11-22 | 11-23 | 11-24 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 0 | 0 | 0 | 0 | 0 | 0 | 61 | **61** |
| New accounts | 62 | 39 | 31 | 41 | 67 | 42 | 74 | **356** |
| Saves | 57 | 28 | 31 | 53 | 60 | 89 | 125 | **443** |
| Android waitlist | 61 | 22 | 16 | 21 | 103 | 35 | 76 | **334** |
| App downloads | 351 | 153 | 127 | 130 | 492 | 165 | – | **1418** |
| App deletions | 10 | 7 | 3 | 9 | 15 | 7 | – | **51** |
| App phones | 624 | 484 | 420 | 421 | 756 | 406 | 772 | **3134** |
| Trees opened in the app | 1104 | 865 | 598 | 843 | 1468 | 704 | 1407 | **6989** |
| Trees collected | 21 | 42 | 14 | 24 | 38 | 17 | 14 | **170** |
| Trees sent | 14 | 30 | 13 | 25 | 34 | 35 | 20 | **171** |
| Pin moved | 5 | 4 | 3 | 11 | 8 | 3 | 8 | **42** |
| Written feedback | 36 | 8 | 4 | 5 | 12 | 3 | 6 | **74** |
| Report on a tree | 1 | 6 | 5 | 1 | 3 | 3 | 3 | **22** |
| Worth-it votes | 16 | 15 | 9 | 8 | 16 | 10 | 9 | **83** |
| Ambassador asks | 0 | 5 | 1 | 1 | 0 | 2 | 2 | **11** |
| Website photos | 3 | 1 | 2 | 1 | 4 | 1 | 0 | **12** |
| iPhone photos | 41 | 47 | 32 | 46 | 66 | 55 | 38 | **325** |
| Android photos | 0 | 26 | 1 | 5 | 6 | 4 | 1 | **43** |
| Tree notes | 15 | 6 | 3 | 8 | 5 | 6 | 6 | **49** |
| Photo likes | 0 | 0 | 0 | 0 | 0 | 3 | 5 | **8** |
| App Store reviews | 0 | 1 | 0 | 0 | 0 | 1 | 0 | **2** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (4 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-11-24 | A | Roverella | - | Roverella | - | hold | - |
| 2026-11-24 | B | The Cedar of Piazza Bra (2 photos) | Verona | Cedar of Lebanon (Cedrus liban | - | hold | - |
| 2026-11-24 | B | - | Verona | - | - | hold | - |
| 2026-11-22 | C | The Oldest Plane Tree in Europe | Τσαγκαράδα | - | 1300 cm | hold | - |
- From 3 readers: reader B 2, reader A 1, reader C 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-11-24)

- either let the strip show that file smaller or raise `SOFT_AT` a hair; one reader photo should not keep the light red.
- tick the trader declaration and Save, upload your ID, sign in to the Play Console app on an Android phone, verify the phone number once ID is approved.
- a reply to reader 1433** (Tsagarada, the snowy night photo)
- next build carries fix for AncientTrees+0x35fccc.
- the next build carries the fix for the "about 1" age on the tree page.
- dispatch Build and deploy once, or let the next knock do it, to confirm green.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 11-23 | D | Paavola's Oak | Lohja | a reader's photograph, published | [live](https://ancienttrees.app/lohja/paavolas-oak) |
| 11-23 | E |  | ? | a reader's photograph, published | not live yet |
| 11-23 | F |  | ? | a reader's photograph, published | not live yet |
| 11-23 | G |  | ? | a reader's photograph, published | not live yet |
| 11-23 | H |  | ? | a reader's photograph, published | not live yet |
| 11-23 | I |  | ? | a reader's photograph, published | not live yet |
| 11-23 | J | Kett's Oak | Hethersett | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hethersett/ketts-oak) |
| 11-23 | I |  | ? | a reader's photograph, published | not live yet |
| 11-23 | I |  | ? | a reader's photograph, published | not live yet |
| 11-23 | I |  | ? | a reader's photograph, published | not live yet |
| 11-23 | K |  | ? | a reader's photograph, published | not live yet |
| 11-23 | K |  | ? | a reader's photograph, published | not live yet |
| 11-23 | L |  | ? | a reader's photograph, published | not live yet |
| 11-23 | L |  | ? | a reader's photograph, published | not live yet |
| 11-23 | M | The Hackberry of the Parco degli Scipioni | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/hackberry-of-the-parco-degli-scipioni) |
| 11-23 | N | The Chiswick House Cedars | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/chiswick-house-cedars) |
| 11-23 | O | The Tree House Rain Tree of the Netravati Promenade | Mangaluru | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/mangaluru/tree-house-rain-tree-of-the-netravati-promenade) |
| 11-23 | P | The Moreton Bay Fig of Curtain Square | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/moreton-bay-fig-of-curtain-square) |
| 11-23 | M | The Hackberry of the Mura Latine | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/hackberry-of-the-mura-latine) |
| 11-23 | G | Tāne Mahuta | Waipoua Forest | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/waipoua-forest/tane-mahuta) |
| 11-23 | Q | The Plane of Largo Doutor Francisco Soveral | Setubal | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/setubal/plane-of-largo-doutor-francisco-soveral) |
| 11-23 | K | The Twisted Beech of Square des Arenes de Lutece | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/twisted-beech-of-square-des-arenes-de-lutece) |
| 11-23 | K | The Weeping Cedar of the Vallée-aux-Loups (Cèdre pleureur) | Chatenay-Malabry | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chatenay-malabry/weeping-cedar-of-the-vallee-aux-loups-cedre-pleureur) |
| 11-23 | K | The Bur Oak by the Cuvier Gate | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/bur-oak-by-the-cuvier-gate) |
| 11-23 | R | The Ginkgo of Đardin | Split | a reader's photograph, published | [live](https://ancienttrees.app/split/ginkgo-of-dardin) |
| 11-23 | S | The Tortworth Chestnut | Tortworth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tortworth/tortworth-chestnut) |
| 11-23 | S | The Tortworth Chestnut | Tortworth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tortworth/tortworth-chestnut) |
| 11-23 | R | Mastrinka, the Olive of Kaštel Štafilić | Kaštela | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kastela/mastrinka-the-olive-of-kastel-stafilic) |
| 11-23 | R | Mastrinka, the Olive of Kaštel Štafilić | Kaštela | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kastela/mastrinka-the-olive-of-kastel-stafilic) |
| 11-23 | T | The Minster Yard Beech | York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/york/minster-yard-beech) |
| 11-23 | T | The Minster London Plane | York | a reader's photograph, published | [live](https://ancienttrees.app/york/minster-london-plane) |
| 11-23 | K | The Tall Plane of the Jardin des Plantes | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/tall-plane-of-the-jardin-des-plantes) |
| 11-23 | K | The Large-leaved Lime of Rungis | Rungis | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rungis/large-leaved-lime-of-rungis) |
| 11-23 | K |  | ? | a reader's photograph, published | not live yet |
| 11-23 | K |  | ? | a reader's photograph, published | not live yet |
| 11-23 | U |  | ? | a reader's photograph, published | not live yet |
| 11-23 | V |  | ? | a reader's photograph, published | not live yet |
| 11-23 | W | The Golden Ginkgo of Greenwich | London | a reader's photograph, published | [live](https://ancienttrees.app/london/golden-ginkgo-of-greenwich) |
| 11-23 | X | Tight Grove, University of New Mexico | Albuquerque | a reader's photograph, published | [live](https://ancienttrees.app/albuquerque/tight-grove-university-of-new-mexico) |
| 11-23 | Y |  | ? | a reader's photograph, published | not live yet |
| 11-23 | Y |  | ? | a reader's photograph, published | not live yet |
| 11-23 | Y |  | ? | a reader's photograph, published | not live yet |
| 11-23 | Y |  | ? | a reader's photograph, published | not live yet |
| 11-23 | Y |  | ? | a reader's photograph, published | not live yet |
| 11-23 | Y |  | ? | a reader's photograph, published | not live yet |
| 11-23 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-23 | A1 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | B1 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | C1 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | D1 | The Oak of Clingoe Hill | Colchester | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/colchester/oak-of-clingoe-hill) |
| 11-23 | Y | The Many-Stemmed Beech of East Hampton | East Hampton | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/east-hampton/many-stemmed-beech-of-east-hampton) |
| 11-23 | E1 | The Laurel Hill Cutleaf Linden | Philadelphia | a reader's photograph, published | [live](https://ancienttrees.app/philadelphia/laurel-hill-cutleaf-linden) |
| 11-23 | E1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | F1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | G1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | H1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | C1 | Travilah Oak | Washington DC | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/washington-dc/travilah-oak) |
| 11-24 | D1 | The Cedar near Clingoe Hill | Colchester | a reader's photograph, published | [live](https://ancienttrees.app/colchester/cedar-near-clingoe-hill) |
| 11-24 | D1 | The Cedar near Clingoe Hill | Colchester | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/colchester/cedar-near-clingoe-hill) |
| 11-24 | I1 | The Plane of Agia Paraskevi | Tsagarada | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tsagarada/plane-of-agia-paraskevi) |
| 11-24 | I1 | The Plane of Agia Paraskevi | Tsagarada | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tsagarada/plane-of-agia-paraskevi) |
| 11-24 | J1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | K1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | M | The Cedar of Celimontana | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/cedar-of-celimontana) |
| 11-24 | L1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | M1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | N1 | The Pohutukawa of Campo Santana | Lisbon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lisbon/pohutukawa-of-campo-santana) |
| 11-24 | O1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | P1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | Q1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | B | The Ginkgo of Piazza Indipendenza | Verona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/verona/ginkgo-of-piazza-indipendenza) |
| 11-24 | B | The Ginkgo of Piazza Indipendenza | Verona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/verona/ginkgo-of-piazza-indipendenza) |
| 11-24 | R1 | The Silver-Limbed Oak of Tranekær | Tranekær | a reader's photograph, published | [live](https://ancienttrees.app/tranekaer/silver-limbed-oak-of-tranekaer) |
| 11-24 | S1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | T1 | The Vondelpark Poplar | Amsterdam | a reader's photograph, published | [live](https://ancienttrees.app/amsterdam/vondelpark-poplar) |
| 11-24 | U1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | V1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | V1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | W1 | The Ficus of Piazza Marina | Palermo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/palermo/ficus-of-piazza-marina) |
| 11-24 | X1 | The Olive Tree of Azoria (Kavousi) | Crete | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/crete/olive-tree-of-azoria-kavousi) |
| 11-24 | L1 | The Silk Mulberry of Ca' di David | Verona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/verona/silk-mulberry-of-ca-di-david) |
| 11-24 | Y1 | Kirkstall Abbey ginkgo | Leeds | a reader's photograph, published | [live](https://ancienttrees.app/leeds/kirkstall-abbey-ginkgo) |
| 11-24 | T1 | The Vondelpark Poplar | Amsterdam | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/amsterdam/vondelpark-poplar) |
| 11-24 | Z1 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | A2 | El Árbol del Tule | Santa María del Tule | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/santa-maria-del-tule/el-arbol-del-tule) |
| 11-24 | B2 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | C2 | The Carolyn Black Tupelo | Madison | a reader's photograph, published | [live](https://ancienttrees.app/madison/carolyn-black-tupelo) |
| 11-25 | D2 | The Three Hundred Year Pine | Tokyo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tokyo/three-hundred-year-pine) |
| 11-25 | C2 | The Carolyn Black Tupelo | Madison | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madison/carolyn-black-tupelo) |
| 11-23 | E2 | The Ginkgo of Đardin | Split | a reader's correction changed the page | - |
| 11-23 | E1 | The Laurel Hill Cutleaf Linden | Philadelphia | a reader's correction changed the page | - |
| 11-24 | M1 | Zelkova serrata of Kanayama | Ota, Japan | a reader's tree changed the page | - |
- From 55 readers: reader K 9, reader Y 7, reader I 4, reader D1 3, reader E1 3, reader M 3, reader R 3, reader B 2, reader C1 2, reader C2 2, reader G 2, reader I1 2, reader L 2, reader L1 2, reader M1 2, reader S 2, reader T 2, reader T1 2, reader V1 2, reader A1 1, reader A2 1, reader B1 1, reader B2 1, reader D 1, reader D2 1, reader E 1, reader E2 1, reader F 1, reader F1 1, reader G1 1, reader H 1, reader H1 1, reader J 1, reader J1 1, reader K1 1, reader N 1, reader N1 1, reader O 1, reader O1 1, reader P 1, reader P1 1, reader Q 1, reader Q1 1, reader R1 1, reader S1 1, reader U 1, reader U1 1, reader V 1, reader W 1, reader W1 1, reader X 1, reader X1 1, reader Y1 1, reader Z 1, reader Z1 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-11-25 | The Carolyn Black Tupelo | Madison | - | reject | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | The Silk Mulberry of Ca' di David | Verona | - | hold | - |
| 2026-11-24 | The Ficus of Piazza Marina | Palermo | - | hold | - |
| 2026-11-22 | a tree we do not map | Brussels | - | hold | - |
| 2026-11-20 | Tyler Arboretum Giant Sequoia | Media | - | lead | - |
| 2026-11-19 | The Ivy Elm of Park Oliwski | Gdansk | - | hold | - |
| 2026-11-19 | A tree I found | - | - | hold | - |
| 2026-11-19 | The Amur Cork Trees and Crimean Linden | Vilnius | - | hold | - |
| 2026-11-18 | The Remnant River Red Gum of Edinburgh | Melbourne | - | lead | - |
| 2026-11-18 | The Remnant River Red Gum of Edinburgh | Melbourne | - | hold | - |
| 2026-11-18 | The Remnant River Red Gum of Edinburgh | Melbourne | - | lead | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** roma (7 times), rome (7 times), ita (5 times), milano (4 times), berlin (3 times), genova (3 times), ital (3 times), mil (3 times), mila (3 times), perugia (3 times), pisa (3 times), turin (3 times), vero (3 times), bologna (2 times), cag (2 times), italy (2 times), kobe (2 times), lampedusa (2 times), londra (2 times), mi (2 times).

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 1 | crash | 1.0.4 (41) | AncientTrees+0x35fccc | 1 | 2026-11-20 | fixed in build 42, waiting for release |
| 1 | hang | 1.0.4 (41) | AncientTrees+0x376463 | 1 | 2026-11-21 | none |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-15 | 210 | 363 | 57.9% | 8.2 |
| 11-16 | 116 | 204 | 56.9% | 6.6 |
| 11-17 | 59 | 132 | 44.7% | 15.0 |
| 11-18 | 33 | 67 | 49.3% | 17.8 |
| 11-19 | 19 | 60 | 31.7% | 32.5 |
| 11-20 | 20 | 66 | 30.3% | 22.9 |
| 11-21 | 15 | 47 | 31.9% | 15.7 |
| 11-22 | 204 | 351 | 58.1% | 5.2 |
| 11-23 | 31 | 82 | 37.8% | 12.0 |
| 11-24 *partial* | 176 | 256 | 68.8% | 4.7 |
| **window** | **883** | **1628** | **54.2%** | |
- Top queries (10d): ancient trees app (i869, p1); ancient tree app (i8, p2); ancient trees (i16, p27); ancient tree (i20, p18); hidde burgmans (i3, p2)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-17 | 170 | 6 | 3.5% |
| 11-18 | 177 | 9 | 5.1% |
| 11-19 | 226 | 8 | 3.5% |
| 11-20 | 222 | 13 | 5.9% |
| 11-21 | 242 | 3 | 1.2% |
| 11-22 | 349 | 13 | 3.7% |
| 11-23 | 257 | 11 | 4.3% |
| **7 days** | **1643** | **63** | **3.8%** |
- Week before: 994 impressions, 59 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3); ancient trees app (c2/i8, p5); who planted the western red cedar tree in blarney ireland (c2/i8, p2)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 11-24T06:27 | 3.5 | 0 | 4 | 0 | Colchester, Tsagarada |
| 11-24T08:42 | 5.3 | 1 | 7 | 0 | London +1 |
| 11-24T10:01 | 3.3 | 0 | 5 | 0 | London |
| 11-24T11:55 | 4.2 | 0 | 3 | 0 | - |
| 11-24T12:57 | 4.7 | 0 | 7 | 1 | Lisbon |
| 11-24T18:47 | 4.0 | 0 | 3 | 1 | - |
| 11-24T20:43 | 2.0 | 1 | 5 | 0 | Mirano +1 |
| 11-24T22:47 | 3.6 | 0 | 4 | 0 | - |
| 11-25T00:51 | 3.3 | 0 | 4 | 0 | - |
| **9 runs** | **34** | **2** | **42** | | |

- 7 of 9 produced no trees; 1 to 1 commands refused per run; last build that went live: 0h ago.

**What they made**

- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Reader judge: the Madison tupelo now leads in its autumn red
- Reader judge: a reader's photograph leads the Hamarikyu pine in Tokyo
- Night window 00:51: checked, shipped nothing; iOS red was runner capacity
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Readers told their tree or photograph is live, after the deploy
- reader judge: a tall golden larch south of Toblach, a first photograph for the Madison tupelo
- Log: second night attempt, checks only; iOS red answered as runner capacity
- Log: night window 2026-11-24, checks only
- Photographs readers sent, queued for a look; vouched ones live

**Reader photographs in a strip, live first, not yet looked at** (1)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 11-23 | The Tree House Rain Tree of the Netravati Promenade | Mangaluru | `sightings_publish.py --unstrip 1bd94bb4-b914-4baf-861c-c17b843afede` |

Machine: 12 chain attempts yesterday, 10 got real work time (~96 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c870/i1315); /explore (c4/i23); /app (c2/i27); /contribute (c1/i18); /it (c1/i12)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'hidde burgmans' (i3, p2)
    - 'android' (i3, p1)
    - 'ancienttrees' (i1, p3)
    - 'android au' (i1, p1)
    - 'download' (i1, p1)
    - 'এই অ্যাপের লিংক দাও' (i1, p2)
    - 'angeloak' (i1, p99)
    - 'chêne guillotin' (i1, p66)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 231 | 3 | 15 | 0.06 | 0 |
| Not yet rich | 456 | 13 | 21 | 0.05 | 0 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| monterey | 0 | 22 | 0.0% | 74.6 | 0.4% | lone cypress (i8, p84) |
| london | 0 | 15 | 0.0% | 68.4 | 0.4% | flats to rent clerkenwell (i3, p89) |
| tenerife | 0 | 12 | 0.0% | 86.8 | 0.4% | drago tree tenerife (i2, p96) |
| malaga | 0 | 10 | 0.0% | 91.8 | 0.4% | árboles históricos de málaga (i10, p92) |
| sponsor | 0 | 10 | 0.0% | 2.8 | 11.8% | - |

- Plus 255 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 40 people in 7 days, 8 of them got in afterwards.

## 2026-11-23 (previous UTC day)

**Today: 35 android waitlist signups arrived yesterday (2198 total); 35 tree submissions and an ambassador request for Bergamo and an ambassador request for Mexico City and 3 feedback reports arrived yesterday (638 submissions of every kind in all); 42 accounts were opened yesterday (1018 accounts in all).**

**North star: 333 people have uploaded a tree or photo of their own (+162 this week); 52 of them did it on more than one day (+40).**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | - | - |
| ... of which from search | every search engine | - | - |
| ... from Google | Google's recovery | - | - |
| ... from Bing | Bing | - | - |
| Website visitors who came back | people who stay | - | - |
| App downloads (first-time) | people | 3553 | 3907 |
| New accounts | people | 382 | 574 |
| Phones back within 30 days | people who stay | 8 of 15 | 4 of 15 |
| Trees saved to Want to go | intent | 357 | 327 |
| Trees collected | goal 1: stood at a tree | 399 | 193 |
| Readers' contributions | data: trees, photos, corrections | 554 | 378 |
| Worth-it votes | one tap, not a contribution | 94 | 106 |
| Shares (app and web) | word of mouth, since 10-30 | 262 | 163 |
| Visits from a shared link | what sharing brings | 87 | 61 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web orange, iOS orange, Android grey, Backup red. Backup: Hidde's one-time setup in BACKUP_RESTORE.md.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | orange: 1 compliance point(s) wait for Hidde (data/compliance.json); 2 compliance fix(es) open | grey: no checks wired yet |
| Live | orange: 1 new error type(s), first "null" in promise | green | grey: no checks wired yet |

**Plus question** (20 answers, 0 new; 5 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 8 |
| Download offline maps | 7 |
| Something else | 7 |
| Recommended tree walks for a city trip | 5 |
| Seasonal alerts when trees are at their best | 4 |

**Fixed since 19 Nov: 4.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 24 Nov | iPhone | The country picked in the app was never saved: the apps' upsert was refused for an empty display_name (fixed server-side by supabase/flag... | a person | yes |
| 24 Nov | iPhone | A tree sent from the app with only further photographs (main photo empty) was never read by sightings_inbox, so no lead existed and it sa... | a person | yes |
| 22 Nov | iPhone | Edit profile put the saved country back after picking another (the .task on the Form re-ran when the Country list popped) | a person | yes |
| 22 Nov | Web | Explore map search: only the typed text took a click and the browser's blue clear cross sat halfway the pill (.panel-head .ex-search was... | a person | yes |

**New ambassadors yesterday: 3.** a reader (Dresden); Nunzio F. (Bergamo); Manuel G. (Mexico City). Each got the mail and the badge automatically; 49 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (1; everything else handled and recorded, 75 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 1491 | your call | App country still does not stay after a restart, in reply to our mail of 13:35, after today's server fix; the open BUG row ESC-2026-11-22 (country never saved) covers it. Needs a session to check this account's profile row and their phone and build |

Reader judge: 118 agent minutes yesterday, 1099 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 11-17 | 11-18 | 11-19 | 11-20 | 11-21 | 11-22 | 11-23 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New accounts | 100 | 62 | 39 | 31 | 41 | 67 | 42 | **382** |
| Saves | 38 | 58 | 28 | 31 | 53 | 60 | 89 | **357** |
| Android waitlist | 158 | 61 | 22 | 16 | 21 | 103 | 35 | **416** |
| App downloads | 712 | 351 | 153 | 127 | 130 | 492 | – | **1965** |
| App deletions | 14 | 10 | 7 | 3 | 9 | 15 | 7 | **65** |
| App phones | 950 | 624 | 483 | 420 | 420 | 756 | 406 | **3151** |
| Trees opened in the app | 1850 | 1104 | 865 | 598 | 843 | 1468 | 704 | **7432** |
| Trees collected | 30 | 21 | 42 | 14 | 24 | 38 | 17 | **186** |
| Trees sent | 37 | 14 | 30 | 13 | 25 | 34 | 35 | **188** |
| Feedback | 15 | 42 | 18 | 12 | 17 | 23 | 9 | **136** |
| Worth-it votes | 20 | 16 | 15 | 9 | 8 | 16 | 10 | **94** |
| Ambassador asks | 2 | 0 | 5 | 1 | 1 | 0 | 2 | **11** |
| Website photos | 6 | 3 | 1 | 2 | 1 | 4 | 1 | **18** |
| iPhone photos | 74 | 41 | 47 | 32 | 46 | 66 | 56 | **362** |
| Android photos | 0 | 0 | 26 | 1 | 5 | 6 | 4 | **42** |
| Tree notes | 11 | 15 | 6 | 3 | 8 | 5 | 6 | **54** |
| App Store reviews | 1 | 0 | 1 | 0 | 0 | 0 | 0 | **2** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Feedback by kind** (the Feedback row above, split; their words are in the readers-in-full block)

| Kind | 11-23 | **7 days** |
|---|---:|---:|
| Pin moved | 3 | **41** |
| Written feedback | 3 | **74** |
| Report on a tree | 3 | **26** |

**Trees readers sent, for you to inspect** (34 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-11-24 | A | Travilah Oak (5 photos) | Washington DC | White Oak (Quercus alba) | - | hold | - |
| 2026-11-23 | B | Palmeira leque near Florianópolis | - | Palmeira leque | - | hold | - |
| 2026-11-23 | C | St. Wolfgang's Oak (Wolfgangseiche) | Thalmassing | Pedunculate Oak (Quercus robur | - | hold | - |
| 2026-11-23 | D | A tree near Copenhagen | - | - | - | hold | - |
| 2026-11-23 | D | European Beech near Copenhagen | - | European Beech | 200 cm | hold | - |
| 2026-11-23 | D | A tree in Copenhagen | - | - | - | hold | - |
| 2026-11-23 | D | A tree near Jægerspris Nordskov | - | - | - | hold | - |
| 2026-11-23 | E | The Cypress of Kolombatović | Split | Mediterranean Cypress (Cupress | - | hold | - |
| 2026-11-23 | C | The Ginkgo of Varese | Varese | Ginkgo (Ginkgo biloba) | - | hold | - |
| 2026-11-23 | E | The Cypress of Šimun Tudor, Marjan | Split | Mediterranean Cypress (Cupress | - | hold | - |
| 2026-11-23 | F | The White Oak on Grubb Road | Willistown | White Oak (Quercus alba) | - | hold | - |
| 2026-11-23 | G | Hophornbeam | - | Hophornbeam (Ostrya sp.) | - | hold | - |
| 2026-11-22 | B | The Fig of the Hanging Roots in Coqueiros | Florianópolis | Fig (Ficus sp.) | - | hold | - |
| 2026-11-22 | H | The Fern-leaved Beech | Munich | Fern-leaved Beech (Fagus sylva | - | hold | - |
| 2026-11-22 | I | The Oldest Plane Tree in Europe | Τσαγκαράδα | - | 1300 cm | hold | - |
| 2026-11-22 | ? | 57F46EDF-95E2-4A21-935F-5B12D0B23E94 | Como | - | - | lead | - |
| 2026-11-22 | J | A tree near Trento | - | - | - | hold | - |
| 2026-11-22 | K | The Great Beech of the Solbosch Woods | Brussels | European Beech (Fagus sylvatic | - | hold | - |
| 2026-11-22 | K | - | Brussels | - | - | hold | - |
| 2026-11-22 | L | The Linden of Linn | Zurich | Large-leaved Lime (Tilia platy | - | hold | - |
| 2026-11-22 | M | The Redford Wood Redwood | Edinburgh | Giant Sequoia (Sequoiadendron  | - | hold | - |
| 2026-11-22 | N | Unknown Tree | Andaman Island | - | - | hold | - |
| 2026-11-22 | ? | The Banyan by the Arcades | Delhi | Indian Banyan (Ficus benghalen | - | hold | - |
| 2026-11-22 | ? | The Peepal on the Plinth | Delhi | Bodhi Tree (Ficus religiosa) | - | hold | - |
| 2026-11-22 | O | A tree in Bad Homburg | - | - | - | hold | - |
| 2026-11-22 | B | Figueira de duas pernas | - | Fig | - | hold | - |
| 2026-11-22 | ? | C9139A4E-9E9A-4065-8DD9-865527B71C83 | - | - | - | hold | - |
| 2026-11-22 | ? | AFBEEDB0-236E-42CC-814B-B8AA7AB6FABB | Delhi | - | - | hold | - |
| 2026-11-22 | P | The Alois-Drasche-Park Beech | Vienna | European Beech (Fagus sylvatic | - | hold | - |
| 2026-11-22 | Q | The Great Pine of Romanya | Girona | Stone Pine (Pinus pinea) | - | hold | - |
| 2026-11-22 | R | Boab Prison Tree | Derby | Boab (Adansonia gregorii) | - | hold | - |
| 2026-11-22 | ? | Spirit Tree ancient cottonwood tree | Patagonia | - | 600 cm | lead | - |
| 2026-11-22 | S | A tree I found | - | - | - | hold | - |
| 2026-11-21 | ? | FBA415E7-7E56-4859-BBFA-88CA09A74FD6 | - | - | - | hold | - |
- From 19 readers: reader D 4, reader B 3, reader C 2, reader E 2, reader K 2, reader A 1, reader F 1, reader G 1, reader H 1, reader I 1, reader J 1, reader L 1, reader M 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader R 1, reader S 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-11-23)

- 229 email addresses ready to mail (archive 0, nature 9, guide 4, press 122, source 58, council 16, society 7, tourism 5, other 5, garden 3); **the night run found no new contacts in two days**
- dispatch Build and deploy once, or let the next knock do it, to confirm green.
- their words were "I didn't realize adding my photo to my trees would post it on the page".
- none.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 11-22 | T | The Weeping Beech of Magistratsparken | Malmö | a reader's photograph, published | [live](https://ancienttrees.app/malmo/weeping-beech-of-magistratsparken) |
| 11-22 | U | The Witch Tree of Fanal | Madeira | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madeira/witch-tree-of-fanal) |
| 11-22 | V | The Gennett Poplar | Chattahoochee National Forest | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chattahoochee-national-forest/gennett-poplar) |
| 11-22 | W |  | ? | a reader's photograph, published | not live yet |
| 11-22 | X | Pando | Fish Lake, Utah | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fish-lake-utah/pando) |
| 11-22 | Y |  | ? | a reader's photograph, published | not live yet |
| 11-22 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-22 | A1 | The Lime of the Noordeind | Emmen | a reader's photograph, published | [live](https://ancienttrees.app/emmen/lime-of-the-noordeind) |
| 11-22 | A1 | The Plane of the Bonifatius Park | Emmen | a reader's photograph, published | [live](https://ancienttrees.app/emmen/plane-of-the-bonifatius-park) |
| 11-22 | A1 | The Plane by Restaurant Urbana | Zwolle | a reader's photograph, published | [live](https://ancienttrees.app/zwolle/plane-by-restaurant-urbana) |
| 11-22 | A1 | The Copper Beech of Nieuw-Schoonebeek | Emmen | a reader's photograph, published | [live](https://ancienttrees.app/emmen/copper-beech-of-nieuw-schoonebeek) |
| 11-22 | A1 | The Oak at the Long Grave | Emmen | a reader's photograph, published | [live](https://ancienttrees.app/emmen/oak-at-the-long-grave) |
| 11-22 | A1 | Huis de Paddestoel's Swamp Cypress | Zwolle | a reader's photograph, published | [live](https://ancienttrees.app/zwolle/huis-de-paddestoels-swamp-cypress) |
| 11-22 | A1 | The Weeping Beech of Park Boschwijk | Zwolle | a reader's photograph, published | [live](https://ancienttrees.app/zwolle/weeping-beech-of-park-boschwijk) |
| 11-22 | A1 | The Beech of the Boschwijk Avenue | Zwolle | a reader's photograph, published | [live](https://ancienttrees.app/zwolle/beech-of-the-boschwijk-avenue) |
| 11-22 | A1 | The Oak in Hunebed D42 | Emmen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/emmen/oak-in-hunebed-d42) |
| 11-22 | Z |  | ? | a reader's photograph, published | not live yet |
| 11-22 | B1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | B1 | The Llangernyw Yew | Llangernyw | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/llangernyw/llangernyw-yew) |
| 11-22 | C1 | The Monterey Cypress at Bishops Knoll | Bristol | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bristol/monterey-cypress-at-bishops-knoll) |
| 11-22 | D1 | Thorvaldsen's Robinia | Copenhagen | a reader's photograph, published | [live](https://ancienttrees.app/copenhagen/thorvaldsens-robinia) |
| 11-22 | D1 | The Mulberry of Proviantgarden | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/mulberry-of-proviantgarden) |
| 11-22 | E1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | F1 | The Copper Beech of Sint-Willibrorduskerk | Antwerp | a reader's photograph, published | [live](https://ancienttrees.app/antwerp/copper-beech-of-sint-willibrorduskerk) |
| 11-22 | H | The Fern-leaved Beech | Munich | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/munich/fern-leaved-beech) |
| 11-22 | G1 | The Leidsebosje Planes | Amsterdam | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/amsterdam/leidsebosje-planes) |
| 11-22 | H1 | The Plane of Dr. Karl Lueger-Platz | Vienna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/vienna/plane-of-dr-karl-lueger-platz) |
| 11-22 | H1 | The Pagoda Tree of the Stadtpark | Vienna | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/vienna/pagoda-tree-of-the-stadtpark) |
| 11-22 | I1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | J1 | Vernon Oak | Sheffield | a reader's photograph, published | [live](https://ancienttrees.app/sheffield/vernon-oak) |
| 11-22 | K1 | The Hundred-Horse Chestnut | Sant'Alfio | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/santalfio/hundred-horse-chestnut) |
| 11-22 | K1 | The Hundred-Horse Chestnut | Sant'Alfio | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/santalfio/hundred-horse-chestnut) |
| 11-22 | L1 | The Witch Tree of Fanal | Madeira | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madeira/witch-tree-of-fanal) |
| 11-22 | M1 | The Cedar of Lebanon in Victoria Square | Bristol | a reader's photograph, published | [live](https://ancienttrees.app/bristol/cedar-of-lebanon-in-victoria-square) |
| 11-22 | N1 | Moreton Bay Figs of Donnafugata Castle Park | Ragusa | a reader's photograph, published | [live](https://ancienttrees.app/ragusa/moreton-bay-figs-of-donnafugata-castle-park) |
| 11-22 | L1 | The Witch Tree of Fanal | Madeira | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madeira/witch-tree-of-fanal) |
| 11-22 | N1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | O1 | The Old Mulberry of Taranta | Cassano d'Adda | a reader's photograph, published | [live](https://ancienttrees.app/cassano-dadda/old-mulberry-of-taranta) |
| 11-22 | P1 | The Thousand-Year Oak of Barmstedt | Barmstedt | a reader's photograph, published | [live](https://ancienttrees.app/barmstedt/thousand-year-oak-of-barmstedt) |
| 11-22 | Q1 | The Weeping Willow of Via Dante Alighieri | Bagnolo San Vito | a reader's photograph, published | [live](https://ancienttrees.app/bagnolo-san-vito/weeping-willow-of-via-dante-alighieri) |
| 11-22 | R1 | The Evelyn Mulberry | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/evelyn-mulberry) |
| 11-22 | S1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | S1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | B |  | ? | a reader's photograph, published | not live yet |
| 11-22 | B |  | ? | a reader's photograph, published | not live yet |
| 11-22 | O |  | ? | a reader's photograph, published | not live yet |
| 11-22 | T1 | The Fig of the Glorieta de Goya | Seville | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/seville/fig-of-the-glorieta-de-goya) |
| 11-22 | L | The Linden of Linn | Zurich | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/zurich/linden-of-linn) |
| 11-22 | U1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | B | The Plaque Tree on the Shore of Ribeirão da Ilha | Florianópolis | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/florianopolis/plaque-tree-on-the-shore-of-ribeirao-da-ilha) |
| 11-22 | B | The Fig of the Hanging Roots in Coqueiros | Florianópolis | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/florianopolis/fig-of-the-hanging-roots-in-coqueiros) |
| 11-22 | P | The Alois-Drasche-Park Beech | Vienna | a reader's photograph, published | [live](https://ancienttrees.app/vienna/alois-drasche-park-beech) |
| 11-22 | A1 | The Coronation Lime of the Spanderslaan | Hilversum | a reader's photograph, published | [live](https://ancienttrees.app/hilversum/coronation-lime-of-the-spanderslaan) |
| 11-22 | A1 | The Bernhard Chestnut of the Hilvertsweg | Hilversum | a reader's photograph, published | [live](https://ancienttrees.app/hilversum/bernhard-chestnut-of-the-hilvertsweg) |
| 11-22 | A1 | The Juliana Lime of the Hilvertsweg | Hilversum | a reader's photograph, published | [live](https://ancienttrees.app/hilversum/juliana-lime-of-the-hilvertsweg) |
| 11-22 | R | Boab Prison Tree | Derby | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/derby/boab-prison-tree) |
| 11-22 | V1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | W1 | The Argyle Street Ash | Glasgow | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/glasgow/argyle-street-ash) |
| 11-22 | V1 | The Cedar of Jussieu | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/cedar-of-jussieu) |
| 11-22 | X1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | V1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | Y1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | Z1 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | A2 |  | ? | a reader's photograph, published | not live yet |
| 11-22 | B2 | The Lehmann Plane of Planten un Blomen | Hamburg | a reader's photograph, published | [live](https://ancienttrees.app/hamburg/lehmann-plane-of-planten-un-blomen) |
| 11-22 | ? | The Japanese Pagoda Tree of Alsterufer | Hamburg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hamburg/japanese-pagoda-tree-of-alsterufer) |
| 11-22 | C2 | The Bur Oak by the Cuvier Gate | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/bur-oak-by-the-cuvier-gate) |
| 11-22 | F |  | ? | a reader's photograph, published | not live yet |
| 11-23 | D2 | Paavola's Oak | Lohja | a reader's photograph, published | [live](https://ancienttrees.app/lohja/paavolas-oak) |
| 11-23 | W |  | ? | a reader's photograph, published | not live yet |
| 11-23 | E2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | Y |  | ? | a reader's photograph, published | not live yet |
| 11-23 | F2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | D |  | ? | a reader's photograph, published | not live yet |
| 11-23 | G2 | Kett's Oak | Hethersett | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hethersett/ketts-oak) |
| 11-23 | D |  | ? | a reader's photograph, published | not live yet |
| 11-23 | D |  | ? | a reader's photograph, published | not live yet |
| 11-23 | D |  | ? | a reader's photograph, published | not live yet |
| 11-23 | C2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | C2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | C |  | ? | a reader's photograph, published | not live yet |
| 11-23 | C |  | ? | a reader's photograph, published | not live yet |
| 11-23 | H2 | The Hackberry of the Parco degli Scipioni | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/hackberry-of-the-parco-degli-scipioni) |
| 11-23 | I2 | The Chiswick House Cedars | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/chiswick-house-cedars) |
| 11-23 | J2 | The Tree House Rain Tree of the Netravati Promenade | Mangaluru | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/mangaluru/tree-house-rain-tree-of-the-netravati-promenade) |
| 11-23 | K2 | The Moreton Bay Fig of Curtain Square | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/moreton-bay-fig-of-curtain-square) |
| 11-23 | H2 | The Hackberry of the Mura Latine | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/hackberry-of-the-mura-latine) |
| 11-23 | Y | Tāne Mahuta | Waipoua Forest | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/waipoua-forest/tane-mahuta) |
| 11-23 | L2 | The Plane of Largo Doutor Francisco Soveral | Setubal | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/setubal/plane-of-largo-doutor-francisco-soveral) |
| 11-23 | C2 | The Twisted Beech of Square des Arenes de Lutece | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/twisted-beech-of-square-des-arenes-de-lutece) |
| 11-23 | C2 | The Weeping Cedar of the Vallée-aux-Loups (Cèdre pleureur) | Chatenay-Malabry | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chatenay-malabry/weeping-cedar-of-the-vallee-aux-loups-cedre-pleureur) |
| 11-23 | C2 | The Bur Oak by the Cuvier Gate | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/bur-oak-by-the-cuvier-gate) |
| 11-23 | E | The Ginkgo of Đardin | Split | a reader's photograph, published | [live](https://ancienttrees.app/split/ginkgo-of-dardin) |
| 11-23 | M2 | The Tortworth Chestnut | Tortworth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tortworth/tortworth-chestnut) |
| 11-23 | M2 | The Tortworth Chestnut | Tortworth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tortworth/tortworth-chestnut) |
| 11-23 | E | Mastrinka, the Olive of Kaštel Štafilić | Kaštela | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kastela/mastrinka-the-olive-of-kastel-stafilic) |
| 11-23 | E | Mastrinka, the Olive of Kaštel Štafilić | Kaštela | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kastela/mastrinka-the-olive-of-kastel-stafilic) |
| 11-23 | N2 | The Minster Yard Beech | York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/york/minster-yard-beech) |
| 11-23 | N2 | The Minster London Plane | York | a reader's photograph, published | [live](https://ancienttrees.app/york/minster-london-plane) |
| 11-23 | C2 | The Tall Plane of the Jardin des Plantes | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/tall-plane-of-the-jardin-des-plantes) |
| 11-23 | C2 | The Large-leaved Lime of Rungis | Rungis | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rungis/large-leaved-lime-of-rungis) |
| 11-23 | C2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | C2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | O2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | P2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | Q2 | The Golden Ginkgo of Greenwich | London | a reader's photograph, published | [live](https://ancienttrees.app/london/golden-ginkgo-of-greenwich) |
| 11-23 | R2 | Tight Grove, University of New Mexico | Albuquerque | a reader's photograph, published | [live](https://ancienttrees.app/albuquerque/tight-grove-university-of-new-mexico) |
| 11-23 | S2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | S2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | S2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | S2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | S2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | S2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | T2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | U2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | V2 |  | ? | a reader's photograph, published | not live yet |
| 11-23 | A |  | ? | a reader's photograph, published | not live yet |
| 11-23 | W2 | The Oak of Clingoe Hill | Colchester | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/colchester/oak-of-clingoe-hill) |
| 11-23 | S2 | The Many-Stemmed Beech of East Hampton | East Hampton | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/east-hampton/many-stemmed-beech-of-east-hampton) |
| 11-23 | F | The Laurel Hill Cutleaf Linden | Philadelphia | a reader's photograph, published | [live](https://ancienttrees.app/philadelphia/laurel-hill-cutleaf-linden) |
| 11-23 | F |  | ? | a reader's photograph, published | not live yet |
| 11-24 | X2 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | Y2 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | Z2 |  | ? | a reader's photograph, published | not live yet |
| 11-24 | A | Travilah Oak | Washington DC | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/washington-dc/travilah-oak) |
| 11-24 | W2 | The Cedar near Clingoe Hill | Colchester | a reader's photograph, published | [live](https://ancienttrees.app/colchester/cedar-near-clingoe-hill) |
| 11-24 | W2 | The Cedar near Clingoe Hill | Colchester | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/colchester/cedar-near-clingoe-hill) |
| 11-22 | A3 | The Old Jarrah Tree | Perth | a reader's correction changed the page | - |
| 11-22 | B | Fig | - | a reader's correction changed the page | - |
| 11-22 | Z1 | The cedar of Himalaya | Verona | a reader's tree changed the page | - |
| 11-23 | B3 | The Ginkgo of Đardin | Split | a reader's correction changed the page | - |
| 11-23 | F | The Laurel Hill Cutleaf Linden | Philadelphia | a reader's correction changed the page | - |
- From 72 readers: reader A1 12, reader C2 10, reader S2 7, reader B 5, reader D 4, reader F 4, reader E 3, reader V1 3, reader W2 3, reader Y 3, reader A 2, reader B1 2, reader C 2, reader D1 2, reader H1 2, reader H2 2, reader K1 2, reader L1 2, reader M2 2, reader N1 2, reader N2 2, reader S1 2, reader W 2, reader Z 2, reader Z1 2, reader A2 1, reader A3 1, reader B2 1, reader B3 1, reader C1 1, reader D2 1, reader E1 1, reader E2 1, reader F1 1, reader F2 1, reader G1 1, reader G2 1, reader H 1, reader I1 1, reader I2 1, reader J1 1, reader J2 1, reader K2 1, reader L 1, reader L2 1, reader M1 1, reader O 1, reader O1 1, reader O2 1, reader P 1, reader P1 1, reader P2 1, reader Q1 1, reader Q2 1, reader R 1, reader R1 1, reader R2 1, reader T 1, reader T1 1, reader T2 1, reader U 1, reader U1 1, reader U2 1, reader V 1, reader V2 1, reader W1 1, reader X 1, reader X1 1, reader X2 1, reader Y1 1, reader Y2 1, reader Z2 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-24 | Travilah Oak | Washington DC | - | hold | - |
| 2026-11-20 | Tyler Arboretum Giant Sequoia | Media | - | lead | - |
| 2026-11-19 | The Ivy Elm of Park Oliwski | Gdansk | - | hold | - |
| 2026-11-19 | A tree I found | - | - | hold | - |
| 2026-11-19 | The Amur Cork Trees and Crimean Linden | Vilnius | - | hold | - |
| 2026-11-18 | The Remnant River Red Gum of Edinburgh | Melbourne | - | lead | - |
| 2026-11-18 | The Remnant River Red Gum of Edinburgh | Melbourne | - | hold | - |
| 2026-11-18 | The Remnant River Red Gum of Edinburgh | Melbourne | - | lead | - |
| 2026-11-18 | A tree I found | - | - | hold | - |
| 2026-11-18 | The Remnant River Red Gum of Edinburgh | Melbourne | - | hold | - |
| 2026-11-18 | The Southern Mahogany of Edinburgh Gar | Melbourne | - | hold | - |
| 2026-11-18 | The Casuarina of the Cascada | Barcelona | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** london (11 times), aarhus (4 times), cop (4 times), copen (4 times), frankfurt (4 times), roma (3 times), bologna (2 times), botanical garden frankfurt (2 times), edinburgh (2 times), lo (2 times), new (2 times), torino (2 times), adelaide, alicante, arcata, ca, bad neus, barce, barcellona, beckenham, beijing.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 1 | crash | 1.0.4 (41) | AncientTrees+0x35fccc | 1 | 2026-11-20 | none |
| 1 | hang | 1.0.4 (41) | AncientTrees+0x376463 | 1 | 2026-11-21 | none |

Search Console: fetch failed today (HTTP Error 400: Bad Request); numbers resume tomorrow.

**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-17 | 170 | 6 | 3.5% |
| 11-18 | 177 | 9 | 5.1% |
| 11-19 | 226 | 8 | 3.5% |
| 11-20 | 222 | 13 | 5.9% |
| 11-21 | 242 | 3 | 1.2% |
| 11-22 | 349 | 13 | 3.7% |
| 11-23 | - | - | 0.0% |
| **7 days** | **1386** | **52** | **3.8%** |
- Week before: 994 impressions, 59 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3); ancient trees app (c2/i8, p5); who planted the western red cedar tree in blarney ireland (c2/i8, p2)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 11-23T13:57 | 0.0 | 0 | 3 | 0 | - |
| 11-24T00:08 | 13.3 | 1 | 11 | 1 | Tsagarada +1 |
| 11-24T01:29 | 5.3 | 0 | 10 | 0 | - |
| **3 runs** | **19** | **1** | **24** | | |

- 2 of 3 produced no trees; 1 to 1 commands refused per run; 1 wrote nothing to LOG.md; last build that went live: 0h ago.

**What they made**

- Readers told their tree or photograph is live, after the deploy
- Colchester cedar: the lead photo's month records its basis
- Reader judge: a fuller photograph of the Colchester cedar leads, the reader's girth and age on the page (cls_002)
- Reader judge: a reader's cedar near Clingoe Hill live in Colchester (cls_002)
- Readers told their tree or photograph is live, after the deploy
- Reader judge 2026-11-24: nothing new waiting; Nathalie's Shanghai mail reply closed as handled
- Fix red deploy: Bute Park title says 5 trees, and preflight's park count now skips app-only trees like the build
- Record when each page last changed
- Reader judge 2026-11-24: the twin ginkgos of Jiao Tong University (shanghai/sha_002) live after the reader said the campus opens from the street; a reader's Travilah Oak photograph leads wdc_016
- Reader judge: the plane of Stewart Reid Memorial Park (ngahinapouri/ngh_001) live, re-judged from not_special on the memorial park's record
- Readers told their tree or photograph is live, after the deploy
- Reader judge 2026-11-24: the Macedon Oak of Cruden Farm (langwarrin/lwr_001) live from a reader's three photographs and the National Trust register; a Waikato plane held not_special
- Compliance review: 2 new finding(s)
- Fresh-eyes review: 7 finding(s)

**Reader photographs in a strip, live first, not yet looked at** (2)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 11-22 | The Argyle Street Ash | Glasgow | `sightings_publish.py --unstrip dcffbd99-b1c4-403e-87c3-48ae83bf6d51` |
| 11-23 | The Tree House Rain Tree of the Netravati Promenade | Mangaluru | `sightings_publish.py --unstrip 1bd94bb4-b914-4baf-861c-c17b843afede` |

Machine: 4 chain attempts yesterday, 3 got real work time (~18 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 40 people in 7 days, 8 of them got in afterwards.

## Weekly analysis 2026-11-23

Seventeenth weekly analysis. Reads 11-16 to 11-22 against 11-09 to 11-15, from the 11-21
and 11-22 daily entries. The 11-22 entry had no Search Console and no Google Analytics
(HTTP 400), so web and Google rows run to 11-21 and app rows to 11-22; Apple's
downloads lag a day. **Correction to last week's table:** it showed 14 first-time
downloads for 11-09 to 11-15 because Apple had not reported 11-15 yet; the day table now
shows 3,896 on 11-15, so that week is about 3,910.

**Scorecard**

| Week | Google impr. | Google clicks | CTR | Position | Bing impr. / clicks | Visitors (GA, new) | From Google | Downloads (first-time) | New accounts | Saves | Readers' contributions |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 11-09 to 11-15 | ~1,800 | 221 | 12% | 5.5 to 58 | 934 / 48 | 1,818 | 38 | ~3,910 | 369+ | 191+ | 301 |
| 11-16 to 11-22 | 570 (11-16 to 11-21) | 260 | 46% | 6.6 to 32.5 | 1,248 / 54 | 3,042 (11-15 to 11-21) | 70 | 3,061 (11-16 to 11-21, 11-22 not in) | 539 | 410 | 624 |

Per day, accounts 199 / 100 / 62 / 39 / 31 / 41 / 67; downloads 1,588 / 712 / 351 / 153 /
127 / 130; Google impressions 204 / 132 / 67 / 60 / 66 / 41; Google clicks 116 / 59 / 33 /
19 / 20 / 13. Everything after the Guardian day (11-15) decays and then flattens at about
130 downloads and 30 to 70 accounts a day, against 2 a day before 11-15. Android waitlist
2,177 total on 11-22 (103 that day). Device split and per-visit ratios are not in the
entries, so none is claimed.

**Outreach yield** (data/mail-yield.json, mailbox read, built 11-22; weeks keyed by the Monday of our first mail; 11-09 is the week before last, 11-16 is too young to judge)

| Group | Mailed, week of 11-09 | Answered of those | Mailed, total | Answered, total | Rate | Linked |
|---|---:|---:|---:|---:|---:|---:|
| archive | 2 | 2 | 27 | 6 | 22% | 0 |
| nature | 0 | 0 | 81 | 8 | 10% | 1 |
| guide | 1 | 0 | 41 | 2 | 5% | 1 |
| source | 4 | 1 | 63 | 9 | 14% | 0 |
| press | 5 | 2 | 156 | 10 | 6% | 0 |
| tourism | 1 | 0 | 20 | 6 | 30% | 0 |
| garden | 0 | 0 | 97 | 11 | 11% | 0 |
| society | 0 | 0 | 148 | 25 | 17% | 1 |
| council | 0 | 0 | 60 | 10 | 17% | 0 |
| other | 187 | 15 | 1,594 | 96 | 6% | 2 |

The week of 11-16 sent 1,284 mails (other 1,247, press 30, guide 4, council 2, tourism 1);
28 of the 1,247 answered so far (2%), too young to judge. Five links in all, none new.

**What moved:**
1. The Guardian day is a decaying spike with a higher floor: downloads fell from 1,588 to
   about 130 a day, accounts from 199 to 31 to 67, and the floor is still far above the
   2 to 5 accounts a day of before 11-15.
2. Google is brand search only: Google clicks fell 116, 59, 33, 19, 20, 13 a day, position
   6.6 to 32.5; the top query is "ancient trees app" (487 impressions in 10 days, position
   1), "ancient trees" 15 impressions at position 36. No tree query appears. Noise level
   for page recovery.
3. Readers carry the data: 315 people have sent a tree or photo (+207 this week), 49 on
   more than one day; 410 iPhone photos, 204 trees sent, 71 tree notes, 38 Android photos.
4. Bing grows quietly: 1,248 impressions and 54 clicks against 934 and 48; index 4,617 to
   4,929 pages.
5. Quality: Web next version red (deploy failure on main), iOS red (build failure on main),
   Backup red; one new web error type ("null" in a promise). Phones back within 30 days
   8 of 16 (an old cohort, not the Guardian one).

**Suggestions, ranked:**
1. **[run]** The deploy failure on main (Web next version red on both the 11-21 and 11-22
   entries, "1 failed since" the last live build, iOS build also red). Fixes of the week
   (3 listed) only help once a deploy goes green; read the failing run first, it is
   rung-2 work.
2. **[run]** Day-7 and day-30 read of the Guardian cohort: downloads and accounts have
   settled at 130 and 30 to 70 a day, so the question is whether those phones return.
   Compute phones back for the 11-15 and 11-16 arrivals at 11-22 and 12-15 (the 30-day row
   only measures cohorts from five weeks ago, so it cannot answer this).
3. **[FOR HIDDE]** Press is the only lane that has moved anything (6,957 downloads in a
   week against 14, from one article); 156 press mails answered 10 (6%) with 0 links, and
   the 1,247 "other" mails of 11-16 answered 2% so far. Choose between more volume and
   fewer, pitched press stories; the first full read of the 11-16 batch comes in about
   two weeks.
4. **[run]** Search-term gaps in yesterday's site searches: "hove" (5), "victoria" (3),
   "biella" (2) have no city file (Milan, Auckland, Brighton, Palermo, Perth, Toronto,
   Bologna, Como, Baltimore do). Check each against data/leads and the register scouting
   before building; "hove" may only need an alias to Brighton.
5. **[sessie]** The Plus question has 20 answers (richer log of collected trees 8, offline
   maps 7, walks 5, seasonal alerts 4); noise level, but it is the only paywall evidence.
   Keep collecting; do not read it as a ranking yet.

**Watch next week:** whether the daily floor holds at about 130 downloads and 30 to 70
accounts or sinks toward the old 2 a day; Google clicks against the brand-query decay
(13 a day on 11-21); whether Web goes green; the reader judge's agent minutes (981 in the
last 7 days, 198 on the busiest day) against the weekly machine budget.

