// MOVING THE PIN OF YOUR OWN TREE MOVES IT (feedback 3249, 2026-12-28). On an old
// Android test build the pin map of a tree still being added sent us a correction,
// said "We will check it and move the pin", and Save put the tree where it had been.
// The pin is moved to a spot, and the map opened again and taken to that same spot:
// "The tree is here" then has nowhere left to move it, so it is off. Android's
// OwnPinWalk is the same.
import XCTest

final class OwnPinWalk: XCTestCase {
    override func setUp() { continueAfterFailure = false }

    private let spot = "52.37500, 4.90000"

    /// A tree still being added: the reader's own case.
    @MainActor
    func testATreeBeingAddedMovesWithItsPin() {
        let app = open(["-collect", "-collect-describe"])
        tap(app, "edit-tree-move-pin")
        // The screen is still rising, and a tap can land beside the button (once in some
        // twenty runs, 2026-12-30). A second must open it: a button that stays dead is the app's fault.
        if !app.textFields["pin-address"].firstMatch.waitForExistence(timeout: 5) { tap(app, "edit-tree-move-pin") }
        goTo(app)
        send(app)
        tap(app, "edit-tree-move-pin")
        goTo(app)
        XCTAssertFalse(app.buttons["place-pin-send"].isEnabled, "the tree being added did not move with its pin")
    }

    /// A tree in your collection that is not on the map yet, through Edit tree and Save.
    @MainActor
    func testATreeInYourCollectionMovesWithItsPin() {
        let app = open(["-reset-collection", "-mine-demo", "-open=mine:00000000-0000-0000-0000-0000000000a1"])
        openEditPin(app)
        goTo(app)
        send(app)
        tap(app, "edit-tree-save")
        XCTAssertTrue(app.buttons["edit-tree-save"].waitForNonExistence(timeout: 10), "Edit tree stayed open")
        openEditPin(app)
        goTo(app)
        XCTAssertFalse(app.buttons["place-pin-send"].isEnabled, "the tree in your collection did not move with its pin")
    }

    @MainActor private func open(_ args: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-cover", "-no-location-ask", "-no-nudge", "-no-review-prompt",
                               "-signed-in", "-at=52.3731,4.8922"] + args
        app.launch()
        return app
    }

    /// MERGE IS INSIDE EDIT TREE (Hidde, 2026-12-30), and Cancel there leaves the edit standing.
    @MainActor func testMergeIsInEditTree() {
        let app = open(["-mine-demo", "-open=mine:00000000-0000-0000-0000-0000000000a1"])
        tap(app, "mine-edit")
        let merge = app.buttons["edit-tree-merge"]
        XCTAssertTrue(merge.waitForExistence(timeout: 10), "no way to merge in Edit tree")
        for _ in 0..<4 where !merge.isHittable { app.swipeUp() }
        let a = XCTAttachment(screenshot: app.screenshot()); a.name = "f-edit-merge"; a.lifetime = .keepAlways; add(a)
        merge.tap()
        XCTAssertTrue(app.navigationBars["Merge with"].waitForExistence(timeout: 10), "the list to merge with did not open")
        app.navigationBars["Merge with"].buttons["Cancel"].tap()
        XCTAssertTrue(merge.waitForExistence(timeout: 5), "Cancel left Edit tree too")
    }

    @MainActor private func openEditPin(_ app: XCUIApplication) {
        tap(app, "mine-edit")
        tap(app, "edit-tree-move-pin")
    }

    /// Typed coordinates land the pin on one exact spot, where a drag never does.
    @MainActor private func goTo(_ app: XCUIApplication) {
        let field = app.textFields["pin-address"].firstMatch
        XCTAssertTrue(field.waitForExistence(timeout: 20), "no pin map")
        field.tap()
        field.typeText(spot)
        tap(app, "pin-address-coordinates")
        XCTAssertTrue(app.buttons["place-pin-send"].waitForExistence(timeout: 10), "no button on the pin map")
        Thread.sleep(forTimeInterval: 1.5) // the map's flight there
        let shot = XCTAttachment(screenshot: app.screenshot()); shot.name = "pin-map"; shot.lifetime = .keepAlways; add(shot)
    }

    @MainActor private func send(_ app: XCUIApplication) {
        let button = app.buttons["place-pin-send"].firstMatch
        XCTAssertTrue(button.isEnabled, "the pin did not move on the map")
        button.tap()
        let gone = button.waitForNonExistence(timeout: 10)
        XCTAssertFalse(app.staticTexts["We will check it and move the pin."].exists, "moving your own pin sent a correction instead")
        XCTAssertTrue(gone, "the pin map stayed open")
    }

    @MainActor private func tap(_ app: XCUIApplication, _ id: String) {
        let e = app.buttons[id].firstMatch
        XCTAssertTrue(e.waitForExistence(timeout: 40), "no \(id)")
        e.tap()
    }
}
