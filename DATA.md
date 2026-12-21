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

## 2026-12-18 (previous UTC day)

**Today: 9 tree submissions and an ambassador request for Overton-on-Dee and 2 feedback reports arrived yesterday (1013 submissions of every kind in all); 37 accounts were opened yesterday (2352 accounts in all).**

**North star: 549 people have uploaded a tree or photo of their own (+60 this week); 118 of them did it on more than one day (+21). 1081 of 5587 trees have a photograph of their own (+109 this week); 698 only a stock photo, 3808 none.**

**Where did they come from?** (a country far above its normal day, and articles about us)

- Google Alert: [Nie Lu: Encounters with Nature - Artsy](https://www.artsy.net/show/sailup-arts-nie-lu-encounters-with-nature/info) (2026-12-17)

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 96 | 80 |
| ... of which from search | every search engine | 19 | 16 |
| ... from Google | Google's recovery | 12 | 8 |
| ... from Bing | Bing | 1 | 1 |
| Website visitors who came back | people who stay | 44 | 32 |
| App downloads, iPhone (first-time) | people | 113 | 365 |
| App downloads, Android (new phones) | people | 913 | 19 |
| New accounts | people | 986 | 74 |
| Phones back within 30 days | people who stay | 2087 of 5638 | 6 of 19 |
| Trees saved to Want to go | intent | 138 | 68 |
| Trees collected | goal 1: stood at a tree | 138 | 103 |
| Readers' contributions | data: trees, photos, corrections | 211 | 160 |
| Worth-it votes | one tap, not a contribution | 55 | 35 |
| Shares (app and web) | word of mouth, since 10-30 | 160 | 121 |
| Visits from a shared link | what sharing brings | 17 | 17 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 616 | ... | ... | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |

**Quality**: Web red, iOS orange, Android green, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | green |
| Open bugs | green | orange: 2 open, 2 found by people | green |

**Plus question** (25 answers, 2 new; 12 asked to be told; 14 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 11 |
| Seasonal alerts when trees are at their best | 11 |
| A richer log of every tree you've collected | 9 |
| Something else | 8 |
| Download offline maps | 4 |

**Fixed since 5 Dec: 21.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 18 Dec | Web | A screenshot and a neighbour tree's photograph stood on the Elephant-Trunk Fig of Tilaran; 17 more photographs were on a wrong page | a person | yes |
| 18 Dec | iPhone | My trees' map stayed on where you are when your trees loaded after it, so a collected tree had no pin in view | a person | yes |
| 18 Dec | Web | One heart filled every photograph of the same sending: the heart used the sender's id (285 trees), website and both apps | a person | yes |
| 17 Dec | iPhone | The heart in the weekly mail opened the tree in the app and gave no heart | a person | yes |
| 17 Dec | Android | Apps and website: a refused sign-in code stayed in the field, so every digit typed after it sent the same wrong code again | code review | yes |
| 16 Dec | Web | A tree's Seasons tile opens the viewer on all its photographs, not that season's: from Winter a swipe reaches a summer photograph that ha... | a person | yes |
| 16 Dec | Android | Android: a used sign-in link tapped again put the sign-in wall over a good session (two phones, build 15) | code review | yes |
| 16 Dec | Android | Apps: an address that takes no mail was told to try again in a minute; a failed second mail closed Android's code step | code review | yes |
| 16 Dec | Android | Android: the tree titles per language were lost from the second start on | our test walk | yes |
| 16 Dec | Web | A reader's photograph of another tree replaced the right one on the Ashcombe Sweet Chestnut, and stopped every deploy | a person | yes |
| 16 Dec | Android | Android: without signal Profile said No trees yet over eight trees and the block list emptied | our test walk | yes |
| 16 Dec | Android | Android: the camera picture lay over its close button on a 16:9 phone | our test walk | yes |

And 9 more (data/code-audit.json, data/crash-fixes.json).

**New ambassadors yesterday: 1.** Tree Hunter Rob McBride (Overton-on-Dee). Each got the mail and the badge automatically; 80 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you: nothing.** Feedback handled and recorded: 179 (`python3 scripts/feedback.py`). Reader judge: 55 agent minutes yesterday, 297 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 20 | 38 | 27 | 18 | 14 | 12 | 8 | **137** |
| Google clicks | 4 | 6 | 7 | 33 | 6 | 1 | 3 | **60** |
| Bing clicks | 6 | 7 | 7 | 13 | 10 | 6 | – | **49** |
| iPhone downloads | 13 | 11 | 25 | 13 | 22 | 14 | – | **98** |
| Android first opens | 127 | 451 | 206 | 48 | 45 | 32 | 22 | **931** |
| New accounts | 130 | 426 | 217 | 62 | 65 | 49 | 37 | **986** |

*Using*

| | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 187 | 188 | 160 | 153 | 146 | 145 | 140 | **904** |
| Android app phones | 133 | 496 | 273 | 99 | 89 | 63 | 79 | **988** |
| Trees opened in the app | 768 | 1988 | 1211 | 521 | 532 | 575 | 369 | **5964** |
| Saves | 11 | 70 | 16 | 8 | 4 | 18 | 11 | **138** |
| Trees collected | 10 | 14 | 7 | 7 | 5 | 5 | 5 | **53** |

*Giving*

| | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 12 | 24 | 9 | 8 | 7 | 15 | 9 | **84** |
| Website photos | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |
| iPhone photos | 8 | 18 | 1 | 16 | 7 | 11 | 9 | **70** |
| Android photos | 10 | 20 | 12 | 4 | 4 | 8 | 5 | **63** |
| Tree notes | 6 | 11 | 4 | 5 | 1 | 6 | 9 | **42** |
| Photo likes | 16 | 22 | 13 | 1 | 9 | 21 | 1 | **83** |
| Ambassador asks | 0 | 0 | 1 | 0 | 0 | 0 | 1 | **2** |

*Telling us*

| | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 1 | 0 | 1 | 0 | 0 | 0 | 0 | **2** |
| Correction on a tree | 2 | 0 | 0 | 0 | 0 | 0 | 0 | **2** |
| Pin moved | 0 | 1 | 0 | 1 | 1 | 2 | 0 | **5** |
| Report on a tree | 1 | 1 | 1 | 3 | 1 | 0 | 4 | **11** |
| Could not tell which tree | 0 | 2 | 0 | 0 | 0 | 0 | 0 | **2** |
| Worth-it votes | 6 | 20 | 11 | 2 | 3 | 8 | 5 | **55** |
| App Store reviews | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** |
| Play Store reviews | 1 | 1 | 2 | 0 | 0 | 0 | 0 | **4** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect** (2 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-18 | A | The Coast Redwood of the Great Dell | Bath | Coast Redwood (Sequoia semperv | - | hold | - |
| 2026-12-17 | B | Un albero a Villa Rosa | - | - | - | hold | - |
- From 2 readers: reader A 1, reader B 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-18)

- 12-18: paste supabase/heart-per-photo.sql. Until then a heart on a second or later picture counts on the page, but its photographer does not see it in Activity and it does not count for Trending.
- 12-18: pagegaps.py reports "Arnold Arboretum" (9 trees, bos_030 to bos_038) as a gap, but the written page is filed under "Arnold Arboretum of Harvard University" and covers other trees. The 9 trees may build a second park page with no intro. That needs a decision on one page or two, so I left it. The ...
- 12-18: the Ratanui page calls it "the largest known northern rātā in the North Island", but the Waikaremoana rātā is 13 m round against its 11.86 m. The species intro leaves the crown out and the tree page is unchecked. Seven park pages (Arnold Arboretum, the Sydney, Melbourne and Adelaide botanic gardens ...

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-17 | C |  | ? | a reader's photograph, published | not live yet |
| 12-17 | D | The Wilhelmina Chestnut of Noordereiland | Rotterdam | a reader's photograph, published | [live](https://ancienttrees.app/rotterdam/wilhelmina-chestnut-of-noordereiland) |
| 12-17 | E | The Mountain Fig of Victoria Park | Hong Kong | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hong-kong/mountain-fig-of-victoria-park) |
| 12-17 | F | Handsworth Park black poplar | Birmingham | a reader's photograph, published | [live](https://ancienttrees.app/birmingham/handsworth-park-black-poplar) |
| 12-17 | G |  | ? | a reader's photograph, published | not live yet |
| 12-17 | H | The Skipinnish Oak | Achnacarry | a reader's photograph, published | [live](https://ancienttrees.app/achnacarry/skipinnish-oak) |
| 12-17 | I | The Reclining Catalpa of the Serres d'Auteuil | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/reclining-catalpa-of-the-serres-dauteuil) |
| 12-17 | J | The Ginkgo of the Botanical Garden | Granada | a reader's photograph, published | [live](https://ancienttrees.app/granada/ginkgo-of-the-botanical-garden) |
| 12-17 | J | The Sophora of the Botanical Garden | Granada | a reader's photograph, published | [live](https://ancienttrees.app/granada/sophora-of-the-botanical-garden) |
| 12-17 | I | The Ginkgo of the Serres d'Auteuil | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/ginkgo-of-the-serres-dauteuil) |
| 12-17 | I | The Ginkgo of the Serres d'Auteuil | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/ginkgo-of-the-serres-dauteuil) |
| 12-17 | I | The Chinese Wingnut of the Serres d'Auteuil | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/chinese-wingnut-of-the-serres-dauteuil) |
| 12-17 | I | The Terebinth of the Serres d'Auteuil | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/terebinth-of-the-serres-dauteuil) |
| 12-17 | K | The Windermere Oak | Franklin, Tennessee | a reader's photograph, published | [live](https://ancienttrees.app/franklin-tennessee/windermere-oak) |
| 12-17 | L |  | ? | a reader's photograph, published | not live yet |
| 12-17 | M |  | ? | a reader's photograph, published | not live yet |
| 12-18 | N |  | ? | a reader's photograph, published | not live yet |
| 12-18 | O | Shakespeare Elm | Denver | a reader's photograph, published | [live](https://ancienttrees.app/denver/shakespeare-elm) |
| 12-18 | I | The Terebinth of the Serres d'Auteuil | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/terebinth-of-the-serres-dauteuil) |
| 12-18 | P |  | ? | a reader's photograph, published | not live yet |
| 12-18 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-18 | R |  | ? | a reader's photograph, published | not live yet |
| 12-18 | S |  | ? | a reader's photograph, published | not live yet |
| 12-18 | K |  | ? | a reader's photograph, published | not live yet |
| 12-18 | T | The Second Plane of the Giardino Pubblico | Trieste | a reader's photograph, published | [live](https://ancienttrees.app/trieste/second-plane-of-the-giardino-pubblico) |
| 12-18 | U |  | ? | a reader's photograph, published | not live yet |
| 12-18 | V |  | ? | a reader's photograph, published | not live yet |
| 12-18 | W | The Ombu of the Essaouira Medina | Essaouira | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/essaouira/ombu-of-the-essaouira-medina) |
| 12-17 | D | The Wilhelmina Chestnut of Noordereiland | Rotterdam | a reader's correction changed the page | - |
- From 21 readers: reader I 6, reader D 2, reader J 2, reader K 2, reader C 1, reader E 1, reader F 1, reader G 1, reader H 1, reader L 1, reader M 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader R 1, reader S 1, reader T 1, reader U 1, reader V 1, reader W 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-18 | The Aston Oak | Oswestry | - | hold | - |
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
| 2026-12-13 | The Gros Tilleul de Samoëns | Samoëns | - | reject | - |
| 2026-12-13 | Indian Laurel Figs of Plaza del Prínci | Santa Cruz de Tenerife | - | hold | - |
| 2026-12-13 | Storkeegen in Jægerspris Nordskov | - | 268% girth | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** ely, gallway, north, north vancouver, prior lake mn, van, vancouver.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 3750 | 813 |
| unknown | 657 | 101 |
| map | 614 | 253 |
| my-trees | 186 | 62 |
| feed | 136 | 40 |
| profile | 56 | 6 |
| discover/collection | 40 | 8 |
| discover/trending | 30 | 24 |
| discover/visitors | 30 | 16 |
| discover/species | 25 | 8 |
| map/treeMap | 25 | 10 |
| link | 25 | 17 |

| Discover row | Taps | People |
|---|---:|---:|
| cities | 43 | 35 |
| records | 33 | 21 |
| trending | 31 | 24 |
| visitors | 30 | 16 |
| more-near-you | 20 | 8 |
| best | 10 | 7 |
| lists | 8 | 4 |
| species | 7 | 6 |
| countries | 5 | 5 |
| islands | 3 | 3 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-09 | 12 | 71 | 16.9% | 27.3 |
| 12-10 | 6 | 71 | 8.5% | 40.3 |
| 12-11 | 7 | 52 | 13.5% | 38.4 |
| 12-12 | 4 | 39 | 10.3% | 32.2 |
| 12-13 | 6 | 32 | 18.8% | 16.6 |
| 12-14 | 7 | 644 | 1.1% | 7.6 |
| 12-15 | 33 | 700 | 4.7% | 7.5 |
| 12-16 | 6 | 189 | 3.2% | 7.8 |
| 12-17 | 1 | 29 | 3.4% | 20.1 |
| 12-18 *partial* | 3 | 24 | 12.5% | 17.0 |
| **window** | **85** | **1851** | **4.6%** | |
- Top queries (10d): ancient trees app (i61, p1); ancient trees (i96, p7); ancient tree app (i4, p2); ancient trees map (i3, p3); ancient trees near me (i7, p16)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-12 | 173 | 6 | 3.5% |
| 12-13 | 178 | 7 | 3.9% |
| 12-14 | 245 | 7 | 2.9% |
| 12-15 | 205 | 13 | 6.3% |
| 12-16 | 259 | 10 | 3.9% |
| 12-17 | 268 | 6 | 2.2% |
| 12-18 | - | - | 0.0% |
| **7 days** | **1328** | **49** | **3.7%** |
- Week before: 1728 impressions, 69 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-18T01:12 | 1.5 | 0 | 1 | 0 | - |
| 12-18T04:31 | 1.6 | 0 | 1 | 0 | - |
| 12-18T07:42 | 3.8 | 0 | 5 | 0 | - |
| 12-18T10:31 | 10.4 | 1 | 12 | 1 | Abarkuh +1 |
| 12-18T12:51 | 8.0 | 0 | 16 | 0 | - |
| 12-18T14:40 | 3.6 | 1 | 8 | 2 | Derby Derbyshire +1 |
| 12-18T16:52 | 5.9 | 0 | 7 | 3 | Essaouira |
| 12-18T19:11 | 5.7 | 0 | 5 | 0 | - |
| 12-18T20:18 | 1.7 | 0 | 1 | 0 | - |
| 12-18T22:31 | 1.4 | 0 | 1 | 0 | - |
| 12-19T00:50 | 0.0 | 0 | 1 | 0 | - |
| 12-19T01:03 | 0.0 | 0 | 0 | 0 | - |
| **12 runs** | **44** | **2** | **58** | | |

- 10 of 12 produced no trees; 1 to 3 commands refused per run; 2 wrote nothing to LOG.md; last build that went live: 0h ago.

**What they made**

- Photographs readers sent, queued for a look; vouched ones live
- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Night run log: sixth attempt, shelf still empty
- Reader judge: record the held test-account photo's verdict, nothing else waiting
- Reader judge: test account's photo filed as another tree and held, no reader work waiting
- Night run log: fifth attempt, shelf still empty
- Night run log: fourth attempt, shelf still empty
- Night run log: third attempt, shelf still empty
- Night run log: retry found nothing to ship
- Close the Android dead-tap bug row (build 16 live, no tap hang); night run log
- Record when each page last changed
- reader judge: two empty reports on the Ruth Witness Tree closed
- reader judge: Tilaran fig photo back on its maker's yes, Elder Oak trunk estimate from a reader's reply

Machine: 12 chain attempts yesterday, 12 got real work time (~121 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c43/i302); /app (c5/i47); /montreal (c3/i32); /munich (c3/i16); /glasgow (c3/i4)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'alte bäume in der nähe' (i3, p6)
    - '2000 year old tree' (i2, p59)
    - 'ancestral trees' (i2, p12)
    - 'ancienttrees.app' (i1, p1)
    - 'on android' (i1, p1)
    - 'abeto tree app' (i1, p9)
    - 'acient trees' (i1, p5)
    - 'alleged dogwood near me' (i1, p10)
    - and 2 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 331 | 28 | 106 | 0.32 | 2 |
| Not yet rich | 745 | 39 | 632 | 0.85 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 218 | 0.0% | 8.4 | 3.3% | duncan cedar (i198, p7) |
| fortingall | 0 | 182 | 0.0% | 11.5 | 2.0% | fortingall yew (i161, p9) |
| charleston | 0 | 160 | 0.0% | 9.3 | 2.8% | angel oak (i148, p7) |
| lisbon | 2 | 86 | 2.3% | 6.0 | 5.0% | treebis lisbup (i21, p7) |
| barcelona | 1 | 47 | 2.1% | 9.2 | 2.9% | trees in barcelona (i4, p23) |
| tenerife | 1 | 43 | 2.3% | 44.4 | 0.4% | el drago milenario (i4, p28) |
| paris | 1 | 36 | 2.8% | 9.3 | 2.9% | alleged dogwood near me (i1, p10) |
| montreal | 3 | 32 | 9.4% | 10.5 | 2.3% | - |
| malaga | 0 | 32 | 0.0% | 40.1 | 0.4% | árboles históricos de málaga (i14, p84) |
| berlin | 0 | 32 | 0.0% | 13.6 | 1.5% | berlin tree (i2, p4) |
| munich | 5 | 29 | 17.2% | 5.0 | 6.9% | edigna (i8, p7) |
| london | 0 | 29 | 0.0% | 19.9 | 0.8% | great trees of london (i1, p98) |
| copenhagen | 0 | 28 | 0.0% | 14.5 | 1.3% | where can you find trees (i4, p17) |
| seville | 2 | 17 | 11.8% | 3.8 | 8.7% | - |
| kyoto | 2 | 15 | 13.3% | 4.0 | 8.0% | - |
| amsterdam | 1 | 15 | 6.7% | 22.5 | 0.7% | lomanstraat (i1, p96) |
| edinburgh | 0 | 15 | 0.0% | 6.9 | 4.1% | old tree near me (i1, p11) |
| fukuoka | 0 | 13 | 0.0% | 5.5 | 6.1% | kushida shrine ginkgo tree (i2, p8) |
| venice | 1 | 12 | 8.3% | 12.8 | 1.6% | venice tree (i2, p7) |
| derby | 0 | 12 | 0.0% | 48.8 | 0.4% | boab tree prison (i2, p66) |
| rumskulla | 0 | 11 | 0.0% | 27.3 | 0.5% | rumskulla oak (i3, p21) |
| bristol | 0 | 10 | 0.0% | 36.3 | 0.4% | bristol trees (i3, p60) |

- Plus 239 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, palermo, oahu, tokyo, new-york, brussels.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 23 people in 7 days, 5 of them got in afterwards.

## 2026-12-17 (previous UTC day)

**Today: 15 tree submissions and a feedback report arrived yesterday (1001 submissions of every kind in all); 49 accounts were opened yesterday (2314 accounts in all).**

**North star: 541 people have uploaded a tree or photo of their own (+53 this week); 117 of them did it on more than one day (+21). 1074 of 5578 trees have a photograph of their own (+111 this week); 697 only a stock photo, 3807 none.**

**Where did they come from?** (a country far above its normal day, and articles about us)

- In the news: [L'app che ti segnala gli alberi secolari vicini a te](https://news.google.com/rss/articles/CBMiwwFBVV95cUxQMk5rbTJIXzYxdlQyY3Vxb3NMc2Y1cWxPcF9wX1BkdmNXNUtscHljODA5MjFQcUZpMkpLS1pQekVNY3FFUFJnZVpaUU9mMEU5X1Y0b09wQm1BbF80ZFJucVNmQmpNMGZvWldZdmQxLUFfRWxUbEtaVy16bnNqbWZjekFSUlp3Y1dWQ3lzOVBwQ0RXYlVMVjdFVlpGQWM3ZVhDbTY2WXlsTnRXaGh4Wk04c01vUElHcjdzUDByUnpUVDhOUG8?oc=5), VDnews (2026-12-06)

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 105 | 76 |
| ... of which from search | every search engine | 19 | 17 |
| ... from Google | Google's recovery | 11 | 10 |
| ... from Bing | Bing | 1 | 0 |
| Website visitors who came back | people who stay | 46 | 34 |
| App downloads, iPhone (first-time) | people | 117 | 380 |
| App downloads, Android (new phones) | people | 883 | 20 |
| New accounts | people | 956 | 74 |
| Phones back within 30 days | people who stay | 1816 of 4984 | 6 of 19 |
| Trees saved to Want to go | intent | 131 | 69 |
| Trees collected | goal 1: stood at a tree | 129 | 106 |
| Readers' contributions | data: trees, photos, corrections | 194 | 163 |
| Worth-it votes | one tap, not a contribution | 51 | 35 |
| Shares (app and web) | word of mouth, since 10-30 | 179 | 121 |
| Visits from a shared link | what sharing brings | 18 | 17 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 616 | ... | ... | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |

**Quality**: Web green, iOS red, Android orange, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | green |
| Open bugs | green | orange: 1 open, 1 found by people | orange: 1 open, 1 found by people |

**Plus question** (23 answers, 0 new; 11 asked to be told; 13 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 10 |
| Seasonal alerts when trees are at their best | 9 |
| A richer log of every tree you've collected | 9 |
| Something else | 7 |
| Download offline maps | 4 |

**Fixed since 4 Dec: 17.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 17 Dec | iPhone | The heart in the weekly mail opened the tree in the app and gave no heart | a person | yes |
| 17 Dec | Android | Apps and website: a refused sign-in code stayed in the field, so every digit typed after it sent the same wrong code again | code review | yes |
| 16 Dec | Web | A tree's Seasons tile opens the viewer on all its photographs, not that season's: from Winter a swipe reaches a summer photograph that ha... | a person | yes |
| 16 Dec | Android | Android: a used sign-in link tapped again put the sign-in wall over a good session (two phones, build 15) | code review | yes |
| 16 Dec | Android | Apps: an address that takes no mail was told to try again in a minute; a failed second mail closed Android's code step | code review | yes |
| 16 Dec | Android | Android: the tree titles per language were lost from the second start on | our test walk | yes |
| 16 Dec | Web | A reader's photograph of another tree replaced the right one on the Ashcombe Sweet Chestnut, and stopped every deploy | a person | yes |
| 16 Dec | Android | Android: without signal Profile said No trees yet over eight trees and the block list emptied | our test walk | yes |
| 16 Dec | Android | Android: the camera picture lay over its close button on a 16:9 phone | our test walk | yes |
| 16 Dec | Android | Android: tab names and the route button cut off in other languages with large text on a small phone | our test walk | yes |
| 16 Dec | Android | Android: a save that did not reach the server still said Added to Want to visit | our test walk | yes |
| 16 Dec | Android | Android: a tap within a quarter second after a sheet starts closing left an invisible window that took every tap and Back until the app w... | our test walk | yes |

And 5 more (data/code-audit.json, data/crash-fixes.json).

**Open for you: nothing.** Feedback handled and recorded: 177 (`python3 scripts/feedback.py`). Reader judge: 61 agent minutes yesterday, 320 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 18 | 20 | 38 | 27 | 18 | 14 | 12 | **147** |
| Google clicks | 7 | 4 | 6 | 7 | 33 | 6 | 0 | **63** |
| Bing clicks | 17 | 6 | 7 | 7 | 13 | – | – | **50** |
| iPhone downloads | 15 | 13 | 11 | 25 | 13 | 22 | – | **99** |
| Android first opens | 3 | 127 | 451 | 206 | 48 | 45 | 32 | **912** |
| New accounts | 7 | 130 | 426 | 217 | 62 | 65 | 49 | **956** |

*Using*

| | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 162 | 187 | 188 | 160 | 153 | 145 | 145 | **924** |
| Android app phones | 7 | 133 | 496 | 273 | 99 | 89 | 63 | **965** |
| Trees opened in the app | 293 | 768 | 1988 | 1211 | 521 | 532 | 572 | **5885** |
| Saves | 3 | 11 | 70 | 16 | 9 | 4 | 18 | **131** |
| Trees collected | 6 | 10 | 14 | 7 | 7 | 5 | 5 | **54** |

*Giving*

| | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 5 | 12 | 24 | 9 | 8 | 7 | 15 | **80** |
| iPhone photos | 14 | 8 | 18 | 1 | 16 | 7 | 11 | **75** |
| Android photos | 0 | 10 | 20 | 12 | 4 | 4 | 8 | **58** |
| Tree notes | 4 | 6 | 11 | 4 | 5 | 1 | 6 | **37** |
| Photo likes | 2 | 16 | 22 | 13 | 1 | 9 | 21 | **84** |
| Ambassador asks | 0 | 0 | 0 | 1 | 0 | 0 | 0 | **1** |

*Telling us*

| | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | 12-17 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 1 | 0 | 1 | 0 | 0 | 0 | **2** |
| Correction on a tree | 0 | 2 | 0 | 0 | 0 | 0 | 0 | **2** |
| Pin moved | 0 | 0 | 1 | 0 | 1 | 1 | 2 | **5** |
| Report on a tree | 0 | 1 | 1 | 1 | 3 | 1 | 0 | **7** |
| Could not tell which tree | 0 | 0 | 2 | 0 | 0 | 0 | 0 | **2** |
| Worth-it votes | 1 | 6 | 20 | 11 | 2 | 3 | 8 | **51** |
| App Store reviews | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** |
| Play Store reviews | 0 | 1 | 1 | 2 | 0 | 0 | 0 | **4** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-17 | A | Un albero a Villa Rosa | - | - | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-17)

- 12-17: iOS app CI failed on its schedule 3 times in a row (newest 12-16) although health.py shows the last run green; 3 old branches carry unmerged work (search-town-region from today, two Dependabot bumps).
- 12-17: the morning package (ochtendpakket, qa, pers) is still missing.
- 12-17: the session-start brief lists the morning package (ochtendpakket, qa, pers) as missing.
- 12-17: Dependabot branches astro 7.5.0 and supabase-js 2.120.0 still wait for a CI build and a hand merge.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-16 | B | The Birthing Tree | McMinnville | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/mcminnville/birthing-tree) |
| 12-16 | C | The Cedar of Via Rossetti | Varese | a reader's photograph, published | [live](https://ancienttrees.app/varese/cedar-of-via-rossetti) |
| 12-16 | B |  | ? | a reader's photograph, published | not live yet |
| 12-16 | D | Norfolk Island Pine of the Villetta Ercole | Noto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/noto/norfolk-island-pine-of-the-villetta-ercole) |
| 12-16 | E |  | ? | a reader's photograph, published | not live yet |
| 12-16 | F | The Ashcombe Sweet Chestnut | London | a reader's photograph, published | [live](https://ancienttrees.app/london/ashcombe-sweet-chestnut) |
| 12-16 | G |  | ? | a reader's photograph, published | not live yet |
| 12-16 | H |  | ? | a reader's photograph, published | not live yet |
| 12-16 | I | The Bald Cypress at the Pool | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/bald-cypress-at-the-pool) |
| 12-16 | I | The Broken Willow at the Pool | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/broken-willow-at-the-pool) |
| 12-17 | J |  | ? | a reader's photograph, published | not live yet |
| 12-17 | K | The Wilhelmina Chestnut of Noordereiland | Rotterdam | a reader's photograph, published | [live](https://ancienttrees.app/rotterdam/wilhelmina-chestnut-of-noordereiland) |
| 12-17 | L | The Mountain Fig of Victoria Park | Hong Kong | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/hong-kong/mountain-fig-of-victoria-park) |
| 12-17 | M | Handsworth Park black poplar | Birmingham | a reader's photograph, published | [live](https://ancienttrees.app/birmingham/handsworth-park-black-poplar) |
| 12-17 | N |  | ? | a reader's photograph, published | not live yet |
| 12-17 | O | The Skipinnish Oak | Achnacarry | a reader's photograph, published | [live](https://ancienttrees.app/achnacarry/skipinnish-oak) |
| 12-17 | H | The Reclining Catalpa of the Serres d'Auteuil | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/reclining-catalpa-of-the-serres-dauteuil) |
| 12-17 | P | The Ginkgo of the Botanical Garden | Granada | a reader's photograph, published | [live](https://ancienttrees.app/granada/ginkgo-of-the-botanical-garden) |
| 12-17 | P | The Sophora of the Botanical Garden | Granada | a reader's photograph, published | [live](https://ancienttrees.app/granada/sophora-of-the-botanical-garden) |
| 12-17 | H | The Ginkgo of the Serres d'Auteuil | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/ginkgo-of-the-serres-dauteuil) |
| 12-17 | H | The Ginkgo of the Serres d'Auteuil | Paris | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/paris/ginkgo-of-the-serres-dauteuil) |
| 12-17 | H | The Chinese Wingnut of the Serres d'Auteuil | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/chinese-wingnut-of-the-serres-dauteuil) |
| 12-17 | H | The Terebinth of the Serres d'Auteuil | Paris | a reader's photograph, published | [live](https://ancienttrees.app/paris/terebinth-of-the-serres-dauteuil) |
| 12-17 | B | The Windermere Oak | Franklin, Tennessee | a reader's photograph, published | [live](https://ancienttrees.app/franklin-tennessee/windermere-oak) |
| 12-17 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-17 | R |  | ? | a reader's photograph, published | not live yet |
| 12-16 | S | The Giant Sequoia of Laurenspark | Breda | a reader's correction changed the page | - |
| 12-17 | K | The Wilhelmina Chestnut of Noordereiland | Rotterdam | a reader's correction changed the page | - |
- From 18 readers: reader H 6, reader B 3, reader I 2, reader K 2, reader P 2, reader C 1, reader D 1, reader E 1, reader F 1, reader G 1, reader J 1, reader L 1, reader M 1, reader N 1, reader O 1, reader Q 1, reader R 1, reader S 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-17 | A tree in Colchester | - | - | hold | - |
| 2026-12-17 | F0CCEC48-2603-4C0C-8B53-9B2C9A1E30CA | - | - | lead | - |
| 2026-12-17 | The Fortingall Yew | Fortingall | - | hold | - |
| 2026-12-17 | E3CBACB7-0754-4B25-BAE3-9DD6198C4AC5 | Horn-Lehe | - | lead | - |
| 2026-12-17 | The Chinese Wingnut of the Serres d'Au | Paris | - | hold | - |
| 2026-12-17 | 0941CA76-14BB-43D8-AC20-889DCCB1E087 | - | - | lead | - |
| 2026-12-14 | FE53F8A1-148A-4122-82B6-39E2C363AFD5 | Cranleigh | - | lead | - |
| 2026-12-14 | The Moreton Bay Fig of the Passeggio A | Syracuse | - | hold | - |
| 2026-12-13 | The Gros Tilleul de Samoëns | Samoëns | - | reject | - |
| 2026-12-13 | Indian Laurel Figs of Plaza del Prínci | Santa Cruz de Tenerife | - | hold | - |
| 2026-12-13 | Storkeegen in Jægerspris Nordskov | - | 268% girth | hold | - |
| 2026-12-13 | A tree in Kecamatan Sukawati | - | 66% girth | hold | - |
| 2026-12-13 | The Queens Giant | New York | - | hold | - |
| 2026-12-13 | The Yews by Summerhouse Lake | London | - | reject | - |
| 2026-12-13 | The Shamona Creek White Oak | Exton | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** bernburg (4 times), australia (2 times), london (2 times), berlin, bonn, brigh, germany, graz, lewes, mexic, mun, portlan.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 3706 | 814 |
| map | 631 | 255 |
| unknown | 609 | 94 |
| my-trees | 193 | 69 |
| feed | 153 | 47 |
| profile | 49 | 5 |
| discover/collection | 41 | 9 |
| discover/trending | 33 | 27 |
| discover/visitors | 30 | 16 |
| map/treeMap | 25 | 10 |
| discover/species | 24 | 7 |
| link | 22 | 15 |

| Discover row | Taps | People |
|---|---:|---:|
| cities | 39 | 32 |
| trending | 34 | 27 |
| records | 32 | 21 |
| visitors | 30 | 16 |
| more-near-you | 14 | 7 |
| best | 13 | 9 |
| lists | 8 | 4 |
| species | 7 | 6 |
| countries | 5 | 5 |
| islands | 3 | 3 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-08 | 2 | 45 | 4.4% | 20.5 |
| 12-09 | 12 | 71 | 16.9% | 27.3 |
| 12-10 | 6 | 71 | 8.5% | 40.3 |
| 12-11 | 7 | 52 | 13.5% | 38.4 |
| 12-12 | 4 | 39 | 10.3% | 32.2 |
| 12-13 | 6 | 32 | 18.8% | 16.6 |
| 12-14 | 7 | 644 | 1.1% | 7.6 |
| 12-15 | 33 | 700 | 4.7% | 7.5 |
| 12-16 | 6 | 189 | 3.2% | 7.8 |
| 12-17 *partial* | 0 | 10 | 0.0% | 9.1 |
| **window** | **83** | **1853** | **4.5%** | |
- Top queries (10d): ancient trees app (i62, p1); ancient trees (i97, p6); ancient tree app (i4, p2); ancient trees near me (i7, p16); ancienttrees.app (i1, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-11 | 219 | 17 | 7.8% |
| 12-12 | 173 | 6 | 3.5% |
| 12-13 | 178 | 7 | 3.9% |
| 12-14 | 245 | 7 | 2.9% |
| 12-15 | 205 | 13 | 6.3% |
| 12-16 | - | - | 0.0% |
| 12-17 | - | - | 0.0% |
| **7 days** | **1020** | **50** | **4.9%** |
- Week before: 1778 impressions, 59 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-17T00:10 | 3.8 | 0 | 5 | 0 | - |
| 12-17T02:10 | 6.6 | 0 | 8 | 0 | - |
| 12-17T04:10 | 1.6 | 0 | 1 | 0 | - |
| 12-17T06:11 | 1.4 | 0 | 1 | 0 | - |
| 12-17T10:32 | 4.8 | 0 | 7 | 1 | - |
| 12-17T10:45 | 6.5 | 0 | 7 | 0 | - |
| 12-17T13:10 | 10.1 | 0 | 7 | 0 | - |
| 12-17T15:34 | 5.0 | 0 | 7 | 0 | Tokyo |
| 12-17T17:30 | 5.7 | 0 | 7 | 1 | Baarn, Granada, New York, Paris |
| 12-17T17:45 | 8.0 | 0 | 5 | 0 | - |
| **10 runs** | **54** | **0** | **55** | | |

- 10 of 10 produced no trees; 1 to 1 commands refused per run; last build that went live: 1h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- reader judge: Tauranga note check closed, already on the page; nothing else waiting
- reader judge: the Bernadene macrocarpa in Tauranga live (tauranga/tgr_003), the world's tallest known Monterey cypress per the NZ Tree Register
- Readers told their tree or photograph is live, after the deploy
- reader judge: a young palm in Martinsicuro held not_special; Tauranga pin nudge closed
- reader judge: the Brookwood Country Park sequoia live (woking/wok_001)
- reader judge: nothing waiting; ambassador invitation never sent twice
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Enrichment: best_time for four trees; 24 gaps recorded as dead ends
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- reader judge: the Windermere Oak, a fourth Franklin tree, live from a reader's photographs

Machine: 12 chain attempts yesterday, 12 got real work time (~139 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c42/i299); /app (c5/i47); /montreal (c3/i33); /munich (c3/i16); /glasgow (c3/i4)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'alte bäume in der nähe' (i3, p6)
    - 'ancestral trees' (i2, p12)
    - 'ancienttrees.app' (i1, p1)
    - 'on android' (i1, p1)
    - 'abeto tree app' (i1, p9)
    - 'acient trees' (i1, p5)
    - 'alleged dogwood near me' (i1, p10)
    - 'alte bäume karte' (i1, p4)
    - and 1 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 330 | 28 | 108 | 0.33 | 2 |
| Not yet rich | 739 | 36 | 627 | 0.85 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 218 | 0.0% | 8.4 | 3.3% | duncan cedar (i198, p7) |
| fortingall | 0 | 182 | 0.0% | 11.2 | 2.1% | fortingall yew (i161, p9) |
| charleston | 0 | 159 | 0.0% | 8.9 | 3.0% | angel oak (i148, p7) |
| lisbon | 2 | 87 | 2.3% | 6.7 | 4.3% | treebis lisbup (i21, p7) |
| barcelona | 1 | 47 | 2.1% | 9.2 | 2.9% | trees in barcelona (i4, p23) |
| tenerife | 1 | 44 | 2.3% | 45.1 | 0.4% | el drago milenario (i4, p28) |
| paris | 1 | 35 | 2.9% | 6.7 | 4.3% | alleged dogwood near me (i1, p10) |
| malaga | 0 | 34 | 0.0% | 43.2 | 0.4% | árboles históricos de málaga (i16, p85) |
| montreal | 3 | 33 | 9.1% | 10.3 | 2.4% | - |
| berlin | 0 | 33 | 0.0% | 14.7 | 1.3% | berlin tree (i2, p4) |
| munich | 5 | 29 | 17.2% | 5.0 | 6.9% | edigna (i8, p7) |
| copenhagen | 0 | 29 | 0.0% | 15.0 | 1.2% | where can you find trees (i4, p17) |
| london | 0 | 28 | 0.0% | 17.1 | 1.0% | - |
| seville | 2 | 17 | 11.8% | 3.8 | 8.7% | - |
| amsterdam | 1 | 15 | 6.7% | 22.5 | 0.7% | lomanstraat (i1, p96) |
| edinburgh | 0 | 15 | 0.0% | 6.9 | 4.1% | old tree near me (i1, p11) |
| kyoto | 1 | 13 | 7.7% | 4.5 | 7.5% | - |
| venice | 1 | 12 | 8.3% | 12.8 | 1.6% | venice tree (i2, p7) |
| derby | 0 | 12 | 0.0% | 48.8 | 0.4% | boab tree prison (i2, p66) |
| fukuoka | 0 | 12 | 0.0% | 5.8 | 5.3% | kushida shrine ginkgo tree (i2, p8) |
| rumskulla | 0 | 11 | 0.0% | 27.3 | 0.5% | rumskulla oak (i3, p21) |

- Plus 240 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, palermo, oahu, tokyo, new-york, brussels.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 23 people in 7 days, 5 of them got in afterwards.

## 2026-12-16 (previous UTC day)

**Today: 7 tree submissions and 4 feedback reports arrived yesterday (985 submissions of every kind in all); 65 accounts were opened yesterday (2264 accounts in all).**

**North star: 536 people have uploaded a tree or photo of their own (+55 this week); 114 of them did it on more than one day (+19). 1039 of 5553 trees have a photograph of their own (+95 this week); 702 only a stock photo, 3812 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 112 | 77 |
| ... of which from search | every search engine | 20 | 17 |
| ... from Google | Google's recovery | 12 | 12 |
| ... from Bing | Bing | 1 | 0 |
| Website visitors who came back | people who stay | 45 | 34 |
| App downloads, iPhone (first-time) | people | 119 | 409 |
| App downloads, Android (new phones) | people | 842 | 20 |
| New accounts | people | 919 | 75 |
| Phones back within 30 days | people who stay | 1256 of 3598 | 7 of 17 |
| Trees saved to Want to go | intent | 124 | 70 |
| Trees collected | goal 1: stood at a tree | 122 | 116 |
| Readers' contributions | data: trees, photos, corrections | 182 | 162 |
| Worth-it votes | one tap, not a contribution | 46 | 39 |
| Shares (app and web) | word of mouth, since 10-30 | 166 | 116 |
| Visits from a shared link | what sharing brings | 22 | 11 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 616 | ... | ... | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |

**Quality**: Web orange, iOS red, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | red: Android build failure on main |
| Open bugs | orange: 1 open, 1 found by people | orange: 1 open, 1 found by people | orange: 2 open, 2 found by people |

**Plus question** (23 answers, 0 new; 11 asked to be told; 13 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 10 |
| Seasonal alerts when trees are at their best | 9 |
| A richer log of every tree you've collected | 9 |
| Something else | 7 |
| Download offline maps | 4 |

**Fixed since 3 Dec: 18.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 16 Dec | Android | Android: a used sign-in link tapped again put the sign-in wall over a good session (two phones, build 15) | code review | yes |
| 16 Dec | Android | Apps: an address that takes no mail was told to try again in a minute; a failed second mail closed Android's code step | code review | yes |
| 16 Dec | Android | Android: the tree titles per language were lost from the second start on | our test walk | yes |
| 16 Dec | Web | A reader's photograph of another tree replaced the right one on the Ashcombe Sweet Chestnut, and stopped every deploy | a person | yes |
| 16 Dec | Android | Android: without signal Profile said No trees yet over eight trees and the block list emptied | our test walk | yes |
| 16 Dec | Android | Android: the camera picture lay over its close button on a 16:9 phone | our test walk | yes |
| 16 Dec | Android | Android: tab names and the route button cut off in other languages with large text on a small phone | our test walk | yes |
| 16 Dec | Android | Android: a save that did not reach the server still said Added to Want to visit | our test walk | yes |
| 16 Dec | Android | Android: a tap within a quarter second after a sheet starts closing left an invisible window that took every tap and Back until the app w... | our test walk | yes |
| 16 Dec | Android | Android: Back on a page over a raised Profile sheet did nothing, and a hidden tab could take Back | our test walk | yes |
| 16 Dec | Android | Android: clock and battery black on dark when the app's appearance differs from the phone's | our test walk | yes |
| 15 Dec | Web | Help us place this pin on a tree page opened Edit tree's pin dialog, so the report reached us as 'undefined (undefined)', 0 m, no city | a person | yes |

And 6 more (data/code-audit.json, data/crash-fixes.json).

**Open for you** (5; everything else handled and recorded, 170 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2431 | your call | Owners' age and the estate's visiting facts put on the Freixo do Meio olive's page; the thanks and praise left for Hidde, suggested reply in drafts |
| feedback 2439 | your call | Mail reply on the Brook poplar: offers more veteran oaks, asks what its girth means for age, declines ambassador as moving away; girth already on the page; suggested answer in drafts/reply-reader-2439-2026-12-12.md |
| feedback 2530 | your call | Perth ambassador's reply to the Looking after mail; her Toodyay tree went live minutes after she wrote, so it had not shown yet. Suggested answer in drafts/reply-reader-2530-2026-12-14.md |
| feedback 2550 | your call | A question whether the dune pine he sent is the kind of tree we want; it is live, suggested answer with the standard definition and an ask for the path in drafts/reply-reader-2550-2026-12-14.md |
| feedback 2588 | your call | Battle visibility line dropped from the oak's story and context (3 km off, creek level); pin kept, no spot given; photo stays spring by its bare crown; leaderboards filed in PRODUCT_TODO; reply drafted in drafts/reply-reader-2588-2026-12-15.md |

Reader judge: 52 agent minutes yesterday, 322 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 18 | 18 | 20 | 38 | 27 | 18 | 13 | **152** |
| Google clicks | 6 | 7 | 4 | 6 | 7 | 33 | 3 | **66** |
| Bing clicks | 7 | 17 | 6 | 7 | 7 | – | – | **44** |
| iPhone downloads | 18 | 15 | 13 | 11 | 25 | 13 | – | **95** |
| Android first opens | 3 | 3 | 127 | 451 | 206 | 48 | 45 | **883** |
| New accounts | 12 | 7 | 130 | 426 | 217 | 62 | 65 | **919** |

*Using*

| | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 171 | 162 | 187 | 188 | 160 | 153 | 144 | **946** |
| Android app phones | 8 | 7 | 133 | 496 | 273 | 99 | 89 | **933** |
| Trees opened in the app | 249 | 293 | 768 | 1988 | 1211 | 521 | 532 | **5562** |
| Saves | 11 | 3 | 11 | 70 | 16 | 9 | 4 | **124** |
| Trees collected | 3 | 6 | 10 | 14 | 7 | 7 | 5 | **52** |

*Giving*

| | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 6 | 5 | 12 | 24 | 9 | 8 | 7 | **71** |
| Website photos | 8 | 0 | 0 | 0 | 0 | 0 | 0 | **8** |
| iPhone photos | 15 | 14 | 8 | 18 | 1 | 16 | 7 | **79** |
| Android photos | 0 | 0 | 10 | 20 | 12 | 4 | 4 | **50** |
| Tree notes | 6 | 4 | 6 | 11 | 4 | 5 | 1 | **37** |
| Photo likes | 10 | 2 | 16 | 22 | 13 | 1 | 9 | **73** |
| Ambassador asks | 0 | 0 | 0 | 0 | 1 | 0 | 0 | **1** |

*Telling us*

| | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | 12-16 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 1 | 0 | 1 | 0 | 0 | **2** |
| Correction on a tree | 1 | 0 | 2 | 0 | 0 | 0 | 0 | **3** |
| Pin moved | 0 | 0 | 0 | 1 | 0 | 1 | 1 | **3** |
| Report on a tree | 0 | 0 | 1 | 1 | 1 | 3 | 1 | **7** |
| Could not tell which tree | 0 | 0 | 0 | 2 | 0 | 0 | 0 | **2** |
| Worth-it votes | 3 | 1 | 6 | 20 | 11 | 2 | 3 | **46** |
| App Store reviews | 0 | 0 | 1 | 0 | 0 | 0 | 0 | **1** |
| Play Store reviews | 0 | 0 | 1 | 1 | 2 | 0 | 0 | **4** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect:** none waiting. Every tree a stranger sent has your answer.

**Waiting for you** (what the runs left for you since 2026-12-16)

- 12-16: the session on that branch fixes the Collect label's trailing edge on those two screens.
- 12-16: the daily task "publish-held-trees-daily" can be switched off under Scheduled; new trees go straight into the app, so nothing waits for it.
- 12-16: the session start said the morning package (ochtendpakket, qa, pers) was missing, and iOS has failed on its schedule three times in a row (the 2.7h-old run is green).

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-15 | A |  | ? | a reader's photograph, published | not live yet |
| 12-15 | B | The Furrowed Giant of Curtain Square | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/furrowed-giant-of-curtain-square) |
| 12-15 | C | The Baobab in the Field at Orchha | Orchha | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/orchha/baobab-in-the-field-at-orchha) |
| 12-15 | C |  | ? | a reader's photograph, published | not live yet |
| 12-15 | D |  | ? | a reader's photograph, published | not live yet |
| 12-15 | E | The Stonewall Fig of Ka Wai Man Road | Hong Kong | a reader's photograph, published | [live](https://ancienttrees.app/hong-kong/stonewall-fig-of-ka-wai-man-road) |
| 12-15 | E | The Stone Wall Trees of Forbes Street | Hong Kong | a reader's photograph, published | [live](https://ancienttrees.app/hong-kong/stone-wall-trees-of-forbes-street) |
| 12-15 | F | The Date Palm of the Ninth of April Garden | Lisbon | a reader's photograph, published | [live](https://ancienttrees.app/lisbon/date-palm-of-the-ninth-of-april-garden) |
| 12-15 | G |  | ? | a reader's photograph, published | not live yet |
| 12-15 | H |  | ? | a reader's photograph, published | not live yet |
| 12-15 | I |  | ? | a reader's photograph, published | not live yet |
| 12-15 | J | The Chartwell Sequoia | Westerham | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/westerham/chartwell-sequoia) |
| 12-15 | J | The Chartwell Sequoia | Westerham | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/westerham/chartwell-sequoia) |
| 12-15 | J | The Chartwell Sequoia | Westerham | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/westerham/chartwell-sequoia) |
| 12-15 | A | The Battle of Franklin Osage Orange | Franklin, Tennessee | a reader's photograph, published | [live](https://ancienttrees.app/franklin-tennessee/battle-of-franklin-osage-orange) |
| 12-15 | K | The Meoto Kusu | Tokyo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tokyo/meoto-kusu) |
| 12-15 | A | The Wise Old Oak | Franklin, Tennessee | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/franklin-tennessee/wise-old-oak) |
| 12-15 | A | The Wise Old Oak | Franklin, Tennessee | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/franklin-tennessee/wise-old-oak) |
| 12-15 | L |  | ? | a reader's photograph, published | not live yet |
| 12-15 | A | The Wise Old Oak | Franklin, Tennessee | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/franklin-tennessee/wise-old-oak) |
| 12-16 | A | The Birthing Tree | McMinnville | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/mcminnville/birthing-tree) |
| 12-16 | M | The Cedar of Via Rossetti | Varese | a reader's photograph, published | [live](https://ancienttrees.app/varese/cedar-of-via-rossetti) |
| 12-16 | A |  | ? | a reader's photograph, published | not live yet |
| 12-16 | N | Norfolk Island Pine of the Villetta Ercole | Noto | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/noto/norfolk-island-pine-of-the-villetta-ercole) |
| 12-16 | O |  | ? | a reader's photograph, published | not live yet |
| 12-16 | P | The Ashcombe Sweet Chestnut | London | a reader's photograph, published | [live](https://ancienttrees.app/london/ashcombe-sweet-chestnut) |
| 12-16 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-16 | R |  | ? | a reader's photograph, published | not live yet |
| 12-16 | S | The Bald Cypress at the Pool | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/bald-cypress-at-the-pool) |
| 12-16 | S | The Osage Oranges by Central Park West | New York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/new-york/osage-oranges-by-central-park-west) |
| 12-16 | S | The Broken Willow at the Pool | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/broken-willow-at-the-pool) |
| 12-15 | T | undefined (undefined) | - | a reader's correction changed the page | - |
| 12-16 | U | The Giant Sequoia of Laurenspark | Breda | a reader's correction changed the page | - |
- From 21 readers: reader A 7, reader J 3, reader S 3, reader C 2, reader E 2, reader B 1, reader D 1, reader F 1, reader G 1, reader H 1, reader I 1, reader K 1, reader L 1, reader M 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader R 1, reader T 1, reader U 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-14 | FE53F8A1-148A-4122-82B6-39E2C363AFD5 | Cranleigh | - | lead | - |
| 2026-12-14 | The Moreton Bay Fig of the Passeggio A | Syracuse | - | hold | - |
| 2026-12-13 | The Gros Tilleul de Samoëns | Samoëns | - | reject | - |
| 2026-12-13 | Indian Laurel Figs of Plaza del Prínci | Santa Cruz de Tenerife | - | hold | - |
| 2026-12-13 | Storkeegen in Jægerspris Nordskov | - | 268% girth | hold | - |
| 2026-12-13 | A tree in Kecamatan Sukawati | - | 66% girth | hold | - |
| 2026-12-13 | The Queens Giant | New York | - | hold | - |
| 2026-12-13 | The Yews by Summerhouse Lake | London | - | reject | - |
| 2026-12-13 | The Shamona Creek White Oak | Exton | - | hold | - |
| 2026-12-12 | The Ginkgo of Piazza Indipendenza | Verona | - | hold | - |
| 2026-12-12 | Olive | - | - | hold | - |
| 2026-12-12 | Black Poplar | - | - | hold | - |
| 2026-12-12 | BFEC0562-DD4E-42C5-B3CE-F2A869162196 | - | - | hold | - |
| 2026-12-12 | The Hollow Black Poplar of Brook | Brook | - | hold | - |
| 2026-12-12 | A tree in Hilversum | - | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** bernburg (6 times), australia (3 times), australia victoria (3 times), london (3 times), brighton (2 times), chicago (2 times), badajoz, ballarat, brisba, brisbane, buenos, cal, dropmore, eltham, imperia, melbourne, scarborough, αιγινα.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 3589 | 811 |
| map | 606 | 255 |
| unknown | 511 | 80 |
| my-trees | 189 | 69 |
| feed | 151 | 48 |
| profile | 47 | 5 |
| feed/person | 43 | 4 |
| discover/trending | 31 | 25 |
| discover/collection | 26 | 6 |
| link | 25 | 16 |
| discover/visitors | 24 | 12 |
| discover/species | 22 | 6 |

