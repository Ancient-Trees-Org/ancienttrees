# Sydney verify pass 2, 2026-12-11 (Sonnet), angle: National Register of Big Trees as finding aid

Delivered syd_012 to syd_015 (all approximate, flagged): Children's Fig (RBG), Southern Live Oak at Musgrave Pond, Queens Park Moreton Bay fig, Grand Drive Port Jackson fig (Centennial Park). File: data/research/sydney-verified.json.

Best new source: Centennial Parklands' own senior arborist trail ("Pete's top 10 tree trail", 2019) and "Significant trees of Centennial Park" (2023). Live URLs on centennialparklands.com.au now 301 to a generic greatersydneyparklands.nsw.gov.au page; read via web.archive.org/web/2024/<url> with curl. The trail is about 1.65 km, Queens Park north to Willow Pond, ten stops, a ready walk. RBG's "Talking Plants" blog (Tim Entwisle, 2009/2010) is the owner's own source for the Children's Fig.

Register: listing pages (listing_view.php, tree_register_view_set.php) answer 302 with empty body to curl, with and without cookie jar (two tries). Figures for listing 347 were seen quoted on the RBG blog page, so recorded from there.

Pins: no tree-level coordinate for any of the four. iNaturalist (Ficus macrophylla near Farm Cove, Quercus virginiana near the park), Commons geosearch, Nominatim (does not know Musgrave Pond or Children's Fig) and Garden Explorer all gave nothing usable. Overpass: kumi mirror answers with a runtime error (no database). Coordinates delivered are garden or park level, approximate, and stated as such. These need a geotagged photo or a walk before they are findable by pin; the writer can only use recognition lines.

Hosts: nationalregisterofbigtrees.com.au (302, empty, curl); centennialparklands.com.au (301 to generic page, Wayback works); maptest2.environment.nsw.gov.au (ArcGIS service answers, base-map layers only); overpass.kumi.systems (runtime error, no DB). No new hangs.

Not done: Royal National Park bangalay, Kurnell, Woollahra kauri, Chatswood hoop pine, N. Parramatta red gum (searches found no second source naming a tree); RBG six-tree list (no source naming individual trees). All in data/leads/sydney.json.
