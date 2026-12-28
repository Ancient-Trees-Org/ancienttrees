// THE TREE PAGE'S BUTTONS STAND EQUALLY HIGH HOWEVER THE PAGE WAS OPENED
// (Hidde, 2026-12-28: on other people's iPhones the bar dropped too low and
// stayed there). The page that rises from a pin's card fills the whole screen
// and had lost the home indicator's room: 6 above the edge instead of 40.
import XCTest

final class TreeBarStaysWalk: XCTestCase {
    override func setUp() { continueAfterFailure = false }

    @MainActor
    private func open(_ how: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-at=52.3731,4.8922", "-no-cover", "-no-location-ask", "-no-nudge",
                               "-no-review-prompt", "-signed-in", "-reset-collection"] + how
        app.launch()
        return app
    }

    /// How far the buttons end above the screen's edge.
    @MainActor
    private func gap(_ app: XCUIApplication, _ name: String) -> CGFloat {
        let bar = app.buttons["tree-take-me-there"]
        XCTAssertTrue(bar.waitUntilSettled(timeout: 20), "no buttons on the page: \(name)")
        let shot = XCTAttachment(screenshot: app.screenshot()); shot.name = name; shot.lifetime = .keepAlways; add(shot)
        let g = app.windows.firstMatch.frame.maxY - bar.frame.maxY
        print("BAR \(name): \(g)")
        return g
    }

    @MainActor
    func testTheBarStandsAsHighFromAPinAsFromAList() {
        let plain = gap(open(["-tree=ams_032"]), "page")

        let app = open(["-select=ams_032", "-map"])
        let card = app.buttons["place-card"]
        XCTAssertTrue(card.waitForExistence(timeout: 40), "no card")
        card.waitUntilSettled()
        for way in ["swiped", "tapped"] {
            if way == "tapped" { card.tap() } else {
                let from = card.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.6))
                from.press(forDuration: 0.05, thenDragTo: from.withOffset(CGVector(dx: 0, dy: -220)),
                           withVelocity: .fast, thenHoldForDuration: 0)
            }
            XCTAssertTrue(app.buttons["pin-page-back"].waitForExistence(timeout: 6), "the page did not open (\(way))")
            XCTAssertEqual(gap(app, way), plain, accuracy: 1, "the bar stands lower from a pin (\(way))")
            app.swipeUp()
            XCTAssertEqual(gap(app, way + "-scrolled"), plain, accuracy: 1, "the bar moved while scrolling (\(way))")
            app.buttons["pin-page-back"].tap()
            card.waitUntilSettled()
        }
    }
}
