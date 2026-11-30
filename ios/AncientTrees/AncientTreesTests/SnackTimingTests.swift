// How long the bar at the bottom stays (2026-11-30, the build 46 round:
// "Undo lasting 4 s" was too short to reach). Four seconds for news, ten when
// it carries Undo or View (Material's long snackbar for an action), and with
// VoiceOver on it stays until it is answered. Android's snackMillis holds the
// same numbers (SnackBar.kt).

import Testing
@testable import AncientTrees

struct SnackTimingTests {
    @Test func newsGoesAfterFourSeconds() {
        let s = Navigator.Snack(text: "You are signed in", symbol: "checkmark.circle.fill")
        #expect(s.seconds(voiceOver: false) == 4)
    }

    @Test func undoStaysTenSeconds() {
        let s = Navigator.Snack(text: "Removed from Want to visit", undo: .resave("x"))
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
