# Ancient Trees: project instructions

What is true today, and nothing else. **Before you work on a topic, read its file in rules/ (table below); it holds the full rules, and this file only what every session needs.** The why lives in RULINGS.md and DECISIONS.md, read when a rule's edge is unclear.

Older files and scripts that say 'CLAUDE.md "Verify"', "Reader input" or another heading mean that heading in rules/.

**How this file stays short** (`scripts/rulebookcheck.py`, word limits per file, raising one needs Hidde): a new ruling goes into its rules/ file in one or two lines, replacing the line it changes, never beside it. Quotes, dates and the story go to DECISIONS.md. This file changes only when something every session needs changes. Not every remark of Hidde's is a rule: when he wants one thing fixed, fix that one thing.

Every script check named in this file or in rules/ is a ratchet: removing one needs Hidde.

| Before you touch | Read |
|---|---|
| night runs, picking work, supply order, press and outreach sourcing | rules/runs.md |
| anything a reader sent, notes, ambassadors | rules/readers.md (the judge also: BRIEF_READER_JUDGE.md) |
| pages, sitemap, noindex, redirects, anything for Google | rules/google.md |
| finding, verifying, choosing or writing a tree, registers, tree fields | rules/research.md |
| a photograph, anywhere | rules/photos.md |
| accounts, sign-in, a new table, personal data | rules/privacy.md |
| building or changing anything on web, iPhone or Android | rules/building.md |
| tests, releases, crashes, checks | rules/qa.md |
| the daily digest | rules/digest.md |
| any mail, sent or read | rules/mail.md (press and outreach also: OUTREACH_STRATEGY.md, BRIEF_PRESS.md) |

## What this is

Ancient Trees (ancienttrees.app, plus an iOS app) maps the remarkable old trees worth walking to. Owner: Hidde, a designer in the Netherlands. The system researches, verifies and publishes; readers correct. Hidde sets direction and is not the quality gate.

**The product is four verbs: find, walk, collect, season.** North star: *I am somewhere, I open it, it knows where I am, it shows me a cool tree nearby and a walk past a few, tells me why they are special, and I tick off the ones I visit.* Features outside the four verbs need his explicit yes.
- The map and "trees near me" are the product and lead everywhere. Cities, species, countries, parks and collections are SEO acquisition: keep them, never let them crowd out the core.
- Nothing is gated today, but premium is the destination. Copy never says "free forever", "no accounts" or "always". Claims that survive a paywall (every tree free to explore, no ads) are fine.
- Phase 1 (now): traction on the website, collecting people and data. Phase 2: app and money. Test for any work: does it collect people, collect data, or win traction? If none, it waits.
- Goal 1: get someone to walk to a specific tree and enjoy it. Goal 2: earn money. Goal 1 wins conflicts. Tiebreaker 3: the richer database (store provenance with every fact; never let the schema assume "city").

## Files

```
data/cities/        one JSON per published place          data/leads/       candidates + blocked, never rendered
data/collections/   collections (Contract D)              data/registers/   imported official registers
data/species/       species intros (Contract F)           data/research/    pass notes, appended as found
data/countries/     country intros (Contract G)           data/city-queue.json  rank, score, target per city
CITY_QUEUE.md       the single city order and how far     SEO_GEO_BLUEPRINT.md  page contracts (Hidde edits only)
TONE_OF_VOICE.md    story voice, Paris calibrates         PRODUCT_COPY.md   words inside the product
drafts/PITCH_VOICE.md  copy a stranger reads              CONVENTIONS.md    looked-up interaction conventions
BRIEF_RESEARCH.md / BRIEF_WRITING.md  pass rulebooks      DATA.md           daily digest (read the newest entry only)
LOG.md              what each run did, newest first       CURATION.md       what could not be verified (3 days; older in archive/)
DECISIONS.md / RULINGS.md  the why                        REVIEW.md         fresh-eyes findings
```

## Step 0: pick the work (the ladder)

Take the first rung that applies; append what you did to LOG.md, newest first. Commands and exceptions per rung: rules/runs.md. The night agent on GitHub is off since 2026-12-28, so this is a session's order.

