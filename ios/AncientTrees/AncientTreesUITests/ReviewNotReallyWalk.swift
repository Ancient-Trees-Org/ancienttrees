// Apple's dialog comes with no question of ours before it, and the feedback form
// opens with the app's stores (2026-12-24).
//
// Until 1.0.8 "Are you enjoying Ancient Trees?" came first, and its "Not really"
// opened the feedback form without an Account: nine phones on builds 48 and 51
// crashed there. The question is gone (Hidde, 2026-12-24: "Haal hem weg"); the
// form now opens only from Settings, so this walk opens it there.
import XCTest

final class ReviewNotReallyWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
        XCUIDevice.shared.orientation = .portrait
    }

    private func launch(_ extra: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-cover", "-no-location-ask", "-at=52.3731,4.8922",
                               "-reset-collection"] + extra
        app.launch()
        return app
    }

    func testNoQuestionBeforeApplesDialog() {
        let app = launch(["-review-ask"])
        XCTAssertFalse(app.buttons["review-no"].firstMatch.waitForExistence(timeout: 8),
                       "our own question is back in front of Apple's dialog")
        XCTAssertFalse(app.buttons["review-yes"].firstMatch.exists)
        XCTAssertEqual(app.state, .runningForeground, "the app is gone after the review ask")
    }

    private func form(_ extra: [String]) {
        let app = launch(["-tab=2", "-settings", "-feedback", "-no-review-prompt"] + extra)
        XCTAssertTrue(app.descendants(matching: .any)["contribute-sheet"].firstMatch.waitForExistence(timeout: 30),
                      "Settings did not open the feedback form")
        XCTAssertEqual(app.state, .runningForeground, "the app is gone after opening the feedback form")
    }

    func testFeedbackOpensFromSettingsSignedIn() { form(["-signed-in"]) }
    func testFeedbackOpensFromSettingsSignedOut() { form([]) }
}
