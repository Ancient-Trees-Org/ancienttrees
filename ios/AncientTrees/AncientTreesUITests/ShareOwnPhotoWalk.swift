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
        XCTAssertTrue(app.scrollViews.firstMatch.waitForExistence(timeout: 40), "no tree page")
        for _ in 0..<12 where !(button.exists && button.isHittable) { app.swipeUp(velocity: .slow) }
        XCTAssertTrue(button.isHittable, "no Share your photo button")
        keep(app, "share-own-photo-button")
        button.tap()
        let sheet = app.otherElements["ActivityListView"].firstMatch
        let copy = app.buttons["Copy"].firstMatch
        XCTAssertTrue(sheet.waitForExistence(timeout: 10) || copy.waitForExistence(timeout: 2),
                      "tapping Share your photo opened nothing")
        sleep(2)
        keep(app, "share-own-photo-sheet")
    }

    private func keep(_ app: XCUIApplication, _ name: String) {
        let shot = XCTAttachment(screenshot: app.screenshot())
        shot.name = name
        shot.lifetime = .keepAlways
        add(shot)
    }
}
