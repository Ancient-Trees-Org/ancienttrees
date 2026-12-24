// Every way back from what the map opens, slowly enough to be filmed (Hidde,
// 2026-12-09: "when clicking back the search bar comes flying in double from
// above"). Search open and Back; a pin's card swiped up and the page's own
// back arrow; the same and a pull down. Each must land on the map with one
// search bar.

import XCTest

final class WayBackLook: XCTestCase {
    override func setUp() { continueAfterFailure = false }

    @MainActor
    func testEveryWayBackLandsOnOneBar() throws {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-at=52.3731,4.8922", "-reset-collection", "-reset-blocks", "-no-cover", "-no-review-prompt", "-map", "-signed-in"]
        app.launch()
        let map = app.otherElements["tree-map"]
        XCTAssertTrue(map.waitForExistence(timeout: 14), "no map")
        XCTAssertTrue(app.otherElements["map-idle"].waitForExistence(timeout: 25), "map never idle")

        // 1. Search, then Back.
        let bar = app.buttons["map-search-field"]
        XCTAssertTrue(bar.waitForExistence(timeout: 5))
        bar.tap()
        XCTAssertTrue(app.buttons["Back to the map"].waitForExistence(timeout: 5))
        Thread.sleep(forTimeInterval: 1.5)
        app.buttons["Back to the map"].tap()
        Thread.sleep(forTimeInterval: 1.5)
        XCTAssertEqual(app.buttons.matching(identifier: "map-search-field").count, 1, "not one search bar after Back")

        // 2. A pin's card up, then the page's back arrow; 3. up again, then a pull down.
        for way in ["arrow", "pull", "photo"] {
            XCTAssertTrue(openACard(app, map), "no card")
            let card = app.buttons["place-card"]
            let from = card.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.6))
            from.press(forDuration: 0.05, thenDragTo: from.withOffset(CGVector(dx: 0, dy: -220)),
                       withVelocity: .fast, thenHoldForDuration: 0)
            XCTAssertTrue(app.buttons["tree-take-me-there"].waitForExistence(timeout: 6))
            Thread.sleep(forTimeInterval: 1.5)
            if way == "arrow" {
                app.buttons["pin-page-back"].tap()
            } else {
                let top = app.coordinate(withNormalizedOffset: CGVector(dx: 0.35, dy: way == "photo" ? 0.3 : 0.62))
                top.press(forDuration: 0.05, thenDragTo: top.withOffset(CGVector(dx: 0, dy: 260)),
                          withVelocity: .default, thenHoldForDuration: 0)
            }
            Thread.sleep(forTimeInterval: 1.5)
            XCTAssertTrue(app.otherElements["tree-map"].exists, "not back on the map (\(way))")
            // The page went down into its card, not under a photograph or a
            // sheet left standing over it (the pull once opened the photo).
            XCTAssertFalse(app.buttons["pin-page-back"].exists, "the tree page still stands (\(way))")
            XCTAssertTrue(app.buttons["place-card"].exists, "no card to come back to (\(way))")
            XCTAssertEqual(app.buttons.matching(identifier: "map-search-field").count, 1, "not one search bar (\(way))")
            if app.buttons["place-close"].exists {
                app.buttons["place-close"].tap()
                Thread.sleep(forTimeInterval: 1.0)
            }
        }
    }

    private func openACard(_ app: XCUIApplication, _ map: XCUIElement) -> Bool {
        let visibleBottom = app.staticTexts["map-count"].exists
            ? app.staticTexts["map-count"].frame.minY : map.frame.maxY
        let favourites = app.buttons["Want to visit"]
        let top = favourites.exists ? favourites.frame.maxY + 16 : map.frame.minY + 170
        for row in 0...10 {
            for dx in [0.5, 0.28, 0.72] {
                let y = top + (visibleBottom - 40 - top) * Double(row) / 10
                map.coordinate(withNormalizedOffset: .zero)
                   .withOffset(CGVector(dx: map.frame.width * dx, dy: y - map.frame.minY)).tap()
                if app.buttons["place-card"].waitForExistence(timeout: 2.0) {
                    Thread.sleep(forTimeInterval: 0.6)
                    return true
                }
            }
        }
        return false
    }
}
