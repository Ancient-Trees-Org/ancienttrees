// A swipe that starts while the page still rises or falls owns the page from
// then on (2026-12-15): the older move's end may not touch it any more. Without a
// view on screen an animation ends at once, so the finger follows directly.

import Testing
import CoreGraphics
@testable import AncientTrees

@MainActor
struct TreeRiseTests {
    @Test func aFingerDuringTheRiseKeepsThePage() async throws {
        let rise = TreeRise()
        rise.cardTop = 600
        rise.rise()
        rise.follow(-100)
        try await Task.sleep(for: .milliseconds(600))
        #expect(!rise.standing)
        #expect(rise.top == 500)
    }

    @Test func aFingerDuringTheFallKeepsThePage() async throws {
        let rise = TreeRise()
        rise.cardTop = 600
        rise.top = 0
        rise.standing = true
        rise.fall()
        rise.follow(-100)
        try await Task.sleep(for: .milliseconds(600))
        #expect(rise.top == 500)
        #expect(rise.covers)
    }
}