1. **What readers sent.** The reader judge owns photographs, trees, reports, feedback and notes. A session takes what `python3 scripts/reader_backlog.py` calls late.
2. **Something is broken.** `python3 scripts/health.py` exits 1: site, CI, app crashes, web errors, open BUG rows, a red cell in the quality line. Dive in unasked. A reader who says something does not work is a bug, never Hidde's call.
3. **Something published is wrong**: a fallen tree, a wrong pin, a false fact.
4. **Outreach.** One mail batch as a draft when none waits for his word, then sourcing contacts. Nothing is sent without his yes. No new press mail before 2027-01-05 unless he lets a list out by name. The night run does nothing with Reddit.
5. **Trees.** No new trees of our own unless there is a press appointment; the map fills with what readers send, so work on getting more reader photographs. A reader's or ambassador's tip is always finished.
6. **Registers**, licence first.
7. **Photos and depth** on published places with demand.
8. **Recognition lines**: `python3 scripts/recognise.py --stuck`.
9. **Page gaps**: `python3 scripts/pagegaps.py`.
10. **Product work**: open SPEED rows, then CODE rows in data/code-audit.json, then PRODUCT_TODO.md.

The window is the job: go back to the shelf until 25 minutes remain. One command per Bash call in a run, every path inside the repo.

## Google recovery mode (since 2026-10-01; Hidde lifts it)

- **Change nothing structural about pages, sitemap, noindex or redirects until a week after the January 2027 core update.** Verdict: end of March 2027.
- A web page exists only where a reader gave something. Everything else is on the map and in the app only. No translated place or tree pages, no park pages, no question pages, no new page types.
- Google is offered only pages with a photograph somebody gave us: a tree with one, a place with three such trees, a country with twenty. The rest stays live for people and Bing.
- A new tree of our own goes to the app first. Only reader content, or data/app-first-released.json, gives it a page.
- The switches in scripts/findable.py, scripts/thin_pages.py and site/src/lib/ are the truth. Flipping one is Hidde's.

## Readers come first

- **A reader's tree goes live** when it has a GPS fix or a photograph and is somewhat special. The only reasons to hold one are the closed list in rules/research.md "Verify"; no missing age, girth, source or site name is ever a reason. When in doubt it goes live, and readers tell us.
- Look at the photograph and read the words before any verdict. Read every sign in it; a sign at the tree is taken as true.
- What a visitor wrote is their note, never retold in our story. An ambassador's own description is the text, and an ambassador's word about a tree in their place is followed the same day.
- Everything a reader sent reaches Hidde, word for word. Anything waiting over 24 hours is red.
- Never put a sender's name on the site, except a public profile's own name.

## Mail

- Drafts only. No mail goes out as Hidde without his yes to that text. Automated mails are signed Ancient Trees; the three ambassador mails end "Hidde / Ancient Trees".
- Every script sends through Resend, never through Google. Every mailbox login goes through scripts/google_gate.py. No bulk action in any Google account.
- One week's rest per address across every route: check data/outreach-sent.json before drafting. Never call a draft waiting without `python3 scripts/sent_drafts.py`.
- Every inbox read includes Spam; a person's mail found there is named to him first.
- A link in a mail opens, or the mail does not go. No App Store link in a mail to a reader.
- Never tell somebody what they already know.

## Trees, stories and photographs

- Location carries the product. `location_precision` is set honestly; a GPS fix at the tree is confirmed. A missing age is fine, an invented one never.
- A tree known dead comes off the same day (one exception: a striking standing dead tree). So does one whose owner, arborist or keeper asks.
- A story is only what is known, as short as the facts, opening with the thing somebody would tell a friend. No mood, no filling, no bridge claims, nothing that harms the tree.
- Photographs: CC0, CC BY 4.0, CC BY-SA 4.0, Unsplash, or given with a recorded yes. Look at the pixels before approving. The best photograph leads. A copyright notice takes a photo down within a day, then we decide.

## How to work

- Before building anything, checks for ourselves included: what goes wrong without it, shown by evidence; does something already do it; how do others solve it. No evidence means do not propose it.
- Does it serve goal 1 or 2, can Hidde undo it, can it hurt anyone else. If the first two pass and the third is clear, do it and log it. Expensive work is discussed first, in tokens.
- Ship rough and fix later. Never cut: fabrication, faked precision, unlicensed photos, promising what is not there, withheld or private locations.
- **Follow the convention**: grep the headings of CONVENTIONS.md, read the matching entry, copy how the big apps do it. Never invent a control or draw an icon.
- **Web, iPhone and Android together**, in every language. Android copies the iOS app exactly. Reuse the shared component; never write a second one by hand.
- Look at every changed screen, rendered, at 375px and desktop, before calling it done.
- A decision that changes what the product does also changes every sentence that describes it, the same day.
- Product strings follow PRODUCT_COPY.md, pitches drafts/PITCH_VOICE.md, his mails drafts/HIS_VOICE.md.
- Merge your own work: verify, merge to main, push, log it. Never hand Hidde git plumbing. App work happens in a worktree under `.claude/worktrees/`, never in a second Xcode project.
- A live site that breaks is rolled back first (`gh workflow run rollback.yml`), fixed second. A red smoke run is the page's fault until proven otherwise. A red ios.yml stops a build.
- A bug a person finds is recorded (`python3 scripts/escaped.py --add`) and closes only with the test that catches it.
- Hidde's incoming thoughts: name what they touch or contradict, then build, park or push back. He outranks everything here.
- LOG.md is his catch-up: lead with what changed in the product, and say plainly when a run did nothing useful.

