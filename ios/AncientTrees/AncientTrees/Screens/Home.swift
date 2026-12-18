// Home: the website's homepage, on a phone.
//
// Renamed from Explore on 2026-08-20 (Hidde: "Home - this is the explore page -
// based on our homepage on the website ... really try and recreate the web
// homepage experience here"). It is the second tab, not the first, and that is
// the one thing of his proposal I did not take: the website opens on
// inspiration because it does not know where you are, and the app does. Opening
// on anything but the map would be copying the website onto a device that can
// do better. PRODUCT_IA.md's own reason for moving the map OFF the homepage was
// that a sparse WORLD map advertises incompleteness, and that reason does not
// transfer to a map that opens on your street.
//
// The order follows PRODUCT_IA.md's homepage order, with one deliberate
// omission. The website's second block is the four verbs explained as sections;
// in the app the verbs ARE the tab bar, so repeating them here is exactly the
// duplication that document warns about ("tighten, never duplicate").
//
// Browse, rebuilt on 2026-08-20 as shelves rather than as a settings list.
//
// It was a `List`: season rows, walk rows, city rows, all in Apple's default
// inset-grouped style, which is the look of the Settings app and reads as a
// database with a nice font. Hidde's two notes were the same note twice: "it
// feels like im looking at apple settings", and "in explore please use rows
// like our favourite cities, best tree islands, stuff like that to inspire".
//
// So the screen is now shelves, the way AllTrails, Netflix and every browse
// screen worth the name is built: a horizontal row of cards under a large bold
// heading, where the pictures do the persuading and the heading says why these
// things are together.
//
// The headings are not invented here, which is the part that matters. The
// website has thirteen hand-curated collections with titles like "Trees Planted
// by Kings and Their Gardeners" and "The Ginkgos Worth a November Trip", and
// /api/browse.json has served them since 2026-08-19 to nobody at all. Writing
// new ones in the app would have meant inventing groupings with no editing
// behind them; using these means every shelf on this screen was decided by
// somebody looking at the trees.

import SwiftUI
import CoreLocation

struct HomeView: View {
    let catalogue: Catalogue
    let origin: (lat: Double, lng: Double)
    /// Whether `origin` is a fix or a fallback. See LocationOff.swift.
    @Environment(\.locationState) private var location
    @Environment(CatalogueStore.self) private var store
    @Environment(Navigator.self) private var navigator
    @Environment(Account.self) private var account
    @Environment(Nudge.self) private var nudge
    @Environment(Saved.self) private var saved
    @Environment(\.dynamicTypeSize) private var dynamicTypeSize
    @Environment(Units.self) private var units
    @State private var searching = false
    /// Where the search bar stands on screen, so the search opens on it.
    @State private var searchBarY: CGFloat?
    /// BACK FROM A RESULT IS THE RESULTS (release walk, 2026-11-25: Back from
    /// a tree found by search landed on Discover and the query was gone). The
    /// App Store's and Google Maps' search keep the list one Back away. What
    /// was typed is kept while the tree or species is open; when Discover
    /// shows again after it, the search opens on the same results.
    @State private var typed = ""
    @State private var backToResults: String?
    @State private var awayOnResult = false
    @State private var resumeQuery: String?
    /// QUICK RETURN (Hidde, 2026-10-12: "the convention is that it moves away
    /// but comes back once you scroll up again"). The header with the search
    /// field slides away while you read down and returns the moment you
    /// scroll up, wherever you are: Instagram's header and Safari's toolbar,
    /// the Android pattern named Quick Return (CONVENTIONS.md, "Discover's
    /// search field while scrolling").
    @State private var headerHidden = false
    @State private var headerHeight: CGFloat = 140
    /// Worked out once rather than on every redraw.
    ///
    /// These were computed properties, and each of them groups or sorts all
    /// 1,535 trees: the cities, the top species, the walks, what is at its best.
    /// SwiftUI re-evaluates a body constantly while a finger is on the screen,
    /// so scrolling Home meant re-grouping fifteen hundred trees per frame and
    /// the screen locked up. Hidde: "de app doet niks loop vast op homescherm
    /// kan niet scrollen."
    @State private var deck = Shelves()
    /// Discover's "New from visitors" row, from the server (NewFromVisitors).
    @State private var visitorRows: [NewFromVisitors.Row] = []
    @State private var visitorRowsFor: Bool?
    /// Discover's "Trending this month" shelf (Kit/Trending.swift).
    @State private var trending: [Tree] = []
    /// The catalogue version Trending was loaded for.
    @State private var trendingFor: String?
    /// Whether each server row has answered once this session: until then it
    /// stands as a placeholder of its final shape (CONVENTIONS.md "A row that
    /// loads from the server", 2026-11-29), never again after.
    @State private var trendingLoaded = false
    @State private var visitorsLoaded = false
    @State private var trendColumn: Int?

    struct Shelves {
        /// At their best now, photographed, nearest first: the shelf that opens
        /// the page since the season photograph went (2026-11-27).
        var best: [Tree] = []
        var cities: [(slug: String, name: String, country: String, count: Int)] = []
        /// The city you are standing in, for the ambassador row.
        var here: (slug: String, name: String)? = nil
        var countries: [(name: String, count: Int, photo: Tree?)] = []
        var islands: [(slug: String, name: String, country: String, count: Int)] = []
        var species: [(name: String, count: Int, photo: Tree?)] = []
        var records: [(label: String, tree: Tree, route: Route)] = []
        var lists: [(collection: TreeCollection, face: Tree)] = []
        /// Every photographed tree not already on the page, nearest first:
        /// the stream at the bottom that keeps going.
        var tail: [Tree] = []
    }

    private var month: Int { Calendar.current.component(.month, from: Date()) }

    /// How far "at their best now" reaches with a real fix: a day by train or
    /// a short flight (Shelves.kt BEST_NOW_KM).
    static let bestNowKm = 1000.0

    private var cities: [(slug: String, name: String, country: String, count: Int)] { deck.cities }

