import XCTest

/// SHARE YOUR PHOTO SENDS A CARD BESIDE THE LINK (Hidde, 2026-12-18). Your
/// photograph is on the page of one of our trees: the button under it opens
/// the system share sheet, with the drawn card and the link in it.
final class ShareOwnPhotoWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    func testShareYourPhotoOpensTheShareSheet() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask", "-no-cover", "-signed-in",
                               "-mine-demo", "-mine-photo=hero-1", "-mine-of=lon_001", "-mine-of-live", "-open=tree:lon_001"]
        app.launch()
        let button = app.buttons["tree-your-photo-share"].firstMatch
        XCTAssertTrue(button.waitForExistence(timeout: 60), "no Share your photo button on the page")
        // Half a screen at a time, so a slow machine never throws past it.
        for _ in 0..<12 where !button.isHittable || button.frame.maxY > app.frame.height * 0.8 {
            let from = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.7))
            from.press(forDuration: 0.05, thenDragTo: app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.4)),
                       withVelocity: .slow, thenHoldForDuration: 0.2)
        }
        XCTAssertTrue(button.isHittable, "no Share your photo button")
        keep(app, "share-own-photo-button")
        button.tap()
        let sheet = app.otherElements["ActivityListView"].firstMatch
        let copy = app.buttons["Copy"].firstMatch
        XCTAssertTrue(sheet.waitForExistence(timeout: 10) || copy.waitForExistence(timeout: 2),
                      "tapping Share your photo opened nothing")
        sleep(2)
        keep(app, "share-own-photo-sheet")
        // iOS offers Save Image only when a picture is in what is shared: an open
        // sheet alone passed on Android with the card missing (2026-12-18).
        let save = app.descendants(matching: .any).matching(NSPredicate(format: "label == 'Save Image'")).firstMatch
        if !save.waitForExistence(timeout: 5) { app.swipeUp() }
        XCTAssertTrue(save.waitForExistence(timeout: 5), "the card is not in what is shared")
    }

    private func keep(_ app: XCUIApplication, _ name: String) {
        let shot = XCTAttachment(screenshot: app.screenshot())
        shot.name = name
        shot.lifetime = .keepAlways
        add(shot)
    }
}
