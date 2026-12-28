// The first open asks for location by itself (Hidde, 2026-10-14).
//
// A reader wrote "Location not working on iOS, permissions for it not
// available in the options": the app only asked when somebody tapped the
// "Location off" chip, so a phone that never did had no Location row in
// Settings at all. This walk resets the answer, opens the app the way a
// stranger does (no -at origin, no flags), and requires the system's own
// question to appear without a single tap. It also requires the Location row
// in Profile, the second way to switch it on.
import XCTest

final class LocationAskWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    func testFirstOpenAsksForLocation() {
        let app = XCUIApplication()
        app.resetAuthorizationStatus(for: .location)
        app.launchArguments = ["-no-wall", "-reset-collection", "-no-review-prompt"]
        app.launch()

        let springboard = XCUIApplication(bundleIdentifier: "com.apple.springboard")
        let alert = springboard.alerts.firstMatch
        XCTAssertTrue(alert.waitForExistence(timeout: 20),
                      "the first open did not ask for location by itself")
        let deny = alert.buttons["Don’t Allow"]
        XCTAssertTrue(deny.exists, "the location question has no Don't Allow button")
        // WAIT FOR THE QUESTION TO STOP MOVING (2026-10-15). On the CI runner
        // the tap went in while iOS 26 was still animating the alert in, fell
        // through to the map underneath, opened the tree whose pin sat behind
        // "Don't Allow", and left the alert standing over a tree page: the
        // failure read "the map no longer says location is off" when the map
        // was fine. The run video in the xcresult shows it frame by frame.
        // So: hittable, then the same frame twice a quarter second apart.
        var last = CGRect.null
        for _ in 0..<40 {
            let now = deny.frame
            if deny.isHittable, now == last { break }
            last = now
            Thread.sleep(forTimeInterval: 0.25)
        }
        deny.tap()
        XCTAssertTrue(alert.waitForNonExistence(timeout: 10),
                      "Don't Allow was tapped and the location question stayed up")

        // Refused, so the chip stays on the map and offers the way back.
        XCTAssertTrue(app.buttons["location-off-chip"].firstMatch.waitForExistence(timeout: 10)
                      || app.staticTexts["Location off"].firstMatch.waitForExistence(timeout: 5),
                      "after a refusal the map no longer says location is off")
    }

    /// Location refused earlier: taking a photo of a new tree first offers to turn it
    /// on, the other button goes on to the camera, and back from Settings with
    /// location on the camera opens by itself (Hidde, 2026-12-28).
    func testRefusedLocationHasAStepBeforeTheCamera() {
        testFirstOpenAsksForLocation()
        let app = XCUIApplication()
        app.terminate()
        app.launchArguments = ["-no-wall", "-no-cover", "-collect", "-signed-in", "-no-review-prompt"]
        app.launch()
        let take = app.buttons["add-start"].firstMatch
        XCTAssertTrue(take.waitForExistence(timeout: 20), "the add sheet did not open")
        take.tap()
        let on = app.buttons["permission-open-settings"].firstMatch
        XCTAssertTrue(on.waitForExistence(timeout: 10), "no location step before the camera")
        let shot = XCTAttachment(screenshot: app.screenshot())
        shot.name = "location-step"; shot.lifetime = .keepAlways; add(shot)
        app.buttons["permission-decline"].firstMatch.tap()
        // A simulator has no camera, so the library stands in for it (CameraPicker).
        XCTAssertTrue(take.waitUntilCovered(), "placing it myself did not go on to the camera")

        app.terminate()
        app.launch()
        XCTAssertTrue(take.waitForExistence(timeout: 20))
        take.tap()
        XCTAssertTrue(on.waitForExistence(timeout: 10))
        on.tap()
        let settings = XCUIApplication(bundleIdentifier: "com.apple.Preferences")
        XCTAssertTrue(settings.wait(for: .runningForeground, timeout: 15), "Settings did not open")
        let row = settings.cells.staticTexts["Location"].firstMatch
        // Settings may open on its root (measured 2026-08-30): walk the path the sheet names.
        if !row.waitForExistence(timeout: 5) {
            for name in ["Apps", "Ancient Trees"] {
                let step = settings.staticTexts[name].firstMatch
                for _ in 0..<8 where !(step.exists && step.isHittable) { settings.swipeUp() }
                step.tap()
            }
            XCTAssertTrue(row.waitForExistence(timeout: 10), "no Location row on our page in Settings")
        }
        row.tap()
        let using = settings.staticTexts["While Using the App"].firstMatch
        XCTAssertTrue(using.waitForExistence(timeout: 10))
        using.tap()
        app.activate()
        XCTAssertTrue(take.waitUntilCovered(), "back with location on, the camera did not open")
    }

    func testProfileHasALocationRow() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask", "-no-cover", "-open=profile:me"]
        app.launch()
        let row = app.buttons["profile-location"].firstMatch
        XCTAssertTrue(row.waitForExistence(timeout: 20), "Profile has no Location row")
    }
}

private extension XCUIElement {
    func waitUntilCovered() -> Bool {
        for _ in 0..<40 {
            if !exists || !isHittable { return true }
            Thread.sleep(forTimeInterval: 0.25)
        }
        return false
    }
}
