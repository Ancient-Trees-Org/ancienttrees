import XCTest
@testable import AncientTrees

/// Edit tree (2026-11-30): a tree you added that is already on the map says
/// "Your changes are pending" while your row differs from what we last took
/// in (the feed's `seen`), and never otherwise. The website and Android
/// compare the same six fields (drafts/design-2026-11-30-edit-tree/SPEC.md).
final class EditTreeTests: XCTestCase {

    private func sighting() throws -> Sightings.Sighting {
        let json = """
        {"id":"6F1A2B3C-0000-4000-8000-000000000001","name":"The Tortworth Chestnut","note":"",
         "species":"Sweet Chestnut","age":"600","girthCm":1100,
         "lat":51.6385,"lng":-2.4521,"date":0,"status":"published"}
        """
        return try JSONDecoder().decode(Sightings.Sighting.self, from: Data(json.utf8))
    }

    private func seen(_ edit: (inout Tree.Seen) -> Void = { _ in }) throws -> Tree.Seen {
        let json = """
        {"name":"The Tortworth Chestnut","species":"Sweet Chestnut","age":"600",
         "girth_cm":1100,"lat":51.6385,"lng":-2.4521}
        """
        var s = try JSONDecoder().decode(Tree.Seen.self, from: Data(json.utf8))
        edit(&s)
        return s
    }

    /// A tree you added keeps Edit tree on its public page (2026-12-14, an
    /// Android tester could not edit her tree once it was live).
    func testYourPublishedTreeIsFoundByItsSightingId() throws {
        let s = try sighting()
        XCTAssertEqual(Sightings.own(sid: "6f1a2b3c-0000-4000-8000-000000000001", in: [s])?.id, s.id)
        XCTAssertNil(Sightings.own(sid: "6f1a2b3c-0000-4000-8000-000000000009", in: [s]))
        XCTAssertNil(Sightings.own(sid: nil, in: [s]))
        XCTAssertNil(Sightings.own(sid: "", in: [s]))
    }

    func testNothingChangedIsNotPending() throws {
        XCTAssertFalse(Sightings.pending(try sighting(), seen: try seen()))
    }

    func testNoSeenIsNeverPending() throws {
        XCTAssertFalse(Sightings.pending(try sighting(), seen: nil))
    }

    func testANewNameAgeOrGirthIsPending() throws {
        XCTAssertTrue(Sightings.pending(try sighting(), seen: try seen { $0.name = "Chestnut" }))
        XCTAssertTrue(Sightings.pending(try sighting(), seen: try seen { $0.age = "300" }))
        XCTAssertTrue(Sightings.pending(try sighting(), seen: try seen { $0.girthCm = nil }))
    }

    func testAPinMovedAMetreIsNotPendingButAStreetIs() throws {
        XCTAssertFalse(Sightings.pending(try sighting(), seen: try seen { $0.lat = 51.63851 }))
        XCTAssertTrue(Sightings.pending(try sighting(), seen: try seen { $0.lat = 51.6400 }))
    }

    func testSpacesAroundAWordAreNotAnEdit() throws {
        XCTAssertFalse(Sightings.pending(try sighting(), seen: try seen { $0.name = " The Tortworth Chestnut " }))
    }

    /// The feed's two new keys decode on a tree, and a tree without them still does.
    func testTheFeedCarriesSidAndSeen() throws {
        let with = """
        {"id":"tor_001","name":"x","species":"","age":null,
         "age_min":null,"age_max":null,"lat":1,"lng":2,
         "city":"Tortworth","city_slug":"tortworth","country":"UK","neighbourhood":null,
         "access":"","transport":null,"precision":"confirmed","best_time":null,
         "peak":null,"story":"","how_to_recognise":null,"url":"","photo":null,
         "sid":"6f1a2b3c-0000-4000-8000-000000000001",
         "seen":{"name":"x","species":null,"age":null,"girth_cm":null,"lat":1,"lng":2}}
        """
        let t = try JSONDecoder().decode(Tree.self, from: Data(with.utf8))
        XCTAssertEqual(t.sid, "6f1a2b3c-0000-4000-8000-000000000001")
        XCTAssertEqual(t.seen?.lat, 1)
    }

