// A species answers to every name it goes by (2026-10-31, Hidde: "when
// adding a tree I often dont know the english name"). Built the way
// LatinNameTests builds its catalogue, through the feed's own decoder.
import XCTest
@testable import AncientTrees

final class SpeciesSearchTests: XCTestCase {
    private func tree(_ id: String, species: String) -> Tree {
        let json = """
        {"id":"\(id)","name":"\(id)","species":"\(species)","age":null,
         "age_min":null,"age_max":null,"lat":51.5,"lng":-0.1,
         "city":"London","city_slug":"london","country":"United Kingdom","neighbourhood":null,
         "access":"","transport":null,"precision":"confirmed","best_time":null,
         "peak":null,"story":"","how_to_recognise":null,"url":"","photo":null}
        """
        return try! JSONDecoder().decode(Tree.self, from: Data(json.utf8))
    }

    private var catalogue: Catalogue {
        let names = """
        [{"c":"Pedunculate Oak","l":"Quercus robur","a":["Zomereik","Stieleiche","Chêne pédonculé"]},
         {"c":"European Yew","l":"Taxus baccata","a":["Taxus","Eibe"]},
         {"c":"European Hornbeam","l":"Carpinus betulus","a":["Haagbeuk","Hainbuche"],"m":false},
         {"c":"Oak","l":"Quercus","a":["Eik","Eiche"],"g":true}]
        """
        let dir = try! JSONDecoder().decode([SpeciesNameRow].self, from: Data(names.utf8))
        return Catalogue(trees: [tree("lon_001", species: "Pedunculate Oak (Quercus robur)"),
                                 tree("lon_002", species: "European Yew (Taxus baccata)")],
                         walks: [], species: [], speciesDirectory: dir, version: "t")
    }

    func testAnOtherLanguageFindsOurSpeciesAndSaysWhich() {
        let hits = catalogue.filterSpecies(["Pedunculate Oak", "European Yew"], query: "zomer")
        XCTAssertEqual(hits.map(\.name), ["Pedunculate Oak"])
        XCTAssertEqual(hits.first?.hit.via, "Zomereik")
    }

    func testAccentsAndHyphensDoNotMatter() {
        XCTAssertNotNil(catalogue.speciesHit("Pedunculate Oak", query: "chene"))
        XCTAssertNotNil(catalogue.speciesHit("Pedunculate Oak", query: "pedoncule"))
    }

    func testTheLatinStillAnswers() {
        XCTAssertEqual(catalogue.speciesHit("Pedunculate Oak", query: "robur"), .latin)
    }

    func testOneLetterOffStillFinds() {
        XCTAssertEqual(catalogue.speciesHit("Pedunculate Oak", query: "pedunculte"), .nearly)
        XCTAssertNil(catalogue.speciesHit("European Yew", query: "pedunculte"))
    }

    func testTheOwnNameRanksAboveAnotherName() {
        // "taxus" is the Yew's Latin; nothing else here starts with it.
        let hits = catalogue.filterSpecies(["Pedunculate Oak", "European Yew"], query: "taxus")
        XCTAssertEqual(hits.first?.hit, .latin)
    }

    func testATreeWeDoNotMapIsOfferedWithItsLatin() {
        let offered = catalogue.unmappedSpecies(matching: "haagbeuk")
        XCTAssertEqual(offered.first?.row.species, "European Hornbeam (Carpinus betulus)")
    }

    func testAGenusWordOffersTheGenus() {
        let offered = catalogue.unmappedSpecies(matching: "eik")
        XCTAssertEqual(offered.first?.row.species, "Oak (Quercus sp.)")
    }

    // Release walk 2026-11-25: "oak" showed Adriatic and Aleppo Oak in Top
    // results, which takes two species, and never Pedunculate Oak (426).
    func testOakPutsTheOakWithMostTreesFirst() {
        let cat = Catalogue(trees: [tree("a1", species: "Adriatic Oak (Quercus frainetto)"),
                                    tree("p1", species: "Pedunculate Oak (Quercus robur)"),
                                    tree("p2", species: "Pedunculate Oak (Quercus robur)"),
                                    tree("p3", species: "Pedunculate Oak (Quercus robur)"),
                                    tree("l1", species: "Aleppo Oak (Quercus infectoria)"),
                                    tree("l2", species: "Aleppo Oak (Quercus infectoria)")],
                            walks: [], species: [], speciesDirectory: [], version: "t")
        let hits = cat.filterSpecies(cat.speciesByTreeCount(), query: "oak").map(\.name)
        XCTAssertEqual(Array(hits.prefix(2)), ["Pedunculate Oak", "Aleppo Oak"])
    }

