// THE FIRST TREE OPENS BY ITSELF (Hidde, 2026-12-21: "B: uitzoomen, en de
// mooiste boom gaat vanzelf open lijkt me goed", then "Ja, bouwen"). Somebody
// answers the phone's location question, the map goes out until they and one
// tree worth the walk are both on it, and that tree's card rises. Before it, 23
// of every 100 new iPhones that had allowed their location opened no tree in
// their first day. CONVENTIONS.md "The first tree opens by itself".
//
// WHICH TREE is the website's judgement: one number per tree and one sentence,
// in /api/first-tree/<lang>.json (site/src/lib/first-tree.ts). Here only the
// distance is divided by it, on the phone, so the position is never sent.
//
// NOTHING IS REMEMBERED (hard rule 11): it follows the answer to the system's
// question and nothing else, and that question is asked once. Somebody who
// chose "Allow Once" is asked again and gets a tree again.
//
// Without the file, or with an empty one, the map opens as it always did.
import CoreLocation
import Observation
import SwiftUI

@MainActor @Observable
final class FirstTree {
    nonisolated deinit {}  // no MainActor hop on the way out: SheetDragClock in BottomSheet.swift says why

    struct Feed: Decodable, Sendable {
        let near: Double
        let far: Double
        let trees: [String: Row]
        let zones: [String: String]

        /// [2.35] or [2.35, "The one sentence."]
        struct Row: Decodable, Sendable {
            let quality: Double
            let why: String?
            init(from d: Decoder) throws {
                var c = try d.unkeyedContainer()
                quality = try c.decode(Double.self)
                why = c.isAtEnd ? nil : try c.decode(String.self)
            }
        }
    }

    /// The tree that opens, for MapTab to show. A new token is a new showing.
    struct Offer: Equatable {
        let token = UUID()
        let at = Date()
        let tree: Tree
        /// Nil when we do not know where somebody is.
        let you: You?
        let km: Double?
        let why: String?
        /// Further than a walk or a drive: the card asks for a tree closer by.
        let far: Bool
        struct You: Equatable { let lat: Double, lng: Double }
    }

    private(set) var offer: Offer?
    private(set) var feed: Feed?
    private var running = false

    /// Where the map opens for somebody who keeps their location to themselves:
    /// at the best tree of the country the phone's clock stands in, instead of
    /// at Dam square. Nil until the catalogue and the file are in.
    private(set) var home: (lat: Double, lng: Double)?

    private static var url: URL {
        AncientTrees.Feed.base.appending(path: "/api/first-tree/\(language).json")
    }
    static let languages: Set<String> = ["en", "es", "it", "nl", "de", "pt", "fr", "ja", "ko"]
    private static var language: String {
        let code = String((Bundle.main.preferredLocalizations.first ?? "en").prefix(2))
        return languages.contains(code) ? code : "en"
    }

    static func argument(_ name: String) -> String? {
        ProcessInfo.processInfo.arguments.first { $0.hasPrefix(name) }.map { String($0.dropFirst(name.count)) }
    }

    /// Fetched while the wall or the question is still up, so the tree is known
    /// the moment the answer is.
    func load(_ catalogue: Catalogue) async {
        if feed == nil {
            #if DEBUG
            // -first-file=<path>: a file on the Mac instead of the live one.
            if let path = Self.argument("-first-file="),
               let d = FileManager.default.contents(atPath: path) {
                feed = try? JSONDecoder().decode(Feed.self, from: d)
            }
            #endif
        }
        if feed == nil {
            var r = URLRequest(url: Self.url)
            r.timeoutInterval = 15
            guard let (data, resp) = try? await Net.data(for: r),
                  (resp as? HTTPURLResponse)?.statusCode == 200,
                  let f = try? JSONDecoder().decode(Feed.self, from: data) else { return }
            feed = f
        }
        if let f = feed, let t = Self.forClock(TimeZone.current.identifier, feed: f, catalogue: catalogue) {
            home = (lat: t.lat, lng: t.lng)
        }
    }