| Discover row | Taps | People |
|---|---:|---:|
| cities | 37 | 32 |
| trending | 32 | 25 |
| visitors | 24 | 12 |
| records | 21 | 17 |
| more-near-you | 14 | 7 |
| best | 12 | 8 |
| lists | 8 | 4 |
| species | 7 | 6 |
| islands | 3 | 3 |
| countries | 3 | 3 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-07 | 6 | 63 | 9.5% | 28.8 |
| 12-08 | 2 | 45 | 4.4% | 20.5 |
| 12-09 | 12 | 71 | 16.9% | 27.3 |
| 12-10 | 6 | 71 | 8.5% | 40.3 |
| 12-11 | 7 | 52 | 13.5% | 38.4 |
| 12-12 | 4 | 39 | 10.3% | 32.2 |
| 12-13 | 6 | 32 | 18.8% | 16.6 |
| 12-14 | 7 | 644 | 1.1% | 7.6 |
| 12-15 | 33 | 700 | 4.7% | 7.5 |
| 12-16 *partial* | 3 | 169 | 1.8% | 8.0 |
| **window** | **86** | **1886** | **4.6%** | |
- Top queries (10d): ancient trees app (i71, p1); ancient trees (i98, p6); ancient trees map (i2, p2); ancient trees near me (i8, p15); ancienttrees.app (i1, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-09 | 279 | 10 | 3.6% |
| 12-10 | 277 | 7 | 2.5% |
| 12-11 | 219 | 17 | 7.8% |
| 12-12 | 173 | 6 | 3.5% |
| 12-13 | 178 | 7 | 3.9% |
| 12-14 | 245 | 7 | 2.9% |
| 12-15 | - | - | 0.0% |
| **7 days** | **1371** | **54** | **3.9%** |
- Week before: 1802 impressions, 56 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-16T01:52 | 7.5 | 0 | 6 | 0 | - |
| 12-16T06:30 | 11.7 | 1 | 8 | 1 | Newlands Corner +1 |
| 12-16T09:11 | 5.1 | 0 | 5 | 0 | - |
| 12-16T11:10 | 15.0 | 4 | 7 | 1 | Gjerdrum +1, Holmestrand +1, Orkland +1, Varese +1, +1 more |
| 12-16T17:31 | 9.9 | 0 | 6 | 0 | Utrecht |
| 12-16T19:50 | 5.4 | 0 | 9 | 0 | - |
| 12-16T22:02 | 5.2 | 0 | 5 | 0 | - |
| **7 runs** | **60** | **5** | **46** | | |

- 5 of 7 produced no trees; 1 to 1 commands refused per run; last build that went live: 2h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- Night run log: fourth attempt, nothing to ship
- Night run log: third attempt, nothing for Linux to ship
- Night run log: second attempt, nothing for Linux to ship
- Night run log: rung 2 read, nothing for Linux to fix
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: Breda sequoia pin moved to where a reader put it
- Readers told their tree or photograph is live, after the deploy
- reader judge: the reader's own photographs on the Paris heart-leaved alder after their yes
- reader judge: Teos olive note check closed, already on the page
- Readers told their tree or photograph is live, after the deploy
- reader judge: bald cypress and broken willow at Central Park's Pool live, winter photo for the Osage oranges
- Record when each page last changed

**Reader photographs in a strip, live first, not yet looked at** (1)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 12-15 | The Furrowed Giant of Curtain Square | Melbourne | `sightings_publish.py --unstrip cfad9d96-f2c7-4897-97fc-35b7b815d270` |

Machine: 11 chain attempts yesterday, 11 got real work time (~159 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c44/i314); /app (c5/i46); /montreal (c3/i33); /munich (c3/i16); /glasgow (c3/i4)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'alte bäume in der nähe' (i2, p5)
    - 'ancestral trees' (i2, p12)
    - 'ancienttrees' (i2, p2)
    - 'ancienttrees.app' (i1, p1)
    - 'on android' (i1, p1)
    - 'abeto tree app' (i1, p9)
    - 'acient trees' (i1, p5)
    - 'alte bäume karte' (i1, p4)
    - and 1 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 322 | 28 | 111 | 0.34 | 2 |
| Not yet rich | 712 | 35 | 625 | 0.88 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 217 | 0.0% | 8.4 | 3.3% | duncan cedar (i197, p7) |
| fortingall | 0 | 181 | 0.0% | 11.3 | 2.0% | fortingall yew (i161, p9) |
| charleston | 0 | 159 | 0.0% | 8.9 | 3.0% | angel oak (i148, p7) |
| lisbon | 2 | 87 | 2.3% | 6.7 | 4.3% | treebis lisbup (i21, p7) |
| barcelona | 1 | 46 | 2.2% | 8.3 | 3.4% | trees in barcelona (i3, p13) |
| tenerife | 1 | 44 | 2.3% | 45.1 | 0.4% | el drago milenario (i4, p28) |
| malaga | 0 | 35 | 0.0% | 44.5 | 0.4% | árboles históricos de málaga (i17, p85) |
| montreal | 3 | 33 | 9.1% | 10.2 | 2.4% | - |
| paris | 1 | 33 | 3.0% | 6.8 | 4.2% | arbres paris (i1, p4) |
| berlin | 0 | 32 | 0.0% | 13.1 | 1.6% | berlin tree (i2, p4) |
| munich | 5 | 29 | 17.2% | 5.0 | 6.9% | edigna (i8, p7) |
| copenhagen | 0 | 29 | 0.0% | 15.0 | 1.2% | where can you find trees (i4, p17) |
| london | 0 | 28 | 0.0% | 17.1 | 1.0% | - |
| seville | 2 | 17 | 11.8% | 3.8 | 8.7% | - |
| amsterdam | 1 | 17 | 5.9% | 29.4 | 0.4% | lomanstraat (i2, p95) |
| derby | 0 | 15 | 0.0% | 53.4 | 0.4% | boab tree prison (i2, p66) |
| edinburgh | 0 | 15 | 0.0% | 6.9 | 4.1% | old tree near me (i1, p11) |
| kyoto | 1 | 13 | 7.7% | 4.5 | 7.5% | - |
| fukuoka | 0 | 13 | 0.0% | 6.2 | 4.8% | kushida shrine ginkgo tree (i2, p8) |
| venice | 1 | 12 | 8.3% | 12.8 | 1.6% | venice tree (i2, p7) |
| rumskulla | 0 | 11 | 0.0% | 27.3 | 0.5% | rumskulla oak (i3, p21) |

- Plus 240 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, palermo, oahu, tokyo, new-york, brussels.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 21 people in 7 days, 4 of them got in afterwards.

## 2026-12-15 (previous UTC day)

**Today: 8 tree submissions and 3 feedback reports arrived yesterday (975 submissions of every kind in all); 62 accounts were opened yesterday (2215 accounts in all).**

**North star: 531 people have uploaded a tree or photo of their own (+53 this week); 111 of them did it on more than one day (+17). 1030 of 5529 trees have a photograph of their own (+91 this week); 692 only a stock photo, 3807 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 109 | 95 |
| ... of which from search | every search engine | 20 | 18 |
| ... from Google | Google's recovery | 13 | 13 |
| ... from Bing | Bing | 1 | 0 |
| Website visitors who came back | people who stay | 45 | 43 |
| App downloads, iPhone (first-time) | people | 143 | 474 |
| App downloads, Android (new phones) | people | 809 | 20 |
| New accounts | people | 858 | 82 |
| Phones back within 30 days | people who stay | 330 of 1033 | 7 of 14 |
| Trees saved to Want to go | intent | 127 | 75 |
| Trees collected | goal 1: stood at a tree | 124 | 113 |
| Readers' contributions | data: trees, photos, corrections | 176 | 177 |
| Worth-it votes | one tap, not a contribution | 46 | 39 |
| Shares (app and web) | word of mouth, since 10-30 | 152 | 103 |
| Visits from a shared link | what sharing brings | 25 | 11 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 616 | ... | ... | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |

**Quality**: Web orange, iOS orange, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | green | red: Android build failure on main |
| Live | orange: 2 new error type(s), first "ReferenceError: maplibregl is not defined" in inline | green | green |
| Open bugs | green | orange: 1 open, 1 found by people | orange: 2 open, 2 found by people |

**Plus question** (23 answers, 0 new; 11 asked to be told; 13 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 10 |
| Seasonal alerts when trees are at their best | 9 |
| A richer log of every tree you've collected | 9 |
| Something else | 7 |
| Download offline maps | 4 |

**Fixed since 3 Dec: 15.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 16 Dec | Android | Android: without signal Profile said No trees yet over eight trees and the block list emptied | our test walk | yes |
| 16 Dec | Android | Android: the camera picture lay over its close button on a 16:9 phone | our test walk | yes |
| 16 Dec | Android | Android: tab names and the route button cut off in other languages with large text on a small phone | our test walk | yes |
| 16 Dec | Android | Android: a save that did not reach the server still said Added to Want to visit | our test walk | yes |
| 16 Dec | Android | Android: a tap within a quarter second after a sheet starts closing left an invisible window that took every tap and Back until the app w... | our test walk | yes |
| 16 Dec | Android | Android: Back on a page over a raised Profile sheet did nothing, and a hidden tab could take Back | our test walk | yes |
| 16 Dec | Android | Android: clock and battery black on dark when the app's appearance differs from the phone's | our test walk | yes |
| 15 Dec | Web | Help us place this pin on a tree page opened Edit tree's pin dialog, so the report reached us as 'undefined (undefined)', 0 m, no city | a person | yes |
| 15 Dec | Android | A reader's added tree vanishes from their own map and list between the judge publishing it (sighting gets tree_id, status published) and... | a person | yes |
| 15 Dec | Web | On the map a click on the search field opened nothing: the list opened on focus only, and its late close after a blur also hit a field en... | a person | yes |
| 14 Dec | iPhone | Feed: posts sent through the website's form or by mail (key tip-<n> or tree:<id>) had no heart; 51 of 1085 posts, on iOS, Android and the... | a person | yes |
| 14 Dec | iPhone | A magnified photo in the full-screen viewer pans without limit until only black is left (Android the same) | a person | yes |

And 3 more (data/code-audit.json, data/crash-fixes.json).

**New ambassadors yesterday: 1.** roy m. (Franklin, Tennessee). Each got the mail and the badge automatically; 83 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (5; everything else handled and recorded, 168 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2431 | your call | Owners' age and the estate's visiting facts put on the Freixo do Meio olive's page; the thanks and praise left for Hidde, suggested reply in drafts |
| feedback 2439 | your call | Mail reply on the Brook poplar: offers more veteran oaks, asks what its girth means for age, declines ambassador as moving away; girth already on the page; suggested answer in drafts/reply-reader-2439-2026-12-12.md |
| feedback 2530 | your call | Perth ambassador's reply to the Looking after mail; her Toodyay tree went live minutes after she wrote, so it had not shown yet. Suggested answer in drafts/reply-reader-2530-2026-12-14.md |
| feedback 2550 | your call | A question whether the dune pine he sent is the kind of tree we want; it is live, suggested answer with the standard definition and an ask for the path in drafts/reply-reader-2550-2026-12-14.md |
| feedback 2588 | your call | Battle visibility line dropped from the oak's story and context (3 km off, creek level); pin kept, no spot given; photo stays spring by its bare crown; leaderboards filed in PRODUCT_TODO; reply drafted in drafts/reply-reader-2588-2026-12-15.md |

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar; Google's newest day is still filling)

*Arriving*

| | 12-09 | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 9 | 18 | 18 | 20 | 38 | 27 | 18 | **148** |
| Google clicks | 12 | 6 | 7 | 4 | 6 | 7 | 32 | **74** |
| Bing clicks | 10 | 7 | 17 | 6 | 7 | 7 | – | **54** |
| iPhone downloads | 24 | 18 | 15 | 13 | 11 | 25 | – | **106** |
| Android first opens | 3 | 3 | 3 | 127 | 451 | 206 | 48 | **841** |
| New accounts | 4 | 12 | 7 | 130 | 426 | 217 | 62 | **858** |

*Using*

| | 12-09 | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| iPhone app phones | 188 | 171 | 162 | 186 | 187 | 159 | 152 | **987** |
| Android app phones | 8 | 8 | 7 | 133 | 496 | 273 | 99 | **885** |
| Trees opened in the app | 288 | 249 | 293 | 768 | 1988 | 1211 | 521 | **5318** |
| Saves | 6 | 11 | 3 | 11 | 71 | 16 | 9 | **127** |
| Trees collected | 3 | 3 | 6 | 10 | 14 | 7 | 7 | **50** |

*Giving*

| | 12-09 | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| New trees added | 3 | 6 | 5 | 12 | 24 | 9 | 8 | **67** |
| Website photos | 0 | 8 | 0 | 0 | 0 | 0 | 0 | **8** |
| iPhone photos | 7 | 15 | 14 | 8 | 18 | 1 | 16 | **79** |
| Android photos | 0 | 0 | 0 | 10 | 20 | 12 | 4 | **46** |
| Tree notes | 3 | 6 | 4 | 6 | 11 | 4 | 5 | **39** |
| Photo likes | 14 | 10 | 2 | 16 | 22 | 13 | 1 | **78** |
| Ambassador asks | 0 | 0 | 0 | 0 | 0 | 1 | 0 | **1** |

*Telling us*

| | 12-09 | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | 12-15 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 0 | 1 | 0 | 1 | 0 | **2** |
| Correction on a tree | 2 | 1 | 0 | 2 | 0 | 0 | 0 | **5** |
| Pin moved | 0 | 0 | 0 | 0 | 1 | 0 | 1 | **2** |
| Report on a tree | 0 | 0 | 0 | 1 | 1 | 1 | 3 | **6** |
| Could not tell which tree | 0 | 0 | 0 | 0 | 2 | 0 | 0 | **2** |
| Worth-it votes | 3 | 3 | 1 | 6 | 20 | 11 | 2 | **46** |
| App Store reviews | 0 | 0 | 0 | 1 | 0 | 0 | 0 | **1** |
| Play Store reviews | 1 | 0 | 0 | 1 | 1 | 2 | 0 | **5** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.

**Trees readers sent, for you to inspect** (8 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-14 | A | Ginkgo a Florence | - | Ginkgo | - | hold | - |
| 2026-12-14 | A | Livia's tree | - | Magnolia × soulangeana | - | hold | - |
| 2026-12-13 | B | A tree in Lexington | - | - | - | hold | - |
| 2026-12-13 | C | Pedunculate Oak | - | Pedunculate Oak | - | hold | - |
| 2026-12-13 | D | Aleppo Pine | - | Aleppo Pine | - | hold | - |
| 2026-12-13 | D | Black Poplar | - | Black Poplar | - | hold | - |
| 2026-12-12 | ? | The Ginkgo of Piazza Indipendenza | Verona | Ginkgo (Ginkgo biloba) | - | hold | - |
| 2026-12-11 | E | - | Valencia | - | - | hold | - |
- From 5 readers: reader A 2, reader D 2, reader B 1, reader C 1, reader E 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-15)

- 12-16: the session start said the morning package (ochtendpakket, qa, pers) was missing, and iOS has failed on its schedule three times in a row (the 2.7h-old run is green).
- 12-15: the daily task "publish-held-trees-daily" can be switched off under Scheduled; new trees go straight into the app, so nothing waits for it.
- 12-15: build number 51 to 52, the archive, a short try on his own iPhone, and the upload. ios.yml on main must be green first.
- 12-15: the Mac night shift missed them.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-14 | D |  | ? | a reader's photograph, published | not live yet |
| 12-14 | F | The Bentley Sycamore | Meadville | a reader's photograph, published | [live](https://ancienttrees.app/meadville/bentley-sycamore) |
| 12-14 | G |  | ? | a reader's photograph, published | not live yet |
| 12-14 | H | The Cadzow Oaks | Glasgow | a reader's photograph, published | [live](https://ancienttrees.app/glasgow/cadzow-oaks) |
| 12-14 | I |  | ? | a reader's photograph, published | not live yet |
| 12-14 | J | The Caucasian Wingnut of Allegade | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/caucasian-wingnut-of-allegade) |
| 12-14 | K |  | ? | a reader's photograph, published | not live yet |
| 12-14 | L | The Pair at the Edge of the Wood | Copenhagen | a reader's photograph, published | [live](https://ancienttrees.app/copenhagen/pair-at-the-edge-of-the-wood) |
| 12-14 | M | The Ancient Yews of Kingley Vale | Kingley Vale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kingley-vale/ancient-yews-of-kingley-vale) |
| 12-14 | N | The Leaning Camphor of the Shiroyama Car Park | Kagoshima | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kagoshima/leaning-camphor-of-the-shiroyama-car-park) |
| 12-14 | N | The Nakama Banyan Gate | Yakushima | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/yakushima/nakama-banyan-gate) |
| 12-15 | O |  | ? | a reader's photograph, published | not live yet |
| 12-15 | P | The Furrowed Giant of Curtain Square | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/furrowed-giant-of-curtain-square) |
| 12-15 | Q | The Baobab in the Field at Orchha | Orchha | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/orchha/baobab-in-the-field-at-orchha) |
| 12-15 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-15 | R |  | ? | a reader's photograph, published | not live yet |
| 12-15 | S | The Stonewall Fig of Ka Wai Man Road | Hong Kong | a reader's photograph, published | [live](https://ancienttrees.app/hong-kong/stonewall-fig-of-ka-wai-man-road) |
| 12-15 | S | The Stone Wall Trees of Forbes Street | Hong Kong | a reader's photograph, published | [live](https://ancienttrees.app/hong-kong/stone-wall-trees-of-forbes-street) |
| 12-15 | T | The Date Palm of the Ninth of April Garden | Lisbon | a reader's photograph, published | [live](https://ancienttrees.app/lisbon/date-palm-of-the-ninth-of-april-garden) |
| 12-15 | I |  | ? | a reader's photograph, published | not live yet |
| 12-15 | U |  | ? | a reader's photograph, published | not live yet |
| 12-15 | V |  | ? | a reader's photograph, published | not live yet |
| 12-15 | W | The Chartwell Sequoia | Westerham | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/westerham/chartwell-sequoia) |
| 12-15 | W | The Chartwell Sequoia | Westerham | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/westerham/chartwell-sequoia) |
| 12-15 | W | The Chartwell Sequoia | Westerham | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/westerham/chartwell-sequoia) |
| 12-15 | O | The Battle of Franklin Osage Orange | Franklin, Tennessee | a reader's photograph, published | [live](https://ancienttrees.app/franklin-tennessee/battle-of-franklin-osage-orange) |
| 12-15 | X | The Meoto Kusu | Tokyo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tokyo/meoto-kusu) |
| 12-15 | O | The Wise Old Oak | Franklin, Tennessee | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/franklin-tennessee/wise-old-oak) |
| 12-15 | O | The Wise Old Oak | Franklin, Tennessee | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/franklin-tennessee/wise-old-oak) |
| 12-15 | Y |  | ? | a reader's photograph, published | not live yet |
| 12-15 | O | The Wise Old Oak | Franklin, Tennessee | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/franklin-tennessee/wise-old-oak) |
| 12-16 | O | The Birthing Tree | McMinnville | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/mcminnville/birthing-tree) |
| 12-14 | Z | lar_001 (The Dikke Boom of Verwolde) | Laren, Gelderland | a reader's feedback changed the page | - |
| 12-15 | A1 | undefined (undefined) | - | a reader's correction changed the page | - |
- From 23 readers: reader O 6, reader W 3, reader I 2, reader N 2, reader Q 2, reader S 2, reader A1 1, reader D 1, reader F 1, reader G 1, reader H 1, reader J 1, reader K 1, reader L 1, reader M 1, reader P 1, reader R 1, reader T 1, reader U 1, reader V 1, reader X 1, reader Y 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-14 | FE53F8A1-148A-4122-82B6-39E2C363AFD5 | Cranleigh | - | lead | - |
| 2026-12-14 | The Moreton Bay Fig of the Passeggio A | Syracuse | - | hold | - |
| 2026-12-13 | The Gros Tilleul de Samoëns | Samoëns | - | reject | - |
| 2026-12-13 | Indian Laurel Figs of Plaza del Prínci | Santa Cruz de Tenerife | - | hold | - |
| 2026-12-13 | Storkeegen in Jægerspris Nordskov | - | 268% girth | hold | - |
| 2026-12-13 | A tree in Kecamatan Sukawati | - | 66% girth | hold | - |
| 2026-12-13 | The Queens Giant | New York | - | hold | - |
| 2026-12-13 | The Yews by Summerhouse Lake | London | - | reject | - |
| 2026-12-13 | The Shamona Creek White Oak | Exton | - | hold | - |
| 2026-12-12 | The Ginkgo of Piazza Indipendenza | Verona | - | hold | - |
| 2026-12-12 | Olive | - | - | hold | - |
| 2026-12-12 | Black Poplar | - | - | hold | - |
| 2026-12-12 | BFEC0562-DD4E-42C5-B3CE-F2A869162196 | - | - | hold | - |
| 2026-12-12 | The Hollow Black Poplar of Brook | Brook | - | hold | - |
| 2026-12-12 | A tree in Hilversum | - | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** london (21 times), united (17 times), australia (14 times), rome (12 times), bernburg (11 times), lisbon (8 times), spain (8 times), totteridge (6 times), bern (4 times), english oak (4 times), florida (4 times), totteridge yew (3 times), madrid (2 times), stockholm (2 times), wunstorf (2 times), brat, bristol, cze, indonesia, kosice.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 3523 | 803 |
| map | 606 | 251 |
| unknown | 427 | 63 |
| my-trees | 190 | 69 |
| feed | 141 | 48 |
| feed/person | 46 | 4 |
| profile | 35 | 5 |
| discover/trending | 27 | 24 |
| discover/collection | 23 | 5 |
| discover/visitors | 23 | 11 |
| link | 22 | 14 |
| map/species | 17 | 10 |

