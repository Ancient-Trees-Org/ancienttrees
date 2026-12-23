import XCTest

/// A CITY OR A COUNTRY TAPPED ON A TREE PAGE OPENS THE LIST HALFWAY (Hidde,
/// 2026-12-23: "dan heb je helemaal niet door dat je naar dat land springt"):
/// under a list pulled to the top the map moved unseen.
final class PlaceOpensHalfwayWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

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
            let card = app.descendants(matching: .any).matching(identifier: "tree-card").firstMatch
            XCTAssertTrue(card.waitForExistence(timeout: 10), "no trees under the \(title)")
            XCTAssertGreaterThan(card.frame.minY, app.frame.height * 0.45, "the list still covers the map (\(title))")
        }
    }
}
