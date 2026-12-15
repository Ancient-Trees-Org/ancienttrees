// A swipe that iOS cuts short (a call, another app coming up) never reports
// its end to SwiftUI. Until 2026-12-15 the page a swipe up on a pin's card
// brings along then hung half way over the map and took no taps.
// The interruption comes from outside: scripts/cut_short_swipe.sh opens
// Settings while the finger holds. Without that script it skips itself.

import XCTest

final class CutShortSwipeWalk: XCTestCase {
    override func setUp() { continueAfterFailure = true }

    @MainActor
    func testASwipeCutShortDoesNotLeaveThePageHanging() throws {
        try XCTSkipUnless(ProcessInfo.processInfo.environment["CUT_SHORT"] == "1", "needs the interruption from outside")
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-at=51.3658,-2.3457", "-select=bat_005", "-no-cover", "-no-location-ask",
                               "-no-nudge", "-no-review-prompt", "-map", "-signed-in"]
        app.launch()
        let card = app.buttons["place-card"]
        XCTAssertTrue(card.waitForExistence(timeout: 30), "no card")
        sleep(3)
        let from = card.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.6))
        print("CUT-SHORT: finger down"); fflush(stdout)
        from.press(forDuration: 0.05, thenDragTo: from.withOffset(CGVector(dx: 0, dy: -200)),
                   withVelocity: .slow, thenHoldForDuration: 8)
        print("CUT-SHORT: state after the hold \(app.state.rawValue)")
        app.activate()
        sleep(3)
        let shot = XCTAttachment(screenshot: app.screenshot()); shot.name = "after"; shot.lifetime = .keepAlways; add(shot)
        XCTAssertTrue(app.buttons["tab-map"].isHittable, "the page hangs over the map: no tab bar")
        card.tap()
        XCTAssertTrue(app.buttons["tree-take-me-there"].waitForExistence(timeout: 6), "the card no longer opens its page")
    }
}
