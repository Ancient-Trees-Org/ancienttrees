// Search, over the map, taking the whole screen.
//
// Komoot's shape, which Hidde asked for by name on 2026-08-22: the field lifts
// out of the sheet and the results own the page, so a search is a place you
// are rather than a dropdown you are fighting for room with.
//
// THE RANKING IS THE WEBSITE'S, ported rather than reinvented (site/src/lib/
// search-form.ts). Its rule is a hierarchy instead of one flat relevance list,
// which is what every search-led map product does: places first and always,
// then species, and an individual TREE only once the query is specific enough
// to be asking for one. Two letters give you cities; four give you trees.

import SwiftUI
import MapKit

struct MapSearch: View {
    let catalogue: Catalogue
    let origin: (lat: Double, lng: Double)
    var onPick: (Hit) -> Void
    /// What was typed before, when this screen comes back after a result
    /// (Discover: Back from a tree or species returns to the results, as the
    /// App Store's and Google Maps' search do; release walk 2026-11-25).
    var resume: String? = nil
    /// Told what was typed when a result is picked, so the caller can bring
    /// the results back.
    var onQuery: ((String) -> Void)? = nil
    /// Where the bar that was tapped stands, from the top of the screen, so
    /// the field opens on top of it and, on Discover, rises from there.
    var fromY: CGFloat? = nil
    /// Takes the search away. A LAYER OVER THE SCREEN, not a window of its
    /// own (Hidde, 2026-12-09: "de searchbalk komt nog steeds van boven
    /// invliegen als je hem wegklikt"): a full-screen cover closed without
    /// its slide came back for a moment and its field dropped in from the
    /// top (the frames showed it). Google Maps' search is the map's own bar
    /// typed into, so ours lives on the screen it searches.
    var onClose: (() -> Void)? = nil
    /// False on the first frame: the field sits on the tapped bar and the
    /// white comes in behind it (SearchBar).
    @State private var appeared = false
    @Environment(\.dismiss) private var dismiss
    @State private var query = ProcessInfo.processInfo.arguments
        .first { $0.hasPrefix("-search=") }.map { String($0.dropFirst(8)) } ?? ""
    @FocusState private var focused: Bool
    @State private var lane: Lane = .top
    /// The places our list knows for the query, and which query they answer, so
    /// a stale answer is never shown under a newer one (EmptyPlace.swift).
    @State private var realPlaces: [RealPlace] = []
    /// Our nearest tree to the first of them, worked out once per answer.
    @State private var nearestToTop: (tree: Tree, km: Double)?
    @State private var answered: String?
    @Environment(Units.self) private var units
    @Environment(Account.self) private var account
    /// What this person picked lately, read from the account each time the
    /// screen opens (Kit/RecentSearches.swift). Signed out it stays empty.
    @State private var recent = RecentSearches()
    @Environment(Profiles.self) private var profiles
    /// PEOPLE IN THE ONE SEARCH (Hidde, 2026-11-30: "Ja, bouw het";
    /// CONVENTIONS.md "People in the one search field"): from three letters,
    /// where a word of the name begins, signed in only. Two on Top results
    /// under everything of ours, all of them under People. `peopleFor` is the
    /// query they answer, so an old answer never shows under a newer query.
    @State private var people: [Profiles.Profile] = []
    @State private var peopleFor: String?

    enum Lane: String, CaseIterable, Identifiable {
        case top, places, species, trees, people
        var id: String { rawValue }
        var label: String {
            switch self {
            case .top: String(localized: "Top results")
            case .places: String(localized: "Places")
            case .species: String(localized: "Species")
            case .trees: String(localized: "Trees")
            case .people: String(localized: "People")
            }
        }
    }

    /// The chips this reader gets: People only when signed in, since names
    /// are for signed-in readers.
    private var lanesShown: [Lane] {
        account.isSignedIn || Self.peopleDemo ? Lane.allCases : Lane.allCases.filter { $0 != .people }
    }
    private static let peopleDemo = ProcessInfo.processInfo.arguments.contains("-peopledemo")

    /// The people for what is typed now: word-start, never yourself, two on
    /// Top results.
    private var peopleShown: [Profiles.Profile] {
        guard peopleFor == query else { return [] }
        let q = Self.fold(query.trimmingCharacters(in: .whitespaces))
        let me = account.session?.userId
        let hits = people.filter { $0.user_id != me && Self.startsAWord(Self.fold($0.display_name), q) }
        return lane == .people ? hits : Array(hits.prefix(2))
    }

    enum Hit {
        case city(slug: String, name: String, lat: Double, lng: Double)
        case country(String)
        /// A US state with a page on the website (2026-12-08), by name.
        case state(String)
        case species(String)
        case tree(Tree)
        /// A place on the map that is no page of ours (2026-10-25), and how
        /// wide to look at it: a county needs more than a town.
        case place(name: String, lat: Double, lng: Double, span: Double)
        /// Somebody's profile, by account id (2026-11-30).
        case person(String)
    }