    /// Rebuilt when the catalogue changes under us, or when the map has moved
    /// somewhere far enough to change what is near.
    private func buildShelves() {
        var s = Shelves()
        // THE WEBSITE'S SHELF, in the website's order (feed `favourites`,
        // lib/favourites.ts), never every city by count (Hidde, 2026-10-02:
        // "Don't promote cities like Leeuwarden if they don't have a single
        // photo"). An older snapshot falls back to the cities that HAVE a face.
        let byCity = catalogue.citiesWithTrees
        func card(_ slug: String) -> (slug: String, name: String, country: String, count: Int)? {
            guard let trees = byCity[slug], let first = trees.first else { return nil }
            return (slug: slug, name: first.city, country: first.country, count: trees.count)
        }
        let favourites = catalogue.facets.favourites.compactMap(card)
        s.cities = !favourites.isEmpty ? favourites
            : byCity.keys.compactMap(card)
                .filter { catalogue.face(city: $0.slug) != nil }
                .sorted { $0.count > $1.count }

        // Distance once per tree, not once per comparison.
        let ranked = catalogue.trees
            .map { (tree: $0, km: $0.distanceKm(from: origin.lat, origin.lng)) }
            .sorted { $0.km < $1.km }

        // AT THEIR BEST NOW, on your half of the world (without a fix the
        // north, where most of the map is). NO SEASON PHOTOGRAPH ABOVE IT ANY
        // MORE (Hidde, 2026-11-27: "its too complicated i think we should just
        // get rid of it"): it only found a near tree from September to November
        // in the north, never in the south, and in winter drew one from
        // hundreds of kilometres. CONVENTIONS.md "Discover after the Feed tab".
        // NO WINTER SHAPE, NOTHING FAR (Hidde, 2026-12-08, "Ja, bouw het",
        // after December opened with four bare oaks and limes 500 to 600 km
        // from Baarn): a bare silhouette stays on the tree's page but is not
        // "at its best now" when every deciduous tree is bare, and with a real
        // fix only trees within `bestNowKm` count. Under three, the row goes
        // (the view's own `count >= 3`). Shelves.kt carries the same rule.
        let south = location.known && origin.lat < 0
        s.best = Array(ranked.filter {
            ($0.tree.bestTime?.months ?? []).contains(month) && ($0.tree.lat < 0) == south
                && $0.tree.photo != nil && $0.tree.seasonKey != "winter"
                && (!location.known || $0.km <= Self.bestNowKm)
        }.map(\.tree).prefix(6))

        // The city you are standing in, for its open ambassador seat. Only with
        // a real fix: the fallback is not anybody's city.
        if location.known, let t = catalogue.nearest(to: origin.lat, origin.lng, limit: 1, withinKm: 30).first?.tree {
            s.here = (t.citySlug, t.city)
            // THE CITY YOU ARE IN LEADS THE CITIES ROW (Hidde, 2026-10-13, on
            // Melbourne opening with Barcelona and Rome). Still only with a
            // photographed face, the 2026-10-02 rule for this row.
            if catalogue.face(city: t.citySlug)?.photo != nil, let c = card(t.citySlug) {
                s.cities.removeAll { $0.slug == c.slug }
                s.cities.insert(c, at: 0)
            }
        }

        s.countries = catalogue.countriesWithTrees
            .map { (name: $0.key, count: $0.value.count, photo: catalogue.face(country: $0.key)) }
            .filter { $0.photo?.photo != nil }
            .sorted { $0.count > $1.count }
        s.islands = catalogue.facets.islands.compactMap(card)
            .filter { catalogue.face(city: $0.slug)?.photo != nil }
        s.species = catalogue.speciesWithTrees
            .map { (name: $0.key, count: $0.value.count, photo: catalogue.face(species: $0.key)) }
            .filter { $0.photo?.photo != nil }
            .sorted { $0.count > $1.count }
            // 24, eight to a row across the three rows (Hidde, 2026-10-12:
            // "add some extra species ... so you can scroll more").
            .prefix(24).map { $0 }

        // THE RECORDS: the oldest, the thickest and the tallest, one tile each,
        // opening the full list. Oldest by the LOW end of the range, so a tree
        // claiming 200 to 800 years does not outrank one dated at 900.
        if let t = catalogue.trees.filter({ $0.photo != nil && ($0.ageMin ?? 0) > 0 })
            .max(by: { ($0.ageMin ?? 0) < ($1.ageMin ?? 0) }) {
            s.records.append((t.shownAgeShort.map { String(localized: "Oldest · \($0)") } ?? String(localized: "Oldest", comment: "tile: the oldest trees"), t, .index(.oldest)))
        }
        func first(_ slug: String) -> (TreeCollection, Tree)? {
            guard let c = catalogue.collections.first(where: { $0.slug == slug }),
                  let t = catalogue.trees(of: c).first(where: { $0.photo != nil }) else { return nil }
            return (c, t)
        }
        if let r = first("thickest-trees") {
            let (c, t) = r
            let label = t.girthCm.map { g -> String in
                let m = Double(g) / 100
                let size = m >= 10 ? String(format: String(localized: "%.0f m"), m) : String(format: String(localized: "%.1f m"), m)
                return String(localized: "Thickest · \(size)")
            } ?? String(localized: "Thickest", comment: "tile: the thickest trees")
            s.records.append((label, t, .collection(c.slug)))
        }
        if let r = first("tallest-trees") { s.records.append((String(localized: "Tallest", comment: "tile: the tallest trees"), r.1, .collection(r.0.slug))) }

        // LISTS WITH AN OPINION: the hand-made collections, the ones in season
        // first. The generated rankings are already The records.
        let generated: Set<String> = ["tallest-trees", "thickest-trees", "trees-older-than-400-years",
                                      "the-oldest-tree-in-every-country-we-map"]
        s.lists = catalogue.collections.enumerated()
            .filter { !generated.contains($0.element.slug) }
            .compactMap { pair -> (Int, TreeCollection, Tree)? in
                let (i, c) = pair
                guard let id = c.face, let t = catalogue.tree(id), t.photo != nil else { return nil }
                return (i, c, t)
            }
            .sorted { a, b in
                let ia = (a.1.months ?? []).contains(month), ib = (b.1.months ?? []).contains(month)
                return ia == ib ? a.0 < b.0 : ia
            }
            // One face per photograph: two lists fronted by the same yew side by
            // side read as a mistake, so a list whose face is taken is skipped.
            .reduce(into: [(collection: TreeCollection, face: Tree)]()) { out, l in
                if out.count < 12, !out.contains(where: { $0.face.id == l.2.id }) {
                    out.append((collection: l.1, face: l.2))
                }
            }

        // MORE TREES NEAR YOU, the stream that keeps going (Hidde, 2026-10-10:
        // "more trees near you at the end is perfect"): every photographed tree
        // not already on the page, nearest first.
        var shown = Set(s.best.map(\.id))
        s.tail = ranked.map(\.tree).filter { $0.photo != nil && !shown.contains($0.id) }
        deck = s
    }

