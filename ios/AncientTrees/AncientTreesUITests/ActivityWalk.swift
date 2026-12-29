// ACTIVITY HOLDS WHAT THE NOTIFICATION SAID (a reader, 2026-12-29: "2 trees you added are
// on the map" opened a list without trees). A row per tree, and its tap opens the tree.
import XCTest

final class ActivityWalk: XCTestCase {
    override func setUpWithError() throws { continueAfterFailure = false }

    /// Follow back turns into Following; the follower's face and words open their page.
    func testAFollowerIsFollowedBackAndOpens() {
        let app = XCUIApplication()
        app.launchArguments = ["-no-wall", "-no-cover", "-no-location-ask", "-no-review-prompt", "-AppleLanguages", "(en)",
                               "-signed-in", "-activity-demo", "-tab=1", "-open=activity:me"]
        app.launch()
        let follow = app.buttons["activity-follow"].firstMatch
        XCTAssertTrue(follow.waitForExistence(timeout: 30), "no Follow back on the follower's row")
        XCTAssertEqual(follow.label, "Follow back")
        follow.tapWhenSettled()
        expectation(for: NSPredicate(format: "label == 'Following'"), evaluatedWith: follow)
        waitForExpectations(timeout: 5)
        app.buttons["activity-follow-open"].firstMatch.tap()
        XCTAssertTrue(app.descendants(matching: .any)["person-avatar"].firstMatch.waitForExistence(timeout: 15), "the follower's words opened no page")
    }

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
