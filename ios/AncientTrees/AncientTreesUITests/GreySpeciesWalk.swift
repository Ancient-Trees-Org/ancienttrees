import XCTest
/// A grey species on the statistics page leads to its nearest tree, its page and the map (2026-12-23).
final class GreySpeciesWalk: XCTestCase {
    override func setUp() { continueAfterFailure = false }
    private func shot(_ n: String) { let a = XCTAttachment(screenshot: XCUIScreen.main.screenshot()); a.name = n; a.lifetime = .keepAlways; add(a) }
    private func open(_ place: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask", "-no-cover", "-no-nudge", "-no-review-prompt", "-signed-in", "-tab=0", "-people-demo", "-open=stats:00000000-0000-0000-0000-0000000000a1"] + place
        app.launch()
        let grey = app.buttons["stats-species-grey"].firstMatch
        for _ in 0..<12 where !(grey.exists && grey.isHittable) { app.swipeUp(velocity: .slow) }
        XCTAssertTrue(grey.waitForExistence(timeout: 10))
        grey.tap()
        XCTAssertTrue(app.buttons["species-find-map"].waitForExistence(timeout: 10))
        return app
    }
    func testAGreySpeciesLeadsToATree() {
        let app = open(["-at=52.21,5.29"])
        sleep(3); shot("sheet")
        app.buttons["sheet-head"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["species-scientific"].waitForExistence(timeout: 10))
        shot("page")
        app.navigationBars.buttons.firstMatch.tap()
        let grey = app.buttons["stats-species-grey"].firstMatch
        // One you have goes straight to its page.
        let mine = app.buttons["stats-species-mine"].firstMatch
        XCTAssertTrue(mine.waitForExistence(timeout: 10)); mine.tap()
        XCTAssertTrue(app.descendants(matching: .any)["species-scientific"].waitForExistence(timeout: 10))
        app.navigationBars.buttons.firstMatch.tap()
        XCTAssertTrue(grey.waitForExistence(timeout: 10)); grey.tap()
        app.buttons["species-find-map"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["place-header"].waitForExistence(timeout: 15))
        sleep(4); shot("map")
    }
    /// Your own page: under the three oldest, the oldest near you, and it opens.
    func testTheOldestNearYouOpens() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask", "-no-cover", "-no-nudge", "-no-review-prompt", "-signed-in", "-tab=0", "-people-demo", "-at=52.21,5.29", "-open=stats:00000000-0000-0000-0000-000000000000"]
        app.launch()
        let near = app.descendants(matching: .any)["stats-oldest-near"].firstMatch
        for _ in 0..<10 where !(near.exists && near.isHittable && near.frame.maxY < app.frame.height - 60) { app.swipeUp(velocity: .slow) }
        XCTAssertTrue(near.waitForExistence(timeout: 10))
        sleep(2); shot("near")
        near.tap()
        XCTAssertTrue(near.waitForNonExistence(timeout: 10))
        sleep(3); shot("neartree")
    }
}
