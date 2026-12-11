# Perth verify pass, 2026-12-11 (Sonnet), angle: NRBT WA map points as pin evidence

Delivered per_008 and per_009 (2 trees) in data/research/perth-verified.json. 13 lead rows added to data/leads/perth.json. A thin yield by design: the pass kept to the evidence rules rather than padding.

- per_008 Old Observatory Moreton Bay figs, 4 Havelock Street, West Perth (flagged, approximate, small site 50 m). One source: National Trust WA register listing (State significance, 1896 planting with the Observatory, diameter 3 m for the pair, 17 m, access unrestricted). Pin is the OSM building point. inHerit unreadable.
- per_009 Ceremonial Walk river red gum, Kings Park (flagged, approximate). NRBT point plus two casual iNaturalist observations of the species within about 12 m (2025 one about 1 m). Identity with the Queen's Tree (planted 1954) NOT established.

Method findings:
- Of the 14 NRBT Perth points, 5 share one coordinate on Fraser Avenue, Kings Park (fig 14.4 m girth, stone pine, Canary Island pine, lemon gum, listings 325 to 328): place points, not tree points, and no second source. Three sit on Ceremonial Walk (river red gum, peppermint, date palm; listings 322 to 324) and are tree-level to about 20 m.
- trusttrees.org.au individual tree pages load with plain curl from this Mac (url pattern /tree/WA/<Suburb>/<address_underscored>); the search page works through WebFetch and lists 10 Perth rows; it gave no measurements. A Trust listing names species, diameter, height, age, access and statement of significance.
- iNaturalist per-point checks (radius 80 m, species) returned nothing for most points; Perth is thinly observed.
- Kings Park Tree Trail PDF (bgpa) is a map only; no tree facts. bgpa.wa.gov.au/memorials names Fraser Avenue's 1898 red-flowering gums and 1938 lemon-scented gums, the Tobruk fig and honour avenues.
- City of Vincent Trees of Significance inventory (March 2023 PDF, vincent.wa.gov.au) is a species and address list only: Robertson Park Reserve Moreton Bay Fig and Red Ironbark, Highgate; Perth Oval front gates date palm; Keith Frame Reserve jarrah. No sizes or coordinates; a possible next pass.
- Blocked or dead found: Fred Jacoby Park oak, Mundaring, fell in a storm 16 January 2024 (lead row says never ship).

Failed hosts: inherit.dplh.wa.gov.au (500 errors and curl exit 000 on Details and PrintSingleRecord pages, WebFetch 500); monumentaustralia.org.au (DNS does not resolve for curl or WebFetch; Queen's and Duke's Tree text came only via search summary); en.wikipedia.org Old_Observatory,_Perth (404, wrong title); wikiwand (403); nominatim search for "1076 Hay Street" returned empty and once a Fastly 503.

Not done: City of Perth, Fremantle, Subiaco, Nedlands, Swan significant-tree registers (only a Fremantle Kings Square engagement page seen), Trove, Vincent's Robertson Park fig, Guildford beyond per_007, Hay Street fig pin.