| Discover row | Taps | People |
|---|---:|---:|
| cities | 37 | 31 |
| trending | 28 | 24 |
| visitors | 23 | 11 |
| records | 19 | 16 |
| more-near-you | 13 | 6 |
| best | 12 | 8 |
| lists | 7 | 3 |
| species | 6 | 5 |
| countries | 3 | 3 |
| islands | 2 | 2 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-06 | 15 | 65 | 23.1% | 23.7 |
| 12-07 | 6 | 63 | 9.5% | 28.8 |
| 12-08 | 2 | 45 | 4.4% | 20.5 |
| 12-09 | 12 | 71 | 16.9% | 27.3 |
| 12-10 | 6 | 71 | 8.5% | 40.3 |
| 12-11 | 7 | 52 | 13.5% | 38.4 |
| 12-12 | 4 | 39 | 10.3% | 32.2 |
| 12-13 | 6 | 32 | 18.8% | 16.6 |
| 12-14 | 7 | 644 | 1.1% | 7.6 |
| 12-15 *partial* | 32 | 599 | 5.3% | 7.4 |
| **window** | **97** | **1681** | **5.8%** | |
- Top queries (10d): ancient trees app (i86, p1); ancient trees (i85, p7); ancient trees map (i2, p2); ancient trees near me (i2, p6); ancienttrees.app (i2, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-09 | 279 | 10 | 3.6% |
| 12-10 | 277 | 7 | 2.5% |
| 12-11 | 219 | 17 | 7.8% |
| 12-12 | 173 | 6 | 3.5% |
| 12-13 | 178 | 7 | 3.9% |
| 12-14 | 245 | 7 | 2.9% |
| 12-15 | - | - | 0.0% |
| **7 days** | **1371** | **54** | **3.9%** |
- Week before: 1802 impressions, 56 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-15T11:10 | 4.5 | 0 | 6 | 0 | - |
| 12-15T13:10 | 2.5 | 0 | 4 | 0 | Wellington Somerset |
| 12-15T15:10 | 6.0 | 1 | 5 | 0 | Copenhagen +1, Bradford On Avon |
| 12-15T17:11 | 2.5 | 0 | 4 | 0 | Akaroa |
| 12-15T19:12 | 10.0 | 3 | 6 | 0 | Christchurch +2, Waitangi +1 |
| 12-16T01:52 | 7.5 | 0 | 6 | 0 | - |
| 12-16T06:30 | 11.7 | 1 | 8 | 1 | Newlands Corner +1 |
| 12-16T09:11 | 5.1 | 0 | 5 | 0 | - |
| **8 runs** | **50** | **5** | **44** | | |

- 5 of 8 produced no trees; 1 to 1 commands refused per run; last build that went live: 0h ago.

**What they made**

- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Newlands Corner yew: say where it stands, not how the pin was taken
- Newlands Corner: a reader's yew live (nyw_001, GPS at the tree); Albert Park figs held
- iOS: test for a published tree not yet in the feed (Perth count); bug row records the test
- iOS: a published tree the phone's feed does not carry yet is not placed by the nearest tree of ours at any distance (Perth count 13/14)
- iOS: the Collected tile's tags stop growing at xxxLarge so the city tag no longer meets Pending at the largest text size
- Revert "smoke: give the test the service key so its one retry of an ended test session can run"
- smoke: give the test the service key so its one retry of an ended test session can run
- Record when each page last changed
- reader judge: McMinnville's oak is the Birthing Tree (state registry, marker 15 m from the pin); old slug redirects
- Compliance review: 0 new finding(s)
- Fresh-eyes review: 2 finding(s)
- Log: fourth attempt, shelf empty; signed-in walk failure noted

**Reader photographs in a strip, live first, not yet looked at** (1)

| Day | Tree | Where | Undo |
|---|---|---|---|
| 12-15 | The Furrowed Giant of Curtain Square | Melbourne | `sightings_publish.py --unstrip cfad9d96-f2c7-4897-97fc-35b7b815d270` |

Machine: 12 chain attempts yesterday, 12 got real work time (~102 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c55/i301); /app (c5/i42); /montreal (c4/i34); /munich (c3/i14); /glasgow (c3/i4)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'non la trovo' (i3, p1)
    - 'ancienttrees.app' (i2, p1)
    - 'alte bäume in der nähe' (i2, p5)
    - 'ancestral trees' (i2, p12)
    - 'on android' (i1, p1)
    - 'abeto tree app' (i1, p9)
    - 'acient trees' (i1, p5)
    - 'alte bäume karte' (i1, p4)
    - and 1 more

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 320 | 25 | 107 | 0.33 | 1 |
| Not yet rich | 705 | 29 | 507 | 0.72 | 2 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| olympic-national-park | 0 | 159 | 0.0% | 9.3 | 2.8% | duncan cedar (i138, p7) |
| charleston | 0 | 146 | 0.0% | 9.0 | 3.0% | angel oak (i135, p7) |
| fortingall | 0 | 145 | 0.0% | 11.3 | 2.0% | fortingall yew (i127, p9) |
| lisbon | 2 | 83 | 2.4% | 7.7 | 3.6% | treebis lisbup (i21, p7) |
| tenerife | 0 | 44 | 0.0% | 46.6 | 0.4% | el drago milenario (i4, p28) |
| barcelona | 1 | 41 | 2.4% | 8.3 | 3.3% | trees in barcelona (i3, p13) |
| montreal | 4 | 34 | 11.8% | 10.0 | 2.5% | - |
| paris | 1 | 30 | 3.3% | 12.0 | 1.8% | paris trees (i2, p84) |
| malaga | 0 | 30 | 0.0% | 48.8 | 0.4% | árboles históricos de málaga (i16, p86) |
| berlin | 0 | 29 | 0.0% | 13.8 | 1.4% | berlin tree (i2, p4) |
| munich | 5 | 27 | 18.5% | 5.0 | 7.0% | edigna (i8, p7) |
| london | 0 | 25 | 0.0% | 18.2 | 0.9% | - |
| copenhagen | 0 | 22 | 0.0% | 15.5 | 1.2% | trees in copenhagen (i3, p21) |
| derby | 0 | 17 | 0.0% | 54.5 | 0.4% | derby boab tree (i4, p58) |
| seville | 2 | 16 | 12.5% | 3.6 | 9.1% | - |
| amsterdam | 1 | 15 | 6.7% | 32.2 | 0.4% | lomanstraat (i2, p95) |
| fukuoka | 0 | 13 | 0.0% | 6.2 | 4.8% | kushida shrine ginkgo tree (i2, p8) |
| edinburgh | 0 | 13 | 0.0% | 7.8 | 3.6% | old tree near me (i1, p11) |
| venice | 1 | 11 | 9.1% | 13.3 | 1.5% | venice tree (i1, p7) |
| kyoto | 1 | 11 | 9.1% | 4.3 | 7.7% | - |
| sources | 0 | 11 | 0.0% | 41.7 | 0.4% | - |

- Plus 239 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, bath, rome, palermo, oahu, tokyo, new-york, brussels.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 19 people in 7 days, 4 of them got in afterwards.

## Weekly analysis 2026-12-15

Twentieth weekly analysis. Reads 12-07 to 12-13 against 11-30 to 12-06, from the 12-14 daily entry (Google's last two days are partial or lagging; Apple's 12-14 is not in; Bing's 12-13 and 12-14 are empty).

**Scorecard**

| Week | Google impr. | Google clicks | CTR | Bing impr. / clicks | Visitors (GA, new) | From Google | iPhone downloads | Android new phones | New accounts | Saves | Readers' contributions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 11-30 to 12-06 | 342 | 72 | 21% | 1,387 / 43 | 205 | 19 | 506 | 25 | 90 | 127 | 194 |
| 12-07 to 12-13 | 373 | 43 | 12% | 1,210 / 48 (5 days) | 127 | 15 | 172 | 598 | 807 | 130 | 180 |

Per day (12-08 to 12-14), new accounts 11 / 4 / 12 / 7 / 130 / 426 / 217; Android new phones 2 / 3 / 3 / 3 / 127 / 451 / 206; saves 12 / 6 / 11 / 3 / 11 / 71 / 16; Google clicks 12-07 to 12-13: 6 / 2 / 12 / 6 / 7 / 4 / 6. Device and per-visit ratios are not in the entries, so none is claimed. Ratios that can be read: saves per new account fell from 1.4 (127 on 90) to 0.16 (130 on 807), and trees opened per app phone is about 2.7 (5,053 on 1,877).

**Outreach yield** (data/mail-yield.json, mailbox read true, built 12-15; weeks keyed by the Monday of our first mail; week before last = 11-30)

| Group | Mailed, week of 11-30 | Answered of those | Mailed, total | Answered, total | Rate | Linked |
|---|---:|---:|---:|---:|---:|---:|
| archive | 0 | 0 | 27 | 7 | 26% | 0 |
| nature | 2 | 0 | 86 | 8 | 9% | 1 |
| guide | 2 | 0 | 48 | 2 | 4% | 1 |
| source | 0 | 0 | 64 | 9 | 14% | 0 |
| press | 23 | 0 | 336 | 15 | 4% | 0 |
| tourism | 0 | 0 | 20 | 6 | 30% | 0 |
| garden | 0 | 0 | 97 | 11 | 11% | 0 |
| society | 0 | 0 | 149 | 25 | 17% | 1 |
| council | 0 | 0 | 61 | 10 | 16% | 0 |
| other | 105 | 8 | 3,390 | 168 | 5% | 2 |

The week of 11-30 sent 132 mails and 8 answered (6%). The week of 12-07 sent 1,105 (other 1,026, press 58, nature 1, guide 1, council 1; the Android wave 3 mail of 12-13 sits inside it) and 20 answered so far, too young to judge. The week of 12-14 has 70 so far (press 47, 2 answers). Links stay at five in all, none new for four weeks. Press: 336 mails, 15 answers, 0 links.

**What moved:**
1. The Android launch, not search, drove the week: 598 new Android phones and 807 accounts, most of them on 12-12 to 12-14 after our own wave 3 mail (1,874 sent 12-13). The UK took 235 new phones on 12-13 against a normal 5; the digest traces it to that mail.
2. Those accounts hardly engage: saves 130 (flat on 127), trees collected 51 in 7 days, on 1,877 app phones. Phones back within 30 days 3 of 16 (8 of 15 before): small base, direction down.
3. Google is at the floor: 43 clicks on 373 impressions, daily clicks 2 to 12, brand queries only ("ancient trees app" 81 of 758 impressions in 10 days at position 1, "ancient trees" position 8). No tree query appears. Bing 1,210 impressions and 48 clicks over five days, against 1,831 and 59 for the week before.
4. Readers' contributions held: 180 against 194 (72 trees, 78 iPhone photos, 43 Android photos, 42 of them on the three launch days). People who uploaded: 526 (+55 on the week), 105 on more than one day (+18); 1,013 of 5,479 trees have a photograph of their own (+64).
5. New website visitors fell to 127 (205 before), 15 from Google. iOS and Android next-version lights are red (build failure on main), the web live light orange (a new TypeError on `indexOf` in an inline script).

**Suggestions, ranked:**
1. **[run]** Fix the red builds on main and the new web error. iOS and Android both show a build failure and the web has a new error type; the 598 Android phones are exactly who meets them. Rung-2 work, health.py already rings.
2. **[run]** Read the Android wave 3 cohort at day 7 (PostHog): of 807 new accounts, how many opened on a second day, saved or sent a photo. Saves per account of 0.16 against 1.4 says the wave bought phones, not use; this decides whether a wave 4 is worth the same mail.
3. **[FOR HIDDE]** Outreach by yield: 3,390 "other" mails gave 168 answers (5%) and 2 links; archive (26%), tourism (30%) and society (17%) answer far better on 20 to 149 mails each. Press is 336 mails, 4% answered, 0 links. Decide whether the press machine keeps its volume or the effort goes to archive and society asks (photographs unique to us are what puts a page in Google, per the reader cut).
4. **[sessie]** Four feedback rows wait on him (2431, 2439, 2530, 2550), each with a reply drafted, plus 8 readers' trees to inspect; one is a Perth ambassador mid-conversation. Readers are the line that grows steadily, so answer them first.
5. **[run]** Search-term gaps from the 12-14 list: indonesia (2), brisb, buenos, ekero, haili street kamani, islington, pitts, somer, stoke, wageningen. Check each against data/cities, leads and register scouting; Australia and the Netherlands are open or focus countries with Android spikes (23 and 18 phones on 12-14).

**Watch next week:** whether new accounts fall back under 20 a day and saves and photos per account hold; Android photos after the launch days (42 in 3 days); answers to the week of 12-07's 1,105 mails; the three red lights back to green.

## 2026-12-14 (previous UTC day)

**Today: 9 tree submissions and an ambassador request for Perth and 7 feedback reports arrived yesterday (964 submissions of every kind in all); 217 accounts were opened yesterday (2137 accounts in all).**

**North star: 526 people have uploaded a tree or photo of their own (+55 this week); 105 of them did it on more than one day (+18). 1013 of 5479 trees have a photograph of their own (+64 this week); 672 only a stock photo, 3794 none.**

**Where did they come from?** (a country far above its normal day, and Google Alerts)

- **United Kingdom: 86 new phones** (normally 5); website 9 new (normally 1). Source: the tail of 2026-12-13's spike (our own Android launch mail, wave 3: 1,874 sent on 2026-12-13 through Resend (LOG.md 2026-12-13; 437 new Android phones in two days). Chrome was unreachable for an Instagram/Facebook check; one web search found no new outlet).
- **Australia: 23 new phones** (normally 3); website 3 new (normally 0). Source: the tail of 2026-12-13's spike (our own Android launch mail, wave 3: 1,874 sent on 2026-12-13 through Resend (LOG.md 2026-12-13; 437 new Android phones in two days). Chrome was unreachable for an Instagram/Facebook check; one web search found no new outlet).
- **Netherlands: 18 new phones** (normally 3); website 1 new (normally 1). Source: the tail of 2026-12-13's spike (our own Android launch mail, wave 3: 1,874 sent on 2026-12-13 through Resend (LOG.md 2026-12-13; 437 new Android phones in two days). Chrome was unreachable for an Instagram/Facebook check; one web search found no new outlet).

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 111 | 127 |
| ... of which from search | every search engine | 17 | 21 |
| ... from Google | Google's recovery | 8 | 15 |
| ... from Bing | Bing | 1 | 2 |
| Website visitors who came back | people who stay | 39 | 52 |
| App downloads, iPhone (first-time) | people | 172 | 523 |
| App downloads, Android (new phones) | people | 598 | 22 |
| New accounts | people | 807 | 85 |
| Phones back within 30 days | people who stay | 3 of 16 | 7 of 16 |
| Trees saved to Want to go | intent | 130 | 113 |
| Trees collected | goal 1: stood at a tree | 138 | 99 |
| Readers' contributions | data: trees, photos, corrections | 180 | 169 |
| Worth-it votes | one tap, not a contribution | 50 | 37 |
| Shares (app and web) | word of mouth, since 10-30 | 165 | 82 |
| Visits from a shared link | what sharing brings | 23 | 19 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 616 | ... | ... | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |

**Quality**: Web orange, iOS red, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | red: Android build failure on main |
| Live | orange: 1 new error type(s), first "TypeError: undefined has no property 'indexOf'" in inline | green | green |
| Open bugs | green | green | orange: 3 open, 3 found by people |

**Plus question** (23 answers, 2 new; 11 asked to be told; 13 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 10 |
| Seasonal alerts when trees are at their best | 9 |
| A richer log of every tree you've collected | 9 |
| Something else | 7 |
| Download offline maps | 4 |

**Fixed since 3 Dec: 8.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 14 Dec | iPhone | Feed: posts sent through the website's form or by mail (key tip-<n> or tree:<id>) had no heart; 51 of 1085 posts, on iOS, Android and the... | a person | yes |
| 14 Dec | iPhone | A magnified photo in the full-screen viewer pans without limit until only black is left (Android the same) | a person | yes |
| 14 Dec | iPhone | People you may know in the Feed empty for anyone following 30+: the app sent the follow list as suggested_more skip, which the server cap... | a person | yes |
| 14 Dec | Web | People you may know missing in the web Feed grid on 4 columns: it waited for 24 photographs, the first page shows about 20, so it went in... | a person | yes |
| 14 Dec | Android | Android build 13: swiping a tapped pin's card up pushed the tree page in from the right instead of rising it out of the card in the same... | a person | yes |
| 13 Dec | iPhone | Android tree page: tapping the small map, then tapping the map again to open it bigger, turns the whole screen white for a moment (tester... | a person | yes |
| 13 Dec | iPhone | Android Feed > Nearby: the header with buttons hides on scrolling down, but comes back jerky and rushed on scrolling up (tester by mail,... | a person | yes |
| 13 Dec | iPhone | A library photo whose Photos-asset location (iOS) or EXIF GPS (Android) is a cleared 0,0 is sent as a photo GPS fix, so the reader's tree... | code review | yes |

**New ambassadors yesterday: 1.** Amy W (Perth). Each got the mail and the badge automatically; 86 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (4; everything else handled and recorded, 166 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2431 | your call | Owners' age and the estate's visiting facts put on the Freixo do Meio olive's page; the thanks and praise left for Hidde, suggested reply in drafts |
| feedback 2439 | your call | Mail reply on the Brook poplar: offers more veteran oaks, asks what its girth means for age, declines ambassador as moving away; girth already on the page; suggested answer in drafts/reply-reader-2439-2026-12-12.md |
| feedback 2530 | your call | Perth ambassador's reply to the Looking after mail; her Toodyay tree went live minutes after she wrote, so it had not shown yet. Suggested answer in drafts/reply-reader-2530-2026-12-14.md |
| feedback 2550 | your call | A question whether the dune pine he sent is the kind of tree we want; it is live, suggested answer with the standard definition and an ask for the path in drafts/reply-reader-2550-2026-12-14.md |

Reader judge: 52 agent minutes yesterday, 290 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

*Arriving*

| | 12-08 | 12-09 | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 14 | 9 | 18 | 18 | 20 | 38 | 27 | **144** |
| iPhone downloads | 37 | 24 | 18 | 15 | 13 | 11 | – | **118** |
| Android downloads | 2 | 3 | 3 | 3 | 127 | 451 | 206 | **795** |
| iPhone deletions | 6 | 4 | 2 | 4 | 5 | 5 | – | **26** |
| New accounts | 11 | 4 | 12 | 7 | 130 | 426 | 217 | **807** |

*Using*

| | 12-08 | 12-09 | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| App phones | 216 | 195 | 179 | 169 | 319 | 683 | 432 | **1877** |
| Trees opened in the app | 256 | 288 | 249 | 293 | 768 | 1988 | 1211 | **5053** |
| Saves | 12 | 6 | 11 | 3 | 11 | 71 | 16 | **130** |
| Trees collected | 8 | 3 | 3 | 6 | 10 | 14 | 7 | **51** |

*Giving*

| | 12-08 | 12-09 | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Trees sent | 13 | 3 | 6 | 5 | 12 | 24 | 9 | **72** |
| Website photos | 3 | 0 | 8 | 0 | 0 | 0 | 0 | **11** |
| iPhone photos | 15 | 7 | 15 | 14 | 8 | 18 | 1 | **78** |
| Android photos | 1 | 0 | 0 | 0 | 10 | 20 | 12 | **43** |
| Tree notes | 1 | 1 | 2 | 0 | 4 | 4 | 1 | **13** |
| Photo likes | 9 | 14 | 10 | 2 | 16 | 22 | 13 | **86** |
| Ambassador asks | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |

*Telling us*

| | 12-08 | 12-09 | 12-10 | 12-11 | 12-12 | 12-13 | 12-14 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Feedback | 0 | 0 | 0 | 0 | 1 | 0 | 1 | **2** |
| Correction on a tree | 0 | 2 | 1 | 0 | 2 | 0 | 0 | **5** |
| Pin moved | 1 | 0 | 0 | 0 | 0 | 1 | 0 | **2** |
| Report on a tree | 0 | 0 | 0 | 0 | 1 | 1 | 1 | **3** |
| Could not tell which tree | 0 | 0 | 0 | 0 | 0 | 2 | 0 | **2** |
| Worth-it votes | 6 | 3 | 3 | 1 | 6 | 20 | 11 | **50** |
| App Store reviews | 0 | 0 | 0 | 0 | 1 | 0 | 0 | **1** |
| Play Store reviews | 0 | 1 | 0 | 0 | 1 | 1 | 2 | **5** |

- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- iPhone deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (8 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-14 | A | Ginkgo a Florence | - | Ginkgo | - | hold | - |
| 2026-12-14 | A | Livia's tree | - | Magnolia × soulangeana | - | hold | - |
| 2026-12-13 | B | A tree in Lexington | - | - | - | hold | - |
| 2026-12-13 | C | Pedunculate Oak | - | Pedunculate Oak | - | hold | - |
| 2026-12-13 | D | Aleppo Pine | - | Aleppo Pine | - | hold | - |
| 2026-12-13 | D | Black Poplar | - | Black Poplar | - | hold | - |
| 2026-12-12 | ? | The Ginkgo of Piazza Indipendenza | Verona | Ginkgo (Ginkgo biloba) | - | hold | - |
| 2026-12-11 | E | - | Valencia | - | - | hold | - |
- From 5 readers: reader A 2, reader D 2, reader B 1, reader C 1, reader E 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-14)

- 12-14: next build carries the fix for the drifting photo (iOS and Android).
- 12-14: the morning package (ochtendpakket, qa, pers) was reported missing at session start; the Mac's night shift owns it, this run could not run it. Two Dependabot branches (supabase-js 2.120.0, astro 7.4.14) are still unmerged.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-13 | F |  | ? | a reader's photograph, published | not live yet |
| 12-13 | G | The Gros Tilleul de Samoëns | Samoëns | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/samoens/gros-tilleul-de-samoens) |
| 12-13 | H |  | ? | a reader's photograph, published | not live yet |
| 12-13 | I |  | ? | a reader's photograph, published | not live yet |
| 12-13 | I |  | ? | a reader's photograph, published | not live yet |
| 12-13 | J | Moreton Bay Figs of Plaza de San Francisco | Santa Cruz de Tenerife | a reader's photograph, published | [live](https://ancienttrees.app/santa-cruz-de-tenerife/moreton-bay-figs-of-plaza-de-san-francisco) |
| 12-13 | J | Dragon Tree of Plaza del Chicharro | Santa Cruz de Tenerife | a reader's photograph, published | [live](https://ancienttrees.app/santa-cruz-de-tenerife/dragon-tree-of-plaza-del-chicharro) |
| 12-13 | I |  | ? | a reader's photograph, published | not live yet |
| 12-13 | K | The Valley Oak of Highworth | Highworth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/highworth/valley-oak-of-highworth) |
| 12-13 | L |  | ? | a reader's photograph, published | not live yet |
| 12-13 | M |  | ? | a reader's photograph, published | not live yet |
| 12-13 | M |  | ? | a reader's photograph, published | not live yet |
| 12-13 | N |  | ? | a reader's photograph, published | not live yet |
| 12-13 | O |  | ? | a reader's photograph, published | not live yet |
| 12-13 | P |  | ? | a reader's photograph, published | not live yet |
| 12-13 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-13 | R | The Kings Weston Deodar | Bristol | a reader's photograph, published | [live](https://ancienttrees.app/bristol/kings-weston-deodar) |
| 12-13 | S |  | ? | a reader's photograph, published | not live yet |
| 12-13 | T |  | ? | a reader's photograph, published | not live yet |
| 12-13 | U |  | ? | a reader's photograph, published | not live yet |
| 12-13 | V | The Plane Tree of Rosenvaenget | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/plane-tree-of-rosenvaenget) |
| 12-13 | J | Dragon Tree by the Iglesia de la Concepción | Santa Cruz de Tenerife | a reader's photograph, published | [live](https://ancienttrees.app/santa-cruz-de-tenerife/dragon-tree-by-the-iglesia-de-la-concepcion) |
| 12-13 | W | The Willow Oak of Clove Lake | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/willow-oak-of-clove-lake) |
| 12-13 | W | The Clove Lakes Colossus | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/clove-lakes-colossus) |
| 12-13 | X |  | ? | a reader's photograph, published | not live yet |
| 12-13 | D |  | ? | a reader's photograph, published | not live yet |
| 12-14 | D |  | ? | a reader's photograph, published | not live yet |
| 12-13 | Y | The Tilleul de Conjoux | Conjoux | a reader's photograph, published | [live](https://ancienttrees.app/conjoux/tilleul-de-conjoux) |
| 12-14 | Z | The Bentley Sycamore | Meadville | a reader's photograph, published | [live](https://ancienttrees.app/meadville/bentley-sycamore) |
| 12-14 | A1 |  | ? | a reader's photograph, published | not live yet |
| 12-14 | B1 | The Cadzow Oaks | Glasgow | a reader's photograph, published | [live](https://ancienttrees.app/glasgow/cadzow-oaks) |
| 12-14 | M |  | ? | a reader's photograph, published | not live yet |
| 12-14 | C1 | The Caucasian Wingnut of Allegade | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/caucasian-wingnut-of-allegade) |
| 12-14 | D1 |  | ? | a reader's photograph, published | not live yet |
| 12-14 | Y | The Ancient Yews of Kingley Vale | Kingley Vale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kingley-vale/ancient-yews-of-kingley-vale) |
| 12-14 | E1 | The Leaning Camphor of the Shiroyama Car Park | Kagoshima | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/kagoshima/leaning-camphor-of-the-shiroyama-car-park) |
| 12-14 | E1 | The Nakama Banyan Gate | Yakushima | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/yakushima/nakama-banyan-gate) |
| 12-13 | R | bri_004 (The Oak of Kings Weston) | Bristol | a reader's feedback changed the page | - |
| 12-14 | F1 | lar_001 (The Dikke Boom of Verwolde) | Laren, Gelderland | a reader's feedback changed the page | - |
- From 28 readers: reader I 3, reader J 3, reader M 3, reader D 2, reader E1 2, reader R 2, reader W 2, reader Y 2, reader A1 1, reader B1 1, reader C1 1, reader D1 1, reader F 1, reader F1 1, reader G 1, reader H 1, reader K 1, reader L 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader S 1, reader T 1, reader U 1, reader V 1, reader X 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-14 | FE53F8A1-148A-4122-82B6-39E2C363AFD5 | Cranleigh | - | lead | - |
| 2026-12-14 | The Moreton Bay Fig of the Passeggio A | Syracuse | - | hold | - |
| 2026-12-13 | The Gros Tilleul de Samoëns | Samoëns | - | reject | - |
| 2026-12-13 | Indian Laurel Figs of Plaza del Prínci | Santa Cruz de Tenerife | - | hold | - |
| 2026-12-13 | Storkeegen in Jægerspris Nordskov | - | 268% girth | hold | - |
| 2026-12-13 | A tree in Kecamatan Sukawati | - | 66% girth | hold | - |
| 2026-12-13 | The Queens Giant | New York | - | hold | - |
| 2026-12-13 | The Yews by Summerhouse Lake | London | - | reject | - |
| 2026-12-13 | The Shamona Creek White Oak | Exton | - | hold | - |
| 2026-12-12 | The Ginkgo of Piazza Indipendenza | Verona | - | hold | - |
| 2026-12-12 | Olive | - | - | hold | - |
| 2026-12-12 | Black Poplar | - | - | hold | - |
| 2026-12-12 | BFEC0562-DD4E-42C5-B3CE-F2A869162196 | - | - | hold | - |
| 2026-12-12 | The Hollow Black Poplar of Brook | Brook | - | hold | - |
| 2026-12-12 | A tree in Hilversum | - | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** indonesia (2 times), australia, brisb, buenos, col, colc, ekero, haili street kamani, indo, islington, london, madrid, new fores, perth, pitts, somer, stoke, wageningen.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 3325 | 789 |
| map | 601 | 250 |
| unknown | 340 | 49 |
| my-trees | 183 | 68 |
| feed | 142 | 43 |
| feed/person | 42 | 4 |
| discover/trending | 29 | 23 |
| discover/collection | 26 | 6 |
| discover/visitors | 21 | 9 |
| link | 20 | 12 |
| discover/index | 18 | 8 |
| discover/species | 17 | 6 |