    /// The question was answered. Waits a moment for what is still on its way
    /// (the file, the phone's first position), then offers the tree once. A map
    /// without it after ten seconds is somebody's own already.
    func begin(allowed: Bool, catalogue: Catalogue, position: @escaping () -> (lat: Double, lng: Double)?) async {
        guard !running, offer == nil else { return }
        running = true
        defer { running = false }
        let start = Date()
        async let loaded: Void = load(catalogue)
        while allowed, position() == nil, Date().timeIntervalSince(start) < 10 {
            try? await Task.sleep(for: .milliseconds(150))
        }
        await loaded
        guard let f = feed, !f.trees.isEmpty, Date().timeIntervalSince(start) < 12 else { return }
        if allowed {
            guard let p = position(), let best = Self.pick(from: p, feed: f, trees: catalogue.trees) else { return }
            offer = Offer(tree: best.tree, you: .init(lat: p.lat, lng: p.lng), km: best.km,
                          why: f.trees[best.tree.id]?.why, far: best.km > f.far)
        } else if let t = Self.forClock(TimeZone.current.identifier, feed: f, catalogue: catalogue) {
            offer = Offer(tree: t, you: nil, km: nil, why: f.trees[t.id]?.why, far: false)
        }
    }

    /// The lowest (km + near) / quality; a tie goes to the lower id. The same
    /// sum as first-tree-rule.ts and FirstTree.kt (data/first-tree-cases.json).
    nonisolated static func pick(from p: (lat: Double, lng: Double), feed: Feed, trees: [Tree]) -> (tree: Tree, km: Double)? {
        var best: (tree: Tree, km: Double)?
        var low = Double.infinity
        for t in trees {
            guard let row = feed.trees[t.id], row.quality > 0 else { continue }
            let km = t.distanceKm(from: p.lat, p.lng)
            let score = (km + feed.near) / row.quality
            if score < low || (score == low && t.id < (best?.tree.id ?? "")) { best = (t, km); low = score }
        }
        return best
    }

    nonisolated static func forClock(_ zone: String, feed: Feed, catalogue: Catalogue) -> Tree? {
        feed.zones[zone].flatMap { catalogue.tree($0) }
    }

    /// How far, coarsely, for the count of how this goes: never a position.
    nonisolated static func band(_ km: Double?) -> String {
        guard let km else { return "unknown" }
        return km < 3 ? "0-3" : km < 10 ? "3-10" : km < 30 ? "10-30" : km < 100 ? "30-100" : "100+"
    }

    /// How wide the map opens every other time: wide enough for the third tree
    /// nearest to you, never closer than the four kilometres it always had.
    /// Half of all new phones had no tree within three kilometres, so the map
    /// opened empty (2026-12-21).
    nonisolated static func span(around p: (lat: Double, lng: Double), trees: [Tree]) -> Double {
        var near = [Double](repeating: .infinity, count: 3)
        for t in trees {
            let km = t.distanceKm(from: p.lat, p.lng)
            guard km < near[2] else { continue }
            near[2] = km
            near.sort()
        }
        guard let furthest = near.last(where: { $0.isFinite }) else { return 4000 }
        let across = furthest * 2 * 1000 * 1.2
        // TreeMap.zoom reckons at 52 degrees; a wide view is reckoned where it is.
        return across <= 4000 ? 4000 : max(4000, across * cos(52 * .pi / 180) / max(0.1, cos(p.lat * .pi / 180)))
    }
}

/// When the file is fetched and when the tree is offered, on the map tab.
struct FirstTreeAsks: ViewModifier {
    let first: FirstTree
    let catalogue: Catalogue
    let location: LocationProvider
    /// -at=, where a test says it stands.
    let spot: (lat: Double, lng: Double)?

    /// -first=yes or -first=no plays the answer to the location question, which
    /// no test can give one simulator twice.
    private static let played = FirstTree.argument("-first=").map { $0 == "yes" }

    func body(content: Content) -> some View {
        content
            .task(id: catalogue.version) {
                // While the question still has to be asked, or was refused and
                // the map has nowhere to open.
                let refused = location.status == .denied || location.status == .restricted
                if location.status == .notDetermined || Self.played != nil
                    || (refused && LocationProvider.remembered == nil) {
                    await first.load(catalogue)
                }
                if let allowed = Self.played {
                    try? await Task.sleep(for: .seconds(2))
                    await first.begin(allowed: allowed, catalogue: catalogue) { spot }
                }
            }
            .onChange(of: location.answered) { _, allowed in
                guard let allowed else { return }
                Task { await first.begin(allowed: allowed, catalogue: catalogue) { location.coordinate } }
            }
    }
}
