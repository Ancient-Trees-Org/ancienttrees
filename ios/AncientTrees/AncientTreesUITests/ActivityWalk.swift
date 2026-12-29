// ACTIVITY HOLDS WHAT THE NOTIFICATION SAID (a reader, 2026-12-29: "2 trees you added are
// on the map" opened a list without trees). A row per tree, and its tap opens the tree.
import XCTest

final class ActivityWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    func testANewTreeHasItsRowAndOpens() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-cover", "-no-location-ask", "-no-review-prompt", "-signed-in", "-activity-demo", "-tab=2"]
        app.launch()
        let bell = app.buttons["activity-bell"].firstMatch
        XCTAssertTrue(bell.waitForExistence(timeout: 30))
        bell.tapWhenSettled()
        let row = app.buttons["activity-tree"].firstMatch
        XCTAssertTrue(row.waitForExistence(timeout: 10), "no row for a new tree")
        XCTAssertTrue(row.label.contains("on the map"), row.label)
        XCTAssertEqual(app.buttons.matching(identifier: "activity-tree").count, 2)
        let shot = XCTAttachment(screenshot: app.screenshot())
        shot.name = "activity"; shot.lifetime = .keepAlways; add(shot)
        row.tapWhenSettled()
        XCTAssertTrue(app.descendants(matching: .any)["tree-photo-open"].firstMatch.waitForExistence(timeout: 15), "its tap did not open the tree")
    }
}
