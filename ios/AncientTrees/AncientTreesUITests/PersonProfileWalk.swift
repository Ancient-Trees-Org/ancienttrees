import XCTest

/// Somebody's profile, the two things Hidde found on his phone (2026-11-26):
/// a tap on the NAME opened their followers (the count's tap area lay over it),
/// and the AMBASSADOR badge opened nothing instead of their place.
final class PersonProfileWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    private func launch() -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask", "-no-cover", "-signed-in", "-people-demo", "-tab=1",
                               "-open=person:00000000-0000-0000-0000-0000000000a1"]
        app.launch()
        return app
    }

    func testTheNameOpensNothing() {
        let app = launch()
        let name = app.staticTexts["person-name"].firstMatch
        XCTAssertTrue(name.waitForExistence(timeout: 30), "no name on the profile")
        name.tap()
        sleep(2)
        XCTAssertFalse(app.navigationBars["Followers"].exists, "a tap on the name opened the followers")
        XCTAssertTrue(name.exists, "a tap on the name left the profile")
    }

    /// The numbers under the name open the page behind them, and its oldest
    /// tree opens that tree (Hidde, 2026-12-22: "als je op die getallen klikt,
    /// dat je dan op die pagina komt?").
    func testTheNumbersOpenTheirPage() {
        let app = launch()
        let row = app.descendants(matching: .any)["profile-stats-row"].firstMatch
        XCTAssertTrue(row.waitForExistence(timeout: 30), "no numbers on the demo profile")
        row.tap()
        XCTAssertTrue(app.staticTexts["stats-title"].waitForExistence(timeout: 10), "the numbers opened nothing")
        let tell = app.buttons["leaderboard-tellme"]
        for _ in 0..<4 where !(tell.exists && tell.isHittable) { app.swipeUp() }
        XCTAssertTrue(tell.exists, "no leaderboard card under the numbers")
        let oldest = app.descendants(matching: .any)["stats-oldest"].firstMatch
        XCTAssertTrue(oldest.exists, "no oldest tree")
        // Clear of the bottom edge, not only peeking over it: a tap there is the
        // home indicator's (2026-12-30, when the button above grew four points).
        let floor = app.windows.firstMatch.frame.maxY - 120
        for _ in 0..<5 where !oldest.isHittable || oldest.frame.midY > floor { app.swipeUp() }
        oldest.tap()
        let gone = NSPredicate(format: "exists == false")
        expectation(for: gone, evaluatedWith: app.staticTexts["stats-title"])
        waitForExpectations(timeout: 10)
    }

    func testTheAmbassadorBadgeOpensThePlace() {
        let app = launch()
        let badge = app.descendants(matching: .any)["ambassador-badge"].firstMatch
        XCTAssertTrue(badge.waitForExistence(timeout: 30), "no ambassador badge on the demo profile")
        badge.tap()
        // The place opens on the map tab: the profile is no longer on screen.
        let name = app.staticTexts["person-name"].firstMatch
        let gone = NSPredicate(format: "exists == false")
        expectation(for: gone, evaluatedWith: name)
        waitForExpectations(timeout: 10)
    }
}
