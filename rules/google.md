# Rules: google

What holds today. The full text it replaces, with dates and quotes: archive/rules-before-2026-12-28/google.md. Page contracts: SEO_GEO_BLUEPRINT.md (v1.30 and v1.31).

## Google recovery mode (since 2026-10-01; Hidde lifts it)

Google demoted the site on 2026-09-28 for scaled content. It is algorithmic: Manual actions shows nothing, so there is no request to file and nothing to ask Hidde.

**Change nothing structural about pages, sitemap, noindex or redirects until a week after the January 2027 core update ends.** First look then, verdict end of March 2027: at least five clicks a day on readers' pages, two weeks in a row. If nothing moved: no further removal, energy to the app, no new domain before the summer.

### Which page exists

- **A tree has a page** when a reader gave something on it (a photograph, a note or the find) or when data/web-pages-kept.json names it (`readerPage()` in site/src/lib/app-first.ts, `reader_page()` in scripts/findable.py; one rule written twice, change both).
- **A place has a page** with three such trees (`PLACE_PAGE_MIN_TREES`, place-page.ts). A collection page needs three trees with a page.
- **Not built**: translations of place and tree pages, park pages, question pages. No new page types or templated sets.
- Everything else is on the map and in the apps only. Its old address is a real 404 that takes people to the map, and the page returns at the same address the day a reader adds something.
- An app-only tree stands on every web map as a pin with a card and no link (`APP_ONLY_PINS`). Its feed `url` is `/<city>#tree=<id>`. qa `check_an_app_only_tree_stays_off_the_web()`.
- data/app-first-released.json gives trees of our own a page by hand, only on Hidde's word.
- A stranger's public tip (a subreddit, a mail) counts as a reader's tree: `found_by_reader.tip` names the thread, never the person.

### Which page Google is offered

- **A tree page**: only with a photograph somebody gave us, through the app, by mail, or our own (`visitor_photo()` in findable.py). A page resting on a tip, a note or a picture used with permission from somebody's own website stays live, for people and for Bing.
- **A place page**: only with three such trees. **A country page**: only with twenty (`COUNTRY_OPEN_MIN_PHOTOS`), and it shows only those trees.
- Everything else carries the googlebot noindex. Bing keeps it through sitemap-bing.xml, which robots.txt never names. qa `check_the_noindex_split_holds()`.
- data/noindex.json is recomputed before every build and never edited by hand.
- The Sources line on every tree page says the story was written with AI and that readers correct it.

### Letting pages back

- **Only Hidde flips a switch** in scripts/thin_pages.py, scripts/findable.py, scripts/tagged_shown.py or site/src/lib/.
- A cut comes back through the release lane, at most 70 pages a deploy, never all at once.
- qa `check_index_grows_with_the_trees()`: at most 1.5 indexable pages per tree and 80 new indexable urls a deploy. This outlives recovery mode.
- Earned back is paused (`EARNED_PAUSED`). data/tagged-still-shown.json lists the hidden pages Google still shows: read it before calling a falling line a new demotion.

### What brings pages back: readers

- **Reader content is the strategy.** Only a photograph unique to us puts a page in Google, so the work is getting people to send them: Hidde's own Reddit posts (in a session, never the night run) and asking photo archives (OUTREACH_STRATEGY.md, group `archive`; drafts only).
- A photograph granted from an archive carries the licence "Used with permission from <name or organisation>; credit required".
- No Commons photo hunt for Google's sake. `photo_hunt.py --recheck` and a `photo-judge` pass only when a run has nothing else, for readers.

### Trees of our own

- They go to the app the day they are written (`APP_FIRST`). A tree without a photograph is welcome.
- **Pace: 25 a day** (`PACE_HARD_CAP`; preflight and `preflight.py --pace` at the push). A reader's tree and an app-only tree never count, so today it guards the day app first ends.
- Findable means a photograph, a confirmed pin, or a small named site (`location_site`, at most 50 m, never a park or campus) plus a recognition line. The rule lives once, in scripts/findable.py. What binds today is that a tree can be told apart: photograph, confirmed pin or recognition line.
- When a place grows, its intro and meta grow with it.
- Focus countries: `FOCUS_COUNTRIES` in passcheck.py. Where our own research is open: `RESEARCH_OPEN_COUNTRIES` in findable.py.

### Enrichment, on the kept set only

`python3 scripts/enrich.py --next`, `--brief <city>[+<city>...]`, `--apply` (data/index-kept.json; it refuses a measurement or access line without a source). Per tree, in order: photograph, measurements with the register link, visiting facts, a real best_time, a recognition line. The night run may approve photographs after looking at the pixels, the exposure score and what settles the trunk, otherwise `held`; the digest lists each approval with its reversal command.