    var body: some View {
        GeometryReader { g in
            VStack(spacing: 0) {
                field
                    .offset(y: appeared ? 0 : lift(g))
                Group {
                    if query.count >= 2 { lanes }
                    Divider()
                    ScrollView {
                        LazyVStack(alignment: .leading, spacing: 0) {
                            if query.count < 2 { empty } else { results }
                        }
                        .padding(.bottom, 24)
                    }
                    .scrollDismissesKeyboard(.immediately)
                }
                .opacity(appeared ? 1 : 0)
            }
            .background(Brand.ground.ignoresSafeArea().opacity(appeared ? 1 : 0))
        }
        .accessibilityIdentifier("map-search")
        // `-searchblur` (debug, with -search=) keeps the keyboard down so a
        // screenshot shows the whole result list; simctl cannot dismiss it.
        // Coming back to results keeps the keyboard down, so the list shows.
        .onAppear {
            withAnimation(.easeOut(duration: 0.22)) { appeared = true }
            if let resume, query.isEmpty { query = resume; return }
            focused = !ProcessInfo.processInfo.arguments.contains("-searchblur")
        }
        // Recent searches: the account's newest five, signed in only.
        // `-recentdemo` (debug) fills three rows so the section can be looked
        // at on a simulator, which cannot sign in.
        .task {
            if ProcessInfo.processInfo.arguments.contains("-recentdemo") {
                recent.demo(demoRecent)
                return
            }
            guard account.isSignedIn else { return }
            await recent.load(token: await account.freshToken())
        }
        // Every other place there is, a beat after the last keystroke so typing "Bern" is
        // one lookup and not four. Not asked when one of OUR places carries
        // the name typed or begins with it: "Lisbon" is ours, and there is
        // nothing to add (search-form.ts `strong`).
        .task(id: query) {
            let q = query.trimmingCharacters(in: .whitespaces)
            guard q.count >= 3, !oursBegin(q) else { realPlaces = []; answered = q.count >= 3 ? query : nil; return }
            try? await Task.sleep(for: .milliseconds(300))
            guard !Task.isCancelled else { return }
            let found = await EmptyPlace.lookup(q)
            guard !Task.isCancelled else { return }
            nearestToTop = found.first.flatMap { EmptyPlace.nearest(in: catalogue, lat: $0.lat, lng: $0.lng) }
            realPlaces = found
            answered = query
        }
        // People, a beat after the last keystroke, signed in only.
        .task(id: "\(query)|\(account.isSignedIn)") {
            let q = query.trimmingCharacters(in: .whitespaces)
            // `-peopledemo` (debug): two made-up people named after what was
            // typed, so the rows can be looked at on a simulator, which cannot
            // sign in.
            if Self.peopleDemo {
                people = q.count >= 3 ? [
                    .init(user_id: "demo-1", display_name: q.capitalized + " K.", avatar_url: nil, units: nil),
                    .init(user_id: "demo-2", display_name: q.capitalized + " van D.", avatar_url: nil, units: nil),
                ] : []
                peopleFor = query
                return
            }
            guard q.count >= 3, account.isSignedIn else {
                people = []; peopleFor = nil
                if lane == .people && !account.isSignedIn { lane = .top }
                return
            }
            try? await Task.sleep(for: .milliseconds(300))
            guard !Task.isCancelled else { return }
            let found = await profiles.searchPublic(q, token: await account.freshToken())
            guard !Task.isCancelled else { return }
            people = found
            peopleFor = query
        }
    }

    /// One of our cities or countries carries exactly this name, in English or
    /// in another language browse.json knows.
    private func oursIsNamed(_ raw: String) -> Bool {
        let q = Self.fold(raw)
        if countries.contains(where: { k in
            Self.fold(k.name) == q || catalogue.facets.aka(country: k.name).contains { Self.fold($0) == q }
        }) { return true }
        // A US state's name in any language (Florida, Kalifornien) is ours too,
        // never a stranger's town with "no trees here" (2026-12-08).
        if catalogue.facets.states.contains(where: { st in
            Self.fold(st.name) == q || (st.aka ?? []).contains { Self.fold($0) == q }
        }) { return true }
        return biggestCities.contains { c in
            Self.fold(c.name) == q || catalogue.facets.aka(city: c.slug).contains { Self.fold($0) == q }
        }
    }

    /// One of our places is named so, or begins so: "barce" is Barcelona,
    /// whatever town is called Barce (Hidde, 2026-11-04).
    private func oursBegin(_ raw: String) -> Bool {
        let q = Self.fold(raw)
        return oursIsNamed(raw) || biggestCities.contains { Self.fold($0.name).hasPrefix(q) }
            || countries.contains { Self.fold($0.name).hasPrefix(q) }
            || catalogue.facets.states.contains { $0.page != nil && Self.fold($0.name).hasPrefix(q) }
    }

    /// What the list of every place answers to this query, or nil while it has
    /// not, or when nothing of it fits (EmptyPlace.swift PlaceAnswer).
    private var placeAnswer: PlaceAnswer? {
        guard answered == query, !realPlaces.isEmpty else { return nil }
        let a = PlaceAnswer.make(realPlaces, speciesMatch: !ranked.species.isEmpty,
                                 nearestKm: nearestToTop?.km, oursFor: oursFor)
        return a.isEmpty ? nil : a
    }

    /// The place of ours one in the list stands for: our city of that name on
    /// that spot, our state, our country. Never "no trees" for one of ours.
    private func oursFor(_ p: RealPlace) -> PlaceAnswer.Ours? {
        switch p.kind {
        case "k": return countries.contains { $0.name == p.name } ? .country(p.name) : nil
        case "r":
            guard p.country == "United States" else { return nil }
            return catalogue.facets.states.contains { $0.page != nil && $0.name == p.name } ? .state(p.name) : nil
        case "t", "n":
            let w = Self.fold(p.name)
            return biggestCities.first { c in
                c.country == p.country
                    && (Self.fold(c.name) == w || catalogue.facets.aka(city: c.slug).contains { Self.fold($0) == w })
                    && catalogue.trees(inCity: c.slug).contains { $0.distanceKm(from: p.lat, p.lng) < 60 }
            }.map { .city($0.slug) }
        default: return nil
        }
    }

