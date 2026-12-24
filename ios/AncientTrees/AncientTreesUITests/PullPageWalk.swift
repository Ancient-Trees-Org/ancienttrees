// A tree's page pulled down from its title and from its photograph goes back
// into the pin's card and never opens the photograph (2026-12-23). A fixed tree
// with a tall photograph, opened twice.
import XCTest

final class PullPageWalk: XCTestCase {
    override func setUp() { continueAfterFailure = true }

    @MainActor
    func testAPullOnTitleOrPhotographLowersThePage() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-at=52.3731,4.8922", "-select=ams_032", "-no-cover", "-no-location-ask", "-no-nudge", "-no-review-prompt", "-map", "-signed-in"]
        app.launch()
        let card = app.buttons["place-card"]
        XCTAssertTrue(card.waitForExistence(timeout: 30))
        sleep(3)
        for dy in [0.62, 0.3, 0.62] {
            let from = card.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.6))
            from.press(forDuration: 0.05, thenDragTo: from.withOffset(CGVector(dx: 0, dy: -220)), withVelocity: .fast, thenHoldForDuration: 0)
            XCTAssertTrue(app.buttons["pin-page-back"].waitForExistence(timeout: 6), "page did not open")
            sleep(2)
            let at = app.coordinate(withNormalizedOffset: CGVector(dx: 0.35, dy: dy))
            at.press(forDuration: 0.05, thenDragTo: at.withOffset(CGVector(dx: 0, dy: 260)), withVelocity: .default, thenHoldForDuration: 0)
            sleep(2)
            XCTAssertFalse(app.buttons["pin-page-back"].exists, "the page still stands after a pull from \(dy)")
            guard card.exists, card.isHittable else { XCTFail("no card after \(dy)"); return }
        }
    }

    /// The card's own buttons, before and after its page has been up: each does
    /// its own thing and never opens the page or its photograph.
    @MainActor
    func testTheCardsButtonsAnswerBeforeAndAfterThePage() {
        for after in [false, true] {
            let app = XCUIApplication()
            app.launchArguments = ["-no-wall", "-at=52.3731,4.8922", "-select=ams_032", "-no-cover", "-no-location-ask", "-no-nudge", "-no-review-prompt", "-map", "-signed-in", "-reset-collection"]
            app.launch()
            let card = app.buttons["place-card"]
            XCTAssertTrue(card.waitForExistence(timeout: 30))
            sleep(3)
            if after {
                card.tap()
                XCTAssertTrue(app.buttons["pin-page-back"].waitForExistence(timeout: 6), "a tap did not open the page")
                sleep(1)
                app.buttons["pin-page-back"].tap()
                sleep(2)
            }
            // The card's own bookmark, under the cross: the waiting page holds another below the screen.
            let x = app.buttons["place-close"]
            func save() -> XCUIElement? { app.buttons.matching(identifier: "save-heart").allElementsBoundByIndex.first { abs($0.frame.midX - x.frame.midX) < 8 && card.frame.insetBy(dx: -2, dy: -2).contains($0.frame) } }
            guard let b = save() else { XCTFail("no bookmark on the card"); return }
            let was = b.label
            XCTAssertGreaterThanOrEqual(b.frame.width, 44, "the bookmark is hard to hit")
            b.coordinate(withNormalizedOffset: CGVector(dx: 0.12, dy: 0.15)).tap()
            sleep(1)
            XCTAssertNotEqual(save()?.label, was, "save did nothing (after page: \(after))")
            XCTAssertFalse(app.buttons["pin-page-back"].exists, "save opened the page (after page: \(after))")
            x.tap()
            XCTAssertTrue(card.waitForNonExistence(timeout: 5), "the cross did not close the card (after page: \(after))")
            let shot = XCTAttachment(screenshot: app.screenshot()); shot.name = "closed-\(after)"; shot.lifetime = .keepAlways; add(shot)
        }
    }
}
