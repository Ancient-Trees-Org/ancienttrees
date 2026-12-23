// The numbers on a profile: profile_stats()'s answer (supabase/profile-stats.sql)
// and what the page reads from the trees. Android's twin: ProfileStatsTest.kt.
import Foundation
import Testing
@testable import AncientTrees

struct ProfileStatsTests {
    private func answer(_ json: String) throws -> ProfileStats { try JSONDecoder().decode(ProfileStats.self, from: Data(json.utf8)) }

    @Test func theServersAnswerDecodes() throws {
        let s = try answer(#"{"found":21,"photos":77,"notes":3,"popular":{"tree":"a","photo":"https://x/a.jpg","hearts":4},"ambassador":[{"place":"Baarn","since":"2026-10-18"}],"collected":27,"trees":["a","b"]}"#)
        #expect(s.found == 21 && s.photos == 77 && s.collected == 27 && s.trees == ["a", "b"])
        #expect(s.popular == .init(tree: "a", photo: "https://x/a.jpg", hearts: 4))
        #expect(s.ambassador?.first?.place == "Baarn" && s.ambassador?.first?.month != nil)
        #expect(!s.isEmpty)
    }
    /// The server before the second paste, and somebody without a heart: parts left out, never a crash.
    @Test func anAnswerWithoutTheNewPartsStillDecodes() throws {
        let old = try answer(#"{"found":1,"photos":2,"notes":3,"collected":4,"trees":[]}"#)
        #expect(old.popular == nil && old.ambassador == nil)
        let none = try answer(#"{"found":1,"photos":2,"popular":null,"ambassador":[],"collected":4,"trees":[]}"#)
        #expect(none.popular == nil && none.ambassador == [])
    }
    /// A private profile answers null: no row, never a crash.
    @Test func aPrivateProfileIsNoNumbers() {
        #expect((try? answer("null")) == nil)
    }
    @Test func nothingAddedIsNoRow() throws {
        #expect(try answer(#"{"found":0,"photos":0,"notes":0,"collected":0,"trees":[]}"#).isEmpty)
    }
    /// Every country we have trees in finds its flag, also where the system spells it differently.
    @Test func aCountryFindsItsFlag() {
        #expect(PinStart.code(country: "Netherlands") == "NL")
        #expect(PinStart.code(country: "Czech Republic") == "CZ")
        #expect(PinStart.code(country: "Turkey") == "TR")
        #expect(PinStart.code(country: "Democratic Republic of the Congo") == "CD")
        #expect(PinStart.code(country: "Myanmar") == "MM")
        #expect(PinStart.code(country: "Atlantis") == nil)
    }
    /// The grey species: common ones you do not have, most common first; never a
    /// genus alone, never one without a photograph anywhere.
    @Test @MainActor func theSpeciesStillToCollect() async throws {
        let store = CatalogueStore()
        await store.loadBundled()
        let all = try #require(store.catalogue).trees
        let oak = try #require(all.first { $0.commonName == "Pedunculate Oak" })
        let grey = ProfileStats.missing(all, collected: ProfileStats.species([oak]))
        let names = grey.map(\.name)
        #expect(names.count > 40 && names.count < 250)
        #expect(names.first == "London Plane" && !names.contains("Pedunculate Oak"))
        #expect(!names.contains("Oak") && !names.contains("Mixed species") && !names.contains { $0.hasPrefix("Unknown") })
        #expect(grey.allSatisfy { $0.trees.count >= 10 })
        // From Baarn the nearest ginkgo is under an hour away, and none is nearer.
        let ginkgo = try #require(grey.first { $0.name == "Ginkgo" })
        let near = try #require(ProfileStats.nearest(ginkgo.trees, lat: 52.21, lng: 5.29))
        #expect(near.km < 60 && ginkgo.trees.allSatisfy { $0.distanceKm(from: 52.21, 5.29) >= near.km })
        #expect(ProfileStats.nearest([], lat: 0, lng: 0) == nil)
        // The oldest near Baarn, and the next one once that is collected.
        let first = try #require(ProfileStats.oldestNear(all, without: [], lat: 52.21, lng: 5.29))
        let second = try #require(ProfileStats.oldestNear(all, without: [first.tree.id], lat: 52.21, lng: 5.29))
        #expect(first.km <= 25 && second.km <= 25 && first.tree.id != second.tree.id)
        #expect((ProfileStats.years(first.tree) ?? 0) >= (ProfileStats.years(second.tree) ?? 0))
        #expect(ProfileStats.oldestNear(all, without: [], lat: 0, lng: -140) == nil)
        // One species is never 0 percent, and all of them are 100.
        #expect(ProfileStats.share(all, collected: ProfileStats.species([oak])) == 1)
        #expect(ProfileStats.share(all, collected: ProfileStats.species(all)) == 100)
        #expect(ProfileStats.share(all, collected: []) == 0)
    }
}
