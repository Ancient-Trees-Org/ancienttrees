import XCTest

/// A PHOTOGRAPH OPENS AT ITSELF (Hidde, 2026-12-28: tapped a photograph to
/// enlarge it and got the first of the gallery). The viewer's cover was built
/// before the tapped picture's number had landed, so the first opening on a
/// page showed number one. Each opening here is the first on a fresh page,
/// because a second one on the same page can hide the fault.
final class PhotoOpensItselfWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    /// El Arbol del Tule: seven photographs.
    private func openPage() -> (XCUIApplication, XCUIElement) {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask", "-no-cover", "-no-review-prompt", "-tab=0", "-open=tree:tul_001"]
        app.launch()
        let hero = app.descendants(matching: .any)["tree-photo-open"].firstMatch
        XCTAssertTrue(hero.waitForExistence(timeout: 60), "no photograph on the tree's page")
        sleep(2)
        return (app, hero)
    }

    private func assertOpensOn(_ n: Int, _ app: XCUIApplication) {
        let count = app.staticTexts["photo-count"].firstMatch
        XCTAssertTrue(count.waitForExistence(timeout: 5), "the photograph did not open")
        sleep(1)
        let shot = XCTAttachment(screenshot: app.screenshot())
        shot.name = "opened-\(n)"
        shot.lifetime = .keepAlways
        add(shot)
        XCTAssertTrue(count.label.hasPrefix("\(n) "), "tapped photograph \(n), the viewer opened on \"\(count.label)\"")
    }

    func testTheSecondPhotographOpensOnTheSecond() {
        let (app, hero) = openPage()
        hero.swipeLeft()
        sleep(1)
        hero.tap()
        assertOpensOn(2, app)
    }

    func testAPinchOnTheThirdOpensOnTheThird() {
        let (app, hero) = openPage()
        hero.swipeLeft()
        sleep(1)
        hero.swipeLeft()
        sleep(1)
        hero.pinch(withScale: 2.2, velocity: 2)
        assertOpensOn(3, app)
    }
}
