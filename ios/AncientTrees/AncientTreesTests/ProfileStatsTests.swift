// The numbers on a profile: profile_stats()'s answer (supabase/profile-stats.sql)
// and what the page reads from the trees. Android's twin: ProfileStatsTest.kt.
import Foundation
import Testing
@testable import AncientTrees

struct ProfileStatsTests {
    @Test func theServersAnswerDecodes() throws {
        let s = try JSONDecoder().decode(ProfileStats.self, from: Data(#"{"found":21,"photos":77,"notes":17,"collected":27,"trees":["a","b"]}"#.utf8))
        #expect(s.found == 21 && s.photos == 77 && s.notes == 17 && s.collected == 27 && s.trees == ["a", "b"])
        #expect(!s.isEmpty)
    }
    /// A private profile answers null: no row, never a crash.
    @Test func aPrivateProfileIsNoNumbers() {
        #expect((try? JSONDecoder().decode(ProfileStats.self, from: Data("null".utf8))) == nil)
    }
    @Test func nothingAddedIsNoRow() throws {
        let s = try JSONDecoder().decode(ProfileStats.self, from: Data(#"{"found":0,"photos":0,"notes":0,"collected":0,"trees":[]}"#.utf8))
        #expect(s.isEmpty)
    }
}
