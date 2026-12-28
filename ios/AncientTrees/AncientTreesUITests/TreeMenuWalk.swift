// THE THREE DOTS OFFER TWO CHOICES (Hidde, 2026-12-28: "suggest an edit",
// "somethings wrong"). Android's TreeMenuWalk is the same.
import XCTest

final class TreeMenuWalk: XCTestCase {
    override func setUp() { continueAfterFailure = false }

    @MainActor
    func testTwoChoicesAndTheSecondOpensTheReport() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-cover", "-no-location-ask", "-no-nudge", "-no-review-prompt",
                               "-signed-in", "-tree=tul_001"]
        app.launch()
        let dots = app.buttons["ours-menu"].firstMatch
        XCTAssertTrue(dots.waitForExistence(timeout: 40), "no three dots on the page")
        dots.tap()
        let wrong = app.buttons["ours-menu-wrong"].firstMatch
        XCTAssertTrue(wrong.waitForExistence(timeout: 10), "no Something's wrong in the menu")
        XCTAssertTrue(app.buttons["ours-menu-suggest"].exists, "no Suggest an edit in the menu")
        for old in ["The pin is in the wrong place", "I could not tell which tree", "This tree is gone"] {
            XCTAssertFalse(app.buttons[old].exists, "the menu still lists \(old)")
        }
        let shot = XCTAttachment(screenshot: app.screenshot()); shot.name = "menu"; shot.lifetime = .keepAlways; add(shot)
        wrong.tap()
        let words = NSPredicate(format: "value BEGINSWITH %@", "Something here is wrong:")
        XCTAssertTrue(app.textViews.matching(words).firstMatch.waitForExistence(timeout: 10)
                      || app.textFields.matching(words).firstMatch.exists, "the report did not open")
    }
}
