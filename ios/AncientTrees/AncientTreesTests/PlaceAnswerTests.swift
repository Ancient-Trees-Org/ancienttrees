// Every place there is, in the search (2026-12-17): the rules the website's
// search follows (site/src/lib/search-form.ts placeAnswer), and Android's
// PlaceAnswerTest.kt, case for case.
import Testing
import Foundation
import MapKit
@testable import AncientTrees

struct PlaceAnswerTests {
    private func place(_ name: String, kind: String = "t", country: String = "United Kingdom", how: String = "exact") -> RealPlace {
        RealPlace(name: name, kind: kind, region: "England", country: country, lat: Double(name.count), lng: 1, how: how)
    }
    private func answer(_ found: [RealPlace], species: Bool = false, km: Double? = 14, ours: [String] = []) -> PlaceAnswer {
        PlaceAnswer.make(found, speciesMatch: species, nearestKm: km) { ours.contains($0.name) ? .city($0.name) : nil }
    }

    @Test func aTownWithoutATreeGetsTheCard() {
        let a = answer([place("Hexham")])
        #expect(a.card?.name == "Hexham" && a.from?.name == "Hexham" && a.rest.count == 1)
    }
    @Test func aTownWithATreeNearbyGetsNoCardButItsNearestTree() {
        let a = answer([place("Totnes")], km: 2)
        #expect(a.card == nil && a.from?.name == "Totnes")
    }
    @Test func anAreaAPostcodeOrAGuessIsNeverCalledEmpty() {
        for p in [place("Wiltshire", kind: "c"), place("SW1A, London", kind: "z", how: "code"),
                  place("Isle of Skye", kind: "n"), place("Ludlow", how: "close"), place("Paris", how: "part")] {
            let a = answer([p])
            #expect(a.card == nil && a.from == nil && a.rest == [p], "\(p.name)")
        }
    }
    @Test func oursComesFirstAndIsNeverCalledEmpty() {
        let a = answer([place("Madrid", country: "Colombia"), place("Norwich")], ours: ["Norwich"])
        #expect(a.ours == [.city("Norwich")] && a.rest.map(\.name) == ["Madrid"] && a.card == nil)
    }
    @Test func aGuessOfOursFurtherDownStaysOut() {
        let a = answer([place("Jamaica", kind: "k", how: "close"), place("Germany", kind: "k", how: "close")], ours: ["Germany"])
        #expect(a.ours.isEmpty && a.rest.map(\.name) == ["Jamaica"])
    }
    @Test func aTreeByThatNameWasMeant() {
        let a = answer((1...6).map { place("Cedar" + String(repeating: "x", count: $0)) }, species: true)
        #expect(a.card == nil && a.from == nil && a.rest.count == 3)
    }
    @Test func theRowSaysWhereItLiesAndTheMapLooksWideEnough() {
        #expect(place("Hexham").place == "England, United Kingdom")
        #expect(place("England").place == "United Kingdom")
        #expect(place("Malaysia", kind: "k").place == "")
        #expect(place("Hexham").span == EmptyPlace.spanMetres)
        var wide = place("Wiltshire", kind: "c"); wide.zoom = 9
        #expect(wide.span == EmptyPlace.spanMetres * 4)
    }
    // The map's empty card (Hidde, 2026-12-29: "alleen als het obviciously niks heeft").
    @Test func theMapAsksOnlyWhereThereIsPlainlyNothing() {
        #expect(EmptyPlace.asks(nearestKm: 27, searching: false))
        #expect(EmptyPlace.asks(nearestKm: 5, searching: false))
        #expect(!EmptyPlace.asks(nearestKm: 1.2, searching: false))
        #expect(!EmptyPlace.asks(nearestKm: 300, searching: true))
        #expect(!EmptyPlace.asks(nearestKm: nil, searching: false))
    }
    @Test func nothingIsCalledEmptyBeforeTheMapHasLanded() {
        let there = CLLocationCoordinate2D(latitude: 38.44, longitude: -122.71)
        let asked = MKCoordinateRegion(center: there, latitudinalMeters: 20_000, longitudinalMeters: 20_000)
        let seen = MKCoordinateRegion(center: there, latitudinalMeters: 24_000, longitudinalMeters: 26_000)
        #expect(EmptyPlace.onTheWay(asked: asked, region: asked))
        #expect(!EmptyPlace.onTheWay(asked: asked, region: seen))
        #expect(!EmptyPlace.onTheWay(asked: nil, region: seen))
        #expect(!EmptyPlace.onTheWay(asked: asked, region: nil))
    }
    @Test func theServersRowReads() throws {
        let json = #"[{"kind":"t","name":"Akron","region":"Ohio","country":"United States","lat":41.08,"lng":-81.51,"zoom":11,"how":"area"}]"#
        let got = try JSONDecoder().decode([RealPlace].self, from: Data(json.utf8))
        #expect(got.first?.place == "Ohio, United States" && got.first?.how == "area")
    }
}
