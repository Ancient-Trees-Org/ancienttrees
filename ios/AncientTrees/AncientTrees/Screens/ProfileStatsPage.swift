// What somebody added, as numbers: the row on a profile, and the page it opens.
//
// Reference: Google Maps' Local Guides profile (contributions as counts, a tap
// opens them) and Reddit's karma under a name; CONVENTIONS.md "What somebody
// added, as counts on a profile" (2026-12-22). Hidde, 2026-12-21 on the design
// with real profiles: "die ziet er een stuk beter uit". Free on every profile.
// The leaderboard is a card that says it is coming with Plus, and asks.
// The website draws the same in components/ProfileStats.astro.

import SwiftUI

/// Three numbers under the name; the whole row opens the page. The page draws
/// the same row at its top, where it opens nothing.
struct StatsRow: View {
    let userId: String
    let name: String
    var reload = 0
    /// My trees draws it in the sheet's drag handle, where a Button eats the drag.
    var inSheetHeader = false
    /// The air above the row, its own and only while there is a row: it stands
    /// in a stack without spacing under the header. Taking a stack's spacing back
    /// with a negative padding did nothing, because no view is less than 0 high,
    /// so a profile without numbers stood 12 lower (Android check, 2026-12-24).
    var gap: CGFloat = 16

    @Environment(Profiles.self) private var profiles
    @Environment(Account.self) private var account
    @Environment(Navigator.self) private var navigator
    @State private var stats: ProfileStats?

    var body: some View {
        Group {
            if let s = stats ?? ProfileStats.last[userId]?.stats, !s.isEmpty {
                Group {
                    if inSheetHeader { row(s).sheetTap { open() } } else {
                        Button(action: open) { row(s) }.buttonStyle(.plain)
                    }
                }
                .padding(.top, gap)
            } else {
                Color.clear.frame(height: 0)
            }
        }
        .task(id: "\(userId)-\(reload)") {
            stats = await ProfileStats.load(userId, fresh: reload > 1, profiles: profiles, account: account)
        }
    }

    private func open() {
        Measure.event("stats-open", ["whose": name.isEmpty ? "mine" : "other"])
        navigator.push = .stats(userId: userId, name: name)
    }

    private func row(_ s: ProfileStats) -> some View {
        // The quiet arrow that says it opens (Hidde, 2026-12-22: "de subtiele pijl
        // achter de stats ... wel goed"), beside the three columns.
        HStack(spacing: 0) {
            Numbers(stats: s)
            Image(systemName: "chevron.right").font(.caption.weight(.semibold))
                .foregroundStyle(Brand.inkSoft.opacity(0.6)).accessibilityHidden(true)
        }
            .contentShape(.rect)
            .accessibilityElement(children: .combine)
            .accessibilityAddTraits(.isButton)
            .accessibilityIdentifier("profile-stats-row")
    }

    struct Numbers: View {
        let stats: ProfileStats
        @Environment(\.dynamicTypeSize) private var typeSize
        var body: some View { row(stats) }

    /// POLARSTEPS' ROW, measured on Hidde's own profile (2026-12-22: "zou je de
    /// opzet qua fontsize en uitlijning van polarsteps kunnen jatten"): the first
    /// number 8 in from the picture above it, three equal columns, a hairline 31
    /// tall between them with 13 after it, 17 over 13.
    private func row(_ s: ProfileStats) -> some View {
        // Equal columns, and a long word ("premières trouvailles") takes what it
        // needs from the other two; at the largest text one under the other.
        ViewThatFits(in: .horizontal) {
            columns(s, whole: true)
            if typeSize.isAccessibilitySize {
                VStack(alignment: .leading, spacing: 8) { cells(s, whole: false, stacked: true) }
            } else {
                columns(s, whole: false)
            }
        }
        .padding(.horizontal, 8)
        .fixedSize(horizontal: false, vertical: true)
        .frame(minHeight: 44)
    }

