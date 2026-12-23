// How long the bar at the bottom stays (2026-11-30, the build 46 round:
// "Undo lasting 4 s" was too short to reach; 2026-12-23, "Saved" at ten was too
// long). Four seconds, ten when Undo is the only way back, and with VoiceOver
// on one with a button stays until it is answered. Android's snackMillis holds the
// same numbers (SnackBar.kt).

import Foundation
import Testing
@testable import AncientTrees

struct SnackTimingTests {
    @Test func newsGoesAfterFourSeconds() {
        let s = Navigator.Snack(text: "You are signed in", symbol: "checkmark.circle.fill")
        #expect(s.seconds(voiceOver: false) == 4)
    }

    @Test func aSavedTreeGoesAfterFourSeconds() {
        #expect(Navigator.Snack(text: "Added to Want to visit", viewWantToVisit: true).seconds(voiceOver: false) == 4)
        #expect(Navigator.Snack(text: "Removed from Want to visit", undo: .resave("x")).seconds(voiceOver: false) == 4)
    }

    @Test func anUncollectedTreeOffersUndoForTenSeconds() {
        let s = Navigator.Snack(text: "Removed from collected", undo: .recollect("x", Date()))
        #expect(s.seconds(voiceOver: false) == 10)
    }

    @Test func aDeletedNoteOffersUndoForTenSeconds() {
        let s = Navigator.Snack(text: "Note deleted", symbol: "trash", undoAction: {})
        #expect(s.offersUndo)
        #expect(s.seconds(voiceOver: false) == 10)
    }

    @Test func voiceOverKeepsAnActionUntilAnswered() {
        let s = Navigator.Snack(text: "Added to Want to visit", viewWantToVisit: true)
        #expect(s.seconds(voiceOver: true) == nil)
        let news = Navigator.Snack(text: "Photo deleted", symbol: "trash")
        #expect(news.seconds(voiceOver: true) == 4)
    }
}
