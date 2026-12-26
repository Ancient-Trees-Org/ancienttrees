// THE AMBASSADOR SEAT ANSWERS A FINGER, WHEREVER IT STANDS (2026-11-08).
//
// Hidde, on build 40, Discover in Den Bosch: "Ik kan het niet klikken", then
// "Hoezo vind jou test deze fout niet". SignedOutWalk tapped the seat only in
// the map's sheet and only signed out, and its tap helper falls back to a
// coordinate tap when the control is not hittable, so a seat that ignored a
// real tap on Discover passed every run. This walk closes those three gaps:
//
//   - the seat on DISCOVER (the city you are standing in, -at= Cadiz, which
//     has no ambassador), not only on the city's sheet;
//   - SIGNED IN (-signed-in): the tap must open the apply sheet with its
//     "Apply" button, not only the sign-in sheet;
//   - NO COORDINATE FALLBACK: the seat must be hittable and answer a plain
//     tap, as a finger would, or the test fails.
import XCTest

final class AmbassadorAskWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    /// Cadiz: no ambassador, trees within 30 km, the same city SignedOutWalk uses.
    private let cadiz = "-at=36.5297,-6.2925"

    private func launch(_ args: [String]) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-location-ask"] + args
        app.launch()
        _ = app.staticTexts.firstMatch.waitForExistence(timeout: 30)
        return app
    }

    /// Scroll until the seat exists, then tap it the way a finger does. No
    /// coordinate fallback: a seat that is not hittable is the bug.
    private func tapSeat(_ app: XCUIApplication, file: StaticString = #filePath, line: UInt = #line) {
        let seat = app.descendants(matching: .any)["ambassador-wanted"].firstMatch
        // IN VIEW FIRST, THEN "CAN IT BE TAPPED" (2026-12-26): asked about a row that
        // stands below the screen's edge, iOS 26 answers isHittable with a test failure
        // ("Activation point invalid") and not with no. So scroll by its frame.
        let screen = app.frame
        func inView() -> Bool {
            seat.exists && !seat.frame.isEmpty && screen.contains(CGPoint(x: seat.frame.midX, y: seat.frame.midY))
        }
        _ = seat.waitForExistence(timeout: 5)
        var tries = 0
        while !(inView() && seat.isHittable) && tries < 14 {
            if seat.exists && seat.frame.maxY < screen.minY + 60 { app.swipeDown(velocity: .slow) }
            else { app.swipeUp(velocity: seat.exists ? .slow : .default) }
            tries += 1
            _ = seat.waitForExistence(timeout: 2)
        }
        XCTAssertTrue(seat.exists, "no ambassador seat on screen", file: file, line: line)
        // CLEAR OF THE TAB BAR (night check, 2026-12-22): on the SE the swipe left
        // the row half behind the floating bar. XCUITest calls that hittable, and
        // the tap opened the Feed. A finger scrolls the row into view first.
        let bar = app.buttons["tab-feed"].firstMatch
        var nudges = 0
        while bar.exists && bar.isHittable && seat.frame.maxY > bar.frame.minY - 8 && nudges < 5 {
            let mid = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5))
            mid.press(forDuration: 0.05, thenDragTo: mid.withOffset(CGVector(dx: 0, dy: -120)))
            nudges += 1
        }
        XCTAssertTrue(inView() && seat.isHittable, "the ambassador seat is on screen but cannot be tapped", file: file, line: line)
        seat.tap()
    }

    private func expect(_ app: XCUIApplication, _ id: String, _ what: String,
                        file: StaticString = #filePath, line: UInt = #line) {
        let el = app.descendants(matching: .any)[id].firstMatch
        XCTAssertTrue(el.waitForExistence(timeout: 10),
                      "tapping the ambassador seat did not open \(what)", file: file, line: line)
    }

    func testDiscoverSeatAsksSignedOut() {
        let app = launch(["-tab=1", cadiz])
        tapSeat(app)
        expect(app, "signin-sheet", "the sign-in sheet")
    }

    func testDiscoverSeatOpensApplySignedIn() {
        let app = launch(["-tab=1", cadiz, "-signed-in"])
        tapSeat(app)
        expect(app, "ambassador-apply", "the apply sheet")
    }

    func testCitySheetSeatOpensApplySignedIn() {
        let app = launch(["-tab=0", "-open=city:cadiz", "-signed-in"])
        tapSeat(app)
        expect(app, "ambassador-apply", "the apply sheet")
    }

    func testFullCitySheetSeatOpensApplySignedIn() {
        let app = launch(["-tab=0", "-open=city:cadiz", "-signed-in"])
        // A picked city always opens the list halfway (Hidde, 2026-12-23), whatever
        // -sheet= says, so the list is pulled up to the full page here, by its content.
        let back = app.buttons["back-to-map"].firstMatch
        for _ in 0..<3 where !back.exists {
            app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.8))
                .press(forDuration: 0.05, thenDragTo: app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.1)))
            _ = back.waitForExistence(timeout: 3)
        }
        XCTAssertTrue(back.exists, "the list did not open to the full page")
        tapSeat(app)
        expect(app, "ambassador-apply", "the apply sheet")
    }
}