    private func columns(_ s: ProfileStats, whole: Bool) -> some View {
        HStack(alignment: .center, spacing: 0) { cells(s, whole: whole) }
    }

    @ViewBuilder private func cells(_ s: ProfileStats, whole: Bool, stacked: Bool = false) -> some View {
        // Collected first (Hidde, 2026-12-22: "is de volgorde 27 collected, finds,
        // photos niet beter?"): the one number everybody has.
        stat(s.collected, String(localized: "collected", comment: "under a number: trees collected"), first: true, whole: whole)
        stat(s.found, StatWords.found(s.found), first: stacked, seal: true, whole: whole)
        stat(s.photos, StatWords.photos(s.photos), first: stacked, whole: whole)
    }

    private func stat(_ n: Int, _ label: String, first: Bool = false, seal: Bool = false, whole: Bool) -> some View {
        VStack(alignment: .leading, spacing: 0) {
            HStack(spacing: 4) {
                Text(n, format: .number).font(.brand(17, .bold, relativeTo: .headline)).foregroundStyle(Brand.ink)
                if seal, n > 0 { FirstFindSeal(size: 14) }
            }
            Text(label).font(.footnote).foregroundStyle(Brand.inkSoft)
                .lineLimit(1).minimumScaleFactor(0.7)
                .fixedSize(horizontal: whole, vertical: false)
        }
        .padding(.leading, first ? 0 : 13)
        .padding(.trailing, 6)
        .frame(maxWidth: .infinity, alignment: .leading)
        .overlay(alignment: .leading) {
            if !first { Rectangle().fill(Brand.hairline).frame(width: 1, height: 31) }
        }
    }
}
}

/// The words under a number, one or more.
enum StatWords {
    static func found(_ n: Int) -> String { n == 1 ? String(localized: "first find", comment: "under the number 1") : String(localized: "first finds", comment: "under a number") }
    static func photos(_ n: Int) -> String { n == 1 ? String(localized: "photo", comment: "under the number 1") : String(localized: "photos", comment: "under a number") }
}

struct ProfileStatsPage: View {
    let userId: String
    /// Empty on your own.
    let name: String
    let catalogue: Catalogue
    let origin: (lat: Double, lng: Double)

