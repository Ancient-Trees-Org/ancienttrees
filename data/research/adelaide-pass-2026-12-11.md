# Adelaide verify pass, 2026-12-11 (Sonnet), angle: NRBT SA map points as pin evidence

Delivered ads_004 to ads_013 (10 trees) in data/research/adelaide-verified.json. 24 lead rows added to data/leads/adelaide.json.

- ads_004 Kauri Pine, Botanic Garden (approximate; Park Lands Association trail guide, National Trust SA listing, iNaturalist 6 m). Girth conflict: register 6.35 m vs trail guide about 9 m, both recorded.
- ads_005 Queensland Bottle Tree, Australian Forest (CONFIRMED: register point plus iNaturalist 5 m and 9 m, 2024, plus trail guide naming the three-path junction).
- ads_006 Peppercorn at the main entrance (approximate; Trust listing, iNaturalist obs 6 days old).
- ads_007 Flooded Gum, ads_011 Hoop Pine, ads_012 New Caledonia Pine, ads_013 Red Cedar, Botanic Garden (flagged, register plus observations or Trust listing; ads_012 age derived from 1868 planting of the four avenue pines, presumption noted).
- ads_008 Giant Sequoia 1897 (Nicolle gallery, Belair NP, flagged), ads_009 Coast Redwood (four iNaturalist obs 2013 to 2026), Belair National Park (foot entry free).
- ads_010 Stone Pine, Brownhill Creek Recreation Park (flagged; Trust listing and register).

Method notes: iNaturalist API per point (radius 0.08 km, genus) is the cheap second source but Adelaide is thinly observed, most points had 0 or 1 casual observation. Botanic Garden second sources: Park Lands Association Park 11 trail guide (adelaide-parklands.asn.au), botanicgardens.sa.gov.au plan-your-visit page (hours, free). National Trust SA register read only as its search listing via WebFetch (84 Adelaide results with species and address).

Hosts: trusttrees.org.au individual tree pages and its search page time out for curl (exit 28); WebFetch reads the search list but timed out on a tree page. Nominatim returned [] for park names (Creswell Gardens, Brownhill Creek Recreation Park). botanicgardens.sa.gov.au adelaide-botanic-garden page carried no tree information. No other failures.

Not done: Trove, council significant tree registers, Mount Lofty Botanic Garden per-tree pages (self-guided walk PDFs exist at cdn.environment.sa.gov.au/botanicgardens/docs/Mount-Lofty-Botanic-Garden-self-guided-walk-*.pdf, unread), the City of Adelaide Urban Forest map, and pins for the Park Lands trees (leads).
