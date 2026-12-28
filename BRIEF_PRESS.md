# Brief: a press list for one market (the press machine)

Hidde, 2026-12-11: "we need to make this a habit machine not randomly", and "blijf maar zoeken hoor geen limiet wat mij betreft hoe meer relevante email adressen hoe beter". The night task `nacht-pers` runs this brief every night, as many markets as its window allows; a session may run it too. You only FIND and DRAFT; nothing is sent. Nothing here is decided by you that Hidde has decided already.

## 0. Pick the market

`python3 scripts/private_store.py pull`, then `python3 scripts/press_markets.py --refresh` and take the first market it prints (`--next 3` for more). A market is a country or a US state. A row marked `deeper` was sourced before: look only for names and desks not in the send log. Never pick a market by hand.

**Until 2027-01-05 this is a sprint** (Hidde, 2026-12-18: "ik zou graag willen dat 5 januari en mega lijst klaar staat", emails and LinkedIn profiles of relevant people). A market comes back after 3 days and 10 tree pages are enough (`SPRINT_UNTIL`), so there is work every night: go on to the next market until 06:30, never stop after one. In a deeper round:
- First `python3 scripts/press_markets.py --known <id>`: everyone mailed there or already on a list, sent or not. Nobody on it is drafted again, under another address either.
- **People before desks.** Ten or more new A names is the aim, in this order: the biggest titles that have no name yet (France had no Le Monde, Greece no name at all), then magazines on nature, walking, gardens, travel and heritage, then freelancers who sell to big titles, then radio, television and podcasts on nature, then authors of tree books. Then desks not on the list yet.
- Relevant means they wrote or made something on trees, nature, walking, gardens, travel or heritage in the last two years. Never fill a list with addresses that do not fit; a short honest list is right.
- Fewer than five new mails: record the round with `--note "dry: <n> new"`, so the market rests 14 days.
- A batch file name that exists already gets a letter after the date (press-gb-2026-12-20b).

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

His Guardian text, verbatim, English (copy it from drafts/batches/press-us-pa-2026-12-11.json): "Hi {first name}," or "Hi,", the intro, the Guardian line and link, the goal line, "Would it be interesting to talk?", "Thanks,\nHidde", and "P.S. One of the trees on the map is {tree name}, {one fact from our own story}:" plus the tree link. The P.S. tree is from that market; its link is what `python3 scripts/press_links.py --link <tree id>` prints, never typed or built from the name (since 2026-12-24 most trees have no page of their own and open as a card on the map; a tree with a page goes first), and the fact comes from our own story. No such tree: no P.S. Never a tree from another market.

## 3b. Big fish first, no radio (Hidde, 2026-12-24, wins over anything above)

"Focus je op de grote vissen, de grote schrijvers voor de grote kranten" and "doe maar niet radio". So: named writers and section editors at the national papers and magazines of data/press-big-titles.json. No radio station or programme (`press_markets.is_radio`; the ones already found are parked in `no_radio` in their batch file). `python3 scripts/press_map.py --list` gives each country's list quality: **sterk** means stop collecting there, **redelijk** means only the titles named as missing, **zwak** means writers at the big titles before any other name. No more local papers, blogs or city sites in a country that is not **sterk**.

**A LinkedIn round where a title's site refuses us** (2026-12-24, 169 people in twelve countries): search WebSearch with `allowed_domains: ["linkedin.com"]` for "<title> journalist environment", also in the local language; the profile's own title or snippet must name the title; `doubt: true` where the beat or the job is unsure; `about` with `article` only for an article you really saw. Write `{"new": [{country, name, outlet, role, about, article, article_date, linkedin_url, doubt, evidence}], "found": [{country, name, linkedin_url, doubt}]}` and run `python3 scripts/press_markets.py --linkedin-add <file>`.

**Whom first on LinkedIn** (Hidde, 2026-12-24): after a round, read the confirmed names and choose who goes first, in `first` of data/outreach-linkedin-press.json (private): fit with old trees and places to visit, then the title's reach, then the country's market. One person per title at a time, a one-line reason in Dutch, nobody at The Guardian while the message itself cites The Guardian.

## 3c. Newsletter writers and creators with their own following (Hidde, 2026-12-26)

"voeg dit aan je zoektocht toe - dit soort influencers", after Aaron Parnas named the app in his Christmas newsletter and about 400 people in the US opened it for the first time that day (507 new phones worldwide, against 24 to 54 on the days before).