    @Environment(Profiles.self) private var profiles
    @Environment(Account.self) private var account
    @Environment(Navigator.self) private var navigator
    @Environment(\.locationState) private var location
    @Environment(Units.self) private var units
    @State private var toFind: ToFind?
    @Environment(Saved.self) private var saved
    @State private var next: (tree: Tree, km: Double)?
    private struct ToFind: Identifiable { let kind: ProfileStats.Kind; var id: String { kind.name } }
    @State private var stats: ProfileStats?
    @State private var loaded = false
    @State private var allSpecies = false
    /// Worked out once: it reads every tree on the map.
    @State private var missing: [ProfileStats.Kind] = []
    /// The part of every species on the map they have, in percent.
    @State private var share = 0
    @Environment(\.dynamicTypeSize) private var typeSize

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 12) {
                Text(name.isEmpty ? String(localized: "Your trees") : String(localized: "\(name)'s trees"))
                    .font(.brand(26, .bold, relativeTo: .largeTitle)).foregroundStyle(Brand.ink)
                    .accessibilityAddTraits(.isHeader)
                    .accessibilityIdentifier("stats-title")
                if let s = stats { numbers(s) } else if loaded {
                    Text("We can't show this right now.").font(.callout).foregroundStyle(Brand.inkSoft)
                } else {
                    ProgressView().frame(maxWidth: .infinity, minHeight: 160)
                }
            }
            .padding(.horizontal, 16).padding(.top, 4).padding(.bottom, 40)
        }
        .refreshable { await load(fresh: true) }
        .brandGround()
        .navigationBarTitleDisplayMode(.inline)
        .task { await load(fresh: false) }
        .task(id: "\(location.known) \(stats?.trees.count ?? -1) \(saved.collectedIds.count)") {
            guard name.isEmpty, location.known, let s = stats else { next = nil; return }
            let all = catalogue.trees, have = saved.collectedIds.union(s.trees), at = origin
            next = await Task.detached { ProfileStats.oldestNear(all, without: have, lat: at.lat, lng: at.lng) }.value
        }
        .sheet(item: $toFind) { findSpecies($0.kind) }
    }

    /// What is used on this page (Hidde, 2026-12-23): which part, never which tree.
    private func tap(_ what: String) { Measure.event("stats-tap", ["what": what, "whose": name.isEmpty ? "mine" : "other"]) }

    // MARK: a species still to collect

    /// A GREY ONE LEADS TO A TREE (Hidde, 2026-12-23, after eBird's Targets: what
    /// you miss, with where to find it): the nearest one and the map, and its
    /// picture and name open the species' page. Without a location nothing is
    /// called near. On somebody else's page it does not say who has it.
    private func findSpecies(_ k: ProfileStats.Kind) -> some View {
        let near = location.known ? ProfileStats.nearest(k.trees, lat: origin.lat, lng: origin.lng) : nil
        let face = catalogue.face(species: k.name) ?? k.trees[0]
        let t = near?.tree ?? face
        return BrandSheet(
            title: SpeciesShown.name(k.name),
            message: !name.isEmpty ? nil : near == nil ? String(localized: "Not collected yet") : String(localized: "Not collected yet. This one is nearest to you."),
            // The light one: a full green button was "agressief" here (Hidde, 2026-12-23).
            buttons: [.secondary(String(localized: "Show on the map"), id: "species-find-map") {
                tap("find-map"); toFind = nil; navigator.searchOnMap = SearchOnMap(hit: .tree(t))
            }],
            extra: {
                Button { tap("find-tree"); toFind = nil; navigator.push = .tree(t.id) } label: {
                    treeRow(t, [near.map { EmptyPlace.distance($0.km, units.unit) }, t.city])
                        .statsBox()
                }
                .buttonStyle(.plain)
                .accessibilityIdentifier("species-find-tree")
                .padding(.top, 18)
            },
            head: SheetHead(picture: AnyView(picture(face).grayscale(1).opacity(0.4))) {
                tap("find-species"); toFind = nil; navigator.push = .species(k.name)
            })
    }

    private func treeRow(_ t: Tree, _ facts: [String?], place: Int? = nil, toCollect: String? = nil) -> some View {
        HStack(spacing: 12) {
            if let place {
                Text(place, format: .number).font(.brand(20, .bold)).foregroundStyle(Brand.moss).frame(minWidth: 22)
            }
            picture(t).grayscale(toCollect == nil ? 0 : 1).opacity(toCollect == nil ? 1 : 0.5)
                .frame(width: 64, height: 64).background(Brand.surface).clipShape(.rect(cornerRadius: 10))
            VStack(alignment: .leading, spacing: 2) {
                if let toCollect {
                    Text(toCollect).font(.caption.weight(.semibold)).foregroundStyle(Brand.moss).multilineTextAlignment(.leading)
                }
                Text(t.shownName).font(.brand(15, .bold)).foregroundStyle(Brand.ink)
                    .lineLimit(2).multilineTextAlignment(.leading)
                Text(facts.compactMap { $0 }.joined(separator: " · "))
                    .font(.footnote).foregroundStyle(Brand.inkSoft).multilineTextAlignment(.leading)
            }
            Spacer(minLength: 0)
            Image(systemName: "chevron.right").font(.caption.weight(.semibold)).foregroundStyle(Brand.inkSoft.opacity(0.6))
        }
        .padding(10)
        .contentShape(.rect)
    }

    private func load(fresh: Bool) async {
        stats = await ProfileStats.load(userId, fresh: fresh, profiles: profiles, account: account)
        loaded = true
        if let s = stats, missing.isEmpty {
            let all = catalogue.trees, have = ProfileStats.species(s.trees.compactMap { catalogue.tree($0) })
            (missing, share) = await Task.detached { (ProfileStats.missing(all, collected: have), ProfileStats.share(all, collected: have)) }.value
        }
    }

    // Hidde's order (2026-12-22, beside Polarsteps' Travel stats): the counts, the
    // leaderboard, the most loved photograph, then what you collected as
    // collections. Never a table, and a part with nothing in it is not drawn.
    @ViewBuilder private func numbers(_ s: ProfileStats) -> some View {
        let trees = s.trees.compactMap { catalogue.tree($0) }
        StatsRow.Numbers(stats: s)
        LeaderboardSoon()
        if let p = s.popular, let t = catalogue.tree(p.tree) { popular(p, t) }
        countries(ProfileStats.countries(trees))
        oldest(ProfileStats.oldest(trees))
        species(ProfileStats.species(trees))
        ambassador(s.ambassador ?? [])
    }

    // MARK: the most loved

    private func popular(_ p: ProfileStats.Popular, _ t: Tree) -> some View {
        Group {
            section(String(localized: "Most popular contribution"))
            SheetLink(route: .tree(t.id), tapped: { tap("popular") }) {
                // A row like the oldest trees: at full width it was "groot en lomp"
                // (Hidde, 2026-12-23, of three sketches the thumbnail).
                HStack(spacing: 12) {
                    Color.clear.frame(width: 64, height: 64)
                        .overlay { if let url = URL(string: p.photo) { TreePhoto(url: url) { Brand.surfaceMuted } } }
                        .clipShape(.rect(cornerRadius: 10))
                    VStack(alignment: .leading, spacing: 2) {
                        Text(t.shownName).font(.brand(15, .bold)).foregroundStyle(Brand.ink)
                            .lineLimit(2).multilineTextAlignment(.leading)
                        Text(t.city).font(.footnote).foregroundStyle(Brand.inkSoft)
                    }
                    Spacer(minLength: 0)
                    HStack(spacing: 4) {
                        Image(systemName: "heart.fill").font(.system(size: 15)).foregroundStyle(Brand.moss)
                        Text(p.hearts, format: .number).font(.brand(17, .bold)).foregroundStyle(Brand.ink)
                    }
                    .padding(.trailing, 4)
                }
                .padding(10)
                .statsBox()
                .contentShape(.rect)
            }
            .accessibilityIdentifier("stats-popular")
        }
    }

    private func section(_ text: String, _ n: Int? = nil) -> some View {
        (Text(text).foregroundStyle(Brand.ink)
            + Text(verbatim: n.map { "  \($0)" } ?? "").foregroundStyle(Brand.inkSoft))
            .font(.brand(20, .bold, relativeTo: .title3))
            .padding(.top, 20)
            .accessibilityAddTraits(.isHeader)
    }

    private func picture(_ t: Tree) -> some View {
        Group {
            if let url = t.photo?.card { TreePhoto(url: url) { Brand.surfaceMuted } } else {
                ZStack { Brand.surfaceMuted; Image(systemName: "tree").foregroundStyle(Brand.moss.opacity(0.6)) }
            }
        }
    }

    // MARK: the oldest

    @ViewBuilder private func oldest(_ trees: [Tree]) -> some View {
        if !trees.isEmpty {
            section(String(localized: "Oldest trees collected"))
            VStack(spacing: 0) {
                ForEach(Array(trees.enumerated()), id: \.element.id) { i, t in
                    if i > 0 { Rectangle().fill(Brand.hairline).frame(height: 1) }
                    SheetLink(route: .tree(t.id), tapped: { tap("oldest") }) {
                        treeRow(t, [cardAge(t), t.city], place: trees.count > 1 ? i + 1 : nil)
                    }
                    .accessibilityIdentifier(i == 0 ? "stats-oldest" : "stats-oldest-\(i + 1)")
                }
                // ONE TO GO TO (Hidde, 2026-12-23): on your own page, where the
                // phone knows where you are; grey as the species still to collect.
                if let next {
                    Rectangle().fill(Brand.hairline).frame(height: 1)
                    SheetLink(route: .tree(next.tree.id), tapped: { tap("oldest-near") }) {
                        treeRow(next.tree, [cardAge(next.tree), EmptyPlace.distance(next.km, units.unit)],
                                toCollect: String(localized: "Oldest tree near you"))
                            // Under the other pictures, past their numbers.
                            .padding(.leading, trees.count > 1 ? 34 : 0)
                            .background(Brand.mossTint)
                    }
                    .accessibilityIdentifier("stats-oldest-near")
                }
            }
            .clipShape(.rect(cornerRadius: 14))
            .statsBox()
        }
    }

    // MARK: collections

    private var grid: [GridItem] { grid(4) }
    private func grid(_ across: Int) -> [GridItem] {
        Array(repeating: GridItem(.flexible(), spacing: across > 4 ? 4 : 8, alignment: .top), count: typeSize.isAccessibilitySize ? 2 : across)
    }

    private func caption(_ text: String) -> some View {
        Text(text).font(.caption).foregroundStyle(Brand.inkSoft)
            .lineLimit(3).minimumScaleFactor(0.8).multilineTextAlignment(.center)
    }

    /// Only where they have been, never what is missing.
    @ViewBuilder private func countries(_ lands: [ProfileStats.Kind]) -> some View {
        if !lands.isEmpty {
            section(String(localized: "Countries visited"), lands.count)
            // Smaller as there are more (Hidde, 2026-12-22): 52 up to four, 44 up
            // to ten, five in a row, then 36.
            LazyVGrid(columns: grid(lands.count > 4 ? 5 : 4), alignment: .leading, spacing: lands.count > 4 ? 12 : 16) {
                ForEach(lands, id: \.self) { l in
                    let code = PinStart.code(country: l.name)
                    VStack(spacing: 6) {
                        CountryFlag(code: code, size: lands.count > 10 ? 36 : lands.count > 4 ? 44 : 52)
                        caption(code.flatMap { Locale.current.localizedString(forRegionCode: $0) } ?? l.name)
                    }
                    .frame(maxWidth: .infinity)
                    .accessibilityElement(children: .combine)
                }
            }
        }
    }

    private func pictured(_ k: ProfileStats.Kind) -> Bool { (catalogue.face(species: k.name) ?? k.trees[0]).photo != nil }
    private func seen(_ kinds: [ProfileStats.Kind]) -> [ProfileStats.Kind] { kinds.filter(pictured) }
    private func unseen(_ kinds: [ProfileStats.Kind]) -> [ProfileStats.Kind] { kinds.filter { !pictured($0) } }

    @ViewBuilder private func species(_ kinds: [ProfileStats.Kind]) -> some View {
        if !kinds.isEmpty {
            // One without a photograph anywhere comes last, yours too (Hidde, 2026-12-23).
            let mineFirst = seen(kinds) + unseen(kinds), rest = seen(missing) + unseen(missing)
            let have = allSpecies ? mineFirst : Array(mineFirst.prefix(8))
            let grey = allSpecies ? rest : Array(rest.prefix(12 - have.count))
            let greyNames = Set(grey.map(\.name))
            section(String(localized: "Species collected"), kinds.count)
            if share > 0 {
                Text("\((Double(share) / 100).formatted(.percent)) of all species on Ancient Trees")
                    .font(.system(size: 15)).foregroundStyle(Brand.inkSoft).padding(.top, -10)
            }
            LazyVGrid(columns: grid, alignment: .leading, spacing: 16) {
                ForEach(seen(have) + seen(grey) + unseen(have) + unseen(grey), id: \.name) { k in
                    let mine = !greyNames.contains(k.name)
                    VStack(spacing: 6) {
                        // The species' own picture, chosen on the server: grey until
                        // you have it, then the same one in colour.
                        picture(catalogue.face(species: k.name) ?? k.trees[0])
                            .frame(width: 68, height: 68).clipShape(.circle)
                            .grayscale(mine ? 0 : 1).opacity(mine ? 1 : 0.4)
                        caption(SpeciesShown.name(k.name)).opacity(mine ? 1 : 0.7)
                    }
                    .frame(maxWidth: .infinity)
                    .accessibilityElement(children: .combine)
                    .accessibilityValue(mine ? "" : String(localized: "Not collected yet"))
                    // Yours opens its page, a grey one the way to its nearest tree.
                    .modifier(TapSpecies(mine: mine) {
                        tap(mine ? "species-mine" : "species-grey")
                        if mine { navigator.push = .species(k.name) } else { toFind = ToFind(kind: k) }
                    })
                }
            }
            if !allSpecies, kinds.count + missing.count > have.count + grey.count {
                Button(String(localized: "See all")) { tap("species-all"); allSpecies = true }
                    .font(.subheadline.weight(.semibold)).foregroundStyle(Brand.moss)
                    .frame(minHeight: 44).contentShape(.rect)
                    .accessibilityIdentifier("stats-species-all")
            }
        }
    }

    // MARK: the places they look after

    @ViewBuilder private func ambassador(_ places: [ProfileStats.Looks]) -> some View {
        if !places.isEmpty {
            section(String(localized: "Ambassador"))
            VStack(spacing: 0) {
                ForEach(Array(places.enumerated()), id: \.element) { i, p in
                    if i > 0 { Rectangle().fill(Brand.hairline).frame(height: 1) }
                    HStack(spacing: 12) {
                        Image(systemName: "checkmark.seal.fill").font(.system(size: 28)).foregroundStyle(Brand.moss)
                            .accessibilityHidden(true)
                        VStack(alignment: .leading, spacing: 2) {
                            Text(p.place).font(.brand(15, .bold)).foregroundStyle(Brand.ink)
                            if let m = p.month {
                                Text("Since \(m.formatted(.dateTime.month(.wide).year()))").font(.footnote).foregroundStyle(Brand.inkSoft)
                            }
                        }
                        Spacer(minLength: 0)
                    }
                    .padding(14)
                    .accessibilityElement(children: .combine)
                }
            }
            .statsBox()
            .accessibilityIdentifier("stats-ambassador")
        }
    }
}