| Discover row | Taps | People |
|---|---:|---:|
| cities | 36 | 32 |
| trending | 29 | 23 |
| records | 25 | 18 |
| visitors | 21 | 9 |
| more-near-you | 15 | 7 |
| best | 12 | 9 |
| lists | 7 | 3 |
| species | 7 | 6 |
| countries | 2 | 2 |
| islands | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-05 | 4 | 45 | 8.9% | 28.2 |
| 12-06 | 15 | 65 | 23.1% | 23.7 |
| 12-07 | 6 | 63 | 9.5% | 28.8 |
| 12-08 | 2 | 45 | 4.4% | 20.5 |
| 12-09 | 12 | 71 | 16.9% | 27.3 |
| 12-10 | 6 | 71 | 8.5% | 40.3 |
| 12-11 | 7 | 52 | 13.5% | 38.4 |
| 12-12 | 4 | 39 | 10.3% | 32.2 |
| 12-13 | 6 | 32 | 18.8% | 16.6 |
| 12-14 *partial* | 2 | 275 | 0.7% | 7.6 |
| **window** | **64** | **758** | **8.4%** | |
- Top queries (10d): ancient trees app (i81, p1); ancient trees (i37, p8); ancient trees map (i2, p2); ancienttrees.app (i2, p1); app ancient trees (i1, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-08 | 262 | 8 | 3.1% |
| 12-09 | 279 | 10 | 3.6% |
| 12-10 | 277 | 7 | 2.5% |
| 12-11 | 219 | 17 | 7.8% |
| 12-12 | 173 | 6 | 3.5% |
| 12-13 | - | - | 0.0% |
| 12-14 | - | - | 0.0% |
| **7 days** | **1210** | **48** | **4.0%** |
- Week before: 1831 impressions, 59 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-14T09:10 | 6.0 | 0 | 7 | 1 | - |
| 12-14T11:50 | 5.5 | 0 | 4 | 0 | - |
| **2 runs** | **12** | **0** | **11** | | |

- 2 of 2 produced no trees; 1 to 1 commands refused per run; last build that went live: 4h ago.

**What they made**

- Contributor replies and ambassador invitations sent, log updated
- Contributor replies and ambassador invitations sent, log updated
- Vendor 19 photograph file(s) onto our own domain
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Reader judge: two reader photographs into the galleries of the Shiroyama camphor and the Nakama banyan gate
- Reader judge: Android tap-shows-nothing report filed as an open app bug
- Reader judge: Plus idea 38 filed, nothing else waiting
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- reader judge: Play review against the sign-in wall filed for Hidde, mail reply closed
- reader judge: Florence magnolia held as doubt_photo (screenshots), reader asked
- reader judge: Florence ginkgos held as doubt_photo (screenshots), reader asked

Machine: 11 chain attempts yesterday, 11 got real work time (~96 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c52/i232); /app (c5/i22); /montreal (c1/i11); /nice/palms-of-the-promenade-des-anglais (c1/i4); /parks/fort-canning-park-singapore (c1/i4)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'non la trovo' (i3, p1)
    - 'ancienttrees.app' (i2, p1)
    - 'on android' (i1, p1)
    - 'acient trees' (i1, p9)
    - 'alte bäume in der nähe' (i1, p6)
    - 'ancienttrees' (i1, p2)
    - 'app news' (i1, p1)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 317 | 11 | 55 | 0.17 | 0 |
| Not yet rich | 691 | 17 | 149 | 0.22 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| charleston | 0 | 59 | 0.0% | 12.5 | 1.7% | angel oak (i55, p8) |
| fortingall | 0 | 45 | 0.0% | 17.7 | 1.0% | fortingall yew (i34, p6) |
| olympic-national-park | 0 | 29 | 0.0% | 23.7 | 0.7% | duncan cedar (i16, p9) |
| tenerife | 0 | 26 | 0.0% | 68.5 | 0.4% | 1000 year old tree tenerife (i2, p78) |
| malaga | 0 | 21 | 0.0% | 69.7 | 0.4% | árboles históricos de málaga (i16, p90) |
| lisbon | 0 | 18 | 0.0% | 13.0 | 1.6% | lisbon trees (i2, p4) |
| derby | 0 | 15 | 0.0% | 64.3 | 0.4% | derby boab tree (i4, p58) |
| montreal | 1 | 11 | 9.1% | 20.8 | 0.8% | - |
| barcelona | 0 | 11 | 0.0% | 14.4 | 1.3% | - |
| paris | 0 | 11 | 0.0% | 19.5 | 0.8% | paris trees (i2, p84) |
| berlin | 0 | 10 | 0.0% | 23.5 | 0.7% | groves near me (i1, p50) |

- Plus 249 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, amsterdam, seville, bath, rome, palermo, oahu, tokyo.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 16 people in 7 days, 3 of them got in afterwards.

## 2026-12-13 (previous UTC day)

**Today: 24 tree submissions and 4 feedback reports arrived yesterday (952 submissions of every kind in all); 426 accounts were opened yesterday (1987 accounts in all).**

**North star: 520 people have uploaded a tree or photo of their own (+54 this week); 102 of them did it on more than one day (+18). 1010 of 5478 trees have a photograph of their own (+82 this week); 672 only a stock photo, 3796 none.**

**Where did they come from?** (a country far above its normal day, and Google Alerts)

- **United Kingdom: 235 new phones** (normally 5); website 17 new (normally 1). Source: not found yet; the morning package searches Instagram and Facebook.
- **Australia: 30 new phones** (normally 3); website 2 new (normally 0). Source: not found yet; the morning package searches Instagram and Facebook.
- **United States: 27 new phones** (normally 7); website 2 new (normally 1). Source: not found yet; the morning package searches Instagram and Facebook.
- **Netherlands: 24 new phones** (normally 2); website 2 new (normally 0). Source: not found yet; the morning package searches Instagram and Facebook.
- **Germany: 20 new phones** (normally 1); website 1 new (normally 0). Source: not found yet; the morning package searches Instagram and Facebook.
- **Spain: 20 new phones** (normally 1); website 1 new (normally 1). Source: not found yet; the morning package searches Instagram and Facebook.
- **Canada: 17 new phones** (normally 1); website 1 new (normally 0). Source: not found yet; the morning package searches Instagram and Facebook.

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 106 | 205 |
| ... of which from search | every search engine | 15 | 26 |
| ... from Google | Google's recovery | 6 | 19 |
| ... from Bing | Bing | 1 | 4 |
| Website visitors who came back | people who stay | 30 | 73 |
| App downloads, iPhone (first-time) | people | 322 | 506 |
| App downloads, Android (new phones) | people | 162 | 25 |
| New accounts | people | 604 | 90 |
| Phones back within 30 days | people who stay | 3 of 17 | 8 of 15 |
| Trees saved to Want to go | intent | 139 | 121 |
| Trees collected | goal 1: stood at a tree | 121 | 113 |
| Readers' contributions | data: trees, photos, corrections | 194 | 158 |
| Worth-it votes | one tap, not a contribution | 42 | 42 |
| Shares (app and web) | word of mouth, since 10-30 | 145 | 83 |
| Visits from a shared link | what sharing brings | 21 | 20 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3374 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 616 | ... | ... | ... | ... |
| 07 Dec | 862 | ... | ... | ... | ... |

**Quality**: Web orange, iOS red, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | red: Android build failure on main |
| Live | orange: 2 new error type(s), first "SyntaxError: Failed to execute 'json' on 'Response': Unexpec" in inline | green | green |

**Plus question** (21 answers, 2 new; 10 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| A richer log of every tree you've collected | 9 |
| Recommended tree walks for a city trip | 8 |
| Seasonal alerts when trees are at their best | 7 |
| Something else | 7 |
| Download offline maps | 4 |

**Fixed since 3 Dec: 5.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 13 Dec | iPhone | Android tree page: tapping the small map, then tapping the map again to open it bigger, turns the whole screen white for a moment (tester... | a person | yes |
| 13 Dec | iPhone | Android Feed > Nearby: the header with buttons hides on scrolling down, but comes back jerky and rushed on scrolling up (tester by mail,... | a person | yes |
| 13 Dec | iPhone | A library photo whose Photos-asset location (iOS) or EXIF GPS (Android) is a cleared 0,0 is sent as a photo GPS fix, so the reader's tree... | code review | yes |
| 13 Dec | Android | Android add a tree: a photo chosen in the gallery while Android ended the app in the background was dropped (sheet and tree held in plain... | our test walk | yes |
| 12 Dec | Android | Android sign-in: the mail says 'type the code in the app' but the Android app has no code field, and when the link's hand-off to the app... | a person | yes |

**Open for you** (3; everything else handled and recorded, 163 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2431 | your call | Owners' age and the estate's visiting facts put on the Freixo do Meio olive's page; the thanks and praise left for Hidde, suggested reply in drafts |
| feedback 2439 | your call | Mail reply on the Brook poplar: offers more veteran oaks, asks what its girth means for age, declines ambassador as moving away; girth already on the page; suggested answer in drafts/reply-reader-2439-2026-12-12.md |
| feedback 2530 | your call | Perth ambassador's reply to the Looking after mail; her Toodyay tree went live minutes after she wrote, so it had not shown yet. Suggested answer in drafts/reply-reader-2530-2026-12-14.md |

Reader judge: 99 agent minutes yesterday, 260 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-12 | 12-13 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 18 | 14 | 9 | 18 | 18 | 20 | 38 | **135** |
| New accounts | 14 | 11 | 4 | 12 | 7 | 130 | 426 | **604** |
| Saves | 25 | 12 | 6 | 11 | 3 | 11 | 71 | **139** |
| iPhone downloads | 54 | 37 | 24 | 18 | 15 | 13 | – | **161** |
| Android downloads | 2 | 2 | 3 | 3 | 3 | 127 | 451 | **591** |
| iPhone deletions | 6 | 6 | 4 | 2 | 4 | 5 | 5 | **32** |
| App phones | 234 | 216 | 195 | 179 | 169 | 319 | 683 | **1713** |
| Trees opened in the app | 355 | 256 | 288 | 249 | 293 | 768 | 1988 | **4197** |
| Trees collected | 8 | 8 | 3 | 3 | 6 | 10 | 14 | **52** |
| Trees sent | 24 | 13 | 3 | 6 | 5 | 12 | 24 | **87** |
| Feedback | 0 | 0 | 0 | 0 | 0 | 1 | 0 | **1** |
| Correction on a tree | 0 | 0 | 2 | 1 | 0 | 2 | 0 | **5** |
| Pin moved | 0 | 1 | 0 | 0 | 0 | 0 | 1 | **2** |
| Report on a tree | 0 | 0 | 0 | 0 | 0 | 1 | 1 | **2** |
| Could not tell which tree | 0 | 0 | 0 | 0 | 0 | 0 | 2 | **2** |
| Worth-it votes | 3 | 6 | 3 | 3 | 1 | 6 | 20 | **42** |
| Ambassador asks | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| Website photos | 1 | 3 | 0 | 8 | 0 | 0 | 0 | **12** |
| iPhone photos | 33 | 15 | 7 | 15 | 14 | 8 | 18 | **110** |
| Android photos | 3 | 1 | 0 | 0 | 0 | 10 | 20 | **34** |
| Tree notes | 0 | 1 | 1 | 2 | 0 | 4 | 4 | **12** |
| Photo likes | 7 | 9 | 14 | 10 | 2 | 16 | 22 | **80** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 1 | 0 | **1** |
| Play Store reviews | 0 | 0 | 1 | 0 | 0 | 1 | 1 | **3** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- iPhone deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (6 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-13 | A | A tree in Lexington | - | - | - | hold | - |
| 2026-12-13 | B | Pedunculate Oak | - | Pedunculate Oak | - | hold | - |
| 2026-12-13 | C | Aleppo Pine | - | Aleppo Pine | - | hold | - |
| 2026-12-13 | C | Black Poplar | - | Black Poplar | - | hold | - |
| 2026-12-12 | ? | The Ginkgo of Piazza Indipendenza | Verona | Ginkgo (Ginkgo biloba) | - | hold | - |
| 2026-12-11 | D | - | Valencia | - | - | hold | - |
- From 4 readers: reader C 2, reader A 1, reader B 1, reader D 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-13)

- 12-13: if you would accept the pine with that small corner mark, or want it cropped off, say so. Otherwise it goes live when a clean copy arrives.
- 12-13: the stale `data/research/*-verified.json` files (hundreds, all "ALREADY PUBLISHED") inflate prepare.py's "awaiting a writer" count; a cleanup run could delete them.
- 12-13: next build carries the fix.
- 12-13: the night's morning package (ochtendpakket, qa, pers) was missing at session start. Two Dependabot branches (supabase-js 2.120.0, astro 7.4.14) await a hand merge.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-12 | E | The Proclamation Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/proclamation-tree) |
| 12-12 | F |  | ? | a reader's photograph, published | not live yet |
| 12-12 | G |  | ? | a reader's photograph, published | not live yet |
| 12-12 | H | The Giant Sequoia of Parc de Mon Repos | Lausanne | a reader's photograph, published | [live](https://ancienttrees.app/lausanne/giant-sequoia-of-parc-de-mon-repos) |
| 12-12 | H | The Ginkgo of Parc de Mon Repos | Lausanne | a reader's photograph, published | [live](https://ancienttrees.app/lausanne/ginkgo-of-parc-de-mon-repos) |
| 12-12 | I | The Wingnut of the Talmaplein | Zaanstad | a reader's photograph, published | [live](https://ancienttrees.app/zaanstad/wingnut-of-the-talmaplein) |
| 12-12 | J |  | ? | a reader's photograph, published | not live yet |
| 12-12 | K | The Plane of the Fontana dei Dodici Mesi | Turin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/turin/plane-of-the-fontana-dei-dodici-mesi) |
| 12-12 | L |  | ? | a reader's photograph, published | not live yet |
| 12-12 | L |  | ? | a reader's photograph, published | not live yet |
| 12-12 | M |  | ? | a reader's photograph, published | not live yet |
| 12-12 | N | Kongeegen (the King Oak) | Jægerspris Nordskov | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/jaegerspris-nordskov/kongeegen-the-king-oak) |
| 12-12 | O | The Bruce Pit Giant | Ottawa | a reader's photograph, published | [live](https://ancienttrees.app/ottawa/bruce-pit-giant) |
| 12-12 | P |  | ? | a reader's photograph, published | not live yet |
| 12-12 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-13 | R |  | ? | a reader's photograph, published | not live yet |
| 12-13 | S | The Gros Tilleul de Samoëns | Samoëns | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/samoens/gros-tilleul-de-samoens) |
| 12-13 | N |  | ? | a reader's photograph, published | not live yet |
| 12-13 | T |  | ? | a reader's photograph, published | not live yet |
| 12-13 | T |  | ? | a reader's photograph, published | not live yet |
| 12-13 | U | Moreton Bay Figs of Plaza de San Francisco | Santa Cruz de Tenerife | a reader's photograph, published | [live](https://ancienttrees.app/santa-cruz-de-tenerife/moreton-bay-figs-of-plaza-de-san-francisco) |
| 12-13 | U | Dragon Tree of Plaza del Chicharro | Santa Cruz de Tenerife | a reader's photograph, published | [live](https://ancienttrees.app/santa-cruz-de-tenerife/dragon-tree-of-plaza-del-chicharro) |
| 12-13 | T |  | ? | a reader's photograph, published | not live yet |
| 12-13 | P | The Valley Oak of Highworth | Highworth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/highworth/valley-oak-of-highworth) |
| 12-13 | V |  | ? | a reader's photograph, published | not live yet |
| 12-13 | W |  | ? | a reader's photograph, published | not live yet |
| 12-13 | W |  | ? | a reader's photograph, published | not live yet |
| 12-13 | X |  | ? | a reader's photograph, published | not live yet |
| 12-13 | Y |  | ? | a reader's photograph, published | not live yet |
| 12-13 | Z |  | ? | a reader's photograph, published | not live yet |
| 12-13 | A1 |  | ? | a reader's photograph, published | not live yet |
| 12-13 | B1 | The Kings Weston Deodar | Bristol | a reader's photograph, published | [live](https://ancienttrees.app/bristol/kings-weston-deodar) |
| 12-13 | C1 |  | ? | a reader's photograph, published | not live yet |
| 12-13 | D1 |  | ? | a reader's photograph, published | not live yet |
| 12-13 | E1 |  | ? | a reader's photograph, published | not live yet |
| 12-13 | F1 | The Plane Tree of Rosenvaenget | Copenhagen | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/copenhagen/plane-tree-of-rosenvaenget) |
| 12-13 | U | Dragon Tree by the Iglesia de la Concepción | Santa Cruz de Tenerife | a reader's photograph, published | [live](https://ancienttrees.app/santa-cruz-de-tenerife/dragon-tree-by-the-iglesia-de-la-concepcion) |
| 12-13 | G1 | The Willow Oak of Clove Lake | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/willow-oak-of-clove-lake) |
| 12-13 | G1 | The Clove Lakes Colossus | New York | a reader's photograph, published | [live](https://ancienttrees.app/new-york/clove-lakes-colossus) |
| 12-13 | H1 |  | ? | a reader's photograph, published | not live yet |
| 12-13 | C |  | ? | a reader's photograph, published | not live yet |
| 12-14 | C |  | ? | a reader's photograph, published | not live yet |
| 12-13 | I1 | The Tilleul de Conjoux | Conjoux | a reader's photograph, published | [live](https://ancienttrees.app/conjoux/tilleul-de-conjoux) |
| 12-14 | J1 | The Bentley Sycamore | Meadville | a reader's photograph, published | [live](https://ancienttrees.app/meadville/bentley-sycamore) |
| 12-14 | K1 |  | ? | a reader's photograph, published | not live yet |
- From 34 readers: reader T 3, reader U 3, reader C 2, reader G1 2, reader H 2, reader L 2, reader N 2, reader P 2, reader W 2, reader A1 1, reader B1 1, reader C1 1, reader D1 1, reader E 1, reader E1 1, reader F 1, reader F1 1, reader G 1, reader H1 1, reader I 1, reader I1 1, reader J 1, reader J1 1, reader K 1, reader K1 1, reader M 1, reader O 1, reader Q 1, reader R 1, reader S 1, reader V 1, reader X 1, reader Y 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-13 | The Gros Tilleul de Samoëns | Samoëns | - | reject | - |
| 2026-12-13 | Indian Laurel Figs of Plaza del Prínci | Santa Cruz de Tenerife | - | hold | - |
| 2026-12-13 | Storkeegen in Jægerspris Nordskov | - | 268% girth | hold | - |
| 2026-12-13 | A tree in Kecamatan Sukawati | - | 66% girth | hold | - |
| 2026-12-13 | The Queens Giant | New York | - | hold | - |
| 2026-12-13 | The Yews by Summerhouse Lake | London | - | reject | - |
| 2026-12-13 | The Shamona Creek White Oak | Exton | - | hold | - |
| 2026-12-12 | The Ginkgo of Piazza Indipendenza | Verona | - | hold | - |
| 2026-12-12 | Olive | - | - | hold | - |
| 2026-12-12 | Black Poplar | - | - | hold | - |
| 2026-12-12 | BFEC0562-DD4E-42C5-B3CE-F2A869162196 | - | - | hold | - |
| 2026-12-12 | The Hollow Black Poplar of Brook | Brook | - | hold | - |
| 2026-12-12 | A tree in Hilversum | - | - | hold | - |
| 2026-12-12 | The Fenton Street Sequoia | Devonport | - | reject | - |
| 2026-12-11 | The Flying Plum of Dazaifu Tenmangu | Fukuoka | - | reject | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** oxford (3 times), australia (2 times), banbury (2 times), london (2 times), albany oregon, auckla, bologna, fortingal, maidenhead, mannings hill, melbourne, mila, oxf, portland oregon, rubiana, stratford-upon-avon.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 2851 | 707 |
| map | 556 | 241 |
| unknown | 226 | 31 |
| my-trees | 173 | 63 |
| feed | 127 | 39 |
| feed/person | 42 | 4 |
| discover/collection | 30 | 7 |
| discover/trending | 26 | 20 |
| link | 21 | 13 |
| discover/visitors | 20 | 9 |
| map/species | 16 | 9 |
| discover/index | 16 | 6 |