    var body: some View {
        ScrollViewReader { proxy in
        ScrollView {
            // NOT LAZY (Hidde, 2026-11-09, build 41: the ambassador row did
            // nothing). On a real iPhone a LazyVStack threw the row away and
            // rebuilt it, and its .sheet then never presented: logged on his
            // phone, signingIn went true and nothing appeared. No simulator
            // showed it. The shelves inside are lazy themselves.
            VStack(alignment: .leading, spacing: 30) {
                // One view for the top anchor: .id on the shelves' tuple
                // would tag every shelf with it.
                VStack(alignment: .leading, spacing: 30) { shelves }.id("discover-top")
                growingCard
                tailShelf.id("discover-tail")
                Color.clear.frame(height: 90)        // clear of the floating tab bar
            }
            .padding(.top, 6)
        }
        .onScrollGeometryChange(for: CGFloat.self) { $0.contentOffset.y + $0.contentInsets.top } action: { old, new in
            let hide: Bool
            if new < headerHeight { hide = false }          // near the top: always there
            else if new > old + 1 { hide = true }           // reading down
            else if new < old - 1 { hide = false }          // any scroll back up
            else { return }
            if hide != headerHidden {
                withAnimation(.snappy(duration: 0.25)) { headerHidden = hide }
            }
        }
        // A section no argument can reach ships unseen: -discoverto=species
        // or -discoverto=tail scrolls there for the sweep (2026-10-10).
        // Tapping Discover while on Discover scrolls back up.
        .onChange(of: navigator.scrollToTop?.token) { _, _ in
            guard navigator.scrollToTop?.tab == 1 else { return }
            withAnimation(.snappy) { proxy.scrollTo("discover-top", anchor: .top) }
            headerHidden = false
        }
        .task {
            if let a = ProcessInfo.processInfo.arguments.first(where: { $0.hasPrefix("-discoverto=") }) {
                try? await Task.sleep(for: .seconds(1.5))
                // The trending shelf arrives from the server, later.
                for _ in 0..<40 where a.hasSuffix("trending") && trending.isEmpty {
                    try? await Task.sleep(for: .seconds(0.5))
                }
                proxy.scrollTo("discover-" + a.dropFirst(12), anchor: .top)
            }
        }
        }
        // PINNED WITH safeAreaInset, not with a pinned Section (Hidde,
        // 2026-08-26: "stikcy search bovenaan op explore on scroll"). The
        // Section version compiled and then took the whole screen down on
        // launch, which the sweep caught as a photograph of the home screen;
        // this is the mechanism iOS uses for its own pinned bars, it does not
        // touch the shelves at all, and the scroll view gets the inset for
        // free so nothing hides under it.
        .safeAreaInset(edge: .top, spacing: 0) {
            VStack(alignment: .leading, spacing: 20) {
                    HStack(alignment: .firstTextBaseline) {
                        Text("Discover")
                            .font(.screenTitle)
                            .foregroundStyle(Brand.ink)
                        Spacer(minLength: 8)
                        // THE BELL (Hidde, 2026-11-22, "voor nu is het ok"):
                        // the hearts on your photographs, Screens/Activity.swift.
                        // Strava's and Instagram's place, top right of the
                        // first screen with other people's news.
                    }
                    // The map's bar exactly (SearchBar in MapSearch.swift).
                    Button { SearchBar.open { searching = true } } label: {
                        HStack(spacing: SearchBar.gap) {
                            Image(systemName: "magnifyingglass")
                                .font(SearchBar.icon)
                                .foregroundStyle(Brand.ink)
                                .frame(width: SearchBar.iconWidth)
                            Text(Search.placeholder)
                                .font(SearchBar.text)
                                .foregroundStyle(Brand.inkSoft)
                                .lineLimit(1)
                            Spacer(minLength: 0)
                        }
                        .searchBarFace()
                    }
                    .buttonStyle(.plain)
                    .accessibilityIdentifier("explore-search")
                    .onGeometryChange(for: CGFloat.self) { $0.frame(in: .global).minY } action: { searchBarY = $0 }
            }
            .padding(.horizontal, 16)
            .padding(.top, 4)
            .padding(.bottom, 10)
            // Opaque, or the shelves show through it as ghost text, and up
            // under the status bar so nothing shows there either.
            .background(Brand.ground.ignoresSafeArea(edges: .top))
            .onGeometryChange(for: CGFloat.self) { $0.size.height } action: { headerHeight = $0 }
            .offset(y: headerHidden ? -(headerHeight + 80) : 0)
        }
        // While the header is away, the status bar keeps a solid strip so
        // the shelves do not run under the clock.
        .overlay(alignment: .top) {
            GeometryReader { g in
                Brand.ground
                    .frame(height: g.safeAreaInsets.top)
                    .offset(y: -g.safeAreaInsets.top)
            }
            .frame(height: 0)
            .opacity(headerHidden ? 1 : 0)
            .allowsHitTesting(false)
        }
        .brandGround()
        // Explore's list face, named the way its map face is ("explore-map"),
        // so a test can tell which face is showing without depending on a
        // shelf that sits below the fold on a small phone.
        .accessibilityIdentifier("explore-home")
        // No literal tab-label heading: the content is the heading. The empty
        // inline title keeps the bar (searchable lives in it) without the word
        // "Home" shouting over the hero.
        .toolbar(.hidden, for: .navigationBar)
        .accessibilityHidden(searching)
        .overlay {
            if searching {
            MapSearch(catalogue: catalogue, origin: origin, onPick: { hit in
                // A PLACE LANDS ON THE MAP, as the map's own search does
                // (Hidde, 2026-11-03: the same search went to two different
                // screens). A tree or a species is still its own page.
                switch hit {
                case .city, .country, .state: navigator.searchOnMap = SearchOnMap(hit: hit)
                case .species(let name): backToResults = typed; navigator.push = .species(name)
                case .tree(let t): backToResults = typed; TreeSource.mark("search"); navigator.push = .tree(t.id)
                // A town with none of our trees is a place on the MAP, where
                // its empty card and nearest tree wait (2026-10-25).
                case .place(let name, let lat, let lng, let span):
                    navigator.showPlaceOnMap = PlaceOnMap(name: name, lat: lat, lng: lng, span: span)
                // Somebody's profile, pushed; Back returns to the results.
                case .person(let id): backToResults = typed; navigator.push = .person(id)
                }
            }, resume: resumeQuery, onQuery: { typed = $0 }, fromY: searchBarY,
               onClose: { searching = false; resumeQuery = nil })
            }
        }
        .onChange(of: searching) { _, open in navigator.searchOpen = open }
        // Discover leaves for the picked tree or species: remember that, and
        // reopen the results when Discover is back on screen after it.
        .onDisappear { if backToResults != nil, !searching { awayOnResult = true } }
        .onAppear {
            guard awayOnResult, let q = backToResults else { return }
            awayOnResult = false
            backToResults = nil
            resumeQuery = q
            SearchBar.open { searching = true }
        }        .refreshable { await store.refresh() }
        // Rebuilt when the catalogue changes, and when a fix arrives or moves a
        // long way, because two shelves (walks, best in your country) depend
        // on where you are. A tenth of a degree is about ten kilometres.
        .task(id: "\(catalogue.version)|\(location.known)|\(Int(origin.lat * 10))|\(Int(origin.lng * 10))") { buildShelves() }
        // Asked again on a sign-in or out: the account id comes only to a
        // signed-in caller, so the names turn into links without a relaunch.
        // Once per sign-in state, not every time Discover comes back into view:
        // a reload on Back changed the row under the reader (BackKeepsPlaceWalk).
        .task(id: account.isSignedIn) {
            // -discoverloading holds both server rows as placeholders, for the
            // sweep's picture of the loading state (simctl cannot catch it).
            if ProcessInfo.processInfo.arguments.contains("-discoverloading") { return }
            if visitorRowsFor == account.isSignedIn, !visitorRows.isEmpty { return }
            visitorRowsFor = account.isSignedIn
            let rows = await NewFromVisitors.load(token: await account.freshToken(), known: { NewFromVisitors.known($0) { catalogue.tree($0) } })
            withAnimation(Self.arrive) { visitorRows = rows; visitorsLoaded = true }
        }
        .task(id: catalogue.version) {
            if ProcessInfo.processInfo.arguments.contains("-discoverloading") { return }
            // Once per catalogue, not every time Discover comes back into view:
            // a `.task` runs again on each return, and the row was fetched and
            // laid in again under the reader (Hidde, 2026-12-09).
            // A load that came back empty (offline, server error) is not
            // remembered, so the next appearance asks again.
            if trendingFor == catalogue.version { return }
            let t = await Trending.load(token: nil) { catalogue.tree($0) }
            if !t.isEmpty { trendingFor = catalogue.version }
            withAnimation(Self.arrive) { trending = t; trendingLoaded = true }
        }
        // The search's index, built once Discover has settled rather than on
        // the tap that opens the search.
        .task(id: catalogue.version) {
            try? await Task.sleep(for: .seconds(1.5))
            MapSearch.SearchCache.warm(catalogue)
        }
    }