private struct TapSpecies: ViewModifier {
    let mine: Bool
    let open: () -> Void
    func body(content: Content) -> some View {
        Button(action: open) { content.contentShape(.rect) }
            .buttonStyle(.plain).accessibilityIdentifier(mine ? "stats-species-mine" : "stats-species-grey")
    }
}

/// THE LEADERBOARD, NOT HERE YET (Hidde, 2026-12-22: "een leaderboard waar op
/// staat coming soon under plus let us know if youre interested"). The press
/// puts the account on the list the Plus question already keeps
/// (plus_waitlist), so nothing new is stored. No price. High on the page and
/// worldwide first since the same evening ("leaderbord moet belangrijker zijn",
/// "worldwide boven netherlands").
struct LeaderboardSoon: View {
    @Environment(Account.self) private var account
    @Environment(Profiles.self) private var profiles
    @State private var onList = false
    @State private var busy = false
    @State private var signingIn = false

    var body: some View {
        if AppSwitches.shared.plusAsk {
            VStack(alignment: .leading, spacing: 12) {
                ViewThatFits(in: .horizontal) {
                    HStack(spacing: 10) { title; soon }
                    VStack(alignment: .leading, spacing: 8) { title; soon }
                }
                Text("See where you rank.").font(.callout).foregroundStyle(Brand.inkSoft).padding(.top, -8)
                VStack(spacing: 0) {
                    place(Text("Worldwide")) {
                        Image(systemName: "globe.europe.africa").font(.system(size: 24)).foregroundStyle(Brand.moss)
                    }
                    Rectangle().fill(Brand.hairline).frame(height: 1)
                    if let land, let name = Locale.current.localizedString(forRegionCode: land) {
                        place(Text(verbatim: name)) { CountryFlag(code: land, size: 28) }
                    } else {
                        place(Text("Your country")) {
                            Image(systemName: "flag").font(.system(size: 22)).foregroundStyle(Brand.moss)
                        }
                    }
                }
                .background(Brand.surface, in: .rect(cornerRadius: 12))
                if onList {
                    Label("You're on the list", systemImage: "checkmark")
                        .font(.subheadline.weight(.semibold)).foregroundStyle(Brand.moss)
                        .frame(minHeight: 44)
                        .accessibilityIdentifier("leaderboard-listed")
                } else {
                    // A quiet line, as "See all" (Hidde, 2026-12-22: the green
                    // button was "te heftig"); the answer takes its place.
                    Button(String(localized: "Tell me when it's here")) { press() }
                        .font(.subheadline.weight(.semibold)).foregroundStyle(Brand.moss)
                        .multilineTextAlignment(.leading)
                        .frame(minHeight: 44).contentShape(.rect)
                        .disabled(busy)
                        .accessibilityIdentifier("leaderboard-tellme")
                }
            }
            .padding(16)
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(Brand.mossTint, in: .rect(cornerRadius: 14))
            .padding(.top, 8)
            .sheet(isPresented: $signingIn, onDismiss: { if account.isSignedIn { press() } }) {
                SignInSheet(reason: .feedback)
            }
            .task(id: account.isSignedIn) {
                guard account.isSignedIn, !DemoPeople.on, let t = await account.freshToken() else { return }
                onList = await PlusAnswers.onWaitlist(token: t)
            }
        }
    }