    /// The row one of ours gets, the same as when our own search finds it.
    private func placeRow(_ o: PlaceAnswer.Ours) -> Place? {
        switch o {
        case .city(let slug): return index.cityBySlug[slug].map(Self.cityPlace)
        case .country(let name): return countries.first { $0.name == name }.map(countryPlace)
        case .state(let name): return catalogue.facets.states.first { $0.name == name }.map(statePlace)
        }
    }

    private static func cityPlace(_ c: CityRow) -> Place {
        Place(id: "c:" + c.slug, name: PlaceShown.name(c.name), sub: "\(PlaceShown.country(c.country)) · \(treesLabel(c.count))", icon: "building.2",
              hit: .city(slug: c.slug, name: c.name, lat: c.lat, lng: c.lng))
    }
    private func countryPlace(_ c: (name: String, count: Int, cities: Int)) -> Place {
        Place(id: "k:" + c.name, name: PlaceShown.country(c.name), sub: countrySub(c), icon: "globe.europe.africa", hit: .country(c.name))
    }
    private func statePlace(_ st: USState) -> Place {
        let n = st.cities.reduce(0) { $0 + catalogue.trees(inCity: $1).count }
        return Place(id: "s:" + st.name, name: st.name, sub: "\(PlaceShown.country("United States")) · \(treesLabel(n))",
                     icon: "globe.americas", hit: .state(st.name))
    }

    // MARK: - the field

    /// How far the tapped bar stands below where the field rests.
    private func lift(_ g: GeometryProxy) -> CGFloat {
        guard let fromY else { return 0 }
        return fromY - (g.frame(in: .global).minY + SearchBar.top)
    }

    /// Back, the other way: the white goes, the field returns to the bar it
    /// came from, and the search is gone without a slide of its own.
    private func close() {
        focused = false
        withAnimation(.easeIn(duration: 0.18)) {
            appeared = false
        } completion: {
            if let onClose { onClose() } else { withoutSlide { dismiss() } }
        }
    }

    /// The map's bar, typed into: the same capsule, font and place, with Back
    /// where the magnifying glass was.
    private var field: some View {
        HStack(spacing: SearchBar.gap) {
            Button { close() } label: {
                Image(systemName: "arrow.left")
                    .font(SearchBar.icon)
                    .foregroundStyle(Brand.ink)
                    .frame(width: SearchBar.iconWidth, height: SearchBar.height)
                    .contentShape(Rectangle().inset(by: -12))
            }
            .buttonStyle(.plain)
            .accessibilityLabel("Back to the map")

            TextField(Search.placeholder, text: $query)
                .textFieldStyle(.plain)
                .font(SearchBar.text)
                .autocorrectionDisabled()
                .textInputAutocapitalization(.never)
                .focused($focused)
                .submitLabel(.search)

            if !query.isEmpty {
                Button { query = "" } label: {
                    Image(systemName: "xmark.circle.fill")
                        .foregroundStyle(Brand.inkSoft)
                        .frame(width: 28, height: SearchBar.height)
                        .contentShape(Rectangle().inset(by: -8))
                }
                .buttonStyle(.plain)
                .padding(.trailing, -6)
            }
        }
        .searchBarFace()
        .padding(.horizontal, 16).padding(.top, SearchBar.top).padding(.bottom, 10)
    }

