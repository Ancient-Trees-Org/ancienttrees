// With no location fix a pin map opens on your country, not a street at Dam
// square (a reader in Ferrara, 2026-11-28; Hidde 2026-11-29). The Android twin
// is android/app/src/test/java/app/ancienttrees/ui/PinStartTest.kt.
import Testing
@testable import AncientTrees

@MainActor
struct PinStartTests {
    private let trees: [(lat: Double, lng: Double, country: String)] = [
        (45.46, 9.19, "Italy"), (41.90, 12.50, "Italy"), (44.84, 11.62, "Italy"),
        (52.37, 4.89, "Netherlands"), (51.51, -0.13, "United Kingdom"),
    ]

    @Test func aKnownSpotOpensOnTheStreet() {
        let o = PinStart.opening(lat: 44.84, lng: 11.62, known: true, codes: ["IT"], trees: trees)
        #expect(o.lat == 44.84 && o.metres == PinStart.streetMetres)
    }

    /// Feedback 2423: the street you are in, and a tree 50 km off.
    @Test func aLibraryPhotoThatDoesNotSayWhereOpensOnTheRegion() {
        let o = PinStart.opening(lat: 51.16, lng: 0.96, known: true, codes: ["GB"], trees: trees, elsewhere: true)
        #expect(o.lat == 51.16 && o.metres == PinStart.regionMetres)
        #expect(PinStart.tooWide(o.metres), "a pin on a region would be kilometres off")
        #expect(!PinStart.tooWide(PinStart.streetMetres))
    }

    /// The map opens near the phone; one press used to file the tree there (2026-12-27).
    @Test func whereThePhoneIsIsNotAnAnswerUntilThePinWasMoved() {
        #expect(!PinStart.mayPlace(dropped: false, moved: false))
        #expect(PinStart.mayPlace(dropped: false, moved: true))
        #expect(PinStart.mayPlace(dropped: true, moved: false), "a pin they dropped is their answer")
    }

    @Test func noFixOpensOnTheProfilesCountry() {
        let o = PinStart.opening(lat: PinStart.guess.lat, lng: PinStart.guess.lng, known: false,
                                 codes: ["IT", "NL"], trees: trees)
        #expect(o.lat > 41 && o.lat < 46 && o.lng > 9 && o.lng < 13, "did not open over Italy")
        #expect(o.metres > 100_000)
    }

    @Test func theRegionStandsInWhenTheProfileHasNoCountry() {
        let o = PinStart.opening(lat: PinStart.guess.lat, lng: PinStart.guess.lng, known: false,
                                 codes: [nil, "GB"], trees: trees)
        #expect(abs(o.lat - 51.51) < 0.5)
    }

    @Test func aCountryWeDoNotMapFallsBackToEurope() {
        let o = PinStart.opening(lat: PinStart.guess.lat, lng: PinStart.guess.lng, known: false,
                                 codes: ["NO"], trees: trees)
        #expect(o.metres == PinStart.europeMetres)
    }

    @Test func theSystemsNamesMatchOurs() {
        #expect(PinStart.countryName(code: "CZ") == "Czech Republic")
        #expect(PinStart.countryName(code: "US") == "United States")
        #expect(PinStart.countryName(code: "GB") == "United Kingdom")
    }
}
