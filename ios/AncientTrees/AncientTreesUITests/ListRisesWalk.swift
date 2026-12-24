import XCTest

/// THE LIST COMES BACK WITH ITS ARROW (2026-12-24). When a tree's card closes the
/// list rises from the foot of the screen; the first version of that left the
/// location arrow at the bottom, behind the list. After the cross it stands where
/// it stood before the card, with the list low and with the list halfway up.
final class ListRisesWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    private func open(_ extra: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-signed-in", "-no-cover", "-no-location-ask", "-no-nudge",
                               "-no-review-prompt", "-reset-collection", "-tab=0", "-at=48.128,11.665"] + extra
        app.launch()
        XCTAssertTrue(app.buttons["map-recentre"].firstMatch.waitForExistence(timeout: 30), "no arrow")
        Thread.sleep(forTimeInterval: 3)
        return app
    }

    func testTheArrowStandsAboveTheListAfterTheCross() {
        let plain = open([])
        let low = plain.buttons["map-recentre"].firstMatch.frame.minY
        plain.terminate()

        let app = open(["-select=muc_039"])
        let close = app.buttons["place-close"].firstMatch
        XCTAssertTrue(close.waitForExistence(timeout: 20), "no card")
        close.tap()
        XCTAssertTrue(app.buttons["place-card"].waitForNonExistence(timeout: 5), "the cross did not close the card")
        Thread.sleep(forTimeInterval: 1.5)
        let arrow = app.buttons["map-recentre"].firstMatch
        let a = XCTAttachment(screenshot: app.screenshot()); a.name = "after the cross"; a.lifetime = .keepAlways; add(a)
        XCTAssertEqual(arrow.frame.minY, low, accuracy: 2, "the arrow did not come back up with the list")
        XCTAssertTrue(arrow.isHittable, "the arrow lies behind the list")
    }
}