    // MARK: - Trending this month (Hidde, 2026-11-26: "bouw maar gewoon"; Polarsteps' Verkennen)
    //
    // Polarsteps' "Trending deze maand": a numbered list three rows deep
    // that pages sideways a column at a time, the next column peeking in at
    // the right edge (CONVENTIONS.md "Trending this month"). Each row is a
    // TREE (Hidde, on the first design of places): a rounded square
    // photograph, its rank, the tree's name in bold with its place under it
    // in grey, and the row's menu. A row opens the tree's page.
    private static let trendThumb: CGFloat = 60
    /// Server content fades in where its placeholder stood.
    private static let arrive = Animation.easeOut(duration: 0.2)

    @ViewBuilder private var trendingShelf: some View {
        if trending.count >= 3 {
            let columns = stride(from: 0, to: trending.count, by: 3).map {
                Array(trending.enumerated())[$0..<min($0 + 3, trending.count)]
            }
            section(String(localized: "Trending this month")) {
                ScrollView(.horizontal, showsIndicators: false) {
                    LazyHStack(alignment: .top, spacing: 16) {
                        ForEach(columns.indices, id: \.self) { c in
                            VStack(alignment: .leading, spacing: 12) {
                                ForEach(columns[c], id: \.element.id) { trendRow($0.offset + 1, $0.element) }
                            }
                            // One column is the screen less the margin and
                            // the next column's peek, as in the reference.
                            .containerRelativeFrame(.horizontal) { w, _ in w - 16 - 16 - 44 }
                            .id(c)
                        }
                    }
                    .scrollTargetLayout()
                }
                // -trendingcolumn=N opens the shelf on column N, for the
                // sweep's screenshot of a swiped shelf (simctl cannot swipe).
                .scrollPosition(id: $trendColumn, anchor: .leading)
                .task {
                    if let a = ProcessInfo.processInfo.arguments.first(where: { $0.hasPrefix("-trendingcolumn=") }),
                       let n = Int(a.dropFirst(16)) {
                        try? await Task.sleep(for: .seconds(0.5))
                        trendColumn = n
                    }
                }
                .contentMargins(.horizontal, 16, for: .scrollContent)
                .scrollTargetBehavior(.viewAligned)
                .accessibilityIdentifier("discover-trending")
            }
            .id("discover-trending")
            .transition(.opacity)
        } else if !trendingLoaded {
            // Its final shape while the server answers: three rows of photo
            // and two lines, in the column the real rows take.
            section(String(localized: "Trending this month")) {
                VStack(alignment: .leading, spacing: 12) {
                    ForEach(0..<3, id: \.self) { i in
                        HStack(spacing: 12) {
                            LoadingBlock(width: Self.trendThumb, height: Self.trendThumb, corner: 12, index: i)
                            VStack(alignment: .leading, spacing: 8) {
                                LoadingBlock(width: 170, height: 14, index: i)
                                LoadingBlock(width: 90, height: 12, index: i)
                            }
                            Spacer(minLength: 0)
                        }
                    }
                }
                .padding(.horizontal, 16)
            }
            .accessibilityIdentifier("discover-trending-loading")
            .transition(.opacity)
        }
    }

