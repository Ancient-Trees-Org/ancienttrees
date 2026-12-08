// THE SIGN-IN WALL (Hidde, 2026-12-08, "Bouw maar de harde paywall"):
// without an account the app is the wall and nothing else; with one, the wall
// never shows. Every other walk launches with -no-wall to test the app behind
// it; this one launches with -wall, which holds it on whatever the server's
// switch says, so the test does not depend on the feed.
import XCTest

final class SignInWallWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    private func launch(_ args: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-location-ask", "-wall", "-at=52.3731,4.8922"] + args
        app.launch()
        return app
    }

    func testSignedOutMeetsOnlyTheWall() {
        let app = launch([])
        let wall = app.descendants(matching: .any)["signin-wall"].firstMatch
        XCTAssertTrue(wall.waitForExistence(timeout: 30), "no sign-in wall signed out")
        XCTAssertTrue(app.buttons["signin-apple"].exists, "no Apple button on the wall")
        XCTAssertTrue(app.buttons["signin-email"].exists, "no email button on the wall")
        // Nothing to close: the wall has no cross and does not swipe away.
        XCTAssertFalse(app.buttons["Close"].exists, "the wall carries a close button")
        app.swipeDown()
        XCTAssertTrue(wall.exists, "a swipe took the wall away")
        // The tabs behind it are not reachable.
        XCTAssertFalse(app.tabBars.buttons.firstMatch.isHittable, "a tab is hittable behind the wall")
        // The email route opens its field inside the wall.
        app.buttons["signin-email"].tap()
        XCTAssertTrue(app.textFields.firstMatch.waitForExistence(timeout: 5), "email field did not open")
        XCTAssertTrue(wall.exists, "the email step left the wall")
    }

    func testSignedInNeverSeesTheWall() {
        let app = launch(["-signed-in", "-no-cover"])
        _ = app.staticTexts.firstMatch.waitForExistence(timeout: 30)
        XCTAssertFalse(app.descendants(matching: .any)["signin-wall"].waitForExistence(timeout: 4),
                       "the wall showed to a signed-in phone")
    }
}
