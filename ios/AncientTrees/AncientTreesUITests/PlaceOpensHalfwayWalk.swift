import XCTest

/// A CITY OR A COUNTRY TAPPED ON A TREE PAGE OPENS THE LIST HALFWAY (Hidde,
/// 2026-12-23: "dan heb je helemaal niet door dat je naar dat land springt"):
/// under a list pulled to the top the map moved unseen.
final class PlaceOpensHalfwayWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    /// London searched, then back to yourself: the field and the list are about here again
    /// (Hidde, 2026-12-23: Baarn on the map with "Santa María del Tule" over it).
    func testBackToYourselfEndsTheSearch() {
        let app = XCUIApplication()
        app.resetAuthorizationStatus(for: .location)
        app.launchArguments = ["-no-wall", "-signed-in", "-no-cover", "-no-location-ask", "-no-review-prompt", "-no-nudge",
                               "-tab=0", "-at=52.2121,5.2877", "-open=tree:lon_001"]
        app.launch()
        let link = app.buttons.matching(NSPredicate(format: "label ENDSWITH 'London'")).firstMatch
        XCTAssertTrue(link.waitForExistence(timeout: 30))
        link.tapWhenSettled()
        let field = app.buttons["map-search-field"].firstMatch
        let holds = NSPredicate(format: "label CONTAINS 'London'")
        XCTAssertEqual(XCTWaiter.wait(for: [expectation(for: holds, evaluatedWith: field)], timeout: 10), .completed, "London is not in the field")
        let arrow = app.buttons["map-recentre"].firstMatch
        arrow.tapWhenSettled()
        let allow = XCUIApplication(bundleIdentifier: "com.apple.springboard").alerts.buttons["Allow While Using App"].firstMatch
        if allow.waitForExistence(timeout: 4) { allow.tap(); Thread.sleep(forTimeInterval: 1); arrow.tapWhenSettled() }
        let gone = NSPredicate(format: "NOT (label CONTAINS 'London')")
        XCTAssertEqual(XCTWaiter.wait(for: [expectation(for: gone, evaluatedWith: field)], timeout: 10), .completed, "the field still says London")
    }

    func testCityAndCountryFromAFullList() {
        for (place, title) in [("London", "city"), ("United Kingdom", "country")] {
            let app = XCUIApplication()
            app.launchArguments = ["-no-wall", "-signed-in", "-no-cover", "-no-location-ask", "-no-review-prompt", "-no-nudge",
                                   "-tab=0", "-at=51.5072,-0.1276", "-sheet=full", "-open=tree:lon_001"]
            app.launch()
            let link = app.buttons.matching(NSPredicate(format: "label ENDSWITH %@", place)).firstMatch
            XCTAssertTrue(link.waitForExistence(timeout: 30), "no \(title) on the tree page")
            link.tapWhenSettled()
            let head = app.descendants(matching: .any).matching(NSPredicate(format: "label BEGINSWITH %@ AND NOT (label CONTAINS 'every')", place)).firstMatch
            XCTAssertTrue(head.waitForExistence(timeout: 15), "the \(title) did not open")
            Thread.sleep(forTimeInterval: 2.5)
            let shot = XCTAttachment(screenshot: XCUIScreen.main.screenshot())
            shot.name = "halfway-\(title)"; shot.lifetime = .keepAlways; add(shot)
            // The highlights stand first, and on an iPhone SE they fill the half: the rows
            // under them are not drawn yet (release check, 2026-12-24).
            let card = app.descendants(matching: .any).matching(NSPredicate(format: "identifier IN {'tree-card', 'highlight-card'}")).firstMatch
            XCTAssertTrue(card.waitForExistence(timeout: 10), "no trees under the \(title)")
            // The line on top of the list says where the list begins, whatever stands under it.
            let count = app.descendants(matching: .any).matching(identifier: "map-count").firstMatch
            XCTAssertTrue(count.waitForExistence(timeout: 5), "no count above the \(title)'s list")
            XCTAssertGreaterThan(count.frame.minY, app.frame.height * 0.45, "the list still covers the map (\(title))")
        }
    }
}