| Discover row | Taps | People |
|---|---:|---:|
| cities | 28 | 26 |
| trending | 26 | 20 |
| records | 24 | 17 |
| visitors | 20 | 9 |
| best | 13 | 9 |
| more-near-you | 11 | 6 |
| lists | 8 | 4 |
| species | 5 | 5 |
| countries | 3 | 3 |
| islands | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-04 | 11 | 42 | 26.2% | 16.9 |
| 12-05 | 4 | 45 | 8.9% | 28.2 |
| 12-06 | 15 | 65 | 23.1% | 23.7 |
| 12-07 | 6 | 63 | 9.5% | 28.8 |
| 12-08 | 2 | 45 | 4.4% | 20.5 |
| 12-09 | 12 | 71 | 16.9% | 27.3 |
| 12-10 | 6 | 71 | 8.5% | 40.3 |
| 12-11 | 7 | 52 | 13.5% | 38.4 |
| 12-12 | 4 | 39 | 10.3% | 32.2 |
| 12-13 *partial* | 6 | 29 | 20.7% | 17.7 |
| **window** | **73** | **522** | **14.0%** | |
- Top queries (10d): ancient trees app (i91, p1); ancient trees (i39, p10); ancient trees map (i1, p2); ancienttrees.app (i2, p1); app ancient trees (i1, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-07 | 288 | 9 | 3.1% |
| 12-08 | 262 | 8 | 3.1% |
| 12-09 | 279 | 10 | 3.6% |
| 12-10 | 277 | 7 | 2.5% |
| 12-11 | 219 | 17 | 7.8% |
| 12-12 | 173 | 6 | 3.5% |
| 12-13 | - | - | 0.0% |
| **7 days** | **1498** | **57** | **3.8%** |
- Week before: 1790 impressions, 61 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

**Monday: the slow tables.** They rarely change a day's decision, so they come once a week.

**Website actions, ever** (the events table begins 2026-08-01, when the funnel was repaired; a zero has never fired at all)

| Action | Ever |
|---|---:|
| signin-open | 369 |
| app-cta | 99 |
| share_tapped | 60 |
| search-home | 53 |
| search-bar | 29 |
| signin-oauth | 19 |
| home-visitors | 19 |
| feed-grid | 17 |
| share_arrived | 17 |
| plus-open | 13 |
| search-explore | 12 |
| save | 11 |
| search-bar-m | 10 |
| signin-done | 9 |
| tree-photo-sent | 9 |
| home-fav | 6 |
| signin-link-sent | 6 |
| waitlist-submit | 6 |
| signout | 5 |
| visit | 5 |
| app-open | 4 |
| search-none-home | 3 |
| home-country | 3 |
| app-page-badge-play | 2 |
| sponsor-open | 2 |
| home-species | 2 |
| search-none-bar-m | 2 |
| worthit-worth it | 2 |
| directions | 1 |
| search-none-bar | 1 |
| about-sponsor | 1 |
| home-oldest | 1 |
| home-park | 1 |
| search-empty-home | 1 |
| worthit-not worth it | 0 |
| **all** | **800** |

**App events, ever** (measured since 2026-08-30)

| What | Ever |
|---|---:|
| app_open | 20298 |
| tab | 11583 |
| tree_opened | 32449 |
| directions | 828 |
| tree_saved | 1456 |
| tree_visited | 570 |
| sighting_recorded | 1361 |
| sync_skipped | 0 |
| sync_failed | 14 |
| pin_tapped | 13475 |
| location | 10196 |
| map_moved | 2684 |
| app_exit_counts | 1787 |
| signin_step | 1187 |
| signin_shown | 790 |
| share_tapped | 619 |
| signin_done | 611 |
| app_exit_abnormal | 305 |
| discover_tap | 237 |
| plus-open | 192 |
| $rageclick | 172 |
| feed_filter | 128 |
| pin_dropped | 88 |
| $exception | 51 |
| feed_layout | 50 |
| plus-answer | 14 |
| plus-tellme | 7 |
| signin_apple_error | 2 |
| app_crash_note | 1 |
| **all** | **101155** |

**What readers told us** (7 days, structure only; the words stay in the database)

| Day | Tree | What | Note | From | Outcome |
|---|---|---|---|---|---|
| 12-07 | 5F8C7E20-07A5-4A6D-BB4C-F6CCDB4809 | tree sent in | 184 chars, read it in the database | cd54 | - |
| 12-07 | E1A38F32-B58D-4CF9-8511-12C2059314 | tree sent in | 29 chars, read it in the database | 0fb5 | - |
| 12-07 | A72B8D34-87FD-46FA-A543-AB471E9671 | tree sent in | - | 0fb5 | - |
| 12-07 | DA75A31F-5632-4E85-8F79-3BC50B7E62 | tree sent in | 279 chars, read it in the database | 3471 | - |
| 12-07 | AA612017-0036-4725-B7CD-0AB3289A9E | tree sent in | 66 chars, read it in the database | 123d | - |
| 12-07 | 9278C214-7508-464F-8127-91F5A2FD2D | tree sent in | 97 chars, read it in the database | 123d | - |
| 12-07 | CD31E37B-76A7-4830-AC62-9F80098D96 | tree sent in | 122 chars, read it in the database | 123d | - |
| 12-07 | A295C899-6DB5-4990-8A43-A5163E3B74 | tree sent in | 128 chars, read it in the database | 123d | - |
| 12-07 | 3CE26B2D-F247-4493-B04D-9F6DB65F7D | tree sent in | - | 123d | - |
| 12-07 | 40413DCC-D238-4FBA-877D-6A3CEEA9B8 | tree sent in | 158 chars, read it in the database | 123d | - |
| 12-07 | 7786C79F-EF27-4746-A3E3-FA6EC5EA99 | tree sent in | 104 chars, read it in the database | 123d | - |
| 12-07 | 35BBD61A-327B-4A80-81EB-F2CBEE07BA | tree sent in | 68 chars, read it in the database | 123d | - |
| 12-07 | CFEC9156-B81C-4650-B256-D28111531B | tree sent in | 183 chars, read it in the database | 123d | - |
| 12-07 | 5C50A3DC-FADB-4C5E-81D4-74D6E075A5 | tree sent in | 174 chars, read it in the database | 123d | - |
| 12-07 | B7D99B09-F879-4966-B389-2CC8955724 | tree sent in | 88 chars, read it in the database | 123d | - |
| 12-07 | BAB7A6DE-2235-4385-B1A9-D944008EB8 | tree sent in | - | 123d | open_question |
| 12-07 | A2901909-5CBC-4A06-92FD-C80E6904D1 | tree sent in | 146 chars, read it in the database | 123d | - |
| 12-07 | 147F202A-C072-4056-8515-3BA2C8470A | tree sent in | - | 123d | open_question |
| 12-07 | 147F202A-C072-4056-8515-3BA2C8470A | it can only be accessed ‘unoficall | - | 123d | - |
| 12-07 | F40ED7CF-13D6-4480-8959-A3675EAD45 | Hello Hidde,

While I am not locat | - | cd40 | - |
| 12-07 | 5DA21AF1-DFE4-4F26-87E7-9A2C12C56C | tree sent in | 61 chars, read it in the database | 7e0c | - |
| 12-07 | DC652799-6A09-40CE-B457-02BFAEC00C | tree sent in | 393 chars, read it in the database | 80b6 | - |
| 12-07 | FAFD56A7-78FF-4F0D-9A2A-550EBC6A48 | tree sent in | - | df61 | - |
| 12-07 | FC9EAAEB-4CC8-4936-8358-4E1B4DF83F | tree sent in | - | df61 | - |
| 12-07 | 5DA21AF1-DFE4-4F26-87E7-9A2C12C56C | Hi Hidde,

this morning I tried ap | 88 chars | 7e0c | - |
| 12-07 | - | Thank you for making me an ambassa | - | c171 | - |
| 12-07 | E40C2304-4B99-404C-90FA-F07B5F959B | tree sent in | 56 chars, read it in the database | 6d28 | - |
| 12-07 | 1188958A-014E-4636-9C5C-E5E5AC00C6 | tree sent in | 209 chars, read it in the database | 8430 | open_question |
| 12-08 | B31F6A24-5BC4-4964-AB57-8BD63084DC | tree sent in | 412 chars, read it in the database | 3471 | - |
| 12-08 | B3D8EF18-9557-48F5-A24C-7ED7DAA2F0 | tree sent in | 28 chars, read it in the database | ca81 | - |
| 12-08 | A0A706DF-1DB0-43CB-A96A-143F7A28EB | tree sent in | 76 chars, read it in the database | ca81 | - |
| 12-08 | AB15972A-D09E-438D-8116-F9AC379609 | tree sent in | - | acdf | - |
| 12-08 | 573D898A-EE95-4065-8881-C949FB216B | tree sent in | - | 8b1f | - |
| 12-08 | A03D05F6-A864-4CFA-9FEC-C8F27DAF62 | tree sent in | 12 chars, read it in the database | e0b2 | open_question |
| 12-08 | Oak tree in mudeford woods | tree sent in | 52 chars, read it in the database | 7d8a | changed |
| 12-08 | Wellingtonia | tree sent in | 50 chars, read it in the database | e19b | open_question |
| 12-08 | 3D93957A-F9BC-4E6A-945D-80943EF691 | Dear friends of trees,

I actually | 28 chars | 3073 | - |
| 12-08 | Battle of Nashville Oak | correction sent in | 90 chars, read it in the database | 81f2 | changed |
| 12-08 | Copper Beach | tree sent in | 55 chars, read it in the database | e19b | open_question |
| 12-08 | Oak | tree sent in | 49 chars, read it in the database | e19b | open_question |
| 12-08 | Lucombe Oak | tree sent in | 49 chars, read it in the database | e19b | open_question |
| 12-08 | Oak | tree sent in | 42 chars, read it in the database | e19b | open_question |
| 12-08 | 22BFBA6C-338C-4D4A-B69F-3C3F7E4599 | tree sent in | - | bb36 | - |
| 12-08 | E40C2304-4B99-404C-90FA-F07B5F959B | Hi,

Sorry for the delay. Here are | 76 chars | 6d28 | changed |
| 12-09 | The Knobbly Chestnut Oak of Malver | correction sent in | 72 chars, read it in the database | 3471 | changed |
| 12-09 | wtn_006 (The Knobbly Chestnut Oak  | correction sent in | 91 chars, read it in the database | 3471 | holds |
| 12-09 | 147F202A-C072-4056-8515-3BA2C8470A | it can’t be seen
you have to cross | - | 123d | - |
| 12-09 | - | [image | 1318 chars | no acct | - |
| 12-09 | Oak | Good morning,

ancienttrees.app

Y | - | e19b | changed |
| 12-09 | Oak | See previous email | - | e19b | - |
| 12-09 | Oak | See previous email | - | e19b | - |
| 12-09 | Oak | See previous email | - | e19b | - |
| 12-09 | E59F648F-AA51-4870-8F08-121C527272 | tree sent in | 11 chars, read it in the database | 1038 | - |
| 12-09 | F5AD3167-1B81-4A1B-AF0D-CE40D41C98 | tree sent in | 53 chars, read it in the database | 07ea | - |
| 12-09 | 28D3BDE2-0D6B-4C29-BD35-B6EE01F6BE | tree sent in | - | f4c8 | - |
| 12-09 | New Orleans | Hidde, I've moved to northern New  | 31 chars | c9cb | - |
| 12-10 | 42EAD15F-82DF-420D-BC02-B2C9D6B27D | tree sent in | - | 7d7a | - |
| 12-10 | DB821AE5-9C30-4722-8D1B-D4A660FF7F | tree sent in | 102 chars, read it in the database | 4188 | - |
| 12-10 | 4A43A291-97A7-4C40-8BF9-C183B1F078 | tree sent in | - | 74c9 | - |
| 12-10 | 3D93957A-F9BC-4E6A-945D-80943EF691 | Dear Hidde,

thank you for your re | 28 chars | 3073 | - |
| 12-10 | 5F7FC7FF-EC73-4D70-8775-0FB3CB670C | tree sent in | 22 chars, read it in the database | 8073 | - |
| 12-10 | trt_001 (The Castle Linden of Cmur | correction sent in | 46 chars, read it in the database | 3073 | holds |
| 12-10 | F9798B26-4EA5-4329-BA4D-83E711125A | tree sent in | - | e364 | - |
| 12-10 | 3D93957A-F9BC-4E6A-945D-80943EF691 | I uploaded a comment and just now  | 28 chars | 3073 | - |
| 12-10 | New Orleans | No thanks, not many large trees in | - | c9cb | - |
| 12-10 | E3672597-D815-4327-8C18-C227E777F3 | tree sent in | 76 chars, read it in the database | eed7 | open_question |
| 12-10 | E3672597-D815-4327-8C18-C227E777F3 | Yes, the photo was taken by me; I  | 933 chars | eed7 | - |
| 12-11 | A0C2D721-3B5E-46DA-924A-44FC64913B | tree sent in | 36 chars, read it in the database | 95de | - |
| 12-11 | 5963442D-6A40-4761-A90B-8EE813A8B1 | tree sent in | 35 chars, read it in the database | 8073 | - |
| 12-11 | 2D0E0E29-80F3-4A10-91CC-EFE446B61A | tree sent in | 34 chars, read it in the database | 8073 | - |
| 12-11 | 7CF7913D-EC52-44DE-BF34-55CBAE22A9 | tree sent in | 24 chars, read it in the database | 8073 | - |
| 12-11 | 48EF653F-96B1-423D-B685-9050D68420 | tree sent in | 5 chars, read it in the database | 8073 | - |
| 12-12 | 5448D534-DCDE-45D8-BC09-D6C316EF2A | tree sent in | - | 5579 | - |
| 12-12 | 69A3368C-706A-4745-9B9C-A2A36EAEB9 | tree sent in | - | 5a62 | - |
| 12-12 | - | [image | 1262 chars | no acct | - |
| 12-12 | DAE1C350-2795-4909-8911-4C890420F2 | tree sent in | - | b5a8 | - |
| 12-12 | 2C5FB43D-1F1E-4A52-A7F4-5C1E59BAE6 | tree sent in | - | 7332 | - |
| 12-12 | BFEC0562-DD4E-42C5-B3CE-F2A8691621 | tree sent in | - | 7332 | - |
| 12-12 | 297B5A3C-1075-4235-8832-E121B1C33A | tree sent in | 131 chars, read it in the database | 7332 | open_question |
| 12-12 | The Twisted Olive of Velletri | correction sent in | 26 chars, read it in the database | 5579 | holds |
| 12-12 | CEA1B296-72CF-4548-98BA-AA070CBFC5 | tree sent in | - | 08aa | - |
| 12-12 | - | Not user friendly. Difficult to mo | - | 7332 | - |
| 12-12 | 34DCB33A-5E1E-4237-93AD-F7FDA62D69 | tree sent in | - | 7332 | - |
| 12-12 | zed_001 (The Lone Oak of Zeddam) | report | 103 chars | b5a8 | holds |
| 12-12 | fvf_001 (The Great Olive of Freixo | correction sent in | 91 chars, read it in the database | 08aa | holds |
| 12-12 | CEA1B296-72CF-4548-98BA-AA070CBFC5 | Hi!
I’ve checked with the Landowne | - | 08aa | - |
| 12-12 | 59024E28-3567-4AC2-8203-AAA7079146 | tree sent in | - | 5bd1 | - |
| 12-12 | 6323D9AD-AEEA-419B-ACB0-C187ACAB30 | tree sent in | 6 chars, read it in the database | ab0e | open_question |
| 12-12 | 34DCB33A-5E1E-4237-93AD-F7FDA62D69 | Hi, I actually deleted the post be | 464 chars | 7332 | - |
| 12-12 | 34DCB33A-5E1E-4237-93AD-F7FDA62D69 | Hi, I have a few more trees, mainl | 871 chars | 7332 | - |
| 12-12 | 1BE15B17-E922-4B57-BE5A-F15BA05A47 | tree sent in | - | 0413 | - |
| 12-12 | 16A375A7-4BC3-491B-8872-AB2071EED2 | tree sent in | - | 0413 | - |
| 12-13 | 294AA9E4-23E0-4812-A769-0D3015F40A | tree sent in | 615 chars, read it in the database | 27c6 | - |
| 12-13 | 34DCB33A-5E1E-4237-93AD-F7FDA62D69 | That's perfect.  Thanks! Sometimes | 840 chars | 7332 | - |
| 12-13 | B615C51F-F0E0-4D55-A7FD-61E650E4C1 | tree sent in | - | 57fd | open_question |
| 12-13 | FBC6B2CD-171D-4B1C-89E5-7D8AFE75CE | tree sent in | 605 chars, read it in the database | cc1b | - |
| 12-13 | A06ABC0C-DBC4-4F30-8BAE-E185603331 | tree sent in | 148 chars, read it in the database | 2f5e | - |
| 12-13 | BB7D0C8C-F2AC-4015-930A-F10E0CE137 | tree sent in | 129 chars, read it in the database | 2f5e | - |
| 12-13 | 03121F36-BAD6-4B94-A8D8-EE78CA0103 | tree sent in | 207 chars, read it in the database | 2f5e | - |
| 12-13 | D613C1FB-0220-41A8-8FD0-C32BEE1721 | tree sent in | 625 chars, read it in the database | cc1b | - |
| 12-13 | 89B188EF-6D1A-42DD-B9B6-2AF7EA9AD5 | tree sent in | - | dfd7 | - |
| 12-13 | A1CC7175-6472-47B7-9EDB-2053CEC7BE | tree sent in | - | e388 | - |
| 12-13 | 8C0CC8C7-5374-4BED-81B2-BE968D35E9 | tree sent in | - | e388 | - |
| 12-13 | 558E282E-5538-4C42-A027-913B6A0452 | tree sent in | 27 chars, read it in the database | cbb8 | - |
| 12-13 | 3B94CD2E-2AA6-40F3-B273-D308E00AEE | tree sent in | - | 7988 | open_question |
| 12-13 | 6FB76094-D18A-4707-B539-AE0922945B | tree sent in | - | c91c | - |
| 12-13 | 147F202A-C072-4056-8515-3BA2C8470A | https | 192 chars | 123d | - |
| 12-13 | 8C6ED139-9A7D-4FBA-BF87-A4638979F0 | tree sent in | - | e4bf | - |
| 12-13 | 58702C1F-D55C-4893-9E9B-F9E57B8538 | tree sent in | - | eafe | - |
| 12-13 | bri_004 (The Oak of Kings Weston) | report | wrong location | 2215 | holds |
| 12-13 | bri_004 (The Oak of Kings Weston) | report | 125 chars | 2215 | holds |
| 12-13 | - | [image | 983 chars | no acct | - |
| 12-13 | 8A0B5ACA-33E0-449B-AE6D-21644B72AA | tree sent in | 76 chars, read it in the database | c0f8 | open_question |
| 12-13 | 44AEC6E0-AE6D-4945-80BB-0B414D3A02 | tree sent in | - | df73 | open_question |
| 12-13 | 8279F67C-8968-4BC9-BAD9-3AD2C89047 | report | 205 chars | e1c6 | holds |
| 12-13 | 44AEC6E0-AE6D-4945-80BB-0B414D3A02 | Yes, I took this photo myself. Tha | - | df73 | - |
| 12-13 | 18350796-1AB7-4F8E-AA00-7CC4C3E058 | tree sent in | 51 chars, read it in the database | 07ea | - |
| 12-13 | 7AD87823-C204-4E6C-884D-1D6AA10318 | tree sent in | 80 chars, read it in the database | 1b07 | - |
| 12-13 | EA7CC404-6641-42FA-B5E6-537EA49036 | tree sent in | - | b323 | - |
| 12-13 | E6ED1301-A73C-4B38-A726-EB5815C7FF | tree sent in | - | b323 | - |
| 12-13 | The 2,000-year-old lime of Silk Wo | correction sent in | 94 chars, read it in the database | e061 | holds |
| 12-13 | 59FF3FDC-AC5C-45E0-B94A-4707D7CCA5 | tree sent in | - | b323 | open_question |
| 12-13 | 38E8AC42-E8DA-4134-9067-3A95057C6C | tree sent in | - | b323 | - |
| 12-13 | BF9B0664-4B49-41F8-ADCC-AAAC4B210C | tree sent in | - | a436 | - |
| 12-14 | 10DEA691-432D-4AFF-A748-0EB2AB9CA6 | tree sent in | - | 8dc5 | - |
| 12-14 | Perth | ambassador request | - | dc21 | - |
| 12-14 | 856CE973-8C9E-4056-8094-2A11727E16 | tree sent in | 277 chars, read it in the database | dc21 | - |
| 12-14 | 856CE973-8C9E-4056-8094-2A11727E16 | Thank you Hidde! Happy to help out | - | dc21 | - |
| 12-14 | 38E8AC42-E8DA-4134-9067-3A95057C6C | Hi

Yes we took the picture as we  | 469 chars | b323 | - |
| 12-14 | - | [image | 1165 chars | no acct | - |

- 4 arrived signed out, so they cannot be told apart.
- 126 rows from 60 accounts.

**App Store downloads** (Apple's own count, not PostHog)

| Day | Downloads |
|---|---:|
| 2026-12-05 | 25 |
| 2026-12-06 | 161 |
| 2026-12-07 | 54 |
| 2026-12-08 | 37 |
| 2026-12-09 | 24 |
| 2026-12-10 | 18 |
| 2026-12-11 | 15 |
| 2026-12-12 | 13 |
| **8 days** | **347** |
- First-time downloads only, which is what App Store Connect's Trends screen counts; redownloads and updates are not in this table.

**Where the downloads came from** (7 days, Apple's attribution)

| Came from | Via | Downloads |
|---|---|---:|
| App Store search | - | 309 |
| App referrer | - | 21 |
| Web referrer | - | 15 |
| Unavailable | - | 2 |
| **window** | | **347** |
- Countries: IT (221); US (32); GB (22); AU (10); NL (10); DE (9)
- Apple's own source split, first-time downloads only. "Web referrer" with our own domain is the site's app page; "App Store search" is somebody who typed into the store. "Unavailable" is Apple's word for a source it could not attribute.

**Bing's index** (pages crawled and in index, Bing Webmaster Tools)

| Day | Pages crawled | Pages in index |
|---|---:|---:|
| 12-07 | 257 | 5471 |
| 12-08 | 268 | 5546 |
| 12-09 | 388 | 5602 |
| 12-10 | 348 | 5639 |
| 12-11 | 235 | 5690 |
| 12-12 | 334 | 5711 |
| 12-13 | 436 | 5731 |
- In index the week before: 5409.

**Who they are** (full cut, Mondays)
Audience, 28 days of search (1080 clicks, 2578 impressions):
- Countries: ita c634/i965; gbr c83/i235; aus c67/i142; usa c40/i205; deu c35/i88
- Devices: MOBILE c909/i1817; DESKTOP c165/i739; TABLET c6/i22
- Landing pages: / c1049/i1839; /app c7/i46; /explore c3/i37; /it c3/i21; /bologna c1/i4
- Search language (top 100 named queries, crude match, most clicks are in queries Google withholds): English 41q c869/i1349; unclassified 56q c15/i85; German 1q c0/i9; Spanish 1q c0/i2; French 1q c0/i2

**Google Analytics** (last 7 days, visitors who accepted cookies)

| Day | People | New | Returning | Visits | Pageviews | Engaged visits |
|---|---:|---:|---:|---:|---:|---:|
| 12-07 | 18 | 14 | 4 | 30 | 90 | 15 |
| 12-08 | 14 | 11 | 3 | 34 | 144 | 19 |
| 12-09 | 9 | 5 | 4 | 18 | 31 | 7 |
| 12-10 | 18 | 15 | 3 | 40 | 129 | 23 |
| 12-11 | 18 | 13 | 5 | 37 | 102 | 19 |
| 12-12 | 20 | 14 | 6 | 38 | 68 | 15 |
| 12-13 | 38 | 34 | 4 | 59 | 127 | 26 |
| **window** | | **106** | | **256** | **691** | **124** |
- People per day are not summed: one person on two days is one person, and GA counts them once per day.
- Coming back (28 days): 154 returning against 638 new, 19% of the people GA saw.

| Page | Pageviews | People |
|---|---:|---:|
| / | 197 | 62 |
| /explore | 101 | 54 |
| /feed | 61 | 7 |
| /profile | 38 | 4 |
| /account | 9 | 4 |
| /t | 9 | 4 |
| /doddington/no-1-chestnut-avenue | 8 | 2 |
| /about | 7 | 5 |
| /toronto | 6 | 1 |
| /app | 5 | 4 |

| Came from | Visits | People |
|---|---:|---:|
| (direct) / (none) | 168 | 81 |
| accounts.google.com / referral | 37 | 6 |
| theguardian.com / referral | 15 | 8 |
| google / organic | 11 | 6 |
| (not set) / (not set) | 7 | 6 |
| duckduckgo / organic | 5 | 5 |
| ecosia.org / organic | 5 | 3 |
| bing / organic | 2 | 1 |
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
| 12-13T09:10 | 9.9 | 2 | 9 | 1 | Daylesford +2, Santa Cruz De Tenerife |
| 12-13T11:31 | 5.3 | 0 | 8 | 1 | - |
| 12-13T20:30 | 4.2 | 0 | 6 | 0 | - |
| 12-13T22:50 | 4.2 | 1 | 9 | 0 | Conjoux +1 |
| 12-14T00:50 | 5.9 | 1 | 8 | 1 | Meadville +1 |
| **5 runs** | **30** | **4** | **40** | | |

- 2 of 5 produced no trees; 1 to 1 commands refused per run; last build that went live: 0h ago.

**What they made**

- reader judge: a four-star Play review filed under readers' ideas
- reader judge: the Major Oak is live, on the reader's yes
- Readers' accounts: deleted ones unlinked, form trees moved onto their senders' accounts
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy
- reader judge: Perth ambassador's reply filed, draft for Hidde
- Fresh-eyes review: 7 finding(s)
- reader judge: the Grand Old Gum of Toodyay is live, plaque read, two further photos in its gallery
- Record when each page last changed
- Contributor replies and ambassador invitations sent, log updated
- Readers told their tree or photograph is live, after the deploy
- Night run: seventh attempt, nothing left on the ladder
- Night run: sixth attempt, nothing left on the ladder
- Night run: rebase conflicts cleared, iOS schedule failure diagnosed, sycamore note closed

Machine: 12 chain attempts yesterday, 12 got real work time (~206 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c62/i260); /app (c5/i16); /montreal (c1/i10); /tangier/moreton-bay-fig-of-the-mendoubia (c1/i2); /vienna/giant-sequoias-of-potzleinsdorfer-schlosspark (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'non la trovo' (i3, p1)
    - 'ancienttrees.app' (i2, p1)
    - 'on android' (i1, p1)
    - 'acient trees' (i1, p9)
    - 'ancienttrees' (i1, p2)
    - 'app news' (i1, p1)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 317 | 8 | 45 | 0.14 | 1 |
| Not yet rich | 688 | 12 | 45 | 0.07 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| tenerife | 0 | 21 | 0.0% | 80.8 | 0.4% | 1000 year old tree tenerife (i2, p78) |
| fortingall | 0 | 18 | 0.0% | 34.3 | 0.4% | fortingall yew (i7, p4) |
| derby | 0 | 15 | 0.0% | 64.3 | 0.4% | derby boab tree (i4, p58) |
| malaga | 0 | 15 | 0.0% | 90.5 | 0.4% | árboles históricos de málaga (i15, p91) |
| montreal | 1 | 10 | 10.0% | 22.8 | 0.7% | - |
| olympic-national-park | 0 | 10 | 0.0% | 55.8 | 0.4% | canada cedar (i1, p95) |

- Plus 254 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 9 people in 7 days, 0 of them got in afterwards.

## 2026-12-12 (previous UTC day)

**Today: 12 tree submissions and 5 feedback reports arrived yesterday (918 submissions of every kind in all); 130 accounts were opened yesterday (1497 accounts in all).**

**North star: 501 people have uploaded a tree or photo of their own (+48 this week); 96 of them did it on more than one day (+16). 982 of 5457 trees have a photograph of their own (+74 this week); 673 only a stock photo, 3802 none.**

**Where did they come from?** (a country far above its normal day, and Google Alerts)

- **United Kingdom: 54 new phones** (normally 5); website 4 new (normally 1). Source: not found yet; the morning package searches Instagram and Facebook.
- Google Alert: [Cottesloe council to consider application to remove three mature street trees damaging ... - PerthNow](https://www.perthnow.com.au/news/environment/cottesloe-council-to-consider-application-to-remove-three-mature-street-trees-damaging-a-boundary-wall-c-23274017) (2026-12-11)

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 85 | 248 |
| ... of which from search | every search engine | 14 | 29 |
| ... from Google | Google's recovery | 7 | 19 |
| ... from Bing | Bing | 1 | 5 |
| Website visitors who came back | people who stay | 31 | 74 |
| App downloads (first-time) | people | 334 | 550 |
| New accounts | people | 195 | 98 |
| Phones back within 30 days | people who stay | 3 of 16 | 8 of 16 |
| Trees saved to Want to go | intent | 76 | 125 |
| Trees collected | goal 1: stood at a tree | 109 | 135 |
| Readers' contributions | data: trees, photos, corrections | 170 | 155 |
| Worth-it votes | one tap, not a contribution | 39 | 40 |
| Shares (app and web) | word of mouth, since 10-30 | 126 | 100 |
| Visits from a shared link | what sharing brings | 21 | 22 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 26 Oct | 13 | 15% | - | 23% | - |
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | 8% | 25% of 93 |
| 16 Nov | 3373 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1559 | 14% | 34% of 44 | ... | ... |
| 30 Nov | 616 | ... | ... | ... | ... |

**Quality**: Web red, iOS red, Android red, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | red: Android build failure on main |
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | green |
| Open bugs | green | orange: 1 open, 1 found by people | orange: 1 open, 1 found by people |

**Plus question** (19 answers, 0 new; 9 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 7 |
| A richer log of every tree you've collected | 7 |
| Something else | 7 |
| Seasonal alerts when trees are at their best | 6 |
| Download offline maps | 4 |

**Fixed since 3 Dec: 5.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 13 Dec | Android | Android add a tree: a photo chosen in the gallery while Android ended the app in the background was dropped (sheet and tree held in plain... | our test walk | yes |
| 12 Dec | Android | Android Edit tree: Move the pin did nothing; the pin map was drawn under the Edit tree sheet (also Suggest an edit) | a person | yes |
| 11 Dec | Android | Android place step: a GPS fix arriving after the reader panned the map flew it back to her own position (followFix ignored a finger). Not... | a person | yes |
| 11 Dec | iPhone | Sign-in sheet: tapping Continue with Google greys the Apple button as if it were pressed (build 51 on Hidde's phone) | a person | yes |
| 10 Dec | iPhone | Since the one-sheet rebuild a full TreeDetail is built hidden under the card the moment any pin is chosen, and its .task blocks (notes.lo... | code review | no |

**Open for you** (2; everything else handled and recorded, 157 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2431 | your call | Owners' age and the estate's visiting facts put on the Freixo do Meio olive's page; the thanks and praise left for Hidde, suggested reply in drafts |
| feedback 2439 | your call | Mail reply on the Brook poplar: offers more veteran oaks, asks what its girth means for age, declines ambassador as moving away; girth already on the page; suggested answer in drafts/reply-reader-2439-2026-12-12.md |

Reader judge: 63 agent minutes yesterday, 233 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 12-06 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-12 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 19 | 18 | 14 | 9 | 18 | 18 | 20 | **116** |
| New accounts | 17 | 14 | 11 | 4 | 12 | 7 | 130 | **195** |
| Saves | 7 | 25 | 12 | 6 | 11 | 3 | 12 | **76** |
| Android waitlist | 4 | 2 | 1 | 4 | 3 | 0 | 0 | **14** |
| App downloads | 161 | 54 | 37 | 24 | 18 | 15 | – | **309** |
| App deletions | 15 | 6 | 6 | 4 | 2 | 4 | – | **37** |
| App phones | 370 | 234 | 216 | 195 | 179 | 169 | 319 | **1386** |
| Trees opened in the app | 659 | 355 | 256 | 288 | 249 | 293 | 768 | **2868** |
| Trees collected | 11 | 8 | 8 | 3 | 3 | 6 | 10 | **49** |
| Trees sent | 9 | 24 | 13 | 3 | 6 | 5 | 12 | **72** |
| Feedback | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **1** |
| Correction on a tree | 1 | 0 | 0 | 3 | 1 | 0 | 3 | **8** |
| Pin moved | 1 | 0 | 1 | 0 | 0 | 0 | 0 | **2** |
| Report on a tree | 1 | 0 | 0 | 0 | 0 | 0 | 1 | **2** |
| Worth-it votes | 17 | 3 | 6 | 3 | 3 | 1 | 6 | **39** |
| Ambassador asks | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** |
| Website photos | 0 | 1 | 3 | 0 | 8 | 0 | 0 | **12** |
| iPhone photos | 23 | 33 | 15 | 7 | 15 | 14 | 8 | **115** |
| Android photos | 1 | 3 | 1 | 0 | 0 | 0 | 10 | **15** |
| Tree notes | 4 | 0 | 1 | 1 | 2 | 0 | 4 | **12** |
| Photo likes | 30 | 7 | 9 | 14 | 10 | 2 | 16 | **88** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (2 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-12 | ? | The Ginkgo of Piazza Indipendenza | Verona | Ginkgo (Ginkgo biloba) | - | hold | - |
| 2026-12-11 | A | - | Valencia | - | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-12)

- 12-12: the Vancouver and Toronto city intros and FAQs undercount their trees by one or two; left alone.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-11 | B |  | ? | a reader's photograph, published | not live yet |
| 12-11 | C | The Great Camphor of Dazaifu | Fukuoka | a reader's photograph, published | [live](https://ancienttrees.app/fukuoka/great-camphor-of-dazaifu) |
| 12-11 | C | The Flying Plum of Dazaifu Tenmangu | Fukuoka | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fukuoka/flying-plum-of-dazaifu-tenmangu) |
| 12-11 | A | The First Ficus of the Glorieta | Valencia | a reader's photograph, published | [live](https://ancienttrees.app/valencia/first-ficus-of-the-glorieta) |
| 12-11 | A | The Ficus of Plaza Centenar de la Ploma | Valencia | a reader's photograph, published | [live](https://ancienttrees.app/valencia/ficus-of-plaza-centenar-de-la-ploma) |
| 12-11 | D |  | ? | a reader's photograph, published | not live yet |
| 12-11 | E |  | ? | a reader's photograph, published | not live yet |
| 12-11 | E |  | ? | a reader's photograph, published | not live yet |
| 12-11 | E |  | ? | a reader's photograph, published | not live yet |
| 12-11 | E |  | ? | a reader's photograph, published | not live yet |
| 12-12 | F | The Proclamation Tree | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/proclamation-tree) |
| 12-12 | G |  | ? | a reader's photograph, published | not live yet |
| 12-12 | H |  | ? | a reader's photograph, published | not live yet |
| 12-12 | I | The Giant Sequoia of Parc de Mon Repos | Lausanne | a reader's photograph, published | [live](https://ancienttrees.app/lausanne/giant-sequoia-of-parc-de-mon-repos) |
| 12-12 | I | The Ginkgo of Parc de Mon Repos | Lausanne | a reader's photograph, published | [live](https://ancienttrees.app/lausanne/ginkgo-of-parc-de-mon-repos) |
| 12-12 | J | The Wingnut of the Talmaplein | Zaanstad | a reader's photograph, published | [live](https://ancienttrees.app/zaanstad/wingnut-of-the-talmaplein) |
| 12-12 | K |  | ? | a reader's photograph, published | not live yet |
| 12-12 | L | The Plane of the Fontana dei Dodici Mesi | Turin | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/turin/plane-of-the-fontana-dei-dodici-mesi) |
| 12-12 | M |  | ? | a reader's photograph, published | not live yet |
| 12-12 | M |  | ? | a reader's photograph, published | not live yet |
| 12-12 | N |  | ? | a reader's photograph, published | not live yet |
| 12-12 | O | Kongeegen (the King Oak) | Jægerspris Nordskov | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/jaegerspris-nordskov/kongeegen-the-king-oak) |
| 12-12 | P | The Bruce Pit Giant | Ottawa | a reader's photograph, published | [live](https://ancienttrees.app/ottawa/bruce-pit-giant) |
| 12-12 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-12 | R |  | ? | a reader's photograph, published | not live yet |
- From 18 readers: reader E 4, reader A 2, reader C 2, reader I 2, reader M 2, reader B 1, reader D 1, reader F 1, reader G 1, reader H 1, reader J 1, reader K 1, reader L 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader R 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-12 | The Ginkgo of Piazza Indipendenza | Verona | - | hold | - |
| 2026-12-12 | Olive | - | - | hold | - |
| 2026-12-12 | Black Poplar | - | - | hold | - |
| 2026-12-12 | BFEC0562-DD4E-42C5-B3CE-F2A869162196 | - | - | hold | - |
| 2026-12-12 | The Hollow Black Poplar of Brook | Brook | - | hold | - |
| 2026-12-12 | A tree in Hilversum | - | - | hold | - |
| 2026-12-12 | The Fenton Street Sequoia | Devonport | - | reject | - |
| 2026-12-11 | The Flying Plum of Dazaifu Tenmangu | Fukuoka | - | reject | - |
| 2026-12-11 | The Flying Plum of Dazaifu Tenmangu | Fukuoka | - | reject | - |
| 2026-12-11 | The Flying Plum of Dazaifu Tenmangu | Fukuoka | - | reject | - |
| 2026-12-10 | The Castle Linden of Cmurek | Trate | - | hold | - |
| 2026-12-10 | The Ghost Gum of Trephina Gorge | Trephina Gorge | - | hold | - |
| 2026-12-09 | photo on a reader's new tree | - | - | reject | - |
| 2026-12-08 | The Historic Citrus Grove of the Bourb | Naples | - | lead | - |
| 2026-12-08 | Oak | Wellington | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** prag (3 times), australia, borr, germany, hobart, leeds, london, paler, philadelphia, rome.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 1552 | 445 |
| map | 414 | 196 |
| my-trees | 198 | 46 |
| feed | 134 | 33 |
| unknown | 82 | 13 |
| feed/person | 41 | 4 |
| discover/trending | 27 | 15 |
| discover/more-near-you | 22 | 6 |
| link | 18 | 11 |
| search | 17 | 13 |
| discover/best | 16 | 11 |
| discover/species | 13 | 4 |

| Discover row | Taps | People |
|---|---:|---:|
| trending | 27 | 15 |
| more-near-you | 22 | 6 |
| records | 18 | 12 |
| cities | 17 | 15 |
| best | 16 | 11 |
| visitors | 10 | 7 |
| lists | 4 | 2 |
| species | 3 | 3 |
| countries | 3 | 3 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-03 | 5 | 39 | 12.8% | 28.4 |
| 12-04 | 11 | 42 | 26.2% | 16.9 |
| 12-05 | 4 | 45 | 8.9% | 28.2 |
| 12-06 | 15 | 65 | 23.1% | 23.7 |
| 12-07 | 6 | 63 | 9.5% | 28.8 |
| 12-08 | 2 | 45 | 4.4% | 20.5 |
| 12-09 | 12 | 71 | 16.9% | 27.3 |
| 12-10 | 6 | 71 | 8.5% | 40.3 |
| 12-11 | 7 | 52 | 13.5% | 38.4 |
| 12-12 *partial* | 3 | 24 | 12.5% | 25.7 |
| **window** | **71** | **517** | **13.7%** | |
- Top queries (10d): ancient trees app (i88, p1); ancient trees (i42, p10); ancient trees map (i1, p2); ancienttrees.app (i3, p1); app ancient trees (i1, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-06 | 213 | 9 | 4.2% |
| 12-07 | 288 | 9 | 3.1% |
| 12-08 | 262 | 8 | 3.1% |
| 12-09 | 279 | 10 | 3.6% |
| 12-10 | 277 | 7 | 2.5% |
| 12-11 | 219 | 17 | 7.8% |
| 12-12 | - | - | 0.0% |
| **7 days** | **1538** | **60** | **3.9%** |
- Week before: 1771 impressions, 60 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-12T00:30 | 3.5 | 0 | 2 | 0 | - |
| 12-12T09:06 | 14.1 | 4 | 15 | 0 | Vancouver +2, Toronto +1, Victoria +1 |
| 12-12T17:50 | 6.8 | 0 | 7 | 0 | Sydney |
| 12-12T20:10 | 6.2 | 0 | 6 | 1 | - |
| 12-12T22:30 | 6.9 | 0 | 9 | 0 | - |
| **5 runs** | **38** | **4** | **39** | | |

- 4 of 5 produced no trees; 1 to 1 commands refused per run; last build that went live: 0h ago.

**What they made**

- Readers told their tree or photograph is live, after the deploy
- reader judge: the Devonport sequoia's finder says who planted it (dvt_001), duplicate photo closed
- reader judge: a street-corner sequoia in Devonport, Tasmania goes live (devonport-tasmania/dvt_001)
- Species intros: Oregon White Oak and Bigleaf Maple, written from their own trees
- Photographs readers sent, queued for a look; vouched ones live
- reader judge: the Brook poplar reader's mail reply filed for Hidde with a suggested answer
- Record when each page last changed
- reader judge: the Cobham Hall oak live on its reader's yes, their Android pin trouble filed under the open place-step bug
- reader judge: Hilversum app tree held not_public (enclosed back garden), standard mail queued
- Readers told their tree or photograph is live, after the deploy
- Photographs readers sent, queued for a look; vouched ones live
- Record when each page last changed
- Vendor 22 photograph file(s) onto our own domain
- reader judge: a lone oak at Highworth, near Swindon, goes live (highworth/hwt_001)

Machine: 12 chain attempts yesterday, 12 got real work time (~151 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c64/i277); /montreal (c1/i11); /app (c1/i8); /tangier/moreton-bay-fig-of-the-mendoubia (c1/i2); /vienna/giant-sequoias-of-potzleinsdorfer-schlosspark (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'ancienttrees.app' (i3, p1)
    - 'non la trovo' (i3, p1)
    - 'on android' (i1, p1)
    - 'acient trees' (i1, p9)
    - 'ancienttrees' (i1, p2)
    - 'app news' (i1, p1)
    - 'cartujos' (i1, p75)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 313 | 7 | 40 | 0.13 | 1 |
| Not yet rich | 664 | 13 | 41 | 0.06 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| derby | 0 | 17 | 0.0% | 64.8 | 0.4% | derby boab tree (i4, p58) |
| tenerife | 0 | 17 | 0.0% | 79.8 | 0.4% | 1000 year old tree tenerife (i2, p78) |
| malaga | 0 | 16 | 0.0% | 91.1 | 0.4% | árboles históricos de málaga (i16, p91) |
| fortingall | 0 | 14 | 0.0% | 39.5 | 0.4% | fortingall yew (i4, p6) |
| montreal | 1 | 11 | 9.1% | 28.2 | 0.5% | montreal trees (i1, p82) |
| south-korea | 0 | 11 | 0.0% | 72.4 | 0.4% | trees in korea (i6, p70) |
| olympic-national-park | 0 | 10 | 0.0% | 43.8 | 0.4% | duncan cedar (i1, p47) |

- Plus 253 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.

## 2026-12-11 (previous UTC day)

**Today: 5 tree submissions arrived yesterday (549 trees sent in all); 7 accounts were opened yesterday (1365 accounts in all).**

**North star: 489 people have uploaded a tree or photo of their own (+44 this week); 95 of them did it on more than one day (+18). 967 of 5445 trees have a photograph of their own (+71 this week); 676 only a stock photo, 3802 none.**

**Where did they come from?** (a country far above its normal day, and Google Alerts)

- Google Alert: [Cottesloe council to consider application to remove three mature street trees damaging ... - PerthNow](https://www.perthnow.com.au/news/environment/cottesloe-council-to-consider-application-to-remove-three-mature-street-trees-damaging-a-boundary-wall-c-23274017) (2026-12-11)

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 79 | 268 |
| ... of which from search | every search engine | 15 | 32 |
| ... from Google | Google's recovery | 8 | 22 |
| ... from Bing | Bing | 0 | 6 |
| Website visitors who came back | people who stay | 30 | 74 |
| App downloads (first-time) | people | 365 | 597 |
| New accounts | people | 74 | 105 |
| Phones back within 30 days | people who stay | 6 of 19 | 5 of 14 |
| Trees saved to Want to go | intent | 68 | 142 |
| Trees collected | goal 1: stood at a tree | 103 | 154 |
| Readers' contributions | data: trees, photos, corrections | 159 | 162 |
| Worth-it votes | one tap, not a contribution | 35 | 55 |
| Shares (app and web) | word of mouth, since 10-30 | 121 | 132 |
| Visits from a shared link | what sharing brings | 17 | 23 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 26 Oct | 13 | 15% | - | 23% | - |
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | ... | ... |
| 16 Nov | 3373 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1559 | ... | ... | ... | ... |
| 30 Nov | 615 | ... | ... | ... | ... |

**Quality**: Web red, iOS red, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | grey: no checks wired yet |
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | grey: no checks wired yet |

**Plus question** (19 answers, 0 new; 9 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 7 |
| A richer log of every tree you've collected | 7 |
| Something else | 7 |
| Seasonal alerts when trees are at their best | 6 |
| Download offline maps | 4 |

**Fixed since 3 Dec: 4.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 11 Dec | Android | Android place step: a GPS fix arriving after the reader panned the map flew it back to her own position (followFix ignored a finger). Not... | a person | yes |
| 11 Dec | iPhone | Sign-in sheet: tapping Continue with Google greys the Apple button as if it were pressed (build 51 on Hidde's phone) | a person | yes |
| 10 Dec | iPhone | Since the one-sheet rebuild a full TreeDetail is built hidden under the card the moment any pin is chosen, and its .task blocks (notes.lo... | code review | no |
| 10 Dec | iPhone | Trending.load returns [] on any network failure and the task then sets trendingLoaded = true, so the new once-per-catalogue guard (trendi... | code review | no |

**Open for you: nothing.** Feedback handled and recorded: 156 (`python3 scripts/feedback.py`). Reader judge: 30 agent minutes yesterday, 231 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 12-05 | 12-06 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 14 | 19 | 18 | 14 | 9 | 18 | 17 | **109** |
| New accounts | 9 | 17 | 14 | 11 | 4 | 12 | 7 | **74** |
| Saves | 4 | 7 | 25 | 12 | 6 | 11 | 3 | **68** |
| Android waitlist | 1 | 4 | 2 | 1 | 4 | 3 | 0 | **15** |
| App downloads | 25 | 161 | 54 | 37 | 24 | 18 | – | **319** |
| App deletions | 6 | 15 | 6 | 6 | 4 | 2 | – | **39** |
| App phones | 253 | 369 | 234 | 216 | 195 | 179 | 168 | **1301** |
| Trees opened in the app | 270 | 657 | 355 | 256 | 288 | 249 | 293 | **2368** |
| Trees collected | 5 | 11 | 8 | 8 | 3 | 3 | 6 | **44** |
| Trees sent | 5 | 9 | 24 | 13 | 3 | 6 | 5 | **65** |
| Feedback | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| Correction on a tree | 0 | 1 | 0 | 0 | 3 | 1 | 0 | **5** |
| Pin moved | 1 | 1 | 0 | 1 | 0 | 0 | 0 | **3** |
| Report on a tree | 3 | 1 | 0 | 0 | 0 | 0 | 0 | **4** |
| Worth-it votes | 2 | 17 | 3 | 6 | 3 | 3 | 1 | **35** |
| Ambassador asks | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** |
| Website photos | 0 | 0 | 1 | 3 | 0 | 8 | 0 | **12** |
| iPhone photos | 15 | 23 | 33 | 15 | 7 | 15 | 14 | **122** |
| Android photos | 0 | 1 | 3 | 1 | 0 | 0 | 0 | **5** |
| Tree notes | 0 | 4 | 0 | 1 | 1 | 2 | 0 | **8** |
| Photo likes | 0 | 30 | 7 | 9 | 14 | 10 | 2 | **72** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-11 | A | - | Valencia | - | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-11)

- 12-11: if the app closed by itself on you there, say so and it gets a closer look before submit; 531 MB is high for this app and worth a memory pass either way.
- 12-11: build 51 (1.0.7) can be archived. Then five minutes on your phone from TestFlight, and submit with phased release.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-10 | B |  | ? | a reader's photograph, published | not live yet |
| 12-10 | C | Alexandria Bicentennial Sweet Gum | Washington DC | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/washington-dc/alexandria-bicentennial-sweet-gum) |
| 12-10 | D |  | ? | a reader's photograph, published | not live yet |
| 12-10 | E |  | ? | a reader's photograph, published | not live yet |
| 12-10 | F | The Castle Linden of Cmurek | Trate | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/trate/castle-linden-of-cmurek) |
| 12-10 | F | The Castle Linden of Cmurek | Trate | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/trate/castle-linden-of-cmurek) |
| 12-10 | F | The Castle Linden of Cmurek | Trate | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/trate/castle-linden-of-cmurek) |
| 12-10 | G |  | ? | a reader's photograph, published | not live yet |
| 12-10 | H | The Brimmon Oak | Newtown | a reader's photograph, published | [live](https://ancienttrees.app/newtown/brimmon-oak) |
| 12-10 | H | The Brimmon Oak | Newtown | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/newtown/brimmon-oak) |
| 12-10 | H | The Oak at the Gate of the Dead | Chirk | a reader's photograph, published | [live](https://ancienttrees.app/chirk/oak-at-the-gate-of-the-dead) |
| 12-10 | H | The Oak at the Gate of the Dead | Chirk | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chirk/oak-at-the-gate-of-the-dead) |
| 12-10 | H | Overton Yews | Overton-on-Dee | a reader's photograph, published | [live](https://ancienttrees.app/overton-on-dee/overton-yews) |
| 12-10 | H | Overton Yews | Overton-on-Dee | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/overton-on-dee/overton-yews) |
| 12-10 | H | Gresford Yew | Gresford | a reader's photograph, published | [live](https://ancienttrees.app/gresford/gresford-yew) |
| 12-10 | H | The Pear Tree in the Middle of the Field | Mrákotín | a reader's photograph, published | [live](https://ancienttrees.app/mrakotin/pear-tree-in-the-middle-of-the-field) |
| 12-10 | I |  | ? | a reader's photograph, published | not live yet |
| 12-10 | J | The Ginkgo of Villa Sciarra | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/ginkgo-of-villa-sciarra) |
| 12-10 | K | The Dragon Tree of the Estrela Garden | Lisbon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lisbon/dragon-tree-of-the-estrela-garden) |
| 12-10 | K | The Dragon Tree of the Estrela Garden | Lisbon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lisbon/dragon-tree-of-the-estrela-garden) |
| 12-10 | L | The Ghost Gum of Trephina Gorge | Trephina Gorge | a reader's photograph, published | [live](https://ancienttrees.app/trephina-gorge/ghost-gum-of-trephina-gorge) |
| 12-10 | L |  | ? | a reader's photograph, published | not live yet |
| 12-11 | M |  | ? | a reader's photograph, published | not live yet |
| 12-11 | N | The Great Camphor of Dazaifu | Fukuoka | a reader's photograph, published | [live](https://ancienttrees.app/fukuoka/great-camphor-of-dazaifu) |
| 12-11 | N | The Flying Plum of Dazaifu Tenmangu | Fukuoka | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fukuoka/flying-plum-of-dazaifu-tenmangu) |
| 12-11 | A | The First Ficus of the Glorieta | Valencia | a reader's photograph, published | [live](https://ancienttrees.app/valencia/first-ficus-of-the-glorieta) |
| 12-11 | A | The Ficus of Plaza Centenar de la Ploma | Valencia | a reader's photograph, published | [live](https://ancienttrees.app/valencia/ficus-of-plaza-centenar-de-la-ploma) |
| 12-11 | O |  | ? | a reader's photograph, published | not live yet |
| 12-11 | G |  | ? | a reader's photograph, published | not live yet |
| 12-11 | G |  | ? | a reader's photograph, published | not live yet |
| 12-11 | G |  | ? | a reader's photograph, published | not live yet |
| 12-11 | G |  | ? | a reader's photograph, published | not live yet |
- From 15 readers: reader H 8, reader G 5, reader F 3, reader A 2, reader K 2, reader L 2, reader N 2, reader B 1, reader C 1, reader D 1, reader E 1, reader I 1, reader J 1, reader M 1, reader O 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-11 | The Flying Plum of Dazaifu Tenmangu | Fukuoka | - | reject | - |
| 2026-12-11 | The Flying Plum of Dazaifu Tenmangu | Fukuoka | - | reject | - |
| 2026-12-11 | The Flying Plum of Dazaifu Tenmangu | Fukuoka | - | reject | - |
| 2026-12-10 | The Castle Linden of Cmurek | Trate | - | hold | - |
| 2026-12-10 | The Ghost Gum of Trephina Gorge | Trephina Gorge | - | hold | - |
| 2026-12-09 | photo on a reader's new tree | - | - | reject | - |
| 2026-12-08 | The Historic Citrus Grove of the Bourb | Naples | - | lead | - |
| 2026-12-08 | Oak | Wellington | - | hold | - |
| 2026-12-08 | 849E26C0-ED28-45E0-8B62-C7541CDDF313 | Baarn | - | hold | - |
| 2026-12-08 | 167FD372-BC76-44D0-B730-E51644764E6D | Baarn | - | hold | - |
| 2026-12-07 | Quercia Vallonea di Tricase | Tricase | - | hold | - |
| 2026-12-06 | 906AA288-77BA-41D3-8A2A-523401D251C1 | Hong Kong | - | lead | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** london (4 times), australia (2 times), brat (2 times), sequoia seattle university (2 times), antwer, bresci, fortingall, madrid, mar, nashville, oxford, pra, san diego, seq, seveso, tren, zili.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 1158 | 366 |
| map | 341 | 169 |
| my-trees | 184 | 40 |
| feed | 121 | 26 |
| feed/person | 44 | 6 |
| unknown | 39 | 2 |
| discover/more-near-you | 22 | 6 |
| discover/trending | 20 | 10 |
| link | 16 | 10 |
| map/species | 11 | 5 |
| discover/best | 11 | 8 |
| map/treeMap | 11 | 2 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 22 | 6 |
| trending | 20 | 10 |
| cities | 17 | 15 |
| records | 15 | 10 |
| best | 11 | 8 |
| visitors | 5 | 4 |
| species | 2 | 2 |
| countries | 2 | 2 |
| lists | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-02 | 10 | 49 | 20.4% | 23.9 |
| 12-03 | 5 | 39 | 12.8% | 28.4 |
| 12-04 | 11 | 42 | 26.2% | 16.9 |
| 12-05 | 4 | 45 | 8.9% | 28.2 |
| 12-06 | 15 | 65 | 23.1% | 23.7 |
| 12-07 | 6 | 63 | 9.5% | 28.8 |
| 12-08 | 2 | 45 | 4.4% | 20.5 |
| 12-09 | 12 | 71 | 16.9% | 27.3 |
| 12-10 | 6 | 71 | 8.5% | 40.3 |
| 12-11 *partial* | 7 | 34 | 20.6% | 36.4 |
| **window** | **78** | **524** | **14.9%** | |
- Top queries (10d): ancient trees app (i92, p1); ancient trees (i39, p11); ancient trees map (i3, p3); app ancient trees (i2, p1); non la trovo (i3, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-04 | 269 | 7 | 2.6% |
| 12-05 | 190 | 9 | 4.7% |
| 12-06 | 213 | 9 | 4.2% |
| 12-07 | 288 | 9 | 3.1% |
| 12-08 | 262 | 8 | 3.1% |
| 12-09 | 279 | 10 | 3.6% |
| 12-10 | 277 | 7 | 2.5% |
| **7 days** | **1778** | **59** | **3.3%** |
- Week before: 1629 impressions, 59 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-11T00:10 | 20.8 | 9 | 9 | 0 | Stockholm +4, Basel +3, Luxembourg City +2, Copenhagen |
| 12-11T01:00 | 4.5 | 0 | 5 | 0 | - |
| **2 runs** | **25** | **9** | **14** | | |

- 1 of 2 produced no trees; last build that went live: 1h ago.

**What they made**

- Readers told their tree or photograph is live, after the deploy
- Vendor 13 photograph file(s) onto our own domain
- Readers told their tree or photograph is live, after the deploy
- Record when each page last changed
- Record when each page last changed
- Record when each page last changed
- reader judge: a tall Hungarian oak in Vestre Kirkegård (cop_063), from its reader's photograph
- Record when each page last changed
- reader judge: cop_060 girth 300 cm from its reader's own edit
- reader judge: a black walnut in Vestre Kirkegård, Copenhagen (cop_062), sent for the Caucasian oak cop_040
- reader judge: a broad pedunculate oak in Vestre Kirkegård, Copenhagen (cop_061)
- reader judge: a lone London plane in Vestre Kirkegård, Copenhagen (cop_060)
- reader judge: a second propped cedar on Hadley Common (london/lon_059)
- Record when each page last changed

Machine: 12 chain attempts yesterday, 12 got real work time (~105 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c69/i282); /montreal (c1/i15); /cadiz/pohutukawa-of-parque-genoves (c1/i2); /es/alicante (c1/i2); /tangier/moreton-bay-fig-of-the-mendoubia (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'non la trovo' (i3, p1)
    - 'on android' (i1, p1)
    - 'acient trees' (i1, p9)
    - 'ancienttrees' (i1, p2)
    - 'ancienttrees.app' (i1, p1)
    - 'app news' (i1, p1)
    - 'cartujos' (i1, p75)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 310 | 7 | 37 | 0.12 | 1 |
| Not yet rich | 652 | 15 | 40 | 0.06 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| derby | 0 | 17 | 0.0% | 64.8 | 0.4% | derby boab tree (i4, p58) |
| montreal | 1 | 15 | 6.7% | 42.0 | 0.4% | montreal trees (i1, p82) |
| malaga | 0 | 15 | 0.0% | 91.4 | 0.4% | árboles históricos de málaga (i15, p91) |
| tenerife | 0 | 14 | 0.0% | 79.5 | 0.4% | 1000 year old tree tenerife (i2, p78) |
| fortingall | 0 | 12 | 0.0% | 47.8 | 0.4% | fortingall yew photos (i2, p31) |
| south-korea | 0 | 11 | 0.0% | 72.4 | 0.4% | trees in korea (i6, p70) |

- Plus 254 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 1 people in 7 days, 0 of them got in afterwards.

## 2026-12-10 (previous UTC day)

**Today: 3 android waitlist signups arrived yesterday (2463 total); 6 tree submissions and 4 feedback reports arrived yesterday (896 submissions of every kind in all); 12 accounts were opened yesterday (1357 accounts in all).**

**North star: 488 people have uploaded a tree or photo of their own (+47 this week); 94 of them did it on more than one day (+18). 955 of 5384 trees have a photograph of their own (+66 this week); 677 only a stock photo, 3752 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 75 | 292 |
| ... of which from search | every search engine | 17 | 37 |
| ... from Google | Google's recovery | 10 | 27 |
| ... from Bing | Bing | 0 | 7 |
| Website visitors who came back | people who stay | 33 | 74 |
| App downloads (first-time) | people | 380 | 684 |
| New accounts | people | 74 | 128 |
| Phones back within 30 days | people who stay | 6 of 18 | 4 of 13 |
| Trees saved to Want to go | intent | 69 | 152 |
| Trees collected | goal 1: stood at a tree | 106 | 156 |
| Readers' contributions | data: trees, photos, corrections | 162 | 193 |
| Worth-it votes | one tap, not a contribution | 35 | 60 |
| Shares (app and web) | word of mouth, since 10-30 | 121 | 128 |
| Visits from a shared link | what sharing brings | 17 | 23 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 26 Oct | 13 | 15% | - | 23% | - |
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | ... | ... |
| 16 Nov | 3373 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1559 | ... | ... | ... | ... |
| 30 Nov | 615 | ... | ... | ... | ... |

**Quality**: Web red, iOS green, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | grey: no checks wired yet |

**Plus question** (19 answers, 0 new; 9 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 7 |
| A richer log of every tree you've collected | 7 |
| Something else | 7 |
| Seasonal alerts when trees are at their best | 6 |
| Download offline maps | 4 |

**Fixed since 3 Dec: 6.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 10 Dec | iPhone | Since the one-sheet rebuild a full TreeDetail is built hidden under the card the moment any pin is chosen, and its .task blocks (notes.lo... | code review | no |
| 10 Dec | iPhone | Trending.load returns [] on any network failure and the task then sets trendingLoaded = true, so the new once-per-catalogue guard (trendi... | code review | no |
| 9 Dec | iPhone | Feed crashed on open in Japanese: the ja 'Photographed %lld trees in %@' put %@ first without position numbers | a person | yes |
| 9 Dec | iPhone | Feed and Discover photos flashed grey on every tab switch: the cached picture was drawn only after .task ran, and avatars used AsyncImage | a person | no |
| 9 Dec | iPhone | A tree you added still opened as a pushed page from its map card, not the one-sheet rise | a person | no |
| 9 Dec | iPhone | Android map search is really slow while typing (Hidde on his Samsung, build 12): every keystroke folded every place, species and other na... | a person | yes |

**Open for you: nothing.** Feedback handled and recorded: 156 (`python3 scripts/feedback.py`). Reader judge: 47 agent minutes yesterday, 264 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 12-04 | 12-05 | 12-06 | 12-07 | 12-08 | 12-09 | 12-10 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 15 | 14 | 19 | 18 | 14 | 9 | 17 | **106** |
| New accounts | 7 | 9 | 17 | 14 | 11 | 4 | 12 | **74** |
| Saves | 4 | 4 | 7 | 25 | 12 | 6 | 11 | **69** |
| Android waitlist | 2 | 1 | 4 | 2 | 1 | 4 | 3 | **17** |
| App downloads | 46 | 25 | 161 | 54 | 37 | 24 | – | **347** |
| App deletions | 5 | 6 | 15 | 6 | 6 | 4 | – | **42** |
| App phones | 242 | 253 | 369 | 234 | 215 | 192 | 178 | **1365** |
| Trees opened in the app | 329 | 270 | 657 | 355 | 256 | 288 | 249 | **2404** |
| Trees collected | 4 | 5 | 11 | 8 | 8 | 3 | 3 | **42** |
| Trees sent | 3 | 5 | 9 | 24 | 13 | 3 | 6 | **63** |
| Feedback | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| Correction on a tree | 0 | 0 | 1 | 0 | 0 | 3 | 1 | **5** |
| Pin moved | 2 | 1 | 1 | 0 | 1 | 0 | 0 | **5** |
| Report on a tree | 0 | 3 | 1 | 0 | 0 | 0 | 0 | **4** |
| Worth-it votes | 1 | 2 | 17 | 3 | 6 | 3 | 3 | **35** |
| Ambassador asks | 2 | 0 | 1 | 0 | 0 | 0 | 0 | **3** |
| Website photos | 0 | 0 | 0 | 1 | 3 | 0 | 8 | **12** |
| iPhone photos | 16 | 15 | 23 | 33 | 15 | 7 | 15 | **124** |
| Android photos | 0 | 0 | 1 | 3 | 1 | 0 | 0 | **5** |
| Tree notes | 5 | 0 | 4 | 0 | 1 | 1 | 2 | **13** |
| Photo likes | 0 | 0 | 30 | 7 | 9 | 14 | 10 | **70** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-10 | A | The Ghost Gum of Trephina Gorge | Trephina Gorge | Ghost Gum (Corymbia aparrerinj | - | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-10)

- 12-10: the photograph still has the very even, saturated finish that caused the hold. It went up because the reader says they took it, which is the rule. It is not for Instagram (no GPS fix). If it looks generated to you, take it down with `lead_photo.py` or ask us to.
- 12-10: next build carries it.
- 12-10: those two lines in smoke.yml.
- 12-10: add those two lines to that step. Until then the retry does nothing. Own research is paused and the reader backlog is empty, so nothing else was taken.
- 12-10: the four posed-people leads from the same reader this morning (Gresford, Mrákotín, Chirk, Brimmon) stay up as stand-ins ("mss is het prima voor nu maar als opvulling"): the first photograph with the tree as its subject takes the lead from them (BRIEF_READER_JUDGE.md, under "The best photograph ...
- 12-10: Once Play delivers 13, uninstall the copy installed by hand once (other signing key). Once Play has released 13 to testers, 13 goes into data/android-releases.json "released".
- 12-10: add a Supabase redirect for old apps" line is void: he decided the test apps are replaced, no redirect needed.
- 12-10: the stale `*-verified.json` files and id collisions on the research shelf want a tidy session.
- 12-10: the iOS schedule failure above, and the ios.yml run in progress may show more.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-09 | B | Port Jackson Fig, The Cloisters | Perth | a reader's photograph, published | [live](https://ancienttrees.app/perth/port-jackson-fig-the-cloisters) |
| 12-09 | C |  | ? | a reader's photograph, published | not live yet |
| 12-09 | D |  | ? | a reader's photograph, published | not live yet |
| 12-09 | E |  | ? | a reader's photograph, published | not live yet |
| 12-09 | F | The Bunya Pine of Villa Groppallo | Genoa | a reader's photograph, published | [live](https://ancienttrees.app/genoa/bunya-pine-of-villa-groppallo) |
| 12-09 | G | Moreton Bay Figs of Donnafugata Castle Park | Ragusa | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/ragusa/moreton-bay-figs-of-donnafugata-castle-park) |
| 12-09 | G | Moreton Bay Figs of Donnafugata Castle Park | Ragusa | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/ragusa/moreton-bay-figs-of-donnafugata-castle-park) |
| 12-10 | H |  | ? | a reader's photograph, published | not live yet |
| 12-10 | I | Alexandria Bicentennial Sweet Gum | Washington DC | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/washington-dc/alexandria-bicentennial-sweet-gum) |
| 12-10 | J |  | ? | a reader's photograph, published | not live yet |
| 12-10 | B |  | ? | a reader's photograph, published | not live yet |
| 12-10 | K | The Castle Linden of Cmurek | Trate | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/trate/castle-linden-of-cmurek) |
| 12-10 | K | The Castle Linden of Cmurek | Trate | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/trate/castle-linden-of-cmurek) |
| 12-10 | K | The Castle Linden of Cmurek | Trate | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/trate/castle-linden-of-cmurek) |
| 12-10 | L |  | ? | a reader's photograph, published | not live yet |
| 12-10 | M | The Brimmon Oak | Newtown | a reader's photograph, published | [live](https://ancienttrees.app/newtown/brimmon-oak) |
| 12-10 | M | The Brimmon Oak | Newtown | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/newtown/brimmon-oak) |
| 12-10 | M | The Oak at the Gate of the Dead | Chirk | a reader's photograph, published | [live](https://ancienttrees.app/chirk/oak-at-the-gate-of-the-dead) |
| 12-10 | M | The Oak at the Gate of the Dead | Chirk | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/chirk/oak-at-the-gate-of-the-dead) |
| 12-10 | M | Overton Yews | Overton-on-Dee | a reader's photograph, published | [live](https://ancienttrees.app/overton-on-dee/overton-yews) |
| 12-10 | M | Overton Yews | Overton-on-Dee | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/overton-on-dee/overton-yews) |
| 12-10 | M | Gresford Yew | Gresford | a reader's photograph, published | [live](https://ancienttrees.app/gresford/gresford-yew) |
| 12-10 | M | The Pear Tree in the Middle of the Field | Mrákotín | a reader's photograph, published | [live](https://ancienttrees.app/mrakotin/pear-tree-in-the-middle-of-the-field) |
| 12-10 | N |  | ? | a reader's photograph, published | not live yet |
| 12-10 | O | The Ginkgo of Villa Sciarra | Rome | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/rome/ginkgo-of-villa-sciarra) |
| 12-10 | P | The Dragon Tree of the Estrela Garden | Lisbon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lisbon/dragon-tree-of-the-estrela-garden) |
| 12-10 | P | The Dragon Tree of the Estrela Garden | Lisbon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lisbon/dragon-tree-of-the-estrela-garden) |
| 12-10 | A | The Ghost Gum of Trephina Gorge | Trephina Gorge | a reader's photograph, published | [live](https://ancienttrees.app/trephina-gorge/ghost-gum-of-trephina-gorge) |
| 12-10 | A |  | ? | a reader's photograph, published | not live yet |
| 12-09 | Q | Oak | Wellington | a reader's feedback changed the page | - |
- From 17 readers: reader M 8, reader K 3, reader A 2, reader B 2, reader G 2, reader P 2, reader C 1, reader D 1, reader E 1, reader F 1, reader H 1, reader I 1, reader J 1, reader L 1, reader N 1, reader O 1, reader Q 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-10 | The Castle Linden of Cmurek | Trate | - | hold | - |
| 2026-12-09 | photo on a reader's new tree | - | - | reject | - |
| 2026-12-08 | The Historic Citrus Grove of the Bourb | Naples | - | lead | - |
| 2026-12-08 | Oak | Wellington | - | hold | - |
| 2026-12-08 | 849E26C0-ED28-45E0-8B62-C7541CDDF313 | Baarn | - | hold | - |
| 2026-12-08 | 167FD372-BC76-44D0-B730-E51644764E6D | Baarn | - | hold | - |
| 2026-12-07 | Quercia Vallonea di Tricase | Tricase | - | hold | - |
| 2026-12-06 | 906AA288-77BA-41D3-8A2A-523401D251C1 | Hong Kong | - | lead | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-05 | The Master Oak | London | - | hold | - |
| 2026-12-04 | Deans Oak | - | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** lisbon (2 times), ancient trees in stanley park, australia, bali, bristol, chicago, denver, dresd, dresden, embu das artes, frankrij, irel, ireland, ljubljana, london, madri, madrid, miami, modena, munich.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 1161 | 372 |
| map | 325 | 173 |
| my-trees | 174 | 38 |
| feed | 106 | 22 |
| feed/person | 59 | 8 |
| unknown | 28 | 1 |
| discover/more-near-you | 25 | 7 |
| link | 21 | 10 |
| discover/trending | 15 | 6 |
| discover/person | 13 | 1 |
| map/treeMap | 11 | 2 |
| search | 9 | 8 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 25 | 7 |
| cities | 18 | 16 |
| records | 18 | 14 |
| trending | 15 | 6 |
| best | 9 | 7 |
| visitors | 4 | 4 |
| countries | 4 | 4 |
| lists | 2 | 2 |
| species | 2 | 2 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 12-01 | 5 | 49 | 10.2% | 32.0 |
| 12-02 | 10 | 49 | 20.4% | 23.9 |
| 12-03 | 5 | 39 | 12.8% | 28.4 |
| 12-04 | 11 | 42 | 26.2% | 16.9 |
| 12-05 | 4 | 45 | 8.9% | 28.2 |
| 12-06 | 15 | 65 | 23.1% | 23.7 |
| 12-07 | 6 | 63 | 9.5% | 28.8 |
| 12-08 | 2 | 45 | 4.4% | 20.5 |
| 12-09 | 12 | 71 | 16.9% | 27.3 |
| 12-10 *partial* | 6 | 35 | 17.1% | 40.8 |
| **window** | **76** | **503** | **15.1%** | |
- Top queries (10d): ancient trees app (i92, p1); ancient trees (i35, p10); ancient trees map (i3, p3); app ancient trees (i2, p1); non la trovo (i3, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-03 | 290 | 4 | 1.4% |
| 12-04 | 269 | 7 | 2.6% |
| 12-05 | 190 | 9 | 4.7% |
| 12-06 | 213 | 9 | 4.2% |
| 12-07 | 288 | 9 | 3.1% |
| 12-08 | 262 | 8 | 3.1% |
| 12-09 | 279 | 10 | 3.6% |
| **7 days** | **1791** | **56** | **3.1%** |
- Week before: 1557 impressions, 61 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-10T01:12 | 8.0 | 0 | 8 | 0 | - |
| 12-10T08:12 | 5.4 | 0 | 8 | 0 | - |
| 12-10T10:30 | 5.5 | 0 | 10 | 0 | - |
| 12-10T12:51 | 7.8 | 0 | 6 | 1 | - |
| 12-10T15:10 | 6.1 | 0 | 5 | 0 | - |
| 12-10T17:30 | 5.8 | 0 | 7 | 0 | - |
| **6 runs** | **39** | **0** | **44** | | |

- 6 of 6 produced no trees; 1 to 1 commands refused per run; last build that went live: 1h ago.

**What they made**

- Reader judge: the Seville hospital olive goes live on its reader's yes that they took the photograph
- Record when each page last changed
- Reader judge: the olive photo comes back as a tree at the Hospital Virgen del Rocio in Seville, held doubt_photo, mail asks whether they took it
- Reader judge: photo sent for the Trephina ghost gum shows an olive elsewhere, held doubt_photo as a lead
- Vendor 25 photograph file(s) onto our own domain
- LOG and code-audit: hidden tree page fetches gated
- App: a hidden tree page no longer fetches notes, photo authors or translation until it is shown (SPEED row)
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy
- Reader judge: two reader photographs on the Estrela dragon tree, one now leads
- Photographs readers sent, queued for a look; vouched ones live
- reader judge: New Orleans ambassador's mail reply filed, nothing else waiting
- smoke: one retry with a fresh test session when pushes overlap and end the first
- Readers told their tree or photograph is live, after the deploy

Machine: 11 chain attempts yesterday, 11 got real work time (~117 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c67/i282); /montreal (c1/i15); /cadiz/pohutukawa-of-parque-genoves (c1/i2); /es/alicante (c1/i2); /tangier/moreton-bay-fig-of-the-mendoubia (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'non la trovo' (i3, p1)
    - 'on android' (i1, p1)
    - 'acient trees' (i1, p9)
    - 'ancienttrees' (i1, p2)
    - 'ancienttrees.app' (i1, p1)
    - 'angeloak' (i1, p85)
    - 'app news' (i1, p1)
    - 'cartujos' (i1, p75)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 307 | 8 | 30 | 0.10 | 1 |
| Not yet rich | 643 | 15 | 35 | 0.05 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| montreal | 1 | 15 | 6.7% | 41.3 | 0.4% | montreal trees (i1, p82) |
| malaga | 0 | 15 | 0.0% | 92.1 | 0.4% | árboles históricos de málaga (i15, p92) |
| derby | 0 | 13 | 0.0% | 67.6 | 0.4% | boab prison tree derby (i2, p68) |
| fortingall | 0 | 12 | 0.0% | 48.2 | 0.4% | fortingall yew photos (i2, p31) |
| tenerife | 0 | 10 | 0.0% | 81.7 | 0.4% | drago centenario (i2, p86) |

- Plus 255 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 1 people in 7 days, 0 of them got in afterwards.

## 2026-12-09 (previous UTC day)

**Today: 4 android waitlist signups arrived yesterday (2461 total); 3 tree submissions and 7 feedback reports arrived yesterday (886 submissions of every kind in all); 4 accounts were opened yesterday (1347 accounts in all).**

**North star: 481 people have uploaded a tree or photo of their own (+47 this week); 93 of them did it on more than one day (+18). 943 of 5351 trees have a photograph of their own (+64 this week); 678 only a stock photo, 3730 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 77 | 323 |
| ... of which from search | every search engine | 17 | 43 |
| ... from Google | Google's recovery | 12 | 32 |
| ... from Bing | Bing | 0 | 7 |
| Website visitors who came back | people who stay | 34 | 82 |
| App downloads (first-time) | people | 409 | 959 |
| New accounts | people | 75 | 139 |
| Phones back within 30 days | people who stay | 7 of 17 | 5 of 13 |
| Trees saved to Want to go | intent | 72 | 158 |
| Trees collected | goal 1: stood at a tree | 115 | 165 |
| Readers' contributions | data: trees, photos, corrections | 161 | 203 |
| Worth-it votes | one tap, not a contribution | 39 | 55 |
| Shares (app and web) | word of mouth, since 10-30 | 116 | 137 |
| Visits from a shared link | what sharing brings | 11 | 25 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 26 Oct | 13 | 15% | - | 23% | - |
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | ... | ... |
| 16 Nov | 3373 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1559 | ... | ... | ... | ... |
| 30 Nov | 615 | ... | ... | ... | ... |

**Quality**: Web red, iOS red, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | grey: no checks wired yet |
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | green | grey: no checks wired yet |

**Plus question** (19 answers, 0 new; 9 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 7 |
| A richer log of every tree you've collected | 7 |
| Something else | 7 |
| Seasonal alerts when trees are at their best | 6 |
| Download offline maps | 4 |

**Fixed since 3 Dec: 9.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 9 Dec | iPhone | Feed crashed on open in Japanese: the ja 'Photographed %lld trees in %@' put %@ first without position numbers | a person | yes |
| 9 Dec | iPhone | Feed and Discover photos flashed grey on every tab switch: the cached picture was drawn only after .task ran, and avatars used AsyncImage | a person | no |
| 9 Dec | iPhone | A tree you added still opened as a pushed page from its map card, not the one-sheet rise | a person | no |
| 9 Dec | iPhone | Android map search is really slow while typing (Hidde on his Samsung, build 12): every keystroke folded every place, species and other na... | a person | yes |
| 8 Dec | Android | Android: Send another link on Check your email spun for good and sent nothing; the screen's scope was cancelled mid-request (build 12, si... | a person | yes |
| 8 Dec | Web | Search found a country only by its English name: Suisse, Zwitserland, Schweiz found nothing, on the website and in both apps | a person | yes |
| 8 Dec | Web | The map's Share button in the head did nothing: /explore never loaded share-js | a person | yes |
| 8 Dec | Web | A country searched on the map kept the whole map's text (What is on this map, tightest walks, islands) under it | a person | yes |
| 7 Dec | Web | A sighting folded into a live tree (sent twice) kept status sent, so its /t page showed it as not added | a person | yes |

**New ambassadors yesterday: 7.** Silver Sequoia 0551 (Llangernyw); Silver Sequoia 0551 (Wrexham); Silver Sequoia 0551 (Chirk); Rob McBride (Newtown); a reader (Chirk); a reader (Wrexham); a reader (Llangernyw). Each got the mail and the badge automatically; 84 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (2; everything else handled and recorded, 150 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2335 | your call | photo yes for the Wellington Wellingtonia recorded on the lead; still held, the spot is unreadable what3words; other four trees' photos unanswered; draft reply in drafts/ |
| feedback 2347 | your call | New Orleans ambassador says he moved to New Mexico and points to his oak blog as a reference; his badge and any photo ask are Hidde's, and two earlier replies to him (drafts/reply-bill-guion-*-11-28, -12-01) are still unsent, so this folds into those rather than a third draft |

Reader judge: 25 agent minutes yesterday, 265 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 12-03 | 12-04 | 12-05 | 12-06 | 12-07 | 12-08 | 12-09 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 23 | 15 | 14 | 19 | 18 | 14 | 9 | **112** |
| New accounts | 13 | 7 | 9 | 17 | 14 | 11 | 4 | **75** |
| Saves | 12 | 4 | 4 | 7 | 25 | 12 | 8 | **72** |
| Android waitlist | 5 | 2 | 1 | 4 | 2 | 1 | 4 | **19** |
| App downloads | 33 | 46 | 25 | 161 | 54 | 37 | – | **356** |
| App deletions | 6 | 5 | 6 | 15 | 6 | 6 | – | **44** |
| App phones | 242 | 241 | 253 | 369 | 234 | 215 | 191 | **1409** |
| Trees opened in the app | 315 | 329 | 270 | 657 | 355 | 256 | 288 | **2470** |
| Trees collected | 5 | 4 | 5 | 11 | 8 | 8 | 3 | **44** |
| Trees sent | 6 | 3 | 5 | 9 | 24 | 13 | 3 | **63** |
| Feedback | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| Correction on a tree | 0 | 0 | 0 | 1 | 0 | 0 | 3 | **4** |
| Pin moved | 2 | 2 | 1 | 1 | 0 | 1 | 0 | **7** |
| Report on a tree | 0 | 0 | 3 | 1 | 0 | 0 | 0 | **4** |
| Worth-it votes | 7 | 1 | 2 | 17 | 3 | 6 | 3 | **39** |
| Ambassador asks | 0 | 2 | 0 | 1 | 0 | 0 | 0 | **3** |
| Website photos | 7 | 0 | 0 | 0 | 1 | 3 | 0 | **11** |
| iPhone photos | 11 | 16 | 15 | 23 | 33 | 15 | 7 | **120** |
| Android photos | 0 | 0 | 0 | 1 | 3 | 1 | 0 | **5** |
| Tree notes | 6 | 5 | 0 | 4 | 0 | 1 | 1 | **17** |
| Photo likes | 0 | 0 | 0 | 30 | 7 | 9 | 14 | **60** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect:** none waiting. Every tree a stranger sent has your answer.

**Waiting for you** (what the runs left for you since 2026-12-09)

- 12-09: next build carries fix for the FeedPeopleRow `suggestions` crash in Japanese.
- 12-09: paste supabase/ambassadors-anon-public-only.sql (strangers saw the account id and place of "not public" ambassadors; signed-in readers keep every row).
- 12-09: the call with Rob is 29 December 10:30; his questions were about importing data (CSV, Excel, databases) and whether the app stays free.
- 12-09: add it to the allow-list in the Supabase dashboard.
- 12-09: build 50 is made once iOS CI is green on main.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-08 | A |  | ? | a reader's photograph, published | not live yet |
| 12-08 | B |  | ? | a reader's photograph, published | not live yet |
| 12-08 | B |  | ? | a reader's photograph, published | not live yet |
| 12-08 | C |  | ? | a reader's photograph, published | not live yet |
| 12-08 | D | The Three Black Pines of Capodimonte | Naples | a reader's photograph, published | [live](https://ancienttrees.app/naples/three-black-pines-of-capodimonte) |
| 12-08 | D | The Camphor of the Royal Orchard | Naples | a reader's photograph, published | [live](https://ancienttrees.app/naples/camphor-of-the-royal-orchard) |
| 12-08 | D | The Evergreen Oak at the Orchard Gate | Naples | a reader's photograph, published | [live](https://ancienttrees.app/naples/evergreen-oak-at-the-orchard-gate) |
| 12-08 | E | The Holm Oak of Cimetière des Rois | Geneva | a reader's photograph, published | [live](https://ancienttrees.app/geneva/holm-oak-of-cimetiere-des-rois) |
| 12-08 | F | The Boundary Beech of Solàn | Imèr | a reader's photograph, published | [live](https://ancienttrees.app/imer/boundary-beech-of-solan) |
| 12-08 | G |  | ? | a reader's photograph, published | not live yet |
| 12-08 | H | Quercia Vallonea di Tricase | Tricase | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tricase/quercia-vallonea-di-tricase) |
| 12-08 | I | The Castle Linden of Cmurek | Trate | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/trate/castle-linden-of-cmurek) |
| 12-08 | J |  | ? | a reader's photograph, published | not live yet |
| 12-08 | K | The Paineira of Jardim Alfredo Keil | Lisbon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lisbon/paineira-of-jardim-alfredo-keil) |
| 12-08 | K | The Paineira of Jardim Alfredo Keil | Lisbon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lisbon/paineira-of-jardim-alfredo-keil) |
| 12-08 | L | Battle of Nashville Oak | Nashville | a reader's photograph, published | [live](https://ancienttrees.app/nashville/battle-of-nashville-oak) |
| 12-08 | M | The Chinese Garden Live Oak | Los Angeles | a reader's photograph, published | [live](https://ancienttrees.app/los-angeles/chinese-garden-live-oak) |
| 12-08 | N | The Sorin Oak | Austin | a reader's photograph, published | [live](https://ancienttrees.app/austin/sorin-oak) |
| 12-08 | O | Gija Jumulu | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/gija-jumulu) |
| 12-09 | P | Port Jackson Fig, The Cloisters | Perth | a reader's photograph, published | [live](https://ancienttrees.app/perth/port-jackson-fig-the-cloisters) |
| 12-09 | Q |  | ? | a reader's photograph, published | not live yet |
| 12-09 | R |  | ? | a reader's photograph, published | not live yet |
| 12-09 | S |  | ? | a reader's photograph, published | not live yet |
| 12-09 | T | The Bunya Pine of Villa Groppallo | Genoa | a reader's photograph, published | [live](https://ancienttrees.app/genoa/bunya-pine-of-villa-groppallo) |
| 12-09 | H | Moreton Bay Figs of Donnafugata Castle Park | Ragusa | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/ragusa/moreton-bay-figs-of-donnafugata-castle-park) |
| 12-09 | H | Moreton Bay Figs of Donnafugata Castle Park | Ragusa | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/ragusa/moreton-bay-figs-of-donnafugata-castle-park) |
| 12-08 | G | Oak tree in mudeford woods | Christchurch | a reader's tree changed the page | - |
| 12-08 | L | Battle of Nashville Oak | Nashville | a reader's correction changed the page | - |
| 12-08 | U | E40C2304-4B99-404C-90FA-F07B5F959B27 | Denver | a reader's feedback changed the page | - |
| 12-09 | J | Oak | Wellington | a reader's feedback changed the page | - |
- From 21 readers: reader D 3, reader H 3, reader B 2, reader G 2, reader J 2, reader K 2, reader L 2, reader A 1, reader C 1, reader E 1, reader F 1, reader I 1, reader M 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader R 1, reader S 1, reader T 1, reader U 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-09 | photo on a reader's new tree | - | - | reject | - |
| 2026-12-08 | The Historic Citrus Grove of the Bourb | Naples | - | lead | - |
| 2026-12-08 | Oak | Wellington | - | hold | - |
| 2026-12-08 | 849E26C0-ED28-45E0-8B62-C7541CDDF313 | Baarn | - | hold | - |
| 2026-12-08 | 167FD372-BC76-44D0-B730-E51644764E6D | Baarn | - | hold | - |
| 2026-12-07 | Quercia Vallonea di Tricase | Tricase | - | hold | - |
| 2026-12-06 | 906AA288-77BA-41D3-8A2A-523401D251C1 | Hong Kong | - | lead | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-06 | The Camperdown Elm | New York | - | hold | - |
| 2026-12-05 | The Master Oak | London | - | hold | - |
| 2026-12-04 | Deans Oak | - | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |
| 2026-12-04 | Plantation Woods Senegal mahogany | Fort Lauderdale | - | hold | - |

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** london (4 times), australia (2 times), padova (2 times), tw2 6rh (2 times), a cor, antwer, bolo, california, colorado, dundee, firenze, glasgow, hamburg, malibu, montezuma, new or, new zealand, populus de, san, tree of life.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 2 | hang | 1.0.6 (48) | main (AncientTreesApp.swift:0) | 1 | 2026-12-05 | no code fix yet |
| 1 | crash | 1.0.6 (48) | main (AncientTreesApp.swift:0) | 1 | 2026-12-08 | no code fix yet |
- Builds not from the App Store (Xcode or review): 1 report(s) on build 50.

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 1117 | 353 |
| map | 301 | 164 |
| my-trees | 150 | 34 |
| feed | 96 | 17 |
| feed/person | 32 | 7 |
| unknown | 25 | 1 |
| discover/more-near-you | 25 | 7 |
| discover/index | 23 | 5 |
| link | 16 | 8 |
| discover/trending | 16 | 7 |
| discover/collection | 15 | 7 |
| discover/person | 13 | 1 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 25 | 7 |
| records | 24 | 18 |
| cities | 18 | 16 |
| trending | 16 | 7 |
| best | 8 | 6 |
| visitors | 4 | 4 |
| countries | 4 | 4 |
| lists | 3 | 3 |
| species | 2 | 2 |
| islands | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-30 | 24 | 76 | 31.6% | 25.0 |
| 12-01 | 5 | 49 | 10.2% | 32.0 |
| 12-02 | 10 | 49 | 20.4% | 23.9 |
| 12-03 | 5 | 39 | 12.8% | 28.4 |
| 12-04 | 11 | 42 | 26.2% | 16.9 |
| 12-05 | 4 | 45 | 8.9% | 28.2 |
| 12-06 | 15 | 65 | 23.1% | 23.7 |
| 12-07 | 6 | 63 | 9.5% | 28.8 |
| 12-08 | 2 | 45 | 4.4% | 20.5 |
| 12-09 *partial* | 11 | 49 | 22.4% | 25.1 |
| **window** | **93** | **522** | **17.8%** | |
- Top queries (10d): ancient trees app (i106, p1); ancient trees (i29, p9); ancient trees map (i3, p3); ancienttrees.app (i2, p1); app ancient trees (i2, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-03 | 290 | 4 | 1.4% |
| 12-04 | 269 | 7 | 2.6% |
| 12-05 | 190 | 9 | 4.7% |
| 12-06 | 213 | 9 | 4.2% |
| 12-07 | 288 | 9 | 3.1% |
| 12-08 | - | - | 0.0% |
| 12-09 | - | - | 0.0% |
| **7 days** | **1250** | **38** | **3.0%** |
- Week before: 1557 impressions, 61 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.

Machine: 11 chain attempts yesterday, 11 got real work time (~90 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c82/i306); /montreal (c1/i12); /munich (c1/i3); /tangier/moreton-bay-fig-of-the-mendoubia (c1/i3); /cadiz/pohutukawa-of-parque-genoves (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'non la trovo' (i3, p1)
    - 'ancienttrees.app' (i2, p1)
    - 'on android' (i1, p1)
    - 'acient trees' (i1, p9)
    - 'angeloak' (i1, p85)
    - 'app news' (i1, p1)
    - 'cartujos' (i1, p75)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 304 | 10 | 30 | 0.10 | 1 |
| Not yet rich | 634 | 14 | 32 | 0.05 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| malaga | 0 | 13 | 0.0% | 92.3 | 0.4% | árboles históricos de málaga (i13, p92) |
| montreal | 1 | 12 | 8.3% | 36.5 | 0.4% | montreal trees (i1, p82) |
| fortingall | 0 | 11 | 0.0% | 46.4 | 0.4% | fortingall yew photos (i2, p31) |
| tenerife | 0 | 11 | 0.0% | 76.6 | 0.4% | drago centenario (i2, p86) |

- Plus 256 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 2 people in 7 days, 0 of them got in afterwards.

## 2026-12-08 (previous UTC day)

**Today: an android waitlist signup arrived yesterday (2456 total); 13 tree submissions and 2 feedback reports arrived yesterday (876 submissions of every kind in all); 11 accounts were opened yesterday (1341 accounts in all).**

**North star: 478 people have uploaded a tree or photo of their own (+51 this week); 92 of them did it on more than one day (+17). 937 of 5347 trees have a photograph of their own (+71 this week); 678 only a stock photo, 3732 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 94 | 403 |
| ... of which from search | every search engine | 18 | 75 |
| ... from Google | Google's recovery | 13 | 57 |
| ... from Bing | Bing | 0 | 9 |
| Website visitors who came back | people who stay | 43 | 93 |
| App downloads (first-time) | people | 474 | 1531 |
| New accounts | people | 82 | 169 |
| Phones back within 30 days | people who stay | - | - |
| Trees saved to Want to go | intent | 75 | 292 |
| Trees collected | goal 1: stood at a tree | - | - |
| Readers' contributions | data: trees, photos, corrections | 176 | 219 |
| Worth-it votes | one tap, not a contribution | 39 | 60 |
| Shares (app and web) | word of mouth, since 10-30 | 32 | 14 |
| Visits from a shared link | what sharing brings | 11 | 36 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Quality**: Web red, iOS red, Android grey, Backup red. Backup: Hidde's one-time setup in BACKUP_RESTORE.md.

| | Web | iOS | Android |
|---|---|---|---|
| Next version | green | red: iOS build failure on main | grey: no checks wired yet |
| Live | red: photographs look soft, oversized or broken on the live site (photos-live.yml; python3 scripts/photocheck.py --live names them) | red: crash burst on a store build | grey: no checks wired yet |

**Plus question** (19 answers, 0 new; 9 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 7 |
| A richer log of every tree you've collected | 7 |
| Something else | 7 |
| Seasonal alerts when trees are at their best | 6 |
| Download offline maps | 4 |

**Fixed since 3 Dec: 8.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 8 Dec | Android | Android: Send another link on Check your email spun for good and sent nothing; the screen's scope was cancelled mid-request (build 12, si... | a person | yes |
| 8 Dec | Web | Search found a country only by its English name: Suisse, Zwitserland, Schweiz found nothing, on the website and in both apps | a person | yes |
| 8 Dec | Web | The map's Share button in the head did nothing: /explore never loaded share-js | a person | yes |
| 8 Dec | Web | A country searched on the map kept the whole map's text (What is on this map, tightest walks, islands) under it | a person | yes |
| 7 Dec | Web | A sighting folded into a live tree (sent twice) kept status sent, so its /t page showed it as not added | a person | yes |
| 7 Dec | Web | A country picked in the search elsewhere opened /explore on the timezone guess (Amsterdam, 'No trees mapped here yet') until the map had... | a person | yes |
| 7 Dec | Web | After a city was picked in the map's search, the header search showed no results (soft page swap removed its listeners), so Australia cou... | a person | yes |
| 7 Dec | Web | A reader's tree filed as a lead before its photographs reached the database was judged without them (held not_special 'no photograph'), a... | a person | yes |

**New ambassadors yesterday: 1.** Gnarled Olive 7800 (Trate). Each got the mail and the badge automatically; 77 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you: nothing.** Feedback handled and recorded: 145 (`python3 scripts/feedback.py`). Reader judge: 55 agent minutes yesterday, 282 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 12-02 | 12-03 | 12-04 | 12-05 | 12-06 | 12-07 | 12-08 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 28 | 23 | 15 | 14 | 19 | 18 | 13 | **130** |
| New accounts | 11 | 13 | 7 | 9 | 17 | 14 | 11 | **82** |
| Saves | 11 | 12 | 4 | 4 | 7 | 25 | 12 | **75** |
| Android waitlist | 7 | 5 | 2 | 1 | 4 | 2 | 1 | **22** |
| App downloads | 53 | 33 | 46 | 25 | 161 | 54 | – | **372** |
| App deletions | 3 | 6 | 5 | 6 | 15 | 6 | – | **41** |
| Trees sent | 14 | 6 | 3 | 5 | 9 | 24 | 13 | **74** |
| Feedback | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| Correction on a tree | 3 | 0 | 0 | 0 | 1 | 0 | 0 | **4** |
| Pin moved | 0 | 2 | 2 | 1 | 1 | 0 | 1 | **7** |
| Report on a tree | 0 | 0 | 0 | 3 | 1 | 0 | 0 | **4** |
| Worth-it votes | 3 | 7 | 1 | 2 | 17 | 3 | 6 | **39** |
| Ambassador asks | 0 | 0 | 2 | 0 | 1 | 0 | 0 | **3** |
| Website photos | 1 | 7 | 0 | 0 | 0 | 1 | 2 | **11** |
| iPhone photos | 24 | 11 | 16 | 15 | 23 | 33 | 15 | **137** |
| Android photos | 0 | 0 | 0 | 0 | 1 | 3 | 1 | **5** |
| Tree notes | 7 | 6 | 5 | 0 | 4 | 0 | 1 | **23** |
| Photo likes | 1 | 0 | 0 | 0 | 30 | 7 | 9 | **47** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (5 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-08 | A | Wellingtonia | Wellington | - | 800 cm | hold | - |
| 2026-12-08 | A | Copper Beach | Wellington | - | 300 cm | hold | - |
| 2026-12-08 | A | Oak (2 photos) | Wellington | - | 500 cm | hold | - |
| 2026-12-08 | A | Lucombe Oak | Wellington | - | 600 cm | hold | - |
| 2026-12-07 | B | London Plane in Rome | - | London Plane | 560 cm | hold | - |
- From 2 readers: reader A 4, reader B 1.
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-08)

- 12-09: the reader wrote to you by name. A suggested reply is in drafts/reply-reader-1000195-2026-12-09.md. The tree still sits in the Willistown place file, so its address starts /willistown/. Moving it to a Malvern place of its own is your call (the draft says what that involves).
- 12-08: GitHub Pages allows a 1 GB site. Photographs alone are 2.35 GB, so getting under 1 GB means serving them from somewhere other than the website deploy. The proposal: **put the photographs in Supabase Storage**, on the Pro plan we already pay for. It already serves readers' uploads and avatars to ...
- 12-08: build 12 is ready to upload**, at out/play/ancient-trees-0.1.0-12.aab (the bundle without the wall is renamed OLD-…).
- 12-08: paste supabase/note-hearts-answers.sql**; until then nothing shows and the answers wait in data/note-answers.json, pushed by the next note scan. The phones show it from their next build.
- 12-08: paste supabase/suggested-more.sql in the Supabase SQL editor.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-07 | C |  | ? | a reader's photograph, published | not live yet |
| 12-07 | D |  | ? | a reader's photograph, published | not live yet |
| 12-07 | E |  | ? | a reader's photograph, published | not live yet |
| 12-07 | F |  | ? | a reader's photograph, published | not live yet |
| 12-07 | G |  | ? | a reader's photograph, published | not live yet |
| 12-07 | H | The Sea Grape of Plantation Gardens | Fort Lauderdale | a reader's photograph, published | [live](https://ancienttrees.app/fort-lauderdale/sea-grape-of-plantation-gardens) |
| 12-07 | H | The Sea Grape of Plantation Gardens | Fort Lauderdale | a reader's photograph, published | [live](https://ancienttrees.app/fort-lauderdale/sea-grape-of-plantation-gardens) |
| 12-07 | G | The Fig of Monier Road Park | Brisbane | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/brisbane/fig-of-monier-road-park) |
| 12-07 | I | The Remnant River Red Gum of Edinburgh Gardens | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/remnant-river-red-gum-of-edinburgh-gardens) |
| 12-07 | I | The Gum by the Edinburgh Gardens Skate Bowl | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/gum-by-the-edinburgh-gardens-skate-bowl) |
| 12-07 | I | The Finer Holm Oak of Edinburgh Gardens | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/finer-holm-oak-of-edinburgh-gardens) |
| 12-07 | I | The Southern Mahogany of Edinburgh Gardens | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/southern-mahogany-of-edinburgh-gardens) |
| 12-07 | J |  | ? | a reader's photograph, published | not live yet |
| 12-07 | K | The Venerable Tree of the Bilezikçi Estate | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/venerable-tree-of-the-bilezikci-estate) |
| 12-07 | K | The Sentinel Oak of Şile | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/sentinel-oak-of-sile) |
| 12-07 | K | The Waterfall Tree near Gebze | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/waterfall-tree-near-gebze) |
| 12-07 | K | The Knotted Tree of Beykoz | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/knotted-tree-of-beykoz) |
| 12-07 | K | The Knotted Tree of Beykoz | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/knotted-tree-of-beykoz) |
| 12-07 | K | The Streamside Tree of Beykoz | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/streamside-tree-of-beykoz) |
| 12-07 | K | The Oldest Plane of Bahçeköy | Istanbul | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/istanbul/oldest-plane-of-bahcekoy) |
| 12-07 | K | The Ahtapot Çınar | Istanbul | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/istanbul/ahtapot-cnar) |
| 12-07 | K | The Ahtapot Çınar | Istanbul | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/istanbul/ahtapot-cnar) |
| 12-07 | K | The Mistletoe Tree of the Valide Sultan Dam | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/mistletoe-tree-of-the-valide-sultan-dam) |
| 12-07 | K | The Old Oak by Bathonea | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/old-oak-by-bathonea) |
| 12-07 | K | The Twisting Oak of Bathonea | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/twisting-oak-of-bathonea) |
| 12-07 | K | The Fountain Plane of Küçükçekmece | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/fountain-plane-of-kucukcekmece) |
| 12-07 | K | The Knuckled Lane Tree of Küçükçekmece | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/knuckled-lane-tree-of-kucukcekmece) |
| 12-07 | K | The Four Red-Barked Trees near Bahçeköy | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/four-red-barked-trees-near-bahcekoy) |
| 12-07 | L | The Montezuma Cypress of Fern Gully | Melbourne | a reader's photograph, published | [live](https://ancienttrees.app/melbourne/montezuma-cypress-of-fern-gully) |
| 12-07 | M | The Yews by Summerhouse Lake | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/yews-by-summerhouse-lake) |
| 12-07 | N |  | ? | a reader's photograph, published | not live yet |
| 12-07 | O | Grimston's Oak | London | a reader's photograph, published | [live](https://ancienttrees.app/london/grimstons-oak) |
| 12-07 | P |  | ? | a reader's photograph, published | not live yet |
| 12-07 | Q | The Bagolaro of Piazza Hortis | Trieste | a reader's photograph, published | [live](https://ancienttrees.app/trieste/bagolaro-of-piazza-hortis) |
| 12-07 | R |  | ? | a reader's photograph, published | not live yet |
| 12-07 | R |  | ? | a reader's photograph, published | not live yet |
| 12-07 | S |  | ? | a reader's photograph, published | not live yet |
| 12-08 | J |  | ? | a reader's photograph, published | not live yet |
| 12-08 | T |  | ? | a reader's photograph, published | not live yet |
| 12-08 | T |  | ? | a reader's photograph, published | not live yet |
| 12-08 | U |  | ? | a reader's photograph, published | not live yet |
| 12-08 | V | The Three Black Pines of Capodimonte | Naples | a reader's photograph, published | [live](https://ancienttrees.app/naples/three-black-pines-of-capodimonte) |
| 12-08 | V | The Camphor of the Royal Orchard | Naples | a reader's photograph, published | [live](https://ancienttrees.app/naples/camphor-of-the-royal-orchard) |
| 12-08 | V | The Evergreen Oak at the Orchard Gate | Naples | a reader's photograph, published | [live](https://ancienttrees.app/naples/evergreen-oak-at-the-orchard-gate) |
| 12-08 | W | The Holm Oak of Cimetière des Rois | Geneva | a reader's photograph, published | [live](https://ancienttrees.app/geneva/holm-oak-of-cimetiere-des-rois) |
| 12-08 | X | The Boundary Beech of Solàn | Imèr | a reader's photograph, published | [live](https://ancienttrees.app/imer/boundary-beech-of-solan) |
| 12-08 | Y |  | ? | a reader's photograph, published | not live yet |
| 12-08 | Z | Quercia Vallonea di Tricase | Tricase | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/tricase/quercia-vallonea-di-tricase) |
| 12-08 | A1 | The Castle Linden of Cmurek | Trate | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/trate/castle-linden-of-cmurek) |
| 12-08 | B1 | The Paineira of Jardim Alfredo Keil | Lisbon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lisbon/paineira-of-jardim-alfredo-keil) |
| 12-08 | B1 | The Paineira of Jardim Alfredo Keil | Lisbon | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/lisbon/paineira-of-jardim-alfredo-keil) |
| 12-08 | C1 | Battle of Nashville Oak | Nashville | a reader's photograph, published | [live](https://ancienttrees.app/nashville/battle-of-nashville-oak) |
| 12-08 | D1 | The Chinese Garden Live Oak | Los Angeles | a reader's photograph, published | [live](https://ancienttrees.app/los-angeles/chinese-garden-live-oak) |
| 12-08 | E1 | The Sorin Oak | Austin | a reader's photograph, published | [live](https://ancienttrees.app/austin/sorin-oak) |
| 12-08 | F1 | Gija Jumulu | Perth | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/perth/gija-jumulu) |
| 12-08 | Y | Oak tree in mudeford woods | Christchurch | a reader's tree changed the page | - |
| 12-08 | C1 | Battle of Nashville Oak | Nashville | a reader's correction changed the page | - |
- From 30 readers: reader K 15, reader I 4, reader V 3, reader B1 2, reader C1 2, reader G 2, reader H 2, reader J 2, reader R 2, reader T 2, reader Y 2, reader A1 1, reader C 1, reader D 1, reader D1 1, reader E 1, reader E1 1, reader F 1, reader F1 1, reader L 1, reader M 1, reader N 1, reader O 1, reader P 1, reader Q 1, reader S 1, reader U 1, reader W 1, reader X 1, reader Z 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-08 | The Historic Citrus Grove of the Bourb | Naples | - | lead | - |
| 2026-12-08 | Oak | Wellington | - | hold | - |
| 2026-12-08 | 849E26C0-ED28-45E0-8B62-C7541CDDF313 | Baarn | - | hold | - |
| 2026-12-08 | 167FD372-BC76-44D0-B730-E51644764E6D | Baarn | - | hold | - |
| 2026-12-07 | Quercia Vallonea di Tricase | Tricase | - | hold | - |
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

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** swi (8 times), tha (8 times), london (6 times), australia (3 times), linden of linn (3 times), suisse (3 times), thail (3 times), nice (2 times), zurich (2 times), brus, cagli, fontainebleau, jap, japan, kalifornien, kyoto, lisboa, melbourne, milan, minnea.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 2 | hang | 1.0.6 (48) | main (AncientTreesApp.swift:0) | 1 | 2026-12-05 | no code fix yet |
| 1 | crash | 1.0.6 (48) | main (AncientTreesApp.swift:0) | 1 | 2026-12-08 | none |
- **act** (rung 2): main (AncientTreesApp.swift:0) on store build 1.0.6 (48): 1 crash(es) on 1 phone(s) in 24h. Answer it in data/crash-fixes.json: first_fixed_build with the fix, or answered_at plus what was looked at when no cause is found. First check whether a server-side fix stops it (a data row the app trips on, like the empty-tree PATCH of 2026-10-16). If one does, apply it, add server_remedy and contained_at to its data/crash-fixes.json entry, and log 'contained, ships with next build': then it is not urgent. Fix it in the app source on main, in a .claude/worktrees/ worktree (the app rules), with a unit test that reproduces it where possible, and merge so the next archive carries it. Add it to data/crash-fixes.json (signature, build, fix_commit, first_fixed_build = the next build number) and log 'For Hidde: next build carries fix for <signature>' in LOG.md. The night run never archives, uploads or submits; Hidde does.

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-29 | 25 | 70 | 35.7% | 20.5 |
| 11-30 | 24 | 76 | 31.6% | 25.0 |
| 12-01 | 5 | 49 | 10.2% | 32.0 |
| 12-02 | 10 | 49 | 20.4% | 23.9 |
| 12-03 | 5 | 39 | 12.8% | 28.4 |
| 12-04 | 11 | 42 | 26.2% | 16.9 |
| 12-05 | 4 | 45 | 8.9% | 28.2 |
| 12-06 | 15 | 65 | 23.1% | 23.7 |
| 12-07 | 6 | 63 | 9.5% | 28.8 |
| 12-08 *partial* | 2 | 21 | 9.5% | 25.2 |
| **window** | **107** | **519** | **20.6%** | |
- Top queries (10d): ancient trees app (i122, p1); ancient trees (i21, p11); ancient trees map (i4, p4); ancienttrees.app (i2, p1); non la trovo (i3, p1)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 12-01 | 291 | 11 | 3.8% |
| 12-02 | 290 | 10 | 3.4% |
| 12-03 | 290 | 4 | 1.4% |
| 12-04 | 269 | 7 | 2.6% |
| 12-05 | 190 | 9 | 4.7% |
| 12-06 | 213 | 9 | 4.2% |
| 12-07 | - | - | 0.0% |
| **7 days** | **1543** | **50** | **3.2%** |
- Week before: 1548 impressions, 60 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-08T01:08 | 9.2 | 1 | 6 | 0 | Bryn Coed +1 |
| 12-08T14:51 | 4.9 | 0 | 6 | 0 | - |
| **2 runs** | **14** | **1** | **12** | | |