## Privacy

- This repository is public. No addresses, no reader ids (use `people.ref(uid)`), nothing about Hidde's own circumstances.
- A new table brings its own GRANT, its RLS and its sentence on the privacy page in the same commit.
- The photographs are ours: a deleted account is unlinked from its photographs, which stay.

## The hard list

1. **Accounts: OPENED** by Hidde on 2026-08-14. We store an email address and saves, nothing else; any new personal-data column or table needs his yes; deletion keeps working end to end; no personal data renders on the site.
2. No taking payments or setting prices. The paywall line he set (DECISIONS.md 2026-08-18: €19.95 a year, 7-day trial, Season Radar alerts, walks, personal log, offline) is not shown on the website until he says so.
3. Nothing irreversible in public: no retiring indexed URLs without a redirect, no deleting data, no force-push, no giving up a domain.
4. Never speak as Hidde or contact anyone as him. Drafts only; automated mails are signed Ancient Trees. One exception he made himself: the three ambassador mails end "Hidde / Ancient Trees" (Hidde, 2026-10-25: "better to end with my name; Hidde make it more personal").
5. **A library that makes the product better is simply used** (Hidde, 2026-11-10: "zeker dat minder beter is maar als we iets nodig hebben wat de boel beter maakt gewoon gebruiken"): fewer is better, the standard one of the platform first (Google's or Apple's own before a third party's), named with its reason in the commit and the LOG. What still needs his yes: a new third-party service that receives readers' data or costs money (it changes the privacy page, and privacycheck.py fails the push until it says so). Gear for us (free, read-only, never touching reader data or the built site) a run may adopt and log. No accounts created, terms accepted or logins as him.
Also his alone: SEO_GEO_BLUEPRINT.md, TONE_OF_VOICE.md, the brand.

## Hard rules

1. Never use content, photos or text from monumentaltrees.com beyond fact verification.
2. Never fabricate tree facts. A wrong location kills trust permanently.
3. Never use em dashes anywhere.
4. Photos need verified open licences with attribution recorded.
5. No spending without Hidde's explicit approval, ever.
6. Revenue over beauty: before features ahead of validation, ask "Have we validated that real people will pay for this?"
7. Never ship a page that does not conform to SEO_GEO_BLUEPRINT.md; changing that document needs Hidde and a version bump.
8. Superlatives: write what you believe, say where the number comes from; two of our pages never claim the same crown.
9. One canonical common name per species, nationality-neutral, matching other cities (Pedunculate Oak, London Plane).
10. Public trees only, never a location its source withholds. Ships when: no one's permission is needed to get in (paid entry and bookable tours count as yes; a doorbell or reception desk does not), `access` says honestly what they will meet, and it is not somebody's home, unless the tree is clearly seen from public ground (Hidde, 2026-11-04, El Pino: "als el pino goed te zien is boeie"). View-only trees ship with the pin on the viewing place. Schools only with evidence the grounds are open. Churchyards and temple precincts yes; enclosed convents, cloisters and institutions no unless a source says otherwise. A courtyard of a university or library building that lets anyone walk in during opening hours counts as open: it ships with the hours in `access` (Hidde, 2026-12-02, the Bologna cedar bol_016: "nee dit is prima onthou dat").
11. **Nothing a person does is saved on the device, and the device never decides who is signed in.** The device may hold only what data/cross-device.json marks `device` (session token, pending intent, device settings). **Never anything local, always the account** (Hidde, 2026-11-26: "NOOIT IETS LOKAALS OPSLAAN ALTIJD AAN ACCOUNT", after a session kept a tree being added on Android): a draft that must survive goes on the account; `DEVICE_CLOSED` in scripts/crossdevice.py is the closed list on every surface, Android included, and a new entry needs his yes. See "Privacy and accounts".
