// YOU ARE AT A TREE: the banner that drops in within 50 metres of one opens that tree,
// and its cross sends it away (NearbyBanner.swift). Walked by nothing until 2026-12-29,
// when Hidde asked that the tests grow with the app. Android's twin has the same name.
import XCTest

final class NearbyBannerWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    /// Beside the Totteridge Yew, which stands alone and whose pin is confirmed.
    private func launch() -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-cover", "-no-location-ask", "-no-review-prompt", "-reset-collection",
                               "-tab=1", "-at=51.6323,-0.2002"]
        app.launch()
        XCTAssertTrue(app.buttons["nearby-open"].firstMatch.waitForExistence(timeout: 45), "no banner beside a tree")
        return app
    }

    func testItsTapOpensTheTree() {
        let app = launch()
        app.buttons["nearby-open"].firstMatch.tap()
        XCTAssertTrue(app.buttons["tree-take-me-there"].firstMatch.waitForExistence(timeout: 15), "the tap opened no tree")
    }

    /// Sooner than the eight seconds after which it leaves by itself.
    func testItsCrossSendsItAway() {
        let app = launch()
        let banner = app.buttons["nearby-open"].firstMatch
        app.buttons["nearby-dismiss"].firstMatch.tap()
        XCTAssertTrue(banner.waitForNonExistence(timeout: 4), "the cross left the banner standing")
        XCTAssertFalse(app.buttons["tree-take-me-there"].firstMatch.exists, "the cross opened the tree")
    }
}
