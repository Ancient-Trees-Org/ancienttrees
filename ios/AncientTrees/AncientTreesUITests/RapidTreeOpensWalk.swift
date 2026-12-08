import XCTest

/// TREES OPENED IN A ROW, LIKE A PERSON BROWSING A CITY (build 48, 2026-12-04).
///
/// Four phones in Berlin, Ottawa and Vienna crashed the same way: a tree opened
/// from the map, back, the next one, back, the next, five or six times inside
/// a minute, and then SwiftUI's fatal error "No Observable object of type
/// Account found" (a pushed page built without the stack's environment). Every
/// walk we had opened ONE tree and checked it; nobody opened the sixth.
///
/// So this walk opens trees from the map's list one after another and goes back
/// each time, first at a person's pace, then faster, and asserts one thing: the
/// app is still running with its tab bar. Every report came from iOS 27; on the
/// iOS 18.6 and 26.5 simulators this walk passes even on build 48's code
/// (2026-12-06), so the proof is scripts/test_pushed_pages_get_stores.py and this
/// walk is the net for when Xcode can run iOS 27. The ledger row is
/// ios-pushed-page-without-account in data/crash-replays.json.
final class RapidTreeOpensWalk: XCTestCase {

    override func setUpWithError() throws {
        continueAfterFailure = false
        XCUIDevice.shared.orientation = .portrait
    }

    private func back(_ app: XCUIApplication) {
        let bar = app.navigationBars.buttons.firstMatch
        if bar.exists { bar.tap(); return }
        let ours = app.buttons["Back"].firstMatch
        if ours.exists { ours.tap(); return }
        // The page's own round back button at the top left.
        app.windows.firstMatch.coordinate(withNormalizedOffset: CGVector(dx: 0.09, dy: 0.07)).tap()
    }

    private func alive(_ app: XCUIApplication, _ what: String) {
        XCTAssertEqual(app.state, .runningForeground, "the app died \(what)")
    }

    @MainActor
    func testTreesOpenedOneAfterAnotherFromTheMap() throws {
        for city in ["52.5200,13.4050", "45.4215,-75.6972"] {   // Berlin, Ottawa: where it crashed
            let app = XCUIApplication()
            app.launchArguments = ["-no-wall", "-at=\(city)", "-tab=0", "-no-cover", "-no-location-ask",
                                   "-no-nudge", "-no-review-prompt", "-signed-in"]
            app.launch()
            XCTAssertTrue(app.buttons["tab-map"].waitForExistence(timeout: 30), "the app did not finish launching")
            sleep(4)
            // Raise the list over the map.
            let w = app.windows.firstMatch
            w.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.86))
                .press(forDuration: 0.05, thenDragTo: w.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.3)))
            sleep(2)
            let cards = app.descendants(matching: .any).matching(identifier: "tree-card")
            XCTAssertTrue(cards.firstMatch.waitForExistence(timeout: 20), "no trees listed over \(city)")

            // A person's pace, then quicker, then as fast as a thumb goes.
            for pause in [1_200_000, 500_000, 150_000] as [useconds_t] {
                for i in 0..<6 {
                    let all = cards.allElementsBoundByIndex.filter { $0.exists && $0.isHittable }
                    guard !all.isEmpty else { break }
                    all[i % all.count].tap()
                    usleep(pause)
                    alive(app, "after opening tree \(i + 1) at a \(pause / 1000) ms pace over \(city)")
                    back(app)
                    usleep(pause)
                    alive(app, "after going back from tree \(i + 1) at a \(pause / 1000) ms pace over \(city)")
                }
            }
            sleep(3)
            alive(app, "a few seconds after the last tree over \(city)")
            XCTAssertTrue(app.buttons["tab-map"].exists, "the tab bar is gone after opening trees in a row over \(city)")
            app.terminate()
        }
    }
}
