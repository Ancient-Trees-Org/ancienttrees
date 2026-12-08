import XCTest

/// A TREE COMES OFF WANT TO VISIT FROM THE LIST ITSELF (Hidde, 2026-11-29:
/// "Ja, bouw optie 1"). A reader who had seen Tane Mahuta could not take it off
/// the list without opening the tree first (submission 756): the list's tiles
/// had no bookmark where every other card has one. AllTrails' filled save and
/// Airbnb's heart take a card off a saved list in one tap; ours now does too,
/// with the usual Undo.
final class WantRemoveWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    func testTheBookmarkOnATileTakesItOffTheList() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-signed-in", "-no-cover", "-no-location-ask", "-tab=2", "-lane=want",
                               "-saved=cph_001", "-at=55.6761,12.5683"]
        app.launch()

        let card = app.descendants(matching: .any).matching(identifier: "tree-card").firstMatch
        XCTAssertTrue(card.waitForExistence(timeout: 30), "Want to visit shows no tree")
        let save = app.buttons.matching(identifier: "save-heart").firstMatch
        XCTAssertTrue(save.waitForExistence(timeout: 10), "the Want to visit tile carries no bookmark")
        save.tapWhenSettled()

        XCTAssertTrue(app.buttons["snack-undo"].firstMatch.waitForExistence(timeout: 10),
                      "taking a tree off the list did not offer Undo")
        let gone = NSPredicate(format: "exists == false")
        expectation(for: gone, evaluatedWith: card)
        waitForExpectations(timeout: 10)
    }
}
