// Which tree opens by itself, and how the map holds it (Kit/FirstTree.swift).
import CoreGraphics
import CoreLocation
import Foundation
import Testing
@testable import AncientTrees

@MainActor
struct FirstTreeTests {
    private struct Cases: Decodable {
        struct Case: Decodable { let at: [Double], tree: String, km: Double }
        let near: Double, far: Double
        let trees: [String: [Double]]
        let cases: [Case]
    }

    /// data/first-tree-cases.json, the same file Android's test and the
    /// website's read (scripts/first_tree_cases.py). The simulator sees the Mac.
    private func cases() throws -> Cases {
        let root = URL(filePath: #filePath).deletingLastPathComponent().deletingLastPathComponent()
            .deletingLastPathComponent().deletingLastPathComponent()
        return try JSONDecoder().decode(Cases.self, from: Data(contentsOf: root.appending(path: "data/first-tree-cases.json")))
    }

    private func tree(_ id: String, _ lat: Double, _ lng: Double) throws -> Tree {
        let json = """
        {"id":"\(id)","name":"\(id)","species":"Pedunculate Oak (Quercus robur)","age":null,
         "age_min":null,"age_max":null,"lat":\(lat),"lng":\(lng),
         "city":"London","city_slug":"london","country":"United Kingdom","neighbourhood":null,
         "access":"","transport":null,"precision":"confirmed","best_time":null,
         "peak":null,"story":"","how_to_recognise":null,"url":"","photo":null}
        """
        return try JSONDecoder().decode(Tree.self, from: Data(json.utf8))
    }

    private func feed(_ json: String) throws -> FirstTree.Feed {
        try JSONDecoder().decode(FirstTree.Feed.self, from: Data(json.utf8))
    }

    @Test func picksTheTreeTheOtherTwoPlatformsPick() throws {
        let c = try cases()
        let rows = c.trees.map { #""\#($0.key)":[\#($0.value[2])]"# }.joined(separator: ",")
        let f = try feed(#"{"near":\#(c.near),"far":\#(c.far),"trees":{\#(rows)},"zones":{}}"#)
        // Any order in, the same tree out.
        let trees = try c.trees.map { try tree($0.key, $0.value[0], $0.value[1]) }
        #expect(c.cases.count > 30)
        for one in c.cases {
            let got = FirstTree.pick(from: (one.at[0], one.at[1]), feed: f, trees: trees)
            #expect(got?.tree.id == one.tree, "from \(one.at)")
            #expect(abs((got?.km ?? 0) - one.km) < 0.02)
        }
    }

    @Test func aTreeWithoutARowNeverOpens() throws {
        let f = try feed(#"{"near":3,"far":30,"trees":{},"zones":{}}"#)
        #expect(FirstTree.pick(from: (52, 5), feed: f, trees: [try tree("a_1", 52, 5)]) == nil)
    }

    @Test func aRowReadsWithAndWithoutItsSentence() throws {
        let f = try feed(#"{"near":3,"far":30,"trees":{"a":[2.35],"b":[1,"Why."]},"zones":{"Europe/Oslo":"b"}}"#)
        #expect(f.trees["a"]?.why == nil && f.trees["a"]?.quality == 2.35)
        #expect(f.trees["b"]?.why == "Why.")
    }

    /// Every other opening: four kilometres where there are trees, wide enough
    /// for the third one where there are not.
    @Test func theMapOpensWideEnoughForAFewTrees() throws {
        let at = (lat: 52.0, lng: 5.0)
        let close = try (1...3).map { try tree("a_\($0)", 52 + Double($0) * 0.002, 5) }
        #expect(FirstTree.span(around: at, trees: close) == 4000)
        let away = try (1...3).map { try tree("b_\($0)", 52 + Double($0) * 0.1, 5) }
        let span = FirstTree.span(around: at, trees: away)      // the third at 33 km
        #expect(span > 66_000 && span < 90_000)
        #expect(FirstTree.span(around: at, trees: []) == 4000)
        #expect(FirstTree.span(around: at, trees: [away[0]]) > 22_000)
    }

    /// You and the tree both stand inside the strip the card leaves free.
    @Test func youAndTheTreeFitAboveTheCard() {
        let strip = CGRect(x: 48, y: 190, width: 306, height: 105)
        let sw = CLLocationCoordinate2D(latitude: 51.04, longitude: 3.55), ne = CLLocationCoordinate2D(latitude: 51.35, longitude: 3.73)
        let (centre, zoom) = TreeMap.fit(sw: sw, ne: ne, in: strip, middle: 420, closest: 13.2)
        func y(_ lat: Double) -> Double { log(tan(.pi / 4 + lat * .pi / 360)) * 512 * pow(2, zoom) / (2 * .pi) }
        let top = 420 + y(centre.latitude) - y(ne.latitude), foot = 420 + y(centre.latitude) - y(sw.latitude)
        #expect(abs(top - 190) < 1 && abs(foot - 295) < 1)
        // Next door the map stays at the streets.
        #expect(TreeMap.fit(sw: sw, ne: sw, in: strip, middle: 420, closest: 13.2).zoom == 13.2)
    }

    @Test func distancesAreCountedInBandsOnly() {
        #expect([nil, 0.4, 5, 29.9, 36, 1154].map { FirstTree.band($0) } == ["unknown", "0-3", "3-10", "10-30", "30-100", "100+"])
    }
}
