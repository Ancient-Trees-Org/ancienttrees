// MOVE AND SCALE, after picking a profile picture (AvatarCropper.swift): the photograph
// follows the finger, Cancel keeps nothing, Choose puts it in the editor. Walked by nothing
// until 2026-12-29. -avatar-crop opens it on a photograph of ours; Save is never tapped.
// Android's twin has the same name.
import XCTest

final class AvatarCropWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    private func launch() -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-cover", "-no-location-ask", "-no-review-prompt", "-AppleLanguages", "(en)",
                               "-signed-in", "-tab=2", "-profile-edit", "-avatar-crop"]
        app.launch()
        XCTAssertTrue(app.buttons["avatar-crop-choose"].firstMatch.waitForExistence(timeout: 45), "Move and Scale did not open")
        app.buttons["avatar-crop-choose"].firstMatch.waitUntilSettled()
        return app
    }

    func testChooseKeepsThePicture() {
        let app = launch()
        let before = app.screenshot().pngRepresentation
        let middle = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5))
        middle.press(forDuration: 0.05, thenDragTo: app.coordinate(withNormalizedOffset: CGVector(dx: 0.2, dy: 0.4)))
        sleep(1)
        XCTAssertNotEqual(before, app.screenshot().pngRepresentation, "the photograph did not follow the finger")
        app.buttons["avatar-crop-choose"].firstMatch.tap()
        XCTAssertTrue(app.buttons["Change photo"].firstMatch.waitForExistence(timeout: 10), "Choose did not put the picture in the editor")
    }

    func testCancelKeepsNothing() {
        let app = launch()
        app.buttons["avatar-crop-cancel"].firstMatch.tap()
        XCTAssertTrue(app.buttons["Choose a photo"].firstMatch.waitForExistence(timeout: 10), "Cancel kept the picture, or closed the editor too")
    }
}
