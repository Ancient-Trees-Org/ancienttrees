// What somebody added, as numbers: the row on a profile, and the page it opens.
//
// Reference: Google Maps' Local Guides profile (contributions as counts, a tap
// opens them) and Reddit's karma under a name; CONVENTIONS.md "What somebody
// added, as counts on a profile" (2026-12-22). Hidde, 2026-12-21 on the design
// with real profiles: "die ziet er een stuk beter uit". Free on every profile.
// The leaderboard is a card that says it is coming with Plus, and asks.
// The website draws the same in components/ProfileStats.astro.

import SwiftUI

/// Three numbers under the name; the whole row opens the page.
struct StatsRow: View {
    let userId: String
    let name: String
    var reload = 0
    /// My trees draws it in the sheet's drag handle, where a Button eats the drag.
    var inSheetHeader = false
    /// The stack's spacing it stands in, taken back while there is no row, so
    /// a profile without numbers looks as it did.
    var gap: CGFloat = 16

    @Environment(Profiles.self) private var profiles
    @Environment(Account.self) private var account
    @Environment(Navigator.self) private var navigator
    @Environment(\.dynamicTypeSize) private var typeSize
    @State private var stats: ProfileStats?

    var body: some View {
        Group {
            if let s = stats ?? ProfileStats.last[userId]?.stats, !s.isEmpty {
                if inSheetHeader { row(s).sheetTap { open() } } else {
                    Button(action: open) { row(s) }.buttonStyle(.plain)
                }
            } else {
                Color.clear.frame(height: 0).padding(.top, -gap)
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

    /// POLARSTEPS' ROW, measured on Hidde's own profile (2026-12-22: "zou je de
    /// opzet qua fontsize en uitlijning van polarsteps kunnen jatten"): the first
    /// number 8 in from the picture above it, three equal columns, a hairline 31
    /// tall between them with 13 after it, 17 over 13. No chevron, as there: it
    /// took its width out of the third column only.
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
        .contentShape(.rect)
        .accessibilityElement(children: .combine)
        .accessibilityAddTraits(.isButton)
        .accessibilityIdentifier("profile-stats-row")
    }

    private func columns(_ s: ProfileStats, whole: Bool) -> some View {
        HStack(alignment: .center, spacing: 0) { cells(s, whole: whole) }
    }

    @ViewBuilder private func cells(_ s: ProfileStats, whole: Bool, stacked: Bool = false) -> some View {
        stat(s.found, StatWords.found(s.found), first: true, seal: true, whole: whole)
        stat(s.photos, StatWords.photos(s.photos), first: stacked, whole: whole)
        stat(s.collected, String(localized: "collected", comment: "under a number: trees collected"), first: stacked, whole: whole)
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

/// The words under a number, one or more.
enum StatWords {
    static func found(_ n: Int) -> String { n == 1 ? String(localized: "first find", comment: "under the number 1") : String(localized: "first finds", comment: "under a number") }
    static func photos(_ n: Int) -> String { n == 1 ? String(localized: "photo", comment: "under the number 1") : String(localized: "photos", comment: "under a number") }
    static func hearts(_ n: Int) -> String { n == 1 ? String(localized: "heart", comment: "under the number 1") : String(localized: "hearts", comment: "under a number") }
}

struct ProfileStatsPage: View {
    let userId: String
    /// Empty on your own.
    let name: String
    let catalogue: Catalogue

    @Environment(Profiles.self) private var profiles
    @Environment(Account.self) private var account
    @State private var stats: ProfileStats?
    @State private var loaded = false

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
    }

    private func load(fresh: Bool) async {
        stats = await ProfileStats.load(userId, fresh: fresh, profiles: profiles, account: account)
        loaded = true
    }

    @ViewBuilder private func numbers(_ s: ProfileStats) -> some View {
        let trees = s.trees.compactMap { catalogue.tree($0) }
        LazyVGrid(columns: [GridItem(.flexible(), spacing: 10), GridItem(.flexible(), spacing: 10)], spacing: 10) {
            tile(s.found, StatWords.found(s.found), String(localized: "New on the map"), seal: true)
            tile(s.photos, StatWords.photos(s.photos), String(localized: "On the trees' pages"))
            if let h = s.hearts { tile(h, StatWords.hearts(h), String(localized: "On the photos")) }
            tile(s.collected, String(localized: "collected", comment: "under a number: trees collected"), String(localized: "Trees visited"))
        }
        .padding(.top, 4)
        if !trees.isEmpty { places(trees) }
        if let t = ProfileStats.oldest(trees), let years = ProfileStats.years(t) { oldest(t, years) }
        LeaderboardSoon()
    }

    private func section(_ text: LocalizedStringKey) -> some View {
        Text(text).font(.brand(20, .bold, relativeTo: .title3)).foregroundStyle(Brand.ink)
            .padding(.top, 16)
            .accessibilityAddTraits(.isHeader)
    }

    private func tile(_ n: Int, _ label: String, _ sub: String, seal: Bool = false) -> some View {
        VStack(alignment: .leading, spacing: 2) {
            HStack(spacing: 5) {
                Text(n, format: .number).font(.brand(28, .bold, relativeTo: .title)).foregroundStyle(Brand.ink)
                if seal, n > 0 { FirstFindSeal(size: 17) }
            }
            Text(label).font(.subheadline.weight(.semibold)).foregroundStyle(Brand.ink)
            Text(sub).font(.footnote).foregroundStyle(Brand.inkSoft)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)
        .padding(14)
        .statsBox()
        .accessibilityElement(children: .combine)
    }

    // MARK: where

    @ViewBuilder private func places(_ trees: [Tree]) -> some View {
        let all = ProfileStats.places(trees), top = all.first?.trees ?? 1
        let kinds = ProfileStats.species(trees), lands = Set(trees.map(\.country)).count
        section("Where")
        Text([all.count == 1 ? String(localized: "1 place") : String(localized: "\(all.count) places"),
              lands == 1 ? String(localized: "1 country") : String(localized: "\(lands) countries"),
              String(localized: "\(kinds) species")].joined(separator: " · "))
            .font(.subheadline).foregroundStyle(Brand.inkSoft)
        VStack(spacing: 0) {
            ForEach(Array(all.prefix(5).enumerated()), id: \.element) { i, p in
                if i > 0 { Rectangle().fill(Brand.hairline).frame(height: 1) }
                HStack(spacing: 12) {
                    Text(p.name).font(.brand(15, .medium)).foregroundStyle(Brand.ink)
                    Spacer(minLength: 8)
                    Capsule().fill(Brand.moss.opacity(0.85))
                        .frame(width: max(8, 90 * CGFloat(p.trees) / CGFloat(top)), height: 6)
                        .accessibilityHidden(true)
                    Text(p.trees, format: .number).font(.subheadline.monospacedDigit()).foregroundStyle(Brand.inkSoft)
                        .frame(minWidth: 22, alignment: .trailing)
                }
                .padding(.horizontal, 14).padding(.vertical, 8).frame(minHeight: 46)
                .accessibilityElement(children: .combine)
            }
        }
        .statsBox()
    }

    // MARK: the oldest

    @ViewBuilder private func oldest(_ t: Tree, _ years: Int) -> some View {
        section("Oldest tree")
        SheetLink(route: .tree(t.id)) {
            HStack(spacing: 12) {
                Group {
                    if let url = t.photo?.card { TreePhoto(url: url) { Brand.surfaceMuted } } else {
                        ZStack { Brand.surfaceMuted; Image(systemName: "tree").foregroundStyle(Brand.moss.opacity(0.6)) }
                    }
                }
                .frame(width: 64, height: 64).clipShape(.rect(cornerRadius: 10))
                VStack(alignment: .leading, spacing: 2) {
                    Text(t.shownName).font(.brand(15, .bold)).foregroundStyle(Brand.ink)
                        .lineLimit(2).multilineTextAlignment(.leading)
                    Text("About \(years) years · \(t.city)").font(.footnote).foregroundStyle(Brand.inkSoft)
                        .multilineTextAlignment(.leading)
                }
                Spacer(minLength: 0)
                Image(systemName: "chevron.right").font(.caption.weight(.semibold)).foregroundStyle(Brand.inkSoft.opacity(0.6))
            }
            .padding(10)
            .statsBox()
            .contentShape(.rect)
        }
        .accessibilityIdentifier("stats-oldest")
    }
}

/// THE LEADERBOARD, NOT HERE YET (Hidde, 2026-12-22: "een leaderboard waar op
/// staat coming soon under plus let us know if youre interested"). The press
/// puts the account on the list the Plus question already keeps
/// (plus_waitlist), so nothing new is stored. No price.
struct LeaderboardSoon: View {
    @Environment(Account.self) private var account
    @State private var onList = false
    @State private var busy = false
    @State private var signingIn = false

    var body: some View {
        if AppSwitches.shared.plusAsk {
            VStack(alignment: .leading, spacing: 12) {
                HStack(alignment: .firstTextBaseline, spacing: 8) {
                    Text("Leaderboards").font(.brand(20, .bold, relativeTo: .title3)).foregroundStyle(Brand.ink)
                        .accessibilityAddTraits(.isHeader)
                    Text("Coming soon in Plus").font(.caption.weight(.semibold)).foregroundStyle(Brand.moss)
                        .padding(.horizontal, 8).padding(.vertical, 3)
                        .background(Brand.mossTint, in: .capsule)
                }
                Text("See where you rank in your country and worldwide, with Ancient Trees Plus.")
                    .font(.callout).foregroundStyle(Brand.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
                if onList {
                    Label("You're on the list", systemImage: "checkmark")
                        .font(.subheadline.weight(.semibold)).foregroundStyle(Brand.moss)
                        .frame(minHeight: 44)
                        .accessibilityIdentifier("leaderboard-listed")
                } else {
                    Button(String(localized: "Tell me when it's here")) { press() }
                        .buttonStyle(SheetButtonStyle(kind: .primary))
                        .disabled(busy)
                        .accessibilityIdentifier("leaderboard-tellme")
                }
            }
            .padding(16)
            .frame(maxWidth: .infinity, alignment: .leading)
            .statsBox()
            .padding(.top, 16)
            .sheet(isPresented: $signingIn, onDismiss: { if account.isSignedIn { press() } }) {
                SignInSheet(reason: .feedback)
            }
            .task(id: account.isSignedIn) {
                guard account.isSignedIn, !DemoPeople.on, let t = await account.freshToken() else { return }
                onList = await PlusAnswers.onWaitlist(token: t)
            }
        }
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
