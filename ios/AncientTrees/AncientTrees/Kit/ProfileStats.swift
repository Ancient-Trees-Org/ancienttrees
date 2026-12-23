// What somebody added, as numbers: the row on a profile and the page behind it
// (Hidde, 2026-12-22). The counts are the server's, profile_stats()
// (supabase/profile-stats.sql), which counts only what is live: a photograph on
// a page, a tree we put on the map. Countries, species and the oldest are read
// from the trees' ids and the catalogue, as the website reads them
// (site/src/lib/profile-stats-js.ts) and Android (ProfileStats.kt).

import Foundation

public struct ProfileStats: Decodable, Sendable, Hashable {
    public let found: Int
    public let photos: Int
    public let collected: Int
    /// Trees they visited or put on the map. No dates, no order.
    public let trees: [String]
    /// The photograph of theirs with the most hearts; nothing while none has one.
    public var popular: Popular? = nil

    public struct Popular: Decodable, Hashable, Sendable {
        public let tree: String
        public let photo: String
        public let hearts: Int
    }

    /// The places they look after and since when; nothing until the server says it.
    public var ambassador: [Looks]? = nil

    public struct Looks: Decodable, Hashable, Sendable {
        public let place: String
        /// "2026-10-18"; shown as the month and the year.
        public let since: String
        public var month: Date? { try? Date(since, strategy: .iso8601.year().month().day()) }
    }

    /// Nothing to show yet: the profile then has no row of zeros.
    public var isEmpty: Bool { found == 0 && photos == 0 && collected == 0 }

    /// Something they collected more than one of: a country or a species.
    public struct Kind: Hashable, Sendable { public let name: String; public let trees: [Tree] }

    /// Most trees first, then A to Z. A tree without the fact is left out.
    static func kinds(_ trees: [Tree], by fact: (Tree) -> String) -> [Kind] {
        Dictionary(grouping: trees.filter { !fact($0).isEmpty }, by: fact).map { Kind(name: $0.key, trees: $0.value) }
            .sorted { $0.trees.count != $1.trees.count ? $0.trees.count > $1.trees.count : $0.name < $1.name }
    }
    public static func countries(_ trees: [Tree]) -> [Kind] { kinds(trees) { $0.country } }
    /// "Unknown species" is not a species somebody collected.
    public static func species(_ trees: [Tree]) -> [Kind] {
        kinds(trees) { $0.commonName.hasPrefix("Unknown") || $0.commonName == "Mixed species" ? "" : $0.commonName }
    }
    /// The one of these nearest to a point, and how far.
    static func nearest(_ trees: [Tree], lat: Double, lng: Double) -> (tree: Tree, km: Double)? {
        trees.map { ($0, $0.distanceKm(from: lat, lng)) }.min { $0.1 < $1.1 }.map { (tree: $0.0, km: $0.1) }
    }
    /// The species still to collect, drawn grey (Hidde, 2026-12-22), most common
    /// first. Only what somebody can come across: ten trees or more on the map.
    /// The map names 750, half of them one single tree,
    /// and a genus alone ("Oak (Quercus sp.)") is no species to look for.
    public static func missing(_ all: [Tree], collected: [Kind]) -> [Kind] {
        let have = Set(collected.map(\.name))
        return species(all.filter { $0.species.contains("(") && !$0.species.contains(" sp.") })
            .filter { $0.trees.count >= 10 && !have.contains($0.name) }
    }

    /// What part of every species on the map they have, in whole percent (Hidde,
    /// 2026-12-23): never 0 with one found, 100 only with all of them. A genus
    /// alone is no species, on either side.
    public static func share(_ all: [Tree], collected: [Kind]) -> Int {
        let named = Set(species(all.filter { $0.species.contains("(") && !$0.species.contains(" sp.") }).map(\.name))
        let have = collected.filter { named.contains($0.name) }.count
        return have == 0 ? 0 : max(1, have * 100 / named.count)
    }

    /// The age the oldest is ranked by: the top of its range, else the bottom.
    public static func years(_ t: Tree) -> Int? { t.ageMax ?? t.ageMin }
    /// The three oldest, oldest first.
    public static func oldest(_ trees: [Tree]) -> [Tree] {
        Array(trees.filter { (years($0) ?? 0) > 0 }
            .sorted { (years($0) ?? 0, $1.id) > (years($1) ?? 0, $0.id) }.prefix(3))
    }
    /// The oldest within 25 km they have not collected (Hidde, 2026-12-23).
    static func oldestNear(_ all: [Tree], without: Set<String>, lat: Double, lng: Double) -> (tree: Tree, km: Double)? {
        oldest(all.filter { !without.contains($0.id) && $0.distanceKm(from: lat, lng) <= 25 }).first
            .map { (tree: $0, km: $0.distanceKm(from: lat, lng)) }
    }

    /// The last answer per person, in memory only, so going back to a profile
    /// does not blink. Asked again after ten minutes or on a refresh.
    @MainActor static var last: [String: (at: Date, stats: ProfileStats)] = [:]

    @MainActor static func load(_ userId: String, fresh: Bool, profiles: Profiles, account: Account) async -> ProfileStats? {
        if !fresh, let l = last[userId], Date().timeIntervalSince(l.at) < 600 { return l.stats }
        // The sweep's fake session must not be renewed: that signs it out.
        let token = DemoPeople.on ? nil : await account.freshToken()
        guard let s = await profiles.stats(userId, token: token) else { return last[userId]?.stats }
        last[userId] = (Date(), s)
        return s
    }
}