- **Who**: one person, or a small team, who brings news to a following of their own: newsletters (Substack, Beehiiv, Ghost), Instagram, TikTok, YouTube. In this order: general and good-news writers who share stories like ours, then nature, trees, gardens, walking and travel. The US first, then the other focus countries. 50,000 followers or subscribers, or 10,000 when they write about trees or nature. Active in the last 30 days. No radio, no paid shout-outs, no accounts that only repost without credit.
- **How much**: one subagent a night before the markets, about 40 minutes, until data/outreach-creators.json holds 60 people; after that once a week.
- **Record** in data/outreach-creators.json (private, synced by private_store.py, never committed), one row each and one row per name, in the shape of the rows there (the map's Makers tab reads them): `country` as the market id (US, GB), `reach_n` a whole number, `fit` 1 (best) to 3, `why` and `doubt` in Dutch, `example` {title, url, date}; the reach with its source and date, one piece of theirs that shows the fit (`example`), and `contact` only from their own page, with that page in `contact_source`. Newsletter with no address: `contact` "reply to the newsletter". Fill the gaps in the rows already there first. Skip anyone in data/outreach-sent.json.
- **No drafts and no batch.** The big ones Hidde approaches himself, one by one, as with the biggest papers. Put the new names in out/night/<date>/press.md: name, reach, why.

## 4. LinkedIn note, for every A name

Under 300 characters, counted by a script, one of the two openers only:
- with a tree or nature article of theirs: "Hi <first>, I found you through the article about <what it was about, said loosely, never its title>. I'm building Ancient Trees, a map of old trees worth a detour. The Guardian wrote about it: https://www.theguardian.com/environment/2026/nov/15/ancient-tree-worth-a-detour-digital-app- Would it be interesting to talk? Hidde"
- without one: "Hi <first>, I'm making Ancient Trees, a map of old trees worth a detour, which felt like your territory. The Guardian wrote about it: <same link> Would it be interesting to talk? Hidde"
- Italy only (Hidde, 2026-12-11): "Hi <first>, I'm Hidde, I'm making Ancient Trees, a map of old trees worth a detour. I've been surprised by how much Italy has picked it up: ... Would you like to do an interview some time? Hidde", with the claim re-checked against PostHog.
**Every A name gets a profile search** (Hidde, 2026-12-12: "zoek ook profiellinks op in je nachtruns"): one web search limited to LinkedIn (WebSearch with `allowed_domains: ["linkedin.com"]`, query "<full name> <outlet> journalist"), a second only after a near miss (2026-12-18: the open search found 1 profile in 89 names on 2026-12-12, the limited one returns profiles; a shared name alone is no match; where none is found the digest gives Hidde a LinkedIn people-search link, `linkedin_search()`); set `linkedin_url` (a linkedin.com/in/ address) only when the result's headline or snippet names the outlet or their beat, else leave it out, and always set `linkedin_searched: "<YYYY-MM-DD>"`. Never open, log in to or fetch linkedin.com itself; the search result is enough. **Backfill first**: before sourcing a new market, give every A name in drafts/batches/press-*.json without `linkedin_searched` the same search, mailed people first (`python3 scripts/press_markets.py --linkedin-due` names who is due).

**The person's own pages first** (2026-12-18, because web search found almost no profile): a journalist's author page at the outlet, staff page or own site often links their LinkedIn. While you are on that page for the address or the "still there?" check, look in its HTML for `linkedin.com/in/` and take that link as `linkedin_url` when the page is theirs (never the outlet's own link or a colleague's). Record `linkedin_pages_read: "<YYYY-MM-DD>"` on every A name, found or not; the search above comes after it.

**Once, at the start of the sprint**: `python3 scripts/press_markets.py --linkedin-missing` lists the named people of earlier lists whose own pages nobody read for a profile. Read those pages (author page and own site, at most three fetches a person), set `linkedin_url` where found, and always `linkedin_pages_read`, in their batch file. A batch already mailed may get these two fields too; never change its status, addresses or texts. Give this to one subagent beside the markets.

## 5. Deliver

- `drafts/batches/press-<id lowercased>-<YYYY-MM-DD>.json` (e.g. press-be-2026-12-12, press-us-wa-2026-12-12): `{"batch", "status": "on_hold", "market": "<id>", "tz": "<IANA zone of the market's capital>", "notes", "mails": [...]}`; each mail `{outlet, to, address_source, subject: "Ancient Trees: old trees worth a detour", body, group: "press", language: "en", market, name (A only), why_them, linkedin_note, linkedin_url, no_opt_out_because: "Hidde, 2026-11-18: one-off press pitch to a journalist, 'hier hoeft geen afmeld ding onder dan ben je gelijk als spam'"}`.
- `drafts/batch-press-<id>-<date>-preview.md`: the same as readable text, with "Could not read" and "Skipped" at the end.
- Then: `python3 scripts/press_links.py --check <batch.json> <preview.md>` with 0 dead (`--fix` repairs; `--done` and the send refuse a list or mail with a dead link, 2026-12-28); `python3 scripts/mailcheck.py <batch.json>` clean; `python3 scripts/outreach_send.py <batch.json>` (dry run, nothing refused); `python3 scripts/press_markets.py --done <id> <batch name>`; `python3 scripts/private_store.py push`. Commit only data/press-markets.json (never a batch or preview: they hold addresses).
- Never set status to approved_by_hidde. The digest page shows the list; it goes on his "ja".

## Rules

Shell: one command per Bash call, no &&, pipes into another binary, heredocs or loops; helper scripts in out/tmp/press_<id>/; curl -m 20 on every fetch. No MCP connectors, no browser, no logins. Time-box about 40 minutes a market.
