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

- [2026-12](archive/DATA-2026-12.md)
- [2026-11](archive/DATA-2026-11.md)
- [2026-10](archive/DATA-2026-10.md)
- [2026-09](archive/DATA-2026-09.md)
- [2026-08](archive/DATA-2026-08.md)
- [2026-07](archive/DATA-2026-07.md)

So absence from this file is not evidence something was never tried: `grep -ri "<place>" archive/` before concluding a hunt is new. Re-running an exhausted hunt is this project's most repeated waste.
<!-- archive-index -->
## 2027-01-01 (previous UTC day)

**Today: 23 tree submissions and 3 feedback reports arrived yesterday (1242 submissions of every kind in all); 51 accounts were opened yesterday (3611 accounts in all).**

**North star: 679 people have uploaded a tree or photo of their own (+78 this week); 167 of them did it on more than one day (+31). 1362 of 7199 trees have a photograph of their own (+168 this week); 1042 only a stock photo, 4795 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 84 | 121 |
| ... of which from search | every search engine | 20 | 20 |
| ... from Google | Google's recovery | 12 | 15 |
| ... from Bing | Bing | 0 | 0 |
| Website visitors who came back | people who stay | 34 | 27 |
| App downloads, iPhone (first-time) | people | 580 | 96 |
| App downloads, Android (new phones) | people | 299 | 125 |
| New accounts | people | 536 | 727 |
| Phones back within 30 days | people who stay | 421 of 1040 | 835 of 2065 |
| Trees saved to Want to go | intent | 107 | 151 |
| Trees collected | goal 1: stood at a tree | 216 | 119 |
| Readers' contributions | data: trees, photos, corrections | 285 | 199 |
| Worth-it votes | one tap, not a contribution | 71 | 51 |
| Shares (app and web) | word of mouth, since 10-30 | 64 | 64 |
| Visits from a shared link | what sharing brings | 29 | 52 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | 8% | 14% of 44 |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | 15% | 24% of 29 | ... | ... |
| 14 Dec | 581 | ... | ... | ... | ... |
| 21 Dec | 909 | ... | ... | ... | ... |

**Quality**: Web orange, iOS green, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Live | orange: 1 new error type(s), first "Object Not Found Matching Id:2, MethodName:update, ParamCoun" in promise | green | green |
| Open bugs | green | green | red: 1 open, 1 found by people, 1 older than 7 days, oldest 18 days |

**Plus question** (27 answers, 0 new; 22 asked to be told; 15 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 13 |
| Seasonal alerts when trees are at their best | 12 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 5 |

**Fixed since 26 Dec: 5.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 1 Jan | Android | Android, Move the pin: the address field lies hidden behind the title bar (Where is it really?), so an address cannot be typed there; the... | code review | yes |
| 30 Dec | iPhone | Adding a tree: once in the search of our trees there was no way back to adding a new one | a person | yes |
| 30 Dec | iPhone | Signing out in Settings and in again with another account landed in Settings instead of on the map | a person | yes |
| 30 Dec | iPhone | The sign-in screen led with the code while the mail leads with the magic link | a person | yes |
| 29 Dec | Web | Every deploy stopped: Buenos Aires' pepper tree carried a second Latin name, and preflight did not count app-only trees | code review | yes |

**New ambassadors yesterday: 2.** Green Olive 3629 (Tacoma); Coilin M. (Kilmacanogue). Each got the mail and the badge automatically; 90 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (1; everything else handled and recorded, 215 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 3380 | your call | Mail reply: the reader moved the Berkeley Square Plane pin on site (lon_004 now on their GPS fix, 96 m, live today); says the Bexley Charter Oak is too far and asks what else near N1 they could help with. Nearby trees with approximate pins: Amwell Street Fig (lon_012), St Mary Magdalene Plane (lon_041), Quaker Garden Planes (lon_022), Finsbury Circus Pagoda Tree (lon_021), Fountain Court Mulberries (lon_019). No draft; his to answer. |

Reader judge: 192 agent minutes yesterday, 656 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | 12-31 | 01-01 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 41 | 22 | 15 | 16 | 10 | 5 | 15 | **124** |
| Google clicks | 33 | 22 | 9 | 5 | 2 | 3 | 2 | **76** |
| Bing clicks | 9 | 11 | 8 | 8 | 6 | 10 | – | **52** |
| iPhone downloads | 90 | 31 | 25 | 13 | 10 | 15 | – | **184** |
| Android first opens | 76 | 32 | 14 | 20 | 13 | 12 | 7 | **174** |
| iPhone deletions | 6 | 1 | 3 | 8 | 4 | 3 | – | **25** |
| New accounts | 191 | 85 | 48 | 56 | 62 | 43 | 51 | **536** |

*Using*

| | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | 12-31 | 01-01 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 297 | 218 | 162 | 166 | 169 | 174 | 166 | **1067** |
| Android app phones | 142 | 92 | 70 | 73 | 57 | 47 | 59 | **417** |
| Trees opened in the app | 1255 | 684 | 473 | 443 | 597 | 527 | 468 | **4447** |
| Saves | 24 | 31 | 23 | 9 | 2 | 10 | 8 | **107** |
| Trees collected | 19 | 14 | 20 | 9 | 18 | 10 | 17 | **107** |

*Giving*

| | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | 12-31 | 01-01 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 22 | 12 | 9 | 21 | 16 | 11 | 23 | **114** |
| Website photos | 0 | 0 | 2 | 0 | 0 | 1 | 1 | **4** |
| iPhone photos | 38 | 20 | 15 | 18 | 28 | 7 | 26 | **152** |
| Android photos | 8 | 10 | 15 | 15 | 5 | 11 | 12 | **76** |
| Tree notes | 14 | 11 | 5 | 10 | 8 | 8 | 14 | **70** |
| Photo likes | 13 | 14 | 7 | 12 | 33 | 14 | 10 | **103** |
| New ambassadors | 2 | 0 | 0 | 0 | 0 | 0 | 2 | **4** |

*Telling us*

| | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | 12-31 | 01-01 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 1 | 0 | 0 | 0 | 0 | **1** |
| Correction on a tree | 1 | 2 | 1 | 1 | 2 | 2 | 1 | **10** |
| Pin moved | 1 | 0 | 3 | 1 | 2 | 2 | 3 | **12** |
| Report on a tree | 2 | 0 | 1 | 0 | 0 | 0 | 0 | **3** |
| Worth-it votes | 9 | 11 | 9 | 13 | 14 | 5 | 10 | **71** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| Play Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- iPhone deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2027-01-01 | A | Taxus baccata in Mysłakowice | - | Taxus baccata (European yew) | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-31 | B |  | ? | a reader's photograph, published | not live yet |
| 12-31 | B |  | ? | a reader's photograph, published | not live yet |
| 12-31 | C |  | ? | a reader's photograph, published | not live yet |
| 12-31 | D |  | ? | a reader's photograph, published | not live yet |
| 12-31 | E |  | ? | a reader's photograph, published | not live yet |
| 12-31 | F | The Twin Giants of Sternwartepark | Vienna | a reader's photograph, published | [live](https://ancienttrees.app/vienna/twin-giants-of-sternwartepark) |
| 12-31 | G | The Atlas Cedar of Heemraadspark | Rotterdam | a reader's photograph, published | [live](https://ancienttrees.app/rotterdam/atlas-cedar-of-heemraadspark) |
| 12-31 | H | The Hotsboom | Gronsveld | a reader's photograph, published | [live](https://ancienttrees.app/gronsveld/hotsboom) |
| 12-31 | I | The Plane Tree of Dobrentei Square | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/plane-tree-of-dobrentei-square) |
| 12-31 | I | The Taban Mulberry | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/taban-mulberry) |
| 12-31 | J | The Newstead Cedar | Ravenshead | a reader's photograph, published | [live](https://ancienttrees.app/ravenshead/newstead-cedar) |
| 12-31 | K |  | ? | a reader's photograph, published | not live yet |
| 12-31 | L | The Kenilworth Witness Oak | Chicago | a reader's photograph, published | [live](https://ancienttrees.app/chicago/kenilworth-witness-oak) |
| 12-31 | L | The Bitternut Hickory of Thatcher Woods | Chicago | a reader's photograph, published | [live](https://ancienttrees.app/chicago/bitternut-hickory-of-thatcher-woods) |
| 12-31 | M |  | ? | a reader's photograph, published | not live yet |
| 12-31 | M |  | ? | a reader's photograph, published | not live yet |
| 12-31 | N |  | ? | a reader's photograph, published | not live yet |
| 12-31 | O | The Comox Street Wingnut | Vancouver | a reader's photograph, published | [live](https://ancienttrees.app/vancouver/comox-street-wingnut) |
| 01-01 | P |  | ? | a reader's photograph, published | not live yet |
| 01-01 | Q | The Blue Gum of the Sensory Garden | Ballarat | a reader's photograph, published | [live](https://ancienttrees.app/ballarat/blue-gum-of-the-sensory-garden) |
| 01-01 | R | The Camphor Tree of Hongo Yumicho | Tokyo | a reader's photograph, published | [live](https://ancienttrees.app/tokyo/camphor-tree-of-hongo-yumicho) |
| 01-01 | C |  | ? | a reader's photograph, published | not live yet |
| 01-01 | S | The Chinquapins of Dogata | Kanazawa | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kanazawa/chinquapins-of-dogata) |
| 01-01 | T |  | ? | a reader's photograph, published | not live yet |
| 01-01 | U |  | ? | a reader's photograph, published | not live yet |
| 01-01 | J |  | ? | a reader's photograph, published | not live yet |
| 01-01 | V |  | ? | a reader's photograph, published | not live yet |
| 01-01 | V |  | ? | a reader's photograph, published | not live yet |
| 01-01 | V | The Cedar Above the Lake | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/cedar-above-the-lake) |
| 01-01 | V | The Cypress of Piazza di Siena | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/cypress-of-piazza-di-siena) |
| 01-01 | W | The Berkeley Square Plane | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/berkeley-square-plane) |
| 01-01 | V | Adonis | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/adonis) |
| 01-01 | X |  | ? | a reader's photograph, published | not live yet |
| 01-01 | X |  | ? | a reader's photograph, published | not live yet |
| 01-01 | V | Adonis | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/adonis) |
| 01-01 | Y | The Cedar of Celimontana | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/cedar-of-celimontana) |
| 01-01 | Y | The Aleppo Pine of Celimontana | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/aleppo-pine-of-celimontana) |
| 01-01 | Z |  | ? | a reader's photograph, published | not live yet |
| 01-01 | A1 | The Arcadian Oak | Charleston | a reader's photograph, published | [live](https://ancienttrees.app/charleston/arcadian-oak) |
| 01-01 | B1 | Newton's Apple Tree | Cambridge | a reader's photograph, published | [live](https://ancienttrees.app/cambridge/newtons-apple-tree) |
| 01-01 | C1 | The Patcham Peace Yew | Brighton | a reader's photograph, published | [live](https://ancienttrees.app/brighton/patcham-peace-yew) |
| 01-01 | D1 | The Prince of Wales Oak at Sweetwaters | Ol Pejeta | a reader's photograph, published | [live](https://ancienttrees.app/ol-pejeta/prince-of-wales-oak-at-sweetwaters) |
| 01-01 | E1 | Broad Olive of the Temple of Juno Terrace | Agrigento | a reader's photograph, published | [live](https://ancienttrees.app/agrigento/broad-olive-of-the-temple-of-juno-terrace) |
| 01-01 | F1 | The Jefferson Park Giant Sequoia | Tacoma | a reader's photograph, published | [live](https://ancienttrees.app/tacoma/jefferson-park-giant-sequoia) |
| 01-01 | G1 | El Castagner of Asolo | Asolo | a reader's photograph, published | [live](https://ancienttrees.app/asolo/el-castagner-of-asolo) |
| 01-01 | B |  | ? | a reader's photograph, published | not live yet |
| 01-01 | H1 |  | ? | a reader's photograph, published | not live yet |
| 01-01 | I1 |  | ? | a reader's photograph, published | not live yet |
| 01-01 | J1 | The Willow Oak Circle | Washington DC | a reader's photograph, published | [live](https://ancienttrees.app/washington-dc/willow-oak-circle) |
| 01-01 | K1 |  | ? | a reader's photograph, published | not live yet |
| 01-01 | L1 |  | ? | a reader's photograph, published | not live yet |
| 01-01 | K1 | The Olive Tree of Vouves | Crete | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/crete/olive-tree-of-vouves) |
| 01-01 | M1 |  | ? | a reader's photograph, published | not live yet |
| 01-01 | N1 |  | ? | a reader's photograph, published | not live yet |
| 12-31 | D | nan_001 (The Bodhi Tree of Wat Phra That Chae Haeng) | Nan | a reader's correction changed the page | - |
| 12-31 | O1 | tao_001 (The Stone Pine over the Taormina Terrace) | Taormina | a reader's correction changed the page | - |
| 12-31 | O1 | tao_001 (The Stone Pine over the Taormina Terrace) | Taormina | a reader's correction changed the page | - |
| 12-31 | K | Holm Oak | Wellington, Somerset | a reader's tree changed the page | - |
| 12-31 | P1 | Old Tjikko | Fulufjället | a reader's correction changed the page | - |
| 01-01 | H1 | enk_001 (The Tallest Tree in Ireland, Powerscourt) | Enniskerry | a reader's correction changed the page | - |
| 01-01 | H1 | enk_001 (The Tallest Tree in Ireland, Powerscourt) | Enniskerry | a reader's correction changed the page | - |
| 01-01 | W | The Berkeley Square Plane | London | a reader's correction changed the page | - |
| 01-01 | H1 | European Yew in Avoca Handweavers garden, open to the public, Kilmacanoge, Co Wicklow, Ireland | Kilmacanoge, Bray, Co Wicklow | a reader's tree changed the page | - |
| 01-01 | J1 | The Willow Oak Circle | Washington DC | a reader's correction changed the page | - |
- From 41 readers: reader V 6, reader H1 4, reader B 3, reader C 2, reader D 2, reader I 2, reader J 2, reader J1 2, reader K 2, reader K1 2, reader L 2, reader M 2, reader O1 2, reader W 2, reader X 2, reader Y 2, reader A1 1, reader B1 1, reader C1 1, reader D1 1, reader E 1, reader E1 1, reader F 1, reader F1 1, reader G 1, reader G1 1, reader H 1, reader I1 1, reader L1 1, reader M1 1, reader N 1, reader N1 1, reader O 1, reader P 1, reader P1 1, reader Q 1, reader R 1, reader S 1, reader T 1, reader U 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2027-01-01 | The Fig of the Marine Department Pier | Bangkok | - | reject | - |
| 2027-01-01 | The Leccio of the Lake | Rome | - | hold | - |
| 2027-01-01 | Adonis | Rome | - | strip | - |
| 2027-01-01 | The Berkeley Square Plane | London | - | add | - |
| 2026-12-31 | The Cloth-Wrapped Fig of Talat Noi | Bangkok | - | hold | - |
| 2026-12-31 | The Cloth-Wrapped Fig of Talat Noi | Bangkok | - | hold | - |
| 2026-12-31 | 05624366-2B07-4060-B955-7526240DC702 | Baarn | - | lead | - |
| 2026-12-30 | a tree we do not map | London | - | hold | - |
| 2026-12-30 | The Bonsai Ginkgo of Na Slupi | Prague | - | reject | - |
| 2026-12-30 | A tree in Amsterdam | - | - | lead | - |
| 2026-12-30 | 619AFC1B-242F-40C7-8D89-E8AE816C0DDF | Amsterdam | - | lead | - |
| 2026-12-30 | 9849D17A-0F30-47F9-8FDF-86E8ED27DDEB | Amsterdam | - | lead | - |
| 2026-12-30 | Old Man's Wood Beech, Bute Park | Cardiff | - | strip | - |
| 2026-12-30 | The Blackfriars Champion Plane | Cardiff | - | strip | - |
| 2026-12-30 | Farndon Yew | Farndon | - | approve | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** glou (2 times), seville (2 times), spain (2 times), bel, brisbane, bromsgrove, european yew, gloucestershire, kenilworth, kingly vale, ng2, scarborough, toilet, warwickshire, yew.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 1924 | 434 |
| unknown | 1128 | 261 |
| map | 498 | 210 |
| profile | 172 | 34 |
| feed | 93 | 27 |
| my-trees | 84 | 24 |
| discover/more-near-you | 49 | 7 |
| map/tree | 47 | 19 |
| discover/trending | 26 | 14 |
| mappa | 25 | 12 |
| feed/person | 23 | 9 |
| profile/activity | 21 | 7 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 49 | 7 |
| trending | 26 | 14 |
| cities | 23 | 18 |
| records | 19 | 15 |
| visitors | 15 | 13 |
| countries | 8 | 8 |
| species | 5 | 4 |
| best | 3 | 3 |
| lists | 2 | 2 |
| islands | 1 | 1 |

| Profile numbers page | Whose | Times | People |
|---|---|---:|---:|
| opened | mine | 19 | 8 |
| opened | other | 8 | 4 |
| species-mine | mine | 4 | 2 |
| popular | mine | 4 | 3 |
| oldest-near | mine | 2 | 2 |
| species-mine | other | 1 | 1 |
| oldest | mine | 1 | 1 |
| species-grey | mine | 1 | 1 |
| find-species | mine | 1 | 1 |
| species-all | mine | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-23 | 3 | 36 | 8.3% | 17.1 |
| 12-24 | 6 | 54 | 11.1% | 12.0 |
| 12-25 | 47 | 160 | 29.4% | 9.7 |
| 12-26 | 33 | 1096 | 3.0% | 7.9 |
| 12-27 | 22 | 956 | 2.3% | 7.6 |
| 12-28 | 9 | 76 | 11.8% | 20.6 |
| 12-29 | 5 | 68 | 7.4% | 26.1 |
| 12-30 | 2 | 78 | 2.6% | 12.7 |
| 12-31 | 3 | 73 | 4.1% | 19.6 |
| 01-01 *partial* | 2 | 40 | 5.0% | 15.1 |
| **window** | **132** | **2637** | **5.0%** | |
- Top queries (10d): ancient trees app (i93, p1); ancient trees (i163, p5); app ancient trees (i4, p1); ancient trees map (i7, p4); ancient tree (i71, p10)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-26 | 140 | 9 | 6.4% |
| 12-27 | 191 | 11 | 5.8% |
| 12-28 | 257 | 8 | 3.1% |
| 12-29 | 206 | 8 | 3.9% |
| 12-30 | 186 | 6 | 3.2% |
| 12-31 | 162 | 10 | 6.2% |
| 01-01 | - | - | 0.0% |
| **7 days** | **1142** | **52** | **4.6%** |
- Week before: 1274 impressions, 66 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); ancient trees app (c3/i14, p2); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.

Machine: 11 chain attempts yesterday, 11 got real work time (~77 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c102/i751); /app (c3/i33); /explore (c2/i53); /it (c2/i13); /oslo (c2/i10)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'alte bäume in der nähe' (i7, p7)
    - 'acient tree' (i4, p24)
    - 'abhorrent tree near me' (i2, p5)
    - '"remarkable ones"' (i1, p5)
    - 'aback tree near me' (i1, p5)
    - 'aberrant applewood near me' (i1, p3)
    - 'aberrant pine near me' (i1, p4)
    - 'abrupt alder near me' (i1, p3)
    - and 7 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 331 | 40 | 137 | 0.41 | 1 |
| Not yet rich | 919 | 107 | 642 | 0.70 | 8 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| fortingall | 0 | 96 | 0.0% | 15.4 | 1.2% | fortingall yew (i60, p12) |
| olympic-national-park | 0 | 80 | 0.0% | 8.6 | 3.2% | duncan cedar (i62, p5) |
| kantharpura | 0 | 79 | 0.0% | 8.3 | 3.4% | mahakali vad (i25, p9) |
| charleston | 0 | 69 | 0.0% | 32.0 | 0.4% | angel oak (i7, p16) |
| howrah | 0 | 69 | 0.0% | 11.0 | 2.2% | the great banyan (i11, p9) |
| barcelona | 0 | 62 | 0.0% | 5.5 | 5.9% | barcelona tree (i1, p4) |
| copenhagen | 0 | 58 | 0.0% | 19.4 | 0.8% | where can you find trees (i11, p56) |
| seville | 0 | 56 | 0.0% | 5.8 | 5.3% | how old (i2, p1) |
| lisbon | 1 | 47 | 2.1% | 10.2 | 2.4% | arvore das lagrimas (i2, p91) |
| london | 2 | 46 | 4.3% | 7.9 | 3.5% | oldest tree in city of london (i1, p98) |
| paris | 0 | 46 | 0.0% | 12.1 | 1.8% | arbres paris (i2, p7) |
| malaga | 0 | 38 | 0.0% | 18.4 | 0.9% | árboles históricos de málaga (i6, p83) |
| kyoto | 1 | 35 | 2.9% | 5.5 | 6.1% | kyoto trees (i4, p5) |
| berlin | 0 | 33 | 0.0% | 13.8 | 1.4% | berlin tree (i2, p10) |
| palermo | 0 | 30 | 0.0% | 8.8 | 3.1% | palermo tree (i4, p21) |
| dartmoor | 0 | 25 | 0.0% | 8.8 | 3.1% | wistful oak near me (i1, p6) |
| tenerife | 0 | 21 | 0.0% | 17.0 | 1.0% | drago milenario (i3, p10) |
| munich | 0 | 21 | 0.0% | 6.4 | 4.6% | - |
| amsterdam | 0 | 21 | 0.0% | 2.7 | 12.3% | - |
| edinburgh | 0 | 20 | 0.0% | 15.8 | 1.1% | - |
| orchha | 0 | 19 | 0.0% | 4.1 | 7.9% | orchha famous tree (i3, p8) |
| maria-aurora | 0 | 18 | 0.0% | 8.8 | 3.1% | balete tree (i7, p10) |
| south-korea | 0 | 16 | 0.0% | 7.4 | 3.8% | common trees in korea (i2, p4) |
| venice | 0 | 16 | 0.0% | 11.2 | 2.1% | are there trees in venice (i2, p6) |
| kochi | 1 | 15 | 6.7% | 9.2 | 2.9% | ernakulam tree (i3, p4) |
| sources | 0 | 14 | 0.0% | 8.6 | 3.2% | significant tree register (i1, p35) |
| nice | 0 | 14 | 0.0% | 3.6 | 9.1% | nice tree (i1, p6) |
| lumbini | 1 | 13 | 7.7% | 5.8 | 5.5% | bodhi tree lumbini (i2, p2) |
| madrid | 1 | 13 | 7.7% | 5.8 | 5.3% | trees in madrid (i1, p5) |
| florence | 0 | 13 | 0.0% | 4.6 | 7.4% | florence tree (i1, p6) |
| east-hampton | 0 | 12 | 0.0% | 7.2 | 3.9% | ancient sourwood (i2, p9) |
| melbourne | 0 | 12 | 0.0% | 8.8 | 3.1% | - |
| porto | 1 | 11 | 9.1% | 5.3 | 6.5% | - |
| derby | 0 | 11 | 0.0% | 41.9 | 0.4% | boab prison tree (i3, p65) |
| fish-lake-utah | 0 | 11 | 0.0% | 51.3 | 0.4% | aspen grove in utah (i1, p67) |
| oslo | 2 | 10 | 20.0% | 8.5 | 3.2% | - |
| bar | 0 | 10 | 0.0% | 2.2 | 14.2% | bar (i3, p2) |
| khao-yai | 0 | 10 | 0.0% | 3.3 | 10.1% | - |

- Plus 233 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, oahu, tokyo, new-york, brussels, dublin.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 15 people in 7 days, 4 of them got in afterwards.

## 2026-12-31 (previous UTC day)

**Today: 11 tree submissions arrived yesterday (805 new trees added in all); 43 accounts were opened yesterday (3563 accounts in all).**

**North star: 665 people have uploaded a tree or photo of their own (+81 this week); 161 of them did it on more than one day (+30). 1331 of 7180 trees have a photograph of their own (+170 this week); 1047 only a stock photo, 4802 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 152 | 49 |
| ... of which from search | every search engine | 29 | 11 |
| ... from Google | Google's recovery | 21 | 6 |
| ... from Bing | Bing | 0 | 1 |
| Website visitors who came back | people who stay | 44 | 16 |
| App downloads, iPhone (first-time) | people | 587 | 88 |
| App downloads, Android (new phones) | people | 308 | 136 |
| New accounts | people | 959 | 290 |
| Phones back within 30 days | people who stay | 596 of 1490 | 876 of 2114 |
| Trees saved to Want to go | intent | 176 | 84 |
| Trees collected | goal 1: stood at a tree | 223 | 110 |
| Readers' contributions | data: trees, photos, corrections | 287 | 167 |
| Worth-it votes | one tap, not a contribution | 74 | 43 |
| Shares (app and web) | word of mouth, since 10-30 | 76 | 53 |
| Visits from a shared link | what sharing brings | 39 | 40 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | 8% | 14% of 44 |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | 15% | 24% of 29 | ... | ... |
| 14 Dec | 581 | ... | ... | ... | ... |
| 21 Dec | 909 | ... | ... | ... | ... |

**Quality**: Web green, iOS red, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | green |
| Open bugs | green | green | red: 2 open, 1 found by people, 1 older than 7 days, oldest 17 days |

**Plus question** (27 answers, 0 new; 22 asked to be told; 15 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 13 |
| Seasonal alerts when trees are at their best | 12 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 5 |

**Fixed since 26 Dec: 17.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 30 Dec | iPhone | Adding a tree: once in the search of our trees there was no way back to adding a new one | a person | yes |
| 30 Dec | iPhone | Signing out in Settings and in again with another account landed in Settings instead of on the map | a person | yes |
| 30 Dec | iPhone | The sign-in screen led with the code while the mail leads with the magic link | a person | yes |
| 29 Dec | Web | Every deploy stopped: Buenos Aires' pepper tree carried a second Latin name, and preflight did not count app-only trees | code review | yes |
| 29 Dec | Web | Feed photographs that failed to load once stayed a question mark | a person | yes |
| 29 Dec | iPhone | A notification about two new trees opened Activity, which had no row for either tree; tapped with Activity open it looked like nothing ha... | a person | yes |
| 29 Dec | iPhone | A tree saved in the app never reached us with its photograph: an age longer than 60 characters made the database refuse the whole tree on... | a person | yes |
| 29 Dec | iPhone | Searching a place near by on the map showed No trees mapped here yet until the map got there | a person | yes |
| 28 Dec | iPhone | New from visitors on Discover shows a sign instead of the tree | a person | yes |
| 28 Dec | Android | Android: pulling down on the Feed or Discover showed nothing: the refresh spinner turned behind the pinned header | a person | yes |
| 28 Dec | iPhone | Tree page opened from a map pin on iPhone: its three buttons stood 6 points above the screen's edge, over the home indicator, instead of 40 | a person | yes |
| 28 Dec | iPhone | A photograph on a tree's page opened full screen on the first of the gallery, not on the one tapped or pinched (swiped hero, Seasons tile... | a person | yes |

And 5 more (data/code-audit.json, data/crash-fixes.json).

**Open for you: nothing.** Feedback handled and recorded: 213 (`python3 scripts/feedback.py`). Reader judge: 111 agent minutes yesterday, 590 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | 12-31 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 81 | 41 | 22 | 15 | 16 | 10 | 5 | **190** |
| Google clicks | 47 | 33 | 22 | 9 | 5 | 2 | 2 | **120** |
| Bing clicks | 15 | 9 | 11 | 8 | 8 | 6 | – | **57** |
| iPhone downloads | 396 | 90 | 31 | 25 | 13 | 10 | – | **565** |
| Android first opens | 135 | 76 | 32 | 14 | 20 | 13 | 12 | **302** |
| iPhone deletions | 4 | 6 | 1 | 3 | 8 | 4 | – | **26** |
| New accounts | 474 | 191 | 85 | 48 | 56 | 62 | 43 | **959** |

*Using*

| | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | 12-31 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 489 | 297 | 218 | 162 | 166 | 169 | 174 | **1333** |
| Android app phones | 197 | 142 | 92 | 69 | 73 | 57 | 47 | **527** |
| Trees opened in the app | 1690 | 1255 | 684 | 473 | 443 | 597 | 527 | **5669** |
| Saves | 77 | 24 | 31 | 23 | 9 | 2 | 10 | **176** |
| Trees collected | 18 | 19 | 14 | 20 | 9 | 18 | 10 | **108** |

*Giving*

| | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | 12-31 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 24 | 22 | 12 | 9 | 21 | 16 | 11 | **115** |
| Website photos | 0 | 0 | 0 | 2 | 0 | 0 | 1 | **3** |
| iPhone photos | 31 | 38 | 20 | 15 | 18 | 28 | 7 | **157** |
| Android photos | 10 | 8 | 10 | 15 | 15 | 5 | 11 | **74** |
| Tree notes | 13 | 14 | 11 | 5 | 10 | 8 | 8 | **69** |
| Photo likes | 29 | 13 | 14 | 7 | 12 | 33 | 14 | **122** |
| New ambassadors | 3 | 2 | 0 | 0 | 0 | 0 | 0 | **5** |

*Telling us*

| | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | 12-31 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 0 | 1 | 0 | 0 | 0 | **1** |
| Correction on a tree | 1 | 1 | 2 | 1 | 1 | 2 | 2 | **10** |
| Pin moved | 6 | 1 | 0 | 3 | 1 | 2 | 2 | **15** |
| Report on a tree | 0 | 2 | 0 | 1 | 0 | 0 | 0 | **3** |
| Collected far from our pin | 2 | 0 | 0 | 0 | 0 | 0 | 0 | **2** |
| Worth-it votes | 13 | 9 | 11 | 9 | 13 | 14 | 5 | **74** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| Play Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- iPhone deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (3 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-31 | A | The Old Hazel of Square Maurice-Gardette | Paris | Turkish Hazel (Corylus colurna | - | hold | - |
| 2026-12-31 | A | - | Paris | - | - | hold | - |
| 2026-12-30 | B | A tree in Amsterdam (2 photos) | - | - | - | hold | - |
- From 2 readers: reader A 2, reader B 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-31)

- 12-31: a night check needs the charger, an open lid and one and the same network. On a real phone, look at the three opening photographs, Done and Share after adding a tree, the first tree's card with the largest letters, and "Keep me posted" on the profile (no test presses it).
- 12-31: the name still says "of Sternwartepark" (German: "im Sternwartepark"). It was not renamed, because a rename changes the URL during recovery mode.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-30 | C | The Bunya Pine with Branches to the Ground | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/bunya-pine-with-branches-to-the-ground) |
| 12-30 | C | The Whomping Willow Coral Tree | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/whomping-willow-coral-tree) |
| 12-30 | C | The Montezuma Cypress of Fern Gully | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/montezuma-cypress-of-fern-gully) |
| 12-30 | C | The Leaning Fig over the Boardwalk | Melbourne | a reader's photograph, published | [live](https://ancienttrees.app/melbourne/leaning-fig-over-the-boardwalk) |
| 12-30 | C | The Water Gum that Reaches Out | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/water-gum-that-reaches-out) |
| 12-30 | D | The Six-stemmed Plane of St Michael's | Christchurch | a reader's photograph, published | [live](https://ancienttrees.app/christchurch/six-stemmed-plane-of-st-michaels) |
| 12-30 | E | The Camphor of Atsuta Shrine | Nagoya | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/nagoya/camphor-of-atsuta-shrine) |
| 12-30 | F | The Party Tree | Matamata | a reader's photograph, published | [live](https://ancienttrees.app/matamata/party-tree) |
| 12-30 | G |  | ? | a reader's photograph, published | not live yet |
| 12-30 | H | The Bonsai Ginkgo of Na Slupi | Prague | a reader's photograph, published | [live](https://ancienttrees.app/prague/bonsai-ginkgo-of-na-slupi) |
| 12-30 | I |  | ? | a reader's photograph, published | not live yet |
| 12-30 | J |  | ? | a reader's photograph, published | not live yet |
| 12-30 | K | The Siamese Kauri | Coromandel Forest Park | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/coromandel-forest-park/siamese-kauri) |
| 12-30 | H | The Oak of Dienzenhofer Gardens | Prague | a reader's photograph, published | [live](https://ancienttrees.app/prague/oak-of-dienzenhofer-gardens) |
| 12-30 | H | The Bonsai Ginkgo of Na Slupi | Prague | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/prague/bonsai-ginkgo-of-na-slupi) |
| 12-30 | I |  | ? | a reader's photograph, published | not live yet |
| 12-30 | H | The Plane of Kinsky Garden | Prague | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/prague/plane-of-kinsky-garden) |
| 12-30 | H | The Plane of Kinsky Garden | Prague | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/prague/plane-of-kinsky-garden) |
| 12-30 | L |  | ? | a reader's photograph, published | not live yet |
| 12-30 | M | Old Man's Wood Beech, Bute Park | Cardiff | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cardiff/old-mans-wood-beech-bute-park) |
| 12-30 | N |  | ? | a reader's photograph, published | not live yet |
| 12-30 | N |  | ? | a reader's photograph, published | not live yet |
| 12-30 | N |  | ? | a reader's photograph, published | not live yet |
| 12-30 | M | The Blackfriars Champion Plane | Cardiff | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cardiff/blackfriars-champion-plane) |
| 12-30 | O | Farndon Yew | Farndon | a reader's photograph, published | [live](https://ancienttrees.app/farndon/farndon-yew) |
| 12-30 | P | The Churchyard Beech of Rye | Rye | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rye/churchyard-beech-of-rye) |
| 12-31 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-30 | O | The Acton Park Sweet Chestnut | Wrexham | a reader's photograph, published | [live](https://ancienttrees.app/wrexham/acton-park-sweet-chestnut) |
| 12-30 | L | The Restormel Sessile Oak | Lostwithiel | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lostwithiel/restormel-sessile-oak) |
| 12-31 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-30 | R |  | ? | a reader's photograph, published | not live yet |
| 12-30 | S |  | ? | a reader's photograph, published | not live yet |
| 12-31 | T |  | ? | a reader's photograph, published | not live yet |
| 12-31 | U |  | ? | a reader's photograph, published | not live yet |
| 12-31 | V |  | ? | a reader's photograph, published | not live yet |
| 12-31 | W | The Twin Giants of Sternwartepark | Vienna | a reader's photograph, published | [live](https://ancienttrees.app/vienna/twin-giants-of-sternwartepark) |
| 12-31 | X | The Atlas Cedar of Heemraadspark | Rotterdam | a reader's photograph, published | [live](https://ancienttrees.app/rotterdam/atlas-cedar-of-heemraadspark) |
| 12-31 | Y | The Hotsboom | Gronsveld | a reader's photograph, published | [live](https://ancienttrees.app/gronsveld/hotsboom) |
| 12-31 | Z | The Plane Tree of Dobrentei Square | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/plane-tree-of-dobrentei-square) |
| 12-31 | Z | The Taban Mulberry | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/taban-mulberry) |
| 12-31 | A1 | The Newstead Cedar | Ravenshead | a reader's photograph, published | [live](https://ancienttrees.app/ravenshead/newstead-cedar) |
| 12-31 | B1 |  | ? | a reader's photograph, published | not live yet |
| 12-31 | C1 | The Kenilworth Witness Oak | Chicago | a reader's photograph, published | [live](https://ancienttrees.app/chicago/kenilworth-witness-oak) |
| 12-31 | C1 | The Bitternut Hickory of Thatcher Woods | Chicago | a reader's photograph, published | [live](https://ancienttrees.app/chicago/bitternut-hickory-of-thatcher-woods) |
| 12-31 | D1 |  | ? | a reader's photograph, published | not live yet |
| 12-31 | D1 |  | ? | a reader's photograph, published | not live yet |
| 12-31 | E1 |  | ? | a reader's photograph, published | not live yet |
| 12-31 | F1 | The Comox Street Wingnut | Vancouver | a reader's photograph, published | [live](https://ancienttrees.app/vancouver/comox-street-wingnut) |
| 01-01 | G1 |  | ? | a reader's photograph, published | not live yet |
| 12-30 | H1 | per_015 (The Twin-Trunked Red Gum of Brown's Lake) | Perth | a reader's correction changed the page | - |
| 12-30 | I1 | The Wentworth Elms of Holyroodhouse | Edinburgh | a reader's correction changed the page | - |
| 12-31 | U | nan_001 (The Bodhi Tree of Wat Phra That Chae Haeng) | Nan | a reader's correction changed the page | - |
| 12-31 | J1 | tao_001 (The Stone Pine over the Taormina Terrace) | Taormina | a reader's correction changed the page | - |
| 12-31 | J1 | tao_001 (The Stone Pine over the Taormina Terrace) | Taormina | a reader's correction changed the page | - |
| 12-31 | B1 | Holm Oak | Wellington, Somerset | a reader's tree changed the page | - |
| 12-31 | K1 | Old Tjikko | Fulufjället | a reader's correction changed the page | - |
| 01-01 | L1 | enk_001 (The Tallest Tree in Ireland, Powerscourt) | Enniskerry | a reader's correction changed the page | - |
| 01-01 | L1 | enk_001 (The Tallest Tree in Ireland, Powerscourt) | Enniskerry | a reader's correction changed the page | - |
- From 36 readers: reader C 5, reader H 5, reader N 3, reader B1 2, reader C1 2, reader D1 2, reader I 2, reader J1 2, reader L 2, reader L1 2, reader M 2, reader O 2, reader Q 2, reader U 2, reader Z 2, reader A1 1, reader D 1, reader E 1, reader E1 1, reader F 1, reader F1 1, reader G 1, reader G1 1, reader H1 1, reader I1 1, reader J 1, reader K 1, reader K1 1, reader P 1, reader R 1, reader S 1, reader T 1, reader V 1, reader W 1, reader X 1, reader Y 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-31 | The Cloth-Wrapped Fig of Talat Noi | Bangkok | - | hold | - |
| 2026-12-31 | The Cloth-Wrapped Fig of Talat Noi | Bangkok | - | hold | - |
| 2026-12-31 | 05624366-2B07-4060-B955-7526240DC702 | Baarn | - | lead | - |
| 2026-12-30 | a tree we do not map | London | - | hold | - |
| 2026-12-30 | The Bonsai Ginkgo of Na Slupi | Prague | - | reject | - |
| 2026-12-30 | A tree in Amsterdam | - | - | lead | - |
| 2026-12-30 | 619AFC1B-242F-40C7-8D89-E8AE816C0DDF | Amsterdam | - | lead | - |
| 2026-12-30 | 9849D17A-0F30-47F9-8FDF-86E8ED27DDEB | Amsterdam | - | lead | - |
| 2026-12-30 | Old Man's Wood Beech, Bute Park | Cardiff | - | strip | - |
| 2026-12-30 | The Blackfriars Champion Plane | Cardiff | - | strip | - |
| 2026-12-30 | Farndon Yew | Farndon | - | approve | - |
| 2026-12-30 | Gresford Yew | Gresford | - | hold | - |
| 2026-12-30 | Horse Chestnut in Mountain Brook | - | - | hold | - |
| 2026-12-29 | El Palo Alto | Palo Alto | - | reject | - |
| 2026-12-29 | D46731C7-AB82-45FD-BE0D-C13E78665CCF | - | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** 99337, jardin, malvern, nott, perth, portland, sevill, wellington.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 2527 | 580 |
| unknown | 1349 | 323 |
| map | 757 | 332 |
| profile | 179 | 37 |
| feed | 109 | 33 |
| map/tree | 86 | 34 |
| my-trees | 76 | 23 |
| discover/more-near-you | 52 | 9 |
| discover/trending | 34 | 19 |
| mappa | 27 | 10 |
| feed/person | 27 | 11 |
| link | 26 | 18 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 52 | 9 |
| trending | 34 | 19 |
| cities | 31 | 26 |
| records | 24 | 19 |
| visitors | 15 | 13 |
| countries | 10 | 10 |
| species | 4 | 3 |
| best | 3 | 3 |
| lists | 2 | 2 |
| islands | 1 | 1 |

| Profile numbers page | Whose | Times | People |
|---|---|---:|---:|
| opened | mine | 16 | 8 |
| opened | other | 8 | 4 |
| species-mine | mine | 4 | 2 |
| popular | mine | 3 | 2 |
| oldest-near | mine | 2 | 2 |
| species-mine | other | 1 | 1 |
| oldest | mine | 1 | 1 |
| species-grey | mine | 1 | 1 |
| find-species | mine | 1 | 1 |
| species-all | mine | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-22 | 4 | 46 | 8.7% | 24.1 |
| 12-23 | 3 | 36 | 8.3% | 17.1 |
| 12-24 | 6 | 54 | 11.1% | 12.0 |
| 12-25 | 47 | 160 | 29.4% | 9.7 |
| 12-26 | 33 | 1096 | 3.0% | 7.9 |
| 12-27 | 22 | 956 | 2.3% | 7.6 |
| 12-28 | 9 | 76 | 11.8% | 20.6 |
| 12-29 | 5 | 68 | 7.4% | 26.1 |
| 12-30 | 2 | 78 | 2.6% | 12.7 |
| 12-31 *partial* | 2 | 42 | 4.8% | 18.6 |
| **window** | **133** | **2612** | **5.1%** | |
- Top queries (10d): ancient trees app (i91, p1); ancient trees (i151, p5); app ancient trees (i4, p1); ancient trees map (i7, p4); ancient tree (i66, p10)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-25 | 160 | 15 | 9.4% |
| 12-26 | 140 | 9 | 6.4% |
| 12-27 | 191 | 11 | 5.8% |
| 12-28 | 257 | 8 | 3.1% |
| 12-29 | 206 | 8 | 3.9% |
| 12-30 | 186 | 6 | 3.2% |
| 12-31 | - | - | 0.0% |
| **7 days** | **1140** | **57** | **5.0%** |
- Week before: 1297 impressions, 56 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.

**Reader photographs in a strip, live first, not yet looked at** (1)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 12-30 | The Bonsai Ginkgo of Na Slupi | Prague | `sightings_publish.py --unstrip aa12b94c-b845-47bf-bb0e-cf59bc9ad30a` |

Machine: 13 chain attempts yesterday, 13 got real work time (~76 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c103/i725); /app (c3/i33); /explore (c2/i53); /it (c2/i13); /oslo (c2/i10)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'alte bäume in der nähe' (i7, p7)
    - 'acient tree' (i4, p24)
    - 'abhorrent tree near me' (i2, p5)
    - '"remarkable ones"' (i1, p5)
    - 'aback tree near me' (i1, p5)
    - 'aberrant applewood near me' (i1, p3)
    - 'aberrant pine near me' (i1, p4)
    - 'abrupt alder near me' (i1, p3)
    - and 7 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 328 | 39 | 135 | 0.41 | 1 |
| Not yet rich | 891 | 105 | 633 | 0.71 | 7 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| fortingall | 0 | 100 | 0.0% | 17.7 | 1.0% | fortingall yew (i60, p12) |
| olympic-national-park | 0 | 81 | 0.0% | 9.1 | 3.0% | duncan cedar (i62, p5) |
| kantharpura | 0 | 79 | 0.0% | 8.3 | 3.4% | mahakali vad (i25, p9) |
| howrah | 0 | 69 | 0.0% | 11.0 | 2.2% | the great banyan (i11, p9) |
| charleston | 0 | 67 | 0.0% | 31.0 | 0.4% | angel oak (i7, p16) |
| barcelona | 0 | 63 | 0.0% | 6.7 | 4.3% | barcelona tree (i1, p4) |
| seville | 1 | 58 | 1.7% | 5.7 | 5.6% | how old (i2, p1) |
| copenhagen | 0 | 58 | 0.0% | 19.3 | 0.9% | where can you find trees (i11, p56) |
| london | 2 | 51 | 3.9% | 12.5 | 1.7% | oldest tree in city of london (i1, p98) |
| lisbon | 1 | 48 | 2.1% | 10.1 | 2.5% | arvore das lagrimas (i2, p91) |
| paris | 0 | 47 | 0.0% | 12.1 | 1.8% | arbres paris (i2, p7) |
| malaga | 0 | 38 | 0.0% | 18.4 | 0.9% | árboles históricos de málaga (i6, p83) |
| berlin | 0 | 33 | 0.0% | 13.8 | 1.4% | berlin tree (i2, p10) |
| kyoto | 1 | 32 | 3.1% | 5.7 | 5.7% | kyoto trees (i4, p5) |
| palermo | 0 | 29 | 0.0% | 7.1 | 3.9% | giardini reali palermo (i4, p4) |
| dartmoor | 0 | 25 | 0.0% | 8.8 | 3.1% | wistful oak near me (i1, p6) |
| tenerife | 0 | 21 | 0.0% | 17.0 | 1.0% | drago milenario (i3, p10) |
| munich | 0 | 21 | 0.0% | 6.4 | 4.6% | - |
| amsterdam | 0 | 21 | 0.0% | 2.7 | 12.3% | - |
| orchha | 0 | 19 | 0.0% | 4.1 | 7.9% | orchha famous tree (i3, p8) |
| maria-aurora | 0 | 18 | 0.0% | 8.8 | 3.1% | balete tree (i7, p10) |
| venice | 0 | 17 | 0.0% | 10.9 | 2.2% | are there trees in venice (i2, p6) |
| edinburgh | 0 | 17 | 0.0% | 7.6 | 3.7% | - |
| south-korea | 0 | 16 | 0.0% | 7.4 | 3.8% | common trees in korea (i2, p4) |
| kochi | 1 | 15 | 6.7% | 9.2 | 2.9% | ernakulam tree (i3, p4) |
| sources | 0 | 14 | 0.0% | 8.6 | 3.2% | significant tree register (i1, p35) |
| nice | 0 | 14 | 0.0% | 3.6 | 9.1% | nice tree (i1, p6) |
| lumbini | 1 | 13 | 7.7% | 5.8 | 5.5% | bodhi tree lumbini (i2, p2) |
| madrid | 1 | 13 | 7.7% | 5.8 | 5.3% | trees in madrid (i1, p5) |
| florence | 0 | 13 | 0.0% | 4.6 | 7.4% | florence tree (i1, p6) |
| east-hampton | 0 | 12 | 0.0% | 7.2 | 3.9% | ancient sourwood (i2, p9) |
| melbourne | 0 | 12 | 0.0% | 8.8 | 3.1% | - |
| porto | 1 | 11 | 9.1% | 5.3 | 6.5% | - |
| derby | 0 | 11 | 0.0% | 41.9 | 0.4% | boab prison tree (i3, p65) |
| rumskulla | 0 | 11 | 0.0% | 6.6 | 4.4% | rumskulla oak (i2, p9) |
| oslo | 2 | 10 | 20.0% | 8.5 | 3.2% | - |

- Plus 233 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, oahu, tokyo, new-york, brussels, dublin.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 19 people in 7 days, 7 of them got in afterwards.

## 2026-12-30 (previous UTC day)

**Today: 16 tree submissions and a feedback report arrived yesterday (1205 submissions of every kind in all); 62 accounts were opened yesterday (3517 accounts in all).**

**North star: 655 people have uploaded a tree or photo of their own (+78 this week); 157 of them did it on more than one day (+30). 1312 of 7168 trees have a photograph of their own (+165 this week); 1047 only a stock photo, 4809 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 157 | 49 |
| ... of which from search | every search engine | 28 | 13 |
| ... from Google | Google's recovery | 21 | 6 |
| ... from Bing | Bing | 0 | 1 |
| Website visitors who came back | people who stay | 42 | 18 |
| App downloads, iPhone (first-time) | people | 588 | 99 |
| App downloads, Android (new phones) | people | 302 | 174 |
| New accounts | people | 980 | 276 |
| Phones back within 30 days | people who stay | 625 of 1554 | 1371 of 3334 |
| Trees saved to Want to go | intent | 182 | 86 |
| Trees collected | goal 1: stood at a tree | 205 | 112 |
| Readers' contributions | data: trees, photos, corrections | 287 | 168 |
| Worth-it votes | one tap, not a contribution | 79 | 41 |
| Shares (app and web) | word of mouth, since 10-30 | 75 | 76 |
| Visits from a shared link | what sharing brings | 42 | 34 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | 8% | 14% of 44 |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | 15% | 24% of 29 | ... | ... |
| 14 Dec | 581 | ... | ... | ... | ... |
| 21 Dec | 909 | ... | ... | ... | ... |

**Quality**: Web orange, iOS red, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | green |
| Live | orange: 1 new error type(s), first "SyntaxError: failed to parse" in inline | green | green |
| Open bugs | green | green | red: 2 open, 1 found by people, 1 older than 7 days, oldest 16 days |

**Plus question** (27 answers, 0 new; 20 asked to be told; 15 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 13 |
| Seasonal alerts when trees are at their best | 12 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 5 |

**Fixed since 26 Dec: 17.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 30 Dec | iPhone | Adding a tree: once in the search of our trees there was no way back to adding a new one | a person | yes |
| 30 Dec | iPhone | Signing out in Settings and in again with another account landed in Settings instead of on the map | a person | yes |
| 30 Dec | iPhone | The sign-in screen led with the code while the mail leads with the magic link | a person | yes |
| 29 Dec | Web | Every deploy stopped: Buenos Aires' pepper tree carried a second Latin name, and preflight did not count app-only trees | code review | yes |
| 29 Dec | Web | Feed photographs that failed to load once stayed a question mark | a person | yes |
| 29 Dec | iPhone | A notification about two new trees opened Activity, which had no row for either tree; tapped with Activity open it looked like nothing ha... | a person | yes |
| 29 Dec | iPhone | A tree saved in the app never reached us with its photograph: an age longer than 60 characters made the database refuse the whole tree on... | a person | yes |
| 29 Dec | iPhone | Searching a place near by on the map showed No trees mapped here yet until the map got there | a person | yes |
| 28 Dec | iPhone | New from visitors on Discover shows a sign instead of the tree | a person | yes |
| 28 Dec | Android | Android: pulling down on the Feed or Discover showed nothing: the refresh spinner turned behind the pinned header | a person | yes |
| 28 Dec | iPhone | Tree page opened from a map pin on iPhone: its three buttons stood 6 points above the screen's edge, over the home indicator, instead of 40 | a person | yes |
| 28 Dec | iPhone | A photograph on a tree's page opened full screen on the first of the gallery, not on the one tapped or pinched (swiped hero, Seasons tile... | a person | yes |

And 5 more (data/code-audit.json, data/crash-fixes.json).

**Open for you: nothing.** Feedback handled and recorded: 213 (`python3 scripts/feedback.py`). Reader judge: 186 agent minutes yesterday, 587 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 11 | 81 | 41 | 22 | 15 | 16 | 9 | **195** |
| Google clicks | 6 | 47 | 33 | 22 | 9 | 5 | 2 | **124** |
| Bing clicks | 8 | 15 | 9 | 11 | 8 | 8 | – | **59** |
| iPhone downloads | 22 | 396 | 90 | 31 | 25 | 13 | – | **577** |
| Android first opens | 18 | 135 | 76 | 32 | 14 | 20 | 13 | **308** |
| New accounts | 64 | 474 | 191 | 85 | 48 | 56 | 62 | **980** |

*Using*

| | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 178 | 489 | 297 | 218 | 162 | 166 | 169 | **1340** |
| Android app phones | 46 | 197 | 142 | 92 | 69 | 72 | 57 | **528** |
| Trees opened in the app | 396 | 1690 | 1254 | 684 | 473 | 443 | 597 | **5537** |
| Saves | 16 | 77 | 24 | 31 | 23 | 9 | 2 | **182** |
| Trees collected | 14 | 18 | 19 | 14 | 20 | 9 | 18 | **112** |

*Giving*

| | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 11 | 24 | 22 | 12 | 9 | 21 | 16 | **115** |
| Website photos | 0 | 0 | 0 | 0 | 2 | 0 | 0 | **2** |
| iPhone photos | 21 | 31 | 38 | 20 | 15 | 18 | 28 | **171** |
| Android photos | 6 | 10 | 8 | 10 | 15 | 15 | 5 | **69** |
| Tree notes | 8 | 13 | 14 | 11 | 5 | 10 | 6 | **67** |
| Photo likes | 11 | 29 | 13 | 14 | 7 | 12 | 33 | **119** |
| New ambassadors | 2 | 3 | 2 | 0 | 0 | 0 | 0 | **7** |

*Telling us*

| | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | 12-30 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 0 | 0 | 1 | 0 | 0 | **1** |
| Correction on a tree | 1 | 1 | 1 | 2 | 1 | 1 | 2 | **9** |
| Pin moved | 1 | 6 | 1 | 0 | 3 | 1 | 2 | **14** |
| Report on a tree | 0 | 0 | 2 | 0 | 1 | 0 | 0 | **3** |
| Collected far from our pin | 0 | 2 | 0 | 0 | 0 | 0 | 0 | **2** |
| Worth-it votes | 10 | 13 | 9 | 11 | 9 | 13 | 14 | **79** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| Play Store reviews | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect** (3 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-30 | A | A tree in Amsterdam (2 photos) | - | - | - | hold | - |
| 2026-12-30 | B | The Hidden Corsican Grove of Westbourne | - | Corsican Pine | - | hold | - |
| 2026-12-30 | B | Douglas Fir in Bournemouth | - | Douglas Fir | - | hold | - |
- From 2 readers: reader B 2, reader A 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-30)

- 12-30: in the digest, `ask_hidde.py`: is this send the Gresford Yew or a younger yew beside it? A yes puts them back in the queue. If it is the Yew, the look up the trunk should probably take the lead from the posed group shot.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-29 | C | The Pepper Tree of Eighth Street | Petaluma | a reader's photograph, published | [live](https://ancienttrees.app/petaluma/pepper-tree-of-eighth-street) |
| 12-29 | D |  | ? | a reader's photograph, published | not live yet |
| 12-29 | E |  | ? | a reader's photograph, published | not live yet |
| 12-29 | F |  | ? | a reader's photograph, published | not live yet |
| 12-29 | G |  | ? | a reader's photograph, published | not live yet |
| 12-29 | H |  | ? | a reader's photograph, published | not live yet |
| 12-29 | H |  | ? | a reader's photograph, published | not live yet |
| 12-29 | I |  | ? | a reader's photograph, published | not live yet |
| 12-29 | H |  | ? | a reader's photograph, published | not live yet |
| 12-29 | J |  | ? | a reader's photograph, published | not live yet |
| 12-29 | J |  | ? | a reader's photograph, published | not live yet |
| 12-29 | K |  | ? | a reader's photograph, published | not live yet |
| 12-29 | L |  | ? | a reader's photograph, published | not live yet |
| 12-29 | M | Cathedral Precincts Baobab Plane | Canterbury | a reader's photograph, published | [live](https://ancienttrees.app/canterbury/cathedral-precincts-baobab-plane) |
| 12-29 | N | The Magnolia of Via Corsini | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/magnolia-of-via-corsini) |
| 12-29 | O |  | ? | a reader's photograph, published | not live yet |
| 12-29 | P |  | ? | a reader's photograph, published | not live yet |
| 12-29 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-29 | N | The Twin Planes of the Eleven Fountains | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/twin-planes-of-the-eleven-fountains) |
| 12-29 | R | The Southover Grange Mulberry | Lewes | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lewes/southover-grange-mulberry) |
| 12-29 | R | The Southover Grange Mulberry | Lewes | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lewes/southover-grange-mulberry) |
| 12-29 | S |  | ? | a reader's photograph, published | not live yet |
| 12-29 | T | The Roadside Banyan of Garden Road | Hong Kong | a reader's photograph, published | [live](https://ancienttrees.app/hong-kong/roadside-banyan-of-garden-road) |
| 12-29 | N | The Cork Oak of the Orangery | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/cork-oak-of-the-orangery) |
| 12-29 | U | The clipped yews of St Mary's, Painswick | Painswick | a reader's photograph, published | [live](https://ancienttrees.app/painswick/clipped-yews-of-st-marys-painswick) |
| 12-29 | V |  | ? | a reader's photograph, published | not live yet |
| 12-29 | W |  | ? | a reader's photograph, published | not live yet |
| 12-29 | X |  | ? | a reader's photograph, published | not live yet |
| 12-29 | B |  | ? | a reader's photograph, published | not live yet |
| 12-29 | B |  | ? | a reader's photograph, published | not live yet |
| 12-29 | Y |  | ? | a reader's photograph, published | not live yet |
| 12-29 | Z |  | ? | a reader's photograph, published | not live yet |
| 12-30 | A1 | The Bunya Pine with Branches to the Ground | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/bunya-pine-with-branches-to-the-ground) |
| 12-30 | A1 | The Whomping Willow Coral Tree | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/whomping-willow-coral-tree) |
| 12-30 | A1 | The Montezuma Cypress of Fern Gully | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/montezuma-cypress-of-fern-gully) |
| 12-30 | A1 | The Leaning Fig over the Boardwalk | Melbourne | a reader's photograph, published | [live](https://ancienttrees.app/melbourne/leaning-fig-over-the-boardwalk) |
| 12-30 | A1 | The Water Gum that Reaches Out | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/water-gum-that-reaches-out) |
| 12-30 | B1 | The Six-stemmed Plane of St Michael's | Christchurch | a reader's photograph, published | [live](https://ancienttrees.app/christchurch/six-stemmed-plane-of-st-michaels) |
| 12-30 | C1 | The Camphor of Atsuta Shrine | Nagoya | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/nagoya/camphor-of-atsuta-shrine) |
| 12-30 | Z | The Party Tree | Matamata | a reader's photograph, published | [live](https://ancienttrees.app/matamata/party-tree) |
| 12-30 | D1 |  | ? | a reader's photograph, published | not live yet |
| 12-30 | E1 | The Bonsai Ginkgo of Na Slupi | Prague | a reader's photograph, published | [live](https://ancienttrees.app/prague/bonsai-ginkgo-of-na-slupi) |
| 12-30 | F1 |  | ? | a reader's photograph, published | not live yet |
| 12-30 | G1 |  | ? | a reader's photograph, published | not live yet |
| 12-30 | H1 | The Siamese Kauri | Coromandel Forest Park | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/coromandel-forest-park/siamese-kauri) |
| 12-30 | E1 | The Oak of Dienzenhofer Gardens | Prague | a reader's photograph, published | [live](https://ancienttrees.app/prague/oak-of-dienzenhofer-gardens) |
| 12-30 | E1 | The Bonsai Ginkgo of Na Slupi | Prague | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/prague/bonsai-ginkgo-of-na-slupi) |
| 12-30 | F1 |  | ? | a reader's photograph, published | not live yet |
| 12-30 | E1 | The Plane of Kinsky Garden | Prague | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/prague/plane-of-kinsky-garden) |
| 12-30 | E1 | The Plane of Kinsky Garden | Prague | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/prague/plane-of-kinsky-garden) |
| 12-30 | I1 |  | ? | a reader's photograph, published | not live yet |
| 12-30 | J1 | Old Man's Wood Beech, Bute Park | Cardiff | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cardiff/old-mans-wood-beech-bute-park) |
| 12-30 | K1 |  | ? | a reader's photograph, published | not live yet |
| 12-30 | K1 |  | ? | a reader's photograph, published | not live yet |
| 12-30 | K1 |  | ? | a reader's photograph, published | not live yet |
| 12-30 | J1 | The Blackfriars Champion Plane | Cardiff | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cardiff/blackfriars-champion-plane) |
| 12-30 | L1 | Farndon Yew | Farndon | a reader's photograph, published | [live](https://ancienttrees.app/farndon/farndon-yew) |
| 12-30 | M | The Churchyard Beech of Rye | Rye | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rye/churchyard-beech-of-rye) |
| 12-30 | L1 | The Acton Park Sweet Chestnut | Wrexham | a reader's photograph, published | [live](https://ancienttrees.app/wrexham/acton-park-sweet-chestnut) |
| 12-30 | I1 | The Restormel Sessile Oak | Lostwithiel | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lostwithiel/restormel-sessile-oak) |
| 12-30 | V |  | ? | a reader's photograph, published | not live yet |
| 12-30 | M1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | R | The Southover Grange Mulberry | Lewes | a reader's correction changed the page | - |
| 12-30 | I | per_015 (The Twin-Trunked Red Gum of Brown's Lake) | Perth | a reader's correction changed the page | - |
| 12-30 | N1 | The Wentworth Elms of Holyroodhouse | Edinburgh | a reader's correction changed the page | - |
- From 39 readers: reader A1 5, reader E1 5, reader H 3, reader K1 3, reader N 3, reader R 3, reader B 2, reader F1 2, reader I 2, reader I1 2, reader J 2, reader J1 2, reader L1 2, reader M 2, reader V 2, reader Z 2, reader B1 1, reader C 1, reader C1 1, reader D 1, reader D1 1, reader E 1, reader F 1, reader G 1, reader G1 1, reader H1 1, reader K 1, reader L 1, reader M1 1, reader N1 1, reader O 1, reader P 1, reader Q 1, reader S 1, reader T 1, reader U 1, reader W 1, reader X 1, reader Y 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-30 | a tree we do not map | London | - | hold | - |
| 2026-12-30 | The Bonsai Ginkgo of Na Slupi | Prague | - | reject | - |
| 2026-12-30 | A tree in Amsterdam | - | - | lead | - |
| 2026-12-30 | 619AFC1B-242F-40C7-8D89-E8AE816C0DDF | Amsterdam | - | lead | - |
| 2026-12-30 | 9849D17A-0F30-47F9-8FDF-86E8ED27DDEB | Amsterdam | - | lead | - |
| 2026-12-30 | Old Man's Wood Beech, Bute Park | Cardiff | - | strip | - |
| 2026-12-30 | The Blackfriars Champion Plane | Cardiff | - | strip | - |
| 2026-12-30 | Farndon Yew | Farndon | - | approve | - |
| 2026-12-30 | Gresford Yew | Gresford | - | hold | - |
| 2026-12-30 | Horse Chestnut in Mountain Brook | - | - | hold | - |
| 2026-12-29 | El Palo Alto | Palo Alto | - | reject | - |
| 2026-12-29 | D46731C7-AB82-45FD-BE0D-C13E78665CCF | - | - | hold | - |
| 2026-12-29 | Pedunculate Oak | - | 218% girth | hold | - |
| 2026-12-29 | The Valley Oak of O'Hair Park | Novato | - | reject | - |
| 2026-12-29 | The Irish Yew of West Cliff Baptist Ch | Bournemouth | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** lisle illinois, london, suncheon, toronto, utr.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 2452 | 560 |
| unknown | 1360 | 338 |
| map | 754 | 339 |
| profile | 167 | 36 |
| feed | 93 | 30 |
| map/tree | 86 | 35 |
| my-trees | 63 | 23 |
| discover/more-near-you | 62 | 11 |
| discover/trending | 34 | 17 |
| link | 29 | 20 |
| feed/person | 26 | 9 |
| mappa | 26 | 9 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 62 | 11 |
| trending | 34 | 17 |
| cities | 31 | 26 |
| records | 24 | 21 |
| visitors | 13 | 12 |
| countries | 9 | 9 |
| species | 4 | 3 |
| best | 3 | 3 |
| lists | 1 | 1 |

| Profile numbers page | Whose | Times | People |
|---|---|---:|---:|
| opened | mine | 12 | 6 |
| opened | other | 4 | 2 |
| oldest-near | mine | 2 | 2 |
| popular | mine | 2 | 1 |
| species-mine | other | 1 | 1 |
| oldest | mine | 1 | 1 |
| species-mine | mine | 1 | 1 |
| species-grey | mine | 1 | 1 |
| find-species | mine | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-21 | 4 | 33 | 12.1% | 26.0 |
| 12-22 | 4 | 46 | 8.7% | 24.1 |
| 12-23 | 3 | 36 | 8.3% | 17.1 |
| 12-24 | 6 | 54 | 11.1% | 12.0 |
| 12-25 | 47 | 160 | 29.4% | 9.7 |
| 12-26 | 33 | 1096 | 3.0% | 7.9 |
| 12-27 | 22 | 956 | 2.3% | 7.6 |
| 12-28 | 9 | 76 | 11.8% | 20.6 |
| 12-29 | 5 | 68 | 7.4% | 26.1 |
| 12-30 *partial* | 2 | 41 | 4.9% | 9.5 |
| **window** | **135** | **2566** | **5.3%** | |
- Top queries (10d): ancient trees app (i86, p1); ancient trees (i145, p5); app ancient trees (i4, p1); ancient trees map (i7, p4); ancient tree (i65, p10)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-24 | 155 | 8 | 5.2% |
| 12-25 | 160 | 15 | 9.4% |
| 12-26 | 140 | 9 | 6.4% |
| 12-27 | 191 | 11 | 5.8% |
| 12-28 | 257 | 8 | 3.1% |
| 12-29 | 206 | 8 | 3.9% |
| 12-30 | - | - | 0.0% |
| **7 days** | **1109** | **59** | **5.3%** |
- Week before: 1410 impressions, 54 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.

**Photographs the night run approved** (82; the last column undoes one)

| Day | Tree | Where | Overrule |
|---|---|---|---|
| 12-29 | The Mesquite at the La Pona Car Park | Aguascalientes | `photo_apply.py hold ags_001` |
| 12-29 | The Mesquite with a Pepper Tree in Its Trunk | Aguascalientes | `photo_apply.py hold ags_002` |
| 12-29 | The Mesquite a Ranger Saved from Fire | Aguascalientes | `photo_apply.py hold ags_003` |
| 12-29 | The Red Beech of Tutakakahikura | Akaroa | `photo_apply.py hold akr_007` |
| 12-29 | The Himalayan Cedar of Antony | Antony | `photo_apply.py hold aty_001` |
| 12-29 | The Six Planes of Asnières | Asnières-sur-Seine | `photo_apply.py hold asn_001` |
| 12-29 | The Lime of the Grande Pelouse | Boulogne-Billancourt | `photo_apply.py hold blb_001` |
| 12-29 | The Catalpa of the Rothschild Park | Boulogne-Billancourt | `photo_apply.py hold blb_002` |
| 12-29 | The Oriental Plane of the Rothschild Park | Boulogne-Billancourt | `photo_apply.py hold blb_003` |
| 12-29 | The Bamboo-Leaved Oak of the Arboretum | Chatenay-Malabry | `photo_apply.py hold cma_006` |
| 12-29 | The Cathedral Plane | Christchurch | `photo_apply.py hold chc_014` |
| 12-29 | The Macrocarpa of the Botanic Gardens | Christchurch | `photo_apply.py hold chc_018` |
| 12-29 | The Macrocarpa at New Brighton Pier | Christchurch | `photo_apply.py hold chc_021` |
| 12-29 | Árbol Milenario de Concá | Concá | `photo_apply.py hold con_001` |
| 12-29 | The Lime of Czarny Potok | Czarny Potok | `photo_apply.py hold czp_001` |
| 12-29 | Dąb Słowianin (the Slavian Oak) | Dębina | `photo_apply.py hold dbn_001` |
| 12-29 | Dab Grot (the Grot Oak) | Deblin | `photo_apply.py hold deb_001` |
| 12-29 | The Phillyrea of Fontenay-aux-Roses | Fontenay-aux-Roses | `photo_apply.py hold fxr_001` |
| 12-29 | The Bald Cypress of Garches | Garches | `photo_apply.py hold gch_001` |
| 12-29 | Dąb Bolko (the Bolko Oak) | Hniszów | `photo_apply.py hold hnz_001` |
| 12-29 | The Maryna Poplar (Topola Maryna) | Karczew | `photo_apply.py hold krz_001` |
| 12-29 | The Studencka Plane | Krakow | `photo_apply.py hold kra_011` |
| 12-29 | The Powroznicza Red Oak | Krakow | `photo_apply.py hold kra_018` |
| 12-29 | The Powroznicza Honey Locust | Krakow | `photo_apply.py hold kra_019` |
| 12-29 | The Kosciuszki Silver Lime | Krakow | `photo_apply.py hold kra_020` |
| 12-29 | The Daszynskiego Lime | Krakow | `photo_apply.py hold kra_021` |
| 12-29 | The Wola Justowska Oak | Krakow | `photo_apply.py hold kra_031` |
| 12-29 | The Botanical Garden Hungarian Oak | Krakow | `photo_apply.py hold kra_032` |
| 12-29 | The Botanical Garden Cycad | Krakow | `photo_apply.py hold kra_034` |
| 12-29 | Cis Bolko (the Bolko Yew) | Książ | `photo_apply.py hold ksz_001` |
| 12-29 | Ceiba de Hernán Cortés | La Antigua | `photo_apply.py hold lat_001` |
| 12-29 | The Great Plane of Villeneuve-l'Étang | Marnes-la-Coquette | `photo_apply.py hold mrn_001` |
| 12-29 | El Árbol de los Chicles | Mexico City | `photo_apply.py hold mex_015` |
| 12-29 | The Stubborn Mazur (Dąb Uparty Mazur) | Młock | `photo_apply.py hold mlk_001` |
| 12-29 | The Oak of Avenida Múnich | Monterrey | `photo_apply.py hold mry_001` |
| 12-29 | The California Nutmeg of Nanterre | Nanterre | `photo_apply.py hold nnt_001` |
| 12-29 | The Coquitos of Jalatlaco | Oaxaca | `photo_apply.py hold oax_003` |
| 12-29 | Pata de Elefante | Pachuca | `photo_apply.py hold pch_001` |
| 12-29 | The Perkun Oak | Pisz Forest | `photo_apply.py hold psz_001` |
| 12-29 | The Treehouse Oak of Saltram | Plymouth | `photo_apply.py hold ply_001` |
| 12-29 | The Twisted Chestnut of Saltram | Plymouth | `photo_apply.py hold ply_002` |
| 12-29 | The Dominik Oak | Poleski National Park | `photo_apply.py hold pnp_001` |
| 12-29 | The Citadel Defenders' Oak | Poznan | `photo_apply.py hold poz_007` |
| 12-29 | The Chuikov Oak | Poznan | `photo_apply.py hold poz_008` |
| 12-29 | Krzysztof the Oak | Poznan | `photo_apply.py hold poz_010` |
| 12-29 | The Black Poplar of the Île de Puteaux | Puteaux | `photo_apply.py hold pux_001` |
| 12-29 | Árbol de la Amistad | Querétaro | `photo_apply.py hold qro_001` |
| 12-29 | The Insurgents' Linden (Lipa Powstańców) | Radomsko | `photo_apply.py hold rad_001` |
| 12-29 | Lech's Oak | Rogalin | `photo_apply.py hold rog_001` |
| 12-29 | Rus's Oak | Rogalin | `photo_apply.py hold rog_002` |
| 12-29 | The Cedar of Marengo | Rueil-Malmaison | `photo_apply.py hold rml_001` |
| 12-29 | The Straight Oak of Malmaison Forest | Rueil-Malmaison | `photo_apply.py hold rml_002` |
| 12-29 | The Cedar of the Trocadéro Garden | Saint-Cloud | `photo_apply.py hold scl_001` |
| 12-29 | The Oak of the Jardin du Piqueur | Saint-Cloud | `photo_apply.py hold scl_002` |
| 12-29 | The Old Olive of Mission San Javier | San Javier | `photo_apply.py hold sjv_001` |
| 12-29 | El Hijo del Tule | Santa María del Tule | `photo_apply.py hold tul_002` |
| 12-29 | The Empress Tree of Sèvres | Sèvres | `photo_apply.py hold svr_001` |
| 12-29 | The Terap Nasi of the 14th Century Walk | Singapore | `photo_apply.py hold sgp_005` |
| 12-29 | The Mangrove Apples of Chek Jawa | Singapore | `photo_apply.py hold sgp_007` |
| 12-29 | The Earpod Tree of Fort Canning | Singapore | `photo_apply.py hold sgp_010` |
| 12-29 | The Sausage Tree of the Sundial Garden | Singapore | `photo_apply.py hold sgp_011` |
| 12-29 | The Saga Tree of the Tanglin Entrance | Singapore | `photo_apply.py hold sgp_016` |
| 12-29 | The West Indian Locust Tree of Corner House | Singapore | `photo_apply.py hold sgp_025` |
| 12-29 | The Penaga Laut of the Botany Centre | Singapore | `photo_apply.py hold sgp_029` |
| 12-29 | The Marsh Pulai of Lawn H | Singapore | `photo_apply.py hold sgp_033` |
| 12-29 | Sosna Rzepicha | Sulechów | `photo_apply.py hold sul_002` |
| 12-29 | The Planes of the American Cemetery | Suresnes | `photo_apply.py hold sns_001` |
| 12-29 | The Olive Trees of the Santa Ana Atrium | Tzintzuntzan | `photo_apply.py hold tzi_001` |
| 12-29 | The Great Spruce of Stadsskogen | Uppsala | `photo_apply.py hold upp_002` |
| 12-29 | The Poplar of the Defenders | Warsaw | `photo_apply.py hold war_002` |
| 12-29 | Ciechomski's Pear | Warsaw | `photo_apply.py hold war_005` |
| 12-29 | The Royal Oaks of Lazienki | Warsaw | `photo_apply.py hold war_006` |
| 12-29 | The Szustra Oaks | Warsaw | `photo_apply.py hold war_009` |
| 12-29 | The Oak of Palac Szustra | Warsaw | `photo_apply.py hold war_020` |
| 12-29 | The Oak of Skwer Ziemi Aniolow | Warsaw | `photo_apply.py hold war_021` |
| 12-29 | The White Poplar of Park Zaslawa Malickiego | Warsaw | `photo_apply.py hold war_023` |
| 12-29 | The Silver Maple of Park Zaslawa Malickiego | Warsaw | `photo_apply.py hold war_025` |
| 12-29 | The Columnar Oaks of Łowicka | Warsaw | `photo_apply.py hold war_040` |
| 12-29 | The Piotr Wlast Oak | Wroclaw | `photo_apply.py hold wro_003` |
| 12-29 | The Sołtys Oak | Wroclaw | `photo_apply.py hold wro_007` |
| 12-29 | The Cathedral Plane | Wroclaw | `photo_apply.py hold wro_011` |
| 12-29 | The Zarzecze Plane Tree | Zarzecze | `photo_apply.py hold zrz_001` |

**Reader photographs in a strip, live first, not yet looked at** (1)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 12-30 | The Bonsai Ginkgo of Na Slupi | Prague | `sightings_publish.py --unstrip aa12b94c-b845-47bf-bb0e-cf59bc9ad30a` |

Machine: 11 chain attempts yesterday, 11 got real work time (~127 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c103/i694); /app (c3/i33); /explore (c2/i53); /it (c2/i14); /oslo (c2/i9)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'alte bäume in der nähe' (i7, p7)
    - 'acient tree' (i4, p24)
    - 'abhorrent tree near me' (i2, p5)
    - '"remarkable ones"' (i1, p5)
    - 'aback tree near me' (i1, p5)
    - 'aberrant applewood near me' (i1, p3)
    - 'aberrant pine near me' (i1, p4)
    - 'abrupt alder near me' (i1, p3)
    - and 8 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 323 | 37 | 130 | 0.40 | 1 |
| Not yet rich | 877 | 104 | 616 | 0.70 | 8 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| fortingall | 0 | 95 | 0.0% | 15.5 | 1.2% | fortingall yew (i59, p13) |
| olympic-national-park | 0 | 81 | 0.0% | 9.1 | 3.0% | duncan cedar (i62, p5) |
| kantharpura | 0 | 79 | 0.0% | 8.3 | 3.4% | mahakali vad (i25, p9) |
| howrah | 0 | 69 | 0.0% | 11.0 | 2.2% | the great banyan (i11, p9) |
| charleston | 0 | 64 | 0.0% | 28.5 | 0.5% | angel oak (i7, p16) |
| barcelona | 0 | 64 | 0.0% | 6.6 | 4.4% | barcelona tree (i1, p4) |
| copenhagen | 0 | 58 | 0.0% | 19.3 | 0.9% | where can you find trees (i11, p56) |
| seville | 1 | 56 | 1.8% | 5.7 | 5.6% | how old (i2, p1) |
| london | 2 | 51 | 3.9% | 12.5 | 1.7% | oldest tree in city of london (i1, p98) |
| lisbon | 1 | 49 | 2.0% | 11.9 | 1.8% | arvore das lagrimas (i2, p91) |
| paris | 1 | 49 | 2.0% | 13.4 | 1.5% | arbres paris (i2, p7) |
| malaga | 0 | 39 | 0.0% | 20.4 | 0.8% | árboles históricos de málaga (i7, p85) |
| kyoto | 1 | 33 | 3.0% | 5.7 | 5.5% | kyoto trees (i4, p5) |
| berlin | 0 | 33 | 0.0% | 11.4 | 2.0% | berlin tree (i2, p10) |
| palermo | 0 | 29 | 0.0% | 7.1 | 3.9% | giardini reali palermo (i4, p4) |
| dartmoor | 0 | 25 | 0.0% | 8.8 | 3.1% | wistful oak near me (i1, p6) |
| tenerife | 0 | 21 | 0.0% | 17.0 | 1.0% | drago milenario (i3, p10) |
| munich | 0 | 21 | 0.0% | 6.4 | 4.6% | - |
| amsterdam | 0 | 21 | 0.0% | 2.7 | 12.3% | - |
| orchha | 0 | 19 | 0.0% | 4.1 | 7.9% | orchha famous tree (i3, p8) |
| maria-aurora | 0 | 18 | 0.0% | 8.8 | 3.1% | balete tree (i7, p10) |
| venice | 0 | 17 | 0.0% | 10.9 | 2.2% | are there trees in venice (i2, p6) |
| edinburgh | 0 | 17 | 0.0% | 7.6 | 3.7% | - |
| south-korea | 0 | 16 | 0.0% | 7.4 | 3.8% | common trees in korea (i2, p4) |
| kochi | 1 | 15 | 6.7% | 9.2 | 2.9% | ernakulam tree (i3, p4) |
| sources | 0 | 15 | 0.0% | 8.7 | 3.2% | significant tree register (i1, p35) |
| nice | 0 | 14 | 0.0% | 3.6 | 9.1% | nice tree (i1, p6) |
| madrid | 1 | 13 | 7.7% | 5.8 | 5.3% | trees in madrid (i1, p5) |
| lumbini | 1 | 12 | 8.3% | 5.7 | 5.7% | bodhi tree lumbini (i2, p2) |
| east-hampton | 0 | 12 | 0.0% | 7.2 | 3.9% | ancient sourwood (i2, p9) |
| florence | 0 | 12 | 0.0% | 4.9 | 7.1% | florence tree (i1, p6) |
| melbourne | 0 | 12 | 0.0% | 8.8 | 3.1% | - |
| porto | 1 | 11 | 9.1% | 5.3 | 6.5% | - |
| derby | 0 | 11 | 0.0% | 41.9 | 0.4% | boab prison tree (i3, p65) |
| rumskulla | 0 | 11 | 0.0% | 6.6 | 4.4% | rumskulla oak (i2, p9) |

- Plus 234 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, oahu, tokyo, new-york, brussels, dublin.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 18 people in 7 days, 6 of them got in afterwards.

## 2026-12-29 (previous UTC day)

**Today: 21 tree submissions and 3 feedback reports arrived yesterday (1189 submissions of every kind in all); 57 accounts were opened yesterday (3458 accounts in all).**

**North star: 649 people have uploaded a tree or photo of their own (+77 this week); 154 of them did it on more than one day (+28). 1294 of 7079 trees have a photograph of their own (+156 this week); 1019 only a stock photo, 4766 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 160 | 47 |
| ... of which from search | every search engine | 28 | 13 |
| ... from Google | Google's recovery | 22 | 5 |
| ... from Bing | Bing | 0 | 1 |
| Website visitors who came back | people who stay | 38 | 22 |
| App downloads, iPhone (first-time) | people | 586 | 101 |
| App downloads, Android (new phones) | people | 299 | 205 |
| New accounts | people | 959 | 301 |
| Phones back within 30 days | people who stay | 734 of 1891 | 2461 of 6461 |
| Trees saved to Want to go | intent | 188 | 86 |
| Trees collected | goal 1: stood at a tree | 182 | 115 |
| Readers' contributions | data: trees, photos, corrections | 268 | 169 |
| Worth-it votes | one tap, not a contribution | 70 | 40 |
| Shares (app and web) | word of mouth, since 10-30 | 81 | 100 |
| Visits from a shared link | what sharing brings | 46 | 31 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | 8% | 14% of 44 |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | 15% | 24% of 29 | ... | ... |
| 14 Dec | 581 | ... | ... | ... | ... |
| 21 Dec | 909 | ... | ... | ... | ... |

**Quality**: Web orange, iOS red, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | green |
| Live | orange: 2 new error type(s), first "SyntaxError: Unexpected end of input" in /js/9335b5354c4fd3e3.js | green | green |
| Open bugs | green | green | red: 2 open, 1 found by people, 1 older than 7 days, oldest 15 days |

**Plus question** (27 answers, 0 new; 19 asked to be told; 15 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 13 |
| Seasonal alerts when trees are at their best | 12 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 5 |

**Fixed since 26 Dec: 15.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 29 Dec | Web | Every deploy stopped: Buenos Aires' pepper tree carried a second Latin name, and preflight did not count app-only trees | code review | yes |
| 29 Dec | Web | Feed photographs that failed to load once stayed a question mark | a person | yes |
| 29 Dec | iPhone | A notification about two new trees opened Activity, which had no row for either tree; tapped with Activity open it looked like nothing ha... | a person | yes |
| 29 Dec | iPhone | A tree saved in the app never reached us with its photograph: an age longer than 60 characters made the database refuse the whole tree on... | a person | yes |
| 29 Dec | iPhone | Searching a place near by on the map showed No trees mapped here yet until the map got there | a person | yes |
| 28 Dec | iPhone | New from visitors on Discover shows a sign instead of the tree | a person | yes |
| 28 Dec | Android | Android: pulling down on the Feed or Discover showed nothing: the refresh spinner turned behind the pinned header | a person | yes |
| 28 Dec | iPhone | Tree page opened from a map pin on iPhone: its three buttons stood 6 points above the screen's edge, over the home indicator, instead of 40 | a person | yes |
| 28 Dec | iPhone | A photograph on a tree's page opened full screen on the first of the gallery, not on the one tapped or pinched (swiped hero, Seasons tile... | a person | yes |
| 28 Dec | iPhone | Deleting an account can end in 'That did not work. Nothing was deleted.' although the account is gone: the phones say it whenever no clea... | a person | yes |
| 28 Dec | Android | Android: the sign-in link opened from a mail app made a second copy of the app; that one was signed in, and the first still asked for a c... | code review | yes |
| 28 Dec | iPhone | A notification about a new follower came the next morning although it was already seen in Activity the evening before | a person | yes |

And 3 more (data/code-audit.json, data/crash-fixes.json).

**Open for you** (2; everything else handled and recorded, 210 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 3277 | your call | a reader's thanks after their Petaluma pepper tree went live; nothing to act on, no reply drafted |
| feedback 3283 | your call | mail reply on mol_001: asks about a girth or age formula and weighs the ambassador role; suggested reply in drafts/reply-reader-3283-2026-12-29.md |

Reader judge: 172 agent minutes yesterday, 514 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 13 | 11 | 81 | 41 | 22 | 15 | 16 | **199** |
| Google clicks | 3 | 6 | 47 | 33 | 22 | 9 | 5 | **125** |
| Bing clicks | 3 | 8 | 15 | 9 | 11 | 8 | – | **54** |
| iPhone downloads | 11 | 22 | 396 | 90 | 31 | 25 | – | **575** |
| Android first opens | 7 | 18 | 135 | 76 | 32 | 14 | 20 | **302** |
| iPhone deletions | 1 | 4 | 4 | 6 | 1 | 3 | – | **19** |
| New accounts | 40 | 64 | 474 | 191 | 85 | 48 | 57 | **959** |

*Using*

| | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 157 | 178 | 489 | 297 | 216 | 162 | 165 | **1341** |
| Android app phones | 45 | 46 | 197 | 142 | 92 | 68 | 72 | **518** |
| Trees opened in the app | 353 | 396 | 1690 | 1254 | 684 | 473 | 443 | **5293** |
| Saves | 4 | 16 | 77 | 24 | 31 | 23 | 13 | **188** |
| Trees collected | 5 | 14 | 18 | 19 | 14 | 20 | 9 | **99** |

*Giving*

| | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 7 | 11 | 24 | 22 | 12 | 9 | 21 | **106** |
| Website photos | 1 | 0 | 0 | 0 | 0 | 2 | 0 | **3** |
| iPhone photos | 9 | 21 | 31 | 38 | 20 | 15 | 18 | **152** |
| Android photos | 2 | 6 | 10 | 8 | 10 | 15 | 16 | **67** |
| Tree notes | 5 | 8 | 13 | 14 | 11 | 5 | 11 | **67** |
| Photo likes | 3 | 11 | 29 | 13 | 14 | 7 | 13 | **90** |
| New ambassadors | 0 | 2 | 3 | 2 | 0 | 0 | 0 | **7** |

*Telling us*

| | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | 12-29 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 0 | 0 | 0 | 1 | 1 | **2** |
| Correction on a tree | 0 | 1 | 1 | 1 | 2 | 1 | 1 | **7** |
| Pin moved | 0 | 1 | 6 | 1 | 0 | 3 | 1 | **12** |
| Report on a tree | 0 | 0 | 0 | 2 | 0 | 1 | 0 | **3** |
| Collected far from our pin | 0 | 0 | 2 | 0 | 0 | 0 | 0 | **2** |
| Worth-it votes | 4 | 10 | 13 | 9 | 11 | 9 | 14 | **70** |
| Play Store reviews | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- iPhone deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-29 | A | The Party Tree | Matamata | Monterey Pine (Pinus radiata) | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-29)

- 12-29: matamata/mmt_001 is in the digest's photo questions; a yes puts it on the page** (`ask_hidde.py --answer ... --yes`). No question went to the reader, since it would be an obvious yes.
- 12-29: archiving and uploading 1.1.1. Nothing was uploaded.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-28 | B | The Old Jarrah Tree | Perth | a reader's photograph, published | [live](https://ancienttrees.app/perth/old-jarrah-tree) |
| 12-28 | B | The Old Jarrah Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/old-jarrah-tree) |
| 12-28 | B | The Old Jarrah Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/old-jarrah-tree) |
| 12-28 | B | The Old Jarrah Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/old-jarrah-tree) |
| 12-28 | C |  | ? | a reader's photograph, published | not live yet |
| 12-28 | B | The Old Jarrah Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/old-jarrah-tree) |
| 12-28 | D | The Queen's Park Champion Wych Elm | Brighton | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/brighton/queens-park-champion-wych-elm) |
| 12-28 | E | The Conifer by the Murillo Statue | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/conifer-by-the-murillo-statue) |
| 12-28 | E | The Bald Cypresses of the Crystal Palace Pond | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/bald-cypresses-of-the-crystal-palace-pond) |
| 12-28 | F | Cathays Cemetery Deodar | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/cathays-cemetery-deodar) |
| 12-28 | E | The Cypress of the Royal Botanic Garden | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/cypress-of-the-royal-botanic-garden) |
| 12-28 | E | The Caucasian Elm of the Botanic Garden | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/caucasian-elm-of-the-botanic-garden) |
| 12-28 | G | The Plane of Karlovo namesti | Prague | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/prague/plane-of-karlovo-namesti) |
| 12-28 | G | The Plane of Karlovo namesti | Prague | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/prague/plane-of-karlovo-namesti) |
| 12-28 | H |  | ? | a reader's photograph, published | not live yet |
| 12-28 | I | The Arbour Oak of Wollaton Park | Nottingham | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/nottingham/arbour-oak-of-wollaton-park) |
| 12-28 | J | The Peace Oak of Vroonstalledries | Ghent | a reader's photograph, published | [live](https://ancienttrees.app/ghent/peace-oak-of-vroonstalledries) |
| 12-29 | K | The Pepper Tree of Eighth Street | Petaluma | a reader's photograph, published | [live](https://ancienttrees.app/petaluma/pepper-tree-of-eighth-street) |
| 12-28 | L | The No Face Tree of Kew Gardens | Toronto | a reader's photograph, published | [live](https://ancienttrees.app/toronto/no-face-tree-of-kew-gardens) |
| 12-28 | L | The Kew Gardens Red Oak | Toronto | a reader's photograph, published | [live](https://ancienttrees.app/toronto/kew-gardens-red-oak) |
| 12-28 | L | The Kew Gardens Red Oak | Toronto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/toronto/kew-gardens-red-oak) |
| 12-28 | L | The Kew Gardens Red Oak | Toronto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/toronto/kew-gardens-red-oak) |
| 12-28 | L | The Kew Gardens Red Oak | Toronto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/toronto/kew-gardens-red-oak) |
| 12-28 | M | The Stanmer Churchyard Yew | Brighton | a reader's photograph, published | [live](https://ancienttrees.app/brighton/stanmer-churchyard-yew) |
| 12-28 | N | The Centenary Fig of Plaza de España | Águilas | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/aguilas/centenary-fig-of-plaza-de-espana) |
| 12-28 | O | The Tallest Tree in Ireland, Powerscourt | Enniskerry | a reader's photograph, published | [live](https://ancienttrees.app/enniskerry/tallest-tree-in-ireland-powerscourt) |
| 12-28 | P | The north door yews of St Edward's, Stow-on-the-Wold | Stow-on-the-Wold | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/stow-on-the-wold/north-door-yews-of-st-edwards-stow-on-the-wold) |
| 12-28 | Q | The Hanging-Root Fig of Supermanzana 32 | Cancún | a reader's photograph, published | [live](https://ancienttrees.app/cancun/hanging-root-fig-of-supermanzana-32) |
| 12-28 | A | The Pitau Road Pohutukawa | Tauranga | a reader's photograph, published | [live](https://ancienttrees.app/tauranga/pitau-road-pohutukawa) |
| 12-28 | R |  | ? | a reader's photograph, published | not live yet |
| 12-29 | S |  | ? | a reader's photograph, published | not live yet |
| 12-29 | T |  | ? | a reader's photograph, published | not live yet |
| 12-29 | U |  | ? | a reader's photograph, published | not live yet |
| 12-29 | V |  | ? | a reader's photograph, published | not live yet |
| 12-29 | W |  | ? | a reader's photograph, published | not live yet |
| 12-29 | W |  | ? | a reader's photograph, published | not live yet |
| 12-29 | B |  | ? | a reader's photograph, published | not live yet |
| 12-29 | W |  | ? | a reader's photograph, published | not live yet |
| 12-29 | X |  | ? | a reader's photograph, published | not live yet |
| 12-29 | X |  | ? | a reader's photograph, published | not live yet |
| 12-29 | Y |  | ? | a reader's photograph, published | not live yet |
| 12-29 | Z |  | ? | a reader's photograph, published | not live yet |
| 12-29 | A1 | Cathedral Precincts Baobab Plane | Canterbury | a reader's photograph, published | [live](https://ancienttrees.app/canterbury/cathedral-precincts-baobab-plane) |
| 12-29 | B1 | The Magnolia of Via Corsini | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/magnolia-of-via-corsini) |
| 12-29 | C1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | D1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | E1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | B1 | The Twin Planes of the Eleven Fountains | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/twin-planes-of-the-eleven-fountains) |
| 12-29 | D | The Southover Grange Mulberry | Lewes | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lewes/southover-grange-mulberry) |
| 12-29 | D | The Southover Grange Mulberry | Lewes | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lewes/southover-grange-mulberry) |
| 12-29 | F1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | G1 | The Roadside Banyan of Garden Road | Hong Kong | a reader's photograph, published | [live](https://ancienttrees.app/hong-kong/roadside-banyan-of-garden-road) |
| 12-29 | B1 | The Cork Oak of the Orangery | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/cork-oak-of-the-orangery) |
| 12-29 | P | The clipped yews of St Mary's, Painswick | Painswick | a reader's photograph, published | [live](https://ancienttrees.app/painswick/clipped-yews-of-st-marys-painswick) |
| 12-29 | H1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | I1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | J1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | K1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | K1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | L1 |  | ? | a reader's photograph, published | not live yet |
| 12-29 | A |  | ? | a reader's photograph, published | not live yet |
| 12-30 | M1 | The Bunya Pine with Branches to the Ground | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/bunya-pine-with-branches-to-the-ground) |
| 12-30 | M1 | The Whomping Willow Coral Tree | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/whomping-willow-coral-tree) |
| 12-30 | M1 | The Montezuma Cypress of Fern Gully | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/montezuma-cypress-of-fern-gully) |
| 12-30 | M1 | The Leaning Fig over the Boardwalk | Melbourne | a reader's photograph, published | [live](https://ancienttrees.app/melbourne/leaning-fig-over-the-boardwalk) |
| 12-28 | D | The Queen's Park Champion Wych Elm | Brighton | a reader's correction changed the page | - |
| 12-28 | N1 | The Tisbury Yew | Tisbury | a reader's correction changed the page | - |
| 12-28 | K | California Pepper Tree | Petaluma | a reader's tree changed the page | - |
| 12-28 | A | tgr_004 (The Pitau Road Pohutukawa) | Tauranga | a reader's feedback changed the page | - |
| 12-29 | D | The Southover Grange Mulberry | Lewes | a reader's correction changed the page | - |
- From 40 readers: reader B 6, reader D 5, reader L 5, reader E 4, reader M1 4, reader A 3, reader B1 3, reader W 3, reader G 2, reader K 2, reader K1 2, reader P 2, reader X 2, reader A1 1, reader C 1, reader C1 1, reader D1 1, reader E1 1, reader F 1, reader F1 1, reader G1 1, reader H 1, reader H1 1, reader I 1, reader I1 1, reader J 1, reader J1 1, reader L1 1, reader M 1, reader N 1, reader N1 1, reader O 1, reader Q 1, reader R 1, reader S 1, reader T 1, reader U 1, reader V 1, reader Y 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-29 | El Palo Alto | Palo Alto | - | reject | - |
| 2026-12-29 | D46731C7-AB82-45FD-BE0D-C13E78665CCF | - | - | hold | - |
| 2026-12-29 | Pedunculate Oak | - | 218% girth | hold | - |
| 2026-12-29 | The Valley Oak of O'Hair Park | Novato | - | reject | - |
| 2026-12-29 | The Irish Yew of West Cliff Baptist Ch | Bournemouth | - | hold | - |
| 2026-12-28 | The Old Jarrah Tree | Perth | - | strip | - |
| 2026-12-28 | Southern Red Oak in Mountain Brook | - | - | hold | - |
| 2026-12-28 | The Olive Trees of Santo Amaro | Lisbon | - | hold | - |
| 2026-12-28 | A tree I found | - | - | hold | - |
| 2026-12-27 | The Elms of Kungstradgarden | Stockholm | - | reject | - |
| 2026-12-26 | The Soldier’s Beech | - | - | hold | - |
| 2026-12-26 | a tree we do not map | London | - | lead | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** granada (3 times), 02245 (2 times), brookline (2 times), valencia (2 times), 02445, ashe, athens, brooklyn, bulgar, bulgaria, cambridg, cambridge mass, ceiba, challons, chalons, chebeague island, chichester, colchester, ellesmere, frankrijk.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 2387 | 541 |
| unknown | 1289 | 335 |
| map | 736 | 335 |
| profile | 112 | 31 |
| feed | 92 | 28 |
| map/tree | 85 | 34 |
| discover/more-near-you | 58 | 9 |
| my-trees | 46 | 23 |
| discover/trending | 33 | 16 |
| map/treeMap | 32 | 8 |
| link | 31 | 22 |
| mappa | 25 | 8 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 58 | 9 |
| trending | 33 | 16 |
| cities | 30 | 25 |
| records | 21 | 19 |
| visitors | 13 | 12 |
| countries | 9 | 9 |
| species | 4 | 3 |
| best | 3 | 3 |
| lists | 1 | 1 |

| Profile numbers page | Whose | Times | People |
|---|---|---:|---:|
| opened | mine | 9 | 6 |
| opened | other | 4 | 2 |
| oldest-near | mine | 2 | 2 |
| species-mine | other | 1 | 1 |
| oldest | mine | 1 | 1 |
| species-mine | mine | 1 | 1 |
| species-grey | mine | 1 | 1 |
| find-species | mine | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-20 | 1 | 39 | 2.6% | 26.9 |
| 12-21 | 4 | 33 | 12.1% | 26.0 |
| 12-22 | 4 | 46 | 8.7% | 24.1 |
| 12-23 | 3 | 36 | 8.3% | 17.1 |
| 12-24 | 6 | 54 | 11.1% | 12.0 |
| 12-25 | 47 | 160 | 29.4% | 9.7 |
| 12-26 | 33 | 1096 | 3.0% | 7.9 |
| 12-27 | 22 | 956 | 2.3% | 7.6 |
| 12-28 | 9 | 76 | 11.8% | 20.6 |
| 12-29 *partial* | 5 | 37 | 13.5% | 16.7 |
| **window** | **134** | **2533** | **5.3%** | |
- Top queries (10d): ancient trees app (i82, p1); ancient trees (i133, p5); ancient trees map (i8, p3); app ancient trees (i4, p1); ancient tree (i66, p9)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-22 | 226 | 17 | 7.5% |
| 12-23 | 179 | 3 | 1.7% |
| 12-24 | 155 | 8 | 5.2% |
| 12-25 | 160 | 15 | 9.4% |
| 12-26 | 140 | 9 | 6.4% |
| 12-27 | 191 | 11 | 5.8% |
| 12-28 | 257 | 8 | 3.1% |
| **7 days** | **1308** | **71** | **5.4%** |
- Week before: 1469 impressions, 57 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.

**Photographs the night run approved** (82; the last column undoes one)

| Day | Tree | Where | Overrule |
|---|---|---|---|
| 12-29 | The Mesquite at the La Pona Car Park | Aguascalientes | `photo_apply.py hold ags_001` |
| 12-29 | The Mesquite with a Pepper Tree in Its Trunk | Aguascalientes | `photo_apply.py hold ags_002` |
| 12-29 | The Mesquite a Ranger Saved from Fire | Aguascalientes | `photo_apply.py hold ags_003` |
| 12-29 | The Red Beech of Tutakakahikura | Akaroa | `photo_apply.py hold akr_007` |
| 12-29 | The Himalayan Cedar of Antony | Antony | `photo_apply.py hold aty_001` |
| 12-29 | The Six Planes of Asnières | Asnières-sur-Seine | `photo_apply.py hold asn_001` |
| 12-29 | The Lime of the Grande Pelouse | Boulogne-Billancourt | `photo_apply.py hold blb_001` |
| 12-29 | The Catalpa of the Rothschild Park | Boulogne-Billancourt | `photo_apply.py hold blb_002` |
| 12-29 | The Oriental Plane of the Rothschild Park | Boulogne-Billancourt | `photo_apply.py hold blb_003` |
| 12-29 | The Bamboo-Leaved Oak of the Arboretum | Chatenay-Malabry | `photo_apply.py hold cma_006` |
| 12-29 | The Cathedral Plane | Christchurch | `photo_apply.py hold chc_014` |
| 12-29 | The Macrocarpa of the Botanic Gardens | Christchurch | `photo_apply.py hold chc_018` |
| 12-29 | The Macrocarpa at New Brighton Pier | Christchurch | `photo_apply.py hold chc_021` |
| 12-29 | Árbol Milenario de Concá | Concá | `photo_apply.py hold con_001` |
| 12-29 | The Lime of Czarny Potok | Czarny Potok | `photo_apply.py hold czp_001` |
| 12-29 | Dąb Słowianin (the Slavian Oak) | Dębina | `photo_apply.py hold dbn_001` |
| 12-29 | Dab Grot (the Grot Oak) | Deblin | `photo_apply.py hold deb_001` |
| 12-29 | The Phillyrea of Fontenay-aux-Roses | Fontenay-aux-Roses | `photo_apply.py hold fxr_001` |
| 12-29 | The Bald Cypress of Garches | Garches | `photo_apply.py hold gch_001` |
| 12-29 | Dąb Bolko (the Bolko Oak) | Hniszów | `photo_apply.py hold hnz_001` |
| 12-29 | The Maryna Poplar (Topola Maryna) | Karczew | `photo_apply.py hold krz_001` |
| 12-29 | The Studencka Plane | Krakow | `photo_apply.py hold kra_011` |
| 12-29 | The Powroznicza Red Oak | Krakow | `photo_apply.py hold kra_018` |
| 12-29 | The Powroznicza Honey Locust | Krakow | `photo_apply.py hold kra_019` |
| 12-29 | The Kosciuszki Silver Lime | Krakow | `photo_apply.py hold kra_020` |
| 12-29 | The Daszynskiego Lime | Krakow | `photo_apply.py hold kra_021` |
| 12-29 | The Wola Justowska Oak | Krakow | `photo_apply.py hold kra_031` |
| 12-29 | The Botanical Garden Hungarian Oak | Krakow | `photo_apply.py hold kra_032` |
| 12-29 | The Botanical Garden Cycad | Krakow | `photo_apply.py hold kra_034` |
| 12-29 | Cis Bolko (the Bolko Yew) | Książ | `photo_apply.py hold ksz_001` |
| 12-29 | Ceiba de Hernán Cortés | La Antigua | `photo_apply.py hold lat_001` |
| 12-29 | The Great Plane of Villeneuve-l'Étang | Marnes-la-Coquette | `photo_apply.py hold mrn_001` |
| 12-29 | El Árbol de los Chicles | Mexico City | `photo_apply.py hold mex_015` |
| 12-29 | The Stubborn Mazur (Dąb Uparty Mazur) | Młock | `photo_apply.py hold mlk_001` |
| 12-29 | The Oak of Avenida Múnich | Monterrey | `photo_apply.py hold mry_001` |
| 12-29 | The California Nutmeg of Nanterre | Nanterre | `photo_apply.py hold nnt_001` |
| 12-29 | The Coquitos of Jalatlaco | Oaxaca | `photo_apply.py hold oax_003` |
| 12-29 | Pata de Elefante | Pachuca | `photo_apply.py hold pch_001` |
| 12-29 | The Perkun Oak | Pisz Forest | `photo_apply.py hold psz_001` |
| 12-29 | The Treehouse Oak of Saltram | Plymouth | `photo_apply.py hold ply_001` |
| 12-29 | The Twisted Chestnut of Saltram | Plymouth | `photo_apply.py hold ply_002` |
| 12-29 | The Dominik Oak | Poleski National Park | `photo_apply.py hold pnp_001` |
| 12-29 | The Citadel Defenders' Oak | Poznan | `photo_apply.py hold poz_007` |
| 12-29 | The Chuikov Oak | Poznan | `photo_apply.py hold poz_008` |
| 12-29 | Krzysztof the Oak | Poznan | `photo_apply.py hold poz_010` |
| 12-29 | The Black Poplar of the Île de Puteaux | Puteaux | `photo_apply.py hold pux_001` |
| 12-29 | Árbol de la Amistad | Querétaro | `photo_apply.py hold qro_001` |
| 12-29 | The Insurgents' Linden (Lipa Powstańców) | Radomsko | `photo_apply.py hold rad_001` |
| 12-29 | Lech's Oak | Rogalin | `photo_apply.py hold rog_001` |
| 12-29 | Rus's Oak | Rogalin | `photo_apply.py hold rog_002` |
| 12-29 | The Cedar of Marengo | Rueil-Malmaison | `photo_apply.py hold rml_001` |
| 12-29 | The Straight Oak of Malmaison Forest | Rueil-Malmaison | `photo_apply.py hold rml_002` |
| 12-29 | The Cedar of the Trocadéro Garden | Saint-Cloud | `photo_apply.py hold scl_001` |
| 12-29 | The Oak of the Jardin du Piqueur | Saint-Cloud | `photo_apply.py hold scl_002` |
| 12-29 | The Old Olive of Mission San Javier | San Javier | `photo_apply.py hold sjv_001` |
| 12-29 | El Hijo del Tule | Santa María del Tule | `photo_apply.py hold tul_002` |
| 12-29 | The Empress Tree of Sèvres | Sèvres | `photo_apply.py hold svr_001` |
| 12-29 | The Terap Nasi of the 14th Century Walk | Singapore | `photo_apply.py hold sgp_005` |
| 12-29 | The Mangrove Apples of Chek Jawa | Singapore | `photo_apply.py hold sgp_007` |
| 12-29 | The Earpod Tree of Fort Canning | Singapore | `photo_apply.py hold sgp_010` |
| 12-29 | The Sausage Tree of the Sundial Garden | Singapore | `photo_apply.py hold sgp_011` |
| 12-29 | The Saga Tree of the Tanglin Entrance | Singapore | `photo_apply.py hold sgp_016` |
| 12-29 | The West Indian Locust Tree of Corner House | Singapore | `photo_apply.py hold sgp_025` |
| 12-29 | The Penaga Laut of the Botany Centre | Singapore | `photo_apply.py hold sgp_029` |
| 12-29 | The Marsh Pulai of Lawn H | Singapore | `photo_apply.py hold sgp_033` |
| 12-29 | Sosna Rzepicha | Sulechów | `photo_apply.py hold sul_002` |
| 12-29 | The Planes of the American Cemetery | Suresnes | `photo_apply.py hold sns_001` |
| 12-29 | The Olive Trees of the Santa Ana Atrium | Tzintzuntzan | `photo_apply.py hold tzi_001` |
| 12-29 | The Great Spruce of Stadsskogen | Uppsala | `photo_apply.py hold upp_002` |
| 12-29 | The Poplar of the Defenders | Warsaw | `photo_apply.py hold war_002` |
| 12-29 | Ciechomski's Pear | Warsaw | `photo_apply.py hold war_005` |
| 12-29 | The Royal Oaks of Lazienki | Warsaw | `photo_apply.py hold war_006` |
| 12-29 | The Szustra Oaks | Warsaw | `photo_apply.py hold war_009` |
| 12-29 | The Oak of Palac Szustra | Warsaw | `photo_apply.py hold war_020` |
| 12-29 | The Oak of Skwer Ziemi Aniolow | Warsaw | `photo_apply.py hold war_021` |
| 12-29 | The White Poplar of Park Zaslawa Malickiego | Warsaw | `photo_apply.py hold war_023` |
| 12-29 | The Silver Maple of Park Zaslawa Malickiego | Warsaw | `photo_apply.py hold war_025` |
| 12-29 | The Columnar Oaks of Łowicka | Warsaw | `photo_apply.py hold war_040` |
| 12-29 | The Piotr Wlast Oak | Wroclaw | `photo_apply.py hold wro_003` |
| 12-29 | The Sołtys Oak | Wroclaw | `photo_apply.py hold wro_007` |
| 12-29 | The Cathedral Plane | Wroclaw | `photo_apply.py hold wro_011` |
| 12-29 | The Zarzecze Plane Tree | Zarzecze | `photo_apply.py hold zrz_001` |

Machine: 12 chain attempts yesterday, 12 got real work time (~2769 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c103/i670); /app (c3/i33); /it (c2/i13); /oslo (c2/i9); /takachiho (c2/i5)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'alte bäume in der nähe' (i7, p7)
    - 'acient tree' (i4, p24)
    - 'abhorrent tree near me' (i3, p6)
    - '"remarkable ones"' (i1, p5)
    - 'aback tree near me' (i1, p5)
    - 'aberrant applewood near me' (i1, p3)
    - 'aberrant pine near me' (i1, p4)
    - 'abrupt alder near me' (i1, p3)
    - and 8 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 317 | 35 | 125 | 0.39 | 1 |
| Not yet rich | 865 | 101 | 607 | 0.70 | 8 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| fortingall | 0 | 97 | 0.0% | 16.7 | 1.1% | fortingall yew (i59, p13) |
| olympic-national-park | 0 | 81 | 0.0% | 9.1 | 3.0% | duncan cedar (i62, p5) |
| kantharpura | 0 | 78 | 0.0% | 8.0 | 3.5% | mahakali vad (i25, p9) |
| howrah | 0 | 69 | 0.0% | 11.0 | 2.2% | the great banyan (i11, p9) |
| barcelona | 0 | 69 | 0.0% | 9.5 | 2.8% | barcelona trees (i4, p62) |
| copenhagen | 0 | 59 | 0.0% | 19.1 | 0.9% | where can you find trees (i11, p56) |
| seville | 1 | 58 | 1.7% | 5.7 | 5.7% | how old (i2, p1) |
| charleston | 0 | 57 | 0.0% | 22.6 | 0.7% | angel oak (i7, p16) |
| london | 2 | 51 | 3.9% | 12.5 | 1.7% | oldest tree in city of london (i1, p98) |
| lisbon | 1 | 49 | 2.0% | 11.9 | 1.8% | arvore das lagrimas (i2, p91) |
| paris | 1 | 47 | 2.1% | 15.5 | 1.2% | arbres paris (i2, p7) |
| malaga | 0 | 42 | 0.0% | 19.4 | 0.9% | árboles históricos de málaga (i7, p85) |
| kyoto | 1 | 35 | 2.9% | 5.8 | 5.3% | kyoto trees (i4, p5) |
| berlin | 0 | 33 | 0.0% | 11.4 | 2.0% | berlin tree (i2, p10) |
| palermo | 0 | 29 | 0.0% | 7.1 | 4.0% | giardini reali palermo (i4, p4) |
| dartmoor | 0 | 25 | 0.0% | 8.8 | 3.1% | wistful oak near me (i1, p6) |
| munich | 0 | 21 | 0.0% | 6.4 | 4.6% | - |
| amsterdam | 0 | 21 | 0.0% | 2.7 | 12.3% | - |
| tenerife | 0 | 20 | 0.0% | 14.1 | 1.4% | drago milenario (i3, p10) |
| orchha | 0 | 19 | 0.0% | 4.1 | 7.9% | orchha famous tree (i3, p8) |
| maria-aurora | 0 | 18 | 0.0% | 8.8 | 3.1% | balete tree (i7, p10) |
| venice | 0 | 18 | 0.0% | 10.4 | 2.3% | are there trees in venice (i2, p6) |
| edinburgh | 0 | 17 | 0.0% | 7.6 | 3.7% | - |
| south-korea | 0 | 16 | 0.0% | 7.4 | 3.8% | common trees in korea (i2, p4) |
| kochi | 1 | 15 | 6.7% | 9.2 | 2.9% | ernakulam tree (i3, p4) |
| sources | 0 | 15 | 0.0% | 8.7 | 3.2% | significant tree register (i1, p35) |
| nice | 0 | 14 | 0.0% | 3.6 | 9.1% | nice tree (i1, p6) |
| madrid | 1 | 13 | 7.7% | 5.8 | 5.3% | trees in madrid (i1, p5) |
| lumbini | 1 | 12 | 8.3% | 5.7 | 5.7% | bodhi tree lumbini (i2, p2) |
| porto | 1 | 12 | 8.3% | 8.1 | 3.5% | - |
| east-hampton | 0 | 12 | 0.0% | 7.2 | 3.9% | ancient sourwood (i2, p9) |
| florence | 0 | 12 | 0.0% | 4.9 | 7.1% | florence tree (i1, p6) |
| melbourne | 0 | 12 | 0.0% | 8.8 | 3.1% | - |
| rumskulla | 0 | 11 | 0.0% | 6.6 | 4.4% | rumskulla oak (i2, p9) |

- Plus 235 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, oahu, tokyo, new-york, brussels, dublin.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 17 people in 7 days, 6 of them got in afterwards.

## 2026-12-28 (previous UTC day)

**Today: 9 tree submissions and 4 feedback reports arrived yesterday (1166 submissions of every kind in all); 48 accounts were opened yesterday (3402 accounts in all).**

**North star: 638 people have uploaded a tree or photo of their own (+71 this week); 147 of them did it on more than one day (+23). 1263 of 5725 trees have a photograph of their own (+133 this week); 685 only a stock photo, 3777 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 154 | 51 |
| ... of which from search | every search engine | 28 | 17 |
| ... from Google | Google's recovery | 22 | 10 |
| ... from Bing | Bing | 0 | 1 |
| Website visitors who came back | people who stay | 36 | 32 |
| App downloads, iPhone (first-time) | people | 569 | 118 |
| App downloads, Android (new phones) | people | 298 | 390 |
| New accounts | people | 945 | 320 |
| Phones back within 30 days | people who stay | 771 of 1949 | 2399 of 6318 |
| Trees saved to Want to go | intent | 189 | 80 |
| Trees collected | goal 1: stood at a tree | 165 | 122 |
| Readers' contributions | data: trees, photos, corrections | 232 | 181 |
| Worth-it votes | one tap, not a contribution | 60 | 37 |
| Shares (app and web) | word of mouth, since 10-30 | 78 | 110 |
| Visits from a shared link | what sharing brings | 45 | 32 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | 8% | 14% of 44 |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | 15% | 24% of 29 | ... | ... |
| 14 Dec | 580 | ... | ... | ... | ... |
| 21 Dec | 909 | ... | ... | ... | ... |

**Quality**: Web red, iOS red, Android orange, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | green |
| Live | red: photographs do not load on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | green |
| Open bugs | green | orange: 1 open, 1 found by people | orange: 1 open, 1 found by people, 1 older than 7 days |

**Plus question** (27 answers, 0 new; 18 asked to be told; 15 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 13 |
| Seasonal alerts when trees are at their best | 12 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 5 |

**Fixed since 26 Dec: 10.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 28 Dec | iPhone | New from visitors on Discover shows a sign instead of the tree | a person | yes |
| 28 Dec | Android | Android: pulling down on the Feed or Discover showed nothing: the refresh spinner turned behind the pinned header | a person | yes |
| 28 Dec | iPhone | Tree page opened from a map pin on iPhone: its three buttons stood 6 points above the screen's edge, over the home indicator, instead of 40 | a person | yes |
| 28 Dec | iPhone | A photograph on a tree's page opened full screen on the first of the gallery, not on the one tapped or pinched (swiped hero, Seasons tile... | a person | yes |
| 28 Dec | iPhone | Deleting an account can end in 'That did not work. Nothing was deleted.' although the account is gone: the phones say it whenever no clea... | a person | yes |
| 28 Dec | Android | Android: the sign-in link opened from a mail app made a second copy of the app; that one was signed in, and the first still asked for a c... | code review | yes |
| 28 Dec | iPhone | A notification about a new follower came the next morning although it was already seen in Activity the evening before | a person | yes |
| 27 Dec | iPhone | Several library photographs of one tree, the first without a location: the app asked where it stands although the next one knew | our test walk | yes |
| 27 Dec | iPhone | Push about a saved tree in Dublin read as a tree near by: title cut before 'saved', no place, and the photo was older than the save | a person | yes |
| 27 Dec | iPhone | Adding a library photo without a location: the map opens where the phone is, and 'The tree is here' could be pressed without moving it, s... | a person | yes |

**Open for you** (1; everything else handled and recorded, 206 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 3212 | your call | Union Ridge trustee: four photographs of the oak he calls The Queen came as attachments, readable only on the Mac (outreach_inbox.py --read, then mail_photos.py); his yes that he took his photos himself is recorded on the IMG_1250 rows; his thanks for the badge need nothing |

Reader judge: 110 agent minutes yesterday, 499 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 7 | 13 | 11 | 81 | 41 | 22 | 15 | **190** |
| Google clicks | 4 | 3 | 6 | 47 | 33 | 22 | 6 | **121** |
| Bing clicks | 17 | 3 | 8 | 15 | 9 | 11 | – | **63** |
| iPhone downloads | 11 | 11 | 22 | 396 | 90 | 31 | – | **561** |
| Android first opens | 18 | 7 | 18 | 135 | 76 | 32 | 14 | **300** |
| iPhone deletions | 3 | 1 | 4 | 4 | 6 | 1 | – | **19** |
| New accounts | 43 | 40 | 64 | 474 | 191 | 85 | 48 | **945** |

*Using*

| | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 150 | 156 | 178 | 489 | 297 | 216 | 161 | **1331** |
| Android app phones | 59 | 45 | 46 | 197 | 142 | 92 | 68 | **506** |
| Trees opened in the app | 435 | 353 | 396 | 1690 | 1254 | 684 | 470 | **5282** |
| Saves | 14 | 4 | 16 | 77 | 24 | 31 | 23 | **189** |
| Trees collected | 4 | 5 | 14 | 18 | 19 | 14 | 20 | **94** |

*Giving*

| | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 4 | 7 | 10 | 24 | 22 | 12 | 9 | **88** |
| Website photos | 0 | 1 | 0 | 7 | 0 | 0 | 1 | **9** |
| iPhone photos | 3 | 9 | 21 | 31 | 38 | 20 | 15 | **137** |
| Android photos | 6 | 2 | 6 | 10 | 8 | 10 | 15 | **57** |
| Tree notes | 0 | 5 | 8 | 13 | 14 | 11 | 4 | **55** |
| Photo likes | 30 | 3 | 11 | 29 | 13 | 14 | 7 | **107** |
| New ambassadors | 0 | 0 | 2 | 3 | 2 | 0 | 0 | **7** |

*Telling us*

| | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | 12-28 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |
| Correction on a tree | 1 | 0 | 1 | 1 | 1 | 2 | 1 | **7** |
| Pin moved | 0 | 0 | 1 | 6 | 1 | 0 | 3 | **11** |
| Report on a tree | 0 | 0 | 0 | 0 | 2 | 0 | 1 | **3** |
| Could not tell which tree | 0 | 0 | 3 | 0 | 0 | 0 | 0 | **3** |
| Collected far from our pin | 0 | 0 | 0 | 2 | 0 | 0 | 0 | **2** |
| Worth-it votes | 4 | 4 | 10 | 13 | 9 | 11 | 9 | **60** |
| Play Store reviews | 0 | 0 | 1 | 0 | 0 | 0 | 0 | **1** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- iPhone deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect:** none waiting. Every tree a stranger sent has your answer.

**Waiting for you** (what the runs left for you since 2026-12-28)

- 12-29: this is the second emulator upload in two days, and the first that wrote a public note on a live tree. An Android test sends photographs, trees and notes to production. It needs a test account the judge can filter out, or a test that does not upload for real.
- 12-28: this is the third Demo upload today, so one of our app tests still uploads for real, also after the iPhone fix reached main.
- 12-28: the "Demo" upload arrived again after the iPhone fix reached main. An emulator now sends an upload too, so one of our app tests may still upload for real.
- 12-28: drag `ancient-trees-0.1.1-19.aab` into it once the full online check is green, then 20%.
- 12-28: paste supabase/visitors-skip-signs.sql.** The list then also skips what the Feed hides, so somebody's better photograph of the same visit keeps its place in front.
- 12-28: the phones get it with the next builds; Android build 17 was made before this fix.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-27 | A | The Cat Island Bald Cypress | St. Francisville | a reader's photograph, published | [live](https://ancienttrees.app/st-francisville/cat-island-bald-cypress) |
| 12-27 | B |  | ? | a reader's photograph, published | not live yet |
| 12-27 | C | The Himalayan Cedar of Yanaka | Tokyo | a reader's photograph, published | [live](https://ancienttrees.app/tokyo/himalayan-cedar-of-yanaka) |
| 12-27 | D |  | ? | a reader's photograph, published | not live yet |
| 12-27 | E | The Marylebone Elm | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/marylebone-elm) |
| 12-27 | F | The Minster London Plane | York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/york/minster-london-plane) |
| 12-27 | F | The Minster Yard Beech | York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/york/minster-yard-beech) |
| 12-27 | F | The Cut-Leaved Hornbeam | York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/york/cut-leaved-hornbeam) |
| 12-27 | G | The Elms of Kungstradgarden | Stockholm | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/stockholm/elms-of-kungstradgarden) |
| 12-27 | H | The Plane of Westbury Garden | Bradford on Avon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bradford-on-avon/plane-of-westbury-garden) |
| 12-27 | H | The Plane of Westbury Garden | Bradford on Avon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bradford-on-avon/plane-of-westbury-garden) |
| 12-27 | H | The Plane of Westbury Garden | Bradford on Avon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bradford-on-avon/plane-of-westbury-garden) |
| 12-27 | H | The Plane of Westbury Garden | Bradford on Avon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bradford-on-avon/plane-of-westbury-garden) |
| 12-27 | I |  | ? | a reader's photograph, published | not live yet |
| 12-27 | J |  | ? | a reader's photograph, published | not live yet |
| 12-27 | K | Roath Park Lake Pedunculate Oak | Cardiff | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cardiff/roath-park-lake-pedunculate-oak) |
| 12-27 | L | The Champion Planes of New Square | Dublin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/dublin/champion-planes-of-new-square) |
| 12-27 | L | The Provost's Plane | Dublin | a reader's photograph, published | [live](https://ancienttrees.app/dublin/provosts-plane) |
| 12-27 | M |  | ? | a reader's photograph, published | not live yet |
| 12-27 | M |  | ? | a reader's photograph, published | not live yet |
| 12-27 | N |  | ? | a reader's photograph, published | not live yet |
| 12-27 | O |  | ? | a reader's photograph, published | not live yet |
| 12-27 | P |  | ? | a reader's photograph, published | not live yet |
| 12-27 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-27 | R | The Tall Trunk of Wilderness Park | Lincoln, Nebraska | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lincoln-nebraska/tall-trunk-of-wilderness-park) |
| 12-27 | S | The Adlestrop churchyard yew | Adlestrop | a reader's photograph, published | [live](https://ancienttrees.app/adlestrop/adlestrop-churchyard-yew) |
| 12-27 | T |  | ? | a reader's photograph, published | not live yet |
| 12-27 | U | The Kansas Hawthorn of the Lily Pool | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/kansas-hawthorn-of-the-lily-pool) |
| 12-27 | V | The Centenary Fig of Plaza de España | Águilas | a reader's photograph, published | [live](https://ancienttrees.app/aguilas/centenary-fig-of-plaza-de-espana) |
| 12-28 | W | The Old Jarrah Tree | Perth | a reader's photograph, published | [live](https://ancienttrees.app/perth/old-jarrah-tree) |
| 12-28 | W | The Old Jarrah Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/old-jarrah-tree) |
| 12-28 | W | The Old Jarrah Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/old-jarrah-tree) |
| 12-28 | W | The Old Jarrah Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/old-jarrah-tree) |
| 12-28 | X |  | ? | a reader's photograph, published | not live yet |
| 12-28 | W | The Old Jarrah Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/old-jarrah-tree) |
| 12-28 | Y | The Queen's Park Champion Wych Elm | Brighton | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/brighton/queens-park-champion-wych-elm) |
| 12-28 | Z | The Conifer by the Murillo Statue | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/conifer-by-the-murillo-statue) |
| 12-28 | Z | The Bald Cypresses of the Crystal Palace Pond | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/bald-cypresses-of-the-crystal-palace-pond) |
| 12-28 | K | Cathays Cemetery Deodar | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/cathays-cemetery-deodar) |
| 12-28 | Z | The Cypress of the Royal Botanic Garden | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/cypress-of-the-royal-botanic-garden) |
| 12-28 | Z | The Caucasian Elm of the Botanic Garden | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/caucasian-elm-of-the-botanic-garden) |
| 12-28 | A1 | The Plane of Karlovo namesti | Prague | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/prague/plane-of-karlovo-namesti) |
| 12-28 | A1 | The Plane of Karlovo namesti | Prague | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/prague/plane-of-karlovo-namesti) |
| 12-28 | B1 |  | ? | a reader's photograph, published | not live yet |
| 12-28 | C1 | The Arbour Oak of Wollaton Park | Nottingham | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/nottingham/arbour-oak-of-wollaton-park) |
| 12-28 | D1 | The Peace Oak of Vroonstalledries | Ghent | a reader's photograph, published | [live](https://ancienttrees.app/ghent/peace-oak-of-vroonstalledries) |
| 12-28 | E1 | The No Face Tree of Kew Gardens | Toronto | a reader's photograph, published | [live](https://ancienttrees.app/toronto/no-face-tree-of-kew-gardens) |
| 12-28 | E1 | The Kew Gardens Red Oak | Toronto | a reader's photograph, published | [live](https://ancienttrees.app/toronto/kew-gardens-red-oak) |
| 12-28 | E1 | The Kew Gardens Red Oak | Toronto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/toronto/kew-gardens-red-oak) |
| 12-28 | E1 | The Kew Gardens Red Oak | Toronto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/toronto/kew-gardens-red-oak) |
| 12-28 | E1 | The Kew Gardens Red Oak | Toronto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/toronto/kew-gardens-red-oak) |
| 12-28 | F1 | The Stanmer Churchyard Yew | Brighton | a reader's photograph, published | [live](https://ancienttrees.app/brighton/stanmer-churchyard-yew) |
| 12-28 | V | The Centenary Fig of Plaza de España | Águilas | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/aguilas/centenary-fig-of-plaza-de-espana) |
| 12-28 | G1 | The Tallest Tree in Ireland, Powerscourt | Enniskerry | a reader's photograph, published | [live](https://ancienttrees.app/enniskerry/tallest-tree-in-ireland-powerscourt) |
| 12-28 | H1 | The north door yews of St Edward's, Stow-on-the-Wold | Stow-on-the-Wold | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/stow-on-the-wold/north-door-yews-of-st-edwards-stow-on-the-wold) |
| 12-28 | I1 | The Hanging-Root Fig of Supermanzana 32 | Cancún | a reader's photograph, published | [live](https://ancienttrees.app/cancun/hanging-root-fig-of-supermanzana-32) |
| 12-28 | J1 | The Pitau Road Pohutukawa | Tauranga | a reader's photograph, published | [live](https://ancienttrees.app/tauranga/pitau-road-pohutukawa) |
| 12-28 | K1 |  | ? | a reader's photograph, published | not live yet |
| 12-27 | W | per_012 (The Tuart by the Picnic Shelter) | Perth | a reader's correction changed the page | - |
| 12-27 | W | per_011 (The Many-Stemmed Tuart of Morley) | Perth | a reader's correction changed the page | - |
| 12-28 | Y | The Queen's Park Champion Wych Elm | Brighton | a reader's correction changed the page | - |
| 12-28 | L1 | The Tisbury Yew | Tisbury | a reader's correction changed the page | - |
| 12-28 | J1 | tgr_004 (The Pitau Road Pohutukawa) | Tauranga | a reader's feedback changed the page | - |
- From 38 readers: reader W 7, reader E1 5, reader H 4, reader Z 4, reader F 3, reader A1 2, reader J1 2, reader K 2, reader L 2, reader M 2, reader V 2, reader Y 2, reader A 1, reader B 1, reader B1 1, reader C 1, reader C1 1, reader D 1, reader D1 1, reader E 1, reader F1 1, reader G 1, reader G1 1, reader H1 1, reader I 1, reader I1 1, reader J 1, reader K1 1, reader L1 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader R 1, reader S 1, reader T 1, reader U 1, reader X 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-29 | El Palo Alto | Palo Alto | - | reject | - |
| 2026-12-29 | D46731C7-AB82-45FD-BE0D-C13E78665CCF | - | - | hold | - |
| 2026-12-28 | The Old Jarrah Tree | Perth | - | strip | - |
| 2026-12-28 | California Pepper Tree | Petaluma | - | hold | - |
| 2026-12-28 | Southern Red Oak in Mountain Brook | - | - | hold | - |
| 2026-12-28 | The Olive Trees of Santo Amaro | Lisbon | - | hold | - |
| 2026-12-28 | A tree I found | - | - | hold | - |
| 2026-12-27 | The Elms of Kungstradgarden | Stockholm | - | reject | - |
| 2026-12-26 | The Soldier’s Beech | - | - | hold | - |
| 2026-12-26 | a tree we do not map | London | - | lead | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** 02445 (5 times), boston (4 times), birmingham (3 times), brookline ma (2 times), 05032, armadale, brixton, brockwell, brookline, douglas fir, glasgow, ljubljana, newcastle, piedmont ca, seveoaks.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 2338 | 540 |
| unknown | 1301 | 317 |
| map | 744 | 340 |
| feed | 119 | 33 |
| profile | 98 | 29 |
| map/tree | 85 | 34 |
| discover/more-near-you | 67 | 11 |
| my-trees | 47 | 23 |
| discover/trending | 37 | 17 |
| link | 32 | 23 |
| map/treeMap | 32 | 8 |
| discover/index | 31 | 12 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 67 | 11 |
| trending | 38 | 17 |
| records | 30 | 24 |
| cities | 26 | 23 |
| visitors | 12 | 11 |
| countries | 8 | 8 |
| best | 3 | 2 |
| lists | 2 | 2 |
| species | 2 | 2 |

| Profile numbers page | Whose | Times | People |
|---|---|---:|---:|
| opened | mine | 8 | 5 |
| opened | other | 4 | 2 |
| oldest-near | mine | 2 | 2 |
| species-mine | other | 1 | 1 |
| oldest | mine | 1 | 1 |
| species-mine | mine | 1 | 1 |
| species-grey | mine | 1 | 1 |
| find-species | mine | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-19 | 2 | 52 | 3.8% | 25.5 |
| 12-20 | 1 | 39 | 2.6% | 26.9 |
| 12-21 | 4 | 33 | 12.1% | 26.0 |
| 12-22 | 4 | 46 | 8.7% | 24.1 |
| 12-23 | 3 | 36 | 8.3% | 17.1 |
| 12-24 | 6 | 54 | 11.1% | 12.0 |
| 12-25 | 47 | 160 | 29.4% | 9.7 |
| 12-26 | 33 | 1096 | 3.0% | 7.9 |
| 12-27 | 22 | 956 | 2.3% | 7.6 |
| 12-28 *partial* | 6 | 48 | 12.5% | 19.8 |
| **window** | **128** | **2520** | **5.1%** | |
- Top queries (10d): ancient trees app (i82, p1); ancient trees (i129, p5); app ancient trees (i4, p1); ancient trees map (i4, p2); ancient tree (i66, p9)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-22 | 226 | 17 | 7.5% |
| 12-23 | 179 | 3 | 1.7% |
| 12-24 | 155 | 8 | 5.2% |
| 12-25 | 160 | 15 | 9.4% |
| 12-26 | 140 | 9 | 6.4% |
| 12-27 | 191 | 11 | 5.8% |
| 12-28 | - | - | 0.0% |
| **7 days** | **1051** | **63** | **6.0%** |
- Week before: 1469 impressions, 57 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-28T01:56 | 9.2 | 0 | 7 | 0 | Perth |
| 12-28T06:13 | 7.0 | 0 | 6 | 0 | - |
| 12-28T08:51 | 6.5 | 0 | 6 | 0 | - |
| 12-28T09:15 | 5.8 | 0 | 5 | 1 | - |
| 12-28T11:32 | 18.0 | 0 | 4 | 1 | Chattahoochee National Forest, Christchurch, Cobham Kent, Colchester |
| 12-28T17:12 | 17.1 | 0 | 8 | 3 | Crowhurst, Daintree, Darmstadt, Dartington |
| **6 runs** | **64** | **0** | **36** | | |

- 6 of 6 produced no trees; 1 to 3 commands refused per run; last build that went live: 0h ago.

**What they made**

- reader judge: Android emulator test data turned away, its note on El Palo Alto hidden
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- reader judge: Kludeegen, the Rag Oak, live near Præstø; the Pitau Road pin given back to the reader who placed it
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: a third Demo upload turned away
- Readers told their tree or photograph is live, after the deploy
- Weekly analysis
- Readers told their tree or photograph is live, after the deploy
- reader judge: two test uploads turned away, a Glasgow no recorded
- Reader judge: the 500-year-old Pitau Road pohutukawa goes live in Tauranga (tgr_004)

Machine: 11 chain attempts yesterday, 11 got real work time (~142 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c97/i659); /app (c3/i34); /seville (c2/i54); /it (c2/i13); /oslo (c2/i9)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'alte bäume in der nähe' (i7, p7)
    - 'abhorrent tree near me' (i3, p6)
    - 'acient tree' (i2, p2)
    - '"remarkable ones"' (i1, p5)
    - '2000 year old tree' (i1, p67)
    - 'aback tree near me' (i1, p5)
    - 'aberrant applewood near me' (i1, p3)
    - 'aberrant pine near me' (i1, p4)
    - and 9 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 314 | 36 | 126 | 0.40 | 1 |
| Not yet rich | 837 | 98 | 603 | 0.72 | 7 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| fortingall | 0 | 99 | 0.0% | 17.8 | 1.0% | fortingall yew (i59, p13) |
| olympic-national-park | 0 | 81 | 0.0% | 9.1 | 3.0% | duncan cedar (i62, p5) |
| kantharpura | 0 | 78 | 0.0% | 8.0 | 3.5% | mahakali vad (i25, p9) |
| barcelona | 0 | 69 | 0.0% | 9.5 | 2.8% | barcelona trees (i4, p62) |
| howrah | 0 | 67 | 0.0% | 11.0 | 2.2% | the great banyan (i9, p8) |
| seville | 2 | 61 | 3.3% | 5.4 | 6.1% | how old (i2, p1) |
| copenhagen | 0 | 59 | 0.0% | 19.1 | 0.9% | where can you find trees (i11, p56) |
| charleston | 0 | 54 | 0.0% | 19.9 | 0.8% | angel oak (i7, p16) |
| london | 2 | 53 | 3.8% | 15.3 | 1.2% | chestnuts field (i2, p86) |
| lisbon | 1 | 50 | 2.0% | 11.9 | 1.8% | arvore das lagrimas (i2, p91) |
| paris | 1 | 47 | 2.1% | 15.5 | 1.2% | arbres paris (i2, p7) |
| malaga | 0 | 42 | 0.0% | 19.3 | 0.9% | árboles históricos de málaga (i7, p84) |
| kyoto | 1 | 36 | 2.8% | 5.8 | 5.3% | kyoto trees (i4, p5) |
| berlin | 0 | 33 | 0.0% | 11.4 | 2.0% | berlin tree (i2, p10) |
| palermo | 0 | 27 | 0.0% | 6.8 | 4.2% | giardini reali palermo (i4, p4) |
| dartmoor | 0 | 25 | 0.0% | 8.8 | 3.1% | wistful oak near me (i1, p6) |
| munich | 0 | 22 | 0.0% | 6.3 | 4.7% | - |
| amsterdam | 0 | 21 | 0.0% | 2.7 | 12.3% | - |
| orchha | 0 | 19 | 0.0% | 4.1 | 7.9% | orchha famous tree (i3, p8) |
| tenerife | 0 | 19 | 0.0% | 10.4 | 2.4% | drago milenario (i3, p10) |
| maria-aurora | 0 | 18 | 0.0% | 8.8 | 3.1% | balete tree (i7, p10) |
| south-korea | 0 | 17 | 0.0% | 10.9 | 2.2% | common trees in korea (i2, p4) |
| venice | 0 | 17 | 0.0% | 8.2 | 3.4% | are there trees in venice (i2, p6) |
| edinburgh | 0 | 17 | 0.0% | 7.6 | 3.7% | - |
| kochi | 1 | 15 | 6.7% | 9.2 | 2.9% | ernakulam tree (i3, p4) |
| sources | 0 | 15 | 0.0% | 8.7 | 3.2% | significant tree register (i1, p35) |
| nice | 0 | 14 | 0.0% | 3.6 | 9.1% | nice tree (i1, p6) |
| madrid | 1 | 13 | 7.7% | 5.8 | 5.3% | trees in madrid (i1, p5) |
| lumbini | 1 | 12 | 8.3% | 5.7 | 5.7% | bodhi tree lumbini (i2, p2) |
| porto | 1 | 12 | 8.3% | 8.1 | 3.5% | - |
| east-hampton | 0 | 12 | 0.0% | 7.2 | 3.9% | ancient sourwood (i2, p9) |
| florence | 0 | 12 | 0.0% | 4.9 | 7.1% | florence tree (i1, p6) |
| melbourne | 0 | 12 | 0.0% | 8.8 | 3.1% | - |
| rumskulla | 0 | 11 | 0.0% | 6.6 | 4.4% | rumskulla oak (i2, p9) |

- Plus 235 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, oahu, tokyo, new-york, brussels, dublin.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 16 people in 7 days, 6 of them got in afterwards.

## Weekly analysis 2026-12-28

Twenty-second weekly analysis. Reads 12-21 to 12-27 against 12-14 to 12-20, from the 12-27 daily entry. Google's 12-27 row and Apple's and Bing's 12-27 are not in yet, so Google and Bing use 12-21 to 12-26.

**Scorecard**

| Week | Google impr. | Google clicks | CTR | Bing impr. / clicks | Visitors (GA) | iPhone downloads | Android first opens | New accounts | Saves | Collected | Readers' contributions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 12-07 to 12-13 | 373 | 43 | 12% | 1,210 / 48 | 127 | 172 | 598 | 807 | 130 | n/a | 180 |
| 12-14 to 12-20 | 1,677 | 55 | 3.3% | 1,335 / 48 | 63 | 103 | 401 | 512 | 73 | 136 | 190 |
| 12-21 to 12-27 | 1,425 (6 days) | 97 | 6.8% | 1,067 / 62 (6 days) | 186 | 538 (6 days) | 296 | 922 | 190 | 80 | 213 |

Per day (12-21 to 12-27), new accounts 25 / 43 / 40 / 64 / 474 / 191 / 85; iPhone downloads 8 / 11 / 11 / 22 / 396 / 90 / -; visitors 11 / 7 / 13 / 11 / 81 / 41 / 22. The digest's "week before" columns (collected 165 against 136, saves 190 against 71) do not match the day-by-day sums (collected 80), so the collected row follows the day-by-day table for this week and the digest for last. Ratios: saves per new account 0.21 (0.14 before); trees opened per app phone-day about 3.1 (5,205 on 1,808 phone-days; the 12-25 and 12-26 days were 3.5 and 4.2); Google impressions in the week are 77% one day (12-26: 1,096 at position 7.9, 33 clicks). Device split and per-visit ratios are not in the entries, so none is claimed. Search-term events: "search-home" 231 ever, and yesterday's searched list has places we may lack (cambridge twice, barcelona, danderyd, dublin, newport, quebec, granby, burbank).

**Outreach yield** (data/mail-yield.json, mailbox read true, built 12-28; week before last = 12-14)

| Group | Mailed, week of 12-14 | Answered of those | Mailed, total | Answered, total | Rate | Linked |
|---|---:|---:|---:|---:|---:|---:|
| archive | 0 | 0 | 27 | 7 | 26% | 0 |
| nature | 0 | 0 | 86 | 8 | 9% | 1 |
| guide | 2 | 0 | 48 | 2 | 4% | 1 |
| source | 0 | 0 | 64 | 9 | 14% | 0 |
| press | 93 | 3 | 401 | 18 | 4% | 0 |
| tourism | 0 | 0 | 20 | 6 | 30% | 0 |
| garden | 0 | 0 | 97 | 11 | 11% | 0 |
| society | 0 | 0 | 149 | 25 | 17% | 1 |
| council | 0 | 0 | 61 | 10 | 16% | 0 |
| other | 57 | 6 | 3,537 | 197 | 6% | 2 |

The week of 12-14 sent 152 and 9 answered so far (5.9%, two of them automatic replies in press; still arriving). The week of 12-21 sent 130 (press 19, other 111) with 4 answers, too young to judge. All groups: 4,490 mailed, 293 answered (6.5%), five links, none new for nine weeks. Press stays at 18 answers and 0 links on 401 mails and is paused until 2027-01-05.

**What moved:**
1. 12-25 was a one-day spike on every front: 396 iPhone downloads (8 to 22 on the days around it), 474 new accounts (25 to 64), 81 visitors, 47 Google clicks. The cause is not in these numbers. By 12-27 accounts were 85, still above the 25 to 64 of the days before.
2. Google: 97 clicks against 55, but 80 of them came on 12-25 and 12-26 (position 9.7 and 7.9); 12-21 to 12-24 were 3 to 6 clicks at position 12 to 24. Top queries stay brand ("ancient trees app" p1, "ancient trees" p5, "ancient tree" p10). Bing 62 clicks against 48 on fewer impressions (1,067 against 1,335 over six days); its index holds 6,128 pages, flat since 12-25.
3. Quality of the wave is thinner than its size: saves per account 0.21 (up from 0.14) but collected fell to 80 in the week; trees opened per app phone-day rose only on the two peak days. Return per week: 12-07 phones 15% in week 2 (24% of 29 uploaders); 12-14 and 12-21 cohorts (580 and 909 phones) are not readable yet.
4. Readers kept giving: 213 contributions (190 before), 84 new trees, 133 iPhone and 44 Android photos, 57 notes, 9 new ambassadors, 105 photo likes. 1,245 of 5,717 trees have a photograph of their own (+124). 626 people have uploaded (+61).
5. Quality line: Android is red (build failure on main, one open bug found by a person and older than 7 days); web orange (one new error "Can't find variable: __alhWeb"); iOS green. Four fixes shipped, one the Dublin saved-tree push.

**Suggestions, ranked:**
1. **[run]** Find what caused 12-25 before it is forgotten. 396 iPhone downloads and 474 accounts in a day, with Google at position 9.7 from 24 the day before, looks like one outside mention or a store feature, and it would show where the next one is. Read the 12-25 beacon referrers, App Store source (search against referral) and the mail and press logs; if it was us, repeat it.
2. **[sessie]** Fix Android red first. The Android build failure on main and the older bug found by a person stand against 296 Android first opens a week; the web error `__alhWeb` is a new type in live. Both are health-ladder rungs and cost the 12-25 cohort their second session if broken.
3. **[run]** Read the 12-25 and 12-26 cohorts at day 7 and day 14 (PostHog): of about 665 new accounts, how many opened on a second day, saved, or sent a photo. Week 2 return stays 12 to 15% for all phones; a spike cohort that returns less would say the peak was curiosity, one that returns as much is a channel.
4. **[run]** Search-term gaps: cambridge (twice, in one day), barcelona, danderyd, dublin, newport, quebec, granby. Check each against data/cities and leads (Sweden and the UK are focus countries); a search with no page is a lead for the app first, since Google recovery mode keeps new pages off the web.
5. **[FOR HIDDE]** Outreach by group, restated because nothing has changed: "other" is 3,537 mails for 197 answers (6%) and 2 links; archive (26% of 27), tourism (30% of 20), society (17% of 149) and council (16% of 61) answer three to five times as often. With press paused until 01-05, source the next batch from those four groups.

**Watch next week:** whether new accounts settle at 25 to 65 a day or at the 85 of 12-27; whether the 12-25 cohort comes back at 12 to 15% or better; Google's position for "ancient trees" (5 now) without the spike; answers to the week of 12-21's 130 mails; collected per week against 80 to 136.

## 2026-12-27 (previous UTC day)

**Today: 12 tree submissions and a feedback report arrived yesterday (1152 submissions of every kind in all); 85 accounts were opened yesterday (3354 accounts in all).**

**North star: 626 people have uploaded a tree or photo of their own (+61 this week); 145 of them did it on more than one day (+23). 1245 of 5717 trees have a photograph of their own (+124 this week); 689 only a stock photo, 3783 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 152 | 63 |
| ... of which from search | every search engine | 29 | 19 |
| ... from Google | Google's recovery | 23 | 12 |
| ... from Bing | Bing | 0 | 1 |
| Website visitors who came back | people who stay | 34 | 36 |
| App downloads, iPhone (first-time) | people | 553 | 114 |
| App downloads, Android (new phones) | people | 288 | 823 |
| New accounts | people | 922 | 512 |
| Phones back within 30 days | people who stay | 812 of 2012 | 2312 of 6144 |
| Trees saved to Want to go | intent | 190 | 71 |
| Trees collected | goal 1: stood at a tree | 165 | 136 |
| Readers' contributions | data: trees, photos, corrections | 213 | 190 |
| Worth-it votes | one tap, not a contribution | 60 | 39 |
| Shares (app and web) | word of mouth, since 10-30 | 77 | 134 |
| Visits from a shared link | what sharing brings | 46 | 28 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | 8% | 14% of 44 |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | 15% | 24% of 29 | ... | ... |
| 14 Dec | 580 | ... | ... | ... | ... |
| 21 Dec | 909 | ... | ... | ... | ... |

**Quality**: Web orange, iOS green, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | green | red: Android build failure on main |
| Live | orange: 1 new error type(s), first "ReferenceError: Can't find variable: __alhWeb" in inline | green | green |
| Open bugs | green | green | orange: 1 open, 1 found by people, 1 older than 7 days |

**Plus question** (27 answers, 0 new; 16 asked to be told; 15 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 13 |
| Seasonal alerts when trees are at their best | 12 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 5 |

**Fixed since 14 Dec: 4.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 27 Dec | iPhone | Several library photographs of one tree, the first without a location: the app asked where it stands although the next one knew | our test walk | yes |
| 27 Dec | iPhone | Push about a saved tree in Dublin read as a tree near by: title cut before 'saved', no place, and the photo was older than the save | a person | yes |
| 27 Dec | iPhone | Adding a library photo without a location: the map opens where the phone is, and 'The tree is here' could be pressed without moving it, s... | a person | yes |
| 26 Dec | Web | A reader's yes to the mail "Ambassador for <place>?" was never picked up | a person | yes |

**Open for you: nothing.** Feedback handled and recorded: 203 (`python3 scripts/feedback.py`). Reader judge: 119 agent minutes yesterday, 495 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 11 | 7 | 13 | 11 | 81 | 41 | 22 | **186** |
| Google clicks | 4 | 4 | 3 | 6 | 47 | 33 | 13 | **110** |
| Bing clicks | 10 | 17 | 3 | 8 | 15 | 9 | – | **62** |
| iPhone downloads | 8 | 11 | 11 | 22 | 396 | 90 | – | **538** |
| Android first opens | 10 | 18 | 7 | 18 | 135 | 76 | 32 | **296** |
| New accounts | 25 | 43 | 40 | 64 | 474 | 191 | 85 | **922** |

*Using*

| | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 122 | 150 | 155 | 178 | 489 | 297 | 216 | **1311** |
| Android app phones | 49 | 59 | 45 | 46 | 197 | 142 | 92 | **497** |
| Trees opened in the app | 395 | 435 | 353 | 396 | 1688 | 1254 | 684 | **5205** |
| Saves | 24 | 14 | 4 | 16 | 77 | 24 | 31 | **190** |
| Trees collected | 6 | 4 | 5 | 14 | 18 | 19 | 14 | **80** |

*Giving*

| | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 5 | 4 | 7 | 10 | 24 | 22 | 12 | **84** |
| Website photos | 3 | 0 | 1 | 0 | 7 | 0 | 0 | **11** |
| iPhone photos | 11 | 3 | 9 | 21 | 31 | 38 | 20 | **133** |
| Android photos | 2 | 6 | 2 | 6 | 10 | 8 | 10 | **44** |
| Tree notes | 6 | 0 | 5 | 8 | 13 | 14 | 11 | **57** |
| Photo likes | 5 | 30 | 3 | 11 | 29 | 13 | 14 | **105** |
| New ambassadors | 2 | 0 | 0 | 2 | 3 | 2 | 0 | **9** |

*Telling us*

| | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | 12-27 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| Correction on a tree | 1 | 1 | 0 | 1 | 1 | 1 | 2 | **7** |
| Pin moved | 0 | 0 | 0 | 1 | 6 | 1 | 0 | **8** |
| Report on a tree | 0 | 0 | 0 | 0 | 0 | 2 | 0 | **2** |
| Could not tell which tree | 0 | 0 | 0 | 3 | 0 | 0 | 0 | **3** |
| Collected far from our pin | 0 | 0 | 0 | 0 | 2 | 0 | 0 | **2** |
| Worth-it votes | 9 | 4 | 4 | 10 | 13 | 9 | 11 | **60** |
| Play Store reviews | 0 | 0 | 0 | 1 | 0 | 0 | 0 | **1** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect:** none waiting. Every tree a stranger sent has your answer.

**Waiting for you** (what the runs left for you since 2026-12-27)

- 12-27: the adl_001 note says the pin sits near a private manor house and the tree is in the churchyard. The reader judge should check that pin.
- 12-27: the UI test that sends "Demo" for lon_001 now uploads for real on every run (four today). Each one starts a reader-judge run, which costs agent minutes. Whoever runs that test may want it to stop uploading.
- 12-27: the SPF record in Cloudflare still lets ImprovMX send as us. Change it to `v=spf1 include:_spf.google.com ~all`. Not urgent.
- 12-27: may the wide view of the Kungsträdgården elms lead over the bark close-up? (in the digest)

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-26 | A |  | ? | a reader's photograph, published | not live yet |
| 12-26 | B |  | ? | a reader's photograph, published | not live yet |
| 12-26 | C | Oehlenschläger's Beech | Tranekær | a reader's photograph, published | [live](https://ancienttrees.app/tranekaer/oehlenschlagers-beech) |
| 12-26 | C | Ambrosius-egen | Taasinge | a reader's photograph, published | [live](https://ancienttrees.app/taasinge/ambrosius-egen) |
| 12-26 | C | The Elvira Madigan Oak | Taasinge | a reader's photograph, published | [live](https://ancienttrees.app/taasinge/elvira-madigan-oak) |
| 12-26 | C | The H.C. Andersen Oak | Faaborg | a reader's photograph, published | [live](https://ancienttrees.app/faaborg/h-c-andersen-oak) |
| 12-26 | C | The Great Beech of Nørre Lyndelse | Nørre Lyndelse | a reader's photograph, published | [live](https://ancienttrees.app/norre-lyndelse/great-beech-of-norre-lyndelse) |
| 12-26 | C |  | ? | a reader's photograph, published | not live yet |
| 12-26 | C |  | ? | a reader's photograph, published | not live yet |
| 12-26 | C | Skovfogedegen | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/skovfogedegen) |
| 12-26 | C | Skovfogedegen | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/skovfogedegen) |
| 12-26 | C | Skovfogedegen | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/skovfogedegen) |
| 12-26 | C | The Hollow Oak of Jenischpark | Hamburg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hamburg/hollow-oak-of-jenischpark) |
| 12-26 | C | The Birch-in-Oak of Jenischpark | Hamburg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hamburg/birch-in-oak-of-jenischpark) |
| 12-26 | C | The Birch-in-Oak of Jenischpark | Hamburg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hamburg/birch-in-oak-of-jenischpark) |
| 12-26 | C | The Birch-in-Oak of Jenischpark | Hamburg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hamburg/birch-in-oak-of-jenischpark) |
| 12-26 | C |  | ? | a reader's photograph, published | not live yet |
| 12-26 | C |  | ? | a reader's photograph, published | not live yet |
| 12-26 | C | The Louisiana Beech | Humlebæk | a reader's photograph, published | [live](https://ancienttrees.app/humlebaek/louisiana-beech) |
| 12-26 | C | The Oaks on Bjerrebygaard Long Dolmen | Simmerbølle | a reader's photograph, published | [live](https://ancienttrees.app/simmerbolle/oaks-on-bjerrebygaard-long-dolmen) |
| 12-26 | C | The Pollarded Ashes of Sandholt | Sandholts Lyndelse | a reader's photograph, published | [live](https://ancienttrees.app/sandholts-lyndelse/pollarded-ashes-of-sandholt) |
| 12-26 | D | The Giant Sequoias of Pötzleinsdorfer Schlosspark | Vienna | a reader's photograph, published | [live](https://ancienttrees.app/vienna/giant-sequoias-of-potzleinsdorfer-schlosspark) |
| 12-26 | E | The Wise Tree of Sárospatak Castle | Sárospatak | a reader's photograph, published | [live](https://ancienttrees.app/sarospatak/wise-tree-of-sarospatak-castle) |
| 12-26 | C | The Retrenching Oak of Brahetrolleborg | Brahetrolleborg | a reader's photograph, published | [live](https://ancienttrees.app/brahetrolleborg/retrenching-oak-of-brahetrolleborg) |
| 12-26 | F | Pino di Lenne | Palagiano | a reader's photograph, published | [live](https://ancienttrees.app/palagiano/pino-di-lenne) |
| 12-26 | G | The Lime of De Moer | De Moer | a reader's photograph, published | [live](https://ancienttrees.app/de-moer/lime-of-de-moer) |
| 12-26 | H | The Sweet Chestnut of Greenwich Park | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/sweet-chestnut-of-greenwich-park) |
| 12-26 | H | The Marylebone Elm | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/marylebone-elm) |
| 12-26 | I | General Sherman Tree | Sequoia National Park | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sequoia-national-park/general-sherman-tree) |
| 12-26 | H | The Twisted Sweet Chestnut of Greenwich Park | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/twisted-sweet-chestnut-of-greenwich-park) |
| 12-26 | J | The Franciszkanska Ginkgo | Krakow | a reader's photograph, published | [live](https://ancienttrees.app/krakow/franciszkanska-ginkgo) |
| 12-26 | K | The Jogyesa Pagoda Tree | Seoul | a reader's photograph, published | [live](https://ancienttrees.app/seoul/jogyesa-pagoda-tree) |
| 12-26 | K | The Susong-dong Lacebark Pine | Seoul | a reader's photograph, published | [live](https://ancienttrees.app/seoul/susong-dong-lacebark-pine) |
| 12-26 | L | The Coiled Tree of the Giardini Reali | Venice | a reader's photograph, published | [live](https://ancienttrees.app/venice/coiled-tree-of-the-giardini-reali) |
| 12-26 | M | Adonis | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/adonis) |
| 12-26 | N |  | ? | a reader's photograph, published | not live yet |
| 12-26 | O |  | ? | a reader's photograph, published | not live yet |
| 12-26 | P | The Treaty Oak | Austin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/austin/treaty-oak) |
| 12-26 | P | Old Baldy | Austin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/austin/old-baldy) |
| 12-26 | Q | The Willow Oak of Magnolia Street | Winston-Salem | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/winston-salem/willow-oak-of-magnolia-street) |
| 12-26 | Q | The Willow Oak of Magnolia Street | Winston-Salem | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/winston-salem/willow-oak-of-magnolia-street) |
| 12-26 | P | The Mother Pecan | Austin | a reader's photograph, published | [live](https://ancienttrees.app/austin/mother-pecan) |
| 12-26 | P | The Durand Oak of Sir Swante Palm Park | Austin | a reader's photograph, published | [live](https://ancienttrees.app/austin/durand-oak-of-sir-swante-palm-park) |
| 12-26 | R |  | ? | a reader's photograph, published | not live yet |
| 12-27 | S | The Cat Island Bald Cypress | St. Francisville | a reader's photograph, published | [live](https://ancienttrees.app/st-francisville/cat-island-bald-cypress) |
| 12-27 | T |  | ? | a reader's photograph, published | not live yet |
| 12-27 | U | The Himalayan Cedar of Yanaka | Tokyo | a reader's photograph, published | [live](https://ancienttrees.app/tokyo/himalayan-cedar-of-yanaka) |
| 12-27 | V |  | ? | a reader's photograph, published | not live yet |
| 12-27 | W | The Marylebone Elm | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/marylebone-elm) |
| 12-27 | X | The Minster London Plane | York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/york/minster-london-plane) |
| 12-27 | X | The Minster Yard Beech | York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/york/minster-yard-beech) |
| 12-27 | X | The Cut-Leaved Hornbeam | York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/york/cut-leaved-hornbeam) |
| 12-27 | Y | The Elms of Kungstradgarden | Stockholm | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/stockholm/elms-of-kungstradgarden) |
| 12-27 | Z | The Plane of Westbury Garden | Bradford on Avon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bradford-on-avon/plane-of-westbury-garden) |
| 12-27 | Z | The Plane of Westbury Garden | Bradford on Avon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bradford-on-avon/plane-of-westbury-garden) |
| 12-27 | Z | The Plane of Westbury Garden | Bradford on Avon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bradford-on-avon/plane-of-westbury-garden) |
| 12-27 | Z | The Plane of Westbury Garden | Bradford on Avon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bradford-on-avon/plane-of-westbury-garden) |
| 12-27 | A1 |  | ? | a reader's photograph, published | not live yet |
| 12-27 | B1 |  | ? | a reader's photograph, published | not live yet |
| 12-27 | C1 | Roath Park Lake Pedunculate Oak | Cardiff | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cardiff/roath-park-lake-pedunculate-oak) |
| 12-27 | D1 | The Champion Planes of New Square | Dublin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/dublin/champion-planes-of-new-square) |
| 12-27 | D1 | The Provost's Plane | Dublin | a reader's photograph, published | [live](https://ancienttrees.app/dublin/provosts-plane) |
| 12-27 | E1 |  | ? | a reader's photograph, published | not live yet |
| 12-27 | E1 |  | ? | a reader's photograph, published | not live yet |
| 12-27 | C |  | ? | a reader's photograph, published | not live yet |
| 12-27 | F1 |  | ? | a reader's photograph, published | not live yet |
| 12-27 | G1 |  | ? | a reader's photograph, published | not live yet |
| 12-27 | H1 |  | ? | a reader's photograph, published | not live yet |
| 12-27 | I1 | The Tall Trunk of Wilderness Park | Lincoln, Nebraska | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lincoln-nebraska/tall-trunk-of-wilderness-park) |
| 12-27 | J1 | The Adlestrop churchyard yew | Adlestrop | a reader's photograph, published | [live](https://ancienttrees.app/adlestrop/adlestrop-churchyard-yew) |
| 12-27 | K1 |  | ? | a reader's photograph, published | not live yet |
| 12-27 | L1 | The Kansas Hawthorn of the Lily Pool | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/kansas-hawthorn-of-the-lily-pool) |
| 12-27 | M1 | The Centenary Fig of Plaza de España | Águilas | a reader's photograph, published | [live](https://ancienttrees.app/aguilas/centenary-fig-of-plaza-de-espana) |
| 12-26 | N1 | The Twisted Cedar of the Swamp Boardwalk | Wellfleet | a reader's correction changed the page | - |
| 12-26 | K | seo_004 (The Jaedong Lacebark Pine) | Seoul | a reader's feedback changed the page | - |
| 12-27 | O1 | per_012 (The Tuart by the Picnic Shelter) | Perth | a reader's correction changed the page | - |
| 12-27 | O1 | per_011 (The Many-Stemmed Tuart of Morley) | Perth | a reader's correction changed the page | - |
- From 41 readers: reader C 21, reader P 4, reader Z 4, reader H 3, reader K 3, reader X 3, reader D1 2, reader E1 2, reader O1 2, reader Q 2, reader A 1, reader A1 1, reader B 1, reader B1 1, reader C1 1, reader D 1, reader E 1, reader F 1, reader F1 1, reader G 1, reader G1 1, reader H1 1, reader I 1, reader I1 1, reader J 1, reader J1 1, reader K1 1, reader L 1, reader L1 1, reader M 1, reader M1 1, reader N 1, reader N1 1, reader O 1, reader R 1, reader S 1, reader T 1, reader U 1, reader V 1, reader W 1, reader Y 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-27 | The Elms of Kungstradgarden | Stockholm | - | reject | - |
| 2026-12-26 | The Soldier’s Beech | - | - | hold | - |
| 2026-12-26 | a tree we do not map | London | - | lead | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | Sycamore in Augusta | - | - | hold | - |
| 2026-12-24 | 100BC1D1-A417-4DAF-863B-6082608E3629 | - | - | lead | - |
| 2026-12-24 | A tree in Tronchet | - | - | hold | - |
| 2026-12-23 | a tree we do not map | London | - | hold | - |
| 2026-12-23 | a tree we do not map | London | - | hold | - |
| 2026-12-23 | A tree in Baarn | - | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** cambridge (2 times), barcelona, burbank ca, cali, canada, dance floor tree, danderyd, dublin, granby, nebraska, newport, oregon, orlando, porltand, oregon, quebec, rlgin, suede, texas.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 2268 | 527 |
| unknown | 1322 | 305 |
| map | 711 | 333 |
| feed | 127 | 30 |
| profile | 93 | 25 |
| map/tree | 74 | 29 |
| my-trees | 54 | 21 |
| discover/trending | 36 | 16 |
| link | 34 | 26 |
| map/treeMap | 32 | 8 |
| discover/more-near-you | 30 | 9 |
| discover/index | 29 | 10 |

| Discover row | Taps | People |
|---|---:|---:|
| trending | 37 | 16 |
| more-near-you | 30 | 9 |
| records | 27 | 21 |
| cities | 25 | 22 |
| visitors | 10 | 9 |
| countries | 7 | 7 |
| lists | 2 | 2 |
| best | 2 | 1 |
| species | 1 | 1 |

| Profile numbers page | Whose | Times | People |
|---|---|---:|---:|
| opened | mine | 7 | 4 |
| opened | other | 4 | 2 |
| oldest-near | mine | 2 | 2 |
| species-mine | other | 1 | 1 |
| oldest | mine | 1 | 1 |
| species-mine | mine | 1 | 1 |
| species-grey | mine | 1 | 1 |
| find-species | mine | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-18 | 5 | 41 | 12.2% | 16.2 |
| 12-19 | 2 | 52 | 3.8% | 25.5 |
| 12-20 | 1 | 39 | 2.6% | 26.9 |
| 12-21 | 4 | 33 | 12.1% | 26.0 |
| 12-22 | 4 | 46 | 8.7% | 24.1 |
| 12-23 | 3 | 36 | 8.3% | 17.1 |
| 12-24 | 6 | 54 | 11.1% | 12.0 |
| 12-25 | 47 | 160 | 29.4% | 9.7 |
| 12-26 | 33 | 1096 | 3.0% | 7.9 |
| 12-27 *partial* | 13 | 571 | 2.3% | 7.0 |
| **window** | **118** | **2128** | **5.5%** | |
- Top queries (10d): ancient trees app (i83, p1); ancient trees (i96, p5); ancient trees map (i5, p3); app ancient trees (i4, p1); ancient tree (i55, p10)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-21 | 207 | 10 | 4.8% |
| 12-22 | 226 | 17 | 7.5% |
| 12-23 | 179 | 3 | 1.7% |
| 12-24 | 155 | 8 | 5.2% |
| 12-25 | 160 | 15 | 9.4% |
| 12-26 | 140 | 9 | 6.4% |
| 12-27 | - | - | 0.0% |
| **7 days** | **1067** | **62** | **5.8%** |
- Week before: 1507 impressions, 54 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

**Monday: the slow tables.** They rarely change a day's decision, so they come once a week.

**Website actions, ever** (the events table begins 2026-08-01, when the funnel was repaired; a zero has never fired at all)

| Action | Ever |
|---|---:|
| app-cta | 245 |
| search-home | 231 |
| search-bar | 42 |
| signin-open | 37 |
| search-explore | 36 |
| home-country | 30 |
| mail_arrived | 24 |
| share_arrived | 20 |
| signin-done | 17 |
| search-empty-home | 14 |
| home-visitors | 12 |
| home-fav | 12 |
| feed-grid | 10 |
| empty-place-add | 10 |
| share_tapped | 9 |
| directions | 7 |
| tree-photo-sent | 7 |
| app-page-badge-play | 6 |
| search-bar-m | 5 |
| signin-link-sent | 5 |
| signin-oauth | 4 |
| signin-code | 4 |
| app-open | 3 |
| plus-open | 2 |
| home-oldest | 2 |
| app-page-badge | 1 |
| save | 1 |
| search-none-explore | 1 |
| home-species | 1 |
| search-empty-explore | 1 |
| search-none-home | 1 |
| waitlist-submit | 0 |
| worthit-not worth it | 0 |
| worthit-worth it | 0 |
| **all** | **800** |

**App events, ever** (measured since 2026-08-30)

| What | Ever |
|---|---:|
| app_open | 25114 |
| tab | 13234 |
| tree_opened | 41287 |
| directions | 1026 |
| tree_saved | 1748 |
| tree_visited | 696 |
| sighting_recorded | 1693 |
| sync_skipped | 0 |
| sync_failed | 15 |
| pin_tapped | 27015 |
| location | 11469 |
| map_moved | 5587 |
| signin_step | 5415 |
| app_exit_counts | 4095 |
| signin_shown | 2608 |
| signin_done | 1958 |
| app_exit_abnormal | 769 |
| share_tapped | 738 |
| discover_tap | 482 |
| $rageclick | 360 |
| push-asked | 272 |
| tree_next | 247 |
| feed_filter | 222 |
| plus-open | 219 |
| pin_dropped | 218 |
| feed_layout | 85 |
| push-allowed | 71 |
| $exception | 60 |
| signin_apple_error | 30 |
| tap_unanswered | 20 |
| plus-answer | 20 |
| $push_notification_opened | 16 |
| plus-tellme | 13 |
| stats-open | 11 |
| app_crash_note | 8 |
| stats-tap | 7 |
| push-opened | 7 |
| app_hang | 3 |
| **all** | **146838** |

**What readers told us** (7 days, structure only; the words stay in the database)

| Day | Tree | What | Note | From | Outcome |
|---|---|---|---|---|---|
| 12-21 | DB747E84-CDA5-49A6-B109-0212AC2948 | tree sent in | 249 chars, read it in the database | 2f5e | - |
| 12-21 | 1DBF2014-E724-4038-94DA-160BB7A19E | tree sent in | - | 86c2 | - |
| 12-21 | The Aston Oak | Hi Hidde, thank you.
Can I edit th | - | d017 | - |
| 12-21 | A6061F31-06E1-4231-BDF5-573837D20E | Yes, Sunday.

Ok great. I'll see w | - | bf5d | - |
| 12-21 | 00F8F529-493A-4598-A1CE-6404C98AAF | tree sent in | 676 chars, read it in the database | 7009 | - |
| 12-21 | ell_001 (The Winnie the Pooh Oak) | correction sent in | 968 chars, read it in the database | d017 | changed |
| 12-21 | The Aston Oak | Great Hidde,
If you could add mayb | 93 chars | d017 | - |
| 12-21 | 5956A950-5F99-4038-B795-02402410CF | tree sent in | 127 chars, read it in the database | a96c | - |
| 12-21 | B857F880-F788-4EF9-897E-70196EAB05 | tree sent in | 21 chars, read it in the database | 3385 | - |
| 12-22 | 7D81EC3F-7B0F-4ACC-902F-5DED18E041 | Hi Hidde,

Yes I can have a look o | - | 886d | - |
| 12-22 | - | Hello!

Thanks for reaching out! C | - | 3832 | - |
| 12-22 | 0778F333-2D93-47CD-86B5-0DE96AEB79 | tree sent in | - | cbe1 | - |
| 12-22 | B3DD59A4-4BB7-48E6-8ED9-8A22638E45 | tree sent in | - | 3b58 | - |
| 12-22 | 5000B836-B861-4999-9519-BD9CA7A7A4 | tree sent in | - | c540 | - |
| 12-22 | The Ginkgo below the Faro de Moncl | correction sent in | 61 chars, read it in the database | c540 | holds |
| 12-22 | 40C70A2C-9B6E-48EF-AE72-C14ABAB407 | tree sent in | - | cb91 | - |
| 12-23 | BC700C57-8ED5-4706-883A-F71390612A | tree sent in | 54 chars, read it in the database | c457 | - |
| 12-23 | Big Banyan Tree | tree sent in | - | 8274 | changed |
| 12-23 | 51D34C55-5C1E-40F5-9362-0389DE32D1 | tree sent in | 211 chars, read it in the database | 3073 | - |
| 12-23 | 81782C72-3426-4596-8053-42BADF39F3 | tree sent in | 281 chars, read it in the database | 267a | - |
| 12-23 | 5C28F26F-FCE6-422C-91F8-B8D87E6C8C | tree sent in | 296 chars, read it in the database | 7e0c | - |
| 12-23 | 325DF70B-F50C-4B6C-9DB6-52F70390D3 | tree sent in | - | 7e0c | - |
| 12-23 | F40ED7CF-13D6-4480-8959-A3675EAD45 | Hi Hidde,

Thanks for letting me k | 541 chars | cd40 | - |
| 12-23 | F2443408-A69C-479B-BEBD-F9F0F65CB1 | tree sent in | 452 chars, read it in the database | 3471 | - |
| 12-24 | D0DD5049-DCEB-42D0-8A34-AB29B3A968 | tree sent in | 122 chars, read it in the database | 5b0d | - |
| 12-24 | seo_006 (The Hwayang-dong Zelkova) | correction sent in | 23 chars, read it in the database | 886d | changed |
| 12-24 | 2FE67260-B874-4ED5-98F2-C373B5316F | tree sent in | - | c72b | - |
| 12-24 | B777E8ED-5B12-4F4D-8C7F-767F1291E2 | tree sent in | - | 8073 | - |
| 12-24 | - | [image | 995 chars | no acct | - |
| 12-24 | 0CAFEB59-46EF-4DB8-892E-5B62E66142 | Hello,

Yes, I’d love to be an amb | 539 chars | 4c3e | - |
| 12-24 | 0ECCFD35-D9A7-4796-8F67-84CAB634B9 | report | 220 chars | 4c3e | holds |
| 12-24 | B5CADB4D-D19D-4F2F-AB42-EF31040D88 | tree sent in | 371 chars, read it in the database | cd3f | - |
| 12-24 | BB4FA165-8CB8-436B-ADF5-DE984334D7 | report | 210 chars | 4c3e | holds |
| 12-24 | 5824764C-FC57-4545-ACBC-1B66882368 | report | 220 chars | 4c3e | holds |
| 12-24 | 100BC1D1-A417-4DAF-863B-6082608E36 | tree sent in | - | c6ee | - |
| 12-24 | A018217B-BA25-4F02-B40F-E0F2521EBD | tree sent in | - | 415b | - |
| 12-24 | 39F14880-0A73-47F5-89F8-06803D3864 | tree sent in | 9 chars, read it in the database | 0f2d | - |
| 12-24 | 3F521370-F6AD-42F2-B583-7C4892A7AC | tree sent in | 9 chars, read it in the database | 0f2d | - |
| 12-24 | 042E3691-E5B1-43F4-A02B-FE414DC183 | tree sent in | - | c72b | open_question |
| 12-24 | 52E794DA-1515-4EC2-9C97-503DD4B9CE | tree sent in | 88 chars, read it in the database | 0a07 | - |
| 12-24 | The Forked Beech of St Ives | correction sent in | 91 chars, read it in the database | ca7c | changed |
| 12-25 | 8C39CAEA-04E5-4885-A5CC-C8C4BE4C66 | tree sent in | 103 chars, read it in the database | 9859 | - |
| 12-25 | Indian Banyan tree | tree sent in | 80 chars, read it in the database | 8274 | - |
| 12-25 | 961716A4-4584-4B93-835B-45A7C60166 | tree sent in | 94 chars, read it in the database | ec33 | - |
| 12-25 | BEFC5B75-558B-40DF-B36E-A77487CC87 | tree sent in | - | 417f | - |
| 12-25 | Bettws Newydd Yew | correction sent in | 91 chars, read it in the database | 9791 | changed |
| 12-25 | The Terebinth of Apesia | correction sent in | 93 chars, read it in the database | 9791 | changed |
| 12-25 | 34905235-89F5-4619-B36D-3F14021234 | tree sent in | - | af57 | - |
| 12-25 | Cape Town | ambassador request | - | 48e4 | - |
| 12-25 | A248C08D-C245-4E32-819F-11F8DFBB08 | tree sent in | - | 4580 | - |
| 12-25 | B386E84F-7BF3-400B-95AC-73143B129D | tree sent in | - | 4580 | - |
| 12-25 | AAEDA51D-ABFB-4422-BE88-1FAA58B6AC | tree sent in | - | 4580 | - |
| 12-25 | 679652EC-8067-4608-B88B-846497C2DE | tree sent in | - | 44b1 | - |
| 12-25 | 122304C6-8709-4011-B6C9-D2EE850510 | tree sent in | - | 44b1 | - |
| 12-25 | D31606EC-BE2C-4FB9-B766-CFAB31FD24 | tree sent in | - | 44b1 | - |
| 12-25 | 01014269-F329-4163-879C-F05C747FE4 | tree sent in | - | 0fd0 | - |
| 12-25 | The Plane of the Boschetto Roundab | correction sent in | 171 chars, read it in the database | c667 | holds |
| 12-25 | Boulder | ambassador request | - | 4621 | - |
| 12-25 | kra_040 (The Tall Conifer of Aleja | correction sent in | 198 chars, read it in the database | 44b1 | changed |
| 12-25 | C525D442-6AA7-43A1-8253-E67250D042 | tree sent in | 103 chars, read it in the database | 6667 | - |
| 12-25 | The Beverly Hills Moreton Bay Fig | correction sent in | 91 chars, read it in the database | 147d | changed |
| 12-25 | F038FC76-6AB0-4EE4-9A57-3B3EECBAAD | tree sent in | - | 0cb5 | - |
| 12-25 | 9FFE35A0-8C69-421B-80E3-D5FF1947C5 | tree sent in | - | 0cb5 | - |
| 12-25 | 62D65D2F-B3A3-4DB5-BFEC-9BB3D5DCD0 | tree sent in | - | 0cb5 | - |
| 12-25 | A100EB7D-5C8B-4A45-8C24-9C5C9E2A83 | tree sent in | - | 0cb5 | - |
| 12-25 | FF06BB23-19B8-4576-ABC6-958E79F5B1 | tree sent in | - | b5fa | - |
| 12-25 | 795D8932-CEA4-468D-9C1B-83103AADD7 | tree sent in | 23 chars, read it in the database | 5e66 | - |
| 12-25 | C525D442-6AA7-43A1-8253-E67250D042 | I would be glad to serve as ambass | - | 6667 | - |
| 12-25 | 663684FD-15D3-48A8-9189-62D5743D08 | tree sent in | 105 chars, read it in the database | b5fa | - |
| 12-25 | 248D0FA1-7A89-4977-BFBC-9FB120AB92 | tree sent in | 82 chars, read it in the database | b5fa | open_question |
| 12-25 | Burbank's Royal Walnut | correction sent in | 91 chars, read it in the database | 0d24 | changed |
| 12-25 | Atlanta's tallest measured tree, M | correction sent in | 90 chars, read it in the database | cdab | changed |
| 12-25 | 76206847-D61F-4691-A87F-18452EB2C2 | tree sent in | 52 chars, read it in the database | b5fa | - |
| 12-25 | The Big Tree of Peel Forest | correction sent in | 169 chars, read it in the database | f0aa | holds |
| 12-25 | C525D442-6AA7-43A1-8253-E67250D042 | Glad to help as I understand your  | - | 6667 | - |
| 12-25 | 9346A413-9678-4046-8F2B-266A66952E | tree sent in | 121 chars, read it in the database | d1c3 | - |
| 12-25 | Pando | correction sent in | 92 chars, read it in the database | 6326 | changed |
| 12-25 | 92825933-E620-4FC7-9D9F-F90DCD7155 | tree sent in | - | a94a | - |
| 12-26 | A100EB7D-5C8B-4A45-8C24-9C5C9E2A83 | Perfect!
Inviato da iPhone | - | 0cb5 | - |
| 12-26 | The Twisted Cedar of the Swamp Boa | correction sent in | 91 chars, read it in the database | d9b6 | changed |
| 12-26 | The Kaimai Kauri above Katikati | correction sent in | 30 chars, read it in the database | 23b6 | holds |
| 12-26 | 0E6EB1A6-704C-4F34-8EF4-D263E3E89E | tree sent in | 55 chars, read it in the database | 29b2 | open_question |
| 12-26 | 80894E6C-CEDA-44CB-A20B-69FF44A3A5 | tree sent in | 58 chars, read it in the database | a878 | open_question |
| 12-26 | 82E5A490-CB9A-4469-85DE-9F86D7B6A0 | tree sent in | 40 chars, read it in the database | a878 | - |
| 12-26 | 9D272E8F-DDDB-4E2D-A69A-346F0D2FAA | tree sent in | - | f5fc | - |
| 12-26 | 409FADA3-AE57-489E-9A2E-5EA49620FC | tree sent in | - | f5fc | - |
| 12-26 | 41707FB3-3998-47DE-8AA3-C3B79B9149 | tree sent in | 438 chars, read it in the database | f5fc | - |
| 12-26 | 45F426CB-9119-4BB1-BD78-169604385A | tree sent in | 107 chars, read it in the database | f5fc | - |
| 12-26 | 173F1D10-525D-48BA-B583-B6C2E1C6E3 | tree sent in | 688 chars, read it in the database | f5fc | - |
| 12-26 | 8DEFBACA-0616-42F6-92F3-3AFE0056DB | tree sent in | 708 chars, read it in the database | f5fc | - |
| 12-26 | C1661429-F9F0-479A-BA56-983C9C0AC9 | tree sent in | 695 chars, read it in the database | f5fc | - |
| 12-26 | B2361E29-3FE1-44C4-8F38-A592C1BC71 | tree sent in | 826 chars, read it in the database | f5fc | - |
| 12-26 | CB51F496-B079-4885-B475-62B206A467 | tree sent in | 123 chars, read it in the database | f5fc | - |
| 12-26 | 2E72F578-5089-4A82-9612-C4BB2D7CCD | tree sent in | - | f5fc | - |
| 12-26 | D6C0370D-68E9-4664-AAF3-620E49FABA | tree sent in | - | f5fc | - |
| 12-26 | 96759107-C9C3-4276-86A0-5CA11EA70D | tree sent in | - | f5fc | - |
| 12-26 | FABC5497-1E1D-4364-8806-92F525AD68 | tree sent in | 906 chars, read it in the database | c6f9 | - |
| 12-26 | 2359F9E1-BE59-4D7C-83DC-1D738D6100 | tree sent in | - | f5fc | - |
| 12-26 | 147F202A-C072-4056-8515-3BA2C8470A | great! | - | 123d | - |
| 12-26 | 406B2A2A-2517-467B-943A-A6F1692248 | tree sent in | - | ae96 | - |
| 12-26 | seo_004 (The Jaedong Lacebark Pine | report | wrong location | 886d | changed |
| 12-26 | seo_004 (The Jaedong Lacebark Pine | report | wrong location | 886d | holds |
| 12-26 | - | 😃

Aaron Ellison reacted via Gmail | 108 chars | a430 | - |
| 12-26 | 8485C272-32FC-41FC-80E7-97E1B37C1C | tree sent in | - | 2daf | - |
| 12-26 | F40ED7CF-13D6-4480-8959-A3675EAD45 | Dear Hidde,

Thank you for adding  | - | cd40 | - |
| 12-26 | A100EB7D-5C8B-4A45-8C24-9C5C9E2A83 | Perfect!
Inviato da iPhone | - | 0cb5 | - |
| 12-26 | 147F202A-C072-4056-8515-3BA2C8470A | i understand

though dodging the T | - | 123d | - |
| 12-26 | FB9C856D-C7E9-4E76-8ECB-3D3B924085 | tree sent in | - | f757 | - |
| 12-26 | 997E962A-1E5A-48A5-8A44-14B41C4BD3 | tree sent in | 42 chars, read it in the database | 14e6 | - |
| 12-26 | 787F5BAE-CBA2-4883-B963-1A7D295AAB | tree sent in | 56 chars, read it in the database | 6169 | - |
| 12-27 | 7D81EC3F-7B0F-4ACC-902F-5DED18E041 | Hi,

Yes that’s fine. Only the loc | - | 886d | - |
| 12-27 | B132716D-084B-4980-8986-6EFCA786C6 | tree sent in | 8 chars, read it in the database | a833 | - |
| 12-27 | per_012 (The Tuart by the Picnic S | correction sent in | 237 chars, read it in the database | e388 | changed |
| 12-27 | per_011 (The Many-Stemmed Tuart of | correction sent in | 337 chars, read it in the database | e388 | changed |
| 12-27 | 7C3AB911-2013-4CCA-A7A9-17047ACB6B | tree sent in | - | 8163 | - |
| 12-27 | C305BD52-A9C9-4698-B4CC-BED3BCEEBD | tree sent in | - | 9b03 | - |
| 12-27 | 11CE69BD-8647-48FA-BF8F-EDB83DCB40 | tree sent in | 887 chars, read it in the database | aa47 | - |
| 12-27 | 543E385C-81EE-4220-B99C-5EC993B5EC | tree sent in | - | e390 | - |
| 12-27 | B623BB7E-8E12-474A-AAB5-8A666488BC | tree sent in | - | e390 | - |
| 12-27 | 697A7021-11E7-4661-A702-010AB92B30 | tree sent in | - | f5fc | - |
| 12-27 | 7C552D79-9302-421F-B006-C1FE7C0313 | tree sent in | 102 chars, read it in the database | 1e66 | - |
| 12-27 | 36558599-F93E-43CA-9935-B05DDFE8C6 | tree sent in | 273 chars, read it in the database | 3eb9 | - |
| 12-27 | 8FC724B5-1861-4C99-B549-EF24F98CB9 | tree sent in | - | 9098 | - |
| 12-27 | 5A629F8B-1BDD-4B40-951A-A71EA72374 | tree sent in | 71 chars, read it in the database | f9ef | - |
| 12-27 | A09C3EFC-58CE-4E75-BA04-C924A14612 | tree sent in | - | 9b45 | - |

- 1 arrived signed out, so they cannot be told apart.
- 124 rows from 76 accounts.

**App Store downloads** (Apple's own count, not PostHog)

| Day | Downloads |
|---|---:|
| 2026-12-19 | 14 |
| 2026-12-20 | 15 |
| 2026-12-21 | 8 |
| 2026-12-22 | 11 |
| 2026-12-23 | 11 |
| 2026-12-24 | 22 |
| 2026-12-25 | 396 |
| 2026-12-26 | 90 |
| **8 days** | **567** |
- First-time downloads only, which is what App Store Connect's Trends screen counts; redownloads and updates are not in this table.

**Where the downloads came from** (7 days, Apple's attribution)

| Came from | Via | Downloads |
|---|---|---:|
| App Store search | - | 349 |
| Web referrer | - | 132 |
| App referrer | - | 81 |
| App Store browse | - | 5 |
| **window** | | **567** |
- Countries: US (442); GB (36); CA (18); IT (13); AU (10); SE (10)
- Apple's own source split, first-time downloads only. "Web referrer" with our own domain is the site's app page; "App Store search" is somebody who typed into the store. "Unavailable" is Apple's word for a source it could not attribute.

**Bing's index** (pages crawled and in index, Bing Webmaster Tools)

| Day | Pages crawled | Pages in index |
|---|---:|---:|
| 12-21 | 349 | 6053 |
| 12-22 | 372 | 6087 |
| 12-23 | 358 | 6098 |
| 12-24 | 330 | 6122 |
| 12-25 | 294 | 6128 |
| 12-26 | 388 | 6128 |
| 12-27 | 262 | 6128 |
- In index the week before: 6009.

**Who they are** (full cut, Mondays)
Audience, 28 days of search (282 clicks, 4428 impressions):
- Countries: usa c72/i805; ita c60/i210; gbr c33/i467; nld c15/i125; deu c14/i175
- Devices: MOBILE c216/i2551; DESKTOP c61/i1821; TABLET c5/i56
- Landing pages: / c205/i1139; /app c8/i87; /glasgow c4/i9; /montreal c4/i49; /munich c4/i36
- Search language (top 100 named queries, crude match, most clicks are in queries Google withholds): English 71q c160/i733; unclassified 21q c2/i181; German 2q c0/i14; Portuguese 3q c0/i4; French 1q c0/i3; Italian 2q c0/i2

**Google Analytics** (last 7 days, visitors who accepted cookies)

| Day | People | New | Returning | Visits | Pageviews | Engaged visits |
|---|---:|---:|---:|---:|---:|---:|
| 12-21 | 11 | 7 | 4 | 23 | 89 | 18 |
| 12-22 | 7 | 5 | 2 | 18 | 77 | 7 |
| 12-23 | 13 | 10 | 3 | 18 | 37 | 10 |
| 12-24 | 11 | 8 | 3 | 14 | 45 | 7 |
| 12-25 | 81 | 76 | 5 | 108 | 224 | 55 |
| 12-26 | 41 | 28 | 13 | 59 | 110 | 24 |
| 12-27 | 22 | 18 | 4 | 34 | 84 | 19 |
| **window** | | **152** | | **274** | **666** | **140** |
- People per day are not summed: one person on two days is one person, and GA counts them once per day.
- Coming back (28 days): 151 returning against 525 new, 22% of the people GA saw.

| Page | Pageviews | People |
|---|---:|---:|
| /explore | 165 | 99 |
| / | 151 | 74 |
| /profile | 30 | 2 |
| /feed | 27 | 6 |
| /united-states | 11 | 8 |
| /london/great-plane-of-brunswick-square | 9 | 1 |
| /auth | 8 | 4 |
| /los-angeles | 8 | 4 |
| /account | 7 | 3 |
| /app | 6 | 4 |

| Came from | Visits | People |
|---|---:|---:|
| (direct) / (none) | 143 | 93 |
| google / organic | 34 | 23 |
| goodnewsnetwork.org / referral | 20 | 13 |
| weekly / email | 17 | 4 |
| theguardian.com / referral | 16 | 12 |
| accounts.google.com / referral | 14 | 1 |
| (not set) / (not set) | 9 | 8 |
| share / app | 9 | 5 |
- GA sees only visitors who pressed Accept on the cookie bar; read it as a sample.

Backlinks (watched pages):
| Site | Links to | rel | First seen |
|---|---|---|---|
| getlisbon.com | /lisbon | followed | 2026-09-08 |
| getlisbon.com | /pt/lisbon | followed | 2026-09-08 |
| www.baumkunde.de | /copenhagen | followed | 2026-09-26 |
| www.baumkunde.de | /rogalin/russ-oak | followed | 2026-09-26 |
| wilder.pt | / | followed | 2026-10-24 |
5 linking page(s), 5 followed. Checked by fetching the page: a link with rel="noreferrer" never appears in the referrer table, so these two lines measure different things and neither replaces the other. Unknown links stay a manual read of Search Console's Links report. This run read 12 of 12 fetched (0 unreachable), out of 28 watched pages.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-27T06:12 | 6.2 | 0 | 5 | 1 | - |
| 12-27T08:32 | 7.7 | 0 | 5 | 1 | - |
| 12-27T14:31 | 8.2 | 0 | 10 | 0 | - |
| 12-27T17:12 | 39.2 | 0 | 8 | 4 | Algiers, Arezzo, Atlanta, Auckland, +1 more |
| 12-27T17:57 | 31.8 | 1 | 14 | 2 | Istanbul +1, Barmstedt, Benmore, Big Bear Lake, +3 more |
| 12-27T20:52 | 23.5 | 0 | 12 | 3 | Bryn Coed, Buxted, Calvert, Cannock Chase, +4 more |
| 12-27T21:50 | 7.3 | 0 | 8 | 0 | Aguilas |
| 12-27T23:52 | 6.8 | 0 | 5 | 1 | - |
| **8 runs** | **131** | **1** | **67** | | |

- 7 of 8 produced no trees; 1 to 4 commands refused per run; last build that went live: 0h ago.

**What they made**

- Readers told their tree or photograph is live, after the deploy
- night run: fourth attempt, nothing ready to write
- night run: third attempt, two candidates checked and left out
- night run: second attempt, nothing ready to write
- night run: notes read, nothing else to take
- Record when each page last changed
- reader judge: a fourth Demo test upload for the Totteridge Yew rejected
- Readers told their tree or photograph is live, after the deploy
- reader judge: a third Demo test upload for the Totteridge Yew rejected
- night run: fourth attempt, log, nothing left on the ladder
- night run: third attempt, log, nothing left on the ladder
- night run: second attempt, log, nothing left on the ladder
- night run: log, nothing left on the ladder
- Photographs readers sent, queued for a look; vouched ones live

**Reader photographs in a strip, live first, not yet looked at** (2)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 12-26 | The Willow Oak of Magnolia Street | Winston-Salem | `sightings_publish.py --unstrip a6cb5b70-db17-4905-90b9-1f8b313b1dcf` |
| 12-26 | The Willow Oak of Magnolia Street | Winston-Salem | `sightings_publish.py --unstrip dabd48fe-ec5d-4d9d-935c-f42b767b942a` |

Machine: 12 chain attempts yesterday, 12 got real work time (~231 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c92/i577); /app (c3/i35); /seville (c2/i51); /oslo (c2/i8); /explore (c1/i45)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'alte bäume in der nähe' (i7, p7)
    - '2000 year old tree' (i3, p62)
    - 'abhorrent tree near me' (i3, p6)
    - 'alte bäume karte' (i3, p2)
    - 'ancestral trees' (i2, p48)
    - '"remarkable ones"' (i1, p5)
    - 'aback tree near me' (i1, p5)
    - 'aberrant applewood near me' (i1, p3)
    - and 9 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 307 | 34 | 99 | 0.32 | 0 |
| Not yet rich | 826 | 91 | 495 | 0.60 | 6 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| fortingall | 0 | 77 | 0.0% | 20.4 | 0.8% | fortingall yew (i46, p13) |
| olympic-national-park | 0 | 75 | 0.0% | 9.0 | 3.0% | duncan cedar (i62, p5) |
| kantharpura | 0 | 71 | 0.0% | 8.1 | 3.5% | mahakali vad (i22, p9) |
| barcelona | 0 | 62 | 0.0% | 10.3 | 2.4% | barcelona trees (i4, p62) |
| seville | 2 | 57 | 3.5% | 5.4 | 6.1% | how old (i2, p1) |
| howrah | 0 | 56 | 0.0% | 11.3 | 2.1% | the great banyan (i8, p8) |
| copenhagen | 0 | 50 | 0.0% | 18.7 | 0.9% | where can you find trees (i10, p59) |
| london | 2 | 44 | 4.5% | 18.8 | 0.9% | great trees of london (i2, p98) |
| charleston | 0 | 44 | 0.0% | 20.6 | 0.8% | angel oak (i5, p18) |
| lisbon | 1 | 42 | 2.4% | 11.7 | 1.9% | arvore das lagrimas (i2, p91) |
| malaga | 0 | 41 | 0.0% | 19.5 | 0.8% | árboles históricos de málaga (i7, p84) |
| paris | 1 | 37 | 2.7% | 17.1 | 1.0% | arbres paris (i2, p7) |
| kyoto | 2 | 35 | 5.7% | 5.5 | 6.0% | kyoto trees (i4, p5) |
| berlin | 0 | 30 | 0.0% | 10.9 | 2.2% | berlin tree (i2, p10) |
| palermo | 0 | 26 | 0.0% | 6.7 | 4.3% | giardini reali palermo (i4, p4) |
| munich | 0 | 20 | 0.0% | 6.2 | 4.8% | - |
| amsterdam | 0 | 20 | 0.0% | 2.3 | 13.8% | - |
| dartmoor | 0 | 19 | 0.0% | 9.3 | 2.9% | wistman's wood (i1, p24) |
| tenerife | 0 | 19 | 0.0% | 10.4 | 2.4% | drago milenario (i3, p10) |
| orchha | 0 | 18 | 0.0% | 4.2 | 7.8% | orchha famous tree (i3, p8) |
| venice | 0 | 16 | 0.0% | 8.2 | 3.4% | are there trees in venice (i2, p6) |
| nice | 0 | 14 | 0.0% | 3.6 | 9.1% | nice tree (i1, p6) |
| madrid | 1 | 13 | 7.7% | 5.8 | 5.3% | trees in madrid (i1, p5) |
| porto | 1 | 12 | 8.3% | 8.1 | 3.5% | - |
| edinburgh | 0 | 12 | 0.0% | 7.4 | 3.8% | - |
| east-hampton | 0 | 11 | 0.0% | 7.0 | 4.0% | ancient sourwood (i2, p9) |
| sources | 0 | 11 | 0.0% | 8.8 | 3.1% | significant tree register (i1, p35) |
| south-korea | 0 | 11 | 0.0% | 11.3 | 2.1% | common trees in korea (i2, p4) |
| kochi | 1 | 10 | 10.0% | 10.2 | 2.4% | ponnurunni (i1, p25) |

- Plus 237 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, oahu, tokyo, new-york, brussels, dublin.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 17 people in 7 days, 6 of them got in afterwards.

## 2026-12-26 (previous UTC day)

**Today: 22 tree submissions and 6 feedback reports arrived yesterday (1139 submissions of every kind in all); 192 accounts were opened yesterday (3271 accounts in all).**

**North star: 614 people have uploaded a tree or photo of their own (+60 this week); 138 of them did it on more than one day (+19). 1226 of 5706 trees have a photograph of their own (+127 this week); 690 only a stock photo, 3790 none.**

**Where did they come from?** (a country far above its normal day, and articles about us)

- **United States: 107 new phones** (normally 5); website 14 new (normally 1). Source: the tail of 2026-12-25's spike (Aaron Parnas's Christmas newsletter (25 December) and Good News Network (24 December)).
- **Sweden: 23 new phones** (normally 0); website 3 new (normally 0). Possible source: [Mitt i Stockholm, Holländska hyllningen: 500-åriga trädet värt en omväg](https://news.google.com/rss/articles/CBMimwFBVV95cUxPWkllZTZuVUhULWYxRVA2Y0NRUnRMcDM1THVRc3JmWkJNMGhnRXUxTnVHT1FtT2hVTHBUZFZJM2FTSU11amppTEoySHpJdVJWUlIyeTJoZWdXUlB6aFRDWk9lQ2ViU1FRUzdLTnVHTmlwanlOSmRybWY3Z2JzeGtPeS1EcUN3aTdXUEtqZnBvR254SWtWQnhNZUd0RQ?oc=5).
- In the news: [Holländska hyllningen: 500-åriga trädet värt en omväg](https://news.google.com/rss/articles/CBMimwFBVV95cUxPWkllZTZuVUhULWYxRVA2Y0NRUnRMcDM1THVRc3JmWkJNMGhnRXUxTnVHT1FtT2hVTHBUZFZJM2FTSU11amppTEoySHpJdVJWUlIyeTJoZWdXUlB6aFRDWk9lQ2ViU1FRUzdLTnVHTmlwanlOSmRybWY3Z2JzeGtPeS1EcUN3aTdXUEtqZnBvR254SWtWQnhNZUd0RQ?oc=5), Mitt i Stockholm (2026-12-26)

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 142 | 89 |
| ... of which from search | every search engine | 25 | 20 |
| ... from Google | Google's recovery | 20 | 12 |
| ... from Bing | Bing | 0 | 1 |
| Website visitors who came back | people who stay | 33 | 41 |
| App downloads, iPhone (first-time) | people | 477 | 113 |
| App downloads, Android (new phones) | people | 239 | 932 |
| New accounts | people | 883 | 893 |
| Phones back within 30 days | people who stay | 852 of 2087 | 2209 of 5936 |
| Trees saved to Want to go | intent | 169 | 131 |
| Trees collected | goal 1: stood at a tree | 148 | 135 |
| Readers' contributions | data: trees, photos, corrections | 213 | 209 |
| Worth-it votes | one tap, not a contribution | 56 | 53 |
| Shares (app and web) | word of mouth, since 10-30 | 71 | 154 |
| Visits from a shared link | what sharing brings | 55 | 13 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | 8% | 14% of 44 |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | 15% | 24% of 29 | ... | ... |
| 14 Dec | 580 | ... | ... | ... | ... |

**Quality**: Web green, iOS green, Android orange, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Open bugs | green | green | orange: 1 open, 1 found by people, 1 older than 7 days |

**Plus question** (27 answers, 1 new; 14 asked to be told; 15 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 13 |
| Seasonal alerts when trees are at their best | 12 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 5 |

**Fixed since 13 Dec: 1.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 26 Dec | Web | A reader's yes to the mail "Ambassador for <place>?" was never picked up | a person | yes |

**New ambassadors yesterday: 2.** Bristlecone (Boston); Hollow Sequoia 6236 (Chicago). Each got the mail and the badge automatically; 88 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (1; everything else handled and recorded, 201 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 3058 | your call | Ambassador wish by mail: badge for Manistee granted; their question about an archive in Michigan is his, suggested answer in drafts/reply-reader-3058-2026-12-25.md |

Reader judge: 126 agent minutes yesterday, 441 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 14 | 11 | 7 | 13 | 11 | 81 | 41 | **178** |
| Google clicks | 1 | 4 | 4 | 3 | 6 | 47 | 27 | **92** |
| Bing clicks | 6 | 10 | 17 | 3 | 8 | 15 | – | **59** |
| iPhone downloads | 15 | 8 | 11 | 11 | 22 | 396 | – | **463** |
| Android first opens | 22 | 10 | 18 | 7 | 18 | 135 | 76 | **286** |
| New accounts | 45 | 25 | 43 | 40 | 64 | 474 | 192 | **883** |

*Using*

| | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 189 | 122 | 150 | 155 | 178 | 489 | 297 | **1312** |
| Android app phones | 71 | 49 | 59 | 45 | 46 | 197 | 142 | **486** |
| Trees opened in the app | 554 | 395 | 435 | 353 | 396 | 1688 | 1252 | **5073** |
| Saves | 10 | 24 | 14 | 4 | 16 | 77 | 24 | **169** |
| Trees collected | 12 | 6 | 4 | 5 | 14 | 18 | 19 | **78** |

*Giving*

| | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 13 | 5 | 4 | 7 | 10 | 24 | 22 | **85** |
| Website photos | 0 | 3 | 0 | 1 | 0 | 7 | 0 | **11** |
| iPhone photos | 14 | 11 | 3 | 9 | 21 | 31 | 38 | **127** |
| Android photos | 11 | 2 | 6 | 2 | 6 | 10 | 8 | **45** |
| Tree notes | 9 | 6 | 0 | 5 | 8 | 13 | 14 | **55** |
| Photo likes | 31 | 5 | 30 | 3 | 11 | 29 | 13 | **122** |
| Ambassador asks | 4 | 2 | 0 | 0 | 2 | 3 | 1 | **12** |

*Telling us*

| | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | 12-26 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** |
| Correction on a tree | 1 | 1 | 1 | 0 | 1 | 1 | 1 | **6** |
| Pin moved | 0 | 0 | 0 | 0 | 1 | 6 | 1 | **8** |
| Report on a tree | 0 | 0 | 0 | 0 | 0 | 0 | 2 | **2** |
| Could not tell which tree | 0 | 0 | 0 | 0 | 3 | 0 | 0 | **3** |
| Collected far from our pin | 0 | 0 | 0 | 0 | 0 | 2 | 0 | **2** |
| Worth-it votes | 6 | 9 | 4 | 4 | 10 | 13 | 10 | **56** |
| Play Store reviews | 0 | 0 | 0 | 0 | 1 | 0 | 0 | **1** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect:** none waiting. Every tree a stranger sent has your answer.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-25 | A |  | ? | a reader's photograph, published | not live yet |
| 12-25 | B |  | ? | a reader's photograph, published | not live yet |
| 12-25 | C |  | ? | a reader's photograph, published | not live yet |
| 12-25 | C | The Big Tree of Cathedral Grove | Cathedral Grove | a reader's photograph, published | [live](https://ancienttrees.app/cathedral-grove/big-tree-of-cathedral-grove) |
| 12-25 | D | The Gum of Henry Lane | Adelaide | a reader's photograph, published | [live](https://ancienttrees.app/adelaide/gum-of-henry-lane) |
| 12-25 | E |  | ? | a reader's photograph, published | not live yet |
| 12-25 | F | The Plane Tree of Rosenvaenget | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/plane-tree-of-rosenvaenget) |
| 12-25 | G | The Fig That Holds the Stones | Chiang Mai | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chiang-mai/fig-that-holds-the-stones) |
| 12-25 | G | The Fig That Holds the Stones | Chiang Mai | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chiang-mai/fig-that-holds-the-stones) |
| 12-25 | H | The Oak of Fenners Field | Merley | a reader's photograph, published | [live](https://ancienttrees.app/merley/oak-of-fenners-field) |
| 12-25 | I | The Fitolacca of the Capitoline | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/fitolacca-of-the-capitoline) |
| 12-25 | J | The White-Trunked Eucalyptus of the Retiro | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/white-trunked-eucalyptus-of-the-retiro) |
| 12-25 | H |  | ? | a reader's photograph, published | not live yet |
| 12-25 | H |  | ? | a reader's photograph, published | not live yet |
| 12-25 | J | The Blue Gum North of the Estanque | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/blue-gum-north-of-the-estanque) |
| 12-25 | J | The Tall Cedar of the Avenida del Peru | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/tall-cedar-of-the-avenida-del-peru) |
| 12-25 | K |  | ? | a reader's photograph, published | not live yet |
| 12-25 | K |  | ? | a reader's photograph, published | not live yet |
| 12-25 | K |  | ? | a reader's photograph, published | not live yet |
| 12-25 | J | The Himalayan Cedar of the Crystal Palace | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/himalayan-cedar-of-the-crystal-palace) |
| 12-25 | L | The Bruce Castle Oak | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/bruce-castle-oak) |
| 12-25 | M | The Great Plane of Girton | Cambridge | a reader's photograph, published | [live](https://ancienttrees.app/cambridge/great-plane-of-girton) |
| 12-25 | N | The Plane of the Boschetto Roundabout | Trieste | a reader's photograph, published | [live](https://ancienttrees.app/trieste/plane-of-the-boschetto-roundabout) |
| 12-25 | N | The Plane of the Boschetto Roundabout | Trieste | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/trieste/plane-of-the-boschetto-roundabout) |
| 12-25 | O |  | ? | a reader's photograph, published | not live yet |
| 12-25 | P |  | ? | a reader's photograph, published | not live yet |
| 12-25 | P |  | ? | a reader's photograph, published | not live yet |
| 12-25 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-25 | R |  | ? | a reader's photograph, published | not live yet |
| 12-25 | P | The Great Cedar of Varese | Varese | a reader's photograph, published | [live](https://ancienttrees.app/varese/great-cedar-of-varese) |
| 12-25 | P | The Great Cedar of Varese | Varese | a reader's photograph, published | [live](https://ancienttrees.app/varese/great-cedar-of-varese) |
| 12-25 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-25 | S | Cellon Oak | LaCrosse, Florida | a reader's photograph, published | [live](https://ancienttrees.app/la-crosse-florida/cellon-oak) |
| 12-25 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-25 | T | The north door yews of St Edward's, Stow-on-the-Wold | Stow-on-the-Wold | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/stow-on-the-wold/north-door-yews-of-st-edwards-stow-on-the-wold) |
| 12-25 | U | The Hungry Tree | Dublin | a reader's photograph, published | [live](https://ancienttrees.app/dublin/hungry-tree) |
| 12-25 | R | Mountaineer Tree | Tacoma | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tacoma/mountaineer-tree) |
| 12-25 | V | The Big Tree of Peel Forest | Peel Forest | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/peel-forest/big-tree-of-peel-forest) |
| 12-25 | W |  | ? | a reader's photograph, published | not live yet |
| 12-25 | X | Pando | Fish Lake, Utah | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fish-lake-utah/pando) |
| 12-25 | Y |  | ? | a reader's photograph, published | not live yet |
| 12-26 | Z |  | ? | a reader's photograph, published | not live yet |
| 12-26 | A1 |  | ? | a reader's photograph, published | not live yet |
| 12-26 | B1 | Oehlenschläger's Beech | Tranekær | a reader's photograph, published | [live](https://ancienttrees.app/tranekaer/oehlenschlagers-beech) |
| 12-26 | B1 | Ambrosius-egen | Taasinge | a reader's photograph, published | [live](https://ancienttrees.app/taasinge/ambrosius-egen) |
| 12-26 | B1 | The Elvira Madigan Oak | Taasinge | a reader's photograph, published | [live](https://ancienttrees.app/taasinge/elvira-madigan-oak) |
| 12-26 | B1 | The H.C. Andersen Oak | Faaborg | a reader's photograph, published | [live](https://ancienttrees.app/faaborg/h-c-andersen-oak) |
| 12-26 | B1 | The Great Beech of Nørre Lyndelse | Nørre Lyndelse | a reader's photograph, published | [live](https://ancienttrees.app/norre-lyndelse/great-beech-of-norre-lyndelse) |
| 12-26 | B1 |  | ? | a reader's photograph, published | not live yet |
| 12-26 | B1 |  | ? | a reader's photograph, published | not live yet |
| 12-26 | B1 | Skovfogedegen | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/skovfogedegen) |
| 12-26 | B1 | Skovfogedegen | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/skovfogedegen) |
| 12-26 | B1 | Skovfogedegen | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/skovfogedegen) |
| 12-26 | B1 | The Hollow Oak of Jenischpark | Hamburg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hamburg/hollow-oak-of-jenischpark) |
| 12-26 | B1 | The Birch-in-Oak of Jenischpark | Hamburg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hamburg/birch-in-oak-of-jenischpark) |
| 12-26 | B1 | The Birch-in-Oak of Jenischpark | Hamburg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hamburg/birch-in-oak-of-jenischpark) |
| 12-26 | B1 | The Birch-in-Oak of Jenischpark | Hamburg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hamburg/birch-in-oak-of-jenischpark) |
| 12-26 | B1 |  | ? | a reader's photograph, published | not live yet |
| 12-26 | B1 |  | ? | a reader's photograph, published | not live yet |
| 12-26 | B1 | The Louisiana Beech | Humlebæk | a reader's photograph, published | [live](https://ancienttrees.app/humlebaek/louisiana-beech) |
| 12-26 | B1 | The Oaks on Bjerrebygaard Long Dolmen | Simmerbølle | a reader's photograph, published | [live](https://ancienttrees.app/simmerbolle/oaks-on-bjerrebygaard-long-dolmen) |
| 12-26 | B1 | The Pollarded Ashes of Sandholt | Sandholts Lyndelse | a reader's photograph, published | [live](https://ancienttrees.app/sandholts-lyndelse/pollarded-ashes-of-sandholt) |
| 12-26 | C1 | The Giant Sequoias of Pötzleinsdorfer Schlosspark | Vienna | a reader's photograph, published | [live](https://ancienttrees.app/vienna/giant-sequoias-of-potzleinsdorfer-schlosspark) |
| 12-26 | D1 | The Wise Tree of Sárospatak Castle | Sárospatak | a reader's photograph, published | [live](https://ancienttrees.app/sarospatak/wise-tree-of-sarospatak-castle) |
| 12-26 | B1 | The Retrenching Oak of Brahetrolleborg | Brahetrolleborg | a reader's photograph, published | [live](https://ancienttrees.app/brahetrolleborg/retrenching-oak-of-brahetrolleborg) |
| 12-26 | E1 | Pino di Lenne | Palagiano | a reader's photograph, published | [live](https://ancienttrees.app/palagiano/pino-di-lenne) |
| 12-26 | F1 | The Lime of De Moer | De Moer | a reader's photograph, published | [live](https://ancienttrees.app/de-moer/lime-of-de-moer) |
| 12-26 | G1 | The Sweet Chestnut of Greenwich Park | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/sweet-chestnut-of-greenwich-park) |
| 12-26 | G1 | The Marylebone Elm | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/marylebone-elm) |
| 12-26 | H1 | General Sherman Tree | Sequoia National Park | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sequoia-national-park/general-sherman-tree) |
| 12-26 | G1 | The Twisted Sweet Chestnut of Greenwich Park | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/twisted-sweet-chestnut-of-greenwich-park) |
| 12-26 | K | The Franciszkanska Ginkgo | Krakow | a reader's photograph, published | [live](https://ancienttrees.app/krakow/franciszkanska-ginkgo) |
| 12-26 | I1 | The Jogyesa Pagoda Tree | Seoul | a reader's photograph, published | [live](https://ancienttrees.app/seoul/jogyesa-pagoda-tree) |
| 12-26 | I1 | The Susong-dong Lacebark Pine | Seoul | a reader's photograph, published | [live](https://ancienttrees.app/seoul/susong-dong-lacebark-pine) |
| 12-26 | J1 | The Coiled Tree of the Giardini Reali | Venice | a reader's photograph, published | [live](https://ancienttrees.app/venice/coiled-tree-of-the-giardini-reali) |
| 12-26 | K1 | Adonis | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/adonis) |
| 12-26 | L1 |  | ? | a reader's photograph, published | not live yet |
| 12-26 | M1 |  | ? | a reader's photograph, published | not live yet |
| 12-26 | N1 | The Treaty Oak | Austin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/austin/treaty-oak) |
| 12-26 | N1 | Old Baldy | Austin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/austin/old-baldy) |
| 12-26 | O1 | The Willow Oak of Magnolia Street | Winston-Salem | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/winston-salem/willow-oak-of-magnolia-street) |
| 12-26 | O1 | The Willow Oak of Magnolia Street | Winston-Salem | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/winston-salem/willow-oak-of-magnolia-street) |
| 12-26 | N1 | The Mother Pecan | Austin | a reader's photograph, published | [live](https://ancienttrees.app/austin/mother-pecan) |
| 12-26 | N1 | The Durand Oak of Sir Swante Palm Park | Austin | a reader's photograph, published | [live](https://ancienttrees.app/austin/durand-oak-of-sir-swante-palm-park) |
| 12-26 | P1 |  | ? | a reader's photograph, published | not live yet |
| 12-25 | Q1 | Bettws Newydd Yew | Bettws Newydd | a reader's correction changed the page | - |
| 12-25 | Q1 | The Terebinth of Apesia | Cyprus | a reader's correction changed the page | - |
| 12-25 | K | kra_040 (The Tall Conifer of Aleja Przyjazni) | Krakow | a reader's correction changed the page | - |
| 12-25 | R1 | The Beverly Hills Moreton Bay Fig | Los Angeles | a reader's correction changed the page | - |
| 12-25 | S1 | Burbank's Royal Walnut | Sebastopol | a reader's correction changed the page | - |
| 12-25 | T1 | Atlanta's tallest measured tree, Memorial Park tulip poplar | Atlanta | a reader's correction changed the page | - |
| 12-25 | X | Pando | Fish Lake, Utah | a reader's correction changed the page | - |
| 12-26 | U1 | The Twisted Cedar of the Swamp Boardwalk | Wellfleet | a reader's correction changed the page | - |
| 12-26 | I1 | seo_004 (The Jaedong Lacebark Pine) | Seoul | a reader's feedback changed the page | - |
- From 47 readers: reader B1 20, reader K 5, reader J 4, reader N1 4, reader P 4, reader G1 3, reader H 3, reader I1 3, reader Q 3, reader C 2, reader G 2, reader N 2, reader O1 2, reader Q1 2, reader R 2, reader X 2, reader A 1, reader A1 1, reader B 1, reader C1 1, reader D 1, reader D1 1, reader E 1, reader E1 1, reader F 1, reader F1 1, reader H1 1, reader I 1, reader J1 1, reader K1 1, reader L 1, reader L1 1, reader M 1, reader M1 1, reader O 1, reader P1 1, reader R1 1, reader S 1, reader S1 1, reader T 1, reader T1 1, reader U 1, reader U1 1, reader V 1, reader W 1, reader Y 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-26 | The Soldier’s Beech | - | - | hold | - |
| 2026-12-26 | a tree we do not map | London | - | lead | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | Sycamore in Augusta | - | - | hold | - |
| 2026-12-24 | 100BC1D1-A417-4DAF-863B-6082608E3629 | - | - | lead | - |
| 2026-12-24 | A tree in Tronchet | - | - | hold | - |
| 2026-12-23 | a tree we do not map | London | - | hold | - |
| 2026-12-23 | a tree we do not map | London | - | hold | - |
| 2026-12-23 | A tree in Baarn | - | - | hold | - |
| 2026-12-23 | 51D34C55-5C1E-40F5-9362-0389DE32D10A | - | - | lead | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** ottawa (4 times), 22902 (2 times), albany new york (2 times), chicago (2 times), petaluma (2 times), toro (2 times), washing (2 times), 01040, 22901, 37877, 60402, 73118, 78613, 8705 nero st annandale va 22003 united states, antioch, il, ava, bakers, bakersfield, baltimore, bang.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 2254 | 547 |
| unknown | 1293 | 276 |
| map | 655 | 320 |
| feed | 129 | 27 |
| profile | 77 | 19 |
| my-trees | 68 | 26 |
| map/tree | 64 | 27 |
| link | 39 | 29 |
| discover/trending | 34 | 16 |
| discover/more-near-you | 32 | 11 |
| map/treeMap | 32 | 8 |
| discover/index | 30 | 10 |

| Discover row | Taps | People |
|---|---:|---:|
| trending | 35 | 16 |
| more-near-you | 32 | 11 |
| records | 26 | 20 |
| cities | 21 | 20 |
| visitors | 8 | 7 |
| countries | 8 | 8 |
| lists | 2 | 2 |
| best | 2 | 1 |
| species | 1 | 1 |

| Profile numbers page | Whose | Times | People |
|---|---|---:|---:|
| opened | mine | 5 | 3 |
| opened | other | 2 | 1 |
| species-mine | other | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-17 | 1 | 29 | 3.4% | 20.1 |
| 12-18 | 5 | 41 | 12.2% | 16.2 |
| 12-19 | 2 | 52 | 3.8% | 25.5 |
| 12-20 | 1 | 39 | 2.6% | 26.9 |
| 12-21 | 4 | 33 | 12.1% | 26.0 |
| 12-22 | 4 | 46 | 8.7% | 24.1 |
| 12-23 | 3 | 36 | 8.3% | 17.1 |
| 12-24 | 6 | 54 | 11.1% | 12.0 |
| 12-25 | 47 | 160 | 29.4% | 9.7 |
| 12-26 *partial* | 27 | 699 | 3.9% | 7.6 |
| **window** | **100** | **1189** | **8.4%** | |
- Top queries (10d): ancient trees app (i82, p1); ancient trees (i58, p8); ancient trees map (i5, p3); app ancient trees (i4, p1); ancient tree (i33, p14)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-20 | 172 | 6 | 3.5% |
| 12-21 | 207 | 10 | 4.8% |
| 12-22 | 226 | 17 | 7.5% |
| 12-23 | 179 | 3 | 1.7% |
| 12-24 | 155 | 8 | 5.2% |
| 12-25 | 160 | 15 | 9.4% |
| 12-26 | - | - | 0.0% |
| **7 days** | **1099** | **59** | **5.4%** |
- Week before: 1513 impressions, 55 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-26T02:12 | 5.5 | 0 | 5 | 0 | - |
| 12-26T08:31 | 4.8 | 0 | 6 | 0 | - |
| 12-26T10:32 | 5.8 | 2 | 15 | 2 | Eutin +1, Hamburg +1, Bartonville, Copenhagen |
| 12-26T12:21 | 5.8 | 0 | 7 | 0 | - |
| 12-26T14:31 | 19.0 | 1 | 8 | 1 | Seoul +1, Heidelberg |
| 12-26T16:51 | 5.7 | 0 | 5 | 1 | - |
| 12-26T20:51 | 6.4 | 0 | 6 | 1 | Winston Salem |
| 12-26T22:53 | 7.8 | 0 | 8 | 2 | - |
| **8 runs** | **61** | **3** | **60** | | |

- 6 of 8 produced no trees; 1 to 2 commands refused per run; last build that went live: 2h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Reader judge: second ask to mark a tree seen without a photo, filed on the existing idea
- Readers told their tree or photograph is live, after the deploy
- Night run third retry: boston-common ready tree is a blocked lead, nothing shipped, logged
- Night run retry: shelf empty, iOS look job timed out, logged
- Night run retry: shelf empty, rebase conflicts resolved, logged
- Night run: iOS red answered, tree notes read, Williamsburg note check closed
- Photographs readers sent, queued for a look; vouched ones live
- reader judge: the Compton oak note check closed, its fact already on the page
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: the Compton oak of Colonial Williamsburg live with its three photographs
- reader judge: a Compton oak tip near Williamsburg filed as a lead until its photograph arrives

**Reader photographs in a strip, live first, not yet looked at** (2)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 12-26 | The Willow Oak of Magnolia Street | Winston-Salem | `sightings_publish.py --unstrip a6cb5b70-db17-4905-90b9-1f8b313b1dcf` |
| 12-26 | The Willow Oak of Magnolia Street | Winston-Salem | `sightings_publish.py --unstrip dabd48fe-ec5d-4d9d-935c-f42b767b942a` |

Machine: 12 chain attempts yesterday, 12 got real work time (~152 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c82/i411); /seville (c2/i34); /app (c2/i24); /oslo (c2/i5); /explore (c1/i29)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - '2000 year old tree' (i3, p62)
    - 'alte bäume in der nähe' (i3, p8)
    - 'alte bäume karte' (i2, p2)
    - 'abhorrent tree near me' (i1, p9)
    - 'abrupt alder near me' (i1, p3)
    - 'albero app' (i1, p4)
    - 'albeto app' (i1, p2)
    - 'ancestral trees' (i1, p89)
    - and 9 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 298 | 24 | 54 | 0.18 | 0 |
| Not yet rich | 816 | 66 | 265 | 0.32 | 3 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| fortingall | 0 | 47 | 0.0% | 25.1 | 0.6% | fortingall yew (i27, p13) |
| olympic-national-park | 0 | 45 | 0.0% | 9.0 | 3.0% | duncan cedar (i39, p6) |
| seville | 2 | 40 | 5.0% | 4.6 | 7.4% | how old (i2, p1) |
| barcelona | 0 | 40 | 0.0% | 13.6 | 1.5% | barcelona trees (i3, p76) |
| kantharpura | 0 | 31 | 0.0% | 7.5 | 3.8% | mahakali vad (i8, p9) |
| london | 2 | 26 | 7.7% | 28.9 | 0.4% | great trees of london (i2, p98) |
| copenhagen | 0 | 26 | 0.0% | 26.2 | 0.6% | where can you find trees (i7, p75) |
| charleston | 0 | 22 | 0.0% | 19.5 | 0.8% | angel oak charleston (i4, p6) |
| malaga | 0 | 22 | 0.0% | 25.7 | 0.6% | árboles históricos de málaga (i5, p88) |
| lisbon | 0 | 21 | 0.0% | 17.9 | 1.0% | arvore das lagrimas (i2, p91) |
| howrah | 0 | 19 | 0.0% | 13.3 | 1.5% | the great banyan tree in india (i5, p21) |
| paris | 1 | 18 | 5.6% | 29.9 | 0.4% | arbres paris (i2, p7) |
| kyoto | 2 | 15 | 13.3% | 5.0 | 7.0% | kyoto trees (i1, p4) |
| dartmoor | 0 | 11 | 0.0% | 9.4 | 2.8% | - |
| munich | 0 | 10 | 0.0% | 6.0 | 5.0% | - |
| tenerife | 0 | 10 | 0.0% | 10.0 | 2.5% | drago milenario (i3, p10) |
| berlin | 0 | 10 | 0.0% | 7.3 | 3.9% | berlin tree (i1, p10) |

- Plus 246 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, amsterdam, bath, rome, palermo, oahu, tokyo, new-york.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 15 people in 7 days, 6 of them got in afterwards.

## 2026-12-25 (previous UTC day)

**Today: 24 tree submissions and an ambassador request for Boulder and an ambassador request for Cape Town and 2 feedback reports arrived yesterday (1112 submissions of every kind in all); 472 accounts were opened yesterday (3093 accounts in all).**

**North star: 600 people have uploaded a tree or photo of their own (+51 this week); 136 of them did it on more than one day (+18). 1196 of 5685 trees have a photograph of their own (+118 this week); 692 only a stock photo, 3797 none.**

**Where did they come from?** (a country far above its normal day, and articles about us)

- **United States: 423 new phones** (normally 5); website 55 new (normally 1). No mail of ours and no news article explains it: [search Instagram](https://www.instagram.com/explore/search/keyword/?q=ancient+trees+app) · [search Google](https://www.google.com/search?q=%22Ancient+Trees%22+ancient+trees+app&tbs=qdr%3Aw).
- Google Alert: [Green-Thumbed Coder Builds App for Locating Nearby Ancient Trees That Are 'Worth a Detour'](https://www.goodnewsnetwork.org/green-thumbed-coder-builds-app-for-locating-nearby-ancient-trees-that-are-worth-a-detour/) (2026-12-25)

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 121 | 96 |
| ... of which from search | every search engine | 20 | 19 |
| ... from Google | Google's recovery | 15 | 12 |
| ... from Bing | Bing | 0 | 1 |
| Website visitors who came back | people who stay | 21 | 44 |
| App downloads, iPhone (first-time) | people | 96 | 113 |
| App downloads, Android (new phones) | people | 132 | 913 |
| New accounts | people | 725 | 987 |
| Phones back within 30 days | people who stay | 824 of 2045 | 2093 of 5644 |
| Trees saved to Want to go | intent | 153 | 136 |
| Trees collected | goal 1: stood at a tree | 119 | 135 |
| Readers' contributions | data: trees, photos, corrections | 199 | 211 |
| Worth-it votes | one tap, not a contribution | 51 | 55 |
| Shares (app and web) | word of mouth, since 10-30 | 65 | 158 |
| Visits from a shared link | what sharing brings | 52 | 17 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |
| 14 Dec | 580 | ... | ... | ... | ... |

**Quality**: Web orange, iOS red, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | red: Android build failure on main |
| Live | orange: 1 new error type(s), first "TypeError: undefined has no property 'disabledUntilTimestamp" in promise | green | green |
| Open bugs | green | green | orange: 1 open, 1 found by people, 1 older than 7 days |

**Plus question** (26 answers, 1 new; 13 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 12 |
| Seasonal alerts when trees are at their best | 11 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 5 |

**Fixed since 12 Dec: 1.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 25 Dec | iPhone | MapTab.topSpecies is never read; it groups and sorts the whole catalogue but nothing calls it. | code review | no |

**New ambassadors yesterday: 3.** Chris L. (Manistee); Windy Yew 9056 (Boulder); Etienne P. (Cape Town). Each got the mail and the badge automatically; 86 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (1; everything else handled and recorded, 195 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 3058 | your call | Ambassador wish by mail: badge for Manistee granted; their question about an archive in Michigan is his, suggested answer in drafts/reply-reader-3058-2026-12-25.md |

Reader judge: 143 agent minutes yesterday, 385 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 12 | 14 | 11 | 7 | 13 | 11 | 81 | **149** |
| Google clicks | 2 | 1 | 4 | 4 | 3 | 6 | 34 | **54** |
| Bing clicks | 7 | 6 | 10 | 17 | 3 | 8 | – | **51** |
| iPhone downloads | 14 | 15 | 8 | 11 | 11 | 22 | – | **81** |
| Android first opens | 26 | 22 | 10 | 18 | 7 | 18 | 134 | **235** |
| New accounts | 36 | 45 | 25 | 43 | 40 | 64 | 472 | **725** |

*Using*

| | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 155 | 189 | 122 | 150 | 155 | 176 | 489 | **1206** |
| Android app phones | 86 | 71 | 49 | 59 | 45 | 46 | 196 | **431** |
| Trees opened in the app | 524 | 554 | 395 | 435 | 353 | 396 | 1688 | **4345** |
| Saves | 6 | 10 | 26 | 14 | 4 | 16 | 77 | **153** |
| Trees collected | 7 | 12 | 6 | 4 | 5 | 14 | 18 | **66** |

*Giving*

| | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 17 | 13 | 5 | 4 | 7 | 10 | 24 | **80** |
| Website photos | 0 | 0 | 3 | 0 | 1 | 0 | 7 | **11** |
| iPhone photos | 31 | 14 | 11 | 3 | 9 | 21 | 31 | **120** |
| Android photos | 10 | 11 | 2 | 6 | 2 | 6 | 10 | **47** |
| Tree notes | 14 | 9 | 6 | 0 | 5 | 8 | 13 | **55** |
| Photo likes | 3 | 31 | 5 | 30 | 3 | 11 | 30 | **113** |
| Ambassador asks | 0 | 4 | 2 | 0 | 0 | 2 | 3 | **11** |

*Telling us*

| | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** |
| Correction on a tree | 1 | 1 | 1 | 1 | 0 | 1 | 1 | **6** |
| Pin moved | 0 | 0 | 0 | 0 | 0 | 1 | 6 | **7** |
| Report on a tree | 2 | 0 | 0 | 0 | 0 | 0 | 0 | **2** |
| Could not tell which tree | 0 | 0 | 0 | 0 | 0 | 3 | 0 | **3** |
| Collected far from our pin | 0 | 0 | 0 | 0 | 0 | 0 | 2 | **2** |
| Worth-it votes | 5 | 6 | 9 | 4 | 4 | 10 | 13 | **51** |
| App Store reviews | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** |
| Play Store reviews | 0 | 0 | 0 | 0 | 0 | 1 | 0 | **1** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-25 | A | The Oak Avenue of Via Lame (5 photos) | Volta Reno | Pedunculate Oak (Quercus robur | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-25)

- 12-25: the daily task "publish-held-trees-daily" can be switched off under Scheduled; it has now found nothing five days in a row.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-24 | B | Yang Na of the City Pillar, Wat Chedi Luang | Chiang Mai | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chiang-mai/yang-na-of-the-city-pillar-wat-chedi-luang) |
| 12-24 | C |  | ? | a reader's photograph, published | not live yet |
| 12-24 | D | The Lime of Udrycze-Koniec | Udrycze-Koniec | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/udrycze-koniec/lime-of-udrycze-koniec) |
| 12-24 | E | The Hwayang-dong Zelkova | Seoul | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/seoul/hwayang-dong-zelkova) |
| 12-24 | E | The Hwayang-dong Zelkova | Seoul | a reader's photograph, published | [live](https://ancienttrees.app/seoul/hwayang-dong-zelkova) |
| 12-24 | F |  | ? | a reader's photograph, published | not live yet |
| 12-24 | G |  | ? | a reader's photograph, published | not live yet |
| 12-24 | B | Yang Na of the City Pillar, Wat Chedi Luang | Chiang Mai | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chiang-mai/yang-na-of-the-city-pillar-wat-chedi-luang) |
| 12-24 | B | Yang Na of the City Pillar, Wat Chedi Luang | Chiang Mai | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chiang-mai/yang-na-of-the-city-pillar-wat-chedi-luang) |
| 12-24 | H | Bute Park Wellingtonia | Cardiff | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cardiff/bute-park-wellingtonia) |
| 12-24 | H | The Blackfriars Champion Plane | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/blackfriars-champion-plane) |
| 12-24 | H | Old Man's Wood Beech, Bute Park | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/old-mans-wood-beech-bute-park) |
| 12-24 | H | Sunken Lawn Dawn Redwood, Bute Park | Cardiff | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cardiff/sunken-lawn-dawn-redwood-bute-park) |
| 12-24 | I | The Fused Plane of the Champ de Mars | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/fused-plane-of-the-champ-de-mars) |
| 12-24 | J | The Lime of the Noorderplantsoen | Hoorn | a reader's photograph, published | [live](https://ancienttrees.app/hoorn/lime-of-the-noorderplantsoen) |
| 12-24 | I | The Cherry of Square Gabriel-Pierné | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/cherry-of-square-gabriel-pierne) |
| 12-24 | K | The Olive of 1396 in the Retiro | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/olive-of-1396-in-the-retiro) |
| 12-24 | B | The Jackfruit of Wat Phra That Doi Suthep | Chiang Mai | a reader's photograph, published | [live](https://ancienttrees.app/chiang-mai/jackfruit-of-wat-phra-that-doi-suthep) |
| 12-24 | L | The Big Conifer of Champernhayes Lane | Wootton Fitzpaine | a reader's photograph, published | [live](https://ancienttrees.app/wootton-fitzpaine/big-conifer-of-champernhayes-lane) |
| 12-24 | L | The Red-Barked Conifer of Champernhayes Lane | Wootton Fitzpaine | a reader's photograph, published | [live](https://ancienttrees.app/wootton-fitzpaine/red-barked-conifer-of-champernhayes-lane) |
| 12-24 | I | The Cherry of Square Gabriel-Pierné | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/cherry-of-square-gabriel-pierne) |
| 12-24 | M |  | ? | a reader's photograph, published | not live yet |
| 12-24 | N | The Doveridge Yew | Doveridge | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/doveridge/doveridge-yew) |
| 12-25 | O |  | ? | a reader's photograph, published | not live yet |
| 12-25 | P |  | ? | a reader's photograph, published | not live yet |
| 12-25 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-25 | Q | The Big Tree of Cathedral Grove | Cathedral Grove | a reader's photograph, published | [live](https://ancienttrees.app/cathedral-grove/big-tree-of-cathedral-grove) |
| 12-25 | R | The Gum of Henry Lane | Adelaide | a reader's photograph, published | [live](https://ancienttrees.app/adelaide/gum-of-henry-lane) |
| 12-25 | S |  | ? | a reader's photograph, published | not live yet |
| 12-25 | T | The Plane Tree of Rosenvaenget | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/plane-tree-of-rosenvaenget) |
| 12-25 | B | The Fig That Holds the Stones | Chiang Mai | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chiang-mai/fig-that-holds-the-stones) |
| 12-25 | B | The Fig That Holds the Stones | Chiang Mai | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chiang-mai/fig-that-holds-the-stones) |
| 12-25 | U | The Oak of Fenners Field | Merley | a reader's photograph, published | [live](https://ancienttrees.app/merley/oak-of-fenners-field) |
| 12-25 | V | The Fitolacca of the Capitoline | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/fitolacca-of-the-capitoline) |
| 12-25 | K | The White-Trunked Eucalyptus of the Retiro | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/white-trunked-eucalyptus-of-the-retiro) |
| 12-25 | U |  | ? | a reader's photograph, published | not live yet |
| 12-25 | U |  | ? | a reader's photograph, published | not live yet |
| 12-25 | K | The Blue Gum North of the Estanque | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/blue-gum-north-of-the-estanque) |
| 12-25 | K | The Tall Cedar of the Avenida del Peru | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/tall-cedar-of-the-avenida-del-peru) |
| 12-25 | W |  | ? | a reader's photograph, published | not live yet |
| 12-25 | W |  | ? | a reader's photograph, published | not live yet |
| 12-25 | W |  | ? | a reader's photograph, published | not live yet |
| 12-25 | K | The Himalayan Cedar of the Crystal Palace | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/himalayan-cedar-of-the-crystal-palace) |
| 12-25 | X | The Bruce Castle Oak | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/bruce-castle-oak) |
| 12-25 | Y | The Great Plane of Girton | Cambridge | a reader's photograph, published | [live](https://ancienttrees.app/cambridge/great-plane-of-girton) |
| 12-25 | Z | The Plane of the Boschetto Roundabout | Trieste | a reader's photograph, published | [live](https://ancienttrees.app/trieste/plane-of-the-boschetto-roundabout) |
| 12-25 | Z | The Plane of the Boschetto Roundabout | Trieste | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/trieste/plane-of-the-boschetto-roundabout) |
| 12-25 | A1 |  | ? | a reader's photograph, published | not live yet |
| 12-25 | B1 |  | ? | a reader's photograph, published | not live yet |
| 12-25 | B1 |  | ? | a reader's photograph, published | not live yet |
| 12-25 | C1 |  | ? | a reader's photograph, published | not live yet |
| 12-25 | D1 |  | ? | a reader's photograph, published | not live yet |
| 12-25 | B1 | The Great Cedar of Varese | Varese | a reader's photograph, published | [live](https://ancienttrees.app/varese/great-cedar-of-varese) |
| 12-25 | B1 | The Great Cedar of Varese | Varese | a reader's photograph, published | [live](https://ancienttrees.app/varese/great-cedar-of-varese) |
| 12-25 | C1 |  | ? | a reader's photograph, published | not live yet |
| 12-25 | E1 | Cellon Oak | LaCrosse, Florida | a reader's photograph, published | [live](https://ancienttrees.app/la-crosse-florida/cellon-oak) |
| 12-25 | C1 |  | ? | a reader's photograph, published | not live yet |
| 12-25 | F1 | The north door yews of St Edward's, Stow-on-the-Wold | Stow-on-the-Wold | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/stow-on-the-wold/north-door-yews-of-st-edwards-stow-on-the-wold) |
| 12-25 | G1 | The Hungry Tree | Dublin | a reader's photograph, published | [live](https://ancienttrees.app/dublin/hungry-tree) |
| 12-25 | D1 | Mountaineer Tree | Tacoma | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tacoma/mountaineer-tree) |
| 12-25 | H1 | The Big Tree of Peel Forest | Peel Forest | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/peel-forest/big-tree-of-peel-forest) |
| 12-25 | I1 |  | ? | a reader's photograph, published | not live yet |
| 12-25 | J1 | Pando | Fish Lake, Utah | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fish-lake-utah/pando) |
| 12-25 | K1 |  | ? | a reader's photograph, published | not live yet |
| 12-24 | E | seo_006 (The Hwayang-dong Zelkova) | Seoul | a reader's correction changed the page | - |
| 12-24 | L1 | The Forked Beech of St Ives | Bingley | a reader's correction changed the page | - |
| 12-25 | M1 | Bettws Newydd Yew | Bettws Newydd | a reader's correction changed the page | - |
| 12-25 | M1 | The Terebinth of Apesia | Cyprus | a reader's correction changed the page | - |
| 12-25 | W | kra_040 (The Tall Conifer of Aleja Przyjazni) | Krakow | a reader's correction changed the page | - |
| 12-25 | N1 | The Beverly Hills Moreton Bay Fig | Los Angeles | a reader's correction changed the page | - |
| 12-25 | O1 | Burbank's Royal Walnut | Sebastopol | a reader's correction changed the page | - |
| 12-25 | P1 | Atlanta's tallest measured tree, Memorial Park tulip poplar | Atlanta | a reader's correction changed the page | - |
| 12-25 | J1 | Pando | Fish Lake, Utah | a reader's correction changed the page | - |
| 12-26 | Q1 | The Twisted Cedar of the Swamp Boardwalk | Wellfleet | a reader's correction changed the page | - |
- From 42 readers: reader B 6, reader K 5, reader B1 4, reader H 4, reader W 4, reader C1 3, reader E 3, reader I 3, reader U 3, reader D1 2, reader J1 2, reader L 2, reader M1 2, reader Q 2, reader Z 2, reader A1 1, reader C 1, reader D 1, reader E1 1, reader F 1, reader F1 1, reader G 1, reader G1 1, reader H1 1, reader I1 1, reader J 1, reader K1 1, reader L1 1, reader M 1, reader N 1, reader N1 1, reader O 1, reader O1 1, reader P 1, reader P1 1, reader Q1 1, reader R 1, reader S 1, reader T 1, reader V 1, reader X 1, reader Y 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | The Oak Avenue of Via Lame | Volta Reno | - | hold | - |
| 2026-12-25 | Sycamore in Augusta | - | - | hold | - |
| 2026-12-24 | 100BC1D1-A417-4DAF-863B-6082608E3629 | - | - | lead | - |
| 2026-12-24 | A tree in Tronchet | - | - | hold | - |
| 2026-12-23 | a tree we do not map | London | - | hold | - |
| 2026-12-23 | a tree we do not map | London | - | hold | - |
| 2026-12-23 | A tree in Baarn | - | - | hold | - |
| 2026-12-23 | 51D34C55-5C1E-40F5-9362-0389DE32D10A | - | - | lead | - |
| 2026-12-21 | The Ada Tree | Powelltown | - | hold | - |
| 2026-12-21 | The Winnie the Pooh Oak | Ellesmere | - | reject | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** boston (5 times), seattle (4 times), petaluma (3 times), portland, oregon (3 times), tacoma (3 times), ashe (2 times), austin (2 times), austin, tx (2 times), boise (2 times), bridgewater ma (2 times), buffalo, ny (2 times), canton ohio (2 times), canyon lake texas (2 times), claremont (2 times), derby (2 times), edmonton (2 times), georgia (2 times), henderson, nv (2 times), houston (2 times), los (2 times).

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 1895 | 509 |
| unknown | 1115 | 233 |
| map | 600 | 285 |
| feed | 120 | 24 |
| my-trees | 75 | 26 |
| profile | 69 | 15 |
| map/tree | 56 | 23 |
| link | 37 | 26 |
| discover/trending | 32 | 17 |
| map/treeMap | 31 | 8 |
| discover/index | 29 | 10 |
| discover/more-near-you | 25 | 9 |

| Discover row | Taps | People |
|---|---:|---:|
| trending | 33 | 17 |
| more-near-you | 25 | 9 |
| records | 23 | 16 |
| cities | 15 | 15 |
| countries | 7 | 7 |
| visitors | 6 | 5 |
| best | 3 | 2 |
| lists | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-16 | 6 | 189 | 3.2% | 7.8 |
| 12-17 | 1 | 29 | 3.4% | 20.1 |
| 12-18 | 5 | 41 | 12.2% | 16.2 |
| 12-19 | 2 | 52 | 3.8% | 25.5 |
| 12-20 | 1 | 39 | 2.6% | 26.9 |
| 12-21 | 4 | 33 | 12.1% | 26.0 |
| 12-22 | 4 | 46 | 8.7% | 24.1 |
| 12-23 | 3 | 36 | 8.3% | 17.1 |
| 12-24 | 6 | 54 | 11.1% | 12.0 |
| 12-25 *partial* | 34 | 94 | 36.2% | 7.7 |
| **window** | **66** | **613** | **10.8%** | |
- Top queries (10d): ancient trees app (i72, p1); ancient trees map (i5, p3); app ancient trees (i4, p1); ancient tree app (i8, p2); ancient trees (i45, p9)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-19 | 175 | 7 | 4.0% |
| 12-20 | 172 | 6 | 3.5% |
| 12-21 | 207 | 10 | 4.8% |
| 12-22 | 226 | 17 | 7.5% |
| 12-23 | 179 | 3 | 1.7% |
| 12-24 | 155 | 8 | 5.2% |
| 12-25 | - | - | 0.0% |
| **7 days** | **1114** | **51** | **4.6%** |
- Week before: 1511 impressions, 54 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-25T02:10 | 22.1 | 0 | 12 | 0 | Naples, Perth, Philadelphia, Washington Dc |
| 12-25T16:46 | 4.3 | 0 | 5 | 0 | - |
| 12-25T19:12 | 28.0 | 0 | 13 | 2 | Augusta Georgia +1, Atlanta, Bristol, Mexico City, +3 more |
| 12-25T19:46 | 4.7 | 0 | 6 | 0 | - |
| 12-25T22:11 | 5.1 | 0 | 6 | 0 | - |
| 12-25T23:43 | 6.1 | 0 | 6 | 1 | - |
| **6 runs** | **70** | **0** | **48** | | |

- 6 of 6 produced no trees; 1 to 2 commands refused per run; last build that went live: 0h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- reader judge: Katikati's two kauri merged into one on a reader's report
- reader judge: Wellfleet cedar pin moved on a reader's report
- reader judge: nothing new from readers, one mail reply filed
- Readers told their tree or photograph is live, after the deploy
- Night run log: sixth attempt, nothing to ship
- Night run log: fifth attempt, nothing to ship
- Night run log: second attempt, bos_046 refused as removed, nothing to ship
- Night run log: nothing to ship, iOS UI walks red wait for the Mac
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Reader judge: a valley oak in O'Hair Park, Novato, live with both its photographs
- Reader judge: one more test photo from our own account held, nothing from readers
- Readers told their tree or photograph is live, after the deploy

**Photographs the night run approved** (1; the last column undoes one)

| Day | Tree | Where | Overrule |
|---|---|---|---|
| 12-24 | Jaya Sri Maha Bodhi | Anuradhapura | `photo_apply.py hold anu_001` |

Machine: 12 chain attempts yesterday, 12 got real work time (~179 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c59/i287); /seville (c2/i15); /paris (c1/i8); /kyoto/reclining-dragon-pine (c1/i3); /meadville/bentley-sycamore (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - '2000 year old tree' (i3, p62)
    - 'abhorrent tree near me' (i1, p9)
    - 'albero app' (i1, p4)
    - 'albeto app' (i1, p2)
    - 'alte bäume in der nähe' (i1, p8)
    - 'alte bäume karte' (i1, p1)
    - 'ancestral trees' (i1, p89)
    - 'ancient alder near me' (i1, p6)
    - and 3 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 291 | 19 | 24 | 0.08 | 1 |
| Not yet rich | 791 | 41 | 101 | 0.13 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 30 | 0.0% | 9.0 | 3.0% | duncan cedar (i28, p6) |
| fortingall | 0 | 29 | 0.0% | 34.8 | 0.4% | fortingall yew (i15, p16) |
| barcelona | 0 | 25 | 0.0% | 18.6 | 0.9% | barcelona trees (i3, p76) |
| seville | 2 | 20 | 10.0% | 2.7 | 12.4% | how old (i2, p1) |
| copenhagen | 0 | 15 | 0.0% | 39.9 | 0.4% | where can you find trees (i8, p67) |
| paris | 1 | 14 | 7.1% | 29.3 | 0.4% | trees in paris (i1, p86) |
| london | 0 | 13 | 0.0% | 51.7 | 0.4% | great trees of london (i2, p98) |
| malaga | 0 | 12 | 0.0% | 41.3 | 0.4% | árboles históricos de málaga (i5, p91) |

- Plus 252 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, bath, tenerife, berlin, rome, palermo.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 14 people in 7 days, 5 of them got in afterwards.

## 2026-12-24 (previous UTC day)

**Today: 10 tree submissions and 2 feedback reports arrived yesterday (1083 submissions of every kind in all); 64 accounts were opened yesterday (2619 accounts in all).**

**North star: 583 people have uploaded a tree or photo of their own (+42 this week); 131 of them did it on more than one day (+14). 1164 of 5664 trees have a photograph of their own (+94 this week); 697 only a stock photo, 3803 none.**

**Where did they come from?** (a country far above its normal day, and articles about us)

- **United States: 23 new phones** (normally 5); website 5 new (normally 1). No mail of ours and no news article explains it: [search Instagram](https://www.instagram.com/explore/search/keyword/?q=ancient+trees+app) · [search Google](https://www.google.com/search?q=%22Ancient+Trees%22+ancient+trees+app&tbs=qdr%3Aw).

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 49 | 105 |
| ... of which from search | every search engine | 11 | 19 |
| ... from Google | Google's recovery | 6 | 11 |
| ... from Bing | Bing | 1 | 1 |
| Website visitors who came back | people who stay | 16 | 46 |
| App downloads, iPhone (first-time) | people | 88 | 117 |
| App downloads, Android (new phones) | people | 136 | 884 |
| New accounts | people | 290 | 957 |
| Phones back within 30 days | people who stay | 858 of 2088 | 1842 of 5037 |
| Trees saved to Want to go | intent | 87 | 129 |
| Trees collected | goal 1: stood at a tree | 110 | 125 |
| Readers' contributions | data: trees, photos, corrections | 166 | 194 |
| Worth-it votes | one tap, not a contribution | 43 | 51 |
| Shares (app and web) | word of mouth, since 10-30 | 50 | 180 |
| Visits from a shared link | what sharing brings | 40 | 18 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |
| 14 Dec | 580 | ... | ... | ... | ... |

**Quality**: Web orange, iOS red, Android green, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | green |
| Live | orange: live page check failed 1 time(s) in 24h | green | green |
| Open bugs | green | orange: 1 open, 1 found by people, 1 older than 7 days | green |

**Plus question** (25 answers, 0 new; 12 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 11 |
| Seasonal alerts when trees are at their best | 11 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 4 |

**Fixed since 11 Dec: 1.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 23 Dec | iPhone | A deleted photograph's public copy stayed behind | our test walk | yes |

**New ambassadors yesterday: 2.** Green Olive 3929 (Paris); Carbon Sink (Perth). Each got the mail and the badge automatically; 83 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you: nothing.** Feedback handled and recorded: 193 (`python3 scripts/feedback.py`). Reader judge: 104 agent minutes yesterday, 351 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 8 | 12 | 14 | 11 | 7 | 13 | 11 | **76** |
| Google clicks | 5 | 2 | 1 | 4 | 4 | 3 | 2 | **21** |
| Bing clicks | 5 | 7 | 6 | 10 | 17 | 3 | – | **48** |
| iPhone downloads | 15 | 14 | 15 | 8 | 11 | 11 | – | **74** |
| Android first opens | 22 | 26 | 22 | 10 | 18 | 7 | 18 | **123** |
| iPhone deletions | 1 | 5 | 2 | 4 | 3 | 1 | – | **16** |
| New accounts | 37 | 36 | 45 | 25 | 43 | 40 | 64 | **290** |

*Using*

| | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 140 | 155 | 189 | 122 | 150 | 154 | 175 | **864** |
| Android app phones | 79 | 86 | 71 | 49 | 58 | 44 | 46 | **325** |
| Trees opened in the app | 366 | 524 | 554 | 395 | 435 | 353 | 396 | **3023** |
| Saves | 10 | 6 | 10 | 26 | 14 | 4 | 17 | **87** |
| Trees collected | 5 | 7 | 12 | 6 | 4 | 5 | 14 | **53** |

*Giving*

| | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 9 | 17 | 13 | 5 | 4 | 7 | 10 | **65** |
| Website photos | 2 | 0 | 0 | 3 | 0 | 1 | 0 | **6** |
| iPhone photos | 9 | 31 | 14 | 11 | 3 | 9 | 21 | **98** |
| Android photos | 5 | 10 | 11 | 2 | 6 | 2 | 6 | **42** |
| Tree notes | 10 | 14 | 9 | 6 | 0 | 5 | 8 | **52** |
| Photo likes | 0 | 3 | 31 | 5 | 30 | 3 | 11 | **83** |
| Ambassador asks | 1 | 0 | 4 | 2 | 0 | 0 | 2 | **9** |

*Telling us*

| | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | 12-24 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 1 | 0 | 0 | 0 | 0 | **1** |
| Correction on a tree | 0 | 1 | 1 | 1 | 1 | 0 | 1 | **5** |
| Pin moved | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |
| Report on a tree | 4 | 2 | 0 | 0 | 0 | 0 | 0 | **6** |
| Could not tell which tree | 0 | 0 | 0 | 0 | 0 | 0 | 3 | **3** |
| Worth-it votes | 5 | 5 | 6 | 9 | 4 | 4 | 10 | **43** |
| App Store reviews | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** |
| Play Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- iPhone deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-24 | A | Sunken Lawn Ginkgo, Bute Park | Cardiff | Ginkgo (Ginkgo biloba) | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-24)

- 12-24: the daily task "publish-held-trees-daily" can be switched off under Scheduled; it has now found nothing four days in a row.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-23 | B |  | ? | a reader's photograph, published | not live yet |
| 12-23 | C | The Forked Stone Pine of Castlemaine | Castlemaine | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/castlemaine/forked-stone-pine-of-castlemaine) |
| 12-23 | C | The Forked Stone Pine of Castlemaine | Castlemaine | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/castlemaine/forked-stone-pine-of-castlemaine) |
| 12-23 | D | The Brockwell Oak | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/brockwell-oak) |
| 12-23 | E | The Big Banyan of Mandrem | Mandrem | a reader's photograph, published | [live](https://ancienttrees.app/mandrem/big-banyan-of-mandrem) |
| 12-23 | F | The Great Plane of Brunswick Square | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/great-plane-of-brunswick-square) |
| 12-23 | G |  | ? | a reader's photograph, published | not live yet |
| 12-23 | H |  | ? | a reader's photograph, published | not live yet |
| 12-23 | G |  | ? | a reader's photograph, published | not live yet |
| 12-23 | I | The Aleppo Pine of Villa Revoltella | Trieste | a reader's photograph, published | [live](https://ancienttrees.app/trieste/aleppo-pine-of-villa-revoltella) |
| 12-23 | I | The Second Aleppo Pine of Villa Revoltella | Trieste | a reader's photograph, published | [live](https://ancienttrees.app/trieste/second-aleppo-pine-of-villa-revoltella) |
| 12-23 | J |  | ? | a reader's photograph, published | not live yet |
| 12-23 | K | Lady Liberty | Longwood | a reader's photograph, published | [live](https://ancienttrees.app/longwood/lady-liberty) |
| 12-24 | L | Yang Na of the City Pillar, Wat Chedi Luang | Chiang Mai | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chiang-mai/yang-na-of-the-city-pillar-wat-chedi-luang) |
| 12-24 | M |  | ? | a reader's photograph, published | not live yet |
| 12-24 | N | The Lime of Udrycze-Koniec | Udrycze-Koniec | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/udrycze-koniec/lime-of-udrycze-koniec) |
| 12-24 | O | The Hwayang-dong Zelkova | Seoul | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/seoul/hwayang-dong-zelkova) |
| 12-24 | O | The Hwayang-dong Zelkova | Seoul | a reader's photograph, published | [live](https://ancienttrees.app/seoul/hwayang-dong-zelkova) |
| 12-24 | P |  | ? | a reader's photograph, published | not live yet |
| 12-24 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-24 | L | Yang Na of the City Pillar, Wat Chedi Luang | Chiang Mai | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chiang-mai/yang-na-of-the-city-pillar-wat-chedi-luang) |
| 12-24 | L | Yang Na of the City Pillar, Wat Chedi Luang | Chiang Mai | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chiang-mai/yang-na-of-the-city-pillar-wat-chedi-luang) |
| 12-24 | A | Bute Park Wellingtonia | Cardiff | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cardiff/bute-park-wellingtonia) |
| 12-24 | A | The Blackfriars Champion Plane | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/blackfriars-champion-plane) |
| 12-24 | A | Old Man's Wood Beech, Bute Park | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/old-mans-wood-beech-bute-park) |
| 12-24 | A | Sunken Lawn Dawn Redwood, Bute Park | Cardiff | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cardiff/sunken-lawn-dawn-redwood-bute-park) |
| 12-24 | R | The Fused Plane of the Champ de Mars | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/fused-plane-of-the-champ-de-mars) |
| 12-24 | S | The Lime of the Noorderplantsoen | Hoorn | a reader's photograph, published | [live](https://ancienttrees.app/hoorn/lime-of-the-noorderplantsoen) |
| 12-24 | R | The Cherry of Square Gabriel-Pierné | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/cherry-of-square-gabriel-pierne) |
| 12-24 | T | The Olive of 1396 in the Retiro | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/olive-of-1396-in-the-retiro) |
| 12-24 | L | The Jackfruit of Wat Phra That Doi Suthep | Chiang Mai | a reader's photograph, published | [live](https://ancienttrees.app/chiang-mai/jackfruit-of-wat-phra-that-doi-suthep) |
| 12-24 | U | The Big Conifer of Champernhayes Lane | Wootton Fitzpaine | a reader's photograph, published | [live](https://ancienttrees.app/wootton-fitzpaine/big-conifer-of-champernhayes-lane) |
| 12-24 | U | The Red-Barked Conifer of Champernhayes Lane | Wootton Fitzpaine | a reader's photograph, published | [live](https://ancienttrees.app/wootton-fitzpaine/red-barked-conifer-of-champernhayes-lane) |
| 12-24 | R | The Cherry of Square Gabriel-Pierné | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/cherry-of-square-gabriel-pierne) |
| 12-24 | V |  | ? | a reader's photograph, published | not live yet |
| 12-24 | W | The Doveridge Yew | Doveridge | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/doveridge/doveridge-yew) |
| 12-23 | E | Big Banyan Tree | Goa ,India | a reader's tree changed the page | - |
| 12-24 | O | seo_006 (The Hwayang-dong Zelkova) | Seoul | a reader's correction changed the page | - |
| 12-24 | X | The Forked Beech of St Ives | Bingley | a reader's correction changed the page | - |
- From 24 readers: reader A 4, reader L 4, reader O 3, reader R 3, reader C 2, reader E 2, reader G 2, reader I 2, reader U 2, reader B 1, reader D 1, reader F 1, reader H 1, reader J 1, reader K 1, reader M 1, reader N 1, reader P 1, reader Q 1, reader S 1, reader T 1, reader V 1, reader W 1, reader X 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-24 | 100BC1D1-A417-4DAF-863B-6082608E3629 | - | - | lead | - |
| 2026-12-24 | A tree in Tronchet | - | - | hold | - |
| 2026-12-23 | a tree we do not map | London | - | hold | - |
| 2026-12-23 | a tree we do not map | London | - | hold | - |
| 2026-12-23 | A tree in Baarn | - | - | hold | - |
| 2026-12-23 | 51D34C55-5C1E-40F5-9362-0389DE32D10A | - | - | lead | - |
| 2026-12-21 | The Ada Tree | Powelltown | - | hold | - |
| 2026-12-21 | The Winnie the Pooh Oak | Ellesmere | - | reject | - |
| 2026-12-20 | The Plane Tree of Lichtensteinallee | Berlin | - | hold | - |
| 2026-12-20 | The Ahuehuete of the Parterre | Madrid | - | hold | - |
| 2026-12-20 | The Marylebone Elm | London | - | hold | - |
| 2026-12-20 | a tree we do not map | London | - | hold | - |
| 2026-12-19 | Black Booyong, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Altissima Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Children's Fig | Sydney | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** arizona (3 times), beechworth (2 times), 14784, 20187, 97034, arizon, austin, bilbao, bingl, bingley, birmingham england, boulder co, duis, duisb, duitsl, etna, fresno, geo, hillsborough, nc, homberg.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 1275 | 331 |
| unknown | 821 | 150 |
| map | 332 | 145 |
| my-trees | 88 | 29 |
| feed | 84 | 14 |
| profile | 51 | 10 |
| link | 29 | 24 |
| map/treeMap | 28 | 5 |
| discover/more-near-you | 28 | 8 |
| discover/index | 24 | 7 |
| discover/trending | 22 | 11 |
| feed/person | 16 | 6 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 28 | 8 |
| trending | 23 | 11 |
| records | 20 | 12 |
| cities | 11 | 11 |
| visitors | 7 | 6 |
| best | 3 | 2 |
| countries | 2 | 2 |
| lists | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-15 | 33 | 700 | 4.7% | 7.5 |
| 12-16 | 6 | 189 | 3.2% | 7.8 |
| 12-17 | 1 | 29 | 3.4% | 20.1 |
| 12-18 | 5 | 41 | 12.2% | 16.2 |
| 12-19 | 2 | 52 | 3.8% | 25.5 |
| 12-20 | 1 | 39 | 2.6% | 26.9 |
| 12-21 | 4 | 33 | 12.1% | 26.0 |
| 12-22 | 4 | 46 | 8.7% | 24.1 |
| 12-23 | 3 | 36 | 8.3% | 17.1 |
| 12-24 *partial* | 2 | 29 | 6.9% | 6.9 |
| **window** | **61** | **1194** | **5.1%** | |
- Top queries (10d): ancient trees app (i30, p1); ancient trees map (i4, p2); ancient trees (i90, p7); ancient tree app (i5, p2); ancient trees near me (i8, p15)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-18 | 183 | 5 | 2.7% |
| 12-19 | 175 | 7 | 4.0% |
| 12-20 | 172 | 6 | 3.5% |
| 12-21 | 207 | 10 | 4.8% |
| 12-22 | 226 | 17 | 7.5% |
| 12-23 | 179 | 3 | 1.7% |
| 12-24 | - | - | 0.0% |
| **7 days** | **1142** | **48** | **4.2%** |
- Week before: 1547 impressions, 66 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-24T08:12 | 8.2 | 0 | 6 | 0 | - |
| 12-24T10:31 | 8.2 | 0 | 7 | 2 | Cardiff |
| 12-24T12:31 | 5.9 | 0 | 7 | 1 | - |
| 12-24T13:08 | 2.6 | 1 | 7 | 1 | Wootton Fitzpaine +1, Angra Do Heroismo, Bamberg, Crom, +10 more |
| 12-24T16:33 | 4.4 | 0 | 6 | 0 | - |
| 12-24T18:51 | 1.4 | 0 | 1 | 0 | - |
| 12-24T19:49 | 1.1 | 0 | 1 | 0 | - |
| 12-24T21:51 | 13.0 | 3 | 5 | 0 | Victoria +2, Calgary +1 |
| 12-24T23:55 | 14.0 | 0 | 12 | 0 | Stockholm, Toronto |
| **9 runs** | **59** | **4** | **52** | | |

- 7 of 9 produced no trees; 1 to 2 commands refused per run; last build that went live: 1h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Enrichment: Cambridge pass closed one height, gaps dead-ended; claim released
- Enrichment: Zurich pass closed nothing, gaps dead-ended; claim released
- Enrichment: Stockholm Kungseken pins from Swedish Wikipedia; claim released
- Enrichment: Toronto catalpa register id and pin; claims released, cost logged
- PushWalk: find the turn-on button again and tap only a settled one, until the sheet is up
- Record when each page last changed
- Reader judge: test upload for the Totteridge Yew held, nothing else waiting
- Reader judge: Bingley beech pin moved 24 m on a reader's report
- Canada: Goldstream redcedar and firs (Victoria), Reader's blue spruce (Calgary), app first; duplicates folded
- Winnipeg cottonwood lead: no source to write from, flagged needs_verification
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy

**Photographs the night run approved** (1; the last column undoes one)

| Day | Tree | Where | Overrule |
|---|---|---|---|
| 12-24 | Jaya Sri Maha Bodhi | Anuradhapura | `photo_apply.py hold anu_001` |

Machine: 12 chain attempts yesterday, 12 got real work time (~146 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c28/i284); /seville (c3/i16); /munich (c3/i14); /glasgow (c3/i4); /lisbon (c2/i53)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - '2000 year old tree' (i3, p62)
    - 'alte bäume in der nähe' (i2, p6)
    - 'alte bäume karte' (i2, p2)
    - 'abeto tree app' (i1, p9)
    - 'abhorrent tree near me' (i1, p9)
    - 'acient trees' (i1, p5)
    - 'albero app' (i1, p4)
    - 'albeto app' (i1, p2)
    - and 4 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 283 | 25 | 50 | 0.18 | 2 |
| Not yet rich | 767 | 51 | 225 | 0.29 | 2 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 153 | 0.0% | 7.3 | 3.9% | duncan cedar (i145, p7) |
| fortingall | 0 | 111 | 0.0% | 16.7 | 1.1% | fortingall yew (i89, p12) |
| lisbon | 2 | 61 | 3.3% | 7.9 | 3.5% | treebis lisbup (i14, p7) |
| barcelona | 1 | 42 | 2.4% | 14.0 | 1.4% | barcelona trees (i4, p59) |
| paris | 2 | 28 | 7.1% | 18.2 | 0.9% | alleged dogwood near me (i1, p10) |
| charleston | 0 | 26 | 0.0% | 15.8 | 1.1% | angel oak (i17, p7) |
| seville | 3 | 23 | 13.0% | 3.2 | 10.5% | - |
| london | 0 | 23 | 0.0% | 31.8 | 0.4% | great trees of london (i2, p98) |
| berlin | 0 | 22 | 0.0% | 11.6 | 1.9% | berlin tree (i1, p8) |
| malaga | 0 | 21 | 0.0% | 29.0 | 0.4% | árboles históricos de málaga (i6, p86) |
| munich | 5 | 19 | 26.3% | 3.8 | 8.5% | edigna (i1, p8) |
| montreal | 2 | 19 | 10.5% | 5.5 | 5.9% | - |
| copenhagen | 0 | 16 | 0.0% | 11.0 | 2.1% | where can you find trees (i2, p18) |
| tenerife | 1 | 14 | 7.1% | 18.2 | 0.9% | el drago milenario (i3, p11) |
| kyoto | 2 | 14 | 14.3% | 3.8 | 8.6% | - |

- Plus 245 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, amsterdam, bath, rome, palermo, oahu, tokyo, new-york.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 5 people in 7 days, 2 of them got in afterwards.

## 2026-12-23 (previous UTC day)

**Today: 7 tree submissions and a feedback report arrived yesterday (1071 submissions of every kind in all); 40 accounts were opened yesterday (2539 accounts in all).**

**North star: 576 people have uploaded a tree or photo of their own (+40 this week); 127 of them did it on more than one day (+13). 1150 of 5634 trees have a photograph of their own (+109 this week); 697 only a stock photo, 3787 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 49 | 112 |
| ... of which from search | every search engine | 13 | 20 |
| ... from Google | Google's recovery | 6 | 12 |
| ... from Bing | Bing | 1 | 1 |
| Website visitors who came back | people who stay | 18 | 47 |
| App downloads, iPhone (first-time) | people | 99 | 119 |
| App downloads, Android (new phones) | people | 174 | 842 |
| New accounts | people | 276 | 919 |
| Phones back within 30 days | people who stay | 1358 of 3313 | 1276 of 3641 |
| Trees saved to Want to go | intent | 89 | 123 |
| Trees collected | goal 1: stood at a tree | 112 | 121 |
| Readers' contributions | data: trees, photos, corrections | 167 | 182 |
| Worth-it votes | one tap, not a contribution | 42 | 46 |
| Shares (app and web) | word of mouth, since 10-30 | 76 | 165 |
| Visits from a shared link | what sharing brings | 34 | 22 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |
| 14 Dec | 580 | ... | ... | ... | ... |

**Quality**: Web green, iOS red, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | red: Android build failure on main |
| Open bugs | green | orange: 1 open, 1 found by people, 1 older than 7 days | green |

**Plus question** (25 answers, 0 new; 12 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 11 |
| Seasonal alerts when trees are at their best | 11 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 4 |

**Fixed since 10 Dec: 1.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 23 Dec | iPhone | A deleted photograph's public copy stayed behind | our test walk | yes |

**Open for you: nothing.** Feedback handled and recorded: 191 (`python3 scripts/feedback.py`). Reader judge: 63 agent minutes yesterday, 326 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 12 | 8 | 12 | 14 | 11 | 7 | 13 | **77** |
| Google clicks | 1 | 5 | 2 | 1 | 4 | 4 | 3 | **20** |
| Bing clicks | 6 | 5 | 7 | 6 | – | – | – | **24** |
| iPhone downloads | 14 | 15 | 14 | 15 | 8 | 11 | – | **77** |
| Android first opens | 32 | 22 | 26 | 22 | 10 | 18 | 7 | **137** |
| iPhone deletions | 9 | 1 | 5 | 2 | 4 | 3 | – | **24** |
| New accounts | 50 | 37 | 36 | 45 | 25 | 43 | 40 | **276** |

*Using*

| | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 144 | 140 | 155 | 189 | 122 | 150 | 154 | **829** |
| Android app phones | 63 | 79 | 86 | 71 | 49 | 58 | 44 | **335** |
| Trees opened in the app | 571 | 366 | 524 | 554 | 395 | 435 | 353 | **3198** |
| Saves | 18 | 10 | 6 | 11 | 26 | 14 | 4 | **89** |
| Trees collected | 5 | 5 | 7 | 12 | 6 | 4 | 5 | **44** |

*Giving*

| | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 15 | 9 | 17 | 13 | 5 | 4 | 7 | **70** |
| Website photos | 0 | 2 | 0 | 0 | 3 | 0 | 1 | **6** |
| iPhone photos | 11 | 9 | 31 | 14 | 11 | 3 | 9 | **88** |
| Android photos | 8 | 5 | 10 | 11 | 2 | 6 | 2 | **44** |
| Tree notes | 6 | 10 | 14 | 9 | 6 | 0 | 5 | **50** |
| Photo likes | 18 | 0 | 3 | 31 | 5 | 30 | 3 | **90** |
| Ambassador asks | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** |

*Telling us*

| | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | 12-23 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 0 | 1 | 0 | 0 | 0 | **1** |
| Correction on a tree | 0 | 0 | 1 | 1 | 1 | 1 | 0 | **4** |
| Pin moved | 2 | 0 | 0 | 0 | 0 | 0 | 0 | **2** |
| Report on a tree | 0 | 4 | 2 | 0 | 0 | 0 | 0 | **6** |
| Worth-it votes | 8 | 5 | 5 | 6 | 9 | 4 | 5 | **42** |
| App Store reviews | 0 | 0 | 1 | 0 | 0 | 0 | 0 | **1** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- iPhone deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect:** none waiting. Every tree a stranger sent has your answer.

**Waiting for you** (what the runs left for you since 2026-12-23)

- 12-23: the daily task "publish-held-trees-daily" can be switched off under Scheduled; it has now found nothing three days in a row.
- 12-23: paste supabase/sighting-location-basis.sql in the Supabase SQL editor.
- 12-23: without signal "Tell me when it's here" does nothing and says nothing, on both phones.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-22 | A | The Winnie the Pooh Oak | Ellesmere | a reader's photograph, published | [live](https://ancienttrees.app/ellesmere/winnie-the-pooh-oak) |
| 12-22 | B |  | ? | a reader's photograph, published | not live yet |
| 12-22 | C | The Great Tree of Historic Delfshaven | Rotterdam | a reader's photograph, published | [live](https://ancienttrees.app/rotterdam/great-tree-of-historic-delfshaven) |
| 12-22 | D | The Ginkgo below the Faro de Moncloa | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/ginkgo-below-the-faro-de-moncloa) |
| 12-22 | D | The Grandfather Cedar of Parque del Oeste | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/grandfather-cedar-of-parque-del-oeste) |
| 12-22 | E | Southern Red Oak at Godchaux Hall | Nashville | a reader's photograph, published | [live](https://ancienttrees.app/nashville/southern-red-oak-at-godchaux-hall) |
| 12-22 | D | The Holm Oak of the Trillo Roundabout | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/holm-oak-of-the-trillo-roundabout) |
| 12-22 | F | The Jim Warren Park Hackberry | Franklin, Tennessee | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/franklin-tennessee/jim-warren-park-hackberry) |
| 12-22 | G |  | ? | a reader's photograph, published | not live yet |
| 12-23 | H |  | ? | a reader's photograph, published | not live yet |
| 12-23 | I | The Forked Stone Pine of Castlemaine | Castlemaine | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/castlemaine/forked-stone-pine-of-castlemaine) |
| 12-23 | I | The Forked Stone Pine of Castlemaine | Castlemaine | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/castlemaine/forked-stone-pine-of-castlemaine) |
| 12-23 | J | The Brockwell Oak | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/brockwell-oak) |
| 12-23 | K | The Big Banyan of Mandrem | Mandrem | a reader's photograph, published | [live](https://ancienttrees.app/mandrem/big-banyan-of-mandrem) |
| 12-23 | L | The Great Plane of Brunswick Square | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/great-plane-of-brunswick-square) |
| 12-23 | M |  | ? | a reader's photograph, published | not live yet |
| 12-23 | N |  | ? | a reader's photograph, published | not live yet |
| 12-23 | M |  | ? | a reader's photograph, published | not live yet |
| 12-23 | O | The Aleppo Pine of Villa Revoltella | Trieste | a reader's photograph, published | [live](https://ancienttrees.app/trieste/aleppo-pine-of-villa-revoltella) |
| 12-23 | O | The Second Aleppo Pine of Villa Revoltella | Trieste | a reader's photograph, published | [live](https://ancienttrees.app/trieste/second-aleppo-pine-of-villa-revoltella) |
| 12-23 | P |  | ? | a reader's photograph, published | not live yet |
| 12-23 | Q | Lady Liberty | Longwood | a reader's photograph, published | [live](https://ancienttrees.app/longwood/lady-liberty) |
| 12-23 | K | Big Banyan Tree | Goa ,India | a reader's tree changed the page | - |
- From 17 readers: reader D 3, reader I 2, reader K 2, reader M 2, reader O 2, reader A 1, reader B 1, reader C 1, reader E 1, reader F 1, reader G 1, reader H 1, reader J 1, reader L 1, reader N 1, reader P 1, reader Q 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-23 | a tree we do not map | London | - | hold | - |
| 2026-12-23 | a tree we do not map | London | - | hold | - |
| 2026-12-23 | A tree in Baarn | - | - | hold | - |
| 2026-12-23 | 51D34C55-5C1E-40F5-9362-0389DE32D10A | - | - | lead | - |
| 2026-12-21 | The Ada Tree | Powelltown | - | hold | - |
| 2026-12-21 | The Winnie the Pooh Oak | Ellesmere | - | reject | - |
| 2026-12-20 | The Plane Tree of Lichtensteinallee | Berlin | - | hold | - |
| 2026-12-20 | The Ahuehuete of the Parterre | Madrid | - | hold | - |
| 2026-12-20 | The Marylebone Elm | London | - | hold | - |
| 2026-12-20 | a tree we do not map | London | - | hold | - |
| 2026-12-19 | Black Booyong, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Altissima Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Children's Fig | Sydney | - | hold | - |
| 2026-12-19 | Strangler Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-18 | The Poacher's Oak | Derby, Derbyshire | - | reject | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** acquapendente, brecon, grand canaria, llanfrynych, lon.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 1331 | 345 |
| unknown | 751 | 118 |
| map | 342 | 139 |
| my-trees | 111 | 30 |
| feed | 93 | 19 |
| profile | 43 | 8 |
| map/treeMap | 33 | 5 |
| link | 25 | 21 |
| discover/index | 24 | 7 |
| discover/trending | 20 | 11 |
| discover/more-near-you | 18 | 6 |
| discover/collection | 18 | 6 |

| Discover row | Taps | People |
|---|---:|---:|
| records | 28 | 14 |
| trending | 21 | 11 |
| more-near-you | 18 | 6 |
| visitors | 13 | 11 |
| cities | 12 | 11 |
| best | 5 | 4 |
| countries | 4 | 4 |
| lists | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-14 | 7 | 644 | 1.1% | 7.6 |
| 12-15 | 33 | 700 | 4.7% | 7.5 |
| 12-16 | 6 | 189 | 3.2% | 7.8 |
| 12-17 | 1 | 29 | 3.4% | 20.1 |
| 12-18 | 5 | 41 | 12.2% | 16.2 |
| 12-19 | 2 | 52 | 3.8% | 25.5 |
| 12-20 | 1 | 39 | 2.6% | 26.9 |
| 12-21 | 4 | 33 | 12.1% | 26.0 |
| 12-22 | 4 | 46 | 8.7% | 24.1 |
| 12-23 *partial* | 3 | 17 | 17.6% | 8.6 |
| **window** | **66** | **1790** | **3.7%** | |
- Top queries (10d): ancient trees app (i38, p2); ancient trees map (i5, p3); ancient trees (i89, p7); ancient tree app (i5, p2); ancient trees near me (i8, p15)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-17 | 268 | 6 | 2.2% |
| 12-18 | 183 | 5 | 2.7% |
| 12-19 | 175 | 7 | 4.0% |
| 12-20 | 172 | 6 | 3.5% |
| 12-21 | - | - | 0.0% |
| 12-22 | - | - | 0.0% |
| 12-23 | - | - | 0.0% |
| **7 days** | **798** | **24** | **3.0%** |
- Week before: 1556 impressions, 67 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-23T16:31 | 8.4 | 0 | 9 | 0 | - |
| 12-23T21:32 | 10.0 | 0 | 8 | 0 | - |
| 12-23T22:32 | 4.1 | 0 | 4 | 0 | - |
| **3 runs** | **22** | **0** | **21** | | |

- 3 of 3 produced no trees; last build that went live: 2h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- Reader judge: one more test photograph held, nothing from readers
- Vendor missing photographs, LOG: third attempt, nothing workable
- Crash ledger names the raw frame of the build 52 SIGKILL
- Crash answer for build 52 SIGKILL recorded under its raw frame so health stops ringing
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- reader judge: note check on the Haverford sycamore closed, already on the page
- Readers told their tree or photograph is live, after the deploy
- reader judge: Lady Liberty in Longwood gets its first photograph (lgw_001)
- reader judge: the forked sycamore of Haverford live (phl_024)
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: plaque fact on the Chion-in soapberry, Shoren-in camphor as a lead

Machine: 12 chain attempts yesterday, 12 got real work time (~97 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c26/i273); /seville (c4/i17); /montreal (c3/i30); /munich (c3/i17); /glasgow (c3/i4)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - '2000 year old tree' (i3, p62)
    - 'alte bäume in der nähe' (i3, p6)
    - 'ancestral trees' (i3, p37)
    - 'abeto tree app' (i1, p9)
    - 'abhorrent tree near me' (i1, p9)
    - 'acient trees' (i1, p5)
    - 'albero app' (i1, p4)
    - 'alleged dogwood near me' (i1, p10)
    - and 3 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 352 | 31 | 84 | 0.24 | 2 |
| Not yet rich | 794 | 57 | 654 | 0.82 | 2 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 212 | 0.0% | 7.0 | 4.0% | duncan cedar (i197, p6) |
| fortingall | 0 | 177 | 0.0% | 12.9 | 1.6% | fortingall yew (i154, p9) |
| charleston | 0 | 158 | 0.0% | 8.6 | 3.2% | angel oak (i148, p7) |
| lisbon | 2 | 89 | 2.2% | 7.1 | 3.9% | treebis lisbup (i21, p7) |
| barcelona | 1 | 54 | 1.9% | 12.0 | 1.8% | barcelona trees (i4, p59) |
| paris | 2 | 40 | 5.0% | 15.0 | 1.2% | trees in paris (i2, p48) |
| london | 0 | 33 | 0.0% | 24.8 | 0.6% | great trees of london (i2, p98) |
| montreal | 3 | 30 | 10.0% | 5.0 | 6.9% | - |
| munich | 5 | 30 | 16.7% | 5.3 | 6.5% | edigna (i8, p7) |
| malaga | 0 | 30 | 0.0% | 29.4 | 0.4% | árboles históricos de málaga (i9, p84) |
| berlin | 0 | 29 | 0.0% | 9.7 | 2.6% | berlin tree (i2, p4) |
| copenhagen | 0 | 28 | 0.0% | 10.7 | 2.3% | where can you find trees (i4, p17) |
| seville | 4 | 26 | 15.4% | 3.2 | 10.5% | - |
| tenerife | 1 | 24 | 4.2% | 15.6 | 1.2% | el drago milenario (i3, p11) |
| kyoto | 2 | 19 | 10.5% | 4.7 | 7.3% | - |
| edinburgh | 0 | 14 | 0.0% | 6.6 | 4.4% | old tree near me (i1, p11) |
| venice | 1 | 13 | 7.7% | 5.6 | 5.8% | venice tree (i2, p7) |
| bristol | 0 | 12 | 0.0% | 44.2 | 0.4% | bristol trees (i5, p69) |
| amsterdam | 1 | 11 | 9.1% | 4.3 | 7.7% | - |
| fukuoka | 0 | 11 | 0.0% | 4.8 | 7.2% | kushida shrine ginkgo tree (i2, p8) |
| rumskulla | 0 | 10 | 0.0% | 5.4 | 6.2% | rumskulla oak (i2, p7) |

- Plus 240 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, palermo, oahu, tokyo, new-york, brussels.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 6 people in 7 days, 4 of them got in afterwards.

## 2026-12-22 (previous UTC day)

**Today: 4 tree submissions and 2 feedback reports arrived yesterday (1064 submissions of every kind in all); 43 accounts were opened yesterday (2500 accounts in all).**

**North star: 572 people have uploaded a tree or photo of their own (+41 this week); 126 of them did it on more than one day (+15). 1141 of 5627 trees have a photograph of their own (+109 this week); 696 only a stock photo, 3790 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 47 | 109 |
| ... of which from search | every search engine | 13 | 20 |
| ... from Google | Google's recovery | 5 | 13 |
| ... from Bing | Bing | 1 | 1 |
| Website visitors who came back | people who stay | 22 | 46 |
| App downloads, iPhone (first-time) | people | 101 | 143 |
| App downloads, Android (new phones) | people | 206 | 795 |
| New accounts | people | 301 | 858 |
| Phones back within 30 days | people who stay | 2458 of 6459 | 5 of 17 |
| Trees saved to Want to go | intent | 89 | 125 |
| Trees collected | goal 1: stood at a tree | 117 | 121 |
| Readers' contributions | data: trees, photos, corrections | 169 | 176 |
| Worth-it votes | one tap, not a contribution | 40 | 46 |
| Shares (app and web) | word of mouth, since 10-30 | 100 | 151 |
| Visits from a shared link | what sharing brings | 31 | 25 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 615 | 12% | 42% of 12 | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |
| 14 Dec | 580 | ... | ... | ... | ... |

**Quality**: Web green, iOS red, Android green, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | green |
| Open bugs | green | orange: 1 open, 1 found by people, 1 older than 7 days | green |

**Plus question** (25 answers, 0 new; 12 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 11 |
| Seasonal alerts when trees are at their best | 11 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 4 |

**Fixed since 9 Dec: 5.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 21 Dec | Web | On an iPhone the sign-in sheet's Open in the app opened the first tree on the page (General Sherman from the home page) instead of the tr... | a person | yes |
| 20 Dec | iPhone | A reader asked for zoomable tree photographs: pinch to zoom exists in the full-screen photo viewer on both phones, but they did not find... | a person | yes |
| 20 Dec | Web | A tab open for over an hour asks a signed-in person to sign in, and signing out on one device signs the account out on all | a person | yes |
| 20 Dec | Android | Android: a busy server or a hotel's wifi page signs the phone out (any 4xx counted as a refusal) | a person | yes |
| 20 Dec | Web | The share button is invisible to anyone with an ad blocker that hides social buttons | a person | yes |

**Open for you: nothing.** Feedback handled and recorded: 190 (`python3 scripts/feedback.py`). Reader judge: 35 agent minutes yesterday, 323 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 14 | 12 | 8 | 12 | 14 | 11 | 7 | **78** |
| Google clicks | 6 | 1 | 5 | 2 | 1 | 4 | 3 | **22** |
| Bing clicks | 10 | 6 | 5 | 7 | 6 | – | – | **34** |
| iPhone downloads | 22 | 14 | 15 | 14 | 15 | 8 | – | **88** |
| Android first opens | 45 | 32 | 22 | 26 | 22 | 10 | 18 | **175** |
| iPhone deletions | 5 | 9 | 1 | 5 | 2 | 4 | – | **26** |
| New accounts | 65 | 50 | 37 | 36 | 45 | 25 | 43 | **301** |

*Using*

| | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 145 | 144 | 140 | 155 | 189 | 122 | 149 | **814** |
| Android app phones | 89 | 63 | 79 | 86 | 71 | 49 | 58 | **375** |
| Trees opened in the app | 507 | 571 | 366 | 524 | 554 | 395 | 435 | **3352** |
| Saves | 4 | 18 | 10 | 6 | 11 | 26 | 14 | **89** |
| Trees collected | 3 | 5 | 5 | 7 | 12 | 6 | 4 | **42** |

*Giving*

| | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 7 | 15 | 9 | 17 | 13 | 5 | 4 | **70** |
| Website photos | 0 | 0 | 2 | 0 | 0 | 3 | 0 | **5** |
| iPhone photos | 7 | 11 | 9 | 31 | 14 | 11 | 3 | **86** |
| Android photos | 4 | 8 | 5 | 10 | 11 | 2 | 6 | **46** |
| Tree notes | 1 | 6 | 10 | 14 | 9 | 6 | 0 | **46** |
| Photo likes | 9 | 18 | 0 | 3 | 31 | 5 | 30 | **96** |
| Ambassador asks | 0 | 0 | 1 | 0 | 0 | 0 | 0 | **1** |

*Telling us*

| | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | 12-22 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 0 | 0 | 1 | 0 | 0 | **1** |
| Correction on a tree | 0 | 0 | 0 | 1 | 1 | 1 | 1 | **4** |
| Pin moved | 1 | 2 | 0 | 0 | 0 | 0 | 0 | **3** |
| Report on a tree | 1 | 0 | 4 | 2 | 0 | 0 | 0 | **7** |
| Worth-it votes | 3 | 8 | 5 | 5 | 6 | 9 | 4 | **40** |
| App Store reviews | 0 | 0 | 0 | 1 | 0 | 0 | 0 | **1** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- iPhone deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-22 | A | The Brockwell Oak | London | Pedunculate Oak (Quercus robur | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-22)

- 12-22: the daily task "publish-held-trees-daily" can be switched off under Scheduled; nothing waits for it.
- 12-22: paste supabase/profile-stats.sql in the Supabase SQL editor.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-21 | B |  | ? | a reader's photograph, published | not live yet |
| 12-21 | C |  | ? | a reader's photograph, published | not live yet |
| 12-21 | D |  | ? | a reader's photograph, published | not live yet |
| 12-21 | E |  | ? | a reader's photograph, published | not live yet |
| 12-21 | F | The Plane by the Mercat del Lleó | Girona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/girona/plane-by-the-mercat-del-lleo) |
| 12-21 | G | King Oak | Tullamore | a reader's photograph, published | [live](https://ancienttrees.app/tullamore/king-oak) |
| 12-21 | H | Gija Jumulu | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/gija-jumulu) |
| 12-21 | I | The Ada Tree | Powelltown | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/powelltown/ada-tree) |
| 12-21 | J |  | ? | a reader's photograph, published | not live yet |
| 12-21 | B | The Winnie the Pooh Oak | Ellesmere | a reader's photograph, published | [live](https://ancienttrees.app/ellesmere/winnie-the-pooh-oak) |
| 12-21 | K | The Olive of Mouchão | Mouriscas | a reader's photograph, published | [live](https://ancienttrees.app/mouriscas/olive-of-mouchao) |
| 12-21 | K | The Whistler Cork Oak (Sobreiro Assobiador) | Aguas de Moura | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/aguas-de-moura/whistler-cork-oak-sobreiro-assobiador) |
| 12-21 | L |  | ? | a reader's photograph, published | not live yet |
| 12-21 | M |  | ? | a reader's photograph, published | not live yet |
| 12-21 | I | The Guildford Sugar Gum | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/guildford-sugar-gum) |
| 12-21 | I | The Old Auction Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/old-auction-tree) |
| 12-22 | B | The Winnie the Pooh Oak | Ellesmere | a reader's photograph, published | [live](https://ancienttrees.app/ellesmere/winnie-the-pooh-oak) |
| 12-22 | N |  | ? | a reader's photograph, published | not live yet |
| 12-22 | O | The Great Tree of Historic Delfshaven | Rotterdam | a reader's photograph, published | [live](https://ancienttrees.app/rotterdam/great-tree-of-historic-delfshaven) |
| 12-22 | P | The Ginkgo below the Faro de Moncloa | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/ginkgo-below-the-faro-de-moncloa) |
| 12-22 | P | The Grandfather Cedar of Parque del Oeste | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/grandfather-cedar-of-parque-del-oeste) |
| 12-22 | Q | Southern Red Oak at Godchaux Hall | Nashville | a reader's photograph, published | [live](https://ancienttrees.app/nashville/southern-red-oak-at-godchaux-hall) |
| 12-22 | P | The Holm Oak of the Trillo Roundabout | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/holm-oak-of-the-trillo-roundabout) |
| 12-22 | L | The Jim Warren Park Hackberry | Franklin, Tennessee | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/franklin-tennessee/jim-warren-park-hackberry) |
| 12-22 | R |  | ? | a reader's photograph, published | not live yet |
| 12-21 | B | ell_001 (The Winnie the Pooh Oak) | Ellesmere | a reader's correction changed the page | - |
- From 17 readers: reader B 4, reader I 3, reader P 3, reader K 2, reader L 2, reader C 1, reader D 1, reader E 1, reader F 1, reader G 1, reader H 1, reader J 1, reader M 1, reader N 1, reader O 1, reader Q 1, reader R 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-21 | The Ada Tree | Powelltown | - | hold | - |
| 2026-12-21 | The Winnie the Pooh Oak | Ellesmere | - | reject | - |
| 2026-12-20 | The Plane Tree of Lichtensteinallee | Berlin | - | hold | - |
| 2026-12-20 | The Ahuehuete of the Parterre | Madrid | - | hold | - |
| 2026-12-20 | The Marylebone Elm | London | - | hold | - |
| 2026-12-20 | a tree we do not map | London | - | hold | - |
| 2026-12-19 | Black Booyong, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Altissima Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Children's Fig | Sydney | - | hold | - |
| 2026-12-19 | Strangler Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-18 | The Poacher's Oak | Derby, Derbyshire | - | reject | - |
| 2026-12-18 | The Ombu of the Essaouira Medina | Essaouira | - | reject | - |
| 2026-12-18 | a tree we do not map | London | - | hold | - |
| 2026-12-17 | A tree in Colchester | - | - | hold | - |
| 2026-12-17 | F0CCEC48-2603-4C0C-8B53-9B2C9A1E30CA | - | - | lead | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** etnanatura (2 times), auc, box hill, bristol, cardiff, etna, genua, here, hidson nh.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 1456 | 373 |
| unknown | 776 | 109 |
| map | 352 | 150 |
| my-trees | 119 | 32 |
| feed | 90 | 19 |
| profile | 46 | 6 |
| discover/index | 24 | 7 |
| discover/trending | 24 | 13 |
| link | 24 | 21 |
| discover/collection | 21 | 7 |
| map/treeMap | 20 | 5 |
| discover/more-near-you | 18 | 6 |

| Discover row | Taps | People |
|---|---:|---:|
| records | 30 | 15 |
| trending | 26 | 13 |
| more-near-you | 18 | 6 |
| cities | 15 | 13 |
| visitors | 14 | 11 |
| best | 6 | 5 |
| countries | 4 | 4 |
| lists | 2 | 2 |
| islands | 1 | 1 |
| species | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-13 | 6 | 32 | 18.8% | 16.6 |
| 12-14 | 7 | 644 | 1.1% | 7.6 |
| 12-15 | 33 | 700 | 4.7% | 7.5 |
| 12-16 | 6 | 189 | 3.2% | 7.8 |
| 12-17 | 1 | 29 | 3.4% | 20.1 |
| 12-18 | 5 | 41 | 12.2% | 16.2 |
| 12-19 | 2 | 52 | 3.8% | 25.5 |
| 12-20 | 1 | 39 | 2.6% | 26.9 |
| 12-21 | 4 | 33 | 12.1% | 26.0 |
| 12-22 *partial* | 3 | 16 | 18.8% | 8.2 |
| **window** | **68** | **1775** | **3.8%** | |
- Top queries (10d): ancient trees app (i43, p2); ancient trees (i86, p7); ancient trees map (i4, p3); ancient tree app (i5, p2); ancient trees near me (i8, p15)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-15 | 205 | 13 | 6.3% |
| 12-16 | 259 | 10 | 3.9% |
| 12-17 | 268 | 6 | 2.2% |
| 12-18 | 183 | 5 | 2.7% |
| 12-19 | 175 | 7 | 4.0% |
| 12-20 | 172 | 6 | 3.5% |
| 12-21 | - | - | 0.0% |
| **7 days** | **1262** | **47** | **3.7%** |
- Week before: 1633 impressions, 62 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-22T01:11 | 6.6 | 0 | 5 | 0 | - |
| 12-22T03:01 | 6.3 | 0 | 5 | 1 | - |
| 12-22T05:11 | 5.3 | 0 | 4 | 0 | - |
| **3 runs** | **18** | **0** | **14** | | |

- 3 of 3 produced no trees; 1 to 1 commands refused per run; last build that went live: 1h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy
- reader judge: the monkey puzzles of the Cyril Hart Arboretum, Forest of Dean, live from a reader's photographs
- Record when each page last changed
- reader judge: a reader's age on the Faro de Moncloa ginkgo
- reader judge: a second photograph of the Jim Warren Park Hackberry, in its gallery
- reader judge: the Trillo Roundabout holm oak's first photograph, a reader's
- Readers told their tree or photograph is live, after the deploy
- reader judge: the Godchaux Hall oak's first photograph, a reader's
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy
- Readers told their tree or photograph is live, after the deploy
- reader judge: a Madrid ginkgo live, the Grandfather Cedar's first photograph, a Brockwell photo held for its place

Machine: 12 chain attempts yesterday, 12 got real work time (~77 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c24/i261); /app (c4/i45); /seville (c4/i17); /montreal (c3/i30); /munich (c3/i16)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - '2000 year old tree' (i3, p62)
    - 'alte bäume in der nähe' (i3, p6)
    - 'ancestral trees' (i2, p12)
    - 'abeto tree app' (i1, p9)
    - 'abhorrent tree near me' (i1, p9)
    - 'acient trees' (i1, p5)
    - 'alleged dogwood near me' (i1, p10)
    - 'alte bäume karte' (i1, p4)
    - and 2 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 348 | 31 | 83 | 0.24 | 2 |
| Not yet rich | 788 | 54 | 646 | 0.82 | 2 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 212 | 0.0% | 7.0 | 4.0% | duncan cedar (i197, p6) |
| fortingall | 0 | 176 | 0.0% | 11.3 | 2.0% | fortingall yew (i157, p9) |
| charleston | 0 | 158 | 0.0% | 8.6 | 3.2% | angel oak (i148, p7) |
| lisbon | 2 | 88 | 2.3% | 7.2 | 3.9% | treebis lisbup (i21, p7) |
| barcelona | 1 | 52 | 1.9% | 10.9 | 2.2% | barcelona trees (i4, p59) |
| paris | 2 | 39 | 5.1% | 15.2 | 1.2% | trees in paris (i2, p48) |
| malaga | 0 | 31 | 0.0% | 31.2 | 0.4% | árboles históricos de málaga (i10, p84) |
| montreal | 3 | 30 | 10.0% | 5.0 | 6.9% | - |
| berlin | 0 | 30 | 0.0% | 9.5 | 2.8% | berlin tree (i2, p4) |
| munich | 5 | 29 | 17.2% | 5.1 | 6.8% | edigna (i8, p7) |
| london | 0 | 29 | 0.0% | 18.8 | 0.9% | great trees of london (i2, p98) |
| copenhagen | 0 | 28 | 0.0% | 11.7 | 1.9% | where can you find trees (i4, p17) |
| seville | 4 | 26 | 15.4% | 3.2 | 10.5% | - |
| tenerife | 1 | 25 | 4.0% | 18.4 | 0.9% | el drago milenario (i3, p11) |
| kyoto | 2 | 19 | 10.5% | 4.7 | 7.3% | - |
| edinburgh | 0 | 15 | 0.0% | 6.9 | 4.1% | old tree near me (i1, p11) |
| venice | 1 | 12 | 8.3% | 5.6 | 5.8% | venice tree (i2, p7) |
| amsterdam | 1 | 11 | 9.1% | 4.3 | 7.7% | - |
| fukuoka | 0 | 11 | 0.0% | 4.8 | 7.2% | kushida shrine ginkgo tree (i2, p8) |
| bristol | 0 | 11 | 0.0% | 41.4 | 0.4% | bristol trees (i4, p68) |

- Plus 240 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, palermo, oahu, tokyo, new-york, brussels.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 9 people in 7 days, 4 of them got in afterwards.

## 2026-12-21 (previous UTC day)

**Today: 5 tree submissions and 3 feedback reports arrived yesterday (1057 submissions of every kind in all); 24 accounts were opened yesterday (2456 accounts in all).**

**North star: 567 people have uploaded a tree or photo of their own (+42 this week); 124 of them did it on more than one day (+17). 1134 of 5623 trees have a photograph of their own (+118 this week); 696 only a stock photo, 3793 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 51 | 111 |
| ... of which from search | every search engine | 17 | 17 |
| ... from Google | Google's recovery | 10 | 8 |
| ... from Bing | Bing | 1 | 1 |
| Website visitors who came back | people who stay | 31 | 40 |
| App downloads, iPhone (first-time) | people | 118 | 172 |
| App downloads, Android (new phones) | people | 394 | 598 |
| New accounts | people | 319 | 807 |
| Phones back within 30 days | people who stay | 2398 of 6318 | 3 of 16 |
| Trees saved to Want to go | intent | 83 | 129 |
| Trees collected | goal 1: stood at a tree | 124 | 138 |
| Readers' contributions | data: trees, photos, corrections | 181 | 181 |
| Worth-it votes | one tap, not a contribution | 38 | 50 |
| Shares (app and web) | word of mouth, since 10-30 | 113 | 165 |
| Visits from a shared link | what sharing brings | 32 | 23 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 616 | 12% | 46% of 13 | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |
| 14 Dec | 580 | ... | ... | ... | ... |

**Quality**: Web green, iOS red, Android green, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | green |
| Open bugs | green | orange: 1 open, 1 found by people | green |

**Plus question** (25 answers, 0 new; 12 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 11 |
| Seasonal alerts when trees are at their best | 11 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 4 |

**Fixed since 8 Dec: 5.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 21 Dec | Web | On an iPhone the sign-in sheet's Open in the app opened the first tree on the page (General Sherman from the home page) instead of the tr... | a person | yes |
| 20 Dec | iPhone | A reader asked for zoomable tree photographs: pinch to zoom exists in the full-screen photo viewer on both phones, but they did not find... | a person | yes |
| 20 Dec | Web | A tab open for over an hour asks a signed-in person to sign in, and signing out on one device signs the account out on all | a person | yes |
| 20 Dec | Android | Android: a busy server or a hotel's wifi page signs the phone out (any 4xx counted as a refusal) | a person | yes |
| 20 Dec | Web | The share button is invisible to anyone with an ad blocker that hides social buttons | a person | yes |

**New ambassadors yesterday: 2.** christine m. (Toronto); Ancient Cedar 0323 (Istanbul). Each got the mail and the badge automatically; 81 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (1; everything else handled and recorded, 187 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2894 | your call | Asks for a credit line on the Aston Oak naming the person who recorded it, with a year. The inventory record does name them as recorder, but its own photo is dated April 2007 and its first-recorded date reads 2021, and a sender's name on a page is his call. Page unchanged. |

Reader judge: 47 agent minutes yesterday, 343 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 18 | 14 | 12 | 8 | 12 | 14 | 11 | **89** |
| Google clicks | 33 | 6 | 1 | 5 | 2 | 1 | 4 | **52** |
| Bing clicks | 13 | 10 | 6 | 5 | 7 | 6 | – | **47** |
| iPhone downloads | 13 | 22 | 14 | 15 | 14 | 15 | – | **93** |
| Android first opens | 48 | 45 | 32 | 22 | 26 | 22 | 10 | **205** |
| New accounts | 62 | 65 | 50 | 37 | 36 | 45 | 24 | **319** |

*Using*

| | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 153 | 146 | 145 | 141 | 156 | 190 | 123 | **828** |
| Android app phones | 99 | 89 | 63 | 79 | 86 | 71 | 49 | **411** |
| Trees opened in the app | 521 | 532 | 575 | 369 | 548 | 580 | 399 | **3524** |
| Saves | 8 | 4 | 18 | 10 | 6 | 11 | 26 | **83** |
| Trees collected | 7 | 5 | 5 | 5 | 7 | 12 | 6 | **47** |

*Giving*

| | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 8 | 7 | 15 | 9 | 17 | 13 | 5 | **74** |
| Website photos | 0 | 0 | 0 | 2 | 0 | 0 | 3 | **5** |
| iPhone photos | 16 | 7 | 11 | 9 | 31 | 14 | 11 | **99** |
| Android photos | 4 | 4 | 8 | 5 | 10 | 11 | 2 | **44** |
| Tree notes | 5 | 1 | 6 | 10 | 14 | 9 | 6 | **51** |
| Photo likes | 1 | 9 | 18 | 0 | 3 | 31 | 5 | **67** |
| Ambassador asks | 0 | 0 | 0 | 1 | 0 | 0 | 0 | **1** |

*Telling us*

| | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | 12-21 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 0 | 0 | 0 | 1 | 0 | **1** |
| Correction on a tree | 0 | 0 | 0 | 0 | 1 | 1 | 1 | **3** |
| Pin moved | 1 | 1 | 2 | 0 | 0 | 0 | 0 | **4** |
| Report on a tree | 3 | 1 | 0 | 4 | 2 | 0 | 0 | **10** |
| Worth-it votes | 2 | 3 | 8 | 5 | 5 | 6 | 9 | **38** |
| App Store reviews | 0 | 0 | 0 | 0 | 1 | 0 | 0 | **1** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-21 | A | The Winnie the Pooh Oak | Ellesmere | Oak (Quercus sp.) | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-21)

- 12-21: the daily task "publish-held-trees-daily" can be switched off under Scheduled; new trees go straight into the app, so nothing waits for it.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-20 | B |  | ? | a reader's photograph, published | not live yet |
| 12-21 | A |  | ? | a reader's photograph, published | not live yet |
| 12-20 | C |  | ? | a reader's photograph, published | not live yet |
| 12-20 | D | The Eastern Hemlock of Old Kennett Meetinghouse | Chadds Ford | a reader's photograph, published | [live](https://ancienttrees.app/chadds-ford/eastern-hemlock-of-old-kennett-meetinghouse) |
| 12-20 | E |  | ? | a reader's photograph, published | not live yet |
| 12-20 | F | The Giant Sequoia of the Tiergarten | Berlin | a reader's photograph, published | [live](https://ancienttrees.app/berlin/giant-sequoia-of-the-tiergarten) |
| 12-20 | G |  | ? | a reader's photograph, published | not live yet |
| 12-20 | H |  | ? | a reader's photograph, published | not live yet |
| 12-20 | I | The White-Trunked Eucalyptus of the Retiro | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/white-trunked-eucalyptus-of-the-retiro) |
| 12-20 | I | The Ahuehuete of the Parterre | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/ahuehuete-of-the-parterre) |
| 12-20 | J | The English Oak of the Abbotsford Convent | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/english-oak-of-the-abbotsford-convent) |
| 12-20 | K | Children's Fig | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/childrens-fig) |
| 12-20 | L | The Marylebone Elm | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/marylebone-elm) |
| 12-20 | K | Black Booyong, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/black-booyong-royal-botanic-garden) |
| 12-20 | K | Strangler Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/strangler-fig-royal-botanic-garden) |
| 12-20 | F | The Plane Tree of Lichtensteinallee | Berlin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/berlin/plane-tree-of-lichtensteinallee) |
| 12-20 | K | Altissima Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/altissima-fig-royal-botanic-garden) |
| 12-20 | M | The Weeping Beech of Helfenberg Park | Dresden | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/dresden/weeping-beech-of-helfenberg-park) |
| 12-20 | K | Weeping Lilly Pilly, Palm Grove | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/weeping-lilly-pilly-palm-grove) |
| 12-20 | K | Black Booyong, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/black-booyong-royal-botanic-garden) |
| 12-20 | K | Strangler Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/strangler-fig-royal-botanic-garden) |
| 12-20 | K | Altissima Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/altissima-fig-royal-botanic-garden) |
| 12-20 | K | Children's Fig | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/childrens-fig) |
| 12-20 | N | The Dragon Tree of Sitio Litre | Tenerife | a reader's photograph, published | [live](https://ancienttrees.app/tenerife/dragon-tree-of-sitio-litre) |
| 12-20 | O | Bute Park Wellingtonia | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/bute-park-wellingtonia) |
| 12-20 | P | The Totteridge Yew | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/totteridge-yew) |
| 12-20 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-20 | O | Sunken Lawn Dawn Redwood, Bute Park | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/sunken-lawn-dawn-redwood-bute-park) |
| 12-20 | O | Coopers Field Turkey Oak, Bute Park | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/coopers-field-turkey-oak-bute-park) |
| 12-20 | R |  | ? | a reader's photograph, published | not live yet |
| 12-20 | S |  | ? | a reader's photograph, published | not live yet |
| 12-20 | T |  | ? | a reader's photograph, published | not live yet |
| 12-20 | U | Faculty Glade Buckeye | Oakland | a reader's photograph, published | [live](https://ancienttrees.app/oakland/faculty-glade-buckeye) |
| 12-20 | V | The Wedgwood Scarlet Oak | Seattle | a reader's photograph, published | [live](https://ancienttrees.app/seattle/wedgwood-scarlet-oak) |
| 12-20 | W |  | ? | a reader's photograph, published | not live yet |
| 12-20 | X |  | ? | a reader's photograph, published | not live yet |
| 12-21 | Y |  | ? | a reader's photograph, published | not live yet |
| 12-21 | Z |  | ? | a reader's photograph, published | not live yet |
| 12-21 | A1 |  | ? | a reader's photograph, published | not live yet |
| 12-21 | B1 | The Plane by the Mercat del Lleó | Girona | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/girona/plane-by-the-mercat-del-lleo) |
| 12-21 | C1 | King Oak | Tullamore | a reader's photograph, published | [live](https://ancienttrees.app/tullamore/king-oak) |
| 12-21 | D1 | Gija Jumulu | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/gija-jumulu) |
| 12-21 | E1 | The Ada Tree | Powelltown | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/powelltown/ada-tree) |
| 12-21 | F1 |  | ? | a reader's photograph, published | not live yet |
| 12-21 | A | The Winnie the Pooh Oak | Ellesmere | a reader's photograph, published | [live](https://ancienttrees.app/ellesmere/winnie-the-pooh-oak) |
| 12-21 | G1 | The Olive of Mouchão | Mouriscas | a reader's photograph, published | [live](https://ancienttrees.app/mouriscas/olive-of-mouchao) |
| 12-21 | G1 | The Whistler Cork Oak (Sobreiro Assobiador) | Aguas de Moura | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/aguas-de-moura/whistler-cork-oak-sobreiro-assobiador) |
| 12-21 | C |  | ? | a reader's photograph, published | not live yet |
| 12-21 | H1 |  | ? | a reader's photograph, published | not live yet |
| 12-21 | E1 | The Guildford Sugar Gum | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/guildford-sugar-gum) |
| 12-21 | E1 | The Old Auction Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/old-auction-tree) |
| 12-21 | A | ell_001 (The Winnie the Pooh Oak) | Ellesmere | a reader's correction changed the page | - |
- From 34 readers: reader K 9, reader A 3, reader E1 3, reader O 3, reader C 2, reader F 2, reader G1 2, reader I 2, reader A1 1, reader B 1, reader B1 1, reader C1 1, reader D 1, reader D1 1, reader E 1, reader F1 1, reader G 1, reader H 1, reader H1 1, reader J 1, reader L 1, reader M 1, reader N 1, reader P 1, reader Q 1, reader R 1, reader S 1, reader T 1, reader U 1, reader V 1, reader W 1, reader X 1, reader Y 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-21 | The Ada Tree | Powelltown | - | hold | - |
| 2026-12-21 | The Winnie the Pooh Oak | Ellesmere | - | reject | - |
| 2026-12-20 | The Plane Tree of Lichtensteinallee | Berlin | - | hold | - |
| 2026-12-20 | The Ahuehuete of the Parterre | Madrid | - | hold | - |
| 2026-12-20 | The Marylebone Elm | London | - | hold | - |
| 2026-12-20 | a tree we do not map | London | - | hold | - |
| 2026-12-19 | Black Booyong, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Altissima Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Children's Fig | Sydney | - | hold | - |
| 2026-12-19 | Strangler Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-18 | The Poacher's Oak | Derby, Derbyshire | - | reject | - |
| 2026-12-18 | The Ombu of the Essaouira Medina | Essaouira | - | reject | - |
| 2026-12-18 | a tree we do not map | London | - | hold | - |
| 2026-12-17 | A tree in Colchester | - | - | hold | - |
| 2026-12-17 | F0CCEC48-2603-4C0C-8B53-9B2C9A1E30CA | - | - | lead | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** kuala lumpur (3 times), new zealand (2 times), 80304, aix-l, bos, edinburgh, fairbanks, alaska, hawaii, ireland, lond, london, maui, new, norman, ok, richmond c, singa.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 1587 | 396 |
| unknown | 700 | 101 |
| map | 369 | 156 |
| my-trees | 136 | 34 |
| feed | 131 | 18 |
| profile | 76 | 8 |
| link | 33 | 22 |
| feed/person | 24 | 5 |
| map/treeMap | 21 | 6 |
| discover/collection | 20 | 6 |
| map/species | 18 | 4 |
| discover/visitors | 15 | 11 |

| Discover row | Taps | People |
|---|---:|---:|
| records | 21 | 11 |
| cities | 19 | 16 |
| visitors | 15 | 11 |
| trending | 15 | 9 |
| more-near-you | 10 | 5 |
| best | 6 | 5 |
| countries | 4 | 4 |
| islands | 2 | 2 |
| want | 1 | 1 |
| lists | 1 | 1 |
| species | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-12 | 4 | 39 | 10.3% | 32.2 |
| 12-13 | 6 | 32 | 18.8% | 16.6 |
| 12-14 | 7 | 644 | 1.1% | 7.6 |
| 12-15 | 33 | 700 | 4.7% | 7.5 |
| 12-16 | 6 | 189 | 3.2% | 7.8 |
| 12-17 | 1 | 29 | 3.4% | 20.1 |
| 12-18 | 5 | 41 | 12.2% | 16.2 |
| 12-19 | 2 | 52 | 3.8% | 25.5 |
| 12-20 | 1 | 39 | 2.6% | 26.9 |
| 12-21 *partial* | 4 | 12 | 33.3% | 11.8 |
| **window** | **69** | **1777** | **3.9%** | |
- Top queries (10d): ancient trees app (i48, p2); ancient trees (i83, p6); ancient trees map (i4, p3); ancient tree app (i5, p2); ancient trees near me (i8, p15)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-15 | 205 | 13 | 6.3% |
| 12-16 | 259 | 10 | 3.9% |
| 12-17 | 268 | 6 | 2.2% |
| 12-18 | 183 | 5 | 2.7% |
| 12-19 | 175 | 7 | 4.0% |
| 12-20 | 172 | 6 | 3.5% |
| 12-21 | - | - | 0.0% |
| **7 days** | **1262** | **47** | **3.7%** |
- Week before: 1633 impressions, 62 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-21T01:11 | 6.3 | 0 | 5 | 0 | - |
| 12-21T13:32 | 5.4 | 0 | 11 | 1 | - |
| 12-21T15:51 | 6.0 | 0 | 7 | 1 | - |
| 12-21T18:30 | 8.9 | 0 | 8 | 1 | Oswestry |
| 12-21T20:32 | 5.2 | 0 | 5 | 0 | - |
| 12-21T20:44 | 1.4 | 0 | 1 | 0 | - |
| **6 runs** | **33** | **0** | **37** | | |

- 6 of 6 produced no trees; 1 to 1 commands refused per run; last build that went live: 1h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Readers told their tree or photograph is live, after the deploy
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: the Sabina of El Hierro live (ehi_001), two Perth photos on their trees
- reader judge: fwo_006 note check closed, six new tree notes read
- reader judge: the Jim Warren Park hackberry live in Franklin, Tennessee (fwo_006)
- Run log: eighth attempt, shelf empty
- Run log: seventh attempt, shelf empty
- Run log: sixth attempt, shelf empty
- Run log: fifth attempt, shelf empty
- Run log: 20:33 run, shelf empty

Machine: 12 chain attempts yesterday, 12 got real work time (~119 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c25/i264); /app (c5/i46); /montreal (c3/i29); /munich (c3/i16); /seville (c3/i15)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - '2000 year old tree' (i3, p62)
    - 'alte bäume in der nähe' (i3, p6)
    - 'ancestral trees' (i2, p12)
    - 'abeto tree app' (i1, p9)
    - 'abhorrent tree near me' (i1, p9)
    - 'acient trees' (i1, p5)
    - 'alleged dogwood near me' (i1, p10)
    - 'alte bäume karte' (i1, p4)
    - and 2 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 346 | 31 | 88 | 0.25 | 2 |
| Not yet rich | 783 | 50 | 638 | 0.81 | 2 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 213 | 0.0% | 7.4 | 3.8% | duncan cedar (i197, p6) |
| fortingall | 0 | 179 | 0.0% | 11.5 | 2.0% | fortingall yew (i159, p9) |
| charleston | 0 | 159 | 0.0% | 8.9 | 3.1% | angel oak (i148, p7) |
| lisbon | 2 | 87 | 2.3% | 6.1 | 4.9% | treebis lisbup (i21, p7) |
| barcelona | 1 | 52 | 1.9% | 10.9 | 2.2% | barcelona trees (i4, p59) |
| paris | 2 | 38 | 5.3% | 13.3 | 1.5% | trees in paris (i2, p48) |
| malaga | 0 | 33 | 0.0% | 34.6 | 0.4% | árboles históricos de málaga (i12, p84) |
| tenerife | 1 | 30 | 3.3% | 29.0 | 0.4% | el drago milenario (i3, p11) |
| berlin | 0 | 30 | 0.0% | 9.5 | 2.8% | berlin tree (i2, p4) |
| montreal | 3 | 29 | 10.3% | 5.0 | 7.0% | - |
| munich | 5 | 29 | 17.2% | 5.1 | 6.8% | edigna (i8, p7) |
| copenhagen | 0 | 28 | 0.0% | 11.7 | 1.9% | where can you find trees (i4, p17) |
| london | 0 | 28 | 0.0% | 19.4 | 0.8% | great trees of london (i2, p98) |
| seville | 3 | 23 | 13.0% | 3.4 | 9.8% | - |
| kyoto | 2 | 19 | 10.5% | 4.7 | 7.3% | - |
| edinburgh | 0 | 15 | 0.0% | 6.9 | 4.1% | old tree near me (i1, p11) |
| venice | 1 | 13 | 7.7% | 11.9 | 1.8% | venice tree (i2, p7) |
| amsterdam | 1 | 13 | 7.7% | 13.4 | 1.5% | - |
| fukuoka | 0 | 11 | 0.0% | 4.8 | 7.2% | kushida shrine ginkgo tree (i2, p8) |
| bristol | 0 | 11 | 0.0% | 41.4 | 0.4% | bristol trees (i4, p68) |

- Plus 240 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, palermo, oahu, tokyo, new-york, brussels.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 10 people in 7 days, 4 of them got in afterwards.

## Weekly analysis 2026-12-21

Twenty-first weekly analysis. Reads 12-14 to 12-20 against 12-07 to 12-13, from the 12-20 daily entry. Google's 12-20 row is partial, Apple's last day is 12-19, Bing's 12-20 is empty. The digest's headline table runs a day offset from the day-by-day tables (its "week before" differs from last week's scorecard), so ratios below use the day-by-day numbers where both exist.

**Scorecard**

| Week | Google impr. | Google clicks | CTR | Bing impr. / clicks | Visitors (GA, new) | From Google | iPhone downloads | Android new phones | New accounts | Saves | Readers' contributions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 11-30 to 12-06 | 342 | 72 | 21% | 1,387 / 43 | 205 | 19 | 506 | 25 | 90 | 127 | 194 |
| 12-07 to 12-13 | 373 | 43 | 12% | 1,210 / 48 (5 days) | 127 | 15 | 172 | 598 | 807 | 130 | 180 |
| 12-14 to 12-20 | 1,677 | 55 | 3.3% | 1,335 / 48 | 63 | 12 | 103 (6 days) | 401 | 512 | 73 | 190 |

Per day (12-14 to 12-20), new accounts 217 / 62 / 65 / 50 / 37 / 36 / 45; Android first opens 206 / 48 / 45 / 32 / 22 / 26 / 22; saves 16 / 8 / 4 / 18 / 10 / 6 / 11; Google impressions 644 / 700 / 189 / 29 / 41 / 52 / 22. Totals ever: 2,432 accounts, 1,050 submissions of every kind, 565 people who uploaded a tree or photo (+47). Device split and per-visit ratios are not in the entries, so none is claimed. Ratios that can be read: saves per new account 0.14 (73 on 512; 0.16 the week before, 1.4 two weeks before); trees opened per app phone-day about 3 (4,336 on 1,468); tree_visited is 618 against 36,453 tree_opened ever (1.7%).

**Outreach yield** (data/mail-yield.json, mailbox read true, built 12-21; weeks keyed by the Monday of our first mail; week before last = 12-07)

| Group | Mailed, week of 12-07 | Answered of those | Mailed, total | Answered, total | Rate | Linked |
|---|---:|---:|---:|---:|---:|---:|
| archive | 0 | 0 | 27 | 7 | 26% | 0 |
| nature | 1 | 0 | 86 | 8 | 9% | 1 |
| guide | 1 | 0 | 48 | 2 | 4% | 1 |
| source | 0 | 0 | 64 | 9 | 14% | 0 |
| press | 58 | 1 | 382 | 18 | 5% | 0 |
| tourism | 0 | 0 | 20 | 6 | 30% | 0 |
| garden | 0 | 0 | 97 | 11 | 11% | 0 |
| society | 0 | 0 | 149 | 25 | 17% | 1 |
| council | 1 | 0 | 61 | 10 | 16% | 0 |
| other | 1,026 | 23 | 3,427 | 185 | 5% | 2 |

The week of 12-07 sent 1,087 and 24 answered so far (2.2%; the week of 11-16 reached 4% with 1,275 sent, so this one may still climb). The week of 12-14 sent 152 (press 93, other 57, guide 2) with 9 answers, too young to judge. Links stay at five in all, none new since 10-24 (eight weeks). Press: 382 mails, 18 answers, 0 links; the 93 of the week of 12-14 went out before the pause until 2027-01-05.

**What moved:**
1. Android launch tail, not search, still drives the numbers: new accounts fell from 217 on 12-14 to a steady 36 to 65 a day (7 to 19 before the launch), Android first opens from 206 to about 25. Saves per account stay at 0.14, so the wave bought phones, not saves.
2. Google impressions rose to 1,677 (373 before) but only on 12-14 to 12-16 (644 / 700 / 189 at position 7.6) and almost all brand: "ancient trees" (85 impressions, position 6, was 25 on 12-08) and "ancient trees app" (56, position 1). From 12-17 back to 22 to 52 a day, clicks 1 to 5. Clicks 55 against 43, CTR 3.3%. No tree or place query appears; 12 visitors from Google.
3. Readers kept sending, the one steady line: contributions 190 (194 before), 78 new trees, 89 iPhone and 54 Android photos, 47 tree notes, 4 new ambassadors in one day (79 in all). 1,125 of 5,617 trees have a photograph of their own (+116).
4. iPhone downloads 103 in six days against 172 (Italy 39 and the UK 29 of Apple's 127 over eight days; 99 of 127 from App Store search). New website visitors 63 against 127; Bing 1,335 impressions and 48 clicks against 1,676 and 64 in the digest's own comparison, with 278 more pages in its index (6,009).
5. Return: week-2 return of phones is 12 to 14% for the weeks of 11-09 to 11-30, but 30 to 46% for the phones that uploaded in their first three days (13 to 138 phones each). Quality: iOS orange (one open bug found by a person, the Perth count), Web and Android green.

**Suggestions, ranked:**
1. **[FOR HIDDE]** Revisit "collecting needs a photograph" (decided 2026-10-14). Evidence: tree_visited is 618 against 36,453 tree_opened ever, 138 collected in the week on about 2,300 returning phones, and reader feedback 2867 asked on 12-20 to mark trees visited without a photograph. Ticking off the ones I visit is the fourth verb of the north star. A softer tick (no photo, photo stays the upgrade) would test it; the number to read is collected per returning phone.
2. **[sessie]** Push first-session uploads. Uploaders return in week 2 at 30 to 46% against 12 to 14% for all phones, and only 13 to 138 phones per weekly cohort upload in their first three days (of 580 to 3,571). Any prompt that moves a first photo or tree is the cheapest retention lever the data shows; needs a screen-level proposal under the Convention check before building.
3. **[FOR HIDDE]** Point outreach at the groups that answer. "Other" is 3,427 mails for 185 answers (5%) and 2 links, and the week of 12-07's 1,087 mails stand at 2.2%; archive (26% of 27), tourism (30% of 20), society (17% of 149) and council (16% of 61) answer three to six times as often, and archive photographs are what puts a page in Google. With press paused until 01-05, spend the sourcing time on those four groups.
4. **[run]** Read the 12-14 Android cohort at day 7 now that the window has closed (PostHog): of the 512 new accounts of the week, how many opened on a second day, saved or sent a photo. It decides whether a wave 4 is worth the same mail, since 2,311 of 6,144 "phones back within 30 days" is a new base and cannot be compared with last week's 3 of 17.
5. **[run]** Search-term gaps from the 12-20 list: allerton, chalkwell, helsingborg, milano, purmerend, radebeul, stockport, dres. Check each against data/cities, leads and register scouting (the Netherlands, Sweden, Italy and the UK are focus countries); a place with a search and no page is a lead. Also three feedback rows wait on him with drafts (2845, 2846, 2867) and 5 readers' trees to inspect, all holds; answer readers first.

**Watch next week:** whether daily accounts hold at 35 to 65 and stay clear of the pre-launch 7 to 19; whether Google's "ancient trees" position 6 holds without the 12-14 to 12-16 spike; answers to the week of 12-14's 152 mails and the week of 12-07's climb past 2.2%; saves per account against 0.14.

## 2026-12-20 (previous UTC day)

**Today: 13 tree submissions and 4 feedback reports arrived yesterday (1050 submissions of every kind in all); 45 accounts were opened yesterday (2432 accounts in all).**

**North star: 565 people have uploaded a tree or photo of their own (+47 this week); 122 of them did it on more than one day (+18). 1125 of 5617 trees have a photograph of their own (+116 this week); 696 only a stock photo, 3796 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 63 | 106 |
| ... of which from search | every search engine | 19 | 15 |
| ... from Google | Google's recovery | 12 | 6 |
| ... from Bing | Bing | 1 | 1 |
| Website visitors who came back | people who stay | 36 | 34 |
| App downloads, iPhone (first-time) | people | 114 | 322 |
| App downloads, Android (new phones) | people | 823 | 148 |
| New accounts | people | 512 | 604 |
| Phones back within 30 days | people who stay | 2311 of 6144 | 3 of 17 |
| Trees saved to Want to go | intent | 73 | 138 |
| Trees collected | goal 1: stood at a tree | 138 | 120 |
| Readers' contributions | data: trees, photos, corrections | 190 | 194 |
| Worth-it votes | one tap, not a contribution | 40 | 42 |
| Shares (app and web) | word of mouth, since 10-30 | 136 | 144 |
| Visits from a shared link | what sharing brings | 28 | 21 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 616 | 12% | 46% of 13 | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |
| 14 Dec | 580 | ... | ... | ... | ... |

**Quality**: Web green, iOS orange, Android green, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Open bugs | green | orange: 1 open, 1 found by people | green |

**Plus question** (25 answers, 0 new; 12 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 11 |
| Seasonal alerts when trees are at their best | 11 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 4 |

**Fixed since 7 Dec: 5.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 20 Dec | iPhone | A reader asked for zoomable tree photographs: pinch to zoom exists in the full-screen photo viewer on both phones, but they did not find... | a person | yes |
| 20 Dec | Web | A tab open for over an hour asks a signed-in person to sign in, and signing out on one device signs the account out on all | a person | yes |
| 20 Dec | Android | Android: a busy server or a hotel's wifi page signs the phone out (any 4xx counted as a refusal) | a person | yes |
| 20 Dec | Web | The share button is invisible to anyone with an ad blocker that hides social buttons | a person | yes |
| 18 Dec | Web | A screenshot and a neighbour tree's photograph stood on the Elephant-Trunk Fig of Tilaran; 17 more photographs were on a wrong page | a person | yes |

**New ambassadors yesterday: 4.** Angela S. (Melbourne); Lara B. (Split); Eazy-E (Seoul); Joseph B. (London). Each got the mail and the badge automatically; 79 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (3; everything else handled and recorded, 182 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2845 | your call | Ambassador yes acted on: Seoul badge granted; their question about what the role lets them do has a draft answer in drafts/reply-reader-2845-2026-12-20.md |
| feedback 2846 | your call | Offers to measure a second oak near their London tree; nothing to place yet; draft answer in drafts/reply-reader-2846-2026-12-20.md |
| feedback 2867 | your call | Asks to mark trees visited without a photograph; collecting needs a photo since the 2026-10-14 decision, revisit is his; reply in drafts/reply-reader-2867-2026-12-20.md |

Reader judge: 89 agent minutes yesterday, 347 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 27 | 18 | 14 | 12 | 8 | 12 | 14 | **105** |
| Google clicks | 7 | 33 | 6 | 1 | 5 | 2 | 1 | **55** |
| Bing clicks | 7 | 13 | 10 | 6 | 5 | 7 | – | **48** |
| iPhone downloads | 25 | 13 | 22 | 14 | 15 | 14 | – | **103** |
| Android first opens | 206 | 48 | 45 | 32 | 22 | 26 | 22 | **401** |
| New accounts | 217 | 62 | 65 | 50 | 37 | 36 | 45 | **512** |

*Using*

| | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 160 | 153 | 146 | 145 | 141 | 155 | 190 | **869** |
| Android app phones | 273 | 99 | 89 | 63 | 79 | 86 | 71 | **599** |
| Trees opened in the app | 1211 | 521 | 532 | 575 | 369 | 548 | 580 | **4336** |
| Saves | 16 | 8 | 4 | 18 | 10 | 6 | 11 | **73** |
| Trees collected | 7 | 7 | 5 | 5 | 5 | 7 | 12 | **48** |

*Giving*

| | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 9 | 8 | 7 | 15 | 9 | 17 | 13 | **78** |
| Website photos | 0 | 0 | 0 | 0 | 1 | 0 | 0 | **1** |
| iPhone photos | 1 | 16 | 7 | 11 | 9 | 31 | 14 | **89** |
| Android photos | 12 | 4 | 4 | 8 | 5 | 10 | 11 | **54** |
| Tree notes | 4 | 5 | 1 | 6 | 9 | 14 | 8 | **47** |
| Photo likes | 13 | 1 | 9 | 18 | 0 | 3 | 31 | **75** |
| Ambassador asks | 1 | 0 | 0 | 0 | 1 | 0 | 0 | **2** |

*Telling us*

| | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | 12-20 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 1 | 0 | 0 | 0 | 0 | 0 | 1 | **2** |
| Correction on a tree | 0 | 0 | 0 | 0 | 0 | 1 | 1 | **2** |
| Pin moved | 0 | 1 | 1 | 2 | 0 | 0 | 0 | **4** |
| Report on a tree | 1 | 3 | 1 | 0 | 4 | 2 | 0 | **11** |
| Worth-it votes | 11 | 2 | 3 | 8 | 5 | 5 | 6 | **40** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 1 | 0 | **1** |
| Play Store reviews | 2 | 0 | 0 | 0 | 0 | 0 | 0 | **2** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect** (5 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-20 | A | The Veteran Oak Tree | - | Pedunculate Oak | 626 cm | hold | - |
| 2026-12-19 | B | King Oak | Tullamore | Pedunculate Oak (Quercus robur | - | hold | - |
| 2026-12-18 | C | The Aston Oak | Oswestry | - | 815 cm | hold | - |
| 2026-12-18 | D | The Coast Redwood of the Great Dell | Bath | Coast Redwood (Sequoia semperv | - | hold | - |
| 2026-12-17 | E | Un albero a Villa Rosa | - | - | - | hold | - |
- From 5 readers: reader A 1, reader B 1, reader C 1, reader D 1, reader E 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-20)

- 12-20: when the next app build is on your phone, open a tree and spread two fingers on its photograph** (release.py and android_release.py print this reminder).
- 12-20: yes or no to pinching the photograph on the tree's page (branch `claude/photo-pinch`).
- 12-20: two side-by-side photo questions in the digest (Madrid ahuehuete, Marylebone Elm).
- 12-20: the Mac's morning package (ochtendpakket, qa, pers) shows as missing at session start. This runner cannot run those tasks.
- 12-20: the morning package is missing from the Mac's night shift.
- 12-20: one photograph question in the digest, the Berlin Lichtensteinallee plane.
- 12-20: the oak question in the digest. Our current mel_028 main photograph probably needs replacing whatever the answer, since it does not show the tree.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-20 | F |  | ? | a reader's photograph, published | not live yet |
| 12-19 | G |  | ? | a reader's photograph, published | not live yet |
| 12-19 | G |  | ? | a reader's photograph, published | not live yet |
| 12-19 | H | The Eastern Hemlock of Old Kennett Meetinghouse | Chadds Ford | a reader's photograph, published | [live](https://ancienttrees.app/chadds-ford/eastern-hemlock-of-old-kennett-meetinghouse) |
| 12-19 | H | The Tulip Tree of Old Kennett Meetinghouse | Chadds Ford | a reader's photograph, published | [live](https://ancienttrees.app/chadds-ford/tulip-tree-of-old-kennett-meetinghouse) |
| 12-19 | I | The Meadow Walnut of Margaret Island | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/meadow-walnut-of-margaret-island) |
| 12-19 | I | The Philemon and Baucis Planes | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/philemon-and-baucis-planes) |
| 12-19 | I | The Many-Trunked Pagoda Tree of Margaret Island | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/many-trunked-pagoda-tree-of-margaret-island) |
| 12-19 | I | The Tree of Science | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/tree-of-science) |
| 12-19 | J |  | ? | a reader's photograph, published | not live yet |
| 12-19 | J | Grandmother, the second Roslin Glen Chestnut | Roslin | a reader's photograph, published | [live](https://ancienttrees.app/roslin/grandmother-the-second-roslin-glen-chestnut) |
| 12-19 | G | The Twisted Beech of Pfungstadt | Pfungstadt | a reader's photograph, published | [live](https://ancienttrees.app/pfungstadt/twisted-beech-of-pfungstadt) |
| 12-19 | K | The Beach Oak of Klippinge | Klippinge | a reader's photograph, published | [live](https://ancienttrees.app/klippinge/beach-oak-of-klippinge) |
| 12-19 | K | The Root Beech of Store Heddinge | Store Heddinge | a reader's photograph, published | [live](https://ancienttrees.app/store-heddinge/root-beech-of-store-heddinge) |
| 12-19 | H | The Eastern Hemlock of Old Kennett Meetinghouse | Chadds Ford | a reader's photograph, published | [live](https://ancienttrees.app/chadds-ford/eastern-hemlock-of-old-kennett-meetinghouse) |
| 12-19 | H | The Black Cherry of North Mill Road | Kennett Square | a reader's photograph, published | [live](https://ancienttrees.app/kennett-square/black-cherry-of-north-mill-road) |
| 12-19 | L | Altissima Fig, Royal Botanic Garden | Sydney | a reader's photograph, published | [live](https://ancienttrees.app/sydney/altissima-fig-royal-botanic-garden) |
| 12-19 | L | Black Booyong, Royal Botanic Garden | Sydney | a reader's photograph, published | [live](https://ancienttrees.app/sydney/black-booyong-royal-botanic-garden) |
| 12-19 | L | Weeping Lilly Pilly, Palm Grove | Sydney | a reader's photograph, published | [live](https://ancienttrees.app/sydney/weeping-lilly-pilly-palm-grove) |
| 12-19 | L | Altissima Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/altissima-fig-royal-botanic-garden) |
| 12-19 | L | Black Booyong, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/black-booyong-royal-botanic-garden) |
| 12-19 | L | Weeping Lilly Pilly, Palm Grove | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/weeping-lilly-pilly-palm-grove) |
| 12-19 | L | Black Booyong, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/black-booyong-royal-botanic-garden) |
| 12-19 | L | Children's Fig | Sydney | a reader's photograph, published | [live](https://ancienttrees.app/sydney/childrens-fig) |
| 12-19 | L | Strangler Fig, Royal Botanic Garden | Sydney | a reader's photograph, published | [live](https://ancienttrees.app/sydney/strangler-fig-royal-botanic-garden) |
| 12-19 | L | Children's Fig | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/childrens-fig) |
| 12-19 | L | Strangler Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/strangler-fig-royal-botanic-garden) |
| 12-19 | M | The Plane of Viale Jonio | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/plane-of-viale-jonio) |
| 12-19 | H | The Yellow Buckeye of Old Kennett Meetinghouse | Chadds Ford | a reader's photograph, published | [live](https://ancienttrees.app/chadds-ford/yellow-buckeye-of-old-kennett-meetinghouse) |
| 12-19 | M |  | ? | a reader's photograph, published | not live yet |
| 12-19 | N | The Plane of Westbury Garden | Bradford on Avon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bradford-on-avon/plane-of-westbury-garden) |
| 12-20 | O |  | ? | a reader's photograph, published | not live yet |
| 12-20 | H | The Eastern Hemlock of Old Kennett Meetinghouse | Chadds Ford | a reader's photograph, published | [live](https://ancienttrees.app/chadds-ford/eastern-hemlock-of-old-kennett-meetinghouse) |
| 12-20 | P |  | ? | a reader's photograph, published | not live yet |
| 12-20 | Q | The Giant Sequoia of the Tiergarten | Berlin | a reader's photograph, published | [live](https://ancienttrees.app/berlin/giant-sequoia-of-the-tiergarten) |
| 12-20 | R |  | ? | a reader's photograph, published | not live yet |
| 12-20 | S |  | ? | a reader's photograph, published | not live yet |
| 12-20 | T | The White-Trunked Eucalyptus of the Retiro | Madrid | a reader's photograph, published | [live](https://ancienttrees.app/madrid/white-trunked-eucalyptus-of-the-retiro) |
| 12-20 | T | The Ahuehuete of the Parterre | Madrid | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/madrid/ahuehuete-of-the-parterre) |
| 12-20 | U | The English Oak of the Abbotsford Convent | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/english-oak-of-the-abbotsford-convent) |
| 12-20 | L | Children's Fig | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/childrens-fig) |
| 12-20 | V | The Marylebone Elm | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/marylebone-elm) |
| 12-20 | L | Black Booyong, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/black-booyong-royal-botanic-garden) |
| 12-20 | L | Strangler Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/strangler-fig-royal-botanic-garden) |
| 12-20 | Q | The Plane Tree of Lichtensteinallee | Berlin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/berlin/plane-tree-of-lichtensteinallee) |
| 12-20 | L | Altissima Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/altissima-fig-royal-botanic-garden) |
| 12-20 | W | The Weeping Beech of Helfenberg Park | Dresden | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/dresden/weeping-beech-of-helfenberg-park) |
| 12-20 | L | Weeping Lilly Pilly, Palm Grove | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/weeping-lilly-pilly-palm-grove) |
| 12-20 | L | Black Booyong, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/black-booyong-royal-botanic-garden) |
| 12-20 | L | Strangler Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/strangler-fig-royal-botanic-garden) |
| 12-20 | L | Altissima Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/altissima-fig-royal-botanic-garden) |
| 12-20 | L | Children's Fig | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/childrens-fig) |
| 12-20 | X | The Dragon Tree of Sitio Litre | Tenerife | a reader's photograph, published | [live](https://ancienttrees.app/tenerife/dragon-tree-of-sitio-litre) |
| 12-20 | Y | Bute Park Wellingtonia | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/bute-park-wellingtonia) |
| 12-20 | Z | The Totteridge Yew | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/totteridge-yew) |
| 12-20 | A1 |  | ? | a reader's photograph, published | not live yet |
| 12-20 | Y | Sunken Lawn Dawn Redwood, Bute Park | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/sunken-lawn-dawn-redwood-bute-park) |
| 12-20 | Y | Coopers Field Turkey Oak, Bute Park | Cardiff | a reader's photograph, published | [live](https://ancienttrees.app/cardiff/coopers-field-turkey-oak-bute-park) |
| 12-20 | B1 |  | ? | a reader's photograph, published | not live yet |
| 12-20 | C1 |  | ? | a reader's photograph, published | not live yet |
| 12-20 | D1 |  | ? | a reader's photograph, published | not live yet |
| 12-20 | E1 | Faculty Glade Buckeye | Oakland | a reader's photograph, published | [live](https://ancienttrees.app/oakland/faculty-glade-buckeye) |
| 12-20 | F1 | The Wedgwood Scarlet Oak | Seattle | a reader's photograph, published | [live](https://ancienttrees.app/seattle/wedgwood-scarlet-oak) |
| 12-20 | G1 |  | ? | a reader's photograph, published | not live yet |
| 12-20 | H1 |  | ? | a reader's photograph, published | not live yet |
| 12-21 | I1 |  | ? | a reader's photograph, published | not live yet |
| 12-19 | K | cop_064 (The Pair at the Edge of the Wood) | Copenhagen | a reader's correction changed the page | - |
| 12-19 | J1 | wtf_001 (The People's Park Fennessii Oak) | Waterford | a reader's feedback changed the page | - |
- From 31 readers: reader L 20, reader H 6, reader I 4, reader G 3, reader K 3, reader Y 3, reader J 2, reader M 2, reader Q 2, reader T 2, reader A1 1, reader B1 1, reader C1 1, reader D1 1, reader E1 1, reader F 1, reader F1 1, reader G1 1, reader H1 1, reader I1 1, reader J1 1, reader N 1, reader O 1, reader P 1, reader R 1, reader S 1, reader U 1, reader V 1, reader W 1, reader X 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-20 | The English Oak of the Abbotsford Conv | Melbourne | - | hold | - |
| 2026-12-20 | The Plane Tree of Lichtensteinallee | Berlin | - | hold | - |
| 2026-12-20 | The Ahuehuete of the Parterre | Madrid | - | hold | - |
| 2026-12-20 | The Marylebone Elm | London | - | hold | - |
| 2026-12-20 | a tree we do not map | London | - | hold | - |
| 2026-12-19 | The Weeping Beech of Helfenberg Park | Dresden | - | hold | - |
| 2026-12-19 | Black Booyong, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Black Booyong, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Weeping Lilly Pilly, Palm Grove | Sydney | - | hold | - |
| 2026-12-19 | Altissima Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Altissima Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Children's Fig | Sydney | - | hold | - |
| 2026-12-19 | Children's Fig | Sydney | - | hold | - |
| 2026-12-19 | Strangler Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Strangler Fig, Royal Botanic Garden | Sydney | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** aller, allerton, chalkwell, dres, helsingborg, milano, purmerend, radebeul, stockport, west kir, wirr.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 2282 | 525 |
| unknown | 706 | 111 |
| map | 455 | 181 |
| my-trees | 148 | 45 |
| feed | 143 | 25 |
| profile | 73 | 7 |
| feed/person | 31 | 7 |
| map/treeMap | 29 | 10 |
| link | 26 | 17 |
| map/species | 24 | 6 |
| discover/collection | 21 | 7 |
| discover/trending | 17 | 12 |

| Discover row | Taps | People |
|---|---:|---:|
| cities | 28 | 22 |
| records | 25 | 14 |
| trending | 18 | 12 |
| visitors | 16 | 12 |
| more-near-you | 15 | 7 |
| best | 6 | 5 |
| species | 4 | 3 |
| countries | 4 | 4 |
| islands | 2 | 2 |
| want | 1 | 1 |
| lists | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-11 | 7 | 52 | 13.5% | 38.4 |
| 12-12 | 4 | 39 | 10.3% | 32.2 |
| 12-13 | 6 | 32 | 18.8% | 16.6 |
| 12-14 | 7 | 644 | 1.1% | 7.6 |
| 12-15 | 33 | 700 | 4.7% | 7.5 |
| 12-16 | 6 | 189 | 3.2% | 7.8 |
| 12-17 | 1 | 29 | 3.4% | 20.1 |
| 12-18 | 5 | 41 | 12.2% | 16.2 |
| 12-19 | 2 | 52 | 3.8% | 25.5 |
| 12-20 *partial* | 1 | 22 | 4.5% | 18.5 |
| **window** | **72** | **1800** | **4.0%** | |
- Top queries (10d): ancient trees app (i56, p1); ancient trees (i85, p6); ancient trees map (i4, p3); ancient tree app (i5, p2); ancient trees near me (i8, p15)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-14 | 245 | 7 | 2.9% |
| 12-15 | 205 | 13 | 6.3% |
| 12-16 | 259 | 10 | 3.9% |
| 12-17 | 268 | 6 | 2.2% |
| 12-18 | 183 | 5 | 2.7% |
| 12-19 | 175 | 7 | 4.0% |
| 12-20 | - | - | 0.0% |
| **7 days** | **1335** | **48** | **3.6%** |
- Week before: 1676 impressions, 64 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

**Monday: the slow tables.** They rarely change a day's decision, so they come once a week.

**Website actions, ever** (the events table begins 2026-08-01, when the funnel was repaired; a zero has never fired at all)

| Action | Ever |
|---|---:|
| signin-open | 303 |
| search-bar | 89 |
| app-cta | 55 |
| search-home | 52 |
| search-explore | 46 |
| share_tapped | 45 |
| share_arrived | 27 |
| search-bar-m | 22 |
| home-visitors | 20 |
| feed-grid | 19 |
| signin-oauth | 15 |
| signin-link-sent | 14 |
| signin-done | 13 |
| signin-code | 13 |
| plus-open | 13 |
| app-open | 9 |
| home-fav | 6 |
| signout | 5 |
| save | 5 |
| search-none-bar | 5 |
| directions | 4 |
| empty-place-add | 4 |
| home-dir-tree | 4 |
| home-country | 3 |
| home-oldest | 2 |
| search-empty-home | 2 |
| suggestion-submit | 2 |
| app-page-badge | 1 |
| home-dir-city | 1 |
| search-none-bar-m | 1 |
| waitlist-submit | 0 |
| worthit-not worth it | 0 |
| worthit-worth it | 0 |
| **all** | **800** |

**App events, ever** (measured since 2026-08-30)

| What | Ever |
|---|---:|
| app_open | 22491 |
| tab | 12705 |
| tree_opened | 36453 |
| directions | 907 |
| tree_saved | 1544 |
| tree_visited | 618 |
| sighting_recorded | 1514 |
| sync_skipped | 0 |
| sync_failed | 14 |
| pin_tapped | 19499 |
| location | 10655 |
| map_moved | 3971 |
| app_exit_counts | 2892 |
| signin_step | 2496 |
| signin_shown | 1370 |
| signin_done | 1059 |
| share_tapped | 677 |
| app_exit_abnormal | 529 |
| discover_tap | 353 |
| $rageclick | 255 |
| plus-open | 208 |
| feed_filter | 170 |
| pin_dropped | 144 |
| feed_layout | 72 |
| $exception | 52 |
| tree_next | 26 |
| plus-answer | 18 |
| signin_apple_error | 14 |
| plus-tellme | 9 |
| tap_unanswered | 4 |
| app_crash_note | 1 |
| app_hang | 1 |
| **all** | **120721** |

**What readers told us** (7 days, structure only; the words stay in the database)

| Day | Tree | What | Note | From | Outcome |
|---|---|---|---|---|---|
| 12-14 | 10DEA691-432D-4AFF-A748-0EB2AB9CA6 | tree sent in | - | 8dc5 | - |
| 12-14 | Perth | ambassador request | - | dc21 | - |
| 12-14 | 856CE973-8C9E-4056-8094-2A11727E16 | tree sent in | 277 chars, read it in the database | dc21 | - |
| 12-14 | 856CE973-8C9E-4056-8094-2A11727E16 | Thank you Hidde! Happy to help out | - | dc21 | - |
| 12-14 | 38E8AC42-E8DA-4134-9067-3A95057C6C | Hi

Yes we took the picture as we  | 469 chars | b323 | - |
| 12-14 | - | [image | 1165 chars | no acct | - |
| 12-14 | FE53F8A1-148A-4122-82B6-39E2C363AF | tree sent in | 215 chars, read it in the database | d8d5 | - |
| 12-14 | 9DDF2500-B66A-438D-896C-4620715909 | tree sent in | 24 chars, read it in the database | e388 | - |
| 12-14 | lar_001 (The Dikke Boom of Verwold | report | 57 chars | 0d50 | changed |
| 12-14 | 709D2A35-DBBA-4FF4-80A5-3825BA964F | tree sent in | 17 chars, read it in the database | 4953 | - |
| 12-14 | DEE63F4B-2D09-449E-8A3D-51DD1F6074 | tree sent in | - | 4953 | - |
| 12-14 | 7F2E1555-BD1C-427F-BD62-F935E0F268 | tree sent in | - | 8073 | - |
| 12-14 | 558E282E-5538-4C42-A027-913B6A0452 | Hey Hidde!

Ik liep door de Kennem | 50 chars | cbb8 | - |
| 12-14 | 89AC2A68-4ED9-4903-AB68-403F1E3FBB | tree sent in | 52 chars, read it in the database | 7bc7 | open_question |
| 12-14 | CDDDB1A4-5B52-4A77-8B61-102476F149 | tree sent in | - | 7bc7 | open_question |
| 12-14 | 558E282E-5538-4C42-A027-913B6A0452 | Hahah nice, nu de customer service | 52 chars | cbb8 | - |
| 12-14 | - | [image | 1035 chars | no acct | - |
| 12-14 | - | glad this is on android now. Still | - | 1936 | - |
| 12-15 | BCADAAC4-9B17-41EF-85AB-E0758C97CA | tree sent in | 147 chars, read it in the database | a96c | - |
| 12-15 | 856CE973-8C9E-4056-8094-2A11727E16 | Hi Hidde,

There isn't a lot of ap | 13 chars | dc21 | - |
| 12-15 | BCADAAC4-9B17-41EF-85AB-E0758C97CA | I will be happy to be an ambassado | - | a96c | - |
| 12-15 | 2BD2A1E2-AA49-4289-94B4-8B8ADA43C0 | tree sent in | 242 chars, read it in the database | 7d7a | - |
| 12-15 | AEC926D6-1B2F-4E76-9D35-D3E0093203 | tree sent in | - | 694d | - |
| 12-15 | 8B25E1E6-C954-4B86-B5D8-10FA84D67E | tree sent in | - | e388 | - |
| 12-15 | lon_048 (The Ashcombe Sweet Chestn | report | 79 chars | c936 | holds |
| 12-15 | A039E7C5-9E41-494E-80C0-34A237F0FA | tree sent in | 278 chars, read it in the database | 1a7c | - |
| 12-15 | 6D17334B-380D-44CE-A518-1EE44A4F8C | tree sent in | - | ed21 | - |
| 12-15 | 30DDDE6F-3814-4FB6-838B-EA1664B7E6 | tree sent in | 317 chars, read it in the database | a96c | - |
| 12-15 | 30DDDE6F-3814-4FB6-838B-EA1664B7E6 | Three things about the Wise Old Oa | 1046 chars | a96c | - |
| 12-15 | undefined (undefined) | correction sent in | 90 chars, read it in the database | 44d2 | changed |
| 12-15 | 793C38F4-EDA7-40B5-9CEC-14C659A6ED | tree sent in | - | 70a6 | - |
| 12-15 | fwo_001 (The Wise Old Oak) | report | 130 chars | a96c | holds |
| 12-15 | mcm_001 (The Great Oak of McMinnvi | report | something else | a96c | holds |
| 12-16 | 30DDDE6F-3814-4FB6-838B-EA1664B7E6 | I added a couple winter photos of  | - | a96c | - |
| 12-16 | 3BD8959A-5EC2-40EC-B6C1-C71FC977F6 | tree sent in | - | dfd7 | - |
| 12-16 | 38842A56-90A7-4CFA-AB0F-F14EE23400 | tree sent in | 257 chars, read it in the database | a96c | - |
| 12-16 | - | Hi,

I’m sorry, I didn’t make a ch | - | 44d2 | - |
| 12-16 | 00E9F047-D288-4B3B-AFA2-464FF77CE2 | tree sent in | - | 875b | - |
| 12-16 | lon_048 (The Ashcombe Sweet Chestn | report | 158 chars | c936 | holds |
| 12-16 | 753B3D32-EE75-48A2-BE4B-C9AFB66EF3 | tree sent in | - | d7e9 | - |
| 12-16 | 38842A56-90A7-4CFA-AB0F-F14EE23400 | Hi Hidde-

Yes, the location of Th | - | a96c | - |
| 12-16 | 025D5B96-661A-498C-A6B3-6B1033B386 | tree sent in | - | 4c3e | open_question |
| 12-16 | 76E80F98-75F5-41E4-8580-C33B871F7E | tree sent in | 44 chars, read it in the database | 95de | - |
| 12-16 | 30F38B50-F078-416C-8C98-51337C5AA3 | tree sent in | - | 95de | - |
| 12-16 | 025D5B96-661A-498C-A6B3-6B1033B386 | Dear Ancient Trees Team,

Yes I to | 408 chars | 4c3e | - |
| 12-16 | The Giant Sequoia of Laurenspark | correction sent in | 90 chars, read it in the database | fa58 | changed |
| 12-17 | 3A1EBB25-D7FE-47F3-A20C-3AE4D8192D | tree sent in | 394 chars, read it in the database | 4a6e | - |
| 12-17 | 51102178-F6E3-4597-A32A-B6DE7F8E52 | tree sent in | - | 4a6e | - |
| 12-17 | The Wilhelmina Chestnut of Noorder | correction sent in | 90 chars, read it in the database | b5a8 | changed |
| 12-17 | F0CCEC48-2603-4C0C-8B53-9B2C9A1E30 | tree sent in | - | 03fa | - |
| 12-17 | E3CBACB7-0754-4B25-BAE3-9DD6198C4A | tree sent in | 47 chars, read it in the database | 9308 | - |
| 12-17 | 0452B057-4B38-4CE6-BC6E-47E500DCA9 | tree sent in | 168 chars, read it in the database | 2f5e | - |
| 12-17 | FB90E913-2733-4718-9AEE-BDFFEE07A8 | tree sent in | - | 4c3e | - |
| 12-17 | 5B6754CA-9057-4BF2-B452-73BAAA0AD3 | tree sent in | 80 chars, read it in the database | ae90 | - |
| 12-17 | DED9C0DA-D5FB-4443-8BB3-AADD94BCC1 | tree sent in | - | ae90 | - |
| 12-17 | 8C104BC4-377A-4587-9C55-B717483D38 | tree sent in | - | 4c3e | - |
| 12-17 | 0CAFEB59-46EF-4DB8-892E-5B62E66142 | tree sent in | - | 4c3e | - |
| 12-17 | 0941CA76-14BB-43D8-AC20-889DCCB1E0 | tree sent in | 79 chars, read it in the database | 9591 | - |
| 12-17 | F6FDBC07-A0B7-43A5-954A-851466681F | tree sent in | 102 chars, read it in the database | a96c | - |
| 12-17 | - | Hi,
I’m not in Rome now, maybe I’l | 52 chars | 7858 | - |
| 12-17 | 2132712C-86AA-4E73-AC12-62AD743A97 | tree sent in | 490 chars, read it in the database | dd59 | - |
| 12-17 | 7FC7E60E-94F6-4111-9281-8F3929D8DA | tree sent in | - | 0411 | - |
| 12-17 | A tree in Tauranga | correction sent in | 89 chars, read it in the database | 23b6 | holds |
| 12-17 | 4BA5F6FF-00B2-4FF8-B1BE-64C55E8800 | tree sent in | 320 chars, read it in the database | 23b6 | - |
| 12-18 | A037B3E9-0095-40B2-A911-F5BB959835 | tree sent in | 103 chars, read it in the database | 4e94 | - |
| 12-18 | 52375A92-7ED5-4EB9-B103-813363AD13 | tree sent in | 186 chars, read it in the database | 3471 | - |
| 12-18 | Overton-on-Dee | ambassador request | - | d017 | - |
| 12-18 | 1B48C28B-A570-4689-B4B9-5B7613E23C | tree sent in | 34 chars, read it in the database | b490 | - |
| 12-18 | Winnie the Pooh Oak 'Haycorns to A | tree sent in | 473 chars, read it in the database | d017 | - |
| 12-18 | 9A88B1D3-724D-43F0-8DF0-5873CF98D6 | tree sent in | - | 5f64 | - |
| 12-18 | The Aston Oak | tree sent in | 284 chars, read it in the database | d017 | open_question |
| 12-18 | 6AD89BD4-E49B-4A14-8046-5D9239A080 | tree sent in | 200 chars, read it in the database | a96c | - |
| 12-18 | B355499C-8F12-4E97-A6C5-A698FE96B4 | tree sent in | 72 chars, read it in the database | 415b | - |
| 12-18 | 51BC0FB6-9A1C-47AF-97D9-69E434AC12 | tree sent in | 212 chars, read it in the database | bf5d | - |
| 12-18 | fwo_005 (The Ruth Witness Tree) | report | something else | a96c | holds |
| 12-18 | fwo_005 (The Ruth Witness Tree) | report | something else | a96c | holds |
| 12-18 | DF10CD8A-F0F4-4911-A37F-B5B4E85B74 | Yes, I took it.
Sent from my iPad | - | 65f1 | - |
| 12-18 | 51BC0FB6-9A1C-47AF-97D9-69E434AC12 | I'm actually an arboricultural tre | - | bf5d | - |
| 12-18 | fwo_005 (The Ruth Witness Tree) | report | something else | a96c | holds |
| 12-18 | fwo_005 (The Ruth Witness Tree) | report | something else | a96c | holds |
| 12-19 | A069351F-FE5C-40FA-9B6A-EFAB20714B | On it!
 I live very close to Royal | 97 chars | 750e | - |
| 12-19 | The Aston Oak | Hi Hidde, yes, it can be viewed of | - | d017 | - |
| 12-19 | 5D7C084E-0D59-4C25-9E03-3EA433D1EB | tree sent in | - | 9e4f | - |
| 12-19 | A286BADD-3444-473A-BDF8-4F2353CD0D | tree sent in | - | 9e4f | - |
| 12-19 | 0C0BCD97-24E6-4985-91EF-54CFA84FF2 | tree sent in | 210 chars, read it in the database | 3471 | - |
| 12-19 | 3EF31B25-455C-4054-A0D1-789D86A42D | tree sent in | 120 chars, read it in the database | 3471 | - |
| 12-19 | A7AA2BB4-ABC7-4650-814F-E8FB25C080 | tree sent in | 92 chars, read it in the database | 1516 | - |
| 12-19 | 3FFA2344-7A0D-4F35-95E6-10EA5F6492 | tree sent in | 725 chars, read it in the database | 1516 | - |
| 12-19 | E3A8490F-A98D-4057-8FC9-337D12C013 | tree sent in | 62 chars, read it in the database | 1516 | - |
| 12-19 | F009E42B-6A8C-4FC1-8A0C-919F565FF7 | tree sent in | 76 chars, read it in the database | 1516 | - |
| 12-19 | 2FF7A641-C054-467C-8C04-7ED68B45AA | tree sent in | 214 chars, read it in the database | 4580 | - |
| 12-19 | A26B8B97-6AD4-4B4B-8220-AB430E5461 | tree sent in | 208 chars, read it in the database | 4580 | - |
| 12-19 | cop_064 (The Pair at the Edge of t | correction sent in | 73 chars, read it in the database | 8073 | changed |
| 12-19 | 5165818A-99C9-43D2-B0D8-B16D139BBA | tree sent in | - | 9e4f | - |
| 12-19 | 0F1BD32D-A74F-4E5F-A048-4AC0AF4416 | tree sent in | 41 chars, read it in the database | 8073 | - |
| 12-19 | A25305BA-D0CD-4A81-A418-08A4882525 | tree sent in | 104 chars, read it in the database | 8073 | - |
| 12-19 | B572D473-0757-4AA2-B0BF-1A25C90453 | tree sent in | 158 chars, read it in the database | 3471 | - |
| 12-19 | fwo_005 (The Ruth Witness Tree) | report | something else | a96c | holds |
| 12-19 | AC51B6B1-B959-49FE-A4D7-601AF06B62 | tree sent in | 173 chars, read it in the database | 3471 | - |
| 12-19 | wtf_001 (The People's Park Fenness | report | wrong location | 4a9b | changed |
| 12-19 | 1FDC06A1-0C7C-41DF-A550-D078B3470A | tree sent in | 149 chars, read it in the database | 3471 | - |
| 12-19 | 616123F3-8331-4417-B689-F742FF99A0 | tree sent in | - | e1d0 | - |
| 12-20 | 68968C05-1418-4111-9C9B-55146D5EA9 | tree sent in | 124 chars, read it in the database | a96c | - |
| 12-20 | C4B9BDCA-7783-42B6-8F13-0BC3448A44 | tree sent in | 135 chars, read it in the database | 3471 | - |
| 12-20 | 7D81EC3F-7B0F-4ACC-902F-5DED18E041 | tree sent in | 59 chars, read it in the database | 886d | - |
| 12-20 | B9C62447-571E-4963-987E-54A6569653 | tree sent in | 66 chars, read it in the database | b5a8 | - |
| 12-20 | 79EAE424-CBC5-453D-B5CA-E174AA942E | tree sent in | - | 9c42 | - |
| 12-20 | 3B74D608-55A3-4A11-AF20-CB62CCB359 | tree sent in | 161 chars, read it in the database | 4a39 | - |
| 12-20 | 7D81EC3F-7B0F-4ACC-902F-5DED18E041 | Hello,

The tree’s story came up g | - | 886d | - |
| 12-20 | 51BC0FB6-9A1C-47AF-97D9-69E434AC12 | There's actually another huge oak  | - | bf5d | - |
| 12-20 | 729869AF-AECB-4EB1-8D34-423FB34676 | tree sent in | - | 4953 | - |
| 12-20 | A6061F31-06E1-4231-BDF5-573837D20E | tree sent in | 305 chars, read it in the database | bf5d | - |
| 12-20 | CE63498B-4894-4669-A66C-8BD72101E3 | tree sent in | - | 37ed | - |
| 12-20 | 351A18B7-1E10-4EAC-8B63-BBE2549AE9 | tree sent in | 36 chars, read it in the database | eab7 | - |
| 12-20 | The Woodland Oak of Barnes Common | correction sent in | 125 chars, read it in the database | bf5d | holds |
| 12-20 | 52CEBC79-9956-4AD7-A4D4-385E546E77 | tree sent in | - | 95de | - |
| 12-20 | - | I can’t find a way to mark trees t | - | 7cd5 | - |
| 12-20 | 27E529B6-7E49-4FD7-853E-6ACC23A947 | Hi,

Yes I was the photographer.
[ | 144 chars | 1b04 | - |
| 12-20 | E3785B1A-6B6E-4EC0-8578-387B315459 | tree sent in | - | d336 | - |
| 12-20 | AF296952-CFD2-4DC4-91DA-C52DD7CD51 | tree sent in | 239 chars, read it in the database | 8a7a | open_question |
| 12-21 | DB747E84-CDA5-49A6-B109-0212AC2948 | tree sent in | 249 chars, read it in the database | 2f5e | - |

- 2 arrived signed out, so they cannot be told apart.
- 119 rows from 59 accounts.

**App Store downloads** (Apple's own count, not PostHog)

| Day | Downloads |
|---|---:|
| 2026-12-12 | 13 |
| 2026-12-13 | 11 |
| 2026-12-14 | 25 |
| 2026-12-15 | 13 |
| 2026-12-16 | 22 |
| 2026-12-17 | 14 |
| 2026-12-18 | 15 |
| 2026-12-19 | 14 |
| **8 days** | **127** |
- First-time downloads only, which is what App Store Connect's Trends screen counts; redownloads and updates are not in this table.

**Where the downloads came from** (7 days, Apple's attribution)

| Came from | Via | Downloads |
|---|---|---:|
| App Store search | - | 99 |
| Web referrer | - | 18 |
| App referrer | - | 10 |
| **window** | | **127** |
- Countries: IT (39); GB (29); US (21); AU (11); NL (7); CA (4)
- Apple's own source split, first-time downloads only. "Web referrer" with our own domain is the site's app page; "App Store search" is somebody who typed into the store. "Unavailable" is Apple's word for a source it could not attribute.

**Bing's index** (pages crawled and in index, Bing Webmaster Tools)

| Day | Pages crawled | Pages in index |
|---|---:|---:|
| 12-14 | 439 | 5783 |
| 12-15 | 393 | 5813 |
| 12-16 | 371 | 5854 |
| 12-17 | 455 | 5889 |
| 12-18 | 398 | 5946 |
| 12-19 | 525 | 5964 |
| 12-20 | 491 | 6009 |
- In index the week before: 5731.

**Who they are** (full cut, Mondays)
Audience, 28 days of search (669 clicks, 3331 impressions):
- Countries: ita c472/i750; gbr c31/i283; usa c23/i382; nld c20/i121; deu c17/i100
- Devices: MOBILE c569/i1918; DESKTOP c99/i1385; TABLET c1/i28
- Landing pages: / c608/i1355; /app c6/i67; /montreal c4/i53; /munich c4/i20; /glasgow c3/i4
- Search language (top 100 named queries, crude match, most clicks are in queries Google withholds): English 54q c530/i1057; unclassified 42q c10/i414; German 2q c0/i4; Spanish 1q c0/i2; French 1q c0/i2

**Google Analytics** (last 7 days, visitors who accepted cookies)

| Day | People | New | Returning | Visits | Pageviews | Engaged visits |
|---|---:|---:|---:|---:|---:|---:|
| 12-14 | 27 | 19 | 8 | 50 | 113 | 22 |
| 12-15 | 18 | 9 | 9 | 48 | 179 | 16 |
| 12-16 | 14 | 8 | 6 | 35 | 76 | 15 |
| 12-17 | 12 | 8 | 4 | 19 | 44 | 10 |
| 12-18 | 8 | 4 | 4 | 20 | 36 | 10 |
| 12-19 | 12 | 7 | 5 | 23 | 48 | 11 |
| 12-20 | 14 | 8 | 6 | 27 | 62 | 14 |
| **window** | | **63** | | **222** | **558** | **98** |
- People per day are not summed: one person on two days is one person, and GA counts them once per day.
- Coming back (28 days): 181 returning against 701 new, 21% of the people GA saw.

| Page | Pageviews | People |
|---|---:|---:|
| / | 136 | 35 |
| /explore | 96 | 42 |
| /profile | 29 | 1 |
| /feed | 26 | 4 |
| /gdansk/three-trunked-katsura-of-park-oliwski | 9 | 1 |
| /ekero/ekebyhovseken | 8 | 2 |
| /munich | 8 | 2 |
| /yakushima/nakama-banyan-gate | 7 | 3 |
| /oxford | 6 | 1 |
| /kagoshima/leaning-camphor-of-the-shiroyama-car-park | 5 | 1 |

| Came from | Visits | People |
|---|---:|---:|
| (direct) / (none) | 143 | 53 |
| google / organic | 21 | 13 |
| weekly / email | 11 | 4 |
| accounts.google.com / referral | 10 | 2 |
| theguardian.com / referral | 10 | 2 |
| share / app | 7 | 2 |
| esp / Email | 5 | 1 |
| (not set) / (not set) | 4 | 3 |
- GA sees only visitors who pressed Accept on the cookie bar; read it as a sample.

Backlinks (watched pages):
| Site | Links to | rel | First seen |
|---|---|---|---|
| getlisbon.com | /lisbon | followed | 2026-09-08 |
| getlisbon.com | /pt/lisbon | followed | 2026-09-08 |
| www.baumkunde.de | /copenhagen | followed | 2026-09-26 |
| www.baumkunde.de | /rogalin/russ-oak | followed | 2026-09-26 |
| wilder.pt | / | followed | 2026-10-24 |
5 linking page(s), 5 followed. Checked by fetching the page: a link with rel="noreferrer" never appears in the referrer table, so these two lines measure different things and neither replaces the other. Unknown links stay a manual read of Search Console's Links report. This run read 8 of 12 fetched (4 unreachable), out of 28 watched pages.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-20T02:53 | 6.6 | 0 | 7 | 2 | - |
| 12-20T07:31 | 5.0 | 0 | 6 | 0 | - |
| 12-20T09:52 | 6.1 | 0 | 6 | 0 | - |
| 12-20T10:08 | 1.3 | 0 | 1 | 0 | - |
| 12-20T11:35 | 26.4 | 0 | 19 | 2 | Berlin, Dresden, Fortingall, London, +6 more |
| 12-20T15:34 | 6.4 | 0 | 7 | 0 | - |
| 12-20T19:47 | 9.5 | 0 | 8 | 0 | - |
| 12-20T22:33 | 4.5 | 0 | 8 | 1 | - |
| 12-20T23:03 | 3.7 | 0 | 5 | 1 | - |
| **9 runs** | **70** | **0** | **67** | | |

- 9 of 9 produced no trees; 1 to 2 commands refused per run; last build that went live: 0h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- reader judge: the plane avenue of Carlton Gardens live in Melbourne (mel_029)
- Readers told their tree or photograph is live, after the deploy
- reader judge: Eddington veteran oak held doubt_photo, maker asked
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Reader judge: another test photo from our own account rejected
- Readers told their tree or photograph is live, after the deploy
- Readers told their tree or photograph is live, after the deploy
- Reader judge: a buttressed fig in Bouillante, Guadeloupe, goes live; a test photo from our own account rejected
- reader judge: the Bronte Creek oak's photograph back on its maker's yes
- Reader judge: a big stewartia in Amagansett goes live; feedback on collecting without a photo to Hidde
- Readers told their tree or photograph is live, after the deploy
- Reader judge: the Wedgwood Scarlet Oak gets its first photograph; a test upload held

Machine: 12 chain attempts yesterday, 12 got real work time (~178 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c30/i274); /app (c5/i47); /montreal (c3/i30); /munich (c3/i16); /seville (c3/i14)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - '2000 year old tree' (i3, p62)
    - 'alte bäume in der nähe' (i3, p6)
    - 'ancestral trees' (i2, p12)
    - 'abeto tree app' (i1, p9)
    - 'acient trees' (i1, p5)
    - 'alleged dogwood near me' (i1, p10)
    - 'alte bäume karte' (i1, p4)
    - 'ancient alder near me' (i1, p6)
    - and 1 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 344 | 30 | 93 | 0.27 | 2 |
| Not yet rich | 776 | 49 | 637 | 0.82 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 214 | 0.0% | 7.6 | 3.7% | duncan cedar (i197, p6) |
| fortingall | 0 | 180 | 0.0% | 11.0 | 2.1% | fortingall yew (i161, p9) |
| charleston | 0 | 159 | 0.0% | 8.9 | 3.1% | angel oak (i148, p7) |
| lisbon | 2 | 88 | 2.3% | 6.1 | 4.9% | treebis lisbup (i21, p7) |
| barcelona | 1 | 49 | 2.0% | 8.9 | 3.1% | trees in barcelona (i4, p23) |
| paris | 1 | 37 | 2.7% | 13.5 | 1.5% | trees in paris (i2, p48) |
| tenerife | 1 | 36 | 2.8% | 36.3 | 0.4% | el drago milenario (i4, p28) |
| malaga | 0 | 33 | 0.0% | 37.0 | 0.4% | árboles históricos de málaga (i13, p84) |
| montreal | 3 | 30 | 10.0% | 5.2 | 6.7% | - |
| london | 0 | 30 | 0.0% | 23.1 | 0.7% | great trees of london (i2, p98) |
| munich | 5 | 29 | 17.2% | 5.1 | 6.8% | edigna (i8, p7) |
| berlin | 0 | 29 | 0.0% | 9.4 | 2.8% | berlin tree (i2, p4) |
| copenhagen | 0 | 27 | 0.0% | 11.9 | 1.8% | where can you find trees (i4, p17) |
| seville | 3 | 22 | 13.6% | 3.5 | 9.6% | - |
| kyoto | 2 | 17 | 11.8% | 4.4 | 7.6% | - |
| edinburgh | 0 | 15 | 0.0% | 6.9 | 4.1% | old tree near me (i1, p11) |
| venice | 1 | 13 | 7.7% | 11.9 | 1.8% | venice tree (i2, p7) |
| amsterdam | 1 | 13 | 7.7% | 13.4 | 1.5% | - |
| fukuoka | 0 | 11 | 0.0% | 4.8 | 7.2% | kushida shrine ginkgo tree (i2, p8) |
| bristol | 0 | 11 | 0.0% | 41.4 | 0.4% | bristol trees (i4, p68) |

- Plus 240 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, palermo, oahu, tokyo, new-york, brussels.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 16 people in 7 days, 7 of them got in afterwards.

## 2026-12-19 (previous UTC day)

**Today: 17 tree submissions and 2 feedback reports arrived yesterday (1032 submissions of every kind in all); 35 accounts were opened yesterday (2388 accounts in all).**

**North star: 554 people have uploaded a tree or photo of their own (+53 this week); 119 of them did it on more than one day (+21). 1104 of 5603 trees have a photograph of their own (+118 this week); 698 only a stock photo, 3801 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 89 | 85 |
| ... of which from search | every search engine | 20 | 14 |
| ... from Google | Google's recovery | 12 | 7 |
| ... from Bing | Bing | 1 | 1 |
| Website visitors who came back | people who stay | 40 | 32 |
| App downloads, iPhone (first-time) | people | 113 | 334 |
| App downloads, Android (new phones) | people | 932 | 16 |
| New accounts | people | 892 | 195 |
| Phones back within 30 days | people who stay | 2206 of 5933 | 3 of 16 |
| Trees saved to Want to go | intent | 133 | 75 |
| Trees collected | goal 1: stood at a tree | 137 | 109 |
| Readers' contributions | data: trees, photos, corrections | 209 | 171 |
| Worth-it votes | one tap, not a contribution | 54 | 39 |
| Shares (app and web) | word of mouth, since 10-30 | 156 | 126 |
| Visits from a shared link | what sharing brings | 13 | 21 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | 9% | 17% of 138 |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 616 | 12% | 46% of 13 | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |

**Quality**: Web red, iOS orange, Android green, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | green |
| Open bugs | green | orange: 2 open, 2 found by people | green |

**Plus question** (25 answers, 0 new; 12 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 11 |
| Seasonal alerts when trees are at their best | 11 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 4 |

**Fixed since 6 Dec: 9.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 18 Dec | Web | A screenshot and a neighbour tree's photograph stood on the Elephant-Trunk Fig of Tilaran; 17 more photographs were on a wrong page | a person | yes |
| 18 Dec | iPhone | My trees' map stayed on where you are when your trees loaded after it, so a collected tree had no pin in view | a person | yes |
| 18 Dec | Web | One heart filled every photograph of the same sending: the heart used the sender's id (285 trees), website and both apps | a person | yes |
| 17 Dec | Android | Apps and website: a refused sign-in code stayed in the field, so every digit typed after it sent the same wrong code again | code review | yes |
| 16 Dec | Web | A tree's Seasons tile opens the viewer on all its photographs, not that season's: from Winter a swipe reaches a summer photograph that ha... | a person | yes |
| 16 Dec | Android | Android: a used sign-in link tapped again put the sign-in wall over a good session (two phones, build 15) | code review | yes |
| 16 Dec | Android | Apps: an address that takes no mail was told to try again in a minute; a failed second mail closed Android's code step | code review | yes |
| 16 Dec | Android | Android: the tree titles per language were lost from the second start on | our test walk | yes |
| 16 Dec | Web | A reader's photograph of another tree replaced the right one on the Ashcombe Sweet Chestnut, and stopped every deploy | a person | yes |

**New ambassadors yesterday: 1.** Tree Hunter Rob McBride (Ellesmere). Each got the mail and the badge automatically; 75 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you: nothing.** Feedback handled and recorded: 181 (`python3 scripts/feedback.py`). Reader judge: 92 agent minutes yesterday, 317 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 38 | 27 | 18 | 14 | 12 | 8 | 12 | **129** |
| Google clicks | 6 | 7 | 33 | 6 | 1 | 5 | 2 | **60** |
| Bing clicks | 7 | 7 | 13 | 10 | 6 | – | – | **43** |
| iPhone downloads | 11 | 25 | 13 | 22 | 14 | 15 | – | **100** |
| Android first opens | 451 | 206 | 48 | 45 | 32 | 22 | 26 | **830** |
| New accounts | 426 | 217 | 62 | 65 | 50 | 37 | 35 | **892** |

*Using*

| | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 188 | 160 | 153 | 146 | 145 | 140 | 153 | **877** |
| Android app phones | 496 | 273 | 99 | 89 | 63 | 79 | 85 | **920** |
| Trees opened in the app | 1988 | 1211 | 521 | 532 | 575 | 369 | 548 | **5744** |
| Saves | 70 | 16 | 8 | 4 | 18 | 11 | 6 | **133** |
| Trees collected | 14 | 7 | 7 | 5 | 5 | 5 | 7 | **50** |

*Giving*

| | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 24 | 9 | 8 | 7 | 15 | 9 | 17 | **89** |
| Website photos | 0 | 0 | 0 | 0 | 0 | 1 | 0 | **1** |
| iPhone photos | 18 | 1 | 16 | 7 | 11 | 9 | 31 | **93** |
| Android photos | 20 | 12 | 4 | 4 | 8 | 5 | 10 | **63** |
| Tree notes | 11 | 4 | 5 | 1 | 6 | 9 | 14 | **50** |
| Photo likes | 22 | 13 | 1 | 9 | 21 | 1 | 3 | **70** |
| Ambassador asks | 0 | 1 | 0 | 0 | 0 | 1 | 0 | **2** |

*Telling us*

| | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-19 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** |
| Correction on a tree | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |
| Pin moved | 1 | 0 | 1 | 1 | 2 | 0 | 0 | **5** |
| Report on a tree | 1 | 1 | 3 | 1 | 0 | 4 | 2 | **12** |
| Could not tell which tree | 2 | 0 | 0 | 0 | 0 | 0 | 0 | **2** |
| Worth-it votes | 20 | 11 | 2 | 3 | 8 | 5 | 5 | **54** |
| Play Store reviews | 1 | 2 | 0 | 0 | 0 | 0 | 0 | **3** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect** (10 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-19 | A | The Weeping Beech of Helfenberg Park | Dresden | Weeping Beech (Fagus sylvatica | - | hold | - |
| 2026-12-19 | B | King Oak | Tullamore | Pedunculate Oak (Quercus robur | - | hold | - |
| 2026-12-19 | C | Black Booyong, Royal Botanic Garden (2 photos) | Sydney | Black Booyong (Heritiera actin | - | hold | - |
| 2026-12-19 | C | Weeping Lilly Pilly, Palm Grove | Sydney | Weeping Lilly Pilly (Waterhous | - | hold | - |
| 2026-12-19 | C | Altissima Fig, Royal Botanic Garden (2 photos) | Sydney | Council Tree (Ficus altissima) | - | hold | - |
| 2026-12-19 | C | Children's Fig (2 photos) | Sydney | Moreton Bay Fig (Ficus macroph | - | hold | - |
| 2026-12-19 | C | Strangler Fig, Royal Botanic Garden (2 photos) | Sydney | Watkin's Fig (Ficus watkinsian | - | hold | - |
| 2026-12-18 | D | The Aston Oak | Oswestry | - | 815 cm | hold | - |
| 2026-12-18 | E | The Coast Redwood of the Great Dell | Bath | Coast Redwood (Sequoia semperv | - | hold | - |
| 2026-12-17 | F | Un albero a Villa Rosa | - | - | - | hold | - |
- From 6 readers: reader C 5, reader A 1, reader B 1, reader D 1, reader E 1, reader F 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-19)

- 12-19: four photo questions are in the digest (data/photo-questions.json). The photos stay held until he answers.
- 12-19: the King Oak photograph (sighting caf63462) looks like the reader's own gallery photo. If they send the original from the app, or tell us they took it, it can go up as the tree's first photograph.
- 12-19: a reader's autumn photograph of the Weeping Beech of Helfenberg Park (dresden/dre_019) is held. It is the same account whose photographs lead the page. I see the same two-stem fork and the fallen twin behind it, but the blind second look could not tell, so it is in the digest through ask_hidde.py.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-18 | G |  | ? | a reader's photograph, published | not live yet |
| 12-18 | H | Shakespeare Elm | Denver | a reader's photograph, published | [live](https://ancienttrees.app/denver/shakespeare-elm) |
| 12-18 | I | The Terebinth of the Serres d'Auteuil | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/terebinth-of-the-serres-dauteuil) |
| 12-18 | J |  | ? | a reader's photograph, published | not live yet |
| 12-18 | K |  | ? | a reader's photograph, published | not live yet |
| 12-18 | L |  | ? | a reader's photograph, published | not live yet |
| 12-18 | D |  | ? | a reader's photograph, published | not live yet |
| 12-18 | M |  | ? | a reader's photograph, published | not live yet |
| 12-18 | N | The Second Plane of the Giardino Pubblico | Trieste | a reader's photograph, published | [live](https://ancienttrees.app/trieste/second-plane-of-the-giardino-pubblico) |
| 12-18 | O |  | ? | a reader's photograph, published | not live yet |
| 12-18 | P |  | ? | a reader's photograph, published | not live yet |
| 12-18 | Q | The Ombu of the Essaouira Medina | Essaouira | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/essaouira/ombu-of-the-essaouira-medina) |
| 12-19 | R |  | ? | a reader's photograph, published | not live yet |
| 12-19 | R |  | ? | a reader's photograph, published | not live yet |
| 12-19 | J | The Eastern Hemlock of Old Kennett Meetinghouse | Chadds Ford | a reader's photograph, published | [live](https://ancienttrees.app/chadds-ford/eastern-hemlock-of-old-kennett-meetinghouse) |
| 12-19 | J | The Tulip Tree of Old Kennett Meetinghouse | Chadds Ford | a reader's photograph, published | [live](https://ancienttrees.app/chadds-ford/tulip-tree-of-old-kennett-meetinghouse) |
| 12-19 | S | The Meadow Walnut of Margaret Island | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/meadow-walnut-of-margaret-island) |
| 12-19 | S | The Philemon and Baucis Planes | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/philemon-and-baucis-planes) |
| 12-19 | S | The Many-Trunked Pagoda Tree of Margaret Island | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/many-trunked-pagoda-tree-of-margaret-island) |
| 12-19 | S | The Tree of Science | Budapest | a reader's photograph, published | [live](https://ancienttrees.app/budapest/tree-of-science) |
| 12-19 | T |  | ? | a reader's photograph, published | not live yet |
| 12-19 | T | Grandmother, the second Roslin Glen Chestnut | Roslin | a reader's photograph, published | [live](https://ancienttrees.app/roslin/grandmother-the-second-roslin-glen-chestnut) |
| 12-19 | R | The Twisted Beech of Pfungstadt | Pfungstadt | a reader's photograph, published | [live](https://ancienttrees.app/pfungstadt/twisted-beech-of-pfungstadt) |
| 12-19 | U | The Beach Oak of Klippinge | Klippinge | a reader's photograph, published | [live](https://ancienttrees.app/klippinge/beach-oak-of-klippinge) |
| 12-19 | U | The Root Beech of Store Heddinge | Store Heddinge | a reader's photograph, published | [live](https://ancienttrees.app/store-heddinge/root-beech-of-store-heddinge) |
| 12-19 | J | The Eastern Hemlock of Old Kennett Meetinghouse | Chadds Ford | a reader's photograph, published | [live](https://ancienttrees.app/chadds-ford/eastern-hemlock-of-old-kennett-meetinghouse) |
| 12-19 | J | The Black Cherry of North Mill Road | Kennett Square | a reader's photograph, published | [live](https://ancienttrees.app/kennett-square/black-cherry-of-north-mill-road) |
| 12-19 | C | Altissima Fig, Royal Botanic Garden | Sydney | a reader's photograph, published | [live](https://ancienttrees.app/sydney/altissima-fig-royal-botanic-garden) |
| 12-19 | C | Black Booyong, Royal Botanic Garden | Sydney | a reader's photograph, published | [live](https://ancienttrees.app/sydney/black-booyong-royal-botanic-garden) |
| 12-19 | C | Weeping Lilly Pilly, Palm Grove | Sydney | a reader's photograph, published | [live](https://ancienttrees.app/sydney/weeping-lilly-pilly-palm-grove) |
| 12-19 | C | Altissima Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/altissima-fig-royal-botanic-garden) |
| 12-19 | C | Black Booyong, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/black-booyong-royal-botanic-garden) |
| 12-19 | C | Weeping Lilly Pilly, Palm Grove | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/weeping-lilly-pilly-palm-grove) |
| 12-19 | C | Black Booyong, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/black-booyong-royal-botanic-garden) |
| 12-19 | C | Children's Fig | Sydney | a reader's photograph, published | [live](https://ancienttrees.app/sydney/childrens-fig) |
| 12-19 | C | Strangler Fig, Royal Botanic Garden | Sydney | a reader's photograph, published | [live](https://ancienttrees.app/sydney/strangler-fig-royal-botanic-garden) |
| 12-19 | C | Children's Fig | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/childrens-fig) |
| 12-19 | C | Strangler Fig, Royal Botanic Garden | Sydney | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/sydney/strangler-fig-royal-botanic-garden) |
| 12-19 | V | The Plane of Viale Jonio | Rome | a reader's photograph, published | [live](https://ancienttrees.app/rome/plane-of-viale-jonio) |
| 12-19 | J | The Yellow Buckeye of Old Kennett Meetinghouse | Chadds Ford | a reader's photograph, published | [live](https://ancienttrees.app/chadds-ford/yellow-buckeye-of-old-kennett-meetinghouse) |
| 12-19 | V |  | ? | a reader's photograph, published | not live yet |
| 12-19 | W | The Plane of Westbury Garden | Bradford on Avon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/bradford-on-avon/plane-of-westbury-garden) |
| 12-19 | U | cop_064 (The Pair at the Edge of the Wood) | Copenhagen | a reader's correction changed the page | - |
| 12-19 | X | wtf_001 (The People's Park Fennessii Oak) | Waterford | a reader's feedback changed the page | - |
- From 20 readers: reader C 11, reader J 6, reader S 4, reader R 3, reader U 3, reader T 2, reader V 2, reader D 1, reader G 1, reader H 1, reader I 1, reader K 1, reader L 1, reader M 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader W 1, reader X 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-19 | Black Booyong, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Altissima Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-19 | Children's Fig | Sydney | - | hold | - |
| 2026-12-19 | Strangler Fig, Royal Botanic Garden | Sydney | - | hold | - |
| 2026-12-18 | The Poacher's Oak | Derby, Derbyshire | - | reject | - |
| 2026-12-18 | The Ombu of the Essaouira Medina | Essaouira | - | reject | - |
| 2026-12-18 | a tree we do not map | London | - | hold | - |
| 2026-12-17 | A tree in Colchester | - | - | hold | - |
| 2026-12-17 | F0CCEC48-2603-4C0C-8B53-9B2C9A1E30CA | - | - | lead | - |
| 2026-12-17 | The Fortingall Yew | Fortingall | - | hold | - |
| 2026-12-17 | E3CBACB7-0754-4B25-BAE3-9DD6198C4AC5 | Horn-Lehe | - | lead | - |
| 2026-12-17 | The Chinese Wingnut of the Serres d'Au | Paris | - | hold | - |
| 2026-12-17 | 0941CA76-14BB-43D8-AC20-889DCCB1E087 | - | - | lead | - |
| 2026-12-14 | FE53F8A1-148A-4122-82B6-39E2C363AFD5 | Cranleigh | - | lead | - |
| 2026-12-14 | The Moreton Bay Fig of the Passeggio A | Syracuse | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** dresden (3 times), dres (2 times), barilo, bright, dresd, liverpool, london, luzern, new zealand, utrecht.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 3475 | 748 |
| unknown | 717 | 105 |
| map | 604 | 229 |
| my-trees | 177 | 56 |
| feed | 131 | 31 |
| profile | 59 | 7 |
| discover/collection | 41 | 9 |
| map/treeMap | 34 | 12 |
| feed/person | 29 | 6 |
| map/species | 28 | 10 |
| link | 27 | 17 |
| discover/visitors | 26 | 14 |

| Discover row | Taps | People |
|---|---:|---:|
| cities | 43 | 35 |
| records | 34 | 21 |
| trending | 27 | 20 |
| visitors | 26 | 14 |
| more-near-you | 20 | 8 |
| best | 6 | 5 |
| species | 6 | 5 |
| lists | 5 | 3 |
| countries | 4 | 4 |
| islands | 3 | 3 |
| want | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-10 | 6 | 71 | 8.5% | 40.3 |
| 12-11 | 7 | 52 | 13.5% | 38.4 |
| 12-12 | 4 | 39 | 10.3% | 32.2 |
| 12-13 | 6 | 32 | 18.8% | 16.6 |
| 12-14 | 7 | 644 | 1.1% | 7.6 |
| 12-15 | 33 | 700 | 4.7% | 7.5 |
| 12-16 | 6 | 189 | 3.2% | 7.8 |
| 12-17 | 1 | 29 | 3.4% | 20.1 |
| 12-18 | 5 | 41 | 12.2% | 16.2 |
| 12-19 *partial* | 2 | 36 | 5.6% | 22.1 |
| **window** | **77** | **1833** | **4.2%** | |
- Top queries (10d): ancient trees app (i60, p1); ancient trees (i90, p7); ancient tree app (i4, p2); ancient trees map (i3, p3); ancient trees near me (i8, p15)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-13 | 178 | 7 | 3.9% |
| 12-14 | 245 | 7 | 2.9% |
| 12-15 | 205 | 13 | 6.3% |
| 12-16 | 259 | 10 | 3.9% |
| 12-17 | 268 | 6 | 2.2% |
| 12-18 | - | - | 0.0% |
| 12-19 | - | - | 0.0% |
| **7 days** | **1155** | **43** | **3.7%** |
- Week before: 1711 impressions, 66 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-19T01:03 | 0.0 | 0 | 0 | 0 | - |
| 12-19T07:22 | 4.7 | 0 | 3 | 0 | - |
| 12-19T11:31 | 1.5 | 0 | 1 | 0 | - |
| 12-19T18:05 | 9.3 | 0 | 7 | 0 | - |
| 12-19T20:11 | 10.0 | 0 | 5 | 0 | - |
| 12-19T22:11 | 6.3 | 0 | 7 | 1 | Sydney |
| 12-19T22:46 | 6.4 | 0 | 7 | 3 | Rome |
| **7 runs** | **38** | **0** | **30** | | |

- 7 of 7 produced no trees; 1 to 3 commands refused per run; 1 wrote nothing to LOG.md; last build that went live: 0h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- reader judge: the plane on Via Matteo Bandello live in Rome (rom_035), a reader's photo in the Westbury Garden plane's gallery
- reader judge: the yellow buckeye at Old Kennett Meetinghouse live (cdf_005)
- Readers told their tree or photograph is live, after the deploy
- Night run 2026-12-19, seventh attempt: nothing workable, logged
- Night run 2026-12-19, sixth attempt: nothing workable, logged
- Night run 2026-12-19, fifth attempt: nothing workable, logged
- Night run 2026-12-19, fourth attempt: notes read, nothing workable, logged
- Photographs readers sent, queued for a look; vouched ones live
- reader judge: first photographs for the Plane of Viale Jonio in Rome
- Record when each page last changed
- Night run 2026-12-19, third attempt: nothing workable, logged
- Night run 2026-12-19, second attempt: nothing workable, logged

Machine: 11 chain attempts yesterday, 11 got real work time (~133 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c35/i295); /app (c5/i48); /montreal (c3/i32); /munich (c3/i16); /seville (c3/i12)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'alte bäume in der nähe' (i3, p6)
    - '2000 year old tree' (i2, p59)
    - 'ancestral trees' (i2, p12)
    - 'ancienttrees.app' (i1, p1)
    - 'abeto tree app' (i1, p9)
    - 'acient trees' (i1, p5)
    - 'alleged dogwood near me' (i1, p10)
    - 'alte bäume karte' (i1, p4)
    - and 2 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 337 | 27 | 99 | 0.29 | 2 |
| Not yet rich | 762 | 43 | 637 | 0.84 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 218 | 0.0% | 8.4 | 3.3% | duncan cedar (i197, p6) |
| fortingall | 0 | 181 | 0.0% | 11.2 | 2.1% | fortingall yew (i161, p9) |
| charleston | 0 | 161 | 0.0% | 9.7 | 2.6% | angel oak (i148, p7) |
| lisbon | 2 | 87 | 2.3% | 6.0 | 5.0% | treebis lisbup (i21, p7) |
| barcelona | 1 | 47 | 2.1% | 9.2 | 2.9% | trees in barcelona (i4, p23) |
| tenerife | 1 | 38 | 2.6% | 39.1 | 0.4% | el drago milenario (i4, p28) |
| paris | 1 | 37 | 2.7% | 11.2 | 2.1% | alleged dogwood near me (i1, p10) |
| montreal | 3 | 32 | 9.4% | 10.4 | 2.4% | - |
| malaga | 0 | 32 | 0.0% | 40.3 | 0.4% | árboles históricos de málaga (i14, p84) |
| berlin | 0 | 30 | 0.0% | 9.2 | 2.9% | berlin tree (i2, p4) |
| london | 0 | 30 | 0.0% | 22.5 | 0.7% | chestnuts field (i2, p86) |
| munich | 5 | 29 | 17.2% | 5.0 | 6.9% | edigna (i8, p7) |
| copenhagen | 0 | 28 | 0.0% | 14.5 | 1.3% | where can you find trees (i4, p17) |
| seville | 3 | 18 | 16.7% | 3.6 | 9.2% | - |
| kyoto | 2 | 15 | 13.3% | 4.0 | 8.0% | - |
| amsterdam | 1 | 15 | 6.7% | 22.5 | 0.7% | lomanstraat (i1, p96) |
| edinburgh | 0 | 15 | 0.0% | 6.9 | 4.1% | old tree near me (i1, p11) |
| venice | 1 | 12 | 8.3% | 12.8 | 1.6% | venice tree (i2, p7) |
| fukuoka | 0 | 11 | 0.0% | 4.8 | 7.2% | kushida shrine ginkgo tree (i2, p8) |
| derby | 0 | 10 | 0.0% | 45.5 | 0.4% | boab tree prison (i2, p66) |
| bristol | 0 | 10 | 0.0% | 36.3 | 0.4% | bristol trees (i3, p60) |

- Plus 239 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, palermo, oahu, tokyo, new-york, brussels.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 24 people in 7 days, 6 of them got in afterwards.