- 1 of 2 produced no trees; last build that went live: 0h ago.

**What they made**

- Readers told their tree or photograph is live, after the deploy
- reader judge: the Knobbly Chestnut Oak renamed for Malvern Retreat, as its reader asked
- Record when each page last changed
- reader judge: a reader's photograph of Perth's Gija Jumulu boab (per_001) leads its page
- reader judge: Denver's Shakespeare Elm pinned on Denver Forestry's inventory point, confirmed
- Readers told their tree or photograph is live, after the deploy
- reader judge: a reader's photograph of the Sorin Oak (aus_008) leads its page, the tree's first
- Record when each page last changed
- reader judge: a reader's photographs of the Huntington's Chinese Garden Live Oak (lax_018) on its page, pin confirmed by their GPS fix
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy
- reader judge: two deleted Baarn test trees closed, Hidde's Baarn test account marked ours
- reader judge: a fifth Wellington Tree Tales tip (Fiona's Oak) held doubt_photo
- reader judge: first photograph of the Battle of Nashville Oak; three Wellington tips held doubt_photo

Machine: 12 chain attempts yesterday, 12 got real work time (~97 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c96/i306); /montreal (c1/i13); /munich (c1/i3); /tangier/moreton-bay-fig-of-the-mendoubia (c1/i3); /cadiz/pohutukawa-of-parque-genoves (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'non la trovo' (i3, p1)
    - 'ancienttrees.app' (i2, p1)
    - 'acient trees' (i1, p9)
    - 'angeloak' (i1, p85)
    - 'app news' (i1, p1)
    - 'barlind tre' (i1, p89)
    - 'cartujos' (i1, p75)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 302 | 10 | 25 | 0.08 | 1 |
| Not yet rich | 630 | 15 | 33 | 0.05 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| montreal | 1 | 13 | 7.7% | 40.5 | 0.4% | montreal trees (i1, p82) |
| malaga | 0 | 13 | 0.0% | 92.2 | 0.4% | árboles históricos de málaga (i13, p92) |

- Plus 257 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, tenerife, berlin.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 2 people in 7 days, 0 of them got in afterwards.

## 2026-12-07 (previous UTC day)

**Today: 2 android waitlist signups arrived yesterday (2455 total); 24 tree submissions and 4 feedback reports arrived yesterday (863 submissions of every kind in all); 14 accounts were opened yesterday (1331 accounts in all).**

**North star: 471 people have uploaded a tree or photo of their own (+47 this week); 87 of them did it on more than one day (+14). 921 of 5339 trees have a photograph of their own (+64 this week); 681 only a stock photo, 3737 none.**

**The numbers that matter** (this week against the week before; strangers only)

| Number | Why | This week | Week before |
|---|---|---:|---:|
| New website visitors | people | 127 | 421 |
| ... of which from search | every search engine | 21 | 92 |
| ... from Google | Google's recovery | 15 | 76 |
| ... from Bing | Bing | 2 | 7 |
| Website visitors who came back | people who stay | 51 | 92 |
| App downloads (first-time) | people | 523 | 1593 |
| New accounts | people | 85 | 229 |
| Phones back within 30 days | people who stay | 7 of 16 | 13 of 35 |
| Trees saved to Want to go | intent | 115 | 374 |
| Trees collected | goal 1: stood at a tree | 98 | 221 |
| Readers' contributions | data: trees, photos, corrections | 203 | 286 |
| Worth-it votes | one tap, not a contribution | 37 | 65 |
| Shares (app and web) | word of mouth, since 10-30 | 82 | 181 |
| Visits from a shared link | what sharing brings | 19 | 30 |

Website visitors are Google Analytics' count, so only people who accepted the cookie bar; a visitor who comes back on another browser or device counts as new, and GA cannot leave our own visits out, so read the came-back row as a direction, not a count. The 30-day row is the phones that arrived five weeks ago, so it moves slowly.

**Return per week** (phones by the week they first opened the app; the share seen again in their week 2 and week 4; "uploaders" are the phones that sent a tree or photo in their first three days; strangers only; "..." until every phone of that week has had the whole window)

| Arrived (week of) | Phones | Week 2 | Week 2, uploaders | Week 4 | Week 4, uploaders |
|---|---:|---:|---:|---:|---:|
| 26 Oct | 13 | 15% | - | 23% | - |
| 02 Nov | 17 | 24% | 100% of 2 | 24% | 50% of 2 |
| 09 Nov | 3571 | 12% | 35% of 93 | ... | ... |
| 16 Nov | 3373 | 14% | 30% of 138 | ... | ... |
| 23 Nov | 1558 | ... | ... | ... | ... |
| 30 Nov | 614 | ... | ... | ... | ... |

**Quality**: Web orange, iOS green, Android grey, Backup green.

| | Web | iOS | Android |
|---|---|---|---|
| Open bugs | orange: 1 open, 1 found by people | green | grey: no checks wired yet |

**Plus question** (19 answers, 0 new; 9 asked to be told; 12 wrote an idea, read them with `python3 scripts/plus_answers.py`; up to two each)

| Choice | Picked by |
|---|---:|
| Recommended tree walks for a city trip | 7 |
| A richer log of every tree you've collected | 7 |
| Something else | 7 |
| Seasonal alerts when trees are at their best | 6 |
| Download offline maps | 4 |

**Fixed since 3 Dec: 3.**

| Day | Where | What was wrong | Found by | Test |
|---|---|---|---|---|
| 7 Dec | Web | A sighting folded into a live tree (sent twice) kept status sent, so its /t page showed it as not added | a person | yes |
| 7 Dec | Web | A country picked in the search elsewhere opened /explore on the timezone guess (Amsterdam, 'No trees mapped here yet') until the map had... | a person | yes |
| 7 Dec | Web | After a city was picked in the map's search, the header search showed no results (soft page swap removed its listeners), so Australia cou... | a person | yes |

**New ambassadors yesterday: 1.** Kenny R (Nashville). Each got the mail and the badge automatically; 76 ambassadors in all (`python3 scripts/ambassador.py --list`).

**Open for you** (3; everything else handled and recorded, 140 feedback in all)

| What | Why it waits | Summary |
|---|---|---|
| feedback 2095 | your call | Reply to our photo question on the Lesaka redwood: the photo was taken by another person in the household, so the photographer's yes is still missing; draft asks for it |
| feedback 2115 | your call | Copenhagen ambassador declines to visit the new Birkerod trees and asks for more Dyrehaven oaks over 5 m girth; suggested reply in drafts, oak wish is his call while own research is paused |
| feedback 2145 | your call | Asks which fig their Fort Lauderdale tree is; not identifiable from their photos, draft asks for a leaf close-up |

Reader judge: 72 agent minutes yesterday, 293 in the last 7 days.

**Day by day, the last seven days** (strangers only; visitors are Google Analytics', so only people who accepted the cookie bar)

| | 12-01 | 12-02 | 12-03 | 12-04 | 12-05 | 12-06 | 12-07 | **7 days** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Visitors | 53 | 28 | 23 | 15 | 14 | 19 | 18 | **170** |
| New accounts | 14 | 11 | 13 | 7 | 9 | 17 | 14 | **85** |
| Saves | 51 | 11 | 13 | 4 | 4 | 7 | 25 | **115** |
| Android waitlist | 12 | 7 | 5 | 2 | 1 | 4 | 2 | **33** |
| App downloads | 102 | 53 | 33 | 46 | 25 | 161 | – | **420** |
| App deletions | 13 | 3 | 6 | 5 | 6 | 15 | – | **48** |
| App phones | 325 | 274 | 241 | 240 | 253 | 369 | 233 | **1542** |
| Trees opened in the app | 389 | 408 | 315 | 329 | 269 | 657 | 355 | **2722** |
| Trees collected | 8 | 3 | 5 | 4 | 5 | 11 | 8 | **44** |
| Trees sent | 7 | 14 | 7 | 3 | 5 | 9 | 24 | **69** |
| Pin moved | 1 | 0 | 2 | 2 | 1 | 1 | 0 | **7** |
| Written feedback | 5 | 9 | 7 | 3 | 3 | 6 | 4 | **37** |
| Report on a tree | 4 | 0 | 0 | 0 | 3 | 1 | 0 | **8** |
| Collected far from our pin | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** |
| Worth-it votes | 4 | 3 | 7 | 1 | 2 | 17 | 3 | **37** |
| Ambassador asks | 1 | 0 | 0 | 2 | 0 | 1 | 0 | **4** |
| Website photos | 4 | 1 | 7 | 0 | 0 | 0 | 1 | **13** |
| iPhone photos | 11 | 24 | 11 | 16 | 15 | 23 | 33 | **133** |
| Android photos | 1 | 0 | 0 | 0 | 0 | 1 | 3 | **5** |
| Tree notes | 2 | 7 | 6 | 5 | 0 | 4 | 0 | **24** |
| Photo likes | 4 | 3 | 1 | 1 | 0 | 30 | 12 | **51** |
| App Store reviews | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
- – means the source has not reported that day yet (Apple's downloads arrive a day or two late), not zero.
- App deletions count only phones that share analytics with developers, and Apple leaves out days too small to show: read it against the installs of the same day, not as a total.

**Trees readers sent, for you to inspect** (1 you have not looked at; ours left out)

| Judged | Reader | Tree | Where | Species | Their girth | Our verdict | Page |
|---|---|---|---|---|---:|---|---|
| 2026-12-07 | A | London Plane in Rome | - | London Plane | 560 cm | hold | - |
- All from one reader (reader A 1).
- Photographs and the readers' own words: `python3 scripts/inspect_readers.py` (a local page, never in this public file). Your answer goes in with `python3 scripts/judgement.py --feedback <id> "..."`.

**Waiting for you** (what the runs left for you since 2026-12-07)

- once this run is green, build 49 can be archived.
- the Mac must be awake at night, on the charger with the Claude app open (a closed lid sleeps).
- Kenny will propose a day and time for the call.
- start one buttons-only run before uploading Android build 10, or upload on tonight's evidence; your call.
- none.
- the stale and clashing files in data/research/ (bristol, cardiff, cyprus-troodos, denver, new-york, wolverhampton)
- a Mac session should reproduce those two walks, they look timing-bound or tied to the 12-06 Feed work.

**What readers gave us, and it went live**

| Day | Reader | Tree | Where | What | Page |
|---|---|---|---|---|---|
| 12-06 | B | Pine Island, Derryclare Lough | Connemara | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/connemara/pine-island-derryclare-lough) |
| 12-07 | C |  | ? | a reader's photograph, published | not live yet |
| 12-07 | D |  | ? | a reader's photograph, published | not live yet |
| 12-06 | E |  | ? | a reader's photograph, published | not live yet |
| 12-07 | F |  | ? | a reader's photograph, published | not live yet |
| 12-06 | G |  | ? | a reader's photograph, published | not live yet |
| 12-06 | H |  | ? | a reader's photograph, published | not live yet |
| 12-06 | I |  | ? | a reader's photograph, published | not live yet |
| 12-06 | J | Alexandria Bicentennial Sweet Gum | Washington DC | a reader's photograph, published | [live](https://ancienttrees.app/washington-dc/alexandria-bicentennial-sweet-gum) |
| 12-06 | K | The Oldest Plane of Bahçeköy | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/oldest-plane-of-bahcekoy) |
| 12-06 | L |  | ? | a reader's photograph, published | not live yet |
| 12-06 | K | The Ahtapot Çınar | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/ahtapot-cnar) |
| 12-06 | M |  | ? | a reader's photograph, published | not live yet |
| 12-06 | M | The Black Poplar of San Michele di Piave | Cimadolmo | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/cimadolmo/black-poplar-of-san-michele-di-piave) |
| 12-06 | N | The Fig in Manaccan Church Wall | Manaccan | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/manaccan/fig-in-manaccan-church-wall) |
| 12-06 | N | The Monterey Cypress over the Creek | Manaccan | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/manaccan/monterey-cypress-over-the-creek) |
| 12-06 | O | The Rijksmuseum Poplar | Amsterdam | a reader's photograph, published | [live](https://ancienttrees.app/amsterdam/rijksmuseum-poplar) |
| 12-06 | P | The Old Plane of Quai de la Bruche | Strasbourg | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/strasbourg/old-plane-of-quai-de-la-bruche) |
| 12-06 | Q | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-06 | R | The Hollow Beech of Hampstead Heath | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/hollow-beech-of-hampstead-heath) |
| 12-06 | S | The Japanese Oak in Jephson Gardens | Royal Leamington Spa | a reader's photograph, published | [live](https://ancienttrees.app/leamington-spa/japanese-oak-in-jephson-gardens) |
| 12-06 | T | The Tulip Trees of Nolenspark | Maastricht | a reader's photograph, published | [live](https://ancienttrees.app/maastricht/tulip-trees-of-nolenspark) |
| 12-06 | U | Waverley Abbey Yew | Farnham | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/farnham/waverley-abbey-yew) |
| 12-06 | V |  | ? | a reader's photograph, published | not live yet |
| 12-07 | W |  | ? | a reader's photograph, published | not live yet |
| 12-06 | X | The Camperdown Elm | New York | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/new-york/camperdown-elm) |
| 12-06 | Q | The Fig on a Carpet of Roots | Fort Lauderdale | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/fort-lauderdale/fig-on-a-carpet-of-roots) |
| 12-07 | Y |  | ? | a reader's photograph, published | not live yet |
| 12-07 | Q | The Sea Grape of Plantation Gardens | Fort Lauderdale | a reader's photograph, published | [live](https://ancienttrees.app/fort-lauderdale/sea-grape-of-plantation-gardens) |
| 12-07 | Q | The Sea Grape of Plantation Gardens | Fort Lauderdale | a reader's photograph, published | [live](https://ancienttrees.app/fort-lauderdale/sea-grape-of-plantation-gardens) |
| 12-07 | Y | The Fig of Monier Road Park | Brisbane | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/brisbane/fig-of-monier-road-park) |
| 12-07 | Z | The Remnant River Red Gum of Edinburgh Gardens | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/remnant-river-red-gum-of-edinburgh-gardens) |
| 12-07 | Z | The Gum by the Edinburgh Gardens Skate Bowl | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/gum-by-the-edinburgh-gardens-skate-bowl) |
| 12-07 | Z | The Finer Holm Oak of Edinburgh Gardens | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/finer-holm-oak-of-edinburgh-gardens) |
| 12-07 | Z | The Southern Mahogany of Edinburgh Gardens | Melbourne | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/melbourne/southern-mahogany-of-edinburgh-gardens) |
| 12-07 | A1 |  | ? | a reader's photograph, published | not live yet |
| 12-07 | K | The Venerable Tree of the Bilezikçi Estate | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/venerable-tree-of-the-bilezikci-estate) |
| 12-07 | K | The Sentinel Oak of Şile | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/sentinel-oak-of-sile) |
| 12-07 | K | The Waterfall Tree near Gebze | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/waterfall-tree-near-gebze) |
| 12-07 | K | The Knotted Tree of Beykoz | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/knotted-tree-of-beykoz) |
| 12-07 | K | The Knotted Tree of Beykoz | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/knotted-tree-of-beykoz) |
| 12-07 | K | The Streamside Tree of Beykoz | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/streamside-tree-of-beykoz) |
| 12-07 | K | The Oldest Plane of Bahçeköy | Istanbul | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/istanbul/oldest-plane-of-bahcekoy) |
| 12-07 | K | The Ahtapot Çınar | Istanbul | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/istanbul/ahtapot-cnar) |
| 12-07 | K | The Ahtapot Çınar | Istanbul | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/istanbul/ahtapot-cnar) |
| 12-07 | K | The Mistletoe Tree of the Valide Sultan Dam | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/mistletoe-tree-of-the-valide-sultan-dam) |
| 12-07 | K | The Old Oak by Bathonea | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/old-oak-by-bathonea) |
| 12-07 | K | The Twisting Oak of Bathonea | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/twisting-oak-of-bathonea) |
| 12-07 | K | The Fountain Plane of Küçükçekmece | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/fountain-plane-of-kucukcekmece) |
| 12-07 | K | The Knuckled Lane Tree of Küçükçekmece | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/knuckled-lane-tree-of-kucukcekmece) |
| 12-07 | K | The Four Red-Barked Trees near Bahçeköy | Istanbul | a reader's photograph, published | [live](https://ancienttrees.app/istanbul/four-red-barked-trees-near-bahcekoy) |
| 12-07 | B1 | The Montezuma Cypress of Fern Gully | Melbourne | a reader's photograph, published | [live](https://ancienttrees.app/melbourne/montezuma-cypress-of-fern-gully) |
| 12-07 | C1 | The Yews by Summerhouse Lake | London | a reader's photograph, published beside the one it had | [live](https://ancienttrees.app/london/yews-by-summerhouse-lake) |
| 12-07 | D1 |  | ? | a reader's photograph, published | not live yet |
| 12-07 | E1 | Grimston's Oak | London | a reader's photograph, published | [live](https://ancienttrees.app/london/grimstons-oak) |
| 12-07 | F1 |  | ? | a reader's photograph, published | not live yet |
| 12-07 | G1 | The Bagolaro of Piazza Hortis | Trieste | a reader's photograph, published | [live](https://ancienttrees.app/trieste/bagolaro-of-piazza-hortis) |
| 12-07 | H1 |  | ? | a reader's photograph, published | not live yet |
| 12-07 | H1 |  | ? | a reader's photograph, published | not live yet |
| 12-07 | I1 |  | ? | a reader's photograph, published | not live yet |
| 12-06 | S | The Japanese Oak in Jephson Gardens | Royal Leamington Spa | a reader's correction changed the page | - |
- From 34 readers: reader K 17, reader Q 4, reader Z 4, reader H1 2, reader M 2, reader N 2, reader S 2, reader Y 2, reader A1 1, reader B 1, reader B1 1, reader C 1, reader C1 1, reader D 1, reader D1 1, reader E 1, reader E1 1, reader F 1, reader F1 1, reader G 1, reader G1 1, reader H 1, reader I 1, reader I1 1, reader J 1, reader L 1, reader O 1, reader P 1, reader R 1, reader T 1, reader U 1, reader V 1, reader W 1, reader X 1.

**What was sent in, and what we decided**

| seen | what | where | size for its species | ours | Hidde |
|---|---|---|---|---|---|
| 2026-12-07 | Quercia Vallonea di Tricase | Tricase | - | hold | - |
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

0 waiting for a verdict. Disagree with one and the rule changes: `python3 scripts/judgement.py --feedback <id> "..."`, and `--learn` prints every verdict he has overruled.

**Searched yesterday:** london (60 times), australia (36 times), lisbon (29 times), tettenhall (28 times), japan (22 times), paris (21 times), los angeles (2 times), bermuda, canada, christ, colombo, florya mastic, fremont, horsens, los, macerata, montrea, oamura, ottawa, quebec ci.

**App crashes** (last 7 days, store builds; MetricKit, a sample)

| Crashes | Kind | Build | Where | Phones | Last | Fix |
|---:|---|---|---|---:|---|---|
| 6 | crash | 1.0.5 (47) | (no AncientTrees frame) | 2 | 2026-12-01 | fixed in build 48, released |
| 2 | hang | 1.0.6 (48) | main (AncientTreesApp.swift:0) | 1 | 2026-12-05 | no code fix yet |

**Where trees are opened in the app** (last 7 days, strangers)

| Opened from | Trees opened | People |
|---|---:|---:|
| map/pin | 993 | 308 |
| map | 283 | 148 |
| my-trees | 125 | 28 |
| feed | 73 | 16 |
| feed/person | 29 | 6 |
| discover/more-near-you | 25 | 7 |
| discover/index | 20 | 6 |
| link | 13 | 7 |
| discover/trending | 13 | 7 |
| discover/person | 13 | 1 |
| discover/collection | 12 | 5 |
| map/treeMap | 12 | 3 |

| Discover row | Taps | People |
|---|---:|---:|
| more-near-you | 27 | 8 |
| records | 21 | 18 |
| cities | 16 | 14 |
| trending | 13 | 7 |
| best | 8 | 7 |
| visitors | 6 | 4 |
| countries | 4 | 4 |
| lists | 3 | 3 |
| islands | 1 | 1 |
| species | 1 | 1 |

**Search**

Google, the last 10 days it will give us (2-3 days behind; the newest row is still filling, so it reads better than it is):

| Day | Clicks | Impressions | CTR | Position |
|---|---:|---:|---:|---:|
| 11-28 | 17 | 57 | 29.8% | 26.8 |
| 11-29 | 25 | 70 | 35.7% | 20.5 |
| 11-30 | 24 | 76 | 31.6% | 25.0 |
| 12-01 | 5 | 49 | 10.2% | 32.0 |
| 12-02 | 10 | 49 | 20.4% | 23.9 |
| 12-03 | 5 | 39 | 12.8% | 28.4 |
| 12-04 | 11 | 42 | 26.2% | 16.9 |
| 12-05 | 4 | 45 | 8.9% | 28.2 |
| 12-06 | 15 | 65 | 23.1% | 23.7 |
| 12-07 *partial* | 4 | 27 | 14.8% | 27.4 |
| **window** | **120** | **519** | **23.1%** | |
- Top queries (10d): ancient trees app (i139, p1); ancient trees (i18, p14); ancient trees map (i4, p4); ancienttrees.app (i2, p1); dove la scarico (i1, p2)
**What Bing shows and sends** (last 7 days with data, Bing Webmaster Tools)

| Day | Impressions | Clicks | CTR |
|---|---:|---:|---:|
| 11-30 | 247 | 11 | 4.5% |
| 12-01 | 291 | 11 | 3.8% |
| 12-02 | 290 | 10 | 3.4% |
| 12-03 | 290 | 4 | 1.4% |
| 12-04 | 269 | 7 | 2.6% |
| 12-05 | 190 | 9 | 4.7% |
| 12-06 | - | - | 0.0% |
| **7 days** | **1577** | **52** | **3.3%** |
- Week before: 1558 impressions, 60 clicks. No Bing demotion in sight.
- Top Bing queries: oldest tree china (c8/i4, p12); ancient trees app (c7/i33, p4); ancient trees (c5/i60, p5); ancient trees app (c4/i31, p4); platane du square des batignolles (c4/i2, p1); picture of the tree in helsinki city center that was preserved (c3/i2, p4); 太閤シダレザクラ (c3/i2, p5); evelyns mulberry (c3/i1, p3)
- Bing alone, from Bing Webmaster Tools. DuckDuckGo and Yahoo draw on the same index and publish no numbers. Bing's data lags about two days.

---

**For the night run, not for you.** You can stop reading here.


**What the machine did, the last 24 hours**

| Started | Minutes | Trees | Commits | Refused | Cities |
|---|---:|---:|---:|---:|---|
| 12-07T01:44 | 3.3 | 0 | 4 | 0 | - |
| 12-07T03:50 | 6.9 | 0 | 5 | 0 | Leipzig |
| **2 runs** | **10** | **0** | **9** | | |

- 2 of 2 produced no trees; last build that went live: 4h ago.

**What they made**

- Weekly analysis
- Record when each page last changed
- Readers told their tree or photograph is live, after the deploy
- reader judge: Rome plane held doubt_location, reader asked whether it is rom_025
- reader judge: a bur oak in Denver's Civic Center Park is live
- Record when each page last changed
- reader judge: Hiroshima badge taken off on the reader's word
- Vendor 63 photograph file(s) onto our own domain
- reader judge: a reader's mail reply about the app fix filed, nothing else waiting
- Readers told their tree or photograph is live, after the deploy
- reader judge: two readers' trees in Ciudad Victoria live (cvi_001, cvi_002), a new place
- Record when each page last changed
- reader judge: the Bagolaro of Piazza Hortis (tri_009) gets its first photograph, a reader's from the app
- Readers told their tree or photograph is live, after the deploy

Machine: 12 chain attempts yesterday, 12 got real work time (~97 min total). Dead-in-seconds attempts cost nothing; few get-throughs means the usage window was full or closed.

**Search work lists**

- Top pages (10d): / (c109/i304); /montreal (c1/i15); /tangier/moreton-bay-fig-of-the-mendoubia (c1/i4); /munich (c1/i3); /cadiz/pohutukawa-of-parque-genoves (c1/i2)
- Content leads, biggest first. A lead is a query no page TITLE covers, so some are ranking problems on a page we have rather than a page to write ('vegas trees' against /las-vegas). Check before building:
    - 'non la trovo' (i3, p1)
    - 'ancienttrees.app' (i2, p1)
    - 'dove la scarico' (i1, p2)
    - 'acient trees' (i1, p9)
    - 'angeloak' (i1, p85)
    - 'app news' (i1, p1)
    - 'barlind tre' (i1, p89)
    - 'cartujos' (i1, p75)

**Is enriching working** (indexed tree pages, last 10 days of Google; rich = register record, a measurement and concrete access)

| Indexed tree pages | Pages | With an impression | Impressions | Per page | Clicks |
|---|---:|---:|---:|---:|---:|
| Rich | 297 | 10 | 27 | 0.09 | 1 |
| Not yet rich | 619 | 15 | 34 | 0.05 | 1 |
| Returned to Google's index in the last 7 days | 0 | 0 | 0 | 0.00 | 0 |

- Google lags 2 to 3 days, so a page returned this week has had a few days at most. Compare the per-page numbers across weeks, not the totals across rows.

**Depth is allowed on these cities** (10+ impressions in the window; photos, pins and best_time go here and nowhere else):

| City | Clicks | Impressions | CTR | Position | Normal there | Biggest query, and where it really sits |
|---|---:|---:|---:|---:|---:|---|
| montreal | 1 | 15 | 6.7% | 60.4 | 0.4% | montreal trees (i2, p80) |
| malaga | 0 | 12 | 0.0% | 91.5 | 0.4% | árboles históricos de málaga (i12, p92) |
| tenerife | 0 | 11 | 0.0% | 76.6 | 0.4% | dragon tree tenerife age (i2, p70) |
| paris | 0 | 10 | 0.0% | 41.1 | 0.4% | paris trees (i2, p84) |

- Plus 255 cities on the frozen 09-27 roster (data/depth-roster-frozen.json), biggest: singapore, lisbon, amsterdam, barcelona, seville, bath, berlin, rome.
**Sign-in mail sent again** (stuck an hour or more, `scripts/signin_watch.py`): 2 people in 7 days, 0 of them got in afterwards.

## Weekly analysis 2026-12-08

Nineteenth weekly analysis. Reads 11-30 to 12-06 against 11-23 to 11-29, from the 12-06 daily entry. Apple's downloads for 12-06 are not in yet and Google's 12-06 row is partial.

**Scorecard**

| Week | Google impr. | Google clicks | CTR | Position | Bing impr. / clicks | Visitors (GA, new) | From Google | Downloads (first-time) | New accounts | Saves | Readers' contributions |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 11-23 to 11-29 | 901 | 494 | 55% | 5.0 to 26.8 | 1,364 / 52 | 329 | 71 | 1,941 | 252 | 397 | 329 |
| 11-30 to 12-06 | 342 | 72 | 21% | 16.9 to 32.0 | 1,387 / 43 (to 12-04) | 205 | 19 | 506 (6 of 7 days) | 90 | 127 | 194 |

Per day, new accounts 19 / 14 / 11 / 13 / 7 / 9 / 17; saves 37 / 51 / 11 / 13 / 4 / 4 / 7; Google clicks 24 / 5 / 10 / 5 / 11 / 4 / 13. Device split and per-visit ratios are not in the entries, so none is claimed. Ratios that can be read: app phones per day held at 240 to 370 and trees opened per phone is about 1.8; the Android waitlist took 63 (2,453 in all).

**Outreach yield** (data/mail-yield.json, mailbox read true, built 12-07; weeks keyed by the Monday of our first mail; week before last = 11-23)

| Group | Mailed, week of 11-23 | Answered of those | Mailed, total | Answered, total | Rate | Linked |
|---|---:|---:|---:|---:|---:|---:|
| archive | 0 | 0 | 27 | 6 | 22% | 0 |
| nature | 2 | 0 | 85 | 8 | 9% | 1 |
| guide | 2 | 0 | 45 | 2 | 4% | 1 |
| source | 1 | 0 | 64 | 9 | 14% | 0 |
| press | 52 | 1 | 231 | 13 | 6% | 0 |
| tourism | 0 | 0 | 20 | 6 | 30% | 0 |
| garden | 0 | 0 | 97 | 11 | 11% | 0 |
| society | 1 | 0 | 149 | 25 | 17% | 1 |
| council | 0 | 0 | 60 | 10 | 17% | 0 |
| other | 616 | 17 | 2,343 | 137 | 6% | 2 |

The week of 11-23 sent 674 mails and 18 answered so far (3%); the week of 11-30 sent 132 (other 105, press 23) and 7 answered, too young to judge. Links stay at five in all, none new for three weeks. Press: 231 mails, 13 answers, 0 links.

**What moved:**
1. Google fell back to the floor: 72 clicks and 342 impressions against 494 and 901, because the two brand-query spikes of the week before are gone. Daily clicks 4 to 24 on 39 to 76 impressions is noise level; top query is still "ancient trees app" (158 of 521 impressions in 10 days, position 1), "ancient trees" sits at position 25.
2. Guardian tail keeps shrinking: downloads 506 against 1,941, accounts 90 against 252, saves 127 against 397, contributions 194 against 329. Daily accounts 7 to 19 (2 a day before 11-15).
3. Readers still send: 466 people have uploaded a tree or photo (+49), 84 on more than one day (+13); iPhone photos 118 in the week, 895 of 5,317 trees have a photograph of their own (+58). This is the one line growing steadily.
4. Bing flat: 1,387 impressions, 43 clicks against 1,558 / 60 (two days missing).
5. Phones back within 30 days 8 of 15 (13 of 35 before), small base. Crashes: 6 on build 47 (fixed in 48), 1 hang on build 48 with no fix. iOS quality light red (build failure on main).

**Suggestions, ranked:**
1. **[run]** Fix the red iOS build on main. It blocks "build 49 can be made", and the build 48 hang (AncientTreesApp.swift:0) has no code fix yet. Rung-2 work.
2. **[FOR HIDDE]** Outreach volume against yield: 2,343 "other" mails gave 137 answers (6%) and 2 links; archive (22%), tourism (30%), society and council (17% each) answer far better on 20 to 149 mails. Press: 231 mails, 0 links. The week of 11-30 already dropped to 132 mails; decide whether to keep it there and spend the effort on archive and society pitches.
3. **[sessie]** Four readers' trees sit as holds in the inspect list (Cimadolmo, Paris Square Louise Michel, Cahuzac-sur-Vère, "Too Me, Two Yew") and three feedback rows wait on him (2095, 2115, 2145): the photographer's yes for the Lesaka redwood, and two replies with drafts ready. Readers are the growth line, so answer them first.
4. **[run]** Search-term gaps from the 12-06 list: bedford ny (2), bolo/bologna (2), purley (2), calabria, carpi, foligno, imola, goth, marcianise, lucc. Check each against data/cities, leads and register scouting; Italy is a focus country with a fresh spike of phones (VD post, 111 phones on 12-06), so unserved Italian places are leads.
5. **[run]** Day-7 read of the Italy 12-06 cohort (VD) from PostHog: accounts, saves and photos per phone against the Guardian cohort. It says whether social news spikes bring contributors or only downloads (downloads of 506 produced 90 accounts, 18%).

**Watch next week:** whether daily accounts hold at 7 to 20 and saves above 4 a day; Google clicks net of brand (floor about 5 to 25 a day) and whether any non-brand tree query appears; answers to the week of 11-30's 132 mails; the iOS build back to green.