    /// Suggest an edit sends one line per changed field, old and new, and
    /// nothing for a field left as it was (SPEC.md).
    func testASuggestionNamesOnlyWhatChanged() throws {
        let json = """
        {"id":"tor_001","name":"Tortworth Chestnut","species":"Sweet Chestnut (Castanea sativa)","age":null,
         "age_min":null,"age_max":null,"lat":51.6385,"lng":-2.4521,
         "city":"Tortworth","city_slug":"tortworth","country":"UK","neighbourhood":null,
         "access":"","transport":null,"precision":"confirmed","best_time":null,
         "peak":null,"story":"","how_to_recognise":null,"url":"","photo":null,"girth_cm":1100}
        """
        let t = try JSONDecoder().decode(Tree.self, from: Data(json.utf8))
        XCTAssertEqual(SuggestEdit.lines(tree: t, name: t.name, species: t.species, age: "",
                                         girth: "11", height: "", lat: t.lat, lng: t.lng), [])
        let l = SuggestEdit.lines(tree: t, name: "The Tortworth Chestnut", species: t.species, age: "about 600",
                                  girth: "11.5", height: "", lat: 51.6391, lng: -2.4521)
        XCTAssertEqual(l, ["name: Tortworth Chestnut -> The Tortworth Chestnut",
                           "age: (none) -> about 600",
                           "girth_cm: 1100 -> 1150",
                           "pin: 51.63850,-2.45210 -> 51.63910,-2.45210"])
    }

    /// The page's own text (2026-12-15): the whole new text, last, under its own
    /// line; left alone or emptied it is not an edit.
    func testADescriptionGoesWholeAndLast() throws {
        let json = """
        {"id":"tor_001","name":"x","species":"","age":null,
         "age_min":null,"age_max":null,"lat":1,"lng":2,
         "city":"Tortworth","city_slug":"tortworth","country":"UK","neighbourhood":null,
         "access":"","transport":null,"precision":"confirmed","best_time":null,
         "peak":null,"story":"An old chestnut.","how_to_recognise":null,"url":"","photo":null}
        """
        let t = try JSONDecoder().decode(Tree.self, from: Data(json.utf8))
        func l(_ s: String, age: String = "") -> [String] {
            SuggestEdit.lines(tree: t, name: "x", species: "", age: age, girth: "", height: "", lat: 1, lng: 2, story: s)
        }
        XCTAssertEqual(l("An old chestnut.\n"), [])
        XCTAssertEqual(l("  "), [])
        XCTAssertEqual(l("One.\n\nTwo.", age: "600"), ["age: (none) -> 600", "description:\nOne.\n\nTwo."])
    }

    /// Height travels in metres, girth in centimetres, and only what changed
    /// (2026-12-18, as the website's measureLines).
    func testAgeGirthAndHeightAreSentAsTheWebsiteSendsThem() throws {
        let t = try tree(#""girth_cm":390,"height_cm":2550"#, age: "\"275 years\"")
        func l(_ a: String, _ g: String, _ h: String) -> [String] {
            SuggestEdit.measureLines(tree: t, age: a, girth: g, height: h)
        }
        XCTAssertEqual(l("275 years", "3.9", "25.5"), [])
        XCTAssertEqual(l("about 300", "4", "21 m"), ["age: 275 years -> about 300", "girth_cm: 390 -> 400", "height_m: 25.5 -> 21"])
        XCTAssertEqual(l("275 years", "3.9", "21,5"), ["height_m: 25.5 -> 21.5"])
        XCTAssertEqual(l("275 years", "3.9", "70 ft"), ["height_m: 25.5 -> 70 ft"])
        XCTAssertEqual(l("275 years", "3.9", ""), ["height_m: 25.5 -> (none)"])
        XCTAssertEqual(SuggestEdit.measureLines(tree: try tree(), age: "", girth: "", height: "21"), ["height_m: (none) -> 21"])
    }

    /// The Add spot names what we do not have; the age is the feed's answer.
    func testTheAddSpotNamesWhatIsMissing() throws {
        XCTAssertNil(AddFacts.missing(try tree(#""girth_cm":390,"height_cm":2550"#)))
        XCTAssertEqual(AddFacts.missing(try tree(#""girth_cm":390"#)), "Height")
        XCTAssertEqual(AddFacts.missing(try tree()), "Girth and height")
        XCTAssertEqual(AddFacts.missing(try tree(#""age_missing":true"#)), "Age, girth and height")
        XCTAssertEqual(AddFacts.list(["Alter", "Stammumfang", "Höhe"], language: "de"), "Alter, Stammumfang und Höhe")
        XCTAssertEqual(AddFacts.list(["Leeftijd", "Omtrek", "Hoogte"], language: "nl"), "Leeftijd, omtrek en hoogte")
    }

    private func tree(_ more: String = "", age: String = "null") throws -> Tree {
        let json = """
        {"id":"tor_001","name":"x","species":"","age":\(age),
         "age_min":null,"age_max":null,"lat":1,"lng":2,
         "city":"Tortworth","city_slug":"tortworth","country":"UK","neighbourhood":null,
         "access":"","transport":null,"precision":"confirmed","best_time":null,
         "peak":null,"story":"","how_to_recognise":null,"url":"","photo":null\(more.isEmpty ? "" : "," + more)}
        """
        return try JSONDecoder().decode(Tree.self, from: Data(json.utf8))
    }

    func testMonthNames() {
        XCTAssertEqual(EditTree.monthName(10), "Oct")
        XCTAssertEqual(EditTree.monthName(13), "")
    }
}
