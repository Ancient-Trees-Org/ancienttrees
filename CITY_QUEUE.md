# CITY_QUEUE: the one list, the one order, and how far to take a city

Written 2026-08-11 because Hidde said what everyone could see: "there are
multiple city prioritisations living amongst each other". There were six, and
they disagreed. This file replaces all of them. If another document names a
city order, it is stale and this one wins.

## The rule, derived from our own numbers rather than chosen

**Rewritten 2026-08-15, and it replaces the fame-penalty rule this file was
founded on.** Hidde asked whether Wikipedia pageviews really represent an
English-speaking tourist. They do not, and testing that question properly took
the old rule down with it. Both halves of the score were checked against the
one outcome we care about, `impressions_10d` from the Search Console readback,
on the 55 published cities Google has actually indexed:

| proxy | rank correlation with our impressions |
|---|---:|
| English Wikipedia pageviews (the old demand term) | +0.23 |
| **English Wikivoyage pageviews** (the new one) | **+0.33** |
| English share of pageviews (the anglophone idea) | +0.11 |

**Demand is travel intent, not fame.** `travel` (English Wikivoyage pageviews,
`scripts/travel_demand.py`) is the size term. Someone reading a Wikivoyage
article is planning a trip; someone reading Wikipedia is settling an argument.
Potsdam is famous for a conference and nobody packs a bag for it, which is
exactly the city the old proxy sent us to.

**The fame penalty is gone, and this file was wrong about it.** The founding
claim was "the more famous a city is, the worse we do there", drawn from ten
cities in a digest, and it paid out as a band multiplying contested cities by
1.08 and quiet ones by 2.50. On all 111 published cities it does not survive.
Split by travel demand into thirds:

| travel demand | cities | impressions per 100k travel views | clicks |
|---|---:|---:|---:|
| low | 37 | 206 | 12 |
| middle | 37 | 224 | 23 |
| high | 37 | 184 | 33 |

Impressions are flat and clicks run the other way outright. So the predicted
yield is now **flat**: we stopped penalising fame and deliberately did not
start rewarding it, because those click counts are small and half the site is
still unindexed. The old ten-city table was not a lie, it was a sample.

**The anglophone hypothesis was tested and failed**, and is recorded here so it
is not proposed again. Ranking by how English-dominant a city's readership is
scores +0.11, which is nothing, and our six best pages (Palermo, Amsterdam,
Rome, Prague, Barcelona, Vienna) are all in countries that read about
themselves in their own language. Measured on published pages, anglophone
cities earn 1.33 impressions per tree against 1.43 everywhere else: a wash.
English speakers do not read in English about where they live, they TRAVEL to
continental Europe, and Wikivoyage catches that while a language ratio cannot.

So the score is **travel demand times realised yield**, and yield comes from
evidence in this order:

1. **Measured**, where Search Console has spoken: what the city actually earns
   per 1,000 travel views, normalised so the median measured city sits at 1.0.
   53 cities.
2. **Published and never ranked** scores 0.25. This is now the shakiest rule
   here rather than the firmest, and it should be read with suspicion: it was
   written when a live page taking no clicks read as evidence of no demand, and
   we have since learned that 346 pages sit "Discovered - currently not
   indexed". London, Edinburgh, Portland, Hobart and Quebec City all show zero
   while never having been crawled, which is evidence of no crawl, not of low
   yield. Kept because demoting a page we cannot see is still the safer error;
   revisit the moment indexing improves.
3. **Predicted** for unpublished places: flat, at travel demand times 1.0.

`ease` is unchanged and still multiplies the order of work: a city with a
register nearby is cheap to open, measured at 0.4k tokens per tree against 27k
for research from zero.

## How far to take a city, and when to stop

The floor is unchanged: four verified trees or no page.

**Settled 2026-08-19, after two corrections the same morning.** Both are Hidde's
and the second overrides the first, so read them in order.

1. **OPEN THE UNOPENED CITIES FIRST.** He said it after looking at the list
   itself: "persoonlijk denk ik dat deze steden zonder register toch starten
   interessanter is dan verdiepen... deze zsm naar 10 krijgen." He named
   Seattle, Dallas, Houston, Cologne, Perth, Sydney, Las Vegas, Frankfurt,
   Bilbao, Dubai, Kansas City, Mexico City, Vancouver, Manchester, Taipei,
   Buenos Aires and Hawaii: all ranked, all at zero trees, most with no
   register behind them. The reasoning is in the numbers he was reading. A new
   city taken to 10 is a page that can start ranking; a thirtieth tree in Rome
   is marginal.

   **This means from-zero web research is ON for these**, which is normally off.
   Rule one (d) has always allowed it when Hidde names the city, and he has.
   Expect them to cost web-research rates rather than register rates, and use
   the 80/20 rule hard: a city that will not give up four good trees cheaply is
   not a city to grind on.

2. **Then deepen, to these targets.** Superseded again on 2026-09-23: Hidde
   said "kijk naar hoe groot een stad is en stel daar het plafond op, ik denk
   dat het zo simpel is", and it is. The ceiling is population, not whether
   Search Console has confirmed the city yet; confirmation now only moves the
   queue's *order* (via `score`), never the *ceiling*. `target_for()` in
   scripts/city_queue.py is the one place this number is computed:

   | population | target |
   |---|---:|
   | under 50,000 | 10 |
   | 50,000 to 250,000 | 20 |
   | 250,000 to 1m | 30 |
   | 1m to 5m | 60 |
   | over 5m | 100 |

   His three calibration points: Baarn (24,528) stops at 10, Copenhagen
   (602,481) at 30, Tokyo (14,047,594) at 100. A city whose population could
   not be resolved keeps the prior behaviour rather than silently dropping to
   10. This retires the prior state-keyed table (new/unconfirmed -> 10,
   confirmed -> 20, confirmed BIG -> 30), which read a big city that Search
   Console had not yet confirmed as capped at 10: that conflated two
   different questions, how many trees a place could hold and where the next
   hour of work goes, and only the second should key off measured demand.

