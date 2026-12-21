// The tree that opens by itself after the location question, and that it stays
// away once it is let go (Kit/FirstTree.swift, Hidde, 2026-12-21).
import XCTest

final class FirstTreeWalk: XCTestCase {
    override func setUp() { continueAfterFailure = false }

    /// Three trees that have stood in the catalogue from the start; the test
    /// writes its own file, so it says nothing about which tree is best.
    @MainActor
    private func launch(_ more: [String]) throws -> XCUIApplication {
        let file = FileManager.default.temporaryDirectory.appending(path: "first-tree.json")
        let zone = TimeZone.current.identifier
        try Data(#"{"near":3,"far":30,"trees":{"ams_032":[2,"One sentence about it."],"ams_041":[1]},"zones":{"\#(zone)":"ams_032","GMT":"ams_032"}}"#.utf8).write(to: file)
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-cover", "-no-review-prompt", "-map", "-first-file=\(file.path)"] + more
        app.launch()
        XCTAssertTrue(app.otherElements["tree-map"].waitForExistence(timeout: 14), "no map")
        return app
    }

    @MainActor
    func testATreeNearbyOpensOnceAndStaysAway() throws {
        let app = try launch(["-first=yes", "-at=52.3731,4.8922"])
        XCTAssertTrue(app.buttons["place-card"].waitForExistence(timeout: 20), "no tree opened by itself")
        XCTAssertTrue(app.staticTexts["place-why"].exists, "no sentence on its card")
        XCTAssertFalse(app.buttons["first-tree-add"].exists, "a tree round the corner asked for one closer by")
        app.buttons["Close"].tap()
        XCTAssertTrue(app.buttons["place-card"].waitForNonExistence(timeout: 5), "the cross did not let it go")
        XCTAssertFalse(app.buttons["place-card"].waitForExistence(timeout: 6), "it came back by itself")
    }

    /// Above the half, a small drag down fell onto the half stop and stayed there.
    @MainActor
    func testASwipeDownLetsItGo() throws {
        let app = try launch(["-first=yes", "-at=51.35,3.55"])
        let card = app.buttons["place-card"]
        XCTAssertTrue(card.waitForExistence(timeout: 20), "no tree opened by itself")
        Thread.sleep(forTimeInterval: 1)
        let from = card.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.2))
        from.press(forDuration: 0.05, thenDragTo: from.withOffset(CGVector(dx: 0, dy: 90)), withVelocity: .slow, thenHoldForDuration: 0.2)
        XCTAssertTrue(card.waitForNonExistence(timeout: 5), "a swipe down did not let it go")
    }

    @MainActor
    func testATreeFarAwayAsksForOneCloserBy() throws {
        let app = try launch(["-first=yes", "-at=51.35,3.55", "-signed-in"])
        XCTAssertTrue(app.buttons["place-card"].waitForExistence(timeout: 20), "no tree opened by itself")
        let add = app.buttons["first-tree-add"]
        // A small phone has no room for it (MapTab.firstCard).
        guard app.frame.height > 700 else { return }
        XCTAssertTrue(add.waitForExistence(timeout: 3), "no ask under a tree 150 km away")
        XCTAssertTrue(add.isHittable, "the ask is behind the bar")
        add.tap()
        XCTAssertTrue(app.buttons["place-card"].waitForNonExistence(timeout: 8) || !add.isHittable, "the add flow did not open")
    }

    @MainActor
    func testAKeptLocationOpensTheClocksCountry() throws {
        let app = try launch(["-first=no"])
        XCTAssertTrue(app.buttons["place-card"].waitForExistence(timeout: 20), "no tree opened by itself")
    }

    /// Nobody was asked anything: the map as it always was.
    @MainActor
    func testNoAnswerNoTree() throws {
        let app = try launch(["-at=52.3731,4.8922"])
        XCTAssertFalse(app.buttons["place-card"].waitForExistence(timeout: 12), "a tree opened with no question answered")
    }
}