    /// The flag they picked, else the phone's own region.
    private var land: String? {
        [profiles.myCountry, Locale.current.region?.identifier].compactMap { $0 }.first { CountryFlag.emoji($0) != nil }
    }

    private var title: some View {
        Text("Leaderboards").font(.brand(24, .bold, relativeTo: .title2)).foregroundStyle(Brand.ink)
            .accessibilityAddTraits(.isHeader)
    }
    private var soon: some View {
        // White on the green box, as light as the website's was (Hidde, 2026-12-22:
        // "de tag in web ziet er chiller uit").
        Text("Coming soon in Plus").font(.brand(12, .semibold, relativeTo: .caption)).foregroundStyle(Brand.moss)
            .lineLimit(1).fixedSize()
            .padding(.horizontal, 10).padding(.vertical, 4)
            .background(Brand.surface, in: .capsule)
            .dynamicTypeSize(...DynamicTypeSize.accessibility2)
    }
    /// A place on a list that is not there yet: blurred, and it is no number.
    private func place(_ name: Text, @ViewBuilder mark: () -> some View) -> some View {
        HStack(spacing: 12) {
            mark().frame(width: 28, height: 28).accessibilityHidden(true)
            name.font(.brand(16, .semibold)).foregroundStyle(Brand.ink)
            Spacer(minLength: 8)
            Text(verbatim: "#00").font(.brand(22, .bold)).foregroundStyle(Brand.moss).blur(radius: 6)
                .accessibilityHidden(true)
        }
        .padding(.horizontal, 14).padding(.vertical, 8).frame(minHeight: 56)
        .accessibilityElement(children: .combine)
    }

    private func press() {
        guard account.isSignedIn else { signingIn = true; return }
        busy = true
        Task {
            defer { busy = false }
            guard let t = await account.freshToken() else {
                // No signal is not a sign-out (Account.apply).
                if !account.isSignedIn { signingIn = true }
                return
            }
            guard await PlusAnswers.joinWaitlist(token: t) else { return }
            Measure.event("plus-tellme", ["from": "leaderboard"])
            onList = true
        }
    }
}

private extension View {
    /// One white box, the place sheet's (PlaceAsksBox): radius 14, a hairline.
    func statsBox() -> some View {
        background(Brand.surface, in: .rect(cornerRadius: 14))
            .overlay { RoundedRectangle(cornerRadius: 14, style: .continuous).strokeBorder(Brand.hairline, lineWidth: 1) }
    }
}