3. **The 80/20 rule governs everything above** (his words: "eeuwig tokens
   gebruiken tot deze max te halen is niet de strategie... als het er wat
   minder zijn maar het wordt te moeilijk om de volgende te vinden ga gewoon
   door"). A target is a ceiling and a stopping point, never a quota. Cadiz at
   5 is finished work.

4. **The queue re-ranks itself daily** from the digest's Search Console
   readback, so a city that starts performing climbs on its own.

What the target is NOT, unchanged: never a quota, never a floor, and the bar
per tree never moves. A city above its target (Barcelona at 46) is finished,
with nothing ever removed. Padding stays forbidden. Nothing here re-opens
whether a tree may be published: only the hard rules and an unstatable location
stop that (2026-08-10).

**Superseded on the way here, kept because the mistakes instruct:** the
supply-banded 20/30/50 of 2026-08-12 (killed with "maar waarom in godsnaam 50
doel bij wenen": a register measures how EASY trees are to find, never how GOOD
they are), a flat 25 for everyone (same day), and 10-then-25-on-confirmation
(same evening, refined into the staircase above). "A city is finished at three
walks" survives only as what the PAGE leads with: readers get the best three
walks, everything else stays published, on the map, collectible, listed below.

Deep enough, per Hidde 2026-08-08, unchanged: at least one complete walk of 4
to 8 trees inside roughly 2 km, photographs on most of that walk, honest pins
(labelled honestly, NOT confirmed), season data where it is real.

## The order

Work top-down. Reader submissions and a broken site still outrank everything.

**The pool is Western tourism, the order is three factors multiplied** (Hidde,
2026-08-13: "een top 250 gebaseerd op westers toerisme... potentie qua toerisme
+ bewezen google prestatie + gemak in opstellen"). Candidates enter the list for
being places Western tourists actually go; each carries measured demand
(**English Wikivoyage pageviews since 2026-08-15**, fetched per city, never
guessed; the Wikipedia figure it replaced is kept in the `demand` column for
comparison and is no longer what the rank is built on). The rank multiplies score
(demand times realised yield, clicks once measured) by an ease factor of 1.0 to
2.0: half for a country whose register story is proven (Portugal, Italy, Japan,
Ireland, Spain, the Dutch municipal pattern), half for register supply already
imported near the city. The boundary that keeps ease honest, from the Vienna-50
mistake of 2026-08-12: **ease multiplies the order of work, never the target.**
A register says cheap, not good.

**The pool was audited and widened on 2026-08-17, in two ways, both on Hidde's questions.**

**First, cities that were simply never in it.** He asked whether we were missing American cities, and we were: 15 in a 293-city list, while the United States is our largest English-speaking source of visitors. Then he asked whether there were more, and there were. The audit was done against the most-read English WIKIVOYAGE articles of the last three months, 1,684 of them, diffed against this list, because that is the same metric the score already uses and it does not depend on anyone remembering a city. **41 places were added**: eleven American (Las Vegas enters at rank 22, above New York; Dallas and Houston in the forties), six Canadian (Halifax at 10,562 travel demand), three Finnish, two Australian, and the islands below. The cause of the gap is worth naming so it does not return: the pool was originally assembled by hand around European city-break tourism, so places that are not city breaks (Dallas, Houston, Kansas City, Winnipeg) never entered it. The audit is repeatable and should be re-run when the list feels stale; the method's one limit is that Wikivoyage's top list is truncated, so it finds the big holes and not the tail.

**Second, ISLANDS are now in the pool, and they are ranked by a rule that travel demand alone gets wrong** (Hidde, 2026-08-17: "ook kan ik me voorstellen dat eilanden interessant zijn en mss verdienen die een andere aanpak"). Seventeen entered, carrying `kind: "island"`. On travel demand they look mediocre, Santorini highest at 9,628 and Yakushima at 1,134, which would put most of them past rank 100. Two things the number cannot see argue the other way. **Competition is close to zero**: nobody writes in English about the old trees of La Gomera, and thin competition is where this site actually ranks. And **the product fit is better than any city's**: on a city page we compete with museums and restaurants for a visitor's afternoon, while on an island where people came to walk, we are the thing they came for. The trees carry the rest of the argument, since these are destinations in themselves: Yakushima's Jomon Sugi (UNESCO, thousands of years old), Tenerife's Drago Milenario, Sicily's Hundred Horse Chestnut, the laurel forests of La Gomera and Madeira that survived the Tertiary.

What this does NOT change: an island enters as an ordinary place in this one list and ships under the existing contracts. Nothing here creates a new page type, which would need Hidde's yes under hard rule 7. The schema already allows it, because it is keyed on coordinates rather than on the word city, which was the point of the third goal.

**The pool narrowed on 2026-08-15: high-income destinations only, for now.**
Hidde, in two messages minutes apart: "Let's keep India out of the top 250 for
now. It's a huge country I don't want to focus on now", then "I want to focus on
cities for rich tourists." The rule is about the country VISITED rather than the
wealth of the visitor, and his own India cut is what settles that: Agra and
Jaipur are visited by affluent Westerners in large numbers and he cut them
anyway. Implemented in `scripts/rescore.py` on the World Bank income
classification, because it is a published citable line rather than a list
somebody felt good about: high income full weight, upper-middle half weight
(Thailand, Mexico, Brazil, Turkey, South Africa and the Balkans survive,
halved), low and lower-middle **paused**. Nineteen unpublished cities left the
list, the biggest being Ho Chi Minh City, Marrakech, Delhi, Ubud and Siem Reap.
Paused is not deleted: the row, its travel demand and its register supply all
stay, a published city is never unranked this way (hard rule 3), and lifting it
is deleting a line from one table. **A run may not add or remove a country
there.** The cost is real and is not hidden: several paused cities are places
the product would serve well, and this is a focus decision rather than a verdict
on them.

**The source is `data/city-queue.json`, not this table.** Hidde asked for one
source file carrying the priority of the 100 cities and the tree target per city
(2026-08-12), and this is the rendering of it. Everything measurable in the row
(trees, photos, walks, register, target) is recomputed by
`python3 scripts/city_queue.py` and written into the json first; `score`,
`demand` and `basis` are the session-decided columns and live there too.
`data/city-list.json` is generated from the same source as the inventory the
site and scripts read. Editing a row here by hand makes a second source again,
so qa.py fails the deploy when the table and the json disagree.

| # | city | score | demand | trees | photos | walks | register | target | basis |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | Barcelona | 89.27 | 346,477 | 58 | 24 | 6 | 179 | 60 | measured |
| 2 | Charleston | 147.48 | 155,987 | 4 | 1 | - | - | 20 | measured |
| 3 | Lisbon | 63.39 | 201,877 | 38 | 22 | 3 | 67 | 30 | measured |
| 4 | Seville | 75.04 | 170,545 | 45 | 9 | 2 | - | 30 | measured |
| 5 | Paris | 60.80 | 524,268 | 64 | 24 | 9 | 196 | 60 | measured |
| 6 | Malaga | 54.34 | 117,780 | 10 | 3 | 1 | - | 30 | measured |
| 7 | Copenhagen | 76.33 | 218,621 | 65 | 60 | 8 | - | 30 | measured |
| 8 | London | 65.98 | 718,291 | 62 | 51 | 3 | - | 100 | measured |
| 9 | Palermo | 37.52 | 124,310 | 27 | 12 | 3 | 38 | 30 | measured |
| 10 | Kyoto | 45.28 | 142,353 | 23 | 15 | 3 | - | 60 | measured |
| 11 | Berlin | 42.69 | 412,181 | 63 | 48 | 5 | 195 | 60 | measured |
| 12 | Amsterdam | 27.17 | 294,030 | 28 | 11 | 2 | 5488 | 30 | measured |
| 13 | Venice | 23.29 | 267,527 | 13 | 5 | 2 | 4 | 30 | measured |
| 14 | Munich | 27.17 | 224,067 | 62 | 31 | 8 | 75 | 60 | measured |
| 15 | Tenerife | 25.87 | - | 10 | 7 | - | - | 30 | measured |
| 16 | Florence | 15.52 | 184,099 | 29 | 4 | 1 | 27 | 30 | measured |
| 17 | Porto | 15.52 | 120,415 | 32 | 15 | 3 | 40 | 30 | measured |
| 18 | Madrid | 16.82 | 274,553 | 23 | 19 | 2 | - | 60 | measured |
| 19 | Key West | 23.29 | - | 8 | 4 | 1 | 7 | 10 | measured |
| 20 | Las Vegas | 23.29 | - | 13 | 6 | 2 | - | 30 | measured |
| 21 | Melbourne | 15.52 | 267,898 | 30 | 17 | 3 | 380 | 100 | measured |
| 22 | Edinburgh | 21.99 | 292,981 | 22 | 7 | 1 | - | 30 | measured |
| 23 | Utrecht | 10.35 | 67,963 | 30 | 7 | 2 | 339 | 30 | measured |
| 24 | Long Beach | 20.48 | - | - | - | - | - | 30 | predicted (travel demand) |
| 25 | Little Rock | 20.40 | - | - | - | - | - | 20 | predicted (travel demand) |
| 26 | Bologna | 10.35 | 146,161 | 16 | 11 | 1 | 9 | 30 | measured |
| 27 | Reno | 18.19 | - | - | - | - | - | 30 | predicted (travel demand) |
| 28 | Milan | 9.06 | 212,705 | 30 | 12 | 3 | 25 | 60 | measured |
| 29 | Des Moines | 18.11 | - | - | - | - | - | 20 | predicted (travel demand) |
| 30 | Nice | 18.11 | 136,877 | 11 | 1 | 2 | - | 30 | measured |
| 31 | Daytona Beach | 17.66 | - | - | - | - | - | 20 | predicted (travel demand) |
| 32 | Oslo | 11.64 | 181,113 | 13 | 11 | 2 | 1481 | 30 | measured |
| 33 | New York | 15.52 | 1,124,326 | 103 | 22 | 8 | - | 100 | measured |
| 34 | Huntsville | 15.35 | - | - | - | - | - | 20 | predicted (travel demand) |
| 35 | Saratoga Springs | 15.05 | - | - | - | - | - | 10 | predicted (travel demand) |
| 36 | West Palm Beach | 14.98 | - | - | - | - | - | 20 | predicted (travel demand) |
| 37 | Saint Petersburg | 14.83 | - | - | - | - | - | 100 | predicted (travel demand) |
| 38 | Fukuoka | 9.06 | 77,485 | 20 | 13 | 2 | - | 60 | measured |
| 39 | Canberra | 9.06 | - | 8 | 1 | 1 | 132 | 30 | measured |
| 40 | Palma de Mallorca | 7.76 | 84,075 | 6 | 2 | 1 | 8 | 30 | measured |
| 41 | Detroit | 12.53 | - | - | - | - | - | 30 | predicted (travel demand) |
| 42 | Glasgow | 11.64 | 253,705 | 11 | 5 | 1 | - | 30 | measured |
| 43 | Tokyo | 6.47 | 394,702 | 29 | 20 | 1 | 6 | 100 | measured |
| 44 | Portland | 7.76 | 217,222 | 33 | 1 | 3 | 306 | 30 | measured |
| 45 | Dublin | 6.56 | 240,850 | 20 | 4 | 2 | 12 | 30 | published, never ranked (may be uncrawled) |
| 46 | Reykjavik | 10.35 | 166,789 | 6 | 4 | 1 | - | 20 | measured |
| 47 | Jerusalem | 11.17 | 314,788 | 5 | 2 | - | - | 60 | predicted (travel demand) |
| 48 | Dubai | 11.02 | 334,167 | 1 | 1 | - | - | 60 | predicted (travel demand) |
| 49 | Jersey City | 10.08 | - | - | - | - | - | 30 | predicted (travel demand) |
| 50 | Montreal | 10.35 | 315,322 | 14 | 2 | 2 | - | 60 | measured |
| 51 | San Diego | 10.35 | 214,939 | 15 | 3 | 2 | - | 60 | measured |
| 52 | Rome | 5.17 | 358,876 | 35 | 20 | 3 | 31 | 60 | measured |
| 53 | Anchorage | 10.25 | - | - | - | - | - | 30 | predicted (travel demand) |
| 54 | Raleigh | 10.07 | - | - | - | - | - | 30 | predicted (travel demand) |
| 55 | Dresden | 6.47 | 113,624 | 32 | 17 | 1 | - | 30 | measured |
| 56 | El Paso | 9.70 | - | - | - | - | - | 30 | predicted (travel demand) |
| 57 | Santorini | 9.63 | - | - | - | - | - | 10 | predicted (travel demand) |
| 58 | Bogota | 6.39 | 1,623 | - | - | - | 26 | 100 | predicted (travel demand) |
| 59 | Winnipeg | 9.21 | - | 5 | - | 1 | - | 30 | predicted (travel demand) |
| 60 | Singapore | 6.12 | 967,821 | 34 | 14 | 3 | 165 | 100 | published, never ranked (may be uncrawled) |
| 61 | Manchester | 9.06 | 316,438 | 7 | 2 | - | - | 30 | measured |
| 62 | Tampere | 8.78 | - | 1 | - | - | - | 30 | predicted (travel demand) |
| 63 | Avignon | 5.54 | 64,047 | 2 | - | - | 31 | 20 | predicted (travel demand) |
| 64 | Lausanne | 7.76 | 68,242 | 8 | 3 | 1 | - | 20 | measured |
| 65 | Nijmegen | 3.88 | 42,338 | 20 | 1 | 3 | 159 | 20 | measured |
| 66 | Trieste | 3.88 | 117,233 | 36 | 6 | 3 | 43 | 20 | measured |
| 67 | Luang Prabang | 7.49 | 24,534 | - | - | - | - | 20 | predicted (travel demand) |
| 68 | Los Angeles | 7.20 | 665,559 | 21 | 7 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 69 | Gyeongju | 6.94 | 30,260 | - | - | - | - | 20 | predicted (travel demand) |
| 70 | Siena | 4.62 | 57,436 | - | - | - | - | 20 | predicted (travel demand) |
| 71 | Split | 6.47 | 132,399 | 6 | 4 | 1 | 2 | 20 | measured |
| 72 | Sydney | 6.47 | 305,304 | 23 | 10 | 2 | - | 100 | measured |
| 73 | Prague | 4.38 | 303,350 | 30 | 7 | 4 | 31 | 60 | published, never ranked (may be uncrawled) |
| 74 | Zagreb | 6.42 | 122,890 | - | - | - | - | 30 | predicted (travel demand) |
| 75 | Seattle | 6.22 | 398,724 | 30 | 2 | 4 | - | 30 | published, never ranked (may be uncrawled) |
| 76 | Funchal | 3.77 | 174,351 | - | - | - | - | 20 | predicted (travel demand) |
| 77 | Hawaii | 6.19 | - | 8 | - | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 78 | Dallas | 6.15 | - | 12 | 2 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 79 | Houston | 6.11 | - | 12 | 2 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 80 | Toronto | 5.96 | 411,011 | 14 | 5 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 81 | San Francisco | 4.04 | 361,111 | 11 | 1 | 1 | 26 | 30 | published, never ranked (may be uncrawled) |
| 82 | Geneva | 3.88 | 162,269 | 28 | 9 | 4 | 129 | 20 | measured |
| 83 | Alice Springs | 5.71 | - | - | - | - | - | 10 | predicted (travel demand) |
| 84 | Jacksonville | 5.69 | - | 2 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 85 | Vilnius | 3.70 | 113,188 | 12 | 2 | 1 | 34 | 30 | published, never ranked (may be uncrawled) |
| 86 | Phuket | 5.46 | 5,487 | - | - | - | - | 30 | predicted (travel demand) |
| 87 | Spokane | 3.92 | - | 18 | - | 2 | 18 | 20 | published, never ranked (may be uncrawled) |
| 88 | Rovaniemi | 5.38 | - | - | - | - | - | 20 | predicted (travel demand) |
| 89 | Aarhus | 5.23 | 52,722 | 7 | 1 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 90 | Lagos | 3.43 | 34,452 | - | - | - | - | 100 | predicted (travel demand) |
| 91 | Kansas City | 5.26 | - | 5 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 92 | Lund | 5.14 | - | 2 | - | - | 1 | 20 | predicted (travel demand) |
| 93 | Asheville | 5.22 | - | 4 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 94 | Leiden | 2.59 | 33,227 | 19 | 6 | 1 | 129 | 20 | measured |
| 95 | Kobe | 3.40 | 54,798 | - | - | - | - | 60 | predicted (travel demand) |
| 96 | Boise | 5.07 | - | 4 | 1 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 97 | Heraklion | 4.96 | 66,359 | - | - | - | - | 20 | predicted (travel demand) |
| 98 | Marseille | 4.96 | 182,033 | - | - | - | - | 30 | predicted (travel demand) |
| 99 | Fort Lauderdale | 4.61 | - | 18 | 3 | 1 | 2 | 20 | published, never ranked (may be uncrawled) |
| 100 | Brisbane | 3.18 | 162,602 | 23 | 5 | 2 | 186 | 60 | published, never ranked (may be uncrawled) |
| 101 | Lexington | 4.56 | - | 1 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 102 | Ho Chi Minh City | 4.70 | 193,859 | 1 | - | - | - | 100 | published, never ranked (may be uncrawled) |
| 103 | Oakland | 4.70 | - | 4 | 2 | - | - | 30 | published, never ranked (may be uncrawled) |
| 104 | Indianapolis | 4.57 | - | 5 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 105 | Boston | 4.28 | 385,902 | 39 | 11 | 4 | - | 30 | published, never ranked (may be uncrawled) |
| 106 | Valencia | 2.21 | 162,209 | 31 | 4 | 2 | 350 | 30 | published, never ranked (may be uncrawled) |
| 107 | Tasmania | 4.41 | - | - | - | - | - | 30 | predicted (travel demand) |
| 108 | Verona | 2.59 | 77,646 | 11 | 6 | 1 | 3 | 30 | measured |
| 109 | Ravenna | 2.77 | 86,471 | - | - | - | 1 | 20 | predicted (travel demand) |
| 110 | Sofia | 2.81 | 138,710 | 5 | 1 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 111 | San Sebastian | 2.80 | 367 | - | - | - | - | 20 | predicted (travel demand) |
| 112 | Chattanooga | 4.17 | - | 2 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 113 | Tel Aviv | 4.09 | 177,885 | 6 | 3 | - | - | 30 | predicted (travel demand) |
| 114 | Interlaken | 4.06 | 24,936 | - | - | - | - | 10 | predicted (travel demand) |
| 115 | Brussels | 2.70 | 176,863 | 36 | 11 | 3 | 436 | 60 | published, never ranked (may be uncrawled) |
| 116 | Washington DC | 3.68 | 606,731 | 36 | 9 | 4 | - | 30 | published, never ranked (may be uncrawled) |
| 117 | Santa Cruz | 4.01 | - | 2 | 1 | - | - | 10 | published, never ranked (may be uncrawled) |
| 118 | Eindhoven | 1.99 | - | 17 | - | 3 | 195 | 20 | published, never ranked (may be uncrawled) |
| 119 | Athens | 3.88 | 235,429 | 13 | 8 | 2 | - | 30 | measured |
| 120 | Osaka | 2.54 | 163,112 | 6 | - | - | - | 60 | published, never ranked (may be uncrawled) |
| 121 | Brighton | 3.88 | 114,108 | 9 | 4 | 1 | - | 20 | measured |
| 122 | Frankfurt | 2.59 | 150,379 | 28 | 13 | 1 | - | 30 | measured |
| 123 | Gdansk | 2.59 | 4,908 | 11 | 6 | 1 | 305 | 30 | measured |
| 124 | Pittsburgh | 3.80 | - | 12 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 125 | Strasbourg | 2.59 | 154,700 | 10 | 2 | 2 | 66 | 30 | measured |
| 126 | Vienna | 2.59 | 283,090 | 62 | 13 | 7 | 365 | 60 | measured |
| 127 | Salt Lake City | 2.58 | - | 20 | 4 | 2 | 29 | 20 | published, never ranked (may be uncrawled) |
| 128 | Kuala Lumpur | 3.80 | 191,800 | - | - | - | - | 100 | predicted (travel demand) |
| 129 | Bratislava | 2.49 | 132,162 | 7 | 1 | 1 | 26 | 30 | published, never ranked (may be uncrawled) |
| 130 | St. Louis | 3.70 | - | 6 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 131 | Kauai | 3.67 | - | 9 | 1 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 132 | Bangkok | 3.32 | 222,206 | 7 | 2 | 1 | 5 | 100 | published, never ranked (may be uncrawled) |
| 133 | Monterey | 3.64 | - | 3 | 1 | - | - | 10 | published, never ranked (may be uncrawled) |
| 134 | Bari | 2.16 | 86,456 | 5 | 1 | - | 8 | 30 | published, never ranked (may be uncrawled) |
| 135 | Rotterdam | 1.81 | 104,938 | 19 | 4 | 2 | 83 | 30 | published, never ranked (may be uncrawled) |
| 136 | Tampa | 3.52 | - | 1 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 137 | Montpellier | 3.47 | 64,238 | - | - | - | - | 30 | predicted (travel demand) |
| 138 | Rhodes | 3.42 | 127,205 | - | - | - | - | 20 | predicted (travel demand) |
| 139 | Cincinnati | 3.33 | - | 8 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 140 | San Antonio | 3.32 | - | 5 | 1 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 141 | Girona | 1.97 | 51,072 | 7 | 1 | - | - | 20 | published, never ranked (may be uncrawled) |
| 142 | Chania | 3.30 | 47,379 | - | - | - | - | 20 | predicted (travel demand) |
| 143 | Fort Worth | 3.28 | - | 29 | - | 2 | - | 30 | published, never ranked (may be uncrawled) |
| 144 | Hilo | 3.27 | - | 9 | - | 2 | - | 10 | published, never ranked (may be uncrawled) |
| 145 | Delhi | 3.26 | 225,133 | 2 | 2 | - | - | 10 | published, never ranked (may be uncrawled) |
| 146 | Lansing | 3.25 | - | 2 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 147 | Malmo | 3.07 | 103,940 | - | - | - | 3 | 30 | predicted (travel demand) |
| 148 | Santiago | 3.25 | 111,647 | - | - | - | - | 100 | predicted (travel demand) |
| 149 | Leipzig | 2.15 | 121,319 | 31 | 19 | 4 | - | 30 | published, never ranked (may be uncrawled) |
| 150 | Sarajevo | 3.15 | 205,074 | - | - | - | - | 30 | predicted (travel demand) |
| 151 | Krakow | 2.09 | 140,824 | 41 | 23 | 4 | 190 | 30 | published, never ranked (may be uncrawled) |
| 152 | Miami | 2.37 | 278,558 | 19 | 1 | 2 | 15 | 30 | published, never ranked (may be uncrawled) |
| 153 | Lille | 3.06 | 73,435 | - | - | - | - | 20 | predicted (travel demand) |
| 154 | Cologne | 3.04 | 191,812 | 5 | - | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 155 | Ljubljana | 2.98 | 125,046 | 7 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 156 | Tulsa | 3.01 | - | 2 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 157 | Corsica | 3.00 | - | - | - | - | - | 30 | predicted (travel demand) |
| 158 | Stuttgart | 2.59 | 112,789 | 15 | 7 | 1 | - | 30 | measured |
| 159 | Mechelen | 2.93 | 20,707 | - | - | - | - | 20 | predicted (travel demand) |
| 160 | The Hague | 1.49 | 236,723 | 27 | 4 | 5 | 166 | 30 | published, never ranked (may be uncrawled) |
| 161 | Turin | 1.49 | 147,456 | 12 | 11 | 2 | 30 | 30 | published, never ranked (may be uncrawled) |
| 162 | Chiang Mai | 2.85 | 66,541 | 4 | 4 | - | 2 | 60 | published, never ranked (may be uncrawled) |
| 163 | Denver | 2.91 | - | 2 | 2 | - | - | 30 | published, never ranked (may be uncrawled) |
| 164 | Nuremberg | 1.94 | 161,614 | 20 | 8 | 2 | 37 | 30 | published, never ranked (may be uncrawled) |
| 165 | Bilbao | 1.93 | 133,133 | 4 | 4 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 166 | Philadelphia | 2.67 | 405,294 | 15 | 6 | - | - | 60 | published, never ranked (may be uncrawled) |
| 167 | Ottawa | 1.91 | - | 27 | 2 | 3 | 122 | 60 | published, never ranked (may be uncrawled) |
| 168 | Chicago | 2.59 | 485,769 | 57 | 4 | 7 | 4 | 60 | measured |
| 169 | San Jose | 2.85 | - | 2 | - | - | - | 60 | published, never ranked (may be uncrawled) |
| 170 | Groningen | 1.42 | 31,401 | 17 | 4 | 2 | 76 | 20 | published, never ranked (may be uncrawled) |
| 171 | Helsinki | 2.25 | 148,908 | 12 | 3 | 1 | 13 | 30 | published, never ranked (may be uncrawled) |
| 172 | Poznan | 1.89 | 65,666 | 10 | 3 | 1 | 397 | 30 | published, never ranked (may be uncrawled) |
| 173 | Sacramento | 2.83 | - | 2 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 174 | Bern | 2.51 | 90,627 | 5 | - | - | - | 20 | predicted (travel demand) |
| 175 | Milwaukee | 2.66 | - | 6 | - | 1 | 2 | 30 | published, never ranked (may be uncrawled) |
| 176 | Bergen | 1.83 | 82,940 | 8 | - | 1 | 146 | 30 | published, never ranked (may be uncrawled) |
| 177 | Buenos Aires | 1.83 | 333,331 | 41 | 5 | 6 | 288 | 60 | published, never ranked (may be uncrawled) |
| 178 | Cartagena | 2.58 | 65,066 | 2 | - | - | 3 | 30 | predicted (travel demand) |
| 179 | Bled | 2.72 | 13,126 | 1 | - | - | - | 10 | predicted (travel demand) |
| 180 | Freiburg | 2.59 | 92,752 | 8 | 2 | 1 | - | 20 | measured |
| 181 | Hamburg | 2.59 | 191,221 | 7 | 6 | 2 | - | 60 | measured |
| 182 | Maastricht | 1.34 | 47,763 | 15 | 1 | 1 | 135 | 20 | published, never ranked (may be uncrawled) |
| 183 | Seoul | 2.41 | 206,265 | 18 | 9 | 2 | - | 100 | published, never ranked (may be uncrawled) |
| 184 | Oahu | 2.61 | - | 32 | 3 | 4 | - | 30 | published, never ranked (may be uncrawled) |
| 185 | Birmingham | 2.59 | - | 6 | 1 | - | - | 60 | measured |
| 186 | Bristol | 2.59 | 163,983 | 27 | 13 | 3 | - | 30 | measured |
| 187 | Mexico City | 2.49 | 566,583 | 14 | 4 | 1 | - | 100 | published, never ranked (may be uncrawled) |
| 188 | Naples | 1.29 | 198,913 | 35 | 7 | 4 | 46 | 30 | measured |
| 189 | Atlanta | 2.57 | - | 13 | 2 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 190 | Padua | 1.36 | 54,592 | 14 | 8 | 1 | 12 | 20 | published, never ranked (may be uncrawled) |
| 191 | Budapest | 2.42 | 283,807 | 16 | 6 | 3 | - | 60 | published, never ranked (may be uncrawled) |
| 192 | Bali | 2.49 | - | 5 | 1 | - | - | 60 | published, never ranked (may be uncrawled) |
| 193 | Valletta | 2.45 | 84,342 | - | - | - | - | 10 | predicted (travel demand) |
| 194 | Cleveland | 2.44 | - | 5 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 195 | Faro | 1.62 | 55,645 | - | - | - | - | 20 | predicted (travel demand) |
| 196 | Tallinn | 1.62 | 124,888 | 9 | 2 | 2 | 42 | 30 | published, never ranked (may be uncrawled) |
| 197 | Vancouver | 2.37 | 351,552 | 13 | 2 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 198 | Capri | 1.60 | - | - | - | - | - | 10 | predicted (travel demand) |
| 199 | Lyon | 1.60 | 136,951 | 34 | 5 | 6 | 178 | 30 | published, never ranked (may be uncrawled) |
| 200 | Zurich | 1.59 | 140,788 | 14 | 1 | 2 | 26 | 30 | published, never ranked (may be uncrawled) |
| 201 | Brno | 1.58 | 63,714 | 10 | 3 | 2 | 33 | 30 | published, never ranked (may be uncrawled) |
| 202 | Kilkenny | 1.55 | 34,550 | - | - | - | - | 10 | predicted (travel demand) |
| 203 | Cusco | 2.35 | 87,732 | - | - | - | - | 30 | predicted (travel demand) |
| 204 | Limerick | 1.57 | 90,379 | - | - | - | - | 20 | predicted (travel demand) |
| 205 | Edmonton | 2.34 | - | 5 | - | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 206 | Trier | 1.56 | 69,369 | - | - | - | 154 | 20 | predicted (travel demand) |
| 207 | Turku | 2.31 | - | 1 | 1 | - | - | 20 | published, never ranked (may be uncrawled) |
| 208 | Aix-en-Provence | 2.26 | 64,524 | - | - | - | - | 20 | predicted (travel demand) |
| 209 | Pisa | 1.46 | 52,174 | 4 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 210 | Gothenburg | 1.49 | 119,991 | 7 | 1 | 1 | 97 | 30 | published, never ranked (may be uncrawled) |
| 211 | Nashville | 2.23 | - | 9 | 3 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 212 | New Orleans | 2.21 | 256,232 | 10 | 10 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 213 | Istanbul | 1.90 | 333,027 | 26 | 20 | 2 | - | 100 | published, never ranked (may be uncrawled) |
| 214 | Hanoi | 2.15 | 117,396 | 3 | 1 | - | - | 100 | published, never ranked (may be uncrawled) |
| 215 | Ann Arbor | 2.14 | - | 3 | - | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 216 | Cairo | 2.09 | 176,137 | 1 | 1 | - | - | 100 | published, never ranked (may be uncrawled) |
| 217 | Taipei | 2.09 | 143,193 | 13 | 3 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 218 | Adelaide | 2.04 | 139,166 | 14 | 2 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 219 | Hiroshima | 1.39 | 129,791 | 33 | 6 | 2 | - | 60 | published, never ranked (may be uncrawled) |
| 220 | Salamanca | 1.37 | 47,897 | 4 | 1 | 1 | 1 | 20 | published, never ranked (may be uncrawled) |
| 221 | La Gomera | 1.37 | - | - | - | - | - | 10 | predicted (travel demand) |
| 222 | Tilburg | 1.03 | - | 17 | - | 3 | 86 | 20 | published, never ranked (may be uncrawled) |
| 223 | Granada | 1.29 | 86,361 | 13 | 5 | 2 | 4 | 20 | measured |
| 224 | Yakushima | 1.29 | - | 4 | 2 | - | 1 | 10 | measured |
| 225 | Ischia | 1.32 | - | - | - | - | 2 | 20 | predicted (travel demand) |
| 226 | Alkmaar | 1.01 | - | 11 | - | 2 | 79 | 20 | published, never ranked (may be uncrawled) |
| 227 | Cadiz | 1.29 | 79,226 | 5 | 4 | 1 | - | 20 | measured |
| 228 | Albuquerque | 1.96 | - | 1 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 229 | Izmir | 1.88 | 69,826 | - | - | - | - | 60 | predicted (travel demand) |
| 230 | Potsdam | 1.29 | 51,727 | 18 | 9 | 3 | 16 | 20 | measured |
| 231 | Stockholm | 1.29 | 188,184 | 19 | 6 | 1 | 606 | 30 | measured |
| 232 | Syracuse | 1.29 | 102,833 | 1 | 1 | - | - | 20 | measured |
| 233 | Warsaw | 1.29 | 197,929 | 38 | 22 | 4 | 1409 | 60 | measured |
| 234 | Como | 0.96 | 82,645 | 9 | 3 | 1 | 23 | 20 | published, never ranked (may be uncrawled) |
| 235 | Wroclaw | 1.27 | 123,894 | 12 | 5 | 2 | 121 | 30 | published, never ranked (may be uncrawled) |
| 236 | Minneapolis | 1.88 | - | 4 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 237 | Hilversum | 0.93 | - | 6 | 5 | 1 | 122 | 20 | published, never ranked (may be uncrawled) |
| 238 | Bucharest | 1.84 | 136,836 | 4 | - | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 239 | Hobart | 1.23 | 81,734 | 11 | 4 | 2 | 455 | 20 | published, never ranked (may be uncrawled) |
| 240 | Austin | 1.82 | 226,631 | 12 | 7 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 241 | Stirling | 1.78 | 43,558 | - | - | - | - | 10 | predicted (travel demand) |
| 242 | Baltimore | 1.77 | - | 5 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 243 | Christchurch | 1.21 | 104,874 | 22 | 8 | 2 | 460 | 30 | published, never ranked (may be uncrawled) |
| 244 | Graz | 1.21 | 65,717 | 17 | 2 | 2 | 87 | 30 | published, never ranked (may be uncrawled) |
| 245 | Sardinia | 0.97 | - | 7 | 5 | - | 10 | 60 | published, never ranked (may be uncrawled) |
| 246 | Auckland | 1.17 | 152,056 | 14 | 8 | 1 | 977 | 60 | published, never ranked (may be uncrawled) |
| 247 | Dijon | 1.72 | 43,526 | - | - | - | - | 20 | predicted (travel demand) |
| 248 | Annecy | 1.69 | 56,859 | - | - | - | - | 20 | predicted (travel demand) |
| 249 | Cagliari | 0.92 | 51,351 | 14 | 1 | 2 | 14 | 20 | published, never ranked (may be uncrawled) |
| 250 | Santiago de Compostela | 1.13 | 93,477 | 1 | 1 | - | - | 20 | published, never ranked (may be uncrawled) |
| 251 | York | 1.69 | 118,066 | 8 | 6 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 252 | Cambridge | 1.65 | 97,974 | 14 | 4 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 253 | Middletown | 1.64 | - | - | - | - | - | 10 | predicted (travel demand) |
| 254 | Liverpool | 1.61 | 248,189 | 8 | 3 | - | - | 30 | published, never ranked (may be uncrawled) |
| 255 | Rio de Janeiro | 1.59 | 279,431 | 6 | - | - | - | 100 | published, never ranked (may be uncrawled) |
| 256 | Shanghai | 1.59 | 277,140 | 2 | 2 | - | - | 100 | published, never ranked (may be uncrawled) |
| 257 | Mostar | 1.58 | 63,907 | - | - | - | - | 20 | predicted (travel demand) |
| 258 | Quebec City | 1.01 | 124,358 | 6 | - | 1 | 494 | 30 | published, never ranked (may be uncrawled) |
| 259 | Savannah | 1.52 | 128,162 | 4 | 2 | - | - | 20 | published, never ranked (may be uncrawled) |
| 260 | Delft | 0.74 | 31,293 | 12 | - | 1 | 60 | 20 | published, never ranked (may be uncrawled) |
| 261 | Cork | 0.97 | 101,405 | 13 | 1 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 262 | Malta | 1.45 | - | 1 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 263 | Parma | 0.80 | 40,425 | 5 | - | 1 | 7 | 20 | published, never ranked (may be uncrawled) |
| 264 | Beijing | 1.43 | 269,737 | 7 | 1 | - | - | 100 | published, never ranked (may be uncrawled) |
| 265 | Colmar | 1.28 | 45,517 | 4 | - | 1 | 6 | 20 | predicted (travel demand) |
| 266 | Dordrecht | 0.71 | - | 17 | 1 | 2 | 105 | 20 | published, never ranked (may be uncrawled) |
| 267 | Thessaloniki | 1.42 | 180,145 | 4 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 268 | Bruges | 1.40 | 106,902 | 4 | - | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 269 | Galway | 0.91 | 88,162 | 1 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 270 | Alicante | 0.67 | 77,454 | 21 | 3 | 2 | 44 | 30 | published, never ranked (may be uncrawled) |
| 271 | Amersfoort | 0.67 | - | 21 | 1 | 2 | 181 | 20 | published, never ranked (may be uncrawled) |
| 272 | Perth | 1.29 | 180,478 | 15 | 12 | 2 | - | 60 | measured |
| 273 | Sapporo | 0.88 | 88,633 | 6 | 1 | - | - | 60 | published, never ranked (may be uncrawled) |
| 274 | Antalya | 1.31 | 70,688 | - | - | - | - | 60 | predicted (travel demand) |
| 275 | Cardiff | 1.27 | - | 13 | 7 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 276 | Mumbai | 1.29 | 319,236 | 3 | 3 | - | - | 30 | measured |
| 277 | Santa Fe | 1.29 | - | 3 | - | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 278 | Breda | 0.64 | 36,579 | 11 | 1 | 2 | 120 | 20 | published, never ranked (may be uncrawled) |
| 279 | Madeira | 0.77 | - | 13 | 4 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 280 | Antwerp | 1.26 | 128,289 | 10 | 5 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 281 | Bodrum | 1.26 | 33,918 | - | - | - | - | 20 | predicted (travel demand) |
| 282 | Riga | 1.23 | 108,918 | 8 | 2 | - | - | 30 | published, never ranked (may be uncrawled) |
| 283 | Nafplio | 1.24 | 31,193 | - | - | - | - | 10 | predicted (travel demand) |
| 284 | Oxford | 1.21 | 111,583 | 12 | 2 | 2 | - | 20 | published, never ranked (may be uncrawled) |
| 285 | Genoa | 0.66 | 145,206 | 14 | 4 | 1 | 11 | 30 | published, never ranked (may be uncrawled) |
| 286 | Evora | 0.78 | 15,345 | - | - | - | - | 20 | predicted (travel demand) |
| 287 | Nagoya | 0.79 | 83,437 | 6 | 2 | - | 1 | 60 | published, never ranked (may be uncrawled) |
| 288 | Cyprus | 1.18 | - | 15 | - | - | - | 60 | published, never ranked (may be uncrawled) |
| 289 | Maui | 1.17 | - | 5 | 2 | - | - | 20 | published, never ranked (may be uncrawled) |
| 290 | Basel | 1.15 | 105,838 | 8 | - | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 291 | Bergamo | 0.57 | 52,933 | 9 | 1 | 1 | 17 | 20 | published, never ranked (may be uncrawled) |
| 292 | Bordeaux | 0.76 | 156,201 | 10 | - | 2 | 211 | 30 | published, never ranked (may be uncrawled) |
| 293 | Menorca | 0.73 | - | 6 | - | - | 2 | 20 | published, never ranked (may be uncrawled) |
| 294 | Zaragoza | 0.73 | 87,580 | 7 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 295 | Toulouse | 0.73 | 112,721 | 10 | - | 1 | 34 | 30 | published, never ranked (may be uncrawled) |
| 296 | Okinawa | 0.71 | 24,466 | 6 | - | - | 1 | 30 | published, never ranked (may be uncrawled) |
| 297 | Braga | 0.62 | 34,522 | 8 | 1 | 1 | 8 | 20 | published, never ranked (may be uncrawled) |
| 298 | Apeldoorn | 0.53 | - | 8 | - | 2 | 80 | 20 | published, never ranked (may be uncrawled) |
| 299 | Dubrovnik | 0.99 | 119,586 | 4 | 4 | - | 2 | 10 | published, never ranked (may be uncrawled) |
| 300 | Belfast | 1.04 | 224,315 | 8 | 3 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 301 | Salzburg | 0.68 | 107,243 | 21 | 3 | 3 | 33 | 20 | published, never ranked (may be uncrawled) |
| 302 | Haarlem | 0.50 | 33,960 | 21 | 1 | 2 | 277 | 20 | published, never ranked (may be uncrawled) |
| 303 | Azores | 0.65 | - | 7 | 4 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 304 | Hong Kong | 0.65 | 689,212 | 29 | 13 | 2 | 505 | 100 | measured |
| 305 | Sorrento | 0.49 | 40,049 | 7 | - | 1 | 20 | 10 | published, never ranked (may be uncrawled) |
| 306 | Catania | 0.57 | 58,252 | 5 | 5 | 1 | 5 | 30 | published, never ranked (may be uncrawled) |
| 307 | Kanazawa | 0.63 | 25,778 | 7 | 2 | 1 | 2 | 30 | published, never ranked (may be uncrawled) |
| 308 | Taormina | 0.59 | 33,169 | 1 | 1 | - | 5 | 10 | published, never ranked (may be uncrawled) |
| 309 | Nantes | 0.96 | 67,689 | 1 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 310 | Venlo | 0.48 | - | 8 | - | 1 | 144 | 20 | published, never ranked (may be uncrawled) |
| 311 | Innsbruck | 0.63 | 58,742 | 6 | - | 1 | 39 | 20 | published, never ranked (may be uncrawled) |
| 312 | Oaxaca | 0.95 | 72,955 | 5 | 1 | 1 | - | 60 | predicted (travel demand) |
| 313 | Niagara Falls | 0.92 | - | 1 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 314 | Arnhem | 0.46 | 31,478 | 32 | 1 | 3 | 202 | 20 | published, never ranked (may be uncrawled) |
| 315 | Rothenburg ob der Tauber | 0.77 | 39,879 | 5 | 1 | 1 | 8 | 10 | published, never ranked (may be uncrawled) |
| 316 | Wellington | 0.90 | 132,267 | 8 | 2 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 317 | Lucca | 0.45 | 52,271 | 16 | 3 | 1 | 27 | 20 | published, never ranked (may be uncrawled) |
| 318 | Luxembourg City | 0.60 | 64,851 | 19 | 6 | 2 | 20 | 20 | published, never ranked (may be uncrawled) |
| 319 | Crete | 0.86 | - | 4 | 3 | - | - | 30 | published, never ranked (may be uncrawled) |
| 320 | Kotor | 0.86 | 48,982 | 1 | - | - | - | 10 | published, never ranked (may be uncrawled) |
| 321 | Segovia | 0.54 | 30,968 | 6 | - | 1 | 5 | 20 | published, never ranked (may be uncrawled) |
| 322 | Busan | 0.83 | 94,737 | 6 | 5 | - | - | 60 | published, never ranked (may be uncrawled) |
| 323 | Belgrade | 0.83 | 178,116 | 5 | 4 | - | - | 60 | published, never ranked (may be uncrawled) |
| 324 | Lucerne | 0.77 | 66,356 | 7 | - | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 325 | Cape Town | 0.82 | 199,169 | 8 | 5 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 326 | Kandy | 0.78 | 24,159 | 2 | 1 | - | - | 20 | published, never ranked (may be uncrawled) |
| 327 | Bath | 0.77 | 144,950 | 9 | 2 | 2 | - | 20 | published, never ranked (may be uncrawled) |
| 328 | Sao Paulo | 0.74 | 911 | 1 | - | - | - | 100 | published, never ranked (may be uncrawled) |
| 329 | Enschede | 0.38 | - | 13 | 1 | 1 | 82 | 20 | published, never ranked (may be uncrawled) |
| 330 | Trento | 0.38 | 56,455 | 10 | 2 | 1 | 20 | 20 | published, never ranked (may be uncrawled) |
| 331 | Heidelberg | 0.67 | 75,837 | 10 | 2 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 332 | Sintra | 0.37 | 46,889 | 8 | 5 | 1 | 6 | 30 | published, never ranked (may be uncrawled) |
| 333 | Ibiza | 0.46 | - | 1 | - | - | 4 | 20 | published, never ranked (may be uncrawled) |
| 334 | Modena | 0.44 | 51,698 | 5 | 1 | 1 | 3 | 20 | published, never ranked (may be uncrawled) |
| 335 | Den Bosch | 0.36 | 39,682 | 11 | - | 1 | 118 | 20 | published, never ranked (may be uncrawled) |
| 336 | Ronda | 0.42 | 51,510 | 10 | - | - | 10 | 10 | published, never ranked (may be uncrawled) |
| 337 | Assen | 0.35 | - | 9 | - | 2 | 66 | 20 | published, never ranked (may be uncrawled) |
| 338 | Heerlen | 0.35 | - | 8 | - | 2 | 53 | 20 | published, never ranked (may be uncrawled) |
| 339 | Kamakura | 0.44 | 33,492 | 7 | 1 | - | - | 20 | published, never ranked (may be uncrawled) |
| 340 | Zwolle | 0.35 | - | 15 | 4 | 3 | 58 | 20 | published, never ranked (may be uncrawled) |
| 341 | Inverness | 0.69 | 92,195 | 1 | - | - | - | 10 | published, never ranked (may be uncrawled) |
| 342 | Corfu | 0.68 | 139,334 | 8 | - | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 343 | Coimbra | 0.36 | 34,962 | 6 | - | - | 5 | 20 | published, never ranked (may be uncrawled) |
| 344 | Cordoba | 0.41 | 74,675 | 17 | - | 2 | 3 | 30 | published, never ranked (may be uncrawled) |
| 345 | Gran Canaria | 0.42 | - | 10 | 4 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 346 | Hallstatt | 0.50 | 47,271 | 8 | 2 | - | 4 | 10 | published, never ranked (may be uncrawled) |
| 347 | Deventer | 0.31 | - | 12 | - | 1 | 213 | 20 | published, never ranked (may be uncrawled) |
| 348 | Ghent | 0.59 | 82,757 | 8 | 3 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 349 | Guimaraes | 0.32 | 26,203 | 10 | - | 1 | 19 | 20 | published, never ranked (may be uncrawled) |
| 350 | Hoorn | 0.30 | - | 13 | 1 | 2 | 52 | 20 | published, never ranked (may be uncrawled) |
| 351 | Leeuwarden | 0.30 | - | 34 | - | 2 | 61 | 20 | published, never ranked (may be uncrawled) |
| 352 | Lima | 0.51 | 132,792 | 5 | 1 | 1 | - | 100 | published, never ranked (may be uncrawled) |
| 353 | Rouen | 0.54 | 72,334 | 12 | - | 1 | 6 | 20 | published, never ranked (may be uncrawled) |
| 354 | Helmond | 0.29 | - | 19 | - | 2 | 54 | 20 | published, never ranked (may be uncrawled) |
| 355 | Tarragona | 0.36 | 32,396 | 5 | 3 | - | - | 20 | published, never ranked (may be uncrawled) |
| 356 | Pamplona | 0.34 | 128,065 | 25 | 3 | 3 | 9 | 20 | published, never ranked (may be uncrawled) |
| 357 | Perugia | 0.29 | 42,572 | 16 | 2 | 2 | 19 | 20 | published, never ranked (may be uncrawled) |
| 358 | Phoenix | 0.55 | - | - | - | - | - | 60 | predicted (travel demand) |
| 359 | Roosendaal | 0.26 | - | 20 | - | 2 | 138 | 20 | published, never ranked (may be uncrawled) |
| 360 | Cesky Krumlov | 0.34 | 28,582 | 6 | 2 | - | 11 | 10 | published, never ranked (may be uncrawled) |
| 361 | Leuven | 0.51 | 40,645 | 4 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 362 | Killarney | 0.30 | 28,763 | 5 | - | - | - | 10 | published, never ranked (may be uncrawled) |
| 363 | Matera | 0.25 | 67,033 | 4 | - | - | 2 | 20 | published, never ranked (may be uncrawled) |
| 364 | Canterbury | 0.40 | 53,301 | 4 | 2 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 365 | Zadar | 0.38 | 71,549 | 1 | - | - | 1 | 20 | published, never ranked (may be uncrawled) |
| 366 | Ferrara | 0.21 | 27,490 | 6 | 3 | 1 | 7 | 20 | published, never ranked (may be uncrawled) |
| 367 | Toledo | 0.24 | 3,149 | - | - | - | - | 20 | predicted (travel demand) |
| 368 | Setubal | 0.19 | 22,582 | 10 | 5 | 2 | 13 | 20 | published, never ranked (may be uncrawled) |
| 369 | Anuradhapura | 0.32 | - | 1 | 1 | - | - | 20 | published, never ranked (may be uncrawled) |
| 370 | Caserta | 0.16 | 14,783 | 24 | - | 1 | 51 | 20 | published, never ranked (may be uncrawled) |
| 371 | Regensburg | 0.30 | 51,930 | 8 | 1 | 1 | 3 | 20 | published, never ranked (may be uncrawled) |
| 372 | Bamberg | 0.24 | 28,716 | 11 | 6 | 1 | 15 | 20 | published, never ranked (may be uncrawled) |
| 373 | Newark | 0.29 | - | - | - | - | - | 10 | predicted (travel demand) |
| 374 | Assisi | 0.17 | 30,278 | 6 | 1 | 2 | 6 | 10 | published, never ranked (may be uncrawled) |
| 375 | Stratford-upon-Avon | 0.27 | 68,555 | 2 | - | - | - | 10 | published, never ranked (may be uncrawled) |
| 376 | La Palma | 0.17 | - | 4 | 2 | - | - | 20 | published, never ranked (may be uncrawled) |
| 377 | Oss | 0.11 | - | 5 | - | - | 48 | 20 | published, never ranked (may be uncrawled) |
| 378 | San Juan | 0.15 | - | - | - | - | - | 10 | predicted (travel demand) |
| 379 | Windsor | 0.13 | 30,452 | 2 | - | - | - | 10 | published, never ranked (may be uncrawled) |
| 380 | Memphis | 0.08 | - | - | - | - | - | 30 | predicted (travel demand) |
| 381 | George Town | 0.07 | 36,080 | 1 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 382 | Allentown | 0.06 | - | 1 | - | - | 3 | 20 | published, never ranked (may be uncrawled) |
| 383 | Buffalo | 0.04 | - | 1 | - | - | - | 10 | published, never ranked (may be uncrawled) |
| 384 | Queenstown | 0.04 | 36,672 | 1 | 1 | - | - | 10 | published, never ranked (may be uncrawled) |
| 385 | Halifax | 0.02 | - | 5 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |

## What this replaces

All of these named a city order and are now superseded. Deleting them is the
point of this file; leaving them is how six orders happened.

- CLAUDE.md Step 0 rung 4, "the recorded wave order" (data-led, register-first).
- CLAUDE.md "TOP OF THE QUEUE, ruled 2026-08-09: Porto and Lisbon". Not
  contradicted, absorbed: they come out 1 and 2 on the measured evidence.
- CLAUDE.md "Current focus, 2026-08-06: the tourist-city rollout, London
  first", and its phase-1 list of ten.
- CLAUDE.md "The working order, re-ruled 2026-08-06", the five numbered pairs.
- .github/workflows/nightly.yml, which carries its own order in the run prompt
  ("Barcelona, Rome, Paris, Berlin, Amsterdam, New York...") and its own focus
  countries ("Spain, Japan, Portugal. Italy is next").
- data/city-list.json ranks 1-25, which are rollout-25.json's order.

Two things survive untouched because they are not orderings: the London gate
(no Woodland Trust data without written permission) and the small-city stop
insofar as it means not opening new villages, which this list enforces anyway
by scoring them near zero.

