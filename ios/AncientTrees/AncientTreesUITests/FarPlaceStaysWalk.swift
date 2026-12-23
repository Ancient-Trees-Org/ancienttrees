import CoreLocation
import XCTest

/// A FAR PLACE STAYS WHERE YOU PUT IT (Hidde, 2026-12-23: "Clicking on trees in
/// Nashville it went there on the map but went back to my current location").
/// The locate arrow left the map following the phone, and the next fix pulled
/// it home. Every other walk uses -at, a made-up place that never moves; this
/// one has a real location with a new fix every second. It also holds the
/// frame: Nashville opened between its trees and said "No trees in view".
final class FarPlaceStaysWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    private var steps = 0.0
    private func fix() {
        steps += 1
        XCUIDevice.shared.location = XCUILocation(location: CLLocation(latitude: 52.3731 + steps * 0.0003, longitude: 4.8922))
    }
    private func walk(_ seconds: Int) { for _ in 0..<seconds { fix(); sleep(1) } }

    private func shot(_ name: String) {
        let a = XCTAttachment(screenshot: XCUIScreen.main.screenshot())
        a.name = name; a.lifetime = .keepAlways; add(a)
    }

    private func start() -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-tab=0", "-no-cover", "-no-nudge", "-no-review-prompt", "-signed-in"]
        fix()
        app.resetAuthorizationStatus(for: .location)
        app.launch()
        let ask = XCUIApplication(bundleIdentifier: "com.apple.springboard").alerts.firstMatch
        XCTAssertTrue(ask.waitForExistence(timeout: 30), "no location question")
        ask.buttons["Allow While Using App"].tapWhenSettled()
        walk(3)
        return app
    }

    private func arrow(_ app: XCUIApplication) { app.buttons["map-recentre"].firstMatch.tapWhenSettled(); walk(2) }

    private func search(_ app: XCUIApplication, _ words: String, _ row: String) {
        app.buttons["map-search-field"].firstMatch.tapWhenSettled()
        let f = app.textFields.firstMatch
        XCTAssertTrue(f.waitForExistence(timeout: 10))
        f.tap(); f.typeText(words)
        let hit = app.buttons.containing(NSPredicate(format: "label CONTAINS[c] %@", row)).firstMatch
        XCTAssertTrue(hit.waitForExistence(timeout: 10), "no result \(row)")
        hit.tapWhenSettled()
    }

    private func says(_ app: XCUIApplication, _ words: String, _ why: String) {
        let e = app.descendants(matching: .any).matching(NSPredicate(format: "label CONTAINS %@", words)).firstMatch
        XCTAssertTrue(e.waitForExistence(timeout: 5), why)
    }

    /// Twice: the first search raises the list, the second finds it raised.
    func testACityStaysAfterTheArrow() {
        let app = start()
        for n in 1...2 {
            arrow(app)
            search(app, "Nashville", "Nashville")
            walk(8); shot("city \(n)")
            says(app, "trees in Nashville", "search \(n): the map did not stay on Nashville")
        }
    }

    /// One tree by its name, then closed: still its town.
    func testATreeStaysAfterTheArrow() {
        let app = start()
        arrow(app)
        search(app, "Battle of Nash", "Battle of")
        walk(8); shot("tree 1 there")
        // The header's own identifier covers its cross, so by its label.
        app.buttons["Close"].firstMatch.tapWhenSettled()
        walk(6); shot("tree 2 closed")
        says(app, "Nashville Oak", "closing the tree took the map away from it")
    }
}
