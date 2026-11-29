// A tree taken off Collected or Want to visit stays off (build 45 walk 1,
// 2026-11-29: removed from Collected, collected again a minute later). A sync
// that read the account before the deletion reached it brought the row back;
// Saved now remembers in memory what was taken off since launch and
// CloudSync.merge skips those rows.
import Testing
import Foundation
@testable import AncientTrees

@MainActor
struct RemovedStaysRemoved {
    private func store() -> (Saved, String) {
        let name = "test.removed." + UUID().uuidString
        return (Saved(defaults: UserDefaults(suiteName: name)!), name)
    }

    @Test func aTreeTakenOffCollectedIsRemembered() {
        let (saved, name) = store(); defer { UserDefaults.standard.removePersistentDomain(forName: name) }
        saved.toggleVisited("brn_005")
        #expect(!saved.unvisited.contains("brn_005"))
        saved.toggleVisited("brn_005")
        #expect(saved.unvisited.contains("brn_005"), "a removed collection is not remembered, so a sync can bring it back")
    }

    @Test func collectingAgainClearsTheMark() {
        let (saved, name) = store(); defer { UserDefaults.standard.removePersistentDomain(forName: name) }
        saved.toggleVisited("brn_005")
        saved.toggleVisited("brn_005")
        saved.restoreVisited("brn_005", at: Date())
        #expect(!saved.unvisited.contains("brn_005"), "Undo left the tree marked as taken off")
    }

    @Test func aHeartTakenOffIsRemembered() {
        let (saved, name) = store(); defer { UserDefaults.standard.removePersistentDomain(forName: name) }
        saved.toggleSaved("lon_002")
        #expect(!saved.unsaved.contains("lon_002"))
        saved.toggleSaved("lon_002")
        #expect(saved.unsaved.contains("lon_002"))
    }
}
