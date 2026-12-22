// What somebody added, as numbers: the row on a profile and the page behind it
// (Hidde, 2026-12-22). The counts are the server's, profile_stats()
// (supabase/profile-stats.sql), which counts only what is live: a photograph on
// a page, a tree we put on the map. Places, species and the oldest tree are read
// from the trees' ids and the catalogue, as the website reads them
// (site/src/lib/profile-stats-js.ts) and Android (ProfileStats.kt).

import Foundation

public struct ProfileStats: Decodable, Sendable, Hashable {
    public let found: Int
    public let photos: Int
    /// Hearts other people gave their photographs; nothing until the server counts them.
    public let hearts: Int?
    public let collected: Int
    /// Trees they visited or put on the map. No dates, no order.
    public let trees: [String]

    /// Nothing to show yet: the profile then has no row of zeros.
    public var isEmpty: Bool { found == 0 && photos == 0 && collected == 0 }

    public struct Place: Hashable, Sendable { public let name: String; public let trees: Int }

    /// Every place, most trees first, then A to Z.
    public static func places(_ trees: [Tree]) -> [Place] {
        Dictionary(grouping: trees, by: \.city).map { Place(name: $0.key, trees: $0.value.count) }
            .sorted { $0.trees != $1.trees ? $0.trees > $1.trees : $0.name < $1.name }
    }
    public static func species(_ trees: [Tree]) -> Int {
        Set(trees.filter { !$0.species.isEmpty }.map(\.commonName)).count
    }
    /// The age the oldest is ranked by: the top of its range, else the bottom.
    public static func years(_ t: Tree) -> Int? { t.ageMax ?? t.ageMin }
    public static func oldest(_ trees: [Tree]) -> Tree? {
        trees.filter { years($0) != nil }
            .max { (years($0) ?? 0, $1.id) < (years($1) ?? 0, $0.id) }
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
