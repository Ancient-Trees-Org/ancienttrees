// Which one is it: the distance decides what leads (Hidde, 2026-12-01;
// CONVENTIONS.md). Within 80 m of one of ours the list leads and "I'm not sure
// which" shows; further it is "A new tree?". Android's CollectRulesTest holds
// the same numbers.

import Testing
@testable import AncientTrees

@MainActor
struct WhichOneTests {
    let here = (lat: 52.3731, lng: 4.8922)

    /// A point `metres` north of `here` (one degree of latitude is ~111.2 km).
    func north(_ metres: Double) -> (lat: Double, lng: Double) {
        (here.lat + metres / 111_195, here.lng)
    }

    @Test func aTreeFortyMetresAwayLeads() {
        #expect(CollectSheet.listLeads(origin: here, near: [north(40)]))
    }

    @Test func aTreeAtEightyMetresStillLeads() {
        #expect(CollectSheet.listLeads(origin: here, near: [north(79)]))
    }

    @Test func treesFiveHundredMetresAwayMakeItANewTree() {
        // His words: "als alle bomen 500 m wegstaan, moet de meest duidelijke
        // knop Add a new tree zijn".
        #expect(!CollectSheet.listLeads(origin: here, near: [north(500), north(650)]))
    }

    @Test func nothingNearIsANewTree() {
        #expect(!CollectSheet.listLeads(origin: here, near: []))
    }

    @Test func oneCloseTreeAmongFarOnesLeads() {
        #expect(CollectSheet.listLeads(origin: here, near: [north(300), north(30)]))
    }

    @Test func theLineNamesTheFurthestRoundedUpToTen() {
        #expect(CollectSheet.withinMetres(origin: here, near: [north(12), north(33)]) == 40)
    }

    @Test func theLineNeverSaysLessThanTen() {
        #expect(CollectSheet.withinMetres(origin: here, near: [north(2)]) == 10)
    }
}
