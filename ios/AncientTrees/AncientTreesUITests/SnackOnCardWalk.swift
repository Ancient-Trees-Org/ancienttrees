import XCTest

/// SAVED FROM A PIN'S CARD (Hidde, 2026-12-24, his screenshot): "Added to Want
/// to visit" landed over the card and over the bookmark he had just tapped. It
/// stands above the card, for adding and for removing, and its one button works.
final class SnackOnCardWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    private func open(_ extra: [String] = []) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-signed-in", "-no-cover", "-no-location-ask", "-no-nudge",
                               "-no-review-prompt", "-reset-collection", "-tab=0", "-at=48.128,11.665",
                               "-select=muc_039"] + extra
        app.launch()
        XCTAssertTrue(app.buttons["place-card"].waitForExistence(timeout: 30), "no card")
        return app
    }

    private func bookmark(_ app: XCUIApplication) -> XCUIElement {
        app.descendants(matching: .any)["place-header"].firstMatch.buttons["save-heart"].firstMatch
    }

    private func check(_ app: XCUIApplication, _ button: String, _ shot: String) {
        let act = app.buttons[button].firstMatch
        XCTAssertTrue(act.waitForExistence(timeout: 6), "no \(button)")
        Thread.sleep(forTimeInterval: 0.6)
        let bar = app.descendants(matching: .any)["snack"].firstMatch.frame
        let card = app.buttons["place-card"].frame
        let a = XCTAttachment(screenshot: app.screenshot()); a.name = shot; a.lifetime = .keepAlways; add(a)
        XCTAssertEqual(card.minY - bar.maxY, 16, accuracy: 1.5, "the line is not 16 above the card: \(bar), \(card)")
    }

    func testTheLineStandsAboveTheCard() {
        let app = open()
        bookmark(app).tap()
        check(app, "snack-view", "added")
        bookmark(app).tap()
        check(app, "snack-undo", "removed")
        app.buttons["snack-undo"].firstMatch.tap()
        XCTAssertTrue(app.buttons["snack-undo"].waitForNonExistence(timeout: 4))
        // Saved again, so the next tap removes once more.
        bookmark(app).tap()
        check(app, "snack-undo", "removed again")
    }

    /// Looked at by itself: the line lives four seconds, and one test that asks
    /// everything asked this after it had gone.
    func testTheLocationButtonStepsAside() {
        let app = open()
        let locate = app.buttons["map-recentre"].firstMatch
        XCTAssertTrue(locate.waitForExistence(timeout: 10) && locate.isHittable)
        bookmark(app).tap()
        XCTAssertTrue(locate.waitForNonExistence(timeout: 3), "the location button peeks out behind the line")
        XCTAssertTrue(locate.waitForExistence(timeout: 10), "the location button did not come back")
    }

    func testViewOpensTheList() {
        let app = open()
        bookmark(app).tap()
        let view = app.buttons["snack-view"].firstMatch
        XCTAssertTrue(view.waitForExistence(timeout: 6), "no View")
        view.tap()
        XCTAssertTrue(app.buttons["place-card"].waitForNonExistence(timeout: 8), "View did not leave the map")
        let a = XCTAttachment(screenshot: app.screenshot()); a.name = "list"; a.lifetime = .keepAlways; add(a)
        // The profile's own map has the same card and the same line. The saved
        // tree's pin stands in the middle of what the list leaves of the map.
        Thread.sleep(forTimeInterval: 2)
        app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.235)).tap()
        XCTAssertTrue(app.buttons["place-card"].waitForExistence(timeout: 8), "the pin on the profile's map opened no card")
        Thread.sleep(forTimeInterval: 1)
        bookmark(app).tap()
        check(app, "snack-undo", "profile")
    }

    func testInGermanWithLargeText() {
        let app = open(["-AppleLanguages", "(de)", "-AppleLocale", "de_DE",
                        "-UIPreferredContentSizeCategoryName", "UICTContentSizeCategoryXXXL"])
        bookmark(app).tap()
        check(app, "snack-view", "german large")
    }

    /// The page grown out of the card has its own bar, which the line stands on.
    func testOnTheRisenPage() {
        let app = open()
        app.buttons["place-card"].tap()
        let save = app.buttons["tree-add-photo-bar"].firstMatch
        XCTAssertTrue(save.waitForExistence(timeout: 10))
        Thread.sleep(forTimeInterval: 1)
        for b in app.buttons.allElementsBoundByIndex where b.identifier.contains("save") && b.isHittable { b.tap(); break }
        Thread.sleep(forTimeInterval: 1)
        let a = XCTAttachment(screenshot: app.screenshot()); a.name = "risen"; a.lifetime = .keepAlways; add(a)
    }
}
