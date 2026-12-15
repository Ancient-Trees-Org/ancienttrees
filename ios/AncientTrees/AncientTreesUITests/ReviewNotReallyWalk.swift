// "Not really" opens the feedback form (2026-12-15).
//
// Nine phones on builds 48 and 51 crashed with "No Observable object of type
// Account found", every one of them at exactly its 3rd or 10th different
// tree: the moments the app asks "Are you enjoying Ancient Trees?". The
// question sat above the root's .appObjects, so the form behind "Not really"
// had no Account and the app trapped. Everybody who was about to say what
// was wrong was thrown out instead. No walk tapped that answer: every one of
// them passes -no-review-prompt. This one taps it.
import XCTest

final class ReviewNotReallyWalk: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
        XCUIDevice.shared.orientation = .portrait
    }

    private func walk(_ extra: [String]) {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-cover", "-no-location-ask", "-at=52.3731,4.8922",
                               "-reset-collection", "-review-ask"] + extra
        app.launch()
        let no = app.buttons["review-no"].firstMatch
        XCTAssertTrue(no.waitForExistence(timeout: 30), "the review question never came up")
        // Let the sheet land: a tap on a moving sheet falls through it.
        Thread.sleep(forTimeInterval: 1)
        no.tap()
        XCTAssertTrue(app.descendants(matching: .any)["contribute-sheet"].firstMatch.waitForExistence(timeout: 15),
                      "\"Not really\" did not open the feedback form")
        XCTAssertEqual(app.state, .runningForeground, "the app is gone after \"Not really\"")
    }

    func testNotReallyOpensTheFormSignedIn() { walk(["-signed-in"]) }
    func testNotReallyOpensTheFormSignedOut() { walk([]) }
}