    private func trendRow(_ rank: Int, _ t: Tree) -> some View {
        HStack(spacing: 4) {
            NavigationLink(value: Route.tree(t.id)) {
                HStack(spacing: 12) {
                    Color.clear.frame(width: Self.trendThumb, height: Self.trendThumb)
                        .overlay { TreePhoto(url: t.photo?.card) { Brand.surfaceMuted } }
                        .clipShape(.rect(cornerRadius: 12, style: .continuous))
                    // THE NUMBER IN THE NAME'S OWN TYPE (Hidde, 2026-11-26:
                    // "de getallen zijn belachelijk groot"): the same face,
                    // weight and size as the tree's name beside it.
                    Text("\(rank)")
                        .font(.brand(16, .bold, relativeTo: .headline))
                        .foregroundStyle(Brand.ink)
                        .monospacedDigit()
                        .fixedSize()
                    VStack(alignment: .leading, spacing: 2) {
                        // One line at the usual size; at large text the
                        // name may take three and the place two rather than
                        // a single cut word (build 45 walk 2: "The Totte...").
                        Text(t.shownName)
                            .font(.brand(16, .bold, relativeTo: .headline))
                            .foregroundStyle(Brand.ink)
                            .lineLimit(dynamicTypeSize.isAccessibilitySize ? 3 : 1)
                        Text(t.city)
                            .font(.subheadline).foregroundStyle(Brand.inkSoft)
                            .lineLimit(dynamicTypeSize.isAccessibilitySize ? 2 : 1)
                    }
                    .layoutPriority(1)
                    Spacer(minLength: 0)
                }
                .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .opensTree(from: "discover/trending")
            .accessibilityElement(children: .combine)
            .accessibilityLabel(String(localized: "\(rank). \(t.shownName), \(t.city)"))
            Menu {
                Button {
                    if account.isSignedIn { saved.toggleSaved(t.id) } else { nudge.require(.general) }
                } label: {
                    saved.isSaved(t.id)
                        ? Label("Remove from Want to visit", systemImage: "bookmark.slash")
                        : Label("Want to visit", systemImage: "bookmark")
                }
                if let url = Shared.page(t.url, from: "trending") {
                    ShareLink(item: url, subject: Text(t.shownName)) {
                        Label("Share", systemImage: "square.and.arrow.up")
                    }
                }
            } label: {
                Image(systemName: "ellipsis")
                    .font(.system(size: 16, weight: .semibold))
                    .foregroundStyle(Brand.inkSoft)
                    .frame(width: 44, height: 44)
                    .contentShape(.rect)
            }
            .padding(.trailing, -20)
            .accessibilityLabel(String(localized: "More for \(t.shownName)"))
        }
    }

    /// The website leads with one tree rather than with a grid, and so does
    /// this: its "Tree of the month" block, which is the app's equivalent of a
    /// hero photo you cannot have on a phone without eating the whole screen.
    /// Picks the nearest tree that is at its best right now AND has a
    /// photograph, because a hero without a picture is a headline.
    /// THE MAP IS NOT FINISHED, said out loud, at the end of the browsing.
    ///
    /// Hidde, 2026-08-29: "ik wil meer mensen duidelijk maken dat we nog aan
    /// het verbeteren zijn en ze kunnen helpen." It sat on the App Store panel
    /// for one build and he took it off there, which is right: a store frame
    /// sells the promise, and this is a different job.
    ///
    /// At the END of Discover on purpose. Somebody who has scrolled past the
    /// cities, the oldest trees, the countries and the species has just seen
    /// how much there is, which is the moment the gap is worth naming: they
    /// know what a good entry looks like and they can tell whether their own
    /// tree belongs. At the top it would be an apology before anybody had seen
    /// anything.
    ///
    /// The wording follows PRODUCT_COPY.md rather than the corpus's own voice:
    /// the reader acts, no machinery is named, and there is no summary line
    /// after it.
    private var growingCard: some View {
        VStack(alignment: .leading, spacing: 10) {
            Text("The map is still growing")
                .font(.brand(19, .bold, relativeTo: .headline))
                .foregroundStyle(Brand.ink)
            // NOT "some of the best ones came from readers", which is what this
            // said for one build. Two trees have been sent in so far and
            // neither is published, so that sentence was flattery dressed as a
            // fact, which is the one thing this project does not do to its own
            // readers. What is left is true: trees go on every week, and the
            // map has gaps.
            Text("You can add a tree by photographing it and filling in what you know.")
                .font(.subheadline).foregroundStyle(Brand.inkSoft)
                .fixedSize(horizontal: false, vertical: true)
            Button {
                // THE CAMERA IS NOT A TAB (Hidde, 2026-09-04: "add a tree knop
                // in discover onderaan doet het nog steeds niet").
                //
                // This asked for TabBar.collectTag, which was a real tab until
                // the bar went to three destinations and a separate camera
                // disc on 2026-08-26. Since then ContentView's guard has
                // silently dropped any selection outside 0...2, because a
                // selection matching no tag leaves the TabView on its first
                // page with no bar and no way back. The guard was right and
                // this call site was the second one it was quietly saving:
                // Profile's identity row was the first, found a week earlier.
                //
                // So it does what every other entry to the camera does, which
                // is ask for the deed rather than for a place.
                navigator.collectNearby = true
            } label: {
                Label("Add a tree", systemImage: "camera.fill")
            }
            .buttonStyle(BrandButtonStyle(prominent: false))
        }
        .padding(16)
        .frame(maxWidth: .infinity, alignment: .leading)
        .brandCard()
        .padding(.horizontal, 16)
    }

    // MARK: - Discover, redesigned 2026-10-10
    //
    // Convention: AllTrails, komoot and Pinterest build a browse screen as a
    // short curated top and then a stream that keeps going; the trees are
    // Instagram's 3:4 grid, the same tile as My trees (CONVENTIONS.md
    // 2026-10-06, "The browse / Discover screen, benchmarked"). Every row is
    // skipped when it has nothing for where you are. The designs Hidde chose
    // are board D3 of the Discover canvas.

    /// EVERY SECTION SLIDES (Hidde, 2026-10-10: "i expect to be able to
    /// slide all section in the discover tab - its weird that some do and
    /// other not"). The App Store's Apps and Games tabs, Google Play, Spotify
    /// Home, Netflix and AllTrails' Explore make every row of a discovery page
    /// a horizontal shelf that starts at the margin and lets the next card
    /// peek in at the right edge, which is how a reader knows it moves; the
    /// rest sits behind See all. A grid is for a page that IS a collection,
    /// My trees (CONVENTIONS.md, "Corners", and "Every row on Discover
    /// slides"). One shelf, one gap, one snap, for tiles, places and pills.
    private func shelf<Content: View>(spacing: CGFloat = 12,
                                      @ViewBuilder _ content: () -> Content) -> some View {
        ScrollView(.horizontal, showsIndicators: false) {
            LazyHStack(alignment: .top, spacing: spacing, content: content)
                .scrollTargetLayout()
        }
        .contentMargins(.horizontal, 16, for: .scrollContent)
        .scrollTargetBehavior(.viewAligned)
        // A shelf by design, as the map's highlights are: appfit reads the name.
        // When At their best held only three tiles (2026-12-08, far trees left
        // out) the row was too narrow for the ten percent rule, and the third
        // tile, peeking in at the edge as it should, was reported CLIPPED.
        .accessibilityElement(children: .contain)
        .accessibilityIdentifier("discover-shelf")
    }
    /// Three tiles and the edge of a fourth on every phone: 3 x 120 + 2 x 12
    /// + 16 is 400 points, so the fourth shows on the SE's 375 and on a 440.
    private static let tileWidth: CGFloat = 120
    private static let tileShape = RoundedRectangle(cornerRadius: 12, style: .continuous)

    /// The tag on a tree tile: its city, and the distance when it is within a
    /// day trip of you (Hidde, 2026-10-10: "the first trees can be city · 1.2km").
    private func tag(_ t: Tree) -> String {
        guard location.known else { return t.city }
        let d = t.distanceKm(from: origin.lat, origin.lng)
        guard d <= 30 else { return t.city }
        // The app's one distance format (Units.short): "400 m", and miles
        // where the person chose them (build 45 pass 3: this line alone said
        // "0.4 km" and ignored the setting).
        let distance = d < 10 ? units.short(km: d)
            : units.unit == .metric ? String(localized: "\(Int(d.rounded())) km") : String(localized: "\(Int((d * 0.621371).rounded())) mi")
        // No-break spaces tie the dot to the place and the number to its unit,
        // as on Android (2026-12-14: at the tile's 96 points TextKit wrapped
        // "Santiago de / Compostela · 12 / km" and "Wells · 800 / m").
        return "\(t.city)\u{00A0}· " + distance.replacingOccurrences(of: " ", with: "\u{00A0}")
    }

    private static let visitorLineRoom: CGFloat = 28

    /// A shelf of tree tiles, rounded: see shelf().
    /// Who sent it: a small avatar and the name, one line. The name of a
    /// public profile shows to everyone; a tap opens the profile, and signed
    /// out it asks for a sign-in first (Hidde, 2026-11-06, the Instagram and
    /// Pinterest way). No public profile: "A visitor", not a link.
    /// A visitor's name, tapped. Signed out the server hands no account id,
    /// so the sign-in's job asks for the row again with the new session and
    /// finishes on the profile the tap was for, never back on Discover
    /// (Hidde, 2026-11-12, the website's Isabelle R.: "you land where you
    /// were, not where you were going"; Nudge.settle says the same rule).
    private func openVisitor(_ r: NewFromVisitors.Row) {
        if let id = r.author_id, account.isSignedIn { navigator.push = .person(id); return }
        nudge.require(.general) {
            Task { @MainActor in
                let rows = await NewFromVisitors.load(token: await account.freshToken(), known: { NewFromVisitors.known($0) { catalogue.tree($0) } })
                visitorRows = rows
                if let id = rows.first(where: { $0.sighting_id == r.sighting_id })?.author_id {
                    navigator.push = .person(id)
                }
            }
        }
    }

    /// The line itself lives in VisitorLine (Screens/VisitorPhotos.swift),
    /// shared with the See all page so the two never drift apart.
    private func visitorLine(_ r: NewFromVisitors.Row) -> some View {
        VisitorLine(row: r, width: Self.tileWidth) { openVisitor($0) }
    }

    private func tileShelf(_ trees: [Tree], ghosts: Int = 0, from: String) -> some View {
        shelf {
            ForEach(trees) { t in
                NavigationLink(value: Route.tree(t.id)) { CollectedTile(kind: .ours(t), city: tag(t)).frame(width: Self.tileWidth).clipShape(Self.tileShape) }
                    .buttonStyle(.plain)
                    .opensTree(from: from)
                    .accessibilityIdentifier("tree-card")
                    // The card save on every tree tile (Hidde, 2026-11-20:
                    // "ja trek die ook gelijk, web en app", after the Airbnb
                    // benchmark: a heart on every card that is a listing,
                    // never on a place, list or person). Over the link.
                    .overlay(alignment: .topTrailing) { SaveHeart(tree: t, look: .onPhoto).padding(6) }
            }
            // Grey bookmark tiles finishing a short row, the empty row's own
            // shape, so one or two kept trees still read as a list to fill
            // (Hidde, 2026-10-12: "add the grey box that suggest to get more
            // in the row").
            // Not tappable (Hidde, 2026-10-13: the row should not send you to
            // the map); the button under the row does that.
            ForEach(0..<ghosts, id: \.self) { _ in
                Brand.surfaceMuted
                    .frame(width: Self.tileWidth, height: Self.tileWidth * 4 / 3)
                    .clipShape(Self.tileShape)
                    .overlay {
                        Image(systemName: "bookmark")
                            .font(.system(size: 22, weight: .semibold))
                            .foregroundStyle(Brand.inkSoft.opacity(0.45))
                    }
                    .accessibilityHidden(true)
            }
        }
    }

    /// A tile that opens somewhere other than its own tree: an island, a
    /// record, a list. The tag says what it opens.
    @ViewBuilder private func tile(_ tree: Tree, _ label: String, to route: Route) -> some View {
        let face = CollectedTile(kind: .ours(tree), city: label).frame(width: Self.tileWidth).clipShape(Self.tileShape)
        switch route {
        case .city, .country:
            // A PLACE IS THE MAP TAB, so it goes by navigator.push and never
            // onto this stack (Hidde's phone, iOS 27, 2026-11-06: Discover,
            // Gran Canaria, back, and Discover was empty). A NavigationLink
            // pushed the empty place page and redirectPlace popped it in the
            // same update; iOS 27 kept showing the page it had pushed.
            Button { navigator.push = route } label: { face }
                .buttonStyle(.plain)
        case .tree:
            // A record is a tree, so it carries the card save; a list, an
            // island or a city does not (Airbnb's line, 2026-11-20).
            NavigationLink(value: route) { face }
                .buttonStyle(.plain)
                .overlay(alignment: .topTrailing) { SaveHeart(tree: tree, look: .onPhoto).padding(6) }
        default:
            NavigationLink(value: route) { face }
                .buttonStyle(.plain)
        }
    }

    private var wantTrees: [Tree] {
        saved.favourites.compactMap { catalogue.tree($0.treeId) }
            .sorted { $0.distanceKm(from: origin.lat, origin.lng) < $1.distanceKm(from: origin.lat, origin.lng) }
    }

    /// WANT TO VISIT, with trees. Under the hero until 2026-10-13 (Netflix's
    /// My List); now below the finding rows, see shelves. Read live from Saved,
    /// so a bookmark tapped on a tree page is here when you come back.
    @ViewBuilder private var wantToVisitFull: some View {
        let mine = wantTrees
        if !mine.isEmpty {
            VStack(alignment: .leading, spacing: 12) {
                ShelfHeader(title: String(localized: "Want to visit"), seeAll: {
                    navigator.openWantToVisit = true
                    navigator.selectTab = 2
                })
                tileShelf(Array(mine.prefix(3)), ghosts: max(0, 3 - mine.count), from: "discover/want")
                // A SHORT LIST STILL INVITES MORE (Hidde, 2026-10-12): with
                // one or two trees the way to the map stays, as on the empty
                // row. No line explaining the bookmark (Hidde, 2026-10-13:
                // the icon speaks for itself).
                if mine.count < 3 {
                    Button { navigator.selectTab = 0 } label: {
                        Label("Find trees near you", systemImage: "map")
                    }
                    .buttonStyle(BrandButtonStyle(prominent: false))
                    .padding(.horizontal, 16)
                }
            }
        }
    }

    /// WANT TO VISIT, empty: the row's own shape waiting to be filled, one
    /// line saying what the bookmark does, and the way to find a tree. Lower
    /// on the page, so a first visit meets trees before an empty box.
    @ViewBuilder private var wantToVisitEmpty: some View {
        if wantTrees.isEmpty {
            VStack(alignment: .leading, spacing: 12) {
                ShelfHeader(title: String(localized: "Want to visit"))
                shelf {
                    ForEach(0..<3, id: \.self) { i in
                        Brand.surfaceMuted
                            .frame(width: Self.tileWidth, height: Self.tileWidth * 4 / 3)
                            .clipShape(Self.tileShape)
                            .overlay {
                                if i == 0 {
                                    Image(systemName: "bookmark")
                                        .font(.system(size: 22, weight: .semibold))
                                        .foregroundStyle(Brand.inkSoft.opacity(0.45))
                                }
                            }
                    }
                }
                .accessibilityHidden(true)
                // SIGNED OUT, THE ROW ASKS FOR THE ACCOUNT (Hidde,
                // 2026-10-12: "when logged out the want to visit button
                // should be to login and the text saying you should login to
                // save that list"). The list lives in the account, so the
                // way to start one is signing in; the same words My trees
                // uses for this lane.
                // No line explaining the bookmark (Hidde, 2026-10-13).
                if account.isSignedIn {
                    Button { navigator.selectTab = 0 } label: {
                        Label("Find trees near you", systemImage: "map")
                    }
                    .buttonStyle(BrandButtonStyle(prominent: false))
                    .padding(.horizontal, 16)
                } else {
                    Text("Sign in to keep a list of trees you want to visit.")
                        .font(.subheadline).foregroundStyle(Brand.inkSoft)
                        .fixedSize(horizontal: false, vertical: true)
                        .padding(.horizontal, 16)
                    Button { nudge.require(.general) } label: {
                        Text("Sign in")
                    }
                    .buttonStyle(BrandButtonStyle(prominent: false))
                    .padding(.horizontal, 16)
                    .accessibilityIdentifier("discover-want-signin")
                }
            }
            .accessibilityElement(children: .contain)
            .accessibilityIdentifier("discover-favourites-empty")
        }
    }

    private func section<Content: View>(_ title: String, more: Route? = nil,
                                        @ViewBuilder _ content: () -> Content) -> some View {
        VStack(alignment: .leading, spacing: 12) {
            ShelfHeader(title: title, more: more)
            content()
        }
    }

    private func placeRow<Item, Card: View>(_ items: [Item], id: KeyPath<Item, String>,
                                            @ViewBuilder _ card: @escaping (Item) -> Card) -> some View {
        shelf {
            ForEach(items, id: id) { card($0) }
        }
        .padding(.bottom, 4)
    }

    /// THREE ROWS OF SPECIES THAT SCROLL TOGETHER (Hidde, 2026-10-10: "maybe
    /// it can have 3 lines", "but still scrollable"). One row of pills read as
    /// a strip of buttons; three rows of chips sliding as one block is the
    /// Play Store's and Spotify's browse chips. Each row keeps its pills'
    /// own widths, so the species are dealt across the rows in turn and the
    /// most-planted ones stay at the left where the eye starts.
    private var speciesRows: some View {
        let rows = (0..<3).map { r in deck.species.enumerated().filter { $0.offset % 3 == r }.map(\.element) }
        return ScrollView(.horizontal, showsIndicators: false) {
            VStack(alignment: .leading, spacing: 8) {
                ForEach(0..<3, id: \.self) { r in
                    HStack(spacing: 8) {
                        ForEach(rows[r], id: \.name) { speciesPill($0) }
                    }
                }
            }
        }
        .contentMargins(.horizontal, 16, for: .scrollContent)
    }

    private func speciesPill(_ sp: (name: String, count: Int, photo: Tree?)) -> some View {
        NavigationLink(value: Route.species(sp.name)) {
            HStack(spacing: 8) {
                Color.clear.frame(width: 34, height: 34)
                    .overlay {
                        if let url = sp.photo?.photo?.card { TreePhoto(url: url) { Brand.surfaceMuted } }
                    }
                    .clipShape(.circle)
                Text(SpeciesShown.name(sp.name))
                    .font(.brand(14, .bold, relativeTo: .subheadline))
                    .foregroundStyle(Brand.ink).lineLimit(1)
                Text("\(sp.count)")
                    .font(.system(size: 13)).foregroundStyle(Brand.inkSoft).monospacedDigit()
            }
            .padding(.leading, 5).padding(.trailing, 12)
            .frame(height: 44)
            .background(Brand.surface, in: .capsule)
            .overlay { Capsule().strokeBorder(Brand.hairline, lineWidth: 1) }
            .contentShape(.capsule)
        }
        .buttonStyle(.plain)
        .countsDiscoverTap("species")
    }

    /// THE ORDER (Hidde, 2026-11-27, from the mockup in
    /// drafts/design-2026-11-27-discover/): At their best now opens the page,
    /// Trending second, New from visitors third (high, for the current feel,
    /// but not the opener: "its too much like the feed"), the cities with
    /// the ambassador seat, one shelf of lists (the records and the islands
    /// folded in as lists), your Want to visit full or empty ("laat er lekker
    /// in crossreference is prima"), then the indexes. CONVENTIONS.md
    /// "Discover after the Feed tab".
    @ViewBuilder private var shelves: some View {
        if deck.best.count >= 3 {
            section(String(localized: "At their best now")) { tileShelf(deck.best, from: "discover/best") }
        }

        // TRENDING THIS MONTH after the first shelf, where Polarsteps puts it.
        trendingShelf

        // NEW FROM VISITORS (Hidde, 2026-11-06, approved in the simulator):
        // the newest photographs visitors sent that went live, one tile per
        // tree, the person under it on one line (Unsplash's and Pinterest's
        // creator line). Third on the page, so a newcomer sees people adding
        // before the cities and lists. From four tiles, so it never stands
        // half empty (Kit/NewFromVisitors).
        let fresh = NewFromVisitors.tiles(visitorRows) { catalogue.tree($0) }
        if fresh.count >= NewFromVisitors.minimum {
            // See all is the Feed tab (2026-11-26), its root, as the App
            // Store's links to a tab do: never a second copy pushed here.
            VStack(alignment: .leading, spacing: 12) {
                ShelfHeader(title: String(localized: "New from visitors"), seeAll: { navigator.selectTab = FeedView.tag })
                shelf {
                    ForEach(fresh, id: \.row.id) { f in
                        VStack(alignment: .leading, spacing: 7) {
                            NavigationLink(value: Route.tree(f.tree.id)) {
                                CollectedTile(kind: .ours(f.tree), city: f.tree.city,
                                              shot: f.shot)
                                    .frame(width: Self.tileWidth).clipShape(Self.tileShape)
                            }
                            .buttonStyle(.plain)
                            .opensTree(from: "discover/visitors")
                            .accessibilityIdentifier("visitor-tile")
                            // The card save, as on /visitors and the web row
                            // (Hidde, 2026-11-19), over the link, not in it.
                            .overlay(alignment: .topTrailing) { SaveHeart(tree: f.tree, look: .onPhoto).padding(6) }
                            // The tree's name, then who and when, the
                            // website's tile (Hidde, 2026-11-20: "A, met
                            // boomnaam"). Top-aligned so a one-line name
                            // keeps every person line in the row level.
                            VStack(alignment: .leading, spacing: 2) {
                                // Plain text, not a second link: the photograph
                                // above is the tile's one control (a 34 point
                                // link failed appfit SMALL, ios.yml red 2026-11-21).
                                VisitorTitle(name: f.tree.shownName, width: Self.tileWidth)
                                    .frame(height: VisitorTitle.height, alignment: .topLeading)
                                    .accessibilityHidden(true)
                                visitorLine(f.row)
                            }
                        }
                    }
                }
                .padding(.bottom, -Self.visitorLineRoom)
            }
            .transition(.opacity)
        } else if !visitorsLoaded {
            // Its final shape while the server answers: tiles at their size,
            // the name and the person line under each.
            VStack(alignment: .leading, spacing: 12) {
                ShelfHeader(title: String(localized: "New from visitors"), seeAll: { navigator.selectTab = FeedView.tag })
                // The real row's own shelf, so the margins and the next tile's
                // peek are the same; nothing to scroll yet.
                shelf {
                    ForEach(0..<4, id: \.self) { i in
                        VStack(alignment: .leading, spacing: 7) {
                            LoadingBlock(width: Self.tileWidth, height: Self.tileWidth * 4 / 3, corner: 12, index: i)
                            VStack(alignment: .leading, spacing: 2) {
                                LoadingBlock(width: 96, height: 12, index: i)
                                    .frame(height: VisitorTitle.height, alignment: .topLeading)
                                HStack(spacing: 6) {
                                    LoadingBlock(width: 16, height: 16, index: i, circle: true)
                                    LoadingBlock(width: 64, height: 10, index: i)
                                }
                            }
                        }
                    }
                }
                .scrollDisabled(true)
                .padding(.bottom, -Self.visitorLineRoom)
            }
            .accessibilityIdentifier("discover-visitors-loading")
            .transition(.opacity)
        }

        cityShelf

        // The open seat of the city you are standing in, right after the cities
        // (Hidde, 2026-10-14), well away from "Add a tree" (Hidde, 2026-10-10: "dont put
        // ambassador cta and add tree cta below each other").
        if let h = deck.here, catalogue.facets.ambassadors(city: h.slug).isEmpty,
           !catalogue.facets.seated(city: h.slug) {
            AmbassadorWantedRow(place: h.name, inSheet: false).padding(.horizontal, 16)
        }

        // LISTS WITH AN OPINION, one shelf: the three records first (each
        // opens its ranking), then the hand-made lists, then the islands as
        // one more list. Six shelves of one shape read as one repeated
        // thumbnail (CONVENTIONS.md 2026-10-06); three of them are lists.
        let islandFace = deck.islands.count >= 3
            ? deck.islands.lazy.compactMap { catalogue.face(city: $0.slug) }.first : nil
        if deck.records.count + deck.lists.count + (islandFace == nil ? 0 : 1) >= 3 {
            section(String(localized: "Lists with an opinion")) {
                shelf {
                    ForEach(deck.records, id: \.label) { r in tile(r.tree, r.label, to: r.route).countsDiscoverTap("records") }
                    ForEach(deck.lists, id: \.collection.slug) { l in
                        tile(l.face, l.collection.title, to: .collection(l.collection.slug)).countsDiscoverTap("lists")
                    }
                    if let islandFace { tile(islandFace, Route.Index.islands.title, to: .index(.islands)).countsDiscoverTap("islands") }
                }
            }
            .id("discover-lists")
        }

        // Full or empty, one place, after the finding rows (Hidde, 2026-10-13;
        // kept full on 2026-11-27: "crossreference is prima").
        wantToVisitFull
        wantToVisitEmpty.id("discover-want")

        if !deck.countries.isEmpty {
            section(String(localized: "Tree countries"), more: .index(.countries)) {
                placeRow(Array(deck.countries.prefix(14)), id: \.name) { c in
                    PlaceLink(route: .country(c.name)) {
                        placeCard(c.name, treesLabel(c.count), cover: c.photo)
                    }
                    .buttonStyle(.plain)
                    .countsDiscoverTap("countries")
                }
            }
        }

        if !deck.species.isEmpty {
            section(String(localized: "By species"), more: .index(.species)) { speciesRows }
                .id("discover-species")
        }
    }

    /// The stream at the bottom: every photographed tree, nearest first,
    /// loading as you scroll (LazyVGrid draws only what is on screen).
    @ViewBuilder private var tailShelf: some View {
        if !deck.tail.isEmpty {
            // The last shelf, and its See all is the map, where every tree near
            // you already is: AllTrails' "See all" opens the same list on its map.
            // DOWN, NOT SIDEWAYS, AND IT DOES NOT END (Hidde, 2026-10-10: "the
            // last section more trees near you was going to be an infinite
            // scroll"). The feed's tail, the way Instagram's Explore and
            // Pinterest finish a page of shelves: a grid of three that keeps
            // going, nearest first. LazyVGrid draws only what is on screen, so
            // every photographed tree can be in it.
            VStack(alignment: .leading, spacing: 12) {
                ShelfHeader(title: location.known ? String(localized: "More trees near you") : String(localized: "More trees"),
                            seeAll: { navigator.selectTab = 0 })
                LazyVGrid(columns: Array(repeating: GridItem(.flexible(), spacing: 6), count: 3), spacing: 6) {
                    ForEach(deck.tail) { t in
                        NavigationLink(value: Route.tree(t.id)) {
                            CollectedTile(kind: .ours(t), city: tag(t)).clipShape(Self.tileShape)
                        }
                        .buttonStyle(.plain)
                        .opensTree(from: "discover/more-near-you")
                        .accessibilityIdentifier("tree-card")
                        // The card save, as every tree tile (2026-11-20).
                        .overlay(alignment: .topTrailing) { SaveHeart(tree: t, look: .onPhoto).padding(6) }
                    }
                }
                .padding(.horizontal, 16)
            }
        }
    }

    static func withArticle(_ country: String) -> String {
        let the: Set<String> = ["United States", "United Kingdom", "Netherlands",
                                "Czech Republic", "Philippines", "Bahamas"]
        return the.contains(country) ? "the \(country)" : country
    }

    // NO SUBTITLES under the shelf titles (Hidde, 2026-10-04: "maybe less is
    // more"). AllTrails, Airbnb, Netflix and Spotify put a title and a See all
    // on a browse row and nothing under it; the cards do the persuading. The
    // counts that sat here ("31 countries, as far as we have mapped") were
    // the lead-with-a-count habit PITCH_VOICE.md names. CONVENTIONS.md
    // 2026-10-04.

    /// The website's own homepage shelf, which this screen was missing: the
    /// places, with a photograph, rather than a list of names and counts.
    private var cityShelf: some View {
        section(String(localized: "Our favourite tree cities"), more: .index(.cities)) {
            placeRow(Array(cities.prefix(14)), id: \.slug) { c in
                PlaceLink(route: .city(c.slug)) {
                    placeCard(c.name, treesLabel(c.count), cover: catalogue.face(city: c.slug))
                }
                .buttonStyle(.plain)
                .countsDiscoverTap("cities")
            }
        }
    }

    /// A place: a city, a country. Wide, because a place is a landscape, and
    /// small, so two show with a third peeking (Airbnb's destination row).
    private func placeCard(_ name: String, _ sub: String, cover: Tree?) -> some View {
        ZStack(alignment: .bottomLeading) {
            if let url = cover?.photo?.card {
                TreePhoto(url: url) { leafTile }
                    .frame(width: 172, height: 120).clipped()
            } else {
                ZStack {
                    leafTile
                    SpeciesMark(species: cover?.species ?? "Pedunculate Oak",
                                color: .white.opacity(0.85))
                        .frame(width: 46, height: 46)
                }
                .frame(width: 172, height: 120)
            }
            LinearGradient(colors: [.clear, .black.opacity(0.55)],
                           startPoint: .center, endPoint: .bottom)
                .frame(width: 172, height: 120)
            VStack(alignment: .leading, spacing: 1) {
                Text(name).font(.brand(16, .bold, relativeTo: .headline))
                    .foregroundStyle(.white).lineLimit(1)
                Text(sub).font(.caption2).foregroundStyle(.white.opacity(0.85))
            }
            .padding(10)
        }
        .frame(width: 172, height: 120)
        .clipShape(.rect(cornerRadius: 14))
    }

}

struct CollectionView: View {
    let collection: TreeCollection
    let catalogue: Catalogue
    let origin: (lat: Double, lng: Double)

    var body: some View {
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 14) {
                if let intro = collection.intro, !intro.isEmpty {
                    Text(intro)
                        .font(.callout)
                        .foregroundStyle(Brand.inkSoft)
                        .padding(.horizontal, 16).padding(.top, 4)
                }
                ForEach(catalogue.trees(of: collection)) { t in
                    NavigationLink(value: Route.tree(t.id)) {
                        TreeCard(tree: t)
                            .padding(.horizontal, 16)
                    }
                    .buttonStyle(.plain)
                }
                Color.clear.frame(height: 90)
            }
            .padding(.top, 6)
        }
        .brandGround()
        .navigationTitle(collection.title)
        .navigationBarTitleDisplayMode(.inline)
    }
}

