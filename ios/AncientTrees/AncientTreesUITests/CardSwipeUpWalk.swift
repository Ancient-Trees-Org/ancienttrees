// A swipe up on a tapped pin's card opens the tree's page (Hidde, 2026-12-04:
// he watched somebody tap a pin and swipe the card up, and nothing happened;
// "Ja, bouw het"). Google Maps and Apple Maps open a place's page this way.
// The sweep that finds a pin is testTappingAPinShowsItsTree's, condensed.

import XCTest

final class CardSwipeUpWalk: XCTestCase {
    override func setUp() { continueAfterFailure = false }

    @MainActor
    func testSwipingATappedPinsCardUpOpensTheTree() throws {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-at=52.3731,4.8922", "-reset-collection", "-reset-blocks", "-no-cover", "-no-review-prompt", "-map", "-signed-in"]
        app.launch()
        let map = app.otherElements["tree-map"]
        XCTAssertTrue(map.waitForExistence(timeout: 14), "no map")
        XCTAssertTrue(app.otherElements["map-idle"].waitForExistence(timeout: 25), "map never idle")

        for attempt in 0..<3 {
            if attempt > 0 { Thread.sleep(forTimeInterval: Double(attempt) * 3) }
            let visibleBottom = app.staticTexts["map-count"].exists
                ? app.staticTexts["map-count"].frame.minY : map.frame.maxY
            let favourites = app.buttons["Want to visit"]
            let top = favourites.exists ? favourites.frame.maxY + 16 : map.frame.minY + 170
            for row in 0...10 {
                for dx in [0.5, 0.28, 0.72] {
                    let y = top + (visibleBottom - 40 - top) * Double(row) / 10
                    map.coordinate(withNormalizedOffset: .zero)
                       .withOffset(CGVector(dx: map.frame.width * dx, dy: y - map.frame.minY))
                       .tap()
                    if app.descendants(matching: .any)["place-header"].waitForExistence(timeout: 2.0) {
                        let card = app.buttons["place-card"]
                        XCTAssertTrue(card.waitForExistence(timeout: 3), "no card under the place row")
                        Thread.sleep(forTimeInterval: 0.6)
                        // A swipe up from the card's middle, not a tap.
                        let from = card.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.6))
                        let to = from.withOffset(CGVector(dx: 0, dy: -220))
                        from.press(forDuration: 0.05, thenDragTo: to, withVelocity: .fast, thenHoldForDuration: 0)
                        XCTAssertTrue(app.buttons["tree-take-me-there"].waitForExistence(timeout: 6),
                                      "a swipe up on the tapped tree's card did not open its page")
                        // THE WAY BACK (PinRise, 2026-12-09): the page grew out
                        // of the card, so a pull down from its top returns into
                        // it, with the same tree still chosen on the map.
                        Thread.sleep(forTimeInterval: 0.8)
                        // Below the photo: its carousel scrolls sideways and keeps the drag.
                        let pageTop = app.coordinate(withNormalizedOffset: CGVector(dx: 0.35, dy: 0.55))
                        pageTop.press(forDuration: 0.05, thenDragTo: pageTop.withOffset(CGVector(dx: 0, dy: 260)),
                                      withVelocity: .default, thenHoldForDuration: 0)
                        XCTAssertTrue(app.buttons["place-card"].waitForExistence(timeout: 6),
                                      "a pull down on the page did not bring the tree's card back")
                        XCTAssertTrue(app.otherElements["tree-map"].exists, "not back on the map")
                        return
                    }
                    if app.navigationBars["Species"].exists || app.webViews.firstMatch.exists {
                        XCTFail("a tap left the map"); return
                    }
                }
            }
        }
        XCTFail("sweeping the visible map opened no tree card")
    }
}
