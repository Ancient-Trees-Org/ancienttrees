// Three made-up people, for the screens that cannot otherwise be looked at.
//
// Finding somebody and blocking them both need a live database with strangers
// in it, and neither the screenshot sweep nor the flow walk has one. A screen
// no argument can open is a screen that ships unseen, which is the rule this
// project keeps writing down, and a screen that opens EMPTY is the same problem
// wearing a different face: the report and block controls are the two things
// App Store review taps, and until 2026-08-27 neither had ever been in a
// picture.
//
// Behind a launch argument, so nothing here can reach a real build's screen.

import Foundation

public enum DemoPeople {
    public static var on: Bool {
        ProcessInfo.processInfo.arguments.contains("-people-demo")
            || ProcessInfo.processInfo.arguments.contains("-blocked-demo")
    }

    public static let all: [Profiles.Profile] = [
        .init(user_id: "00000000-0000-0000-0000-0000000000a1",
              display_name: "Marieke", avatar_url: nil),
        .init(user_id: "00000000-0000-0000-0000-0000000000a2",
              display_name: "Tom", avatar_url: nil),
        .init(user_id: "00000000-0000-0000-0000-0000000000a3",
              display_name: "Sofia", avatar_url: nil),
    ]

    /// -people-demo: what Find people suggests under its empty field
    /// (2026-11-04), the design page's four rows: two ambassadors, then two
    /// people who photographed trees in places you saved.
    public static let suggestions: [SuggestedPerson] = [
        .init(profile: .init(user_id: "00000000-0000-0000-0000-0000000000a4", display_name: "Hugo V.", avatar_url: nil),
              reason: SuggestedPeople.reason(ambassadorOf: "Lisbon"), ambassador: true),
        .init(profile: .init(user_id: "00000000-0000-0000-0000-0000000000a5", display_name: "Loic S.", avatar_url: nil),
              reason: SuggestedPeople.reason(ambassadorOf: "Paris"), ambassador: true),
        .init(profile: all[0], reason: SuggestedPeople.reason(photographed: 4, in: "Utrecht"), ambassador: false),
        .init(profile: all[1], reason: SuggestedPeople.reason(photographed: 2, in: "Baarn"), ambassador: false),
    ]

    static let rich = ProcessInfo.processInfo.arguments.contains("-rich-demo")
    static let richTrees = ["brn_001", "ame_008", "lis_001", "brn_005", "utr_002", "brn_002", "lon_002", "brn_008", "lis_002"]

    /// -people-demo: the numbers on Marieke's profile and on your own.
    public static func stats(_ userId: String) -> ProfileStats? {
        // The fake session's account (Account.swift, -signed-in) is all zeros.
        guard on, userId == all[0].user_id || userId == "00000000-0000-0000-0000-000000000000" else { return nil }
        // -lands=10: that many countries, for the size of the flags.
        let lands = ProcessInfo.processInfo.arguments.first { $0.hasPrefix("-lands=") }.flatMap { Int($0.dropFirst(7)) }
        // -rich-demo: a collection of a few months, for looking at the whole page.
        if rich { return ProfileStats(found: 1, photos: 19, collected: richTrees.count, trees: richTrees, popular: nil, ambassador: []) }
        return ProfileStats(found: 1, photos: 6, collected: 4,
                            trees: lands.map { Array(["ame_008", "lon_002", "abh_001", "alv_001", "ant_001", "arz_001", "asg_001", "bcn_003", "agm_001", "abq_001", "seo_001", "rey_001", "cre_001", "csg_001"].prefix($0)) } ?? ["brn_001", "brn_002", "brn_008", "brn_005", "lon_002"],
                            popular: .init(tree: "lon_002", photo: "https://caimvxiyrtifilimlkqw.supabase.co/storage/v1/object/public/photos/lon_002-the-royal-oak-13cd8329-800.jpg", hearts: 4),
                            ambassador: [.init(place: "Amsterdam", since: "2026-10-18")])
    }

    /// -people-demo: Marieke's profile is public, Tom's and Sofia's private,
    /// so the sweep photographs both faces of a profile (2026-10-19).
    public static func publicProfile(_ userId: String) -> Profiles.PublicProfile? {
        guard on, userId == all[0].user_id else { return nil }
        return Profiles.PublicProfile(
            // A picture (2026-11-16), so the sweep reaches the full-screen
            // viewer a tap on it opens; one of our own photographs.
            user_id: userId, display_name: "Marieke",
            avatar_url: "https://caimvxiyrtifilimlkqw.supabase.co/storage/v1/object/public/photos/lon_002-the-royal-oak-13cd8329-800.jpg", country: "NL",
            created_at: "2026-09-01T10:00:00Z", followers: 12, following: 4,
            ambassador: ["Amsterdam"],
            visited: rich ? richTrees : ["brn_001", "brn_002", "brn_008", "brn_005"],
            saves: ["brn_003", "brn_007"],
            // One tree she added that we took in, and one of her own
            // (2026-11-12), so the sweep photographs Approved and an own tile.
            approved: ["brn_001"],
            own: rich ? [] : [Profiles.OwnTree(id: "6F1A2B3C-4D5E-4F60-8A71-92B3C4D5E6F7", name: "Oak by the Eem",
                                   species: "Pedunculate Oak (Quercus robur)", photo: nil,
                                   lat: 52.2121, lng: 5.2873)])
    }
}
