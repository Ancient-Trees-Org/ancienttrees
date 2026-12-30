// Adding a tree, "Or is it one of ours?", a tap in the search: the way back to a
// new tree has to stay on the screen (Hidde, 2026-12-30, on build 56).
import XCTest

final class AddSearchWalk: XCTestCase {
    override func setUp() { continueAfterFailure = false }

    private func shot(_ name: String) {
        let a = XCTAttachment(screenshot: XCUIScreen.main.screenshot()); a.name = name; a.lifetime = .keepAlways; add(a)
    }

    func testTheSearchLeavesTheWayToANewTree() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-cover", "-no-wall", "-no-location-ask", "-no-review-prompt", "-signed-in",
                               "-collect", "-collect-identify", "-at=52.2110,5.2890"]
        app.launch()
        let new = app.buttons["collect-none-of-these"]
        XCTAssertTrue(new.waitForExistence(timeout: 30)); shot("1-start")
        let ours = app.buttons["collect-one-of-ours"]
        if ours.waitForExistence(timeout: 5) { ours.tap() }
        let field = app.textFields["collect-search"]
        XCTAssertTrue(field.waitForExistence(timeout: 5)); sleep(1); shot("2-open")
        field.tap(); XCTAssertTrue(app.keyboards.firstMatch.waitForExistence(timeout: 8)); sleep(1); shot("3-keyboard")
        field.typeText("oak"); sleep(1); shot("4-typed")
        XCTAssertTrue(new.isHittable, "the way to a new tree is gone while searching")
        XCTAssertEqual(new.label, "Add new tree")
        let back = app.buttons["collect-search-back"]
        XCTAssertTrue(back.isHittable, "no way back out of the search"); back.tap()
        XCTAssertTrue(ours.waitForExistence(timeout: 5), "Back did not lead to where the search was opened")
        XCTAssertFalse(app.keyboards.firstMatch.exists, "the keyboard stayed"); shot("5-back")
        new.tap()
        XCTAssertTrue(app.buttons["draft-save"].waitForExistence(timeout: 10), "Add new tree opened no page")
    }

    /// Beside four of ours the list leads and the search is there from the start:
    /// Back clears it and the trees near you are back.
    func testBackFromTheSearchBesideOurs() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-cover", "-no-wall", "-no-location-ask", "-no-review-prompt", "-signed-in",
                               "-collect", "-collect-identify", "-at=52.3666,4.9084"]
        app.launch()
        let field = app.textFields["collect-search"], back = app.buttons["collect-search-back"]
        XCTAssertTrue(field.waitForExistence(timeout: 30)); XCTAssertFalse(back.exists, "Back with nothing to go back from")
        let first = app.buttons["collect-candidate-0"].label
        field.tap(); field.typeText("ginkgo"); sleep(1); shot("6-beside")
        back.tap(); sleep(1)
        XCTAssertFalse(back.exists); XCTAssertEqual(app.buttons["collect-candidate-0"].label, first)
    }
}