    /// The chips under the field, which is the piece of Komoot's search that
    /// does the most work: the hierarchy is a good default and a bad prison,
    /// and somebody who wants only places should be able to say so.
    private var lanes: some View {
        ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: 8) {
                ForEach(lanesShown) { l in
                    let on = lane == l
                    Button { withAnimation(.snappy) { lane = l } } label: {
                        Text(l.label)
                            .font(.system(size: 14, weight: .semibold))
                            .foregroundStyle(on ? .white : Brand.ink)
                            .padding(.horizontal, 14)
                            .frame(height: 36)
                            .background(on ? Brand.canopy : Brand.surface, in: .capsule)
                            .overlay {
                                if !on { Capsule().strokeBorder(Brand.hairline, lineWidth: 1) }
                            }
                            .frame(height: 44)
                            .contentShape(.rect)
                    }
                    .buttonStyle(.plain)
                }
            }
            .padding(.horizontal, 16)
        }
        .padding(.bottom, 6)
    }

    // MARK: - what an empty field shows

    /// Not nothing. An empty field asks the visitor to already know what we
    /// hold, and nobody arriving knows we have Cadiz. The website answers this
    /// the same way and for the same reason.
    @ViewBuilder private var empty: some View {
        let mine = recentRows
        if !mine.isEmpty {
            recentHead
            ForEach(mine, id: \.entry.id) { r in
                recentRow(r)
            }
            Divider().padding(.top, 10)
        }
        let near = Editorial.suggestions(catalogue: catalogue, origin: origin, excluding: [], limit: 4)
        if !near.isEmpty {
            head("Near you")
            ForEach(near) { t in
                row(t.shownName, "\(t.shownCommonName) · \(t.shownCity)", "tree") { pick(.tree(t)) }
            }
        }
        head("Places worth a trip")
        ForEach(biggestCities.prefix(6), id: \.slug) { c in
            row(PlaceShown.name(c.name), "\(PlaceShown.country(c.country)) · \(treesLabel(c.count))", "building.2") {
                pick(.city(slug: c.slug, name: c.name, lat: c.lat, lng: c.lng))
            }
        }
    }

    // MARK: - what a query shows

    @ViewBuilder private var results: some View {
        let r = ranked
        let showPlaces = lane == .top || lane == .places
        let showSpecies = lane == .top || lane == .species
        let showTrees = lane == .top || lane == .trees
        let who = (lane == .top || lane == .people) ? peopleShown : []
        let empty = (!showPlaces || r.places.isEmpty)
            && (!showSpecies || r.species.isEmpty)
            && (!showTrees || r.trees.isEmpty)
            && who.isEmpty

        // NOTHING OF OURS BEGINS SO, BUT IT IS A PLACE (Hidde, 2026-10-25, and
        // every place since 2026-12-17). On Top results and Places, the lanes
        // a place belongs in. A species by that name comes first: Cedar and
        // Linden are towns too.
        let ours = r.places.isEmpty && r.species.isEmpty && r.trees.isEmpty
        let asksForPlaces = lane == .top || lane == .places
        let answer = asksForPlaces ? placeAnswer : nil
        let after = lane == .top && !r.species.isEmpty
        if let answer, !after {
            elsewhere(answer, shown: [])
        } else if ours && asksForPlaces && answered == query && who.isEmpty {
            // The 16 every row on this screen starts at.
            Text("Nothing matches “\(query)”. Check the spelling, or try a town nearby.")
                .font(.subheadline).foregroundStyle(Brand.inkSoft)
                .fixedSize(horizontal: false, vertical: true)
                .padding(.horizontal, 16).padding(.top, 24)
        } else if empty && !(ours && asksForPlaces) {
            Text("Nothing under \(lane.label.lowercased()). Try Top results.")
                .font(.subheadline).foregroundStyle(Brand.inkSoft)
                .padding(.horizontal, 16).padding(.top, 24)
        }
        if (answer == nil || after) && showPlaces && !r.places.isEmpty {
            if lane == .top { head("Places") }
            ForEach(r.places, id: \.id) { p in
                row(p.name, p.sub, p.icon) { pick(p.hit) }
            }
        }
        if showSpecies && !r.species.isEmpty {
            if lane == .top { head("Species") }
            ForEach(r.species, id: \.self) { s in
                row(SpeciesShown.name(s), speciesSub(s), "leaf") { pick(.species(s)) }
            }
        }
        if let answer, after { elsewhere(answer, shown: r.places.map(\.id)) }
        if showTrees && !r.trees.isEmpty {
            if lane == .top { head("Trees") }
            ForEach(r.trees) { t in
                row(t.shownName, "\(t.shownCommonName) · \(t.shownCity)", "tree") { pick(.tree(t)) }
                    .accessibilityIdentifier("search-result-tree")
            }
        }
        // Below everything of ours, as Spotify puts people under the music.
        if !who.isEmpty {
            if lane == .top { head("People") }
            ForEach(who, id: \.user_id) { p in
                personRow(p)
            }
        }
    }

    /// row()'s numbers, with the round picture of Find people where the icon
    /// stands: 28 wide and 10 after it, so the name starts where every other
    /// row's name does (16 + 24 + 14).
    private func personRow(_ p: Profiles.Profile) -> some View {
        Button { pick(.person(p.user_id)) } label: {
            HStack(spacing: 10) {
                ZStack {
                    Circle().fill(Brand.moss.opacity(0.12))
                    if let url = p.avatar_url, let u = URL(string: url) {
                        TreePhoto(url: u) { Color.clear }
                            .clipShape(.circle)
                    } else if let first = p.display_name.first {
                        Text(String(first).uppercased())
                            .font(.brand(12, .black, relativeTo: .caption))
                            .foregroundStyle(Brand.moss)
                    }
                }
                .frame(width: 28, height: 28)
                highlighted(p.display_name)
                    .font(.brand(16, .regular)).foregroundStyle(Brand.ink)
                    .lineLimit(1)
                Spacer(minLength: 8)
            }
            .padding(.horizontal, 16).frame(minHeight: 56)
            .contentShape(.rect)
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier("search-result-person")
    }

    /// The grey card when the town has no tree of ours, our own places among
    /// the answers, the rest on the map, and the nearest tree. Our places that
    /// matched only in passing (Brno via "Bërno") are left out, as on the
    /// website; species and trees follow.
    @ViewBuilder private func elsewhere(_ a: PlaceAnswer, shown: [String]) -> some View {
        if let town = a.card {
            EmptyPlaceCard(place: town.name)
                .padding(.horizontal, 16).padding(.top, 18)
        }
        let ours = a.ours.compactMap(placeRow).filter { !shown.contains($0.id) }
        if !(ours.isEmpty && a.rest.isEmpty) { head("Places") }
        ForEach(ours, id: \.id) { p in
            row(p.name, p.sub, p.icon) { pick(p.hit) }
        }
        ForEach(a.rest) { p in
            Button { pick(.place(name: p.name, lat: p.lat, lng: p.lng, span: p.span)) } label: {
                EmptyPlaceRow(name: p.name,
                              sub: p.place.isEmpty ? String(localized: "Show on the map") : String(localized: "\(p.place) · show on the map"),
                              icon: "mappin.and.ellipse")
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("empty-place-town")
        }
        if let top = a.from, let n = nearestToTop {
            head("Nearest tree")
            Button { pick(.tree(n.tree)) } label: {
                EmptyPlaceRow(name: n.tree.shownName,
                              sub: String(localized: "\(EmptyPlace.distance(n.km, units.unit)) from \(top.name) · \(n.tree.shownCity)"),
                              icon: "tree")
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("empty-place-nearest")
        }
    }

    struct Place {
        let id: String
        let name: String
        let sub: String
        let icon: String
        let hit: Hit
    }

    /// The website's hierarchy, in Swift. Countries whose name starts with the
    /// query come first, then cities, then species, and trees only once the
    /// query is four characters or more and matches the start of a word.
    /// Worked out once per query and lane, and read back by every place that
    /// asks (the result list and the town card) until either changes.
    private var ranked: (places: [Place], species: [String], trees: [Tree]) {
        let idx = index   // first: a new catalogue clears the remembered result
        let key = RankedKey(query: query, lane: lane, lat: origin.lat, lng: origin.lng)
        if cache.rankedKey == key { return cache.ranked }
        let out = rank(idx)
        cache.rankedKey = key
        cache.ranked = out
        return out
    }

    private func rank(_ idx: SearchIndex) -> (places: [Place], species: [String], trees: [Tree]) {
        let q = Self.fold(query)
        guard q.count >= 2 else { return ([], [], []) }

        var places: [Place] = []
        // A country answers to its name in every language too (Suisse,
        // Zwitserland, スイス; Hidde 2026-12-08), on the start of any word,
        // as the website's search does (search-form.ts countryAlt).
        let countryOther = { (name: String) in
            catalogue.facets.aka(country: name).contains { Self.startsAWord(Self.fold($0), q) }
        }
        for c in countries where Self.fold(c.name).hasPrefix(q) || countryOther(c.name) {
            places.append(countryPlace(c))
        }
        // A US state answers like a country, in every language (Kalifornien,
        // Californië; Hidde 2026-12-08), where the website has its page; its
        // places answer to its names too (search-form.ts stateAlt).
        let stateNamed = { (st: USState) in
            Self.fold(st.name).hasPrefix(q) || (st.aka ?? []).contains { Self.startsAWord(Self.fold($0), q) }
        }
        for st in catalogue.facets.states where st.page != nil && stateNamed(st) {
            places.append(statePlace(st))
        }
        for c in biggestCities {
            let n = Self.fold(c.name)
            // Sevilla finds Seville: the other-language names travel in
            // browse.json, the same list the website's search reads.
            let other = catalogue.facets.aka(city: c.slug).contains { Self.startsAWord(Self.fold($0), q) }
            if Self.startsAWord(n, q) || Self.fold(c.country).hasPrefix(q) || n.contains(q) || other
                || countryOther(c.country)
                || (catalogue.facets.state(city: c.slug).map(stateNamed) ?? false) {
                places.append(Self.cityPlace(c))
            }
        }
        // Word-start rather than string-start, so "oak" finds Holm Oak and
        // Pedunculate Oak. The website matches the head of the name only,
        // which is right for a keyboard-and-mouse dropdown and wrong on a
        // phone, where nobody types "pedunculate".
        // And the scientific name, word-start too, so "quercus" and "robur"
        // both find Pedunculate Oak (2026-10-03). iNaturalist's autocomplete
        // answers to either name; the website's search does the same.
        // And every other name it goes by, in any of our languages, one
        // letter off included (2026-10-31): the one matcher every species
        // list uses, Kit/SpeciesSearch.swift.
        let species = catalogue.filterSpecies(allSpecies, query: query).map(\.name)

        var trees: [Tree] = []
        if q.count >= 4 || lane == .trees {
            trees = Editorial.rank(idx.treesNamed(q), origin: origin)
        }
        // Eight rows, the website's budget: places first, two species, and
        // trees only in whatever room is left.
        // On TOP RESULTS the budget is eight rows, and each kind takes more of
        // them when the others leave room: two species is right when six
        // places matched and absurd when the query was "oak". Ask for one kind
        // by name and the budget goes away, because a lane called Species that
        // shows two of eleven is a lie about what we have.
        guard lane == .top else {
            return (Array(places.prefix(40)), Array(species.prefix(40)), Array(trees.prefix(40)))
        }
        let p = Array(places.prefix(6))
        let s = Array(species.prefix(p.isEmpty ? 6 : 2))
        let room = max(0, 8 - p.count - s.count)
        return (p, s, Array(trees.prefix(min(room, p.isEmpty ? 5 : 2))))
    }

    // MARK: - recent searches

    /// Every pick goes through here: recorded on the account (signed in only,
    /// what was picked and never what was typed), then handed to the caller.
    /// The upsert is its own task so it outlives this screen's dismissal.
    private func pick(_ hit: Hit) {
        if account.isSignedIn, let e = entry(for: hit) {
            let store = recent, acct = account
            Task { await store.record(e, token: await acct.freshToken()) }
        }
        onQuery?(query)
        onPick(hit)
        close()
    }

    private func entry(for hit: Hit) -> RecentSearches.Entry? {
        switch hit {
        case .city(let slug, let name, _, _):
            let c = index.cityBySlug[slug]
            return .init(kind: "city", ref: slug, label: name,
                         sub: c.map { "\($0.country) · \(treesLabel($0.count))" } ?? "")
        case .country(let name):
            return .init(kind: "country", ref: name, label: name,
                         sub: countries.first { $0.name == name }.map(countrySub) ?? "")
        case .species(let s):
            return .init(kind: "species", ref: s, label: s,
                         sub: treesLabel(catalogue.trees(ofSpecies: s).count))
        case .tree(let t):
            return .init(kind: "tree", ref: t.id, label: t.name, sub: "\(t.commonName) · \(t.city)")
        // Only a town: the account keeps a point, not how wide to look at it.
        case .place(_, _, _, let span) where span != EmptyPlace.spanMetres:
            return nil
        case .place(let name, let lat, let lng, _):
            return .init(kind: "place", ref: String(format: "%.4f,%.4f", lat, lng), label: name,
                         sub: "Show on the map")
        // A person is not a search the account remembers: recent_searches
        // holds places, species and trees, the same rows the website reads.
        // Nor a state: that table takes city, country, species, tree, place.
        case .person, .state:
            return nil
        }
    }

    private func countrySub(_ c: (name: String, count: Int, cities: Int)) -> String {
        c.cities == 1 ? String(localized: "\(treesLabel(c.count)) in 1 place")
                      : String(localized: "\(treesLabel(c.count)) in \(c.cities) places")
    }

    private struct RecentRow {
        let entry: RecentSearches.Entry
        let name: String
        let sub: Text
        let hit: Hit
    }

    /// The account's rows, each read against today's catalogue so the sub
    /// line is today's (the same line the result rows draw). A row whose city,
    /// tree or species is no longer ours is left out.
    private var recentRows: [RecentRow] {
        guard !recent.rows.isEmpty else { return [] }
        return recent.rows.compactMap { e in
            switch e.kind {
            case "city":
                guard let c = index.cityBySlug[e.ref] else { return nil }
                return RecentRow(entry: e, name: PlaceShown.name(c.name), sub: Text("\(PlaceShown.country(c.country)) · \(treesLabel(c.count))"),
                                 hit: .city(slug: c.slug, name: c.name, lat: c.lat, lng: c.lng))
            case "country":
                guard let c = countries.first(where: { $0.name == e.ref }) else { return nil }
                return RecentRow(entry: e, name: PlaceShown.country(c.name), sub: Text(countrySub(c)), hit: .country(c.name))
            case "species":
                guard allSpecies.contains(e.ref) else { return nil }
                return RecentRow(entry: e, name: SpeciesShown.name(e.ref), sub: speciesSub(e.ref), hit: .species(e.ref))
            case "tree":
                guard let t = catalogue.tree(e.ref) else { return nil }
                return RecentRow(entry: e, name: t.shownName, sub: Text("\(t.shownCommonName) · \(t.shownCity)"), hit: .tree(t))
            case "place":
                let p = e.ref.split(separator: ",").compactMap { Double($0) }
                guard p.count == 2 else { return nil }
                return RecentRow(entry: e, name: e.label, sub: Text(e.sub.isEmpty || e.sub == "Show on the map" ? String(localized: "Show on the map") : e.sub),
                                 hit: .place(name: e.label, lat: p[0], lng: p[1], span: EmptyPlace.spanMetres))
            default:
                return nil
            }
        }
    }

    /// The section head, as head() draws it, with Clear all at the right end
    /// (Google Maps' and Instagram's place for it). The tap area is 44 tall
    /// without making the head any taller.
    private var recentHead: some View {
        HStack(alignment: .firstTextBaseline) {
            Text("Recent")
                .font(.eyebrow).textCase(.uppercase).tracking(0.8)
                .foregroundStyle(Brand.inkSoft)
            Spacer(minLength: 8)
            Button {
                let store = recent, acct = account
                Task { await store.clear(token: await acct.freshToken()) }
            } label: {
                Text("Clear all")
                    .font(.system(size: 14, weight: .semibold))
                    .foregroundStyle(Brand.moss)
                    .padding(.vertical, 12).padding(.leading, 12)
                    .contentShape(.rect)
                    .padding(.vertical, -12).padding(.leading, -12)
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("recent-clear")
        }
        .padding(.horizontal, 16).padding(.top, 18).padding(.bottom, 6)
    }

    /// row()'s numbers exactly (14 between icon and text, the 24-wide icon at
    /// 17, 2 between name and sub, 16 in, 56 tall), with the clock in the
    /// grey of history and a cross at the end that removes this one.
    private func recentRow(_ r: RecentRow) -> some View {
        HStack(spacing: 0) {
            Button { pick(r.hit) } label: {
                HStack(spacing: 14) {
                    Image(systemName: "clock.arrow.circlepath")
                        .font(.system(size: 17))
                        .foregroundStyle(Brand.inkSoft)
                        .frame(width: 24)
                    VStack(alignment: .leading, spacing: 2) {
                        Text(r.name).fontWeight(.bold)
                            .font(.brand(16, .regular)).foregroundStyle(Brand.ink)
                            .lineLimit(1)
                        r.sub.font(.caption).foregroundStyle(Brand.inkSoft).lineLimit(1)
                    }
                    Spacer(minLength: 8)
                }
                .padding(.leading, 16).frame(minHeight: 56)
                .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .accessibilityIdentifier("recent-row")
            Button {
                let store = recent, acct = account, e = r.entry
                Task { await store.remove(e, token: await acct.freshToken()) }
            } label: {
                Image(systemName: "xmark")
                    .font(.system(size: 14, weight: .semibold))
                    .foregroundStyle(Brand.inkSoft)
                    .frame(width: 44, height: 44)
                    .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .padding(.trailing, 2)
            .accessibilityLabel("Remove \(r.name) from recent")
        }
    }

    /// Three rows for `-recentdemo`, from what the catalogue holds: a country,
    /// a city and a tree in it, the mock's Canada, Lisbon and a Lisbon tree.
    private var demoRecent: [RecentSearches.Entry] {
        var out: [RecentSearches.Entry] = []
        if let k = countries.first(where: { $0.name == "Canada" }) ?? countries.first,
           let e = entry(for: .country(k.name)) { out.append(e) }
        let cities = biggestCities
        if let c = cities.first(where: { $0.slug == "lisbon" }) ?? cities.first,
           let e = entry(for: .city(slug: c.slug, name: c.name, lat: c.lat, lng: c.lng)) {
            out.append(e)
            let ts = catalogue.trees.filter { $0.citySlug == c.slug }
            if let t = ts.first(where: { $0.name.localizedCaseInsensitiveContains("dragon") }) ?? ts.first,
               let e2 = entry(for: .tree(t)) { out.append(e2) }
        }
        return out
    }

    // MARK: - the pieces

    private func head(_ t: LocalizedStringKey) -> some View {
        Text(t)
            .font(.eyebrow).textCase(.uppercase).tracking(0.8)
            .foregroundStyle(Brand.inkSoft)
            // 16, matching the field above and every card in the app. It was
            // 20 here and in the rows below, so this screen carried two left
            // margins four points apart, which is the drift appfit exists to
            // name and which it only saw once it was pointed at a large phone
            // (2026-08-25).
            .padding(.horizontal, 16).padding(.top, 18).padding(.bottom, 6)
    }

    private func row(_ name: String, _ sub: String, _ icon: String,
                     _ act: @escaping () -> Void) -> some View {
        row(name, Text(sub), icon, act)
    }

    private func row(_ name: String, _ sub: Text, _ icon: String,
                     _ act: @escaping () -> Void) -> some View {
        Button(action: act) {
            HStack(spacing: 14) {
                Image(systemName: icon)
                    .font(.system(size: 17))
                    .foregroundStyle(Brand.moss)
                    .frame(width: 24)
                VStack(alignment: .leading, spacing: 2) {
                    highlighted(name)
                        .font(.brand(16, .regular)).foregroundStyle(Brand.ink)
                        .lineLimit(1)
                    sub.font(.caption).foregroundStyle(Brand.inkSoft).lineLimit(1)
                }
                Spacer(minLength: 8)
            }
            .padding(.horizontal, 16).frame(minHeight: 56)
            .contentShape(.rect)
        }
        .buttonStyle(.plain)
    }

    /// The letters you typed, in bold, wherever they sit in the name. Komoot
    /// does this and it is the difference between reading a list and seeing
    /// why each row is in it.
    private func highlighted(_ name: String) -> Text {
        let q = Self.fold(query)
        guard q.count >= 2, let r = Self.fold(name).range(of: q) else {
            return Text(name).fontWeight(.bold)
        }
        let lo = Self.fold(name).distance(from: Self.fold(name).startIndex, to: r.lowerBound)
        let hi = lo + q.count
        let chars = Array(name)
        guard hi <= chars.count else { return Text(name).fontWeight(.bold) }
        return Text(String(chars[0..<lo]))
            + Text(String(chars[lo..<hi])).fontWeight(.black)
            + Text(String(chars[hi...])).fontWeight(.bold)
    }

    /// The scientific name in italics before the count, iNaturalist's row:
    /// common name on top, Latin beneath. It is also how somebody who typed
    /// "robur" sees why Pedunculate Oak answered.
    private func speciesSub(_ s: String) -> Text {
        var count = Text(treesLabel(catalogue.trees(ofSpecies: s).count))
        if let sci = catalogue.scientificName(of: s) { count = scientificNameText(sci) + Text(" · ") + count }
        // The name that answered, when it was not the one on top: somebody
        // who typed "stieleiche" sees Stieleiche over Pedunculate Oak.
        guard let via = catalogue.speciesHit(s, query: query)?.via else { return count }
        return Text(via) + Text(" · ") + count
    }

    /// Does the query start the name, or start any word inside it?
    private static func startsAWord(_ name: String, _ q: String) -> Bool {
        name.hasPrefix(q) || name.contains(" " + q)
    }

    /// Case and accents folded, so Cadiz finds Cádiz and Zurich finds Zürich.
    static func fold(_ s: String) -> String {
        s.folding(options: [.diacriticInsensitive, .caseInsensitive], locale: .current)
    }

    /// A named struct rather than a six-part tuple: the tuple version put the
    /// type-checker over its budget in one expression.
    struct CityRow: Identifiable {
        let slug: String
        let name: String
        let country: String
        let count: Int
        let lat: Double
        let lng: Double
        var id: String { slug }
    }

    // BUILT ONCE PER CATALOGUE, not once per read (2026-11-04). These were
    // computed properties, so every keystroke rebuilt a centre for every city
    // and sorted them several times over (the ranking, the exact-name check,
    // the recent rows and the empty state each asked), and from four letters
    // folded every tree name again. The search screen now builds them the
    // first time it is drawn and reads them back after.
    private var biggestCities: [CityRow] { index.cities }
    private var countries: [(name: String, count: Int, cities: Int)] { index.countries }
    private var allSpecies: [String] { index.species }

    private var index: SearchIndex { cache.index(for: catalogue) }

    /// Everything the search reads from the catalogue that does not depend
    /// on what was typed.
    struct SearchIndex {
        let cities: [CityRow]
        let cityBySlug: [String: CityRow]
        let countries: [(name: String, count: Int, cities: Int)]
        /// Every tree with its name folded, in catalogue order.
        let foldedNames: [(tree: Tree, folded: String)]
        /// Our species, most trees first (Catalogue.speciesByTreeCount).
        let species: [String]

        init(_ catalogue: Catalogue) {
            var out: [CityRow] = []
            for (slug, ts) in catalogue.citiesWithTrees {
                let n = Double(ts.count)
                var la = 0.0, ln = 0.0
                for t in ts { la += t.lat; ln += t.lng }
                out.append(CityRow(slug: slug, name: ts[0].city, country: ts[0].country,
                                   count: ts.count, lat: la / n, lng: ln / n))
            }
            // The most VISITED first, as the website sorts it (Hidde, 2026-09-26:
            // "niet met de meeste bomen maar de meest bezochte pagina's"). The
            // figure is the website's, sent in browse.json; tree count breaks ties.
            let pop = { (slug: String) in catalogue.facets.popularity(city: slug) }
            cities = out.sorted { (pop($0.slug), $0.count) > (pop($1.slug), $1.count) }
            cityBySlug = Dictionary(cities.map { ($0.slug, $0) }, uniquingKeysWith: { a, _ in a })
            countries = catalogue.countriesWithTrees.map {
                (name: $0.key, count: $0.value.count, cities: Set($0.value.map(\.citySlug)).count)
            }
            .sorted { $0.count > $1.count }
            // Both titles: a Dutch phone finds "De eik van Baarn" by either.
            foldedNames = catalogue.trees.map { t in (tree: t, folded: MapSearch.fold(t.shownName == t.name ? t.name : t.name + " " + t.shownName)) }
            species = catalogue.speciesByTreeCount()
        }

        /// Trees whose name starts with the query or has a word that does,
        /// in catalogue order. `q` is already folded.
        func treesNamed(_ q: String) -> [Tree] {
            foldedNames.filter { $0.folded.hasPrefix(q) || $0.folded.contains(" " + q) }.map(\.tree)
        }
    }

    /// A class, so filling it while drawing changes nothing SwiftUI watches
    /// (the map's TreesMemo pattern).
    final class SearchCache {
        nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why
        // SHARED BY EVERY OPENING (Hidde, 2026-12-09: "wanneer je zoek aanklikt
        // in Discover gaat het een beetje clunky en langzaam"). The search is
        // built anew each time it opens, and with it this cache, so every tap
        // on the bar folded every tree's name and counted every species again
        // before the first frame. One index per catalogue, kept for the app.
        @MainActor private static var built: SearchIndex?
        @MainActor private static var builtFor: (version: String, count: Int)?

        /// Built ahead, while nobody is waiting on it (Discover and the map
        /// call this once they are on screen).
        @MainActor static func warm(_ catalogue: Catalogue) { _ = SearchCache().index(for: catalogue) }
        var rankedKey: RankedKey?
        var ranked: (places: [Place], species: [String], trees: [Tree]) = ([], [], [])

        func index(for catalogue: Catalogue) -> SearchIndex {
            if let b = Self.built, let k = Self.builtFor,
               k.version == catalogue.version, k.count == catalogue.trees.count { return b }
            let b = SearchIndex(catalogue)
            Self.built = b
            Self.builtFor = (catalogue.version, catalogue.trees.count)
            rankedKey = nil
            return b
        }
    }
    struct RankedKey: Equatable {
        let query: String, lane: Lane, lat: Double, lng: Double
    }
    @State private var cache = SearchCache()
}

/// THE ONE SEARCH BAR (Hidde, 2026-12-09: "de search op map en discover net
/// iets anders ... ik zou deze hetzelfde opbouwen zowel qua component als
/// transitie ... mn voorkeur gaat uit naar de opmaak van de map zoekbalk";
/// and "ik wil gewoon dat de zoekbalk die inklikt blijft staan en wordt
/// gebruikt, maar dat er een witte achtergrond achter komt"). Google Maps and
/// Apple Maps: the bar you tap is the bar you type in; the screen behind it
/// turns white and the suggestions come in under it. The map's bar, Discover's
/// bar and the field in MapSearch all wear these numbers.
enum SearchBar {
    static let height: CGFloat = 50
    static let top: CGFloat = 6
    static let gap: CGFloat = 8
    static let iconWidth: CGFloat = 20
    static let icon = Font.system(size: 17, weight: .semibold)
    static let text = Font.system(size: 16, weight: .medium)

    /// Opens the search on top of the bar, with no slide up from below.
    static func open(_ set: () -> Void) {
        var t = Transaction(); t.disablesAnimations = true
        withoutSlide { withTransaction(t) { set() } }
    }
}

extension View {
    /// The bar's capsule: the same on Map, Discover and while typing.
    func searchBarFace() -> some View {
        self.padding(.horizontal, 16).frame(height: SearchBar.height)
            .background(Brand.surface, in: .capsule)
            .overlay { Capsule().strokeBorder(Brand.hairline, lineWidth: 1) }
            .contentShape(.capsule)
            .shadow(color: .black.opacity(0.10), radius: 8, y: 2)
    }
}
