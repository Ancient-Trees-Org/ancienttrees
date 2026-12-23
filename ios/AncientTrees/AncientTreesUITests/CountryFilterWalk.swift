import XCTest

/// The countries behind the icon at the end of the tabs (CountryFilter.swift, 2026-12-23):
/// the list opens, a country leaves only its trees, All countries brings them back.
/// On your own page and on somebody else's.
final class CountryFilterWalk: XCTestCase {
    private func walk(_ app: XCUIApplication, _ gone: XCUIElement) {
        app.launch()
        let filter = app.descendants(matching: .any)["country-filter"].firstMatch
        XCTAssertTrue(filter.waitForExistence(timeout: 25), "no filter beside the tabs")
        XCTAssertTrue(gone.waitForExistence(timeout: 10), "the London tree is not in the grid")
        filter.tap()
        let portugal = app.buttons["country-Portugal"]
        XCTAssertTrue(portugal.waitForExistence(timeout: 8), "the list did not open")
        portugal.tap()
        XCTAssertTrue(gone.waitForNonExistence(timeout: 8), "a tree in London stayed under Portugal")
        XCTAssertTrue(filter.label.contains("Portugal"), "the icon does not say Portugal: \(filter.label)")
        let shot = XCTAttachment(screenshot: app.screenshot()); shot.lifetime = .keepAlways; add(shot)
        filter.tap()
        let all = app.buttons["country-all"]
        XCTAssertTrue(all.waitForExistence(timeout: 8)); all.tap()
        XCTAssertTrue(gone.waitForExistence(timeout: 8), "All countries did not bring London back")
    }

    private func app(_ more: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask", "-no-nudge", "-no-review-prompt", "-no-cover", "-signed-in", "-people-demo", "-rich-demo",
                               "-collected=brn_001,lis_001,lon_002,lis_002"] + more
        return app
    }

    func testYourOwnPage() {
        let a = app(["-tab=2", "-sheet=full"])
        walk(a, a.descendants(matching: .any).matching(NSPredicate(format: "label CONTAINS 'Royal Oak'")).firstMatch)
    }

    func testSomebodyElse() {
        let a = app(["-tab=0", "-open=person:00000000-0000-0000-0000-0000000000a1"])
        walk(a, a.descendants(matching: .any).matching(NSPredicate(format: "label CONTAINS 'Royal Oak'")).firstMatch)
    }
}