    // No name in the language: the Latin, once, as the website and Android
    // print it (2026-12-28). A word a reader typed that is no species of ours
    // stays theirs. The same rows as Android's SpeciesSearchTest.
    func testWithoutANameInTheLanguageTheLatinStands() throws {
        let json = #"""
        [{"c":"Adriatic Oak","l":"Quercus dalechampii"},
         {"c":"Fig","l":"Ficus sp.","g":true},
         {"c":"Persian Ironwood","l":"Parrotia persica"},
         {"c":"Parrotia persica","l":"Parrotia persica","s":{"nl":"Perzisch ijzerhout"}}]
        """#
        let rows = try JSONDecoder().decode([SpeciesNameRow].self, from: Data(json.utf8))
        defer { SpeciesShown.load([], language: "en") }
        SpeciesShown.load(rows, language: "nl")
        XCTAssertEqual(SpeciesShown.name("Adriatic Oak"), "Quercus dalechampii")
        XCTAssertEqual(SpeciesShown.species("Adriatic Oak (Quercus dalechampii)"), "Quercus dalechampii")
        XCTAssertEqual(SpeciesShown.species("Fig (Ficus sp.)"), "Ficus")
        XCTAssertEqual(SpeciesShown.name("Persian Ironwood"), "Perzisch ijzerhout")
        XCTAssertEqual(SpeciesShown.name("some old tree"), "some old tree")
        SpeciesShown.load(rows, language: "en")
        XCTAssertEqual(SpeciesShown.species("Adriatic Oak (Quercus dalechampii)"), "Adriatic Oak (Quercus dalechampii)")
    }

    // A Dutch Play review, 2026-12-14 ("De vertalingen kunnen beter"): "zomereik"
    // found the tree and the row printed "Pedunculate Oak". On a Dutch phone the
    // row prints Zomereik and answers as a name; the value kept stays English.
    func testADutchPhonePrintsAndFindsTheDutchName() throws {
        let json = #"""
        [{"c":"Pedunculate Oak","l":"Quercus robur","a":["Zomereik"],"s":{"nl":"Zomereik","de":"Stieleiche"}},
         {"c":"Sweet Chestnut","l":"Castanea","g":true,"s":{"nl":"Kastanje"}},
         {"c":"Sweet Chestnut","l":"Castanea sativa","s":{"nl":"Tamme kastanje"}},
         {"c":"London Plane","l":"Platanus x hispanica"}]
        """#
        let rows = try JSONDecoder().decode([SpeciesNameRow].self, from: Data(json.utf8))
        defer { SpeciesShown.load([], language: "en") }
        SpeciesShown.load(rows, language: "nl")
        XCTAssertEqual(SpeciesShown.name("Pedunculate Oak"), "Zomereik")
        XCTAssertEqual(SpeciesShown.name("Sweet Chestnut"), "Tamme kastanje")
        XCTAssertEqual(SpeciesShown.name("London Plane"), "Platanus x hispanica")
        XCTAssertEqual(SpeciesShown.species("Pedunculate Oak (Quercus robur)"), "Zomereik (Quercus robur)")
        XCTAssertEqual(SpeciesSearch.hit(common: "Pedunculate Oak", latin: "Quercus robur",
                                         other: ["Zomereik"], SpeciesSearch.fold("zomer")), .name)
        SpeciesShown.load(rows, language: "en")
        XCTAssertEqual(SpeciesShown.name("Pedunculate Oak"), "Pedunculate Oak")
    }

    // Hidde's walk through the Dutch app, 2026-12-28: the map said Kopenhagen,
    // the photograph Copenhagen. The key stays English, whatever is printed, and
    // a feed from before `names` opens and prints the English one. Android's
    // SpeciesSearchTest holds the same rows.
    func testADutchPhonePrintsThePlaceInDutchAndKeepsTheKey() throws {
        let json = #"""
        {"version":"v1","collections":[],"cities":[
         {"slug":"copenhagen","name":"Copenhagen","aka":["Kopenhagen"],"names":{"nl":"Kopenhagen","ja":"コペンハーゲン"}},
         {"slug":"baarn","name":"Baarn"}]}
        """#
        let cities = try XCTUnwrap(JSONDecoder().decode(BrowseFeed.self, from: Data(json.utf8)).cities)
        defer { PlaceShown.load([]) }
        PlaceShown.load(cities, language: "nl")
        XCTAssertEqual(PlaceShown.name("Copenhagen"), "Kopenhagen")
        XCTAssertEqual(PlaceShown.name("Baarn"), "Baarn")
        XCTAssertEqual(PlaceShown.name("Nowhere we map"), "Nowhere we map")
        XCTAssertEqual(PlaceShown.country("Denmark", in: "nl"), "Denemarken")
        XCTAssertEqual(PlaceShown.country("Denmark", in: "en"), "Denmark")
        XCTAssertEqual(cities[0].name, "Copenhagen")
        XCTAssertNil(cities[1].names)
        PlaceShown.load(cities, language: "ja")
        XCTAssertEqual(PlaceShown.name("Copenhagen"), "コペンハーゲン")
        PlaceShown.load(cities, language: "en")
        XCTAssertEqual(PlaceShown.name("Copenhagen"), "Copenhagen")
    }

    func testAnOldFeedWithoutNamesStillDecodes() {
        let json = #"{"version":"v","count":0,"species":[]}"#
        let feed = try! JSONDecoder().decode(SpeciesFeed.self, from: Data(json.utf8))
        XCTAssertNil(feed.names)
    }

    // A Dutch list read "Hollandse iep · 120 years" (2026-12-14).
    func testTheCardAgeSpeaksThePhonesLanguage() {
        XCTAssertEqual(Tree.ageInLanguage("120 years", "nl"), "120 jaar")
        XCTAssertEqual(Tree.ageInLanguage("~130 years", "de"), "~130 Jahre")
        XCTAssertEqual(Tree.ageInLanguage("1,000 years", "ja"), "1,000年")
        XCTAssertEqual(Tree.ageInLanguage("1,000 years", "ko"), "1,000년")
        XCTAssertEqual(Tree.ageInLanguage("120 years", "en"), "120 years")
        XCTAssertEqual(Tree.ageInLanguage("planted 1880", "nl"), "planted 1880")
    }

    // Our titles are descriptions, so a Dutch phone reads its own (Hidde, 2026-12-14).
    func testADutchPhonePrintsOurDutchTitle() throws {
        let json = """
        {"id":"baa_001","name":"The Oak of Baarn","titles":{"nl":"De eik van Baarn"},
         "species":"Pedunculate Oak (Quercus robur)","age":null,"age_min":null,"age_max":null,
         "lat":52.2,"lng":5.3,"city":"Baarn","city_slug":"baarn","country":"Netherlands",
         "neighbourhood":null,"access":"","transport":null,"precision":"confirmed","best_time":null,
         "peak":null,"story":"","how_to_recognise":null,"url":"","photo":null}
        """
        let t = try JSONDecoder().decode(Tree.self, from: Data(json.utf8))
        XCTAssertEqual(t.shownName(in: "nl"), "De eik van Baarn")
        XCTAssertEqual(t.shownName(in: "en"), "The Oak of Baarn")
        XCTAssertEqual(t.shownName(in: "de"), "The Oak of Baarn")
        XCTAssertEqual(t.name, "The Oak of Baarn")
        // The feed's posts come with the English title (2026-12-29).
        XCTAssertEqual(Tree.postTitle("The Oak of Baarn", known: t, language: "nl"), "De eik van Baarn")
        XCTAssertEqual(Tree.postTitle("The Oak of Baarn", known: t, language: "de"), "The Oak of Baarn")
        XCTAssertEqual(Tree.postTitle("The Oak of Baarn", known: nil, language: "nl"), "The Oak of Baarn")
    }
}
