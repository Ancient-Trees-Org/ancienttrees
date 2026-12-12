# Brief: a press list for one market (the press machine)

Hidde, 2026-12-11: "we need to make this a habit machine not randomly", and "blijf maar zoeken hoor geen limiet wat mij betreft hoe meer relevante email adressen hoe beter". The night task `nacht-pers` runs this brief every night, as many markets as its window allows; a session may run it too. You only FIND and DRAFT; nothing is sent. Nothing here is decided by you that Hidde has decided already.

## 0. Pick the market

`python3 scripts/private_store.py pull`, then `python3 scripts/press_markets.py --refresh` and take the first market it prints (`--next 3` for more). A market is a country or a US state. A row marked `deeper` was sourced before: look only for names and desks not in the send log. Never pick a market by hand.

## 1. The recipe

OUTREACH_STRATEGY.md "Press in a new country: the recipe" and "Three tiers per country". Per market:
- **A, dream names (8 to 12)**: journalists at the biggest titles of that market (national or statewide dailies, public broadcaster online, big magazines incl. nature, outdoor, travel) who wrote about trees, nature, forests, hiking, gardens or travel in the last two years. Read the article itself for the byline. At most two people per outlet. **Still there?** (Hidde, 2026-12-12, after Cannon Barnett: an intern whose Spokesman-Review staff page said he had left): check the outlet's author or staff page; a page saying they left, or no byline there in the last twelve months, drops them (into "Skipped" with the page as reason). An intern or student is not an A name. The same check runs again in the LinkedIn backfill below for people not yet mailed.
- **B, every big desk**: the published newsroom or section inbox (news, nature or environment, travel, culture) of each big title. Skip a desk whose journalist is in A.
- **C, four or five big regional papers** only where we have tree pages.
- **N, up to six nature or outdoor magazines and sites** with a published editorial address.
- No national US titles in a state's list (NYT, WaPo, AP).

## 2. Addresses

Only an address read on a live page of the outlet or the person, that page in `address_source`; never a guess, never a pattern. A page that refuses our fetch: leave the address out and list the page under "Could not read" at the end of the preview. Check every address and name against data/outreach-sent.json and drafts/OUTREACH.md and skip anyone already mailed or in a thread; say who you skipped.

## 3. The mail

His Guardian text, verbatim, English (copy it from drafts/batches/press-us-pa-2026-12-11.json): "Hi {first name}," or "Hi,", the intro, the Guardian line and link, the goal line, "Would it be interesting to talk?", "Thanks,\nHidde", and "P.S. One of the trees on the map is {tree name}, {one fact from our own story}:" plus the tree link. The P.S. tree is from that market, has a web page (curl -m 20 answers 200; an app-only tree has none), and the fact comes from our own story. No such tree: no P.S. Never a tree from another market.

## 4. LinkedIn note, for every A name

Under 300 characters, counted by a script, one of the two openers only:
- with a tree or nature article of theirs: "Hi <first>, I found you through the article about <what it was about, said loosely, never its title>. I'm building Ancient Trees, a map of old trees worth a detour. The Guardian wrote about it: https://www.theguardian.com/environment/2026/nov/15/ancient-tree-worth-a-detour-digital-app- Would it be interesting to talk? Hidde"
- without one: "Hi <first>, I'm making Ancient Trees, a map of old trees worth a detour, which felt like your territory. The Guardian wrote about it: <same link> Would it be interesting to talk? Hidde"
- Italy only (Hidde, 2026-12-11): "Hi <first>, I'm Hidde, I'm making Ancient Trees, a map of old trees worth a detour. I've been surprised by how much Italy has picked it up: ... Would you like to do an interview some time? Hidde", with the claim re-checked against PostHog.
**Every A name gets a profile search** (Hidde, 2026-12-12: "zoek ook profiellinks op in je nachtruns"): one web search "<full name> <outlet> LinkedIn", no retries (2026-12-12 backfill: 1 profile in 89 names, the search engine barely indexes LinkedIn; where none is found the digest gives Hidde a LinkedIn people-search link, `linkedin_search()`); set `linkedin_url` (a linkedin.com/in/ address) only when the result's headline or snippet names the outlet or their beat, else leave it out, and always set `linkedin_searched: "<YYYY-MM-DD>"`. Never open, log in to or fetch linkedin.com itself; the search result is enough. **Backfill first**: before sourcing a new market, give every A name in drafts/batches/press-*.json without `linkedin_searched` the same search, mailed people first (`python3 scripts/press_markets.py --linkedin-due` names who is due).

## 5. Deliver

- `drafts/batches/press-<id lowercased>-<YYYY-MM-DD>.json` (e.g. press-be-2026-12-12, press-us-wa-2026-12-12): `{"batch", "status": "on_hold", "market": "<id>", "tz": "<IANA zone of the market's capital>", "notes", "mails": [...]}`; each mail `{outlet, to, address_source, subject: "Ancient Trees: old trees worth a detour", body, group: "press", language: "en", market, name (A only), why_them, linkedin_note, linkedin_url, no_opt_out_because: "Hidde, 2026-11-18: one-off press pitch to a journalist, 'hier hoeft geen afmeld ding onder dan ben je gelijk als spam'"}`.
- `drafts/batch-press-<id>-<date>-preview.md`: the same as readable text, with "Could not read" and "Skipped" at the end.
- Then: `python3 scripts/mailcheck.py <batch.json>` clean; `python3 scripts/outreach_send.py <batch.json>` (dry run, nothing refused); `python3 scripts/press_markets.py --done <id> <batch name>`; `python3 scripts/private_store.py push`. Commit only data/press-markets.json (never a batch or preview: they hold addresses).
- Never set status to approved_by_hidde. The digest page shows the list; it goes on his "ja".

## Rules

Shell: one command per Bash call, no &&, pipes into another binary, heredocs or loops; helper scripts in out/tmp/press_<id>/; curl -m 20 on every fetch. No MCP connectors, no browser, no logins. Time-box about 40 minutes a market.
