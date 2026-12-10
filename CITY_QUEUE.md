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
| 1 | Malaga | 36.41 | 117,780 | 10 | 3 | 1 | - | 30 | measured |
| 2 | Tenerife | 30.81 | - | 9 | 6 | - | - | 30 | measured |
| 3 | Paris | 25.21 | 524,268 | 59 | 17 | 8 | 129 | 60 | measured |
| 4 | Montreal | 33.61 | 315,322 | 14 | 2 | 2 | - | 60 | measured |
| 5 | Lisbon | 11.20 | 201,877 | 38 | 21 | 3 | 67 | 30 | measured |
| 6 | Long Beach | 20.48 | - | - | - | - | - | 30 | predicted (travel demand) |
| 7 | Little Rock | 20.40 | - | - | - | - | - | 20 | predicted (travel demand) |
| 8 | Reno | 18.19 | - | - | - | - | - | 30 | predicted (travel demand) |
| 9 | Des Moines | 18.11 | - | - | - | - | - | 20 | predicted (travel demand) |
| 10 | Daytona Beach | 17.66 | - | - | - | - | - | 20 | predicted (travel demand) |
| 11 | Bologna | 8.40 | 146,161 | 16 | 11 | 1 | 9 | 30 | measured |
| 12 | Huntsville | 15.35 | - | - | - | - | - | 20 | predicted (travel demand) |
| 13 | Saratoga Springs | 15.05 | - | - | - | - | - | 10 | predicted (travel demand) |
| 14 | West Palm Beach | 14.98 | - | - | - | - | - | 20 | predicted (travel demand) |
| 15 | Saint Petersburg | 14.83 | - | - | - | - | - | 100 | predicted (travel demand) |
| 16 | Ljubljana | 14.00 | 125,046 | 4 | - | 1 | - | 30 | measured |
| 17 | Granada | 8.40 | 86,361 | 11 | 2 | 2 | 4 | 20 | measured |
| 18 | Cadiz | 8.40 | 79,226 | 5 | 4 | 1 | - | 20 | measured |
| 19 | Fukuoka | 8.40 | 77,485 | 19 | 11 | 1 | - | 60 | measured |
| 20 | Berlin | 8.40 | 412,181 | 63 | 47 | 5 | 195 | 60 | measured |
| 21 | Munich | 8.40 | 224,067 | 63 | 32 | 8 | 74 | 60 | measured |
| 22 | Vienna | 8.40 | 283,090 | 62 | 12 | 7 | 365 | 60 | measured |
| 23 | Detroit | 12.53 | - | - | - | - | - | 30 | predicted (travel demand) |
| 24 | New York | 10.87 | 1,124,326 | 100 | 16 | 8 | - | 100 | published, never ranked (may be uncrawled) |
| 25 | Venice | 6.28 | 267,527 | 12 | 4 | 2 | 4 | 30 | published, never ranked (may be uncrawled) |
| 26 | Charleston | 11.20 | 155,987 | 4 | 1 | - | - | 20 | measured |
| 27 | Dublin | 6.56 | 240,850 | 20 | 2 | 2 | 12 | 30 | published, never ranked (may be uncrawled) |
| 28 | Amsterdam | 5.60 | 294,030 | 28 | 11 | 2 | 5488 | 30 | measured |
| 29 | Palermo | 5.60 | 124,310 | 27 | 12 | 3 | 38 | 30 | measured |
| 30 | San Diego | 11.20 | 214,939 | 15 | 3 | 2 | - | 60 | measured |
| 31 | Jerusalem | 11.17 | 314,788 | - | - | - | - | 60 | predicted (travel demand) |
| 32 | Dubai | 11.02 | 334,167 | - | - | - | - | 60 | predicted (travel demand) |
| 33 | Jersey City | 10.08 | - | - | - | - | - | 30 | predicted (travel demand) |
| 34 | Anchorage | 10.25 | - | - | - | - | - | 30 | predicted (travel demand) |
| 35 | Tokyo | 5.60 | 394,702 | 24 | 13 | 1 | 6 | 100 | measured |
| 36 | Raleigh | 10.07 | - | - | - | - | - | 30 | predicted (travel demand) |
| 37 | El Paso | 9.70 | - | - | - | - | - | 30 | predicted (travel demand) |
| 38 | Las Vegas | 9.64 | - | 13 | 6 | 2 | - | 30 | published, never ranked (may be uncrawled) |
| 39 | Santorini | 9.63 | - | - | - | - | - | 10 | predicted (travel demand) |
| 40 | Birmingham | 9.38 | - | 1 | - | - | - | 60 | published, never ranked (may be uncrawled) |
| 41 | Edmonton | 9.38 | - | - | - | - | - | 60 | predicted (travel demand) |
| 42 | Winnipeg | 9.21 | - | - | - | - | - | 30 | predicted (travel demand) |
| 43 | Tampere | 8.78 | - | - | - | - | - | 30 | predicted (travel demand) |
| 44 | Kyoto | 5.60 | 142,353 | 21 | 13 | 2 | - | 60 | measured |
| 45 | Edinburgh | 8.40 | 292,981 | 22 | 7 | 1 | - | 30 | measured |
| 46 | Seville | 5.60 | 170,545 | 44 | 8 | 2 | - | 30 | measured |
| 47 | Bristol | 8.40 | 163,983 | 26 | 11 | 3 | - | 30 | measured |
| 48 | Ottawa | 5.60 | - | 27 | 1 | 3 | 122 | 60 | measured |
| 49 | Luang Prabang | 7.49 | 24,534 | - | - | - | - | 20 | predicted (travel demand) |
| 50 | Los Angeles | 7.20 | 665,559 | 20 | 6 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 51 | Bergen | 7.30 | 82,940 | - | - | - | - | 30 | predicted (travel demand) |
| 52 | Gyeongju | 6.94 | 30,260 | - | - | - | - | 20 | predicted (travel demand) |
| 53 | Siena | 4.62 | 57,436 | - | - | - | - | 20 | predicted (travel demand) |
| 54 | Santiago de Compostela | 4.52 | 93,477 | - | - | - | - | 20 | predicted (travel demand) |
| 55 | Frankfurt | 4.51 | 150,379 | 28 | 13 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 56 | Prague | 4.38 | 303,350 | 30 | 7 | 4 | 31 | 60 | published, never ranked (may be uncrawled) |
| 57 | Zagreb | 6.42 | 122,890 | - | - | - | - | 30 | predicted (travel demand) |
| 58 | Seattle | 6.22 | 398,724 | 30 | 1 | 4 | - | 30 | published, never ranked (may be uncrawled) |
| 59 | Bogota | 6.39 | 1,623 | - | - | - | - | 100 | predicted (travel demand) |
| 60 | Funchal | 3.77 | 174,351 | - | - | - | - | 20 | predicted (travel demand) |
| 61 | Hawaii | 6.19 | - | 8 | - | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 62 | Dallas | 6.15 | - | 12 | 2 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 63 | Houston | 6.11 | - | 12 | 2 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 64 | Toronto | 5.96 | 411,011 | 9 | 3 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 65 | San Francisco | 4.04 | 361,111 | 12 | 1 | 1 | 26 | 30 | published, never ranked (may be uncrawled) |
| 66 | Copenhagen | 5.60 | 218,621 | 57 | 52 | 7 | - | 30 | measured |
| 67 | Freiburg | 5.60 | 92,752 | 8 | 2 | 1 | - | 20 | measured |
| 68 | Ghent | 5.60 | 82,757 | 8 | 2 | 1 | - | 30 | measured |
| 69 | Alice Springs | 5.71 | - | - | - | - | - | 10 | predicted (travel demand) |
| 70 | Jacksonville | 5.69 | - | 2 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 71 | Chicago | 5.14 | 485,769 | 55 | 2 | 6 | 5 | 60 | published, never ranked (may be uncrawled) |
| 72 | Breda | 2.80 | 36,579 | 11 | 1 | 2 | 120 | 20 | measured |
| 73 | Dordrecht | 2.80 | - | 17 | 1 | 2 | 105 | 20 | measured |
| 74 | Eindhoven | 2.80 | - | 17 | - | 3 | 195 | 20 | measured |
| 75 | Enschede | 2.80 | - | 13 | 1 | 1 | 82 | 20 | measured |
| 76 | Porto | 2.80 | 120,415 | 32 | 15 | 3 | 40 | 30 | measured |
| 77 | Rome | 2.80 | 358,876 | 33 | 14 | 3 | 31 | 60 | measured |
| 78 | Vilnius | 3.70 | 113,188 | 12 | 2 | 1 | 34 | 30 | published, never ranked (may be uncrawled) |
| 79 | Avignon | 5.54 | 64,047 | - | - | - | - | 20 | predicted (travel demand) |
| 80 | Phuket | 5.46 | 5,487 | - | - | - | - | 30 | predicted (travel demand) |
| 81 | Spokane | 3.92 | - | 18 | - | 2 | 18 | 20 | published, never ranked (may be uncrawled) |
| 82 | Rovaniemi | 5.38 | - | - | - | - | - | 20 | predicted (travel demand) |
| 83 | Aarhus | 5.23 | 52,722 | 7 | 1 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 84 | Lagos | 3.43 | 34,452 | - | - | - | - | 100 | predicted (travel demand) |
| 85 | Milan | 2.64 | 212,705 | 30 | 12 | 3 | 25 | 60 | published, never ranked (may be uncrawled) |
| 86 | Kansas City | 5.26 | - | 5 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 87 | Asheville | 5.22 | - | 4 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 88 | Barcelona | 2.59 | 346,477 | 60 | 24 | 7 | 180 | 60 | published, never ranked (may be uncrawled) |
| 89 | Lund | 5.14 | - | - | - | - | - | 20 | predicted (travel demand) |
| 90 | Kobe | 3.40 | 54,798 | - | - | - | - | 60 | predicted (travel demand) |
| 91 | Boise | 5.07 | - | 4 | 1 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 92 | Sydney | 4.92 | 305,304 | 9 | 5 | - | - | 100 | published, never ranked (may be uncrawled) |
| 93 | Heraklion | 4.96 | 66,359 | - | - | - | - | 20 | predicted (travel demand) |
| 94 | Marseille | 4.96 | 182,033 | - | - | - | - | 30 | predicted (travel demand) |
| 95 | Fort Lauderdale | 4.61 | - | 18 | 3 | 1 | 2 | 20 | published, never ranked (may be uncrawled) |
| 96 | Brisbane | 3.18 | 162,602 | 23 | 5 | 2 | 186 | 60 | published, never ranked (may be uncrawled) |
| 97 | Lexington | 4.56 | - | 1 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 98 | Ho Chi Minh City | 4.70 | 193,859 | 1 | - | - | - | 100 | published, never ranked (may be uncrawled) |
| 99 | Oakland | 4.70 | - | 4 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 100 | Verona | 2.80 | 77,646 | 12 | 7 | 1 | 3 | 30 | measured |
| 101 | Basel | 4.59 | 105,838 | - | - | - | - | 20 | predicted (travel demand) |
| 102 | Portland | 3.06 | 217,222 | 33 | 1 | 3 | 306 | 30 | published, never ranked (may be uncrawled) |
| 103 | Indianapolis | 4.57 | - | 5 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 104 | Key West | 3.95 | - | 8 | 4 | 1 | 7 | 10 | published, never ranked (may be uncrawled) |
| 105 | Boston | 4.28 | 385,902 | 40 | 11 | 4 | - | 30 | published, never ranked (may be uncrawled) |
| 106 | Florence | 2.21 | 184,099 | 29 | 4 | 1 | 27 | 30 | published, never ranked (may be uncrawled) |
| 107 | Valencia | 2.21 | 162,209 | 31 | 3 | 2 | 350 | 30 | published, never ranked (may be uncrawled) |
| 108 | Tasmania | 4.41 | - | - | - | - | - | 30 | predicted (travel demand) |
| 109 | Glasgow | 4.29 | 253,705 | 11 | 4 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 110 | Osaka | 2.80 | 163,112 | 6 | - | - | - | 60 | measured |
| 111 | Ravenna | 2.77 | 86,471 | - | - | - | 1 | 20 | predicted (travel demand) |
| 112 | Sofia | 2.81 | 138,710 | 4 | - | - | - | 60 | published, never ranked (may be uncrawled) |
| 113 | Dresden | 2.80 | 113,624 | 32 | 18 | 1 | - | 30 | measured |
| 114 | Geneva | 2.80 | 162,269 | 21 | 8 | 4 | 131 | 20 | measured |
| 115 | Graz | 2.80 | 65,717 | 17 | 2 | 2 | 87 | 30 | measured |
| 116 | Salzburg | 2.80 | 107,243 | 21 | 3 | 3 | 33 | 20 | measured |
| 117 | San Sebastian | 2.80 | 367 | - | - | - | - | 20 | predicted (travel demand) |
| 118 | Singapore | 2.80 | 967,821 | 34 | 7 | 3 | 165 | 100 | measured |
| 119 | Perth | 4.10 | 180,478 | 6 | 5 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 120 | Chattanooga | 4.17 | - | 2 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 121 | Tel Aviv | 4.09 | 177,885 | - | - | - | - | 30 | predicted (travel demand) |
| 122 | Interlaken | 4.06 | 24,936 | - | - | - | - | 10 | predicted (travel demand) |
| 123 | Brussels | 2.70 | 176,863 | 36 | 11 | 3 | 436 | 60 | published, never ranked (may be uncrawled) |
| 124 | Washington DC | 3.68 | 606,731 | 36 | 9 | 4 | - | 30 | published, never ranked (may be uncrawled) |
| 125 | Santa Cruz | 4.01 | - | 2 | 1 | - | - | 10 | published, never ranked (may be uncrawled) |
| 126 | Pittsburgh | 3.80 | - | 12 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 127 | Salt Lake City | 2.58 | - | 20 | 4 | 2 | 29 | 20 | published, never ranked (may be uncrawled) |
| 128 | Taormina | 2.35 | 33,169 | - | - | - | 5 | 10 | predicted (travel demand) |
| 129 | Niagara Falls | 3.68 | - | - | - | - | - | 20 | predicted (travel demand) |
| 130 | Kuala Lumpur | 3.80 | 191,800 | - | - | - | - | 100 | predicted (travel demand) |
| 131 | Bratislava | 2.49 | 132,162 | 7 | 1 | 1 | 26 | 30 | published, never ranked (may be uncrawled) |
| 132 | St. Louis | 3.70 | - | 6 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 133 | Strasbourg | 2.45 | 154,700 | 10 | 2 | 2 | 66 | 30 | published, never ranked (may be uncrawled) |
| 134 | Kauai | 3.67 | - | 9 | 1 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 135 | Wellington | 3.60 | 132,267 | - | - | - | - | 20 | predicted (travel demand) |
| 136 | Naples | 1.83 | 198,913 | 35 | 7 | 4 | 46 | 30 | published, never ranked (may be uncrawled) |
| 137 | Bangkok | 3.32 | 222,206 | 6 | 1 | 1 | 5 | 100 | published, never ranked (may be uncrawled) |
| 138 | Monterey | 3.64 | - | 3 | 1 | - | - | 10 | published, never ranked (may be uncrawled) |
| 139 | Bari | 2.16 | 86,456 | 5 | 1 | - | 8 | 30 | published, never ranked (may be uncrawled) |
| 140 | Melbourne | 2.41 | 267,898 | 28 | 15 | 3 | 382 | 100 | published, never ranked (may be uncrawled) |
| 141 | Rotterdam | 1.81 | 104,938 | 17 | 1 | 2 | 83 | 30 | published, never ranked (may be uncrawled) |
| 142 | Warsaw | 2.40 | 197,929 | 38 | 15 | 4 | 1409 | 60 | published, never ranked (may be uncrawled) |
| 143 | Tampa | 3.52 | - | 1 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 144 | Stockholm | 2.82 | 188,184 | 9 | 5 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 145 | Montpellier | 3.47 | 64,238 | - | - | - | - | 30 | predicted (travel demand) |
| 146 | Canberra | 2.28 | - | 8 | 1 | 1 | 132 | 30 | published, never ranked (may be uncrawled) |
| 147 | Rhodes | 3.42 | 127,205 | - | - | - | - | 20 | predicted (travel demand) |
| 148 | Cincinnati | 3.33 | - | 8 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 149 | San Antonio | 3.32 | - | 5 | 1 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 150 | Girona | 1.97 | 51,072 | 7 | 1 | - | - | 20 | published, never ranked (may be uncrawled) |
| 151 | Chania | 3.30 | 47,379 | - | - | - | - | 20 | predicted (travel demand) |
| 152 | Fort Worth | 3.28 | - | 29 | - | 2 | - | 30 | published, never ranked (may be uncrawled) |
| 153 | Hilo | 3.27 | - | 9 | - | 2 | - | 10 | published, never ranked (may be uncrawled) |
| 154 | Delhi | 3.26 | 225,133 | 2 | 2 | - | - | 10 | published, never ranked (may be uncrawled) |
| 155 | Lansing | 3.25 | - | 2 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 156 | London | 2.80 | 718,291 | 57 | 46 | 2 | - | 100 | measured |
| 157 | Santiago | 3.25 | 111,647 | - | - | - | - | 100 | predicted (travel demand) |
| 158 | Stuttgart | 2.80 | 112,789 | 15 | 7 | 1 | - | 30 | measured |
| 159 | Leipzig | 2.15 | 121,319 | 31 | 19 | 4 | - | 30 | published, never ranked (may be uncrawled) |
| 160 | Madrid | 1.96 | 274,553 | 19 | 11 | 2 | - | 60 | published, never ranked (may be uncrawled) |
| 161 | Sarajevo | 3.15 | 205,074 | - | - | - | - | 30 | predicted (travel demand) |
| 162 | Krakow | 2.09 | 140,824 | 38 | 11 | 3 | 198 | 30 | published, never ranked (may be uncrawled) |
| 163 | Lucerne | 3.10 | 66,356 | - | - | - | - | 20 | predicted (travel demand) |
| 164 | Miami | 2.37 | 278,558 | 19 | 1 | 2 | 15 | 30 | published, never ranked (may be uncrawled) |
| 165 | Malmo | 3.07 | 103,940 | - | - | - | - | 30 | predicted (travel demand) |
| 166 | Lille | 3.06 | 73,435 | - | - | - | - | 20 | predicted (travel demand) |
| 167 | Cologne | 3.04 | 191,812 | 5 | - | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 168 | Tulsa | 3.01 | - | 2 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 169 | Corsica | 3.00 | - | - | - | - | - | 30 | predicted (travel demand) |
| 170 | Mechelen | 2.93 | 20,707 | - | - | - | - | 20 | predicted (travel demand) |
| 171 | The Hague | 1.49 | 236,723 | 26 | 4 | 5 | 166 | 30 | published, never ranked (may be uncrawled) |
| 172 | Turin | 1.49 | 147,456 | 12 | 11 | 2 | 30 | 30 | published, never ranked (may be uncrawled) |
| 173 | Regensburg | 2.80 | 51,930 | 8 | 1 | 1 | 3 | 20 | measured |
| 174 | Chiang Mai | 2.85 | 66,541 | 3 | 3 | - | 2 | 60 | published, never ranked (may be uncrawled) |
| 175 | Denver | 2.91 | - | 2 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 176 | Nuremberg | 1.94 | 161,614 | 20 | 8 | 2 | 37 | 30 | published, never ranked (may be uncrawled) |
| 177 | Bilbao | 1.93 | 133,133 | 4 | 4 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 178 | Philadelphia | 2.67 | 405,294 | 14 | 5 | - | - | 60 | published, never ranked (may be uncrawled) |
| 179 | Athens | 2.80 | 235,429 | 13 | 8 | 2 | - | 30 | measured |
| 180 | Trieste | 1.43 | 117,233 | 36 | 2 | 3 | 43 | 20 | published, never ranked (may be uncrawled) |
| 181 | San Jose | 2.85 | - | 2 | - | - | - | 60 | published, never ranked (may be uncrawled) |
| 182 | Groningen | 1.42 | 31,401 | 17 | 5 | 2 | 76 | 20 | published, never ranked (may be uncrawled) |
| 183 | Helsinki | 2.25 | 148,908 | 12 | 3 | 1 | 13 | 30 | published, never ranked (may be uncrawled) |
| 184 | Poznan | 1.89 | 65,666 | 10 | - | 1 | 397 | 30 | published, never ranked (may be uncrawled) |
| 185 | Sacramento | 2.83 | - | 2 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 186 | Rio de Janeiro | 2.80 | 279,431 | 6 | - | - | - | 100 | measured |
| 187 | York | 2.80 | 118,066 | 8 | 6 | 1 | - | 20 | measured |
| 188 | Milwaukee | 2.66 | - | 6 | - | 1 | 2 | 30 | published, never ranked (may be uncrawled) |
| 189 | Gdansk | 1.82 | 4,908 | 11 | 6 | 1 | 305 | 30 | published, never ranked (may be uncrawled) |
| 190 | Bled | 2.72 | 13,126 | - | - | - | - | 10 | predicted (travel demand) |
| 191 | Hamburg | 2.57 | 191,221 | 6 | 5 | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 192 | Maastricht | 1.34 | 47,763 | 16 | 1 | 2 | 135 | 20 | published, never ranked (may be uncrawled) |
| 193 | Utrecht | 1.32 | 67,963 | 30 | 7 | 2 | 339 | 30 | published, never ranked (may be uncrawled) |
| 194 | Syracuse | 1.75 | 102,833 | - | - | - | - | 20 | predicted (travel demand) |
| 195 | Oahu | 2.61 | - | 32 | 3 | 4 | - | 30 | published, never ranked (may be uncrawled) |
| 196 | Seoul | 2.41 | 206,265 | 8 | 3 | 1 | - | 100 | published, never ranked (may be uncrawled) |
| 197 | Mexico City | 2.49 | 566,583 | 10 | 3 | - | - | 100 | published, never ranked (may be uncrawled) |
| 198 | Cartagena | 2.58 | 65,066 | - | - | - | - | 30 | predicted (travel demand) |
| 199 | Atlanta | 2.57 | - | 12 | 1 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 200 | Padua | 1.36 | 54,592 | 14 | 8 | 1 | 12 | 20 | published, never ranked (may be uncrawled) |
| 201 | Budapest | 2.42 | 283,807 | 13 | 2 | 3 | - | 60 | published, never ranked (may be uncrawled) |
| 202 | Bern | 2.51 | 90,627 | - | - | - | - | 20 | predicted (travel demand) |
| 203 | Bali | 2.49 | - | 5 | 1 | - | - | 60 | published, never ranked (may be uncrawled) |
| 204 | Nice | 2.46 | 136,877 | 11 | 1 | 2 | - | 30 | published, never ranked (may be uncrawled) |
| 205 | Valletta | 2.45 | 84,342 | - | - | - | - | 10 | predicted (travel demand) |
| 206 | Cleveland | 2.44 | - | 5 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 207 | Faro | 1.62 | 55,645 | - | - | - | - | 20 | predicted (travel demand) |
| 208 | Tallinn | 1.62 | 124,888 | 9 | 2 | 2 | 42 | 30 | published, never ranked (may be uncrawled) |
| 209 | Vancouver | 2.37 | 351,552 | 7 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 210 | Capri | 1.60 | - | - | - | - | - | 10 | predicted (travel demand) |
| 211 | Lyon | 1.60 | 136,951 | 34 | 5 | 6 | 178 | 30 | published, never ranked (may be uncrawled) |
| 212 | Zurich | 1.59 | 140,788 | 6 | 1 | - | 26 | 30 | published, never ranked (may be uncrawled) |
| 213 | Brno | 1.58 | 63,714 | 8 | 2 | 2 | 34 | 30 | published, never ranked (may be uncrawled) |
| 214 | Kilkenny | 1.55 | 34,550 | - | - | - | - | 10 | predicted (travel demand) |
| 215 | Cusco | 2.35 | 87,732 | - | - | - | - | 30 | predicted (travel demand) |
| 216 | Limerick | 1.57 | 90,379 | - | - | - | - | 20 | predicted (travel demand) |
| 217 | Mumbai | 2.34 | 319,236 | 2 | 2 | - | - | 10 | published, never ranked (may be uncrawled) |
| 218 | Trier | 1.56 | 69,369 | - | - | - | 154 | 20 | predicted (travel demand) |
| 219 | Turku | 2.31 | - | 1 | 1 | - | - | 20 | published, never ranked (may be uncrawled) |
| 220 | Aix-en-Provence | 2.26 | 64,524 | - | - | - | - | 20 | predicted (travel demand) |
| 221 | Manchester | 2.26 | 316,438 | 5 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 222 | Pisa | 1.46 | 52,174 | 4 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 223 | Nashville | 2.23 | - | 8 | 1 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 224 | New Orleans | 2.21 | 256,232 | 9 | 9 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 225 | Istanbul | 1.90 | 333,027 | 25 | 19 | 2 | - | 100 | published, never ranked (may be uncrawled) |
| 226 | Hanoi | 2.15 | 117,396 | 3 | 1 | - | - | 100 | published, never ranked (may be uncrawled) |
| 227 | Ann Arbor | 2.14 | - | 3 | - | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 228 | Hong Kong | 1.40 | 689,212 | 22 | 6 | 2 | 505 | 100 | measured |
| 229 | Nijmegen | 1.05 | 42,338 | 20 | 1 | 3 | 159 | 20 | published, never ranked (may be uncrawled) |
| 230 | Cairo | 2.09 | 176,137 | 1 | 1 | - | - | 100 | published, never ranked (may be uncrawled) |
| 231 | Taipei | 2.09 | 143,193 | 4 | - | - | - | 60 | published, never ranked (may be uncrawled) |
| 232 | Adelaide | 2.04 | 139,166 | 3 | 1 | - | - | 60 | published, never ranked (may be uncrawled) |
| 233 | Hiroshima | 1.39 | 129,791 | 33 | 6 | 2 | - | 60 | published, never ranked (may be uncrawled) |
| 234 | Salamanca | 1.37 | 47,897 | 4 | 1 | 1 | 1 | 20 | published, never ranked (may be uncrawled) |
| 235 | La Gomera | 1.37 | - | - | - | - | - | 10 | predicted (travel demand) |
| 236 | Tilburg | 1.03 | - | 17 | - | 3 | 86 | 20 | published, never ranked (may be uncrawled) |
| 237 | Ischia | 1.32 | - | - | - | - | 2 | 20 | predicted (travel demand) |
| 238 | Alkmaar | 1.01 | - | 11 | - | 2 | 79 | 20 | published, never ranked (may be uncrawled) |
| 239 | Oslo | 1.76 | 181,113 | 6 | 5 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 240 | Albuquerque | 1.96 | - | 1 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 241 | Izmir | 1.88 | 69,826 | - | - | - | - | 60 | predicted (travel demand) |
| 242 | Como | 0.96 | 82,645 | 9 | 3 | 1 | 23 | 20 | published, never ranked (may be uncrawled) |
| 243 | Wroclaw | 1.27 | 123,894 | 5 | 1 | 1 | 121 | 30 | published, never ranked (may be uncrawled) |
| 244 | Buenos Aires | 1.83 | 333,331 | 5 | 2 | - | - | 60 | published, never ranked (may be uncrawled) |
| 245 | Minneapolis | 1.88 | - | 4 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 246 | Hilversum | 0.93 | - | 6 | 5 | 1 | 122 | 20 | published, never ranked (may be uncrawled) |
| 247 | Bucharest | 1.84 | 136,836 | 4 | - | 1 | - | 60 | published, never ranked (may be uncrawled) |
| 248 | Hobart | 1.23 | 81,734 | 11 | 4 | 2 | 455 | 20 | published, never ranked (may be uncrawled) |
| 249 | Austin | 1.82 | 226,631 | 12 | 5 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 250 | Stirling | 1.78 | 43,558 | - | - | - | - | 10 | predicted (travel demand) |
| 251 | Baltimore | 1.77 | - | 5 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 252 | Christchurch | 1.21 | 104,874 | 6 | 2 | 1 | 466 | 30 | published, never ranked (may be uncrawled) |
| 253 | Sardinia | 0.97 | - | 7 | 5 | - | 10 | 60 | published, never ranked (may be uncrawled) |
| 254 | Auckland | 1.17 | 152,056 | 5 | 3 | - | 977 | 60 | published, never ranked (may be uncrawled) |
| 255 | Dijon | 1.72 | 43,526 | - | - | - | - | 20 | predicted (travel demand) |
| 256 | Annecy | 1.69 | 56,859 | - | - | - | - | 20 | predicted (travel demand) |
| 257 | Cagliari | 0.92 | 51,351 | 14 | 1 | 2 | 14 | 20 | published, never ranked (may be uncrawled) |
| 258 | Cambridge | 1.65 | 97,974 | 11 | 1 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 259 | Middletown | 1.64 | - | - | - | - | - | 10 | predicted (travel demand) |
| 260 | Liverpool | 1.61 | 248,189 | 4 | 2 | - | - | 30 | published, never ranked (may be uncrawled) |
| 261 | Shanghai | 1.59 | 277,140 | 2 | 2 | - | - | 100 | published, never ranked (may be uncrawled) |
| 262 | Mostar | 1.58 | 63,907 | - | - | - | - | 20 | predicted (travel demand) |
| 263 | Reykjavik | 1.38 | 166,789 | 4 | 3 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 264 | Quebec City | 1.01 | 124,358 | 6 | - | 1 | 494 | 30 | published, never ranked (may be uncrawled) |
| 265 | Savannah | 1.52 | 128,162 | 4 | 2 | - | - | 20 | published, never ranked (may be uncrawled) |
| 266 | Gothenburg | 1.49 | 119,991 | 5 | 1 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 267 | Delft | 0.74 | 31,293 | 12 | - | 1 | 60 | 20 | published, never ranked (may be uncrawled) |
| 268 | Cork | 0.97 | 101,405 | 13 | 1 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 269 | Malta | 1.45 | - | 1 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 270 | Parma | 0.80 | 40,425 | 5 | - | 1 | 7 | 20 | published, never ranked (may be uncrawled) |
| 271 | Beijing | 1.43 | 269,737 | 7 | 1 | - | - | 100 | published, never ranked (may be uncrawled) |
| 272 | Thessaloniki | 1.42 | 180,145 | 4 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 273 | Bruges | 1.40 | 106,902 | 4 | - | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 274 | Galway | 0.91 | 88,162 | 1 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 275 | Alicante | 0.67 | 77,454 | 21 | 3 | 2 | 44 | 30 | published, never ranked (may be uncrawled) |
| 276 | Amersfoort | 0.67 | - | 21 | 1 | 2 | 181 | 20 | published, never ranked (may be uncrawled) |
| 277 | Sapporo | 0.88 | 88,633 | 6 | 1 | - | - | 60 | published, never ranked (may be uncrawled) |
| 278 | Antalya | 1.31 | 70,688 | - | - | - | - | 60 | predicted (travel demand) |
| 279 | Cardiff | 1.27 | - | 13 | 1 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 280 | Santa Fe | 1.29 | - | 3 | - | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 281 | Colmar | 1.28 | 45,517 | - | - | - | - | 20 | predicted (travel demand) |
| 282 | Madeira | 0.77 | - | 13 | 4 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 283 | Antwerp | 1.26 | 128,289 | 10 | 5 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 284 | Bodrum | 1.26 | 33,918 | - | - | - | - | 20 | predicted (travel demand) |
| 285 | Riga | 1.23 | 108,918 | 5 | 2 | - | - | 30 | published, never ranked (may be uncrawled) |
| 286 | Nafplio | 1.24 | 31,193 | - | - | - | - | 10 | predicted (travel demand) |
| 287 | Lausanne | 1.23 | 68,242 | 8 | 1 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 288 | Oxford | 1.21 | 111,583 | 8 | 2 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 289 | Evora | 0.78 | 15,345 | - | - | - | - | 20 | predicted (travel demand) |
| 290 | Genoa | 0.66 | 145,206 | 13 | 3 | 1 | 10 | 30 | published, never ranked (may be uncrawled) |
| 291 | Nagoya | 0.79 | 83,437 | 6 | 2 | - | 1 | 60 | published, never ranked (may be uncrawled) |
| 292 | Cyprus | 1.18 | - | 15 | - | - | - | 60 | published, never ranked (may be uncrawled) |
| 293 | Palma de Mallorca | 0.71 | 84,075 | 6 | 2 | 1 | 8 | 30 | published, never ranked (may be uncrawled) |
| 294 | Maui | 1.17 | - | 5 | 2 | - | - | 20 | published, never ranked (may be uncrawled) |
| 295 | Bergamo | 0.57 | 52,933 | 9 | 1 | 1 | 17 | 20 | published, never ranked (may be uncrawled) |
| 296 | Bordeaux | 0.76 | 156,201 | 10 | - | 2 | 211 | 30 | published, never ranked (may be uncrawled) |
| 297 | Menorca | 0.73 | - | 6 | - | - | 2 | 20 | published, never ranked (may be uncrawled) |
| 298 | Zaragoza | 0.73 | 87,580 | 7 | - | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 299 | Toulouse | 0.73 | 112,721 | 10 | - | 1 | 34 | 30 | published, never ranked (may be uncrawled) |
| 300 | Leiden | 0.54 | 33,227 | 19 | 6 | 1 | 129 | 20 | published, never ranked (may be uncrawled) |
| 301 | Okinawa | 0.71 | 24,466 | 6 | - | - | 1 | 30 | published, never ranked (may be uncrawled) |
| 302 | Braga | 0.62 | 34,522 | 8 | 1 | 1 | 8 | 20 | published, never ranked (may be uncrawled) |
| 303 | Apeldoorn | 0.53 | - | 8 | - | 2 | 80 | 20 | published, never ranked (may be uncrawled) |
| 304 | Dubrovnik | 0.99 | 119,586 | 4 | 4 | - | 2 | 10 | published, never ranked (may be uncrawled) |
| 305 | Belfast | 1.04 | 224,315 | 8 | 3 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 306 | Split | 0.97 | 132,399 | 6 | 4 | 1 | 2 | 20 | published, never ranked (may be uncrawled) |
| 307 | Haarlem | 0.50 | 33,960 | 21 | 1 | 2 | 277 | 20 | published, never ranked (may be uncrawled) |
| 308 | Azores | 0.65 | - | 7 | 4 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 309 | Sorrento | 0.49 | 40,049 | 7 | - | 1 | 20 | 10 | published, never ranked (may be uncrawled) |
| 310 | Catania | 0.57 | 58,252 | 5 | 5 | 1 | 5 | 30 | published, never ranked (may be uncrawled) |
| 311 | Kanazawa | 0.63 | 25,778 | 7 | 2 | 1 | 2 | 30 | published, never ranked (may be uncrawled) |
| 312 | Oaxaca | 0.95 | 72,955 | - | - | - | - | 60 | predicted (travel demand) |
| 313 | Nantes | 0.96 | 67,689 | 1 | 1 | - | - | 30 | published, never ranked (may be uncrawled) |
| 314 | Venlo | 0.48 | - | 7 | - | 1 | 144 | 20 | published, never ranked (may be uncrawled) |
| 315 | Innsbruck | 0.63 | 58,742 | 6 | - | 1 | 39 | 20 | published, never ranked (may be uncrawled) |
| 316 | Arnhem | 0.46 | 31,478 | 32 | 1 | 3 | 202 | 20 | published, never ranked (may be uncrawled) |
| 317 | Rothenburg ob der Tauber | 0.77 | 39,879 | 5 | 1 | 1 | 8 | 10 | published, never ranked (may be uncrawled) |
| 318 | Lucca | 0.45 | 52,271 | 16 | 3 | 1 | 27 | 20 | published, never ranked (may be uncrawled) |
| 319 | Luxembourg City | 0.60 | 64,851 | 10 | 6 | 2 | 18 | 20 | published, never ranked (may be uncrawled) |
| 320 | Crete | 0.86 | - | 4 | 3 | - | - | 30 | published, never ranked (may be uncrawled) |
| 321 | Kotor | 0.86 | 48,982 | 1 | - | - | - | 10 | published, never ranked (may be uncrawled) |
| 322 | Segovia | 0.54 | 30,968 | 6 | - | 1 | 5 | 20 | published, never ranked (may be uncrawled) |
| 323 | Brighton | 0.85 | 114,108 | 9 | 4 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 324 | Busan | 0.83 | 94,737 | 2 | - | - | - | 60 | published, never ranked (may be uncrawled) |
| 325 | Cape Town | 0.82 | 199,169 | 1 | - | - | - | 60 | published, never ranked (may be uncrawled) |
| 326 | Belgrade | 0.83 | 178,116 | 5 | 4 | - | - | 60 | published, never ranked (may be uncrawled) |
| 327 | Kandy | 0.78 | 24,159 | 2 | 1 | - | - | 20 | published, never ranked (may be uncrawled) |
| 328 | Bath | 0.77 | 144,950 | 9 | 2 | 2 | - | 20 | published, never ranked (may be uncrawled) |
| 329 | Potsdam | 0.51 | 51,727 | 18 | 9 | 3 | 16 | 20 | published, never ranked (may be uncrawled) |
| 330 | Sao Paulo | 0.74 | 911 | 1 | - | - | - | 100 | published, never ranked (may be uncrawled) |
| 331 | Trento | 0.38 | 56,455 | 10 | 2 | 1 | 20 | 20 | published, never ranked (may be uncrawled) |
| 332 | Heidelberg | 0.67 | 75,837 | 10 | 2 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 333 | Sintra | 0.37 | 46,889 | 8 | 5 | 1 | 6 | 30 | published, never ranked (may be uncrawled) |
| 334 | Ibiza | 0.46 | - | 1 | - | - | 4 | 20 | published, never ranked (may be uncrawled) |
| 335 | Modena | 0.44 | 51,698 | 5 | 1 | 1 | 3 | 20 | published, never ranked (may be uncrawled) |
| 336 | Den Bosch | 0.36 | 39,682 | 11 | - | 1 | 118 | 20 | published, never ranked (may be uncrawled) |
| 337 | Ronda | 0.42 | 51,510 | 10 | - | - | 10 | 10 | published, never ranked (may be uncrawled) |
| 338 | Assen | 0.35 | - | 9 | - | 2 | 66 | 20 | published, never ranked (may be uncrawled) |
| 339 | Heerlen | 0.35 | - | 8 | - | 2 | 53 | 20 | published, never ranked (may be uncrawled) |
| 340 | Kamakura | 0.44 | 33,492 | 7 | 1 | - | - | 20 | published, never ranked (may be uncrawled) |
| 341 | Zwolle | 0.35 | - | 15 | 4 | 3 | 58 | 20 | published, never ranked (may be uncrawled) |
| 342 | Inverness | 0.69 | 92,195 | 1 | - | - | - | 10 | published, never ranked (may be uncrawled) |
| 343 | Corfu | 0.68 | 139,334 | 8 | - | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 344 | Coimbra | 0.36 | 34,962 | 6 | - | - | 5 | 20 | published, never ranked (may be uncrawled) |
| 345 | Cordoba | 0.41 | 74,675 | 17 | - | 2 | 3 | 30 | published, never ranked (may be uncrawled) |
| 346 | Gran Canaria | 0.42 | - | 10 | 4 | 1 | - | 30 | published, never ranked (may be uncrawled) |
| 347 | Hallstatt | 0.50 | 47,271 | 8 | 2 | - | 4 | 10 | published, never ranked (may be uncrawled) |
| 348 | Deventer | 0.31 | - | 12 | - | 1 | 213 | 20 | published, never ranked (may be uncrawled) |
| 349 | Guimaraes | 0.32 | 26,203 | 10 | - | 1 | 19 | 20 | published, never ranked (may be uncrawled) |
| 350 | Hoorn | 0.30 | - | 12 | - | 2 | 52 | 20 | published, never ranked (may be uncrawled) |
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
| 363 | Yakushima | 0.28 | - | 4 | 2 | - | 1 | 10 | published, never ranked (may be uncrawled) |
| 364 | Matera | 0.25 | 67,033 | 4 | - | - | 2 | 20 | published, never ranked (may be uncrawled) |
| 365 | Canterbury | 0.40 | 53,301 | 4 | 1 | 1 | - | 20 | published, never ranked (may be uncrawled) |
| 366 | Zadar | 0.38 | 71,549 | 1 | - | - | 1 | 20 | published, never ranked (may be uncrawled) |
| 367 | Ferrara | 0.21 | 27,490 | 6 | 3 | 1 | 7 | 20 | published, never ranked (may be uncrawled) |
| 368 | Toledo | 0.24 | 3,149 | - | - | - | - | 20 | predicted (travel demand) |
| 369 | Setubal | 0.19 | 22,582 | 10 | 5 | 2 | 13 | 20 | published, never ranked (may be uncrawled) |
| 370 | Anuradhapura | 0.32 | - | 1 | - | - | - | 20 | published, never ranked (may be uncrawled) |
| 371 | Caserta | 0.16 | 14,783 | 24 | - | 1 | 51 | 20 | published, never ranked (may be uncrawled) |
| 372 | Bamberg | 0.24 | 28,716 | 11 | 6 | 1 | 15 | 20 | published, never ranked (may be uncrawled) |
| 373 | Newark | 0.29 | - | - | - | - | - | 10 | predicted (travel demand) |
| 374 | Assisi | 0.17 | 30,278 | 6 | 1 | 2 | 6 | 10 | published, never ranked (may be uncrawled) |
| 375 | Stratford-upon-Avon | 0.27 | 68,555 | 2 | - | - | - | 10 | published, never ranked (may be uncrawled) |
| 376 | La Palma | 0.17 | - | 4 | 2 | - | - | 20 | published, never ranked (may be uncrawled) |
| 377 | Oss | 0.11 | - | 5 | - | - | 48 | 20 | published, never ranked (may be uncrawled) |
| 378 | Queenstown | 0.16 | 36,672 | - | - | - | - | 10 | predicted (travel demand) |
| 379 | San Juan | 0.15 | - | - | - | - | - | 10 | predicted (travel demand) |
| 380 | Windsor | 0.13 | 30,452 | 2 | - | - | - | 10 | published, never ranked (may be uncrawled) |
| 381 | Halifax | 0.08 | - | - | - | - | - | 30 | predicted (travel demand) |
| 382 | Memphis | 0.08 | - | - | - | - | - | 30 | predicted (travel demand) |
| 383 | George Town | 0.07 | 36,080 | 1 | - | - | - | 30 | published, never ranked (may be uncrawled) |
| 384 | Allentown | 0.06 | - | 1 | - | - | 3 | 20 | published, never ranked (may be uncrawled) |
| 385 | Buffalo | 0.04 | - | 1 | - | - | - | 10 | published, never ranked (may be uncrawled) |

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

